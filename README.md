<h1 align="center">Blockbench Skills for Codex</h1>

<p align="center">Build, texture and animate Minecraft models with Codex.</p>

<p align="center">
  <a href="https://github.com/midday34/blockbench-skills/actions/workflows/validate.yml"><img alt="Validation status" src="https://github.com/midday34/blockbench-skills/actions/workflows/validate.yml/badge.svg?branch=main"></a>
  <a href="#skills"><img alt="9 Codex skills" src="https://img.shields.io/badge/Codex-9%20skills-2375bf?style=flat-square"></a>
  <a href="INSTALL.md"><img alt="Python installer requires Python 3.10 or later" src="https://img.shields.io/badge/offline%20installer-Python%203.10%2B-425466?style=flat-square"></a>
  <a href="#licensing"><img alt="Content under CC BY-SA 4.0" src="https://img.shields.io/badge/content-CC%20BY--SA%204.0-27765b?style=flat-square"></a>
  <a href="#licensing"><img alt="Code under GPL version 3 only" src="https://img.shields.io/badge/code-GPL--3.0--only-27765b?style=flat-square"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#skills">Skills</a> ·
  <a href="INSTALL.md">Installation guide</a> ·
  <a href="https://github.com/midday34/blockbench-skills/blob/main/CONTRIBUTING.md">Contributing</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

Start with `$blockbench` to choose a workflow for your model. You can review a saved `.bbmodel` offline, work in the live Blockbench editor, or check a Java resource pack before handing it off.

## Quick start

From your **target project** directory, use the [skills CLI](https://skills.sh/docs/cli) with Node.js 22.20+ and npm. The first command lists the skills. The second installs the complete collection for Codex without prompting for individual skills.

```sh
npx skills@1.11.0 add midday34/blockbench-skills --list
npx skills@1.11.0 add midday34/blockbench-skills --project --agent codex --skill "*" --yes
```

All nine skills link to other skills in the collection. Install the full set to keep those references working. Back up local edits before using `--yes`. See [CLI options and updates](INSTALL.md#skills-cli) for other agents, selective installation and removal.

**Prefer a local install?** Download the repository or release archive and follow the [Python installer](INSTALL.md#scripted-installation) or [manual instructions](INSTALL.md#manual-installation-without-python). These options work without Node.js.

Start a **new Codex session** in that project. Try a read-only request first.

```text
$blockbench Review my saved model. Check the pivots and find any visible
jump where the idle loop repeats. Report the parts and ticks involved.
Leave the file unchanged.
```

## Skills

| Skill | When to use it |
| --- | --- |
| [`$blockbench`](skills/blockbench/SKILL.md) | Identify the working model, choose a workflow and keep edits scoped to the requested parts. |
| [`$blockbench-modeling`](skills/blockbench-modeling/SKILL.md) | Translate references into proportions, silhouettes, joints and in-game scale. |
| [`$blockbench-uv`](skills/blockbench-uv/SKILL.md) | Plan cube islands and inspect shared UVs, texel density, overlap and padding. |
| [`$blockbench-texturing`](skills/blockbench-texturing/SKILL.md) | Paint materials and align colors and highlights across connected cubes. |
| [`$blockbench-item-model`](skills/blockbench-item-model/SKILL.md) | Adjust Java item display transforms and trace model selectors to texture files. |
| [`$blockbench-animation`](skills/blockbench-animation/SKILL.md) | Stage character poses, mechanical motion and secondary movement. |
| [`$modelengine-animation`](skills/modelengine-animation/SKILL.md) | Prepare ModelEngine R4 rigs, hitboxes, layered clips and inverse kinematics. |
| [`$modelengine-boss-design`](skills/modelengine-boss-design/SKILL.md) | Make attack cues, contact poses and phase changes readable from the player's viewpoint. |
| [`$blockbench-validation`](skills/blockbench-validation/SKILL.md) | Review project structure and geometry, measure clip transitions and render fixed-camera GIF previews. |

## Working with models

| Task | Requirements |
| --- | --- |
| Plan a model or review a pose | Codex with the skills installed |
| Compare saved revisions or merge selected clips | Python 3.10+ and a plain JSON project. See [file handling](skills/blockbench/references/projects.md#file-checks). |
| [Review project structure](skills/blockbench-validation/references/offline.md#project-source) or [audit UVs](skills/blockbench-uv/references/audit.md) | Python 3.10+ and a plain JSON Blockbench 4.x or 5.x project. The UV audit also supports explicit Java model faces. |
| Measure motion or render a GIF | A supported Blockbench 5 Generic Model with plain cubes. Motion checks use NumPy. GIFs also use Pillow. See [offline setup](INSTALL.md#optional-offline-tools). |
| Edit the open model or capture editor screenshots | Blockbench desktop, a compatible plugin and a Model Context Protocol (MCP) server connected to Codex. See [live setup](INSTALL.md#optional-live-editor-connection). |

**Which revision gets reviewed?** Offline tools read the saved file. If the editor has unsaved changes, use the live connection to inspect them or save the intended revision first.

For a looping mechanism, the [transition checker](skills/blockbench-validation/references/offline.md#transitions) can sample an action starting at every tick of the background loop. It reports gaps and changes in corner velocity. Confirm blending and timing in the target runtime.

## Related project

See [Mythic Skills](https://github.com/midday34/mythic-skills) for binding an exported model to server events. Each collection installs independently.

## Licensing

[Original project](https://github.com/midday34/blockbench-skills) by [midday34](https://github.com/midday34).

- Skill text, documentation, templates and metadata use [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt).
- Python and JavaScript source files use [GPL-3.0-only](LICENSES/GPL-3.0-only.txt).

Commercial use and resale are allowed under the applicable terms. Independent work created with the tools can be sold without crediting this project. See [license scope](LICENSE) and [suggested attribution](NOTICE).
