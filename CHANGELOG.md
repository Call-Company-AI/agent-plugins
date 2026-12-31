# Changelog

## 1.0.1 — 2026-12-31

- Check draft knowledge separately when a company search returns no matching entries.
- Clarify when a single call starts and how to report a scheduled call.
- Explain that replacing blocked numbers affects live calls immediately.

## 1.0.0 — 2026-12-26

- First version for the public Claude and ChatGPT directories, with listing texts rewritten in plain language.
- The ChatGPT and Codex package asks for a fixed set of permissions. Buying phone numbers, company-wide settings and creating companies stay in the dashboard.
- Outgoing calls: the assistant checks that the first sentence says an AI assistant is calling, and asks when it is unclear whether the business may contact someone.
- Say that knowledge edits reach callers only after publishing.
- Name the settings page as it is in the product: Settings → MCP.

## 0.1.3 — 2026-12-13

- Keep the intended connection and company across follow-up reads, edits and verification.
- Stop on an ambiguous or unavailable company and require an explicit request for company creation.
- Clarify how to isolate reviewer accounts with multi-Organization permissions.

## 0.1.2 — 2026-12-13

- Declare OAuth endpoints and dynamic registration for ChatGPT and Codex.
- Add guidance for callback tasks, campaign approval, connected accounts, delivery checks and simulated testing.
- Verify the onboarding skill, OAuth settings and review cases when building both archives.

## 0.1.1

- Document hosted MCP access on Pro and above, and direct public API/SDK access on Business and above.
- Match OpenAI's review-case schema and keep directory listing copy free of plan advertising.
- Pin package-validation actions to immutable commits.
- Move the plugin into `plugins/callcompany`, so Claude's directory scans only plugin files; ChatGPT manifests move to `openai/`. Archive contents are unchanged apart from the branding note.
- Describe inbound and outbound calls; repeatable review scenarios for recent calls, connected integrations, knowledge and draft greetings; updated starter prompts.

## 0.1.0 — 2026-10-23

- Initial public Claude marketplace and portable ChatGPT/Codex package.
- Shared workflow skill with revision-aware draft editing and explicit authorization for consequential actions.
- Hosted production MCP connection with OAuth; no bundled credentials or local server.
- Reproducible submission archives and maintainer checklist.
