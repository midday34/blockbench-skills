# Offline tools

Run in the scripts directory next to this skill’s SKILL.md. Set `model` to an absolute file path and `work` to a fresh output directory. Substitute the appropriate Python launcher for your environment. Use Python 3 with NumPy. GIF rendering also needs Pillow. The input variable is an absolute path to a saved project. Use actual cube names and clip IDs from that file.

```sh
python -B check.py "$model" walk
python -B check.py "$model" attack --pair palm torso --plant heel 0 8
python -B preview.py "$model" attack "$work/action.gif" --yaw 15
python -B preview.py "$model" attack "$work/contact.gif" --ticks 5 15 --slow 3
```

[check.py](../scripts/check.py) measures minimum Y over visible cubes including the endpoint. Use repeatable `--exclude CUBE` for floor-only exclusions, `--pair A B` for specific collision pairs and `--plant CUBE START END` for maximum corner drift across an inclusive rigid support interval. A rolling foot needs a separate contact-point check. Zero-volume faces are skipped for penetration. The report measures geometry regardless of painted transparency. Values are in model units. Compare to the approved baseline and intended contacts. A successful command means sampling completed.

[preview.py](../scripts/preview.py) fits a fixed camera to the selected time range. It samples from START through END minus one, defaulting to the full clip. Use a fresh output path. GIF timing rounds to centiseconds. Inspect extreme debris travel if the figure looks small. The preview approximates UV orientation, two-sided surfaces, lighting and emissive colors. Use embedded static PNGs, indexed per-face UVs and hard alpha. Verify appearance in the editor.

Both use [sample.py](../scripts/sample.py) for separate group records in Blockbench 5 Generic Model JSON, visible plain cubes, zero bone rest rotation and local numeric linear or step keys. Default rate is 20 samples per second. Set `--rate` for other sample grids. Use manageable clip ranges for previews. The sampler holds endpoint values outside each channel's key range. It excludes runtime constraints, animation blending, script effects and engine behavior. For unsupported files, curves, expressions, animated textures or discrepancies, inspect the live editor. Never rewrite a source clip to satisfy a preview limitation.

## Transitions

Run [check_transitions.py](../scripts/check_transitions.py) with the sampler requirements above.

```sh
python -B check_transitions.py "$model" --base windup --next release
python -B check_transitions.py "$model" --base idle --overlay open --phase 5 --pair rim lens
python -B check_transitions.py "$model" --base idle --overlay open --all-phases
```

A cut compares coincident endpoints and one-sided first and second differences of the same visible cube corners. Units are model units per sample and per sample squared. Curved motion can produce nonzero differences. Inspect outliers at the named tick, including direction and unwrapped angular speed on the source tracks. The report measures geometry, so a hidden bone turn may go undetected.

Overlays use local tracks on independent channels. Shared positions require explicit `--add-position` to assume vector addition. Shared rotation or scale is unsupported. Compare each seam to the moving loop at the matching phase. The sweep samples the entire height envelope and only the requested collision pairs. It cannot certify all clearances or emulate engine priorities, interpolation between samples or blending.
