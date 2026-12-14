---
name: blockbench-item-model
description: Build and export static Minecraft Java Block/Item models, tune display slots and verify resource pack paths and item definitions.
---

# Java item workflow

Follow [project handling](../blockbench/SKILL.md). Establish client version, namespace, intended slots, dimensions and orientation. For a prop held by an animated mob, keep its item file separate from the [rig attachment](../modelengine-animation/SKILL.md).

1. Apply the [format constraints](references/java.md) before [shaping](../blockbench-modeling/SKILL.md). Check actual rotated extents and flat faces.
2. Preserve existing [UVs and materials](../blockbench-texturing/SKILL.md) when adjusting display alone.
3. Preview requested [display slots](references/java.md#display-settings) in context. Verify the grip and GUI silhouette independently.
4. For requested [pack export](references/java.md#export-to-a-resource-pack), resolve the item definition against the target version. Parse exported JSON, resolve all texture IDs and [check](../blockbench-validation/SKILL.md) the rendered result.

For item definitions, string selectors and asset resolution use [item routing](references/routing.md).
