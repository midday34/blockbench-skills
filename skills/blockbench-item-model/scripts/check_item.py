# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Trace one custom model data route in a Java resource pack."""
import argparse
import json
import re
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pack", type=Path)
    parser.add_argument("definition")
    parser.add_argument("components", type=json.loads)
    args = parser.parse_args()
    root = (args.pack / "assets").resolve()

    def asset(key, folder, ext=".json"):
        ns, _, name = key.rpartition(":")
        ns = ns or "minecraft"
        if not re.fullmatch(r"[a-z0-9_.-]+", ns) or not re.fullmatch(r"[a-z0-9_./-]+", name):
            raise ValueError(f"Invalid asset {key}")
        path = (root / ns / folder / (name + ext)).resolve()
        if not path.is_relative_to(root) or ".." in (ns, *name.split("/")):
            raise ValueError(key)
        if ns == "minecraft" and not path.exists():
            print("External vanilla asset", key)
            return {}
        print(path)
        data = path.read_bytes()
        if ext == ".png":
            if not data.startswith(b"\x89PNG\r\n\x1a\n"):
                raise ValueError("Invalid PNG signature")
            return {}
        return json.loads(data)

    node = asset(args.definition, "items")["model"]
    while node["type"].removeprefix("minecraft:") != "model":
        kind = node["type"].removeprefix("minecraft:")
        if node.get("property", "").removeprefix("minecraft:") != "custom_model_data":
            raise ValueError("Unsupported property")
        if kind not in ("select", "range_dispatch"):
            raise ValueError("Unsupported selector")
        values = args.components.get("strings" if kind == "select" else "floats", [])
        index = node.get("index", 0)
        if index < 0:
            raise ValueError("Negative index")
        val = values[index] if index < len(values) else None
        branch = node.get("fallback")
        if kind == "select":
            for case in node["cases"]:
                w = case["when"]
                if val in (w if isinstance(w, list) else [w]):
                    branch = case["model"]
                    break
        else:
            thresholds = [e["threshold"] for e in node["entries"]]
            if thresholds != sorted(set(thresholds)):
                raise ValueError("Duplicate or unordered thresholds")
            for entry in node["entries"]:
                if val is not None and val * node.get("scale", 1) >= entry["threshold"]:
                    branch = entry["model"]
        if branch is None:
            raise ValueError("No matching case or fallback")
        node = branch

    key = node["model"]
    seen, textures, elements = set(), {}, None
    while key:
        if key in seen:
            raise ValueError("Parent cycle")
        seen.add(key)
        data = asset(key, "models")
        textures = data.get("textures", {}) | textures
        if elements is None:
            elements = data.get("elements")
        key = data.get("parent")
    refs = {f["texture"] for e in elements or [] for f in e["faces"].values()}
    refs.update(textures.values())
    if not refs:
        print("No local texture references to check")
    for ref in sorted(refs):
        chain = set()
        while ref.startswith("#"):
            if ref in chain:
                raise ValueError("Texture alias cycle")
            chain.add(ref)
            ref = textures[ref[1:]]
        asset(ref, "textures", ".png")


if __name__ == "__main__":
    main()
