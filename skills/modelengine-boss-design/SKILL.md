---
name: modelengine-boss-design
description: Stage readable boss poses, phase silhouettes, attack tells and recovery clips for ModelEngine models.
---

# Boss staging

Read the approved timings and camera constraints. Preserve established contact frames. Use [pose checks](references/encounter.md) and the [shot sheet](assets/ability.md) when planning variants. Coordinate [motion](../blockbench-animation/SKILL.md) with the [rig](../modelengine-animation/SKILL.md). Hand off exported clip IDs and visual cue ticks separately from server behavior.

For a combat library, group attacks by weapon, reach and readable tell. Specify entry stance, contact tick, recovery, cancellation and permitted follow-ups for each variant. Author a transition when chaining incompatible stances. Check each variation from the player's view and keep reaction variants from obscuring a committed strike.
