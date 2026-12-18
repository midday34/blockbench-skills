# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Install the bundled skills without changing Codex or MCP configuration."""
import argparse
import shutil
from pathlib import Path

from bundle import ROOT, SKILLS, verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--project", type=Path, help="Existing project root")
    scope.add_argument("--user", action="store_true", help="Install for this user")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    base = Path.home() if args.user else args.project.expanduser().resolve()
    if not base.is_dir():
        parser.error(f"No such project directory: {base}")
    source = ROOT / "skills"
    target = base / ".agents" / "skills"
    problems = verify(source)
    if target.is_symlink() or target.parent.is_symlink():
        problems.append("Linked installation root. Use manual installation after checking its destination.")
    for name in SKILLS:
        dest = target / name
        if dest.exists() or dest.is_symlink():
            problems.append(f"Already present: {dest}")
        folder = source / name
        if folder.is_symlink() or any(p.is_symlink() for p in folder.rglob("*")):
            problems.append(f"Unexpected link in {folder}")
    if problems:
        parser.error("\n".join(problems))
    print(f"Destination: {target}")
    if args.dry_run:
        print("Would install " + ", ".join(SKILLS))
        return
    target.mkdir(parents=True, exist_ok=True)
    for name in SKILLS:
        shutil.copytree(source / name, target / name,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
    print(f"Installed {len(SKILLS)} skills. Start a new Codex session.")


if __name__ == "__main__":
    main()
