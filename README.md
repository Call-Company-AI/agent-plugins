# Call Company assistant plugins

The Call Company plugin for Claude, ChatGPT and Codex. The plugin itself, with setup and usage, is in [`plugins/callcompany`](plugins/callcompany/README.md).

| Path | Contents |
| --- | --- |
| `plugins/callcompany/` | The plugin: Claude manifest, MCP connection, skill, README and logo. Claude's directory scans only this folder. |
| `openai/` | ChatGPT and Codex manifests, packaged together with the shared plugin files. |
| `.claude-plugin/marketplace.json` | Claude marketplace entry pointing at the plugin folder. |
| `scripts/package.py` | Validates both packages and builds reproducible ZIPs. |
| `docs/submissions.md` | Directory submission steps. |

```sh
python3 scripts/package.py --check
python3 scripts/package.py
claude plugin validate plugins/callcompany --strict
claude plugin validate . --strict
```

Licensed under [ISC](LICENSE). See [SECURITY.md](SECURITY.md) to report a vulnerability.
