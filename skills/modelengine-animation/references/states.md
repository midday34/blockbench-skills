# Runtime playback

## Animation rules

- **20 fps.** Minecraft ticks 20×/s (0.05 s). Animation snapping = 20; keyframes on 0.05 s
  multiples and ≥ 0.05 s apart. This is the sampling grid. Start with meaningful poses and let interpolation fill the gaps. For IK, physics or complex constraints bake only the affected channels. When reducing keys, compare every tick including endpoints, world contacts, unwrapped turns, loop transitions and cue alignment at runtime speed. Preserve holds and script keys. Retain the original when equivalence cannot be verified.
- **Interpolation:** `linear`, `catmullrom`, `step`. **Bezier → read as linear**, don't use it.
- **Channels:** rotation / position / scale. **No MoLang** in values. Config
  `Process Empty Timeline` zeroes missing channels.
- **Loop modes:** `loop`, `once`, `hold`. **Override** = cancels lower-priority animations.
- Several animations play at once and are blended.
- **Default states — the animation NAME must be exactly this:**

| Name | Plays when | Loop | Override |
|---|---|---|---|
| `idle` | not moving | loop | no |
| `walk` | moving | loop | no |
| `jump_start` / `jump` / `jump_end` | jump phases | once / loop / once | yes |
| `spawn` | first spawn | once | yes |
| `death` | dies (stops all others) | hold | yes |

- For custom clips record the exact exported name, speed, duration, blend assumptions and cue ticks. Keep a tick-zero convention. For a cue at 1.2 s, record tick 24 at 20 Hz and unit speed.
- Inspect the last and first poses and both adjacent velocity samples. Angles differing by a full turn can describe the same pose. Preserve the intended direction between keys.
- For a freely running background layer use [layered motion](layered-motion.md). Flag any shared channels and test the actual export.
- Preserve existing instruction tracks when editing poses. Verify their timestamps after retiming and use live review when the sampler cannot evaluate them.

### IK (Blockbench 5.2+)
Null object with **IK Target** = chain end bone/locator, optional IK Source and Pole; animate
the null's position. Use `ik[...]_` tags for joint limits.


## Authoring clips

1. For a generated draft use `generate_animation {type, name}` — **always pass `name`** with the ModelEngine
   state name. Then inspect the generated tracks, `analyze_animation`, refine, `preview_animation`.
   The user decides when it's done.
2. Loop/override/snapping via `execute_script` (`new Animation({name, length, loop,
   override, snapping:20}).add(false)`; keys via `getBoneAnimator(group).addKeyframe({channel,
   time, interpolation, data_points:[{x,y,z}]})`).
3. Add tags at the end if they confuse detection; re-check `get_rig`/`list_animations`.
4. Save to the explicit path. For a requested deployment, check the blueprint, generated pack and runtime.
