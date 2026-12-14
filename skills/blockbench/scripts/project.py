# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Inspect plain JSON Blockbench projects without overwriting existing files."""
import argparse
import json
from pathlib import Path


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key {key}")
        result[key] = value
    return result


def read(path):
    raw = path.read_bytes()
    data = json.loads(raw, object_pairs_hook=unique)
    if not isinstance(data, dict) or "meta" not in data:
        raise ValueError("Expected a JSON Blockbench project")
    json.dumps(data, allow_nan=False)
    return raw, data


def write(path, raw):
    with path.open("xb") as file:
        file.write(raw)


def index(records):
    items = {r["uuid"]: r for r in records}
    if not all(items) or len(items) != len(records):
        raise ValueError("Missing or duplicate record ID")
    return items


def diff(base, edited):
    for key in sorted(base.keys() | edited.keys()):
        if key not in base or key not in edited:
            print(key, "added" if key in edited else "removed")
            continue
        if base[key] == edited[key]:
            continue
        if key not in {"animations", "textures", "elements", "groups"}:
            print(key, "changed")
            continue
        a, b = index(base[key]), index(edited[key])
        if [i for i in a if i in b] != [i for i in b if i in a]:
            print(key, "order changed")
        for uid in sorted(a.keys() | b.keys()):
            before, after = a.get(uid), b.get(uid)
            if before != after:
                status = "added" if not before else "removed" if not after else "changed"
                print(key, status, (after or before).get("name"), uid)


def merge(base, edited, names):
    clips = base["animations"]
    index(clips)
    bones = index(base["groups"])
    index(edited["animations"])
    for name in names:
        old, = [a for a in clips if a["name"] == name]
        new, = [a for a in edited["animations"] if a["name"] == name]
        if old["uuid"] != new["uuid"]:
            raise ValueError(f"Clip ID changed for {name}")
        for uid, track in new["animators"].items():
            if track.get("type") != "bone" or uid not in bones:
                raise ValueError(f"Unsupported or missing bone {uid}")
        clips[clips.index(old)] = new
    return json.dumps(base, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("snapshot", "diff", "merge"):
        sub = commands.add_parser(action)
        sub.add_argument("base", type=Path)
        if action != "snapshot":
            sub.add_argument("edited", type=Path)
        if action != "diff":
            sub.add_argument("output", type=Path)
        if action == "merge":
            sub.add_argument("--clip", action="append", required=True)
    args = parser.parse_args()
    raw, base = read(args.base)
    if args.action == "snapshot":
        write(args.output, raw)
    else:
        _, edited = read(args.edited)
        if args.action == "diff":
            diff(base, edited)
        else:
            write(args.output, merge(base, edited, args.clip))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as exc:
        raise SystemExit(str(exc)) from exc
