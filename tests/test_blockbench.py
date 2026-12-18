# SPDX-License-Identifier: GPL-3.0-only
"""CLI regressions for cube UVs and project source checks."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILLS = Path(__file__).resolve().parents[1] / "skills"
UV = SKILLS / "blockbench-uv/scripts/audit_uv.py"
SOURCE = SKILLS / "blockbench-validation/scripts/review_source.py"


def cube(name, side, rect, texture):
    return {"name": name, "uuid": name, "from": [0, 0, 0], "to": [8, 8, 8],
            "faces": {side: {"uv": rect, "texture": texture}}}


class SourceTests(unittest.TestCase):
    def setUp(self):
        self.java = {"textures": {"front": "demo:item/plate", "side": "demo:item/plate"},
                     "elements": [cube("rim", "north", [0, 0, 8, 8], "#front"),
                                  cube("panel", "south", [4, 4, 12, 12], "#side")]}
        self.bb = {"meta": {"format_version": "4.9"}, "resolution": {"width": 16, "height": 16},
                   "textures": [{"width": 64, "height": 512}], "outliner": [
                       {"name": "body", "uuid": "b", "children": ["slat_1", "slat_2"]}],
                   "elements": [cube("slat_1", "north", [0, 0, 8, 8], 0),
                                cube("slat_2", "north", [8, 0, 0, 8], 0)]}

    def check(self, data, *flags, script=UV, expected=0):
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "test.json"
            original = json.dumps(data).encode()
            path.write_bytes(original)
            run = subprocess.run([sys.executable, "-B", script, path, *flags], capture_output=True, text=True)
            out = run.stdout + run.stderr
            self.assertNotIn("Traceback", out)
            self.assertEqual(run.returncode, expected, out)
            self.assertEqual(path.read_bytes(), original)
            return out

    def test_duplicate_resource_keys(self):
        out = self.check(self.java, "--frame", "side=64x64")
        for marker in ("partial", "faces=2 unique=2", "43.75%", "median density=4.000"):
            self.assertIn(marker, out)

    def test_alias_chain_and_default_namespace(self):
        self.java["textures"] = {"front": "#a", "a": "#b", "b": "item/plate", "side": "minecraft:item/plate"}
        self.assertIn("partial", self.check(self.java, "--frame", "front=64x64"))
        self.java["textures"]["b"] = "#front"
        self.assertIn("cycle", self.check(self.java, expected=1))

    def test_distinct_namespaces_and_missing_bindings(self):
        self.java["textures"]["side"] = "other:item/plate"
        self.assertNotIn("partial", self.check(self.java))
        del self.java["textures"]["side"]
        self.assertIn("unresolved locally", self.check(self.java))

    def test_conflicting_frame_dimensions(self):
        for key in ["side", "front"]:
            out = self.check(self.java, "--frame", "front=16x16", "--frame", key + "=64x64", expected=1)
            self.assertIn("conflicting", out)

    def test_physical_texels(self):
        uv = self.java["elements"][0]["faces"]["north"]["uv"]
        uv[0] = 3.25
        self.assertNotIn("fractional", self.check(self.java, "--frame", "front=64x64"))
        uv[0] = 3.125
        self.assertIn("fractional", self.check(self.java, "--frame", "front=64x64"))

    def test_mirrored_strip_and_frame_validation(self):
        self.assertIn("unknown", self.check(self.bb))
        out = self.check(self.bb, "--frame", "0=64x64", "--groups")
        for marker in ("opposite parity", "faces=2 unique=1", "body", "median density=4.000"):
            self.assertIn(marker, out)
        self.assertIn("does not fit", self.check(self.bb, "--frame", "0=64x52", expected=1))

    def test_spacing_is_opt_in_and_scaled(self):
        self.java["elements"][1]["faces"]["south"]["uv"] = [8.25, 0, 12, 8]
        args = ["--frame", "front=64x64"]
        self.assertNotIn("padding", self.check(self.java, *args))
        self.assertNotIn("padding", self.check(self.java, *args, "--padding", "1"))
        self.assertIn("padding", self.check(self.java, *args, "--padding", "2"))
        self.assertIn("frame", self.check(self.java, "--padding", "1", expected=1))

    def test_connected_faces_keep_flush_seams(self):
        faces = self.java["elements"][0]["faces"]
        faces["east"] = {"texture": "#front", "uv": [8, 0, 16, 8]}
        self.java["elements"].pop()
        self.assertNotIn("padding", self.check(self.java, "--padding", "2", "--frame", "front=64x64"))
        faces["east"]["uv"][0] = 8.25
        self.assertIn("REVIEW padding", self.check(self.java, "--padding", "2", "--frame", "front=64x64"))

    def test_source_names_and_dense_motion(self):
        for part in self.bb["elements"]:
            part["name"] = "cube_1"
        keys = [dict(time=i / 20, channel="rotation", data_points=[{"x": 1}]) for i in range(11)]
        self.bb["animations"] = [{"name": "turn", "uuid": "a",
                                  "animators": {"b": {"type": "bone", "keyframes": keys}}}]
        report = self.check(self.bb, script=SOURCE)
        for marker in ["duplicate cube name", "give cube a role", "dense track", "equal adjacent values"]:
            self.assertIn(marker, report)

    def test_nested_and_outside(self):
        self.java["elements"][1]["faces"]["south"]["uv"] = [1, 1, 2, 2]
        self.assertIn("nested", self.check(self.java))
        self.java["elements"][1]["faces"]["south"]["uv"] = [15, 15, 17, 17]
        self.assertIn("outside", self.check(self.java))

    def test_inline_and_separate_groups(self):
        self.bb["animations"] = [{"name": "open", "uuid": "a", "animators": {"b": {"type": "bone"}}}]
        self.assertNotIn("REVIEW", self.check(self.bb, script=SOURCE))
        self.bb["meta"]["format_version"] = "5.0"
        self.bb["groups"] = [{"name": self.bb["outliner"][0].pop("name"), "uuid": "b"}]
        self.assertNotIn("REVIEW", self.check(self.bb, script=SOURCE))
        self.bb["outliner"][0]["children"].append("ghost")
        self.assertIn("unresolved outliner", self.check(self.bb, script=SOURCE, expected=1))


if __name__ == "__main__":
    unittest.main()
