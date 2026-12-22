---
name: blockbench-item-model
description: Build and export static Minecraft Java Block/Item models, tune display slots and verify resource pack paths and item definitions.
---

# Java item workflow

For direct requests apply [Blockbench scope and briefing](../blockbench/SKILL.md) once before work.

Resolve Java item use and scale before creating geometry. For source-only work defer namespace and pack decisions until needed. Check model-space bounds separately from display transforms. Inspect grip alignment and clipping in the intended hand before refining small details. Recheck after conversion or resizing.

Establish applicable client version, intended slots, dimensions and orientation. For a prop held by an animated mob, keep its item file separate from the [rig attachment](../modelengine-animation/SKILL.md).

1. Apply the [format constraints](references/java.md) before [shaping](../blockbench-modeling/SKILL.md). Check actual rotated extents and flat faces.
2. Preserve existing [UVs](../blockbench-uv/SKILL.md) and [paint](../blockbench-texturing/SKILL.md) when adjusting display alone.
3. Preview requested [display slots](references/java.md#display-settings) in context. Verify the grip and GUI silhouette independently.
4. For requested [pack export](references/java.md#export-to-a-resource-pack), resolve the item definition against the target version. Compare the runtime model with the native Java export, accounting for intentional pack edits to paths and metadata. Keep the editable project separate. Parse exported JSON, resolve all texture IDs and [check](../blockbench-validation/SKILL.md) the rendered result.

For item definitions, string selectors and asset resolution use [item routing](references/routing.md).

For display-only variants such as aiming or running, consider one geometry parent and small models overriding display slots. Resolve the effective parent chain, inherited texture aliases, left and right hand settings and item state routing on the target client. For explicit Java face UVs use the [16-unit conversion](../blockbench-uv/references/layout.md#measure-in-physical-texels) with the actual frame size. Check inherited geometry on the parent.
