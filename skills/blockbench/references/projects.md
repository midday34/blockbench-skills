# Project handling

## Editor identity

Check which MCP operations the session exposes. Use the configured server and its matching desktop plugin. If the editor is unavailable, identify the affected operations and continue with supported file work. Consult local setup instructions when present. Do not start a guessed bridge or change connection settings automatically.

The desktop editor may use a different absolute path from the shell. Map the workspace explicitly. Check tab identity before reading selections or applying a patch. An example renderer fragment follows.

```js
if (Project.name !== params.name) throw Error("Unexpected active project");
if (params.path && Project.save_path !== params.path) throw Error("Unexpected file");
return {saved: Project.saved, tabs: ModelProject.all.map(p => p.name)};
```

With unsaved edits, compare the live state with disk. Preserve the live project before any reload. A disk snapshot alone misses unsaved work. Use the user's chosen file even when another version has a higher suffix. When a separate variant is requested, choose a fresh path, verify the copy and open that tab. A temporary baseline is independent of model versioning.

For mutations, include all affected elements, outliner, animations and texture bitmaps in the relevant Undo aspects. Refresh geometry and transforms after edits. Use explicit save destinations. Check that embedded textures remain embedded and referenced files still resolve.

## New parts

Prefer the active editor's constructors and add methods for new elements, groups, textures, animations and keys. Let Blockbench allocate IDs. Preserve IDs and references during revisions. When working offline, keep external JSON changes scoped, preserve unknown fields and validate the resulting references. Never regenerate IDs or fabricate editor history for appearance.

Give every new cube a short role in lower_snake_case, including small details. Use `frame` for one frame and `slat_1`, `slat_2`, `slat_3` for a series. Number from 1 in a stable spatial or assembly order. Avoid `cube`, `cube_1`, opaque counters and duplicate cube names across the project. Use a short qualifier such as `vent_frame` when needed. For additions choose a free suffix without renumbering existing parts. Check names after duplication and mirroring. Preserve existing labels, selector patterns, bone tags and external IDs unless renaming is in scope. Use UUIDs in the editor to disambiguate legacy duplicates. If a tool accepts only unique names, switch to UUID-based editor inspection.

## Native save check

For new work prefer the project codec for the final editable file. Treat external merges as candidates. When authorized to create scratch copies, open a duplicate in a separate tab and save it through the target editor version to another fresh path. Preserve relative asset layout and avoid writing through to shared textures. Guard each tab and path. Never reload the working tab to test a copy. For a read-only audit use existing files only.

Run the diff below on the candidate and the native copy, then [inspect the source](../../blockbench-validation/references/offline.md#project-source). Check tree order, pivots, geometry, UVs, texture bindings and pixels, key values, events and timing. Distinguish path changes and codec defaults from lost content. Resolve unexpected changes before using any candidate. Preserve the scoped original when a broad rewrite would affect unrelated data. If unavailable, report the native check as unverified. Keep scratch files out of the handoff.

## File checks

Use [project.py](../scripts/project.py) with Python 3. Run in the installed blockbench skill’s scripts directory. Use a fresh temporary directory. The shell example uses POSIX syntax. In PowerShell, create the temporary directory first and substitute absolute paths and the Python launcher.

```sh
work=$(mktemp -d)
python project.py snapshot "$model" "$work/base.bbmodel"
# After an authorized edit and save
python project.py diff "$work/base.bbmodel" "$model"
python project.py merge "$work/base.bbmodel" "$model" "$work/review.bbmodel" --clip walk
python project.py diff "$work/base.bbmodel" "$work/review.bbmodel"
```

The diff groups top-level collections by UUID, including record ordering. Inspect changed records for unintended rounding, name changes or deleted channels. Merge copies only named existing bone clips with matching IDs into the baseline. Use it for isolated animation edits when other changes are known serialization noise. It cannot infer intent, reconcile concurrent changes or transfer rig changes. For an edit to one track, compare that track and preserve unrelated keys explicitly.

Review the candidate and rerun checks. Before replacing an authorized target, verify that disk and editor still match the captured post-edit state. Never discard concurrent edits. If a reviewed candidate replaces the saved file, synchronize the clean editor tab before further edits and confirm the same clip and path. A stale tab can overwrite the correction.
