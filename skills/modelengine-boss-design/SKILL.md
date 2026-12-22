---
name: modelengine-boss-design
description: Stage readable boss poses, phase silhouettes, attack tells and recovery clips for ModelEngine models.
---

# Boss staging

For direct requests apply [Blockbench scope and briefing](../blockbench/SKILL.md) once before work.

For a new boss resolve player viewpoint, encounter scale, phase silhouettes, attack cues and any fixed gameplay timing during intake. Before detailing a phase, compare its neutral and warning poses from that viewpoint. Confirm that the player can distinguish the tell without relying solely on effects.

Read the approved timings and camera constraints. Preserve established contact frames. Use [pose checks](references/encounter.md) and the [shot sheet](assets/ability.md) when planning variants. Coordinate [motion](../blockbench-animation/SKILL.md) with the [rig](../modelengine-animation/SKILL.md). Hand off exported clip IDs and visual cue ticks separately from server behavior.

For a combat library, group attacks by weapon, reach and readable tell. Specify entry stance, contact tick, recovery, cancellation and permitted follow-ups for each variant. Author a transition when chaining incompatible stances. Check each variation from the player's view and keep reaction variants from obscuring a committed strike.
