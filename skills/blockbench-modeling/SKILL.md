---
name: blockbench-modeling
description: Shape or refine Blockbench geometry from references, including silhouettes, proportions, joints, pivot placement and cube budgets for static props and animated creatures.
---

# Shape and articulation

Use the [entry workflow](../blockbench/SKILL.md) for editor and file handling. Check [Java item constraints](../blockbench-item-model/SKILL.md) or [ModelEngine rig constraints](../modelengine-animation/SKILL.md) before choosing geometry.

1. Establish scale, facing, ground, intended view and features to preserve. Read references for proportions and load paths. Distinguish perspective distortion from physical asymmetry.
2. Apply [short unique part names](../blockbench/references/projects.md#new-parts) from the blockout onward. Block the main volumes and negative spaces. Check at gameplay distance before adding surface detail. Use [shape and joint checks](references/shape.md) for difficult silhouettes, floating parts or dense assemblies.
3. Put pivots at working joints. Test the rest pose and motion extremes before committing UV space. Keep helper geometry separate.
4. Plan [UV islands](../blockbench-uv/SKILL.md) around assemblies. Keep seams off focal surfaces and distinguish mirrored parts from those needing unique wear. Preserve mapping during geometry revisions. Choose [paint](../blockbench-texturing/SKILL.md) for detail that stays flat. [Validate](../blockbench-validation/SKILL.md) attachments and occlusion from multiple views.

For a placeable prop check [player scale](references/shape.md#player-scale).
