# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Validate tracked sources and verify the exact archive used for publication."""
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

import yaml
from tools import test_tools

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from bundle import SKILLS

PACKAGE = "blockbench-skills"
FILES = {
    "LICENSE", "NOTICE", "LICENSES/CC-BY-SA-4.0.txt", "LICENSES/GPL-3.0-only.txt",
    "README.md", "INSTALL.md", "CHANGELOG.md", "VERSION", "requirements.txt",
    "scripts/bundle.py", "scripts/check_environment.py", "scripts/install.py",
    "skills/README.md",
}
PRIVATE = re.compile(
    r"/(?:home|Users|mnt|[a-z]/dev)/[\w.-]+|[a-z]:[\\/]Users[\\/]|host\.docker\.internal"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----|\b(?:gh[pousr]_|github_pat_|sk-)[\w-]{20,}"
    r"|https://[^/\s]+:[^/\s]+@|https://(?:discord(?:app)?\.com)/api/webhooks/",
    re.I,
)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def validate_links(path, text, allowed):
    for url in re.findall(r'(?:\]\(|(?:href|src)=")([^")]+)', text):
        if "://" in url or url.startswith("mailto:"):
            continue
        file, _, anchor = url.partition("#")
        target = (path.parent / file).resolve() if file else path
        require(target.is_relative_to(ROOT) and target.relative_to(ROOT).as_posix() in allowed,
                f"Broken local link in {path.name}: {url}")
        if anchor:
            heads = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
            slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in heads}
            require(anchor in slugs, f"Missing heading in {url}")


def inspect_sources():
    paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    tracked = set(filter(None, paths))
    files = FILES | {p for p in tracked if p.startswith("skills/")}
    require(not files - tracked, f"Missing files: {files - tracked}")
    names = {p.split("/")[1] for p in files if p.startswith("skills/") and p.count("/") >= 2}
    require(names == set(SKILLS) and len(names) == len(SKILLS), "Skill inventory mismatch")
    entries = {p for p in tracked if p.endswith("/SKILL.md")}
    require(entries == {f"skills/{name}/SKILL.md" for name in SKILLS}, "Unexpected skill entry")
    for rel in sorted(tracked):
        path = ROOT / rel
        require(path.resolve() == path and path.is_file(), f"Missing file or symlink: {rel}")
        require(not re.search(r"(^|/)(\.env.*|.*-local-environment|.*\.(key|pem))($|/)", rel),
                f"Private path: {rel}")
        if rel in files and rel not in FILES:
            require(path.suffix in {".md", ".yaml", ".js", ".py"} or path.name == "COPYING.txt",
                    f"Unexpected archive file: {rel}")
        text = path.read_text(encoding="utf-8")
        require(not PRIVATE.search(text), f"Check sensitive data in {rel}")
        if path.suffix in {".js", ".py"}:
            require("SPDX-License-Identifier: GPL-3.0-only" in text, f"Missing license: {rel}")
            if path.suffix == ".py":
                compile(text, rel, "exec")
            else:
                subprocess.run(["node", "--check", path], check=True)
        if path.suffix in {".yml", ".yaml"}:
            yaml.safe_load(text)
        if path.suffix == ".md":
            validate_links(path, text, files if rel in files else tracked)
    for name in SKILLS:
        folder = ROOT / "skills" / name
        entry = folder / "SKILL.md"
        notice = folder / "NOTICE.md"
        for path in (entry, notice):
            require(path.relative_to(ROOT).as_posix() in files, f"Missing {path}")
        parts = entry.read_text(encoding="utf-8").split("---\n", 2)
        require(len(parts) == 3 and not parts[0] and parts[2].strip(), f"Invalid entry: {name}")
        keys = [key.value for key, _ in yaml.compose(parts[1], Loader=yaml.SafeLoader).value]
        require(len(keys) == len(set(keys)), f"Duplicate metadata field: {name}")
        meta = yaml.safe_load(parts[1])
        require(meta.get("name") == name and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
                and len(name) <= 64, f"Invalid name: {name}")
        desc = meta.get("description")
        require(isinstance(desc, str) and 0 < len(desc.strip()) <= 1024, f"Invalid description: {name}")
        credit = notice.read_text(encoding="utf-8")
        require("CC BY-SA 4.0" in credit and "midday34/" + PACKAGE in credit, f"Attribution: {name}")
        if any(f.startswith(f"skills/{name}/scripts/") for f in files):
            copy = f"skills/{name}/scripts/COPYING.txt"
            require(copy in files and (ROOT / copy).read_bytes() ==
                    (ROOT / "LICENSES/GPL-3.0-only.txt").read_bytes(), f"GPL copy: {name}")
    for license_id, digest in {
        "CC-BY-SA-4.0": "28a9529c7d0bb4dc51f4bf5c116a3d16ef247a052f7591466768ddf563fd1cf5",
        "GPL-3.0-only": "3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986",
    }.items():
        text = (ROOT / "LICENSES" / (license_id + ".txt")).read_text(encoding="utf-8")
        require(hashlib.sha256(text.encode()).hexdigest() == digest, f"License text: {license_id}")
    return files


