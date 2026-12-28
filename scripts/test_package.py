"""Regression tests for the artifacts uploaded for directory review."""
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import package


class PackageTests(unittest.TestCase):
    def test_artifacts_share_the_reviewed_skill_and_exclude_internal_files(self):
        with tempfile.TemporaryDirectory() as output:
            package.build(Path(output))
            for platform in ("chatgpt", "claude"):
                with zipfile.ZipFile(Path(output) / f"callcompany-{platform}.zip") as archive:
                    self.assertIsNone(archive.testzip())
                    self.assertEqual(len(archive.namelist()), 7)
                    skill = "skills/callcompany/SKILL.md"
                    self.assertEqual(archive.read(skill), package.read_bytes(f"{package.PLUGIN}/{skill}"))
                    self.assertFalse(any(path.startswith(("docs/", "scripts/", ".github/")) for path in archive.namelist()))

    def test_refuses_unreviewed_auth_and_credentials(self):
        for key, value in (("registrationUrl", "https://example.org/register"),
                           ("client", {"mode": "provided", "clientSecret": "fixture"}),
                           ("baseScopes", [*package.CHATGPT_SCOPES, "numbers:write"])):
            manifest = package.read_json("openai/mcp.json")
            manifest["mcpServers"]["callcompany"]["extensions"]["com.openai"]["auth"][key] = value
            self.reject_manifest("openai/mcp.json", manifest, "production OAuth")

    def test_refuses_the_retired_read_only_package_name(self):
        manifest = package.read_json("openai/plugin.json")
        manifest["name"] = "callcompany"
        self.reject_manifest("openai/plugin.json", manifest, "production OpenAI package name")

    def test_refuses_unknown_review_tool(self):
        manifest = package.read_json("openai/plugin.json")
        manifest["extensions"]["com.openai"]["review"]["test_cases"]["positive"][0]["tools_triggered"] = "unused_tool"
        self.reject_manifest("openai/plugin.json", manifest, "distinct tools")

    def test_refuses_a_listing_that_advertises_plans(self):
        manifest = package.read_json("openai/plugin.json")
        manifest["extensions"]["com.openai"]["interface"]["longDescription"] += " Requires Pro or higher."
        self.reject_manifest("openai/plugin.json", manifest, "advertise plans")

    def reject_manifest(self, path, manifest, message):
        original = package.read_bytes
        with patch.object(package, "read_bytes", lambda name: json.dumps(manifest).encode() if name == path else original(name)):
            with self.assertRaisesRegex(ValueError, message):
                package.validate()


if __name__ == "__main__":
    unittest.main()
