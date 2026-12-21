"""Build both public ZIPs from a reviewed plugin directory. Requires Claude Code."""
import json
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/openaccountants"
SHARED = (".claude-plugin/plugin.json", ".claude-plugin/icon.png", "LICENSE", "README.md")
TASKS = ("accounting-treatment", "check-bank-import", "filing-deadlines",
         "income-and-business-tax", "invoice-tax", "payroll-and-take-home")


def package(out, workflows_only):
    paths = [*SHARED, *(f"skills/{task}/SKILL.md" for task in TASKS)]
    if not workflows_only:
        paths.extend([".mcp.json", "skills/openaccountants/SKILL.md",
                      "commands/start.md", "commands/skills.md", "commands/review.md"])
    with ZipFile(out, "w") as archive:
        for path in sorted(paths):
            data = (PLUGIN / path).read_bytes()
            if workflows_only and path == ".claude-plugin/plugin.json":
                manifest = json.loads(data)
                manifest["name"] = "openaccountants-workflows"
                manifest["description"] = "Six accounting and tax workflows for an existing OpenAccountants connector."
                data = json.dumps(manifest, indent=2).encode()
            entry = ZipInfo(path)
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
    with TemporaryDirectory() as d, ZipFile(out) as archive:
        if archive.testzip() or set(archive.namelist()) != set(paths):
            raise ValueError(f"Invalid archive {out}")
        archive.extractall(d)
        run(["claude", "plugin", "validate", d, "--profile", "directory", "--strict"], check=True)


if __name__ == "__main__":
    dest = Path(sys.argv[1])
    dest.mkdir(parents=True, exist_ok=True)
    package(dest / "openaccountants-claude.zip", False)
    package(dest / "openaccountants-workflows.zip", True)
