---
name: blockbench-validation
description: Audit Blockbench project structure, part names, UVs and animation tracks, check geometry, contact, timing and transitions, or preview a supported cube clip.
---

# Validate the requested change

For direct requests apply [Blockbench scope and briefing](../blockbench/SKILL.md) once before work.

For handoff revisit the brief, latest feedback and relevant [stage checks](../blockbench/references/workflow.md). Inspect the saved result as if reviewing another modeller's work. Compare intended dimensions and support, working alignments, silhouette and materials to the agreed targets. Inspect whether a part can be found, moved and repainted independently where intended. Look for unexplained repetition, scattered islands, procedural noise and lost shading even when scripts report no warnings. For reference builds compare actual features with the [planned breakdown](../blockbench-modeling/references/shape.md#reference-breakdown). For low-poly work compare the final cube count with the agreed budget and identify any tradeoff. For paint verify the surface pass against the style exemplar and check the saved atlas against the [pixel review](../blockbench-texturing/references/materials.md#pixel-review), including both sides of repeated graphics. For authorized builds repair in-scope defects and repeat affected checks. For audits report them without edits. Separate observed results, chosen defaults, intentional exceptions and untested behavior.

Keep audits read-only unless fixes were requested. Identify the intended file and reference state using [project handling](../blockbench/references/projects.md). Capture original warnings before interpreting the edited result.

For new projects, handoff and external edits, run the [read-only project review](references/offline.md#project-source) on supported files. Compare with the baseline for revisions. Check the [native save](../blockbench/references/projects.md#native-save-check) when in scope.

For texture or UV work run the [atlas review](../blockbench-uv/references/audit.md) and compare the affected groups, sharing and frame dimensions. Report density range and median, peak axis ratio and spacing findings, including intentional exceptions and missing measurements. Distinguish an approximate density from a strict limit.

1. For geometry inspect the hierarchy, pivots, world extents, backing surfaces and texture paths. Compare front, profile, rear and close-ups of the affected area.
2. For clips, watch real time first. Scrub critical events and review at reduced speed. Check support contacts, pairwise intersections, angular jumps and the exit pose. See [review protocol](references/review.md).
3. For supported files use the [offline checker and preview](references/offline.md). Fall back to live sampling for unsupported tracks and interpolation. Follow [R4 constraints](../modelengine-animation/SKILL.md) only for that target.
4. Report concrete observations with clip, tick, parts and measured deviation. Separate intentional overlaps, pre-existing issues, new defects and checks still requiring a runtime test.

For clip seams and overlays use [transition sampling](references/offline.md#transitions).
