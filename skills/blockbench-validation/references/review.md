# Review protocol

## Establish a baseline

Record active file, format, counts, dimensions, clip IDs and texture modes. Run `check_model` and, for rig work, `check_rig`. Inspect changed warnings by part. Disabled faces on flat overlays may be deliberate. A hidden helper may still export. Inspect coplanar faces at grazing angles and during separation. Verify the default pose, unrelated clips and the first frame after a temporary part disappears.

## Motion sampling

In the editor, preserve the current mode, selected clip, time and playback when the task is inspection. In a guarded script, preview the selected clip with `Timeline.setTime(seconds)`, `Animator.preview()` and `scene.updateMatrixWorld(true)`. Transform the mesh's own position attribute with `localToWorld`. Selection outlines and descendant helpers can contaminate aggregate bounds. Restore the original preview after sampling.

- For each intended support, measure the designated heel, toe or palm relative to its planted world point. Check the lowest visible vertex against the floor. A deliberately rolling foot changes its support point. Keep intentional offsets explicit.
- For collision checks compare relevant moving parts with actual world transforms. Scale local half extents by the lengths of the world basis vectors for orthogonal boxes. Under shear use transformed edges, face normals and the nine cross-edge axes. Compare penetration against intentional bind overlap. Sample more densely around fast contacts since discrete checks can miss crossings.
- Check launch and landing, hit and recovery separately. Compare the transformed contact point with the gameplay target and its intended tick. Inspect passenger clearance, camera-facing cues and release velocity where relevant.
- Compare loop endpoints, action exits against the chosen next pose, and interpolation at transitions. A large Euler jump warrants checking for an accidental long arc. Preserve intentional rotations.
- Test interrupt paths, scale inheritance, head tracking, visibility and blending in game when available. Record what the editor alone cannot verify.
