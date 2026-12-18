---
name: blockbench
description: Route a Blockbench project brief, inspect an existing model, choose the correct working file and manage scoped edits with live MCP or offline file tools.
---

# Blockbench entry point

Read the request and any existing project notes. Consult workspace instructions for local paths, connection details and project records when available. Identify the asset, requested operation, target runtime and approved constraints. For discussion or inspection, keep the project read-only. Ask together only for missing decisions that materially affect the result.

## Choose a workflow

- Shape, proportions, joints or reference analysis → [modeling](../blockbench-modeling/SKILL.md).
- Java item format, display or resource pack → [items](../blockbench-item-model/SKILL.md).
- Unwrapping, atlas layout, UV overlap or density → [UVs](../blockbench-uv/SKILL.md).
- Materials, painting or glow → [texturing](../blockbench-texturing/SKILL.md).
- Poses, action timing or separation of parts → [animation](../blockbench-animation/SKILL.md).
- ModelEngine R4 rig, hitboxes, states or IK → [runtime animation](../modelengine-animation/SKILL.md).
- Geometry audit, playback checks or GIF → [validation](../blockbench-validation/SKILL.md).
- Boss silhouettes, phase changes or attack cues → [boss staging](../modelengine-boss-design/SKILL.md).

## Choose the available mode

Discover the tools in this session. For live work check the editor connection below. When MCP is absent or disconnected, use [offline checks](../blockbench-validation/references/offline.md), plain JSON inspection or planning as appropriate. Confirm dependencies in the actual interpreter. Report missing live checks. A saved file may differ from the open tab.

## Editor and file handling

1. Call `get_status` before using the live editor. Inspect the active tab, path, format and unsaved state. Consult the relevant MCP guide for the operation. For connection or version issues use [project handling](references/projects.md).
2. Respect explicit in-place edits, copies and approved variants. Before changing an existing file, capture a fresh baseline. Start every `execute_script` with a `Project.name` guard and check the save path for existing files. Wrap changes in Undo.
3. For new parts use the [native creation and naming conventions](references/projects.md#new-parts). Preserve approved aspects. On a new build, resolve format and silhouette, test joints, then [plan the UV layout](../blockbench-uv/SKILL.md) before painting. For revisions, work directly on the requested part. Honor agreed visual checkpoints.
4. Inspect changed views or motion, compare warnings against the baseline, save to the intended explicit path and verify the actual file. For new projects or external JSON edits, [check a native save on a copy](references/projects.md#native-save-check) when available. See [snapshot, diff and selective merge](references/projects.md#file-checks) when serialization affects unrelated data.
5. Record durable decisions, target file, outstanding review and test coverage in the existing project notes when maintaining a project. For a requested new journal, adapt the [template](assets/project-journal.md) in the user workspace. Mark user decisions with `user:`. Distinguish preview, export and in-game verification. Only produce requested deliverables.
