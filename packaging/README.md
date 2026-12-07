# Build the Legal Ops plugin packages

Run these commands from the repository root.

## ChatGPT

```sh
python3 scripts/build_legal_ops_chatgpt.py --base /path/to/approved.zip --output general-legal-openai-1.4.0.zip
```

Use the currently approved matters listing ZIP as the base. It supplies the existing identity, OAuth connector, Matters skill, assets, and reviewer information. Keep the output in the release workspace. In a private install, check that both skills appear and there is one matters connection.

## Claude

```sh
python3 scripts/build_legal_ops_claude.py --out-dir dist/claude
unzip dist/claude/general-legal-ops-claude-plugin.zip -d dist/claude/general-legal-ops
claude plugin validate dist/claude/general-legal-ops --strict
```

The companion bundles Legal Ops and Matters with the existing OAuth endpoint. The build also produces `legal-ops-in-a-box-skill.zip` for standalone skill upload.

Stage the unpacked plugin folder with its README and LICENSE for directory review. The README describes which new material the package’s CC0 dedication covers. Confirm the directory associates the plugin with the existing connector. In a private install with Skills over MCP disabled, verify the bundled skill opens and produces a draft from an intake request. See [Anthropic’s submission guide](https://claude.com/docs/plugins/submit).
