---
name: blockbench-animation
description: Stage or revise Blockbench character and mechanism motion, especially weight transfer, readable attacks, pose adaptation, recoil, secondary motion and breakaway parts.
---

# Stage the action

For direct requests apply [Blockbench scope and briefing](../blockbench/SKILL.md) once before work.

Before refining curves, compare the key poses against the intended action at normal speed and verify planted supports. For a sequence, test one representative clip through recovery before propagating timing. Recheck the edited clip in context after blending.

Identify the event the viewer should perceive, the applied force and the supports. Preserve approved timing or discuss a gameplay change when moving a contact affects integration.

- For reference poses, stiff movement or weak attacks, use [posing and timing](references/motion.md).
- For props, falling pieces and transformations, use [secondary motion](references/secondary.md).
- For R4 clip settings, tick sampling and IK, use [ModelEngine animation](../modelengine-animation/SKILL.md).

Start with editable poses and choose interpolation per channel. Add breakdowns where spacing, contact or rotation direction needs control. Bake only channels that require sampled motion, preserving the editable source separately from the runtime output. Before simplifying a track compare all affected samples, holds, seams and event times against the original. Equal values can define an intentional pause.

Block the loaded pose, contact or release, follow-through and exit. Give the viewer time to read the cue. Review the silhouette at normal speed and [check](../blockbench-validation/SKILL.md) the contacts frame by frame. Use a fixed camera when comparing revisions.

For interactive devices, spinning assemblies and event timing use [mechanisms](references/mechanisms.md).

For a family of variants, define shared clip names, entry poses and exit poses. For sustained actions consider separate entry, loop and exit clips. Test transitions at different loop phases and recheck contacts and silhouettes for each body shape.
