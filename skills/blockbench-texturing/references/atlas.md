# Atlas and painting techniques

## 1. New atlas pipeline

1. Geometry first. Texturing a model that still changes size wastes work (see §4).
2. `pack_uv` once for the whole model → `create_texture` (size so ~1 texel = 1 model px;
   a long item 42 px → 64×128 is enough) → `detail_cubes` with `finish: "pixel"` for the
   base materials → `paint_faces` for crisp details (screens, stripes, lenses, glints).
3. Check: `check_model` (untextured faces, out-of-bounds UVs), then close-up screenshots of
   every painted part. A whole-model view hides 1-texel defects; aim a custom camera
   (`screenshot_views` with `{position, target}`) at the part.
4. Use agreed palette checkpoints before polishing details.

## 2. UV rules (most texture bugs come from here)

- **Every face's UV rectangle must cover whole texels.** A cube 1.2 or 1.9 px thick gets
  a UV rect like `[0,50,5.5,51.2]`; the face then samples the edge of the next texel, which
  holds whatever was painted there before (old colours, a neighbour's island). Symptoms:
  "unfinished" bottom rows, grey/white scraps, stripes that will not go away.
- Fix for odd-sized cubes: give the face an integer rect (e.g. 6×2 for a 5.5×1.9 face).
  The slight stretch is invisible on flat or noisy colour. Faces that look alike may share
  one rect (both sides, all ends).
- Prefer model sizes in whole or half pixels for anything that gets a pattern.
- **Never `pack_uv` only some cubes** in a textured model — it lays the new islands over
  existing ones and can run past the texture size. Instead place faces with a first-fit
  script: build an occupancy grid from every face's `floor/ceil` rect, then scan for a free
  w×h block:
  ```js
  const t=Texture.all[0], W=t.width, H=t.height, occ=new Uint8Array(W*H);
  for (const c of Cube.all) for (const f in c.faces) { const u=c.faces[f].uv;
    const x0=Math.floor(Math.min(u[0],u[2])), x1=Math.ceil(Math.max(u[0],u[2]));
    const y0=Math.floor(Math.min(u[1],u[3])), y1=Math.ceil(Math.max(u[1],u[3]));
    for (let y=y0;y<y1;y++) for (let x=x0;x<x1;x++) occ[y*W+x]=1; }
  // then find the first (x,y) where a w×h block is all 0
  ```
- Face size for a cube: `s = c.size()` → north/south `[s0,s1]`, east/west `[s2,s1]`,
  up/down `[s0,s2]`.

## 3. detail_cubes vs hand painting

- `detail_cubes` is good for base materials (metal, plastic) with light, AO and bevels.
  Use `finish: "pixel"`. Rules match cube names by regex; first match wins.
- Its **border/lace patterns break on fractional faces** (cut-off frames). Paint framed
  panels, screens and stripes by hand.
- **Re-running `detail_cubes` on a cube erases hand painting on it.** Keep a list of
  hand-painted cubes in the project notes and exclude them (`cubes: [...]`).
- Names ending in `_glow`/`_core` are emissive by default (`glow_regex`). If a part stops
  glowing, rename it, or pass `glow_regex: "^$"`.
- For exact control write pixels directly: `ctx = Texture.all[0].canvas.getContext('2d')`,
  `fillRect`, then `t.updateChangesAfterEdit()` (fallback
  `t.updateSource(t.canvas.toDataURL())`) and `Canvas.updateAll()`.
  Respect mirrored UVs (`u[0] > u[2]`) when painting a pattern with a direction.

## 4. Changing geometry on a textured model

- **Moving a cube keeps its texture**: from/to/origin change, UV stays. Prefer moving.
- **Resizing** a cube: shrink each face rect from its UV origin to the new face size (fits
  inside the old island), then repaint that cube. Growing needs a new island (first-fit).
- After geometry changes re-run `detail_cubes` only on the changed, non-hand-painted
  cubes (the shading depends on geometry).

## 5. Colour

- Neighbouring materials must differ in lightness, not only in hue (dark grip vs mid body vs
  light scope).
- Build a ramp per material: shadow / base / light / highlight, plus in-between tones.
  To take colours from another model: read its embedded texture
  (`ModelProject.all.find(...).textures[0].img` → canvas → `getImageData`) and count the
  colours of the hue you need — works even if that project is not the active tab.
- **Pixel noise like the rest of the paint:** per face, row role (top row light, middle
  base, bottom row dark); each pixel shifts ±1 ramp step with probability ~0.3, biased
  darker toward the bottom; base pixels pick among 2–3 close variants; one highlight pixel
  on top rows. Seeded RNG so the pattern can be reproduced.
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
- **Better: put the animated parts on a second texture** (same size as the UV space, the
  rest transparent; faces keep their UV coords, only `face.texture` changes). The main
  texture stays static and editable with normal tools. Java item models allow several
  textures (`"0"`, `"1"`, `particle`) but share one UV space, so each frame of the second
  texture is full-size. Export only its `.mcmeta`.
- "Glowing" plasma reads best as a pulse from the centre of each face (intensity
  0→1→0 over the loop, +2 at the centre, +1 around, edges unchanged), not a moving band.
- Back up the static version first. After animating, every repaint must be applied to
  all frames — paint tools and `detail_cubes` write only what's on the canvas you edit.

## 6. Checklist before telling the user it is done

- [ ] No fractional UV rects on painted faces (or they map to integer rects).
- [ ] Close-ups of every hand-painted part show no stray texels.
- [ ] Review new `check_model` warnings and verify saved texture data.
- [ ] Hand-painted cubes and the colour palette recorded in the project journal when available.
