---
name: blockbench
description: Start a new Blockbench model, clarify a redesign, coordinate geometry through painting and handoff, inspect a project or scope a targeted edit using MCP or offline tools.
---

# Blockbench entry point

Read the request, workspace instructions and current project notes. For live inspection start with `get_status`. Inspect the actual references, approved variant and applicable art direction before choosing a design.

- Discussion or audit → stay read-only. Report findings without fixing them.
- Focused change → resolve only consequential ambiguity, preserve unrelated work and check the affected stages. Do not restart intake on each follow-up.
- New model or substantial redesign → follow [briefing](references/briefing.md) before creating a tab, writing project files or editing. Resolve intended use, format, physical scale, detail level, design and deliverable. For low-poly builds agree on an approximate cube budget or accept explicit delegation. For textured builds settle the density target or hard limit before shaping. Ask about missing consequential choices together and wait for answers before dependent work. Include a separate review mode question in this round even when the design brief is complete, unless the user already chose or delegated a mode or specified checkpoints.

## Choose a workflow

Read every applicable skill below before planning its work. A link alone does not load instructions. Reuse instructions already in context. On a direct specialist call return here once for scope and sequencing. Revisit the selection if the brief changes.

- Shape, proportions, joints or reference analysis → [modeling](../blockbench-modeling/SKILL.md).
- Java item format, display or resource pack → [items](../blockbench-item-model/SKILL.md).
- Unwrapping, atlas layout, UV overlap or density → [UVs](../blockbench-uv/SKILL.md).
- Materials, painting or glow → [texturing](../blockbench-texturing/SKILL.md).
- Poses, action timing or separation of parts → [animation](../blockbench-animation/SKILL.md).
- ModelEngine R4 rig, hitboxes, states or IK → [runtime animation](../modelengine-animation/SKILL.md).
- Geometry audit, playback checks or GIF → [validation](../blockbench-validation/SKILL.md).
- Boss silhouettes, phase changes or attack cues → [boss staging](../modelengine-boss-design/SKILL.md).

## Run the build

For a new painted model combine modeling, UVs, texturing and validation with the target format skill when applicable. Add motion and boss skills only where relevant. For reference builds make a [reference breakdown](../blockbench-modeling/references/shape.md#reference-breakdown) before the first cube. Plan rig and display constraints before shaping. Summarize the resolved brief, assumptions, stages and review points before building.

Follow the [stage checks](references/workflow.md) in order for applicable work. Compare matched reference views at blockout, detailed geometry and final paint. Map material boundaries during reference analysis and simplify geometry before showing detailed work. Verify UV organization and density, inspect the chosen style model and atlas before painting, then refine material surfaces and review small motifs at actual resolution before handoff. Correct in-scope defects and repeat affected checks. Record intentional exceptions and unavailable checks separately.

Offer collaborative (recommended), autonomous and step-by-step review. Honor changes mid-task. In collaborative mode show the silhouette, detailed geometry and base colors separately when applicable. At each review present the actual result, ask for feedback and wait before advancing. Follow a user request for autonomous work or different checkpoints. In every mode recheck the saved result against the brief using [validation](../blockbench-validation/SKILL.md).

## Choose the available mode

Discover the tools in this session. For live work check the editor connection below. When MCP is absent or disconnected, use [offline checks](../blockbench-validation/references/offline.md), plain JSON inspection or planning as appropriate. Confirm dependencies in the actual interpreter. Report missing live checks. A saved file may differ from the open tab.

## Editor and file handling

1. Call `get_status` before using the live editor. Inspect the active tab, path, format and unsaved state. Consult the relevant MCP guide for the operation. For connection or version issues use [project handling](references/projects.md).
2. Respect explicit in-place edits, copies and approved variants. Before changing an existing file, capture a fresh baseline. Start every `execute_script` with a `Project.name` guard and check the save path for existing files. Wrap changes in Undo.
3. For new parts use the [native creation and naming conventions](references/projects.md#new-parts). Preserve approved aspects. On a new build, resolve format and silhouette, test joints, then [plan the UV layout](../blockbench-uv/SKILL.md) before painting. For revisions, work directly on the requested part. Honor agreed visual checkpoints.
4. Inspect changed views or motion, compare warnings against the baseline, save to the intended explicit path and verify the actual file. For new projects or external JSON edits, [check a native save on a copy](references/projects.md#native-save-check) when available. See [snapshot, diff and selective merge](references/projects.md#file-checks) when serialization affects unrelated data.
5. Record durable decisions, target file, outstanding review and test coverage in the existing project notes when maintaining a project. For a requested new journal, adapt the [template](assets/project-journal.md) in the user workspace. Mark user decisions with `user:`. Distinguish preview, export and in-game verification. Only produce requested deliverables.
