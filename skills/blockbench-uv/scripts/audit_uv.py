# SPDX-License-Identifier: GPL-3.0-only
"""Inspect explicit cube face UVs in a plain bbmodel or Java model JSON without writing files."""
import argparse
import base64
import json
import math
import struct
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median


def frame_size(value):
    slot, sep, size = value.partition("=")
    try:
        w, h = map(int, size.lower().split("x"))
        if sep and slot and min(w, h) > 0:
            return slot, (w, h)
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("expected SLOT=WIDTHxHEIGHT")


def dimensions(tex, grid, override):
    """Use PNG header dimensions even on older projects with no image size fields."""
    source = tex.get("source", "")
    w, h = tex.get("width"), tex.get("height")
    if source.startswith("data:image/png;base64,"):
        head = base64.b64decode(source.split(",", 1)[1][:32])
        if len(head) != 24 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
            raise ValueError("invalid embedded PNG header")
        w, h = struct.unpack(">II", head[16:24])
    if override:
        if w and h and (w != override[0] or h % override[1]):
            raise ValueError(f"frame {override} does not fit vertical image {w}x{h}")
        return override
    if not w or not h:
        return None
    # A strip and a static image with nonuniform scaling can look alike.
    if h * grid[0] > w * grid[1] and (h * grid[0]) % (w * grid[1]) == 0:
        return None
    return w, h


def parents(data):
    names = {g["uuid"]: g.get("name") for g in data.get("groups", []) if isinstance(g, dict) and "uuid" in g}
    result = {}

    def visit(nodes, path):
        for i, node in enumerate(nodes):
            if isinstance(node, dict):
                uid = node.get("uuid", str(i))
                name = node.get("name") or names.get(uid) or uid
                visit(node.get("children", []), f"{path}/{name}[{i}]")
            else:
                result[node] = path

    visit(data.get("outliner", data.get("groups", [])), "root")
    return result


def touch(r, s):
    x, y, X, Y = r
    a, b, A, B = s
    dx, dy = min(X, A) - max(x, a), min(Y, B) - max(y, b)
    return (dx == 0 and dy > 0) or (dy == 0 and dx > 0)


def component_ids(rects):
    pending = set(rects)
    labels = {}
    while pending:
        seed = pending.pop()
        stack = [seed]
        while stack:
            rect = stack.pop()
            labels[rect] = seed
            adjacent = {s for s in pending if touch(rect, s)}
            pending -= adjacent
            stack.extend(adjacent)
    return labels


def components(rects):
    return len(set(component_ids(rects).values()))


def coverage(rects, width, height):
    """Union area clipped to the logical canvas, independent of resolution."""
    xs = sorted({max(0, min(width, x)) for r in rects for x in (r[0], r[2])})
    area = 0
    for left, right in zip(xs, xs[1:]):
        end = 0
        for y, Y in sorted((y, Y) for x, y, X, Y in rects if x < right and X > left):
            area += (right - left) * max(0, min(height, Y) - max(end, y))
            end = max(end, Y)
    return 100 * area / (width * height)


def overlap(r, s):
    x, y, X, Y = r
    a, b, A, B = s
    if min(X, A) <= max(x, a) or min(Y, B) <= max(y, b):
        return None
    if (x <= a and y <= b and X >= A and Y >= B) or (a <= x and b <= y and A >= X and B >= Y):
        return "nested"
    return "partial"


def java_resource(textures, key):
    """Resolve local aliases and normalize the default Minecraft namespace."""
    seen = set()
    while key in textures:
        if key in seen:
            raise ValueError(f"texture alias cycle at {key}")
        seen.add(key)
        value = textures[key]
        if not isinstance(value, str) or not value:
            raise ValueError(f"invalid texture binding at {key}")
        if not value.startswith("#"):
            return value if ":" in value else "minecraft:" + value
        key = value[1:]
    return "#" + key


