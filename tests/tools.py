# SPDX-FileCopyrightText: 2026 midday34
# SPDX-License-Identifier: GPL-3.0-only
"""Exercise geometry, transition sampling and Java item routing on synthetic input."""
import json
from PIL import Image


def test_tools(skills, work, run):
    model = work / "test.bbmodel"
    cube = dict(uuid="c", name="box", type="cube", to=[1, 1, 1])
    cube["from"] = [0, 0, 0]
    clips = [dict(name=name, length=0.1, snapping=20, loop=mode, animators={})
             for name, mode in (("idle", "loop"), ("pulse", "once"))]
    data = dict(meta={"model_format": "free"}, groups=[dict(uuid="g", name="carrier")],
                elements=[cube], outliner=[dict(uuid="g", children=["c"])], animations=clips)
    model.write_text(json.dumps(data))
    scripts = skills / "blockbench-validation/scripts"
    report = run(scripts / "check.py", model, "idle")
    if "Loop endpoint max corner gap 0.00000" not in report:
        raise ValueError(report)
    check = (scripts / "check_transitions.py", model, "--base", "idle",
             "--overlay", "pulse", "--all-phases")
    report = run(*check)
    if "6 composed poses" not in report or "exit gap: 0.000000" not in report:
        raise ValueError(report)
    clips[1]["animators"]["g"] = dict(type="bone", keyframes=[
        dict(time=0, channel="position", interpolation="linear", data_points=[dict(x=1,y=0,z=0)])
    ])
    model.write_text(json.dumps(data))
    if "exit gap: 1.000000" not in run(*check):
        raise ValueError("Missed displaced overlay")

    root = work / "assets/example"
    for folder in ("items", "models", "textures"):
        (root / folder).mkdir(parents=True)
    (root / "items/test.json").write_text(json.dumps({"model": {
        "type": "minecraft:select", "property": "minecraft:custom_model_data",
        "cases": [{"when": "blue", "model": {"type": "model", "model": "example:blue"}}]}}))
    (root / "models/blue.json").write_text('{"textures":{"layer0":"example:blue"}}')
    item = (skills / "blockbench-item-model/scripts/check_item.py", work, "example:test",
            '{"strings":["blue"]}')
    if "blue.png" not in run(*item, expected=1):
        raise ValueError("Missed missing texture")
    Image.new("RGBA", (16, 16)).save(root / "textures/blue.png")
    run(*item)
