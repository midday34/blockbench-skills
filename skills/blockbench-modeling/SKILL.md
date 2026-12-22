---
name: blockbench-modeling
description: Shape or refine Blockbench geometry from references, including silhouettes, proportions, joints, pivot placement and cube budgets for static props and animated creatures.
---

# Shape and articulation

For direct requests apply [Blockbench scope and briefing](../blockbench/SKILL.md) once before work.

For reference builds make a [reference breakdown](references/shape.md#reference-breakdown) including material boundaries before blocking. For low-poly work allocate the agreed cube budget across assemblies. Before detail, measure the blockout against the agreed physical span and support plane. Show it at the silhouette checkpoint. Before UVs, repeat the reference comparison and the [construction checks](references/shape.md#construction-by-subject) on the detailed model. Run a [simplification pass](references/shape.md#simplification-pass) before the detailed review, even in autonomous mode. Reconcile the visible parts against the breakdown and fix omissions before showing the geometry at the next agreed checkpoint.

Check [Java item constraints](../blockbench-item-model/SKILL.md) or [ModelEngine rig constraints](../modelengine-animation/SKILL.md) before choosing geometry.

1. Establish scale, facing, ground, intended view and features to preserve. Read references for proportions and load paths. Distinguish perspective distortion from physical asymmetry.
2. Apply [short unique part names](../blockbench/references/projects.md#new-parts) from the blockout onward. Block the main volumes and negative spaces. Check at gameplay distance before adding surface detail. Use [shape and joint checks](references/shape.md) for difficult silhouettes, floating parts or dense assemblies.
3. Put pivots at working joints. Test the rest pose and motion extremes before committing UV space. Keep helper geometry separate.
4. Plan [UV islands](../blockbench-uv/SKILL.md) around assemblies. Keep seams off focal surfaces and distinguish mirrored parts from those needing unique wear. Preserve mapping during geometry revisions. Choose [paint](../blockbench-texturing/SKILL.md) for detail that stays flat. [Validate](../blockbench-validation/SKILL.md) attachments and occlusion from multiple views.

For a placeable prop check [player scale](references/shape.md#player-scale).