def release_info(tag):
    version = (ROOT / "VERSION").read_text().strip()
    require(re.fullmatch(r"\d+\.\d+\.\d+", version), "Expected X.Y.Z in VERSION")
    require(not tag or tag == "v" + version, "Tag does not match VERSION")
    log = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    sections = re.split(r"^## +", log, flags=re.M)[1:]
    notes = [s.partition("\n")[2].strip() for s in sections if s.split()[0] == version]
    require(len(notes) == 1 and notes[0], "Expected one changelog entry for VERSION")
    return version, notes[0]


def run(*args, expected=0):
    result = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True)
    require(result.returncode == expected, f"{args}: {result.stdout} {result.stderr}")
    return result.stdout + result.stderr


def main():
    tag = os.getenv("RELEASE_TAG")
    version, notes = release_info(tag)
    files = inspect_sources()
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        archive = work / f"{PACKAGE}-{version}.zip"
        with zipfile.ZipFile(archive, "x") as bundle:
            for rel in sorted(files):
                info = zipfile.ZipInfo(PACKAGE + "/" + rel)
                info.external_attr = 0o100644 << 16
                bundle.writestr(info, (ROOT / rel).read_bytes(), zipfile.ZIP_DEFLATED)
        with zipfile.ZipFile(archive) as bundle:
            require(bundle.testzip() is None, "Damaged ZIP")
            bundle.extractall(work)
        scripts = work / PACKAGE / "scripts"
        project = work / "fresh project"
        project.mkdir()
        target = project / ".agents/skills"
        install = (scripts / "install.py", "--project", project)
        run(*install, "--dry-run")
        require(not target.exists(), "Dry run wrote files")
        run(*install)
        require("Already present" in run(*install, expected=2), "Existing skill overwritten")
        print(run(scripts / "check_environment.py", "--skills", target, "--require-preview"))
        for rel in files:
            if rel.startswith("skills/") and rel != "skills/README.md":
                require((project / ".agents" / rel).read_bytes() == (ROOT / rel).read_bytes(),
                        f"Installation mismatch: {rel}")
        test_tools(target, work, run)
        # Run the regression suite against the installed files from this archive.
        tests = target.parent / "tests"
        tests.mkdir()
        for case in (ROOT / "tests").glob("test_*.py"):
            shutil.copyfile(case, tests / case.name)
        print(run("-m", "unittest", "discover", "-s", tests))
        digest = hashlib.sha256(archive.read_bytes()).hexdigest()
        print(f"Verified {archive.name} ({len(files)} files) SHA-256 {digest}")
        if tag:
            out = ROOT / "dist"
            out.mkdir(exist_ok=True)
            shutil.copyfile(archive, out / archive.name)
            (out / (archive.name + ".sha256")).write_text(f"{digest}  {archive.name}\n")
            (out / "notes.md").write_text(notes + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
