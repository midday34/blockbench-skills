---
name: modelengine-animation
description: Rig and animate Generic Model mobs for ModelEngine R4 exports, including bone tags, hitboxes, states, tick alignment and constrained limbs.
---

# ModelEngine R4 animation

For direct requests apply [Blockbench scope and briefing](../blockbench/SKILL.md) once before work.

For a new rig, map required states, gameplay contacts, attachments, hitboxes and moving supports before geometry. Verify pivot travel on the blockout before assigning UV space. Check exported names against any existing integrations and distinguish untested runtime assumptions.

Confirm the runtime version, model ID, forward direction and units. This pipeline assumes Generic Model, forward −Z, character right +X and 16 model pixels per block.

- For rig changes use [format limits and bone tags](references/rig.md). Audit parents and pivots, cube rotations, helper visibility and attachment names. Inspect downstream animation and skill references before renaming bones.
- For clip work use [states and playback](references/states.md) and [motion design](../blockbench-animation/SKILL.md). Use 20 ticks per second for this pipeline. Check loop, override, exact event ticks and transitions under blending.
- For coordinate conversions use [editor recipes](references/editor.md). For planted limbs, carried objects and two-handed grabs use [contact solving](references/contacts.md) and [the IK helper](references/ik.md).
- For moving supports and release physics use [secondary motion](../blockbench-animation/references/secondary.md). For attack staging use [boss poses](../modelengine-boss-design/SKILL.md).

[Validate](../blockbench-validation/SKILL.md) the saved clip and record gameplay assumptions. Treat editor playback, blueprint import and in-game behavior as separate checks.

For continuous loops under an action use [layered motion](references/layered-motion.md).

For related creatures keep a shared bone hierarchy, attachment names and clip interface where the anatomy permits. Map variants by stable bone roles, resolve each project's own IDs and account for different proportions. Test the smallest and largest variants for planted feet, held props, extremes and default state transitions. Document exceptions for the server configuration.
