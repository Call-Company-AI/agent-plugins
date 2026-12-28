# Directory submissions

A valid package, a submission, an approval and a published listing are four separate steps. Passing the checks here does not mean a directory approved the plugin.

## Listing facts

| Field | Value |
| --- | --- |
| Name | Call Company |
| Publisher | Call Company AI |
| Repository and path | https://github.com/Call-Company-AI/agent-plugins, `plugins/callcompany` |
| Server address | https://api.callcompany.ai/api/mcp |
| Connection | Streamable HTTP; OAuth with dynamic client registration and PKCE S256 |
| Help page | https://app.callcompany.ai/docs/mcp-access |
| Website, support | https://www.callcompany.ai, https://www.callcompany.ai/contact |
| Privacy, terms | https://www.callcompany.ai/privacy, https://www.callcompany.ai/terms |
| Icon | `plugins/callcompany/assets/logo.png`, 512 × 512 PNG |

Listing texts live in the manifests and in `plugins/callcompany/README.md`. Keep plans, prices and upgrades out of them: OpenAI does not allow plugins to advertise subscriptions.

## Claude

Submit two listings in the [directory portal](https://claude.ai/directory/manage): the server as an **MCP connector**, and this repository with the path `plugins/callcompany` as a **Plugin bundle**. The connector asks for every permission the server offers. See [connector submission](https://claude.com/docs/connectors/building/submission) and [plugin submission](https://claude.com/docs/plugins/submit).

## ChatGPT and Codex

Upload `dist/callcompany-chatgpt.zip` in [OpenAI Platform → Plugins](https://platform.openai.com/plugins). The ZIP carries the listing, the review cases and the sign-in settings.

Use the OpenAI package ID `call-company` for the production connection. The earlier `callcompany` draft points at a retired read-only endpoint and the portal rejects a different URL on that draft. Keep the MCP server key, skill name and Claude plugin name as `callcompany`. Both listings display **Call Company**. See [submission](https://developers.openai.com/plugins/deploy/submission).

`baseScopes` in `openai/mcp.json` lists the permissions this version asks for. Three are left out on purpose:

- `numbers:write`: buying a phone number is a digital purchase, which OpenAI's commerce rules do not allow.
- `organizations:write`: company-wide settings, including the opt-out rules, stay in the dashboard.
- `account:organizations`: a connection stays in the one company the person approved.

`scripts/package.py` refuses a package whose sign-in settings differ from the reviewed ones.

## Review account

Use a separate login that reaches only a test company with made-up data. Check its complete company list, including inherited access. Never make a real purchase or contact a real customer as a review test, and never commit logins, connection IDs or customer data to this repository.

## New version

Raise `version` in both manifests, add a changelog entry, run the checks in the [README](../README.md) and merge. Claude picks up the new commit from `main`; ChatGPT needs the new ZIP uploaded. After any change to tools, permissions or instructions, run the review cases again before submitting.
