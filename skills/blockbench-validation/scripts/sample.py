# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Small numeric sampler for Blockbench 5 Generic Model cube projects."""
import itertools
import json
from bisect import bisect_right
from pathlib import Path

import numpy as np


CORNERS = np.array(list(itertools.product([0, 1], repeat=3)))
ZERO = np.zeros(3)


def rotation(degrees):
    x, y, z = np.deg2rad(degrees)
    sx, sy, sz = np.sin([x, y, z])
    cx, cy, cz = np.cos([x, y, z])
    return np.array([
        [cz*cy, cz*sy*sx - sz*cx, cz*sy*cx + sz*sx],
        [sz*cy, sz*sy*sx + cz*cx, sz*sy*cx - cz*sx],
        [-sy, cy*sx, cy*cx],
    ])


def value(track, time):
    times, values, methods = track
    left = max(0, bisect_right(times, time) - 1)
    if left == len(times)-1 or time <= times[left] or methods[left] == "step":
        return values[left]
    weight = (time - times[left]) / (times[left+1] - times[left])
    return values[left] + weight * (values[left+1] - values[left])


def check(condition, message):
    if not condition:
        raise ValueError(message)


class Clip:
    def __init__(self, path, name, rate):
        d = self.model = json.loads(Path(path).read_bytes())
        check(d["meta"]["model_format"] == "free", "Expected Generic Model")
        groups = {g["uuid"]: g for g in d["groups"]}
        items = self.items = {b["uuid"]: b for b in d["groups"] + d["elements"]}
        check(len(items) == len(d["groups"]) + len(d["elements"]), "Duplicate UUID")
        check(all(b["type"] == "cube" and not b.get("inflate") and not b.get("rescale")
                  for b in d["elements"]), "Only plain cubes supported")
        check(all(not any(g.get("rotation", ZERO)) for g in groups.values()),
              "Use live playback for rotated rest bones")
        matches = [a for a in d["animations"] if a["name"] == name]
        check(len(matches) == 1, "Expected one clip with this exact name")
        a = self.clip = matches[0]
        check(not any(a.get(k) for k in ("anim_time_update", "start_delay", "loop_delay", "blend_weight")),
              "Playback expressions require live review")
        self.rate = rate
        self.last = round(a["length"] * rate)
        check(rate > 0 and self.last > 0 and abs(self.last-rate*a["length"]) < .001,
              "Duration must span whole sample intervals")
        self.tracks = {}
        self.warnings = []
        if a.get("snapping") != rate:
            self.warnings.append(f"Clip snapping differs from sample rate {rate}")
        for uid, animator in a["animators"].items():
            if not animator.get("keyframes"):
                continue
            check(uid in groups and animator.get("type") == "bone" and
                  not animator.get("rotation_global") and not animator.get("quaternion_interpolation"),
                  f"Unsupported or missing animator {uid}")
            channels = self.tracks[uid] = {}
            for key in sorted(animator["keyframes"], key=lambda k: k["time"]):
                ch, t, mode = key["channel"], key["time"], key["interpolation"]
                check(ch in ("rotation", "position", "scale") and mode in ("linear", "step"),
                      f"Use live playback for {ch} / {mode}")
                check(len(key["data_points"]) == 1, "Split key needs live playback")
                vec = np.array([float(key["data_points"][0][axis]) for axis in "xyz"])
                check(np.isfinite(vec).all() and 0 <= t <= a["length"], "Invalid key value or time")
                times, values, methods = channels.setdefault(ch, ([], [], []))
                check(not times or t > times[-1], "Duplicate key time")
                label = f"{groups[uid]['name']} {ch} at {t}s"
                if abs(t*rate - round(t*rate)) > .001:
                    self.warnings.append(f"Off grid: {label}")
                if ch == "rotation" and values and abs(vec-values[-1]).max() > 180:
                    self.warnings.append(f"Check long Euler arc: {label}")
                times.append(t)
                values.append(vec)
                methods.append(mode)
        self.order = []
        seen = set()

        def visit(nodes, parent):
            for node in nodes:
                nested = isinstance(node, dict)
                uid = node["uuid"] if nested else node
                check(uid in items and uid not in seen and nested == (uid in groups), "Invalid outliner")
                seen.add(uid)
                self.order.append((uid, parent, nested))
                if nested:
                    visit(node["children"], uid)
        visit(d["outliner"], None)
        check(seen == set(items), "Unattached element or group")

    def frame(self, tick, overlay=None, local_tick=0):
        transforms = {None: (np.eye(3), ZERO, True)}
        cubes = {}
        for uid, parent, nested in self.order:
            item = self.items[uid]
            matrix, offset, visible = transforms[parent]
            origin = np.asarray(item.get("origin", ZERO))
            channels = {k: value(v, tick/self.rate) for k, v in self.tracks.get(uid, {}).items()}
            if overlay is not None:
                for channel, track in overlay.tracks.get(uid, {}).items():
                    extra = value(track, local_tick / overlay.rate)
                    if channel == "scale":
                        channels[channel] = channels.get(channel, 1) * extra
                    else:
                        channels[channel] = channels.get(channel, ZERO) + extra
            local = rotation(channels.get("rotation", item.get("rotation", ZERO)))
            world = matrix @ (local * channels.get("scale", 1))
            shift = offset + matrix @ (origin + channels.get("position", ZERO)) - world @ origin
            show = visible and item.get("visibility", True)
            if nested:
                transforms[uid] = world, shift, show
            elif show:
                points = item["from"] + CORNERS * (np.asarray(item["to"]) - item["from"])
                cubes[uid] = points @ world.T + shift
        check(cubes, "No visible cubes")
        return cubes

    def cube_id(self, name):
        matches = [k for k, v in self.items.items() if v.get("type") == "cube" and v["name"] == name]
        check(len(matches) == 1, f"Expected one cube named {name}")
        return matches[0]
