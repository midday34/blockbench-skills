# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Measure ground, support drift and selected cube intersections over a clip."""
import argparse
import numpy as np
from sample import Clip, check


def penetration(a, b):
    # Face normals and cross products of transformed edges also handle shear.
    edges = [box[[4, 2, 1]] - box[0] for box in (a, b)]
    if any(abs(np.linalg.det(e)) < 1e-10 for e in edges):
        return 0.0
    axes = [np.cross(e, np.roll(e, 1, axis=0)) for e in edges]
    axes.extend(np.cross(edge, edges[1]) for edge in edges[0])
    axes = np.vstack(axes)
    norms = np.linalg.norm(axes, axis=1)
    unit = axes[norms > 1e-10] / norms[norms > 1e-10, None]
    left, right = a @ unit.T, b @ unit.T
    depth = np.minimum(left.max(0)-right.min(0), right.max(0)-left.min(0))
    return max(0.0, float(depth.min()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    parser.add_argument("clip")
    parser.add_argument("--rate", type=int, default=20)
    parser.add_argument("--pair", nargs=2, action="append", default=[])
    parser.add_argument("--plant", nargs=3, metavar=("CUBE", "START", "END"))
    parser.add_argument("--exclude", action="append", default=[])
    args = parser.parse_args()
    clip = Clip(args.project, args.clip, args.rate)
    pairs = {(a, b): (clip.cube_id(a), clip.cube_id(b)) for a, b in args.pair}
    excluded = {clip.cube_id(n) for n in args.exclude}
    if args.plant:
        name, start, end = args.plant
        start, end, foot = int(start), int(end), clip.cube_id(name)
        check(0 <= start <= end <= clip.last, "Invalid plant interval")
    first = clip.frame(0)
    check(all(uid in first for pair in pairs.values() for uid in pair), "Hidden collision target")
    check(not args.plant or foot in first, "Hidden support")
    check(first.keys() - excluded, "All floor candidates excluded")
    worst = dict.fromkeys(pairs, (0.0, 0))
    low, drift = (float("inf"), 0, ""), (0.0, 0)
    for tick in range(clip.last + 1):
        frame = clip.frame(tick)
        for uid, points in frame.items():
            if uid not in excluded:
                low = min(low, (float(points[:, 1].min()), tick, clip.items[uid]["name"]))
        for pair, (a, b) in pairs.items():
            depth = penetration(frame[a], frame[b])
            if depth > worst[pair][0]:
                worst[pair] = depth, tick
        if args.plant and start <= tick <= end:
            if tick == start:
                planted = frame[foot]
            delta = np.linalg.norm(frame[foot]-planted, axis=1)
            drift = max(drift, (float(delta.max()), tick))
    for warning in clip.warnings:
        print(warning)
    print(f"{clip.last+1} poses. Lowest Y {low[0]:.5f} on {low[2]} at tick {low[1]}")
    if args.plant:
        print(f"Max corner drift {drift[0]:.5f} at tick {drift[1]}")
    for pair, (depth, tick) in worst.items():
        print(f"{pair} max penetration {depth:.5f} at tick {tick}")
    if clip.clip["loop"] == "loop":
        gap = max(np.linalg.norm(first[u]-frame[u], axis=1).max() for u in frame)
        print(f"Loop endpoint max corner gap {gap:.5f}")


if __name__ == "__main__":
    main()
