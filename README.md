# Blockbench Skills for Codex

Eight skills for planning, building and reviewing Blockbench projects. Start with `$blockbench` or choose a specialist from the [skill map](skills/README.md).

1. Extract the full ZIP and open the extracted folder.
2. Follow [INSTALL.md](INSTALL.md) to install the skills into one project or your user account.
3. Start a new Codex session in the target project and try a read-only request.

```text
$blockbench Review the silhouette and animation timing of my saved model. Do not edit anything.
```

| Mode | What you need |
|---|---|
| Planning, art direction and boss staging | Codex with the skills installed |
| Snapshot, diff and scoped clip merge | Python 3.10+ and a plain JSON project |
| Offline motion checks and GIF previews | Python with [optional dependencies](requirements.txt) and a [supported cube clip](skills/blockbench-validation/references/offline.md) |
| Live editing and editor screenshots | Blockbench desktop, a compatible plugin and an MCP server registered in Codex |

The package provides instructions and helpers. It includes no editor, MCP server, plugins, credentials, project assets or game runtime. You can use [the journal template](skills/blockbench/assets/project-journal.md) in your own workspace. No preset workspace layout is required.

See [release history](CHANGELOG.md). Keep the extracted folder for the installer, environment check and dependency list.

## Licensing

[Original project](https://github.com/midday34/blockbench-skills) by [midday34](https://github.com/midday34).

- Skill text, documentation, templates and metadata use [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt).
- Python and JavaScript source files use [GPL-3.0-only](LICENSES/GPL-3.0-only.txt).

Commercial use and resale are allowed under the applicable terms. Independent work created with the tools can be sold without crediting this project. See [license scope](LICENSE) and [suggested attribution](NOTICE).
