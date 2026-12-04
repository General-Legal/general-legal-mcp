"""Add Legal Ops to the General Legal listing archive supplied by the release owner."""
import argparse
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL_PATH = "skills/legal-ops-in-a-box/SKILL.md"
MANIFESTS = ("plugin.json", ".codex-plugin/plugin.json")


def build(base, output):
    if base.resolve() == output.resolve():
        raise ValueError("Choose a separate output archive.")
    version = json.loads((ROOT / "plugin.json").read_bytes())["version"]
    with ZipFile(base) as source:
        names = source.namelist()
        if len(set(names)) != len(names) or SKILL_PATH in names:
            raise ValueError("Expected a base archive with unique entries and no Legal Ops skill.")
        if "skills/legal-matters/SKILL.md" not in names:
            raise ValueError("The base archive must include the approved Matters skill.")
        for path in ("mcp.json", ".mcp.json"):
            servers = json.loads(source.read(path))["mcpServers"]
            if set(servers) != {"general-legal"} or servers["general-legal"]["url"] != "https://mcp.general.legal/mcp":
                raise ValueError(f"Unexpected listing connector in {path}.")
        replacements = {}
        for path in MANIFESTS:
            manifest = json.loads(source.read(path))
            if manifest["name"] != "general-legal":
                raise ValueError(f"Unexpected listing identity in {path}.")
            if tuple(map(int, manifest["version"].split("."))) >= tuple(map(int, version.split("."))):
                raise ValueError(f"Listing version must increase in {path}.")
            manifest["version"] = version
            replacements[path] = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode()
        skill = (ROOT / SKILL_PATH).read_bytes()
        with ZipFile(output, "x") as target:
            for info in source.infolist():
                data = source.read(info)
                target.writestr(info, replacements.get(info.filename, data))
            info = ZipInfo(SKILL_PATH)
            info.external_attr = 0o100644 << 16
            target.writestr(info, skill, compress_type=ZIP_DEFLATED)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    build(args.base, args.output)