def audit(data, frames, show_groups, limit, padding=0):
    java = "meta" not in data
    if not java and str(data["meta"]["format_version"]).split(".")[0] not in ("4", "5"):
        raise ValueError("expected plain JSON Blockbench 4.x or 5.x")
    if not data.get("elements"):
        raise ValueError("no local elements, inspect the resolved geometry parent")
    owner = parents(data)
    textures = data.get("textures", {} if java else [])
    sizes = {}
    for key, size in frames:
        resource = java_resource(textures, key) if java else key
        if resource in sizes and sizes[resource] != size:
            raise ValueError(f"conflicting frame dimensions for {resource}")
        sizes[resource] = size
    resolution = data.get("resolution", {})
    by_slot = defaultdict(list)
    skipped = Counter()
    for i, cube in enumerate(data["elements"]):
        if cube.get("type", "cube") != "cube" or cube.get("box_uv", data.get("meta", {}).get("box_uv", False)):
            skipped["mesh/helper/box_uv"] += 1
            continue
        x, y, z = (abs(b - a) for a, b in zip(cube["from"], cube["to"]))
        group = owner.get(cube.get("uuid", i), "root")
        for side, face in cube.get("faces", {}).items():
            slot = face.get("texture")
            if slot is None or slot is False:
                skipped["disabled/unbound"] += 1
                continue
            label = f"{group}/{cube.get('name', 'element')}[{i}].{side}"
            if java:
                label += f" ({slot})"
                slot = java_resource(textures, str(slot).removeprefix("#"))
            elif type(slot) is not int or not 0 <= slot < len(textures):
                raise ValueError(f"{label} invalid texture index {slot}")
            if "uv" not in face:
                skipped["implicit UV"] += 1
                continue
            u, v, U, V = face["uv"]
            if not all(math.isfinite(a) for a in (u, v, U, V)):
                raise ValueError(f"{label} invalid UV")
            if u == U or v == V:
                skipped["zero UV area"] += 1
                continue
            w, h = (x, y) if side in ("north", "south") else (x, z) if side in ("up", "down") else (z, y)
            if face.get("rotation", 0) % 180 == 90:
                w, h = h, w
            rect = min(u, U), min(v, V), max(u, U), max(v, V)
            by_slot[str(slot)].append((rect, label, group, i, w, h, (u > U) != (v > V)))
    if not by_slot:
        raise ValueError(f"no explicit textured cube faces to measure, skipped {dict(skipped)}")
    if sizes.keys() - by_slot.keys():
        raise ValueError(f"unused frame slots: {sorted(sizes.keys() - by_slot.keys())}")
    print("Skipped", dict(skipped))
    for slot, faces in by_slot.items():
        if java and slot.startswith("#"):
            print(f"REVIEW texture {slot} unresolved locally, check parent and variant bindings")
        tex = {} if java else textures[int(slot)]
        grid = (16, 16) if java else tuple(tex.get("uv_" + k) or resolution[k] for k in ("width", "height"))
        if not all(math.isfinite(a) and a > 0 for a in grid):
            raise ValueError(f"invalid UV dimensions {grid}")
        frame = dimensions(tex, grid, sizes.get(slot))
        if padding and not frame:
            raise ValueError(f"padding requires a known frame size for {slot}, supply --frame")
        if frame:
            sx, sy = frame[0] / grid[0], frame[1] / grid[1]
        print(f"Slot {slot} {tex.get('name', '')} grid={grid} frame={frame or 'unknown, supply --frame'}")
        users, cubes, groups, densities = (defaultdict(list) for _ in range(4))
        notes = Counter()
        ratios = []

        def note(kind, detail):
            notes[kind] += 1
            if notes[kind] <= limit:
                level = "INFO" if kind in ("shared", "opposite parity") else "REVIEW"
                print(level, kind, detail)

        for rect, label, group, i, w, h, flipped in faces:
            users[rect].append((label, flipped))
            cubes[i].append(rect)
            groups[group].append(rect)
            a, b, A, B = rect
            if a < 0 or b < 0 or A > grid[0] or B > grid[1]:
                note("outside", f"{label} {rect}")
            if not frame:
                continue
            edges = a*sx, b*sy, A*sx, B*sy
            if any(abs(q - round(q)) > 1e-5 for q in edges):
                note("fractional", f"{label} {edges}")
            if w and h:
                dx, dy = (A-a)*sx/w, (B-b)*sy/h
                densities[group].append(math.sqrt(dx*dy))
                ratios.append((max(dx/dy, dy/dx), label))
        # Keep the seam of a connected cube net flush. Disconnected islands
        # on the same cube still need clearance from one another.
        islands = defaultdict(set)
        if padding:
            for i, rs in cubes.items():
                for rect, seed in component_ids(rs).items():
                    islands[rect].add((i, seed))
        rects = sorted(users)
        for i, r in enumerate(rects):
            if len(users[r]) > 1:
                kind = "opposite parity" if len({v for _, v in users[r]}) > 1 else "shared"
                note(kind, f"{r} {len(users[r])} users: " + ", ".join(label for label, _ in users[r][:limit]))
            for s in rects[i+1:]:
                if s[0] >= r[2] and (not padding or (s[0] - r[2]) * sx >= padding):
                    break
                kind = overlap(r, s)
                if kind:
                    note(kind, f"{users[r][0][0]} {r} and {users[s][0][0]} {s}")
                elif padding and islands[r].isdisjoint(islands[s]):
                    # Axis-aligned clearance for a square filtering footprint.
                    gap = max(0, (s[0] - r[2]) * sx, (s[1] - r[3]) * sy, (r[1] - s[3]) * sy)
                    if gap + 1e-5 < padding:
                        note("padding", f"{gap:g}px between {users[r][0][0]} and {users[s][0][0]}")
        full = [rs for rs in cubes.values() if len(rs) == 6 and len(set(rs)) == 6]
        print(f"faces={len(faces)} unique={len(rects)} UV coverage={coverage(rects, *grid):.2f}% "
              f"edge-connected={sum(components(rs)==1 for rs in full)}/{len(full)}")
        print("Counts", dict(notes))
        if ratios:
            print(f"median density={median(v for vs in densities.values() for v in vs):.3f} texels/unit")
            for ratio, label in sorted(ratios, reverse=True)[:limit]:
                print(f"axis ratio={ratio:.2f} {label}")
        if show_groups:
            for group, rs in groups.items():
                density = f"{median(densities[group]):.3f}" if densities[group] else "unknown"
                print(f"{group} faces={len(rs)} edge components={components(rs)} median density={density}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--frame", action="append", type=frame_size, default=[], metavar="SLOT=WxH")
    parser.add_argument("--groups", action="store_true")
    parser.add_argument("--examples", type=int, default=3)
    parser.add_argument("--padding", type=int, default=0, metavar="PX",
                        help="Review physical spacing between independent cube islands")
    args = parser.parse_args()
    if args.examples < 0 or args.padding < 0:
        parser.error("examples and padding must be nonnegative")
    try:
        audit(json.loads(args.model.read_bytes()), args.frame, args.groups, args.examples, args.padding)
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as exc:
        raise SystemExit(f"Cannot audit UVs: {exc}") from exc
