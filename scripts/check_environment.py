# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Check the bundle and local features without accessing the editor or network."""
import argparse
import importlib
import re
import shutil
import sys
from pathlib import Path

from bundle import ROOT, SKILLS, verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skills", type=Path, default=ROOT / "skills",
                        help="Directory containing the eight installed skill folders")
    parser.add_argument("--require-preview", action="store_true",
                        help="Fail if the GIF dependencies are unavailable")
    args = parser.parse_args()
    folder = args.skills.expanduser().resolve()
    errors = verify(folder)
    for name in SKILLS:
        for page in (folder / name).rglob("*.md"):
            for link in re.findall(r'\]\(([^)#]+)', page.read_text(encoding="utf-8")):
                if "://" not in link and not (page.parent / link).is_file():
                    errors.append(f"Missing resource from {page.name}: {link}")
    print(f"Skill files: {folder}")
    print(f"Python {sys.version.split()[0]} at {sys.executable}")
    for tool in ("codex", "node", "npm", "blockbench"):
        print(f"{tool}: {shutil.which(tool) or 'not on PATH'}")
    preview = True
    for module in ("numpy", "PIL.Image"):
        try:
            importlib.import_module(module)
            print(f"{module}: available")
        except (ImportError, OSError) as exc:
            print(f"{module}: unavailable ({exc})")
            preview = False
    if args.require_preview and not preview:
        errors.append("Install requirements.txt in this interpreter.")
    print("Editor status requires a live MCP get_status call in Codex.")
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print(f"Verified the entry points and local links of {len(SKILLS)} skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
