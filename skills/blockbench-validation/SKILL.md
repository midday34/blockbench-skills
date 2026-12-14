---
name: blockbench-validation
description: Audit Blockbench models and animations for geometry, UV, contact, collision, timing and transition errors, or produce a fixed-camera preview of a supported cube clip.
---

# Validate the requested change

Keep audits read-only unless fixes were requested. Identify the intended file and reference state using [project handling](../blockbench/references/projects.md). Capture original warnings before interpreting the edited result.

1. For geometry inspect the hierarchy, pivots, world extents, backing surfaces and texture paths. Compare front, profile, rear and close-ups of the affected area.
2. For clips, watch real time first. Scrub critical events and review at reduced speed. Check support contacts, pairwise intersections, angular jumps and the exit pose. See [review protocol](references/review.md).
3. For supported files use the [offline checker and preview](references/offline.md). Fall back to live sampling for unsupported tracks and interpolation. Follow [R4 constraints](../modelengine-animation/SKILL.md) only for that target.
4. Report concrete observations with clip, tick, parts and measured deviation. Separate intentional overlaps, pre-existing issues, new defects and checks still requiring a runtime test.

For clip seams and overlays use [transition sampling](references/offline.md#transitions).
