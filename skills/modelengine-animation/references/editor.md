# Blockbench scripting recipes


- Start with the [project guard](../../blockbench/references/projects.md). Renderer scripts can return a Promise. Avoid assuming that Node modules are available. For authorized writes use `Blockbench.writeFile(path, {content, savetype:'text'}, callback)` or `savetype:'image'` with a PNG data URL. Create parent folders first and use paths understood by the editor host.
- For an authorized copy, compile the current project, write to a fresh path, open the copy and confirm the active tab and path.
- For an authorized format conversion, test `Formats.free.convertTo()` on a temporary snapshot and compare geometry and UVs before committing the change.
- **Illegal cube rotation fix = wrapper bone**: new Group at `cube.origin` with
  `rotation = cube.rotation`, move the cube in, cube rotation → 0. Exact geometry and UV.
  Do NOT use `cube.roll()` on box-UV cubes; never restore a cube with `extend(saveCopy)` alone.
- **Turning a whole model** (e.g. built facing +X): per cube `box_uv=false` (keeps face UVs),
  rotation → 0, `cube.roll(axis, steps, [0,0,0])`, translate from/to, origin = M·o,
  rotation = Euler(M·R·M⁻¹, 'ZYX'). Verify all 8 vertices against M·old with a tolerance
  (0.02 px), not exact strings.
- **Measure geometry by vertices**, never `Box3.setFromObject` (it includes stale helper
  children like the selection outline): `pos = c.mesh.geometry.attributes.position;
  v.fromBufferAttribute(pos,i); c.mesh.localToWorld(v)`. After edits call
  `preview_controller.updateTransform/updateGeometry`; after `Timeline.setTime(t);
  Animator.preview()` call `scene.updateMatrixWorld(true)`.
- **Joint points from geometry:** world point of a cube face centre (cube Euler 'ZYX' around
  its origin): hip = thigh top, knee = shin top, ankle = shin bottom, shoulder = inner end,
  elbow = forearm end nearest the upper arm's outer end, wrist = the other end.
- Bone rotation keys map 1:1 to `mesh.rotation` (order 'ZYX'). Exact world → local for a
  child bone: `pos = Pinv·(C − Q·off) − (origin − parent.origin)`,
  `rot = Euler(Qparent⁻¹·Q, 'ZYX')`; unwrap Euler between consecutive keys.
- `BoneAnimator.interpolate(ch)` returns `false` when the bone has no keys — guard it.
- Keep helper visibility separate from export flags. Verify that the target importer actually receives the intended hitbox and shadow before changing editor visibility.
