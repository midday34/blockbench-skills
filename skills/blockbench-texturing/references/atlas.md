# Atlas and painting techniques

## 1. New atlas pipeline

1. Settle the main shapes and joints. Follow the [UV workflow](../../blockbench-uv/SKILL.md) before paint. Preserve established seams, repeated islands and authored pixels. Review the atlas and assembly together.
2. Create textures at the planned physical frame size. Block in the global value and hue pattern across the assembled model. Check the major volumes at play distance.
3. Add material variation and focal details. Use close views for small marks, a native-resolution atlas view for clusters and a distant view for overall readability. Confirm any palette checkpoints.

## 2. UV checks

Check [physical texel boundaries and density](../../blockbench-uv/references/layout.md#measure-in-physical-texels) against one frame. For shared regions identify all consumers before painting. Isolate a face only when its art must diverge. For a seam inspect edge direction, face rotation and mirrored users.

## 3. detail_cubes vs hand painting

- `detail_cubes` is good for base materials (metal, plastic) with light, AO and bevels.
  Use `finish: "pixel"`. Rules match cube names by regex; first match wins.
- Its **border/lace patterns break on fractional faces** (cut-off frames). Paint framed
  panels, screens and stripes by hand.
- **Re-running `detail_cubes` on a cube erases hand painting on it.** Keep a list of
  hand-painted cubes in the project notes and exclude them (`cubes: [...]`).
- Names ending in `_glow`/`_core` are emissive by default (`glow_regex`). Check the pattern
  before painting. To disable automatic glow matching use `glow_regex: "^$"`. Preserve referenced names.
- Resolve the bound texture as `t` before writing pixels directly. `ctx = t.canvas.getContext('2d')`,
  `fillRect`, then `t.updateChangesAfterEdit()` (fallback
  `t.updateSource(t.canvas.toDataURL())`) and `Canvas.updateAll()`.
  Respect mirrored UVs (`u[0] > u[2]`) when painting a pattern with a direction.

## 4. Changing geometry on a textured model

- **Moving a cube keeps its texture**: from/to/origin change, UV stays. Prefer moving.
- After resizing, assess density and pattern distortion. Use the [revision workflow](../../blockbench-uv/references/layout.md#place-and-revise) when a remap is needed. Verify connected surfaces, shared marks and animated frames.
- Limit procedural shading passes to authorized regions. Protect handmade pixels on all users of shared UVs.

## 5. Colour

- Neighbouring materials must differ in lightness, not only in hue (dark grip vs mid body vs
  light scope).
- Build a ramp per material: shadow / base / light / highlight, plus in-between tones.
  To take colours from another model: read its embedded texture
  (`ModelProject.all.find(...).textures[0].img` → canvas → `getImageData`) and count the
  colours of the hue you need — works even if that project is not the active tab.
- Place related pixels in clusters following the form. Vary scale and contrast by material. Carry the main color transition through adjacent segments. Reserve fine isolated points for deliberate accents. Use the assembled object to check that no segment restarts the gradient.
- "Screens"/displays read best as a glowing gradient without a dark frame: light top
  rows, one bright glint pixel, darker bottom row; stripes as a gradient dark→light→dark.
- Glowing/emissive parts are an accent: keep them to one or two hues per model.

## 5b. Animated textures (glow, plasma, screens)

- Java: frames stacked vertically in ONE png; each frame = the full UV-space size (a 64×128
  texture with 8 frames → 64×1024). Blockbench detects `frameCount` itself; set
  `t.frame_time` (ticks). Export a `<name>.png.mcmeta`:
  `{"animation":{"frametime":3,"width":64,"height":128}}` (width/height needed for
  non-square frames). The model JSON doesn't change.
- Build frames in a script: copy the base image into every frame, then change only the
  animated regions by **shifting each pixel along its colour ramp** (keeps the noise):
  a bright band moving along a part (+2 at the centre, +1 next to it), a scanline + a few
  seeded −1 blips for screens, a pulse along strips. Moving things should flow the way the
  part works (energy rising from a base, pulse toward a tip); north faces have
  u running toward −X, so reverse the direction there.
  **Verify direction on a mid-loop frame from both sides** (the trail must be behind the
  moving pixel); a single symmetric frame can't show direction.
- Tiny screens (≈5×3): random flicker pixels read as dead pixels. Use one readable motion
  instead — an oscilloscope spike running along a 1-px line (spike, dip, afterglow), a
  charge bar, a sweep. Sync its peak with other glowing parts.
- Preview a frame: `t.currentFrame = n; TextureAnimator.update([t])`, then screenshot.
  Restore the previous preview frame after inspection.
- When supported, consider a separate animated texture (same size as the UV space, the
  rest transparent; faces keep their UV coords, only `face.texture` changes). The main
  texture stays static and editable with normal tools. Java item models allow several
  textures (`"0"`, `"1"`, `particle`) but share one UV space, so each frame of the second
  texture is full-size. Export only its `.mcmeta`.
- "Glowing" plasma reads best as a pulse from the centre of each face (intensity
  0→1→0 over the loop, +2 at the centre, +1 around, edges unchanged), not a moving band.
- Back up the static version first. After animating, every repaint must be applied to
  all frames — paint tools and `detail_cubes` write only what's on the canvas you edit.

## 6. Checklist before telling the user it is done

- [ ] Physical texel edges verified on each painted layer and frame.
- [ ] Close-ups of every hand-painted part show no stray texels.
- [ ] Review new `check_model` warnings and verify saved texture data.
- [ ] Hand-painted cubes and the colour palette recorded in the project journal when available.
