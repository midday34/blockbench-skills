# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Measure world corner motion across a clip cut or a running loop with an overlay."""
import argparse
import numpy as np
from sample import Clip, check
from check import penetration


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    parser.add_argument("--base", required=True)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--next")
    mode.add_argument("--overlay")
    phases = parser.add_mutually_exclusive_group()
    phases.add_argument("--all-phases", action="store_true")
    phases.add_argument("--phase", type=int, default=0)
    parser.add_argument("--rate", type=int, default=20)
    parser.add_argument("--add-position", action="store_true")
    parser.add_argument("--pair", nargs=2, action="append", default=[])
    args = parser.parse_args()
    base = Clip(args.project, args.base, args.rate)
    action = Clip(args.project, args.overlay or args.next, args.rate)
    for clip in (base, action):
        for warning in clip.warnings:
            print(warning)
    check(min(base.last, action.last) >= 2, "Need two intervals per clip")
    peaks = {}

    def record(label, amount, phase, tick, uid):
        if label not in peaks or amount > peaks[label][0]:
            peaks[label] = amount, phase, tick, uid

    def seam(label, before, after, phase, tick):
        for uid in before[0]:
            a, b, c = (f[uid] for f in before)
            d, e, f = (v[uid] for v in after)
            for metric, delta in (("gap", d-c), ("velocity", (e-d)-(c-b)),
                                  ("acceleration", (f-2*e+d)-(c-2*b+a))):
                record(label+" "+metric, np.linalg.norm(delta, axis=1).max(), phase, tick, uid)

    if args.next:
        check(not (args.all_phases or args.phase or args.pair or args.add_position),
              "Phase, pair and composition options require an overlay")
        seam("cut", [base.frame(base.last+i) for i in (-2,-1,0)],
             [action.frame(i) for i in range(3)], 0, base.last)
    else:
        check(base.clip["loop"] == "loop" and not action.clip.get("override"),
              "Need a loop and a non-override overlay")
        for uid in base.tracks.keys() & action.tracks.keys():
            shared = base.tracks[uid].keys() & action.tracks[uid].keys()
            check(not shared or (shared == {"position"} and args.add_position),
                  f"Shared channels on {base.items[uid]['name']}: {shared}")
        pairs = [(base.cube_id(a), base.cube_id(b)) for a,b in args.pair]
        check(0 <= args.phase < base.last, "Phase outside loop")
        starts = range(base.last) if args.all_phases else [args.phase]
        idle = [base.frame(i) for i in range(base.last)]
        seam("loop", idle[-2:]+[base.frame(base.last)], [idle[i%base.last] for i in range(3)], 0, base.last)
        for start in starts:
            def rest(t):
                return idle[(start+t) % base.last]
            end = action.last
            edges = {}
            for tick in range(end+1):
                frame = base.frame((start+tick)%base.last, action, tick)
                if tick <= 2 or tick >= end-2:
                    edges[tick] = frame
                for a,b in pairs:
                    check(a in frame and b in frame, "Hidden pair")
                    record("penetration with "+base.items[b]["name"],
                           penetration(frame[a], frame[b]), start, tick, a)
                for uid, corners in frame.items():
                    record("highest Y", corners[:,1].max(), start, tick, uid)
            seam("entry", [rest(i) for i in (-2,-1,0)], [edges[i] for i in range(3)], start, 0)
            seam("exit", [edges[end+i] for i in (-2,-1,0)], [rest(end+i) for i in range(3)], start, end)
        print(len(starts)*(end+1), "composed poses")
    for label, (amount, phase, tick, uid) in peaks.items():
        print(f"{label}: {amount:.6f} phase={phase} tick={tick} cube={base.items[uid]['name']} ({uid})")


if __name__ == "__main__":
    main()
