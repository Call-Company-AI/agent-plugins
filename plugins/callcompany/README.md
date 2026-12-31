# Call Company

[Call Company](https://www.callcompany.ai) gives businesses AI phone agents that answer calls and make calls for them. This plugin lets you run those agents from Claude, ChatGPT or Codex: see what happened on your calls, correct what an agent says, and publish the change when you are happy with it.

## What you can ask

- “Summarize my two most recent calls.”
- “Which caller questions could my agent not answer?”
- “Add our holiday hours to the knowledge base.”
- “Change my agent's greeting to ‘Welcome to Bella Vista. How can I help?’”
- “What does my agent still need before it can take calls?”
- “Which callback requests are still open?”
- “Did last week's updates reach our CRM? Don't send anything again.”
- “Show me the opening line, calling hours and blockers for the campaign, without calling anyone.”

## What it can do in your account

- **Read:** agents and their settings, calls and transcripts, contacts, callback requests, knowledge, connected apps, campaigns, reports, team members, change history, usage and invoices.
- **Prepare:** a draft greeting or a change to the agent’s knowledge. You can try these in a simulated call before publishing them to callers.
- **Change right away:** blocked numbers, contacts, callback requests, team access, connected apps and report settings.
- **Act for real:** publish an agent, pause or resume its calls, buy a phone number (added to your Call Company bill), and place calls or start a campaign. The assistant is told to do these only when you ask for that exact action. Before an outgoing call it also checks that the first sentence says an AI assistant is calling. A single call can start immediately. Outside calling hours, it waits until the next allowed time. A campaign starts only after someone with permission approves it on the Call Company page.

What you see depends on your role and on the access you approve. In ChatGPT, buying phone numbers, company-wide settings and creating companies stay in the Call Company dashboard.

## Connect

You need a Call Company account with AI assistant access, and the owner or admin role in it.

- **Claude:** find Call Company in the directory, select Connect, sign in and approve access. To add it yourself, go to Customize → Connectors, select +, choose Add custom connector and paste the address below.
- **Claude Code:** run `/plugin marketplace add Call-Company-AI/agent-plugins`, then `/plugin install callcompany@callcompany`. Run `/mcp`, choose `callcompany` and select Authenticate.
- **ChatGPT:** find Call Company under Plugins, connect it, sign in and approve access.
- **Codex:** run `codex mcp add callcompany --url https://api.callcompany.ai/api/mcp`, then `codex mcp login callcompany`.
- **Other apps:** add the address below as a remote MCP server. It uses Streamable HTTP and OAuth sign-in.

```text
https://api.callcompany.ai/api/mcp
```

The assistant works in the company you connect. If you also approve access to your other companies, name the one you mean. More help: [Connect Claude, ChatGPT or another AI assistant](https://app.callcompany.ai/docs/mcp-access).

## Data and access

The plugin is a set of written instructions and the address of Call Company's own server. It runs no code on your computer, and sends your requests only to Call Company.

The answers go from Call Company to the assistant you use, and that assistant's provider handles them under your account with it. They can include names, phone numbers and call transcripts, so ask only for what you need. Never put passwords, access keys, payment card numbers or health records in a conversation.

To end access, open Call Company → Settings → MCP and disconnect the assistant. Its next request is refused.

[Privacy](https://www.callcompany.ai/privacy) · [Terms](https://www.callcompany.ai/terms) · [Support](https://www.callcompany.ai/contact)

The files in this folder use the [ISC license](LICENSE). The Call Company name and logo are not part of it; see [branding](assets/README.md).
