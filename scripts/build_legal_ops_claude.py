#!/usr/bin/env python3
"""Build Claude pilot artifacts from the same skill source as the GL plugin."""
import argparse
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
SKILL = "legal-ops-in-a-box"
MATTERS = "legal-matters"
MCP = "general-legal"


def json_bytes(obj):
    return (json.dumps(obj, indent=2) + "\n").encode("utf-8")


def write_zip(path, entries):
    # Fix paths, ordering and timestamps; include no ambient files.
    with ZipFile(path, "w", compression=ZIP_DEFLATED) as archive:
        for filename, original_bytes in sorted(entries.items()):
            info = ZipInfo(filename, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, original_bytes)
    with ZipFile(path) as archive:
        assert archive.testzip() is None
        assert {name: archive.read(name) for name in archive.namelist()} == entries


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    out = args.out_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)

    skill = (ROOT / "skills" / SKILL / "SKILL.md").read_bytes()
    matters = (ROOT / "skills" / MATTERS / "SKILL.md").read_bytes()
    source_manifest = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
    endpoint = json.loads((ROOT / "mcp.json").read_text(encoding="utf-8"))["mcpServers"][MCP]["url"]
    manifest = {
        "name": "general-legal-ops",
        "version": source_manifest["version"],
        "description": "Design an in-house legal intake, approvals, and routing workflow with General Legal.",
        "license": "CC0-1.0",
        "author": {"name": "General Legal"},
        "homepage": "https://general.legal",
    }
    connector = {"mcpServers": {MCP: {"type": "http", "url": endpoint}}}
    readme = b"""# General Legal Ops

Use Legal Ops in a Box to map legal intake, draft a routing policy and queue view, and preview an attorney handoff. No matter is opened or file sent by the planning workflow.

Start by describing one request that keeps coming back incomplete. Claude can draft a reply or tracker row before mapping the rest of the workflow.

The plugin references General Legal's OAuth matters MCP. Use one enabled connection to this service to avoid duplicate tools. Confirm the connected organization before proceeding. In a synthetic dry run, do not connect an account or call tools.

This zip contains a Claude plugin folder, not a standalone skill upload. For an individual skill upload, use the separate `legal-ops-in-a-box-skill.zip`.

## License

General Legal dedicates its new material in this Claude companion under CC0 1.0 Universal
(`CC0-1.0`). This covers Legal Ops in a Box, this README, and the companion manifest and
connector configuration. See the bundled [LICENSE](LICENSE).

The pre-existing Matters skill and OAuth guide retain their original terms and notices.
The dedication grants no rights in third-party material, trademarks, or access to the
hosted service. Use of the service remains subject to the applicable service and
engagement terms.
"""
    write_zip(out / f"{SKILL}-skill.zip", {f"{SKILL}/SKILL.md": skill})
    # Preserve the Matters skill's local OAuth reference and point the OAuth guide's
    # links to unbundled files back to the published source repository.
    upstream = source_manifest["repository"] + "/blob/main/"
    oauth = (ROOT / "docs" / "oauth.md").read_text(encoding="utf-8")
    oauth = oauth.replace("](agents.md)", f"]({upstream}docs/agents.md)")
    oauth = oauth.replace("](../README.md)", f"]({upstream}README.md)")
    write_zip(out / "general-legal-ops-claude-plugin.zip", {
        ".claude-plugin/plugin.json": json_bytes(manifest),
        ".mcp.json": json_bytes(connector),
        "LICENSE": (ROOT / "packaging" / "claude" / "LICENSE").read_bytes(),
        "README.md": readme,
        f"skills/{SKILL}/SKILL.md": skill,
        f"skills/{MATTERS}/SKILL.md": matters,
        "docs/oauth.md": oauth.encode("utf-8"),
    })


if __name__ == "__main__":
    main()
