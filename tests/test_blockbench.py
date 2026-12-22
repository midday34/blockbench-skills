# SPDX-License-Identifier: GPL-3.0-only
"""CLI regressions for cube UVs and project source checks."""
import json
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILLS = Path(__file__).resolve().parents[1] / "skills"
UV = SKILLS / "blockbench-uv/scripts/audit_uv.py"
SOURCE = SKILLS / "blockbench-validation/scripts/review_source.py"


class WorkflowTests(unittest.TestCase):
    def test_routes_and_local_links(self):
        root = SKILLS / "blockbench"
        specialists = {SKILLS / name for name in (
            "blockbench-modeling", "blockbench-uv", "blockbench-texturing",
            "blockbench-animation", "blockbench-validation", "blockbench-item-model",
            "modelengine-animation", "modelengine-boss-design")}
        links = {}
        for folder in specialists | {root}:
            for page in folder.rglob("*.md"):
                links[page] = set()
                for url in re.findall(r"\]\(([^)\s]+)\)", page.read_text(encoding="utf-8")):
                    path = url.split("#")[0]
                    if not path or ":" in path:
                        continue
                    target = (page.parent / path).resolve()
                    self.assertTrue(target.is_file(), (page, url))
                    links[page].add(target)
        entry = root / "SKILL.md"
        for folder in specialists:
            self.assertIn(folder / "SKILL.md", links[entry])
            self.assertIn(entry, links[folder / "SKILL.md"])
        for name in ("briefing.md", "workflow.md"):
            self.assertIn(root / "references" / name, links[entry])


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

    def test_density_cap_checks_rotated_axes_and_mirrors(self):
        self.java["elements"].pop()
        part = self.java["elements"][0]
        part["to"] = [8, 4, 8]
        face = part["faces"]["north"]
        face.update(rotation=90, uv=[4, 0, 0, 8])
        args = ("--frame", "front=32x32", "--max-density", "2")
        report = self.check(self.java, *args)
        self.assertIn("measured axes=2 min density=2.0 max density=2.0 cap=2.0 excess axes=0", report)
        face["uv"] = [8, 0, 0, 4]
        report = self.check(self.java, *args)
        self.assertIn("median density=2.000", report)
        self.assertIn("U=4.0 > 2.0", report)
        self.assertIn("excess axes=1", self.check(self.java, *args, "--examples", "0"))

    def test_density_cap_requires_frame_and_valid_limit(self):
        self.assertIn("supply --frame", self.check(self.java, "--max-density", "2", expected=1))
        for value in ("0", "-1", "inf", "nan"):
            self.assertIn("positive and finite", self.check(self.java, "--max-density", value, expected=2))

    def test_density_cap_marks_degenerate_faces(self):
        self.bb["elements"][0]["to"][0] = 0
        report = self.check(self.bb, "--frame", "0=64x64", "--max-density", "4")
        self.assertIn("REVIEW unmeasured density", report)
        self.assertIn("measured axes=2", report)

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

    def test_axis_range_without_ceiling_or_examples(self):
        self.java["elements"].pop()
        self.java["elements"][0]["faces"]["north"]["uv"] = [16, 0, 0, 4]
        report = self.check(self.java, "--frame", "front=32x32", "--examples", "0")
        self.assertIn("min density=1.0 max density=4.0", report)
        self.assertIn("median density=2.000", report)
        self.assertIn("max axis ratio=4.000", report)
        self.assertNotIn("density excess", report)

    def test_default_spacing_per_slot(self):
        self.java["textures"]["side"] = "demo:item/other"
        self.java["elements"].append(cube("tab", "west", [8, 0, 12, 8], "#front"))
        args = ["--frame", "front=32x32"]
        report = self.check(self.java, *args)
        self.assertIn("spacing=1px pairs below=1", report)
        self.assertIn("spacing unavailable", report)
        self.assertIn("REVIEW padding", report)
        self.assertNotIn("REVIEW padding", self.check(self.java, *args, "--padding", "0"))

    def test_spacing_is_scaled(self):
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

    def test_equal_density_does_not_imply_connected_layout(self):
        model = self.bb
        model["textures"] = [{"width": 32, "height": 32}]
        model["outliner"][0]["children"].pop()
        model["elements"].pop()
        part = model["elements"][0]
        part["to"] = [2, 2, 2]
        sides = ("west", "north", "east", "south", "up", "down")
        for spacing, connected, components in [(2, 1, 1), (4, 0, 6)]:
            part["faces"] = {}
            for side, (col, row) in zip(sides, [(0,1), (1,1), (2,1), (3,1), (1,0), (1,2)]):
                x, y = col * spacing, row * spacing
                part["faces"][side] = {"uv": [x, y, x + 2, y + 2], "texture": 0}
            report = self.check(model, "--groups")
            self.assertIn("median density=2.000", report)
            self.assertIn("UV coverage=9.38%", report)
            self.assertIn(f"edge-connected={connected}/1", report)
            self.assertIn(f"edge components={components} ", report)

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
