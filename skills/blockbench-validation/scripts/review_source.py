# SPDX-License-Identifier: GPL-3.0-only
"""Read-only review of plain JSON Blockbench 4.x and 5.x projects."""
import argparse
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path
from uuid import UUID


def id_summary(kind, ids):
    count = matches = 0
    for uid in ids:
        count += 1
        try:
            matches += UUID(uid).version == 4
        except (ValueError, AttributeError, TypeError):
            continue
    if count:
        print(f"INFO {kind}: {matches}/{count} IDs match the UUIDv4 pattern")


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key}")
        result[key] = value
    return result


def index(records, kind):
    result = {}
    for record in records:
        uid = record.get("uuid")
        if not isinstance(uid, str) or not uid or uid in result:
            raise ValueError(f"{kind}: missing or duplicate ID {uid!r}")
        result[uid] = record
    return result


def inspect_tree(nodes, elements, groups, legacy):
    seen = set()

    def visit(children):
        if not isinstance(children, list):
            raise ValueError("expected an outliner list")
        for node in children:
            group = isinstance(node, dict)
            uid = node.get("uuid") if group else node
            if group and legacy:
                if not isinstance(uid, str) or not uid or uid in elements:
                    raise ValueError(f"invalid inline group ID {uid!r}")
                groups[uid] = node
            if uid not in (groups if group else elements):
                raise ValueError(f"unresolved outliner reference {uid}")
            if uid in seen:
                raise ValueError(f"repeated outliner reference {uid}")
            seen.add(uid)
            if group:
                if not legacy and any(k in node for k in ("origin", "rotation", "name")):
                    print("REVIEW inline group properties in 5.x outliner", uid)
                visit(node.get("children", []))

    visit(nodes)
    for uid in sorted((elements.keys() | groups.keys()) - seen):
        print("REVIEW absent from outliner", uid)


def inspect_geometry(project, elements, groups):
    names = defaultdict(list)
    precision = Counter()
    textures = project.get("textures", [])
    resolution = project.get("resolution", {})
    for kind, records in (("elements", elements), ("groups", groups)):
        for uid, part in records.items():
            name = part.get("name", "").strip()
            for field in ("from", "to", "origin", "rotation"):
                values = part.get(field, [])
                extra = [v for v in values if isinstance(v, float) and round(v, 5) != v]
                if extra:
                    precision[kind + "." + field] += len(extra)
            if re.fullmatch(r"(?:temp|tmp|test|placeholder|generated_part)(?:[_ -].*)?", name, re.I):
                print("REVIEW working label", name, uid)
            if kind != "elements" or part.get("type", "cube") != "cube":
                continue
            if not name or re.fullmatch(r"cube(?:[_. -]*\d+)?", name, re.I):
                print("REVIEW give cube a role", repr(name), uid)
            names[name].append(uid)
            for side, face in part.get("faces", {}).items():
                slot = face.get("texture")
                if slot is None or slot is False:
                    continue
                if type(slot) is not int or not 0 <= slot < len(textures):
                    print("REVIEW texture index", name, side, slot)
                    continue
                uv = face.get("uv")
                if part.get("box_uv", project["meta"].get("box_uv")) or uv is None:
                    continue
                tex = textures[slot]
                w = tex.get("uv_width") or resolution.get("width")
                h = tex.get("uv_height") or resolution.get("height")
                if len(uv) != 4 or not w or not h:
                    print("REVIEW UV or resolution", name, side)
                elif any(v < 0 or v > limit for v, limit in zip(uv, (w, h, w, h))):
                    print("REVIEW UV outside atlas", name, side, uv, w, h)
    for name, ids in names.items():
        if len(ids) > 1:
            print("REVIEW duplicate cube name", repr(name), *ids)
    for field, count in sorted(precision.items()):
        print("REVIEW geometry beyond 5 decimals", field, count)


def inspect_motion(clips, groups, rate):
    for clip in clips.values():
        for uid, track in clip.get("animators", {}).items():
            if track.get("type") != "bone":
                continue
            if uid not in groups:
                print("REVIEW unresolved bone", clip["name"], uid)
            channels = defaultdict(list)
            for key in track.get("keyframes", []):
                if key["channel"] in ("rotation", "position", "scale"):
                    channels[key["channel"]].append(key)
            for channel, keys in channels.items():
                keys.sort(key=lambda k: k["time"])
                label = (clip["name"], track.get("name", uid), channel)
                times = [k["time"] for k in keys]
                if len(times) != len(set(times)):
                    print("REVIEW coincident keys", *label)
                repeats = sum(bool(a.get("data_points")) and a["data_points"] == b.get("data_points")
                              for a, b in zip(keys, keys[1:]))
                if repeats:
                    print("REVIEW equal adjacent values", *label, repeats)
                ticks = {round(t * rate) for t in times if abs(t * rate - round(t * rate)) < .001}
                if len(ticks) >= 10:
                    span = max(ticks) - min(ticks) + 1
                    if len(ticks) >= .8 * span:
                        modes = Counter(k.get("interpolation", "unknown") for k in keys)
                        print("REVIEW dense track", *label, f"{len(ticks)}/{span} samples", dict(modes))


def review(path, rate):
    data = json.loads(path.read_bytes(), object_pairs_hook=unique)
    if not isinstance(data, dict):
        raise ValueError("expected a JSON project object")
    json.dumps(data, allow_nan=False)
    version = data["meta"]["format_version"]
    major = str(version).split(".")[0]
    if major not in ("4", "5"):
        raise ValueError(f"unsupported format {version}, expected Blockbench 4.x or 5.x")
    elements = index(data["elements"], "elements")
    groups = {} if major == "4" else index(data.get("groups", []), "groups")
    clips = index(data.get("animations", []), "animations")
    if elements.keys() & groups.keys():
        raise ValueError("shared element and group ID")
    inspect_tree(data["outliner"], elements, groups, major == "4")
    for kind, records in (("elements", elements), ("groups", groups), ("animations", clips)):
        id_summary(kind, records)
    id_summary("keyframes", (k["uuid"] for clip in clips.values()
                             for track in clip.get("animators", {}).values()
                             for k in track.get("keyframes", []) if k.get("uuid")))
    inspect_geometry(data, elements, groups)
    inspect_motion(clips, groups, rate)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--rate", type=float, default=20, help="sample grid in Hz")
    args = parser.parse_args()
    if not math.isfinite(args.rate) or args.rate <= 0:
        parser.error("expected a positive finite sample rate")
    try:
        review(args.project, args.rate)
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as exc:
        raise SystemExit(f"Cannot review project: {exc}") from exc
