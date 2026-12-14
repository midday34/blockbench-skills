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
