#!/usr/bin/env python3
"""Validate and package public plugin assets using only the Python standard library."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MCP_URL = "https://api.callcompany.ai/api/mcp"
# The Claude plugin folder: the directory scans only this folder, so packaging code stays outside it.
PLUGIN = "plugins/callcompany"
# What the ChatGPT version asks for: everything the server offers except buying numbers
# (numbers:write), company-wide settings (organizations:write) and other companies
# (account:organizations). offline_access keeps the connection signed in.
CHATGPT_SCOPES = """
analytics:read audit:read billing:read calls:read capabilities:read contacts:read contacts:write inbox:read
inbox:write integrations:read integrations:write knowledge:read knowledge:write live_info:write members:read
members:write numbers:read offline_access organizations:read outreaches:launch outreaches:read outreaches:write
reports:read reports:write specs:promote specs:read specs:write transfer_destinations:read
transfer_destinations:write
""".split()
SHARED = (
    "README.md", "LICENSE", "assets/README.md", "assets/logo.png",
    "skills/callcompany/SKILL.md",
)
# Archive entry name -> repository path.
PACKAGES = {
    "chatgpt": {**{name: f"{PLUGIN}/{name}" for name in SHARED},
                "plugin.json": "openai/plugin.json", "mcp.json": "openai/mcp.json"},
    "claude": {**{name: f"{PLUGIN}/{name}" for name in SHARED},
               ".claude-plugin/plugin.json": f"{PLUGIN}/.claude-plugin/plugin.json",
               ".mcp.json": f"{PLUGIN}/.mcp.json"},
}


def read_bytes(relative):
    path = ROOT / relative
    if any(part.is_symlink() for part in (path, *path.parents)):
        raise ValueError(f"Symlinks are not allowed: {relative}")
    if not path.is_file() or not path.resolve().is_relative_to(ROOT):
        raise ValueError(f"Missing or unsafe package file: {relative}")
    return path.read_bytes()


def read_json(relative):
    return json.loads(read_bytes(relative))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate():
    manifest = read_json("openai/plugin.json")
    claude = read_json(f"{PLUGIN}/.claude-plugin/plugin.json")
    require(manifest["name"] == "call-company", "Use the production OpenAI package name")
    require(claude["name"] == "callcompany", "Use the Claude marketplace plugin name")
    require(manifest["version"] == claude["version"], "Plugin versions must agree")
    require(re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"]), "Use a semantic version")
    require(manifest["license"] == claude["license"] == "ISC", "Preserve the package license")
    marketplace = read_json(".claude-plugin/marketplace.json")
    require([(p["name"], p["source"]) for p in marketplace["plugins"]] ==
            [("callcompany", f"./{PLUGIN}")], "Marketplace must select the plugin folder")
    portable = read_json("openai/mcp.json")
    require(portable == {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json",
        "mcpServers": {"callcompany": {
            "type": "streamable-http", "url": MCP_URL,
            "extensions": {"com.openai": {"auth": {
                "type": "oauth", "client": {"mode": "dcr"},
                "authorizationUrl": "https://oauth.callcompany.ai/oauth2/auth",
                "tokenUrl": "https://oauth.callcompany.ai/oauth2/token",
                "registrationUrl": "https://api.callcompany.ai/api/mcp-oauth/register",
                "baseScopes": CHATGPT_SCOPES, "defaultScopes": [],
            }}},
        }},
    }, "Portable MCP must use production OAuth with the reviewed permissions and no credentials")
    require(read_json(f"{PLUGIN}/.mcp.json") == {"mcpServers": {"callcompany": {
        "type": "http", "url": MCP_URL,
    }}}, "Claude MCP must use production OAuth without credentials")
    extension = manifest["extensions"]["com.openai"]
    skill_path = "skills/callcompany/SKILL.md"
    require(extension.get("onboardingSkill") == f"./{skill_path}" and skill_path in SHARED,
            "Use the shared onboarding skill")
    skill = read_bytes(f"{PLUGIN}/{skill_path}").decode("utf-8")
    require(skill.startswith("---\nname: callcompany\ndescription: "), "Unexpected skill metadata")
    ui = extension["interface"]
    for key, limit in [("displayName", 30), ("shortDescription", 30),
                       ("longDescription", 4000), ("developerName", 80)]:
        require(0 < len(ui[key]) <= limit, f"Invalid {key}")
    for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        require(ui[key].startswith("https://"), f"HTTPS required: {key}")
    for key in ("composerIcon", "logo"):
        require(ui[key] == "./assets/logo.png", f"Unexpected asset: {key}")
    require(len(ui["defaultPrompt"]) <= 3 and all(len(p) <= 128 for p in ui["defaultPrompt"]),
            "Invalid starter prompts")
    require(extension["review"].get("commerce") is False, "The ChatGPT version sells nothing")
    cases = extension["review"]["test_cases"]
    require(len(cases["positive"]) == 5 and len(cases["negative"]) == 3, "Need 5 positive / 3 negative cases")
    for case in cases["positive"] + cases["negative"]:
        require(all(isinstance(case.get(k), str) and case[k].strip()
                    for k in ("description", "prompt", "expected_behavior")),
                "Review scenarios must state expected behavior")
    for case in cases["positive"]:
        require(isinstance(case.get("tools_triggered"), str) and case["tools_triggered"].strip(),
                "Positive tools_triggered must be a nonempty string")
        tools = [name.strip() for name in case["tools_triggered"].split(",")]
        require(len(set(tools)) == len(tools) and all(
            re.fullmatch(r"[a-z][a-z0-9_]*", name) and f"`{name}`" in skill for name in tools
        ), "Review cases must use distinct tools documented in the shared skill")
    require(all("tools_triggered" not in case for case in cases["negative"]),
            "Negative cases must not request tools")
    require(read_bytes("LICENSE") == read_bytes(f"{PLUGIN}/LICENSE"), "Plugin LICENSE must match the repository LICENSE")
    png = read_bytes(f"{PLUGIN}/assets/logo.png")
    require(png[:8] == b"\x89PNG\r\n\x1a\n" and struct.unpack(">II", png[16:24]) == (512, 512),
            "Expected 512x512 PNG logo")
    for relative in sorted(set().union(*(files.values() for files in PACKAGES.values()))):
        content = read_bytes(relative)
        if relative.endswith((".json", ".md")):
            text = content.decode("utf-8")
            require(not re.search(r"-----BEGIN .*PRIVATE KEY-----|Bearer\s+[A-Za-z0-9._-]{20,}|sk-[A-Za-z0-9_-]{20,}", text),
                    f"Potential credential in {relative}")
    # OpenAI refuses listings that advertise subscriptions, and this README ships in the ChatGPT ZIP too.
    listing = json.dumps(manifest) + read_bytes(f"{PLUGIN}/README.md").decode("utf-8")
    require(not re.search(r"\b(pro|business|starter) (or higher|plan)|free trial|\bpricing\b", listing, re.I),
            "Listing texts must not advertise plans")
    require(len(read_bytes(f"{PLUGIN}/README.md").split()) >= 40, "Missing plugin documentation")
    return manifest["version"]


def build(output):
    version = validate()
    output.mkdir(parents=True, exist_ok=True)
    for platform, files in PACKAGES.items():
        destination = output / f"callcompany-{platform}.zip"
        with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            for name in sorted(files):
                entry = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, read_bytes(files[name]), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
        digest = hashlib.sha256(destination.read_bytes()).hexdigest()
        print(f"{destination.name} v{version} sha256:{digest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate without creating archives")
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    if args.check:
        print(f"Package checks passed: {validate()}")
    else:
        build(args.out)
