# Call Company assistant plugins

The Call Company plugin for Claude, ChatGPT and Codex. What it does and how to connect it: [`plugins/callcompany`](plugins/callcompany/README.md).

| Path | Contents |
| --- | --- |
| `plugins/callcompany/` | The plugin: Claude manifest, MCP connection, skill, README and logo. Claude's directory reads only this folder and shows its README as the listing. |
| `openai/` | ChatGPT and Codex manifests, packaged together with the shared plugin files. |
| `.claude-plugin/marketplace.json` | Claude marketplace entry pointing at the plugin folder. |
| `scripts/package.py` | Validates both packages and builds reproducible ZIPs. |
| `docs/submissions.md` | How a new version reaches the two directories. |

Check and build with Python 3.10 or newer and Claude Code:

```sh
python3 scripts/test_package.py
python3 scripts/package.py --check
python3 scripts/package.py
claude plugin validate . --strict
claude plugin validate plugins/callcompany --strict --profile directory
```

This writes `dist/callcompany-chatgpt.zip` and `dist/callcompany-claude.zip`. Never commit reviewer logins, account details or customer data here.

Licensed under [ISC](LICENSE). See [SECURITY.md](SECURITY.md) to report a vulnerability.
