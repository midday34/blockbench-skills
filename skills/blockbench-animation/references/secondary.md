# Secondary motion and separation

Give each piece an attachment, a cause of release, a trajectory and an end state. For a carried part capture its transform relative to the carrier at pickup, then reconstruct its world pose at each sample. Convert back through its actual parent. Check that the release pose is continuous.

## Breakaway surfaces

1. Fit plates to the actual compressed pose. Inspect coverage on the back, inside limbs and close to the floor. Align fracture masks to boundaries that will open.
2. Animate strain through the character. Until release, the plate follows the body region pushing it. A planted leg can stay covered through an upper-body burst.
3. Use a change in joint angle or a contact event to start separation. For a knee plate, measure extension from the deepest crouch. Tip around the supported edge until contact breaks. Stagger sides according to weight transfer.
4. At separation, preserve the last attached transform and estimate velocity from consecutive world positions. Include rotational velocity at the contact point when using pivot speed. Cancel future parent motion for free pieces. Use consistent units for displacement, time and gravity.
5. Find the lowest transformed corner on each landing sample. Resolve penetration, reduce normal speed on rebound and damp sliding. A heavy slab usually settles quickly.

## Physical checks

For a sliding object, compare downhill acceleration with friction. With slope angle θ and kinetic friction μ, downhill acceleration during downhill slip is g(sin θ − μ cos θ). Apply static friction before slip. Check tipping when the center of mass leaves the support polygon. For a moving support with outward unit normal n, contact requires a nonnegative normal force. With only gravity and normal contact, separation occurs when (support acceleration − gravity) · n becomes negative.

Inspect the transition back to rest, unrelated clips and interrupted playback. Temporary geometry hidden inside a body or scaled nearly to zero can expose seams, interpolate across the scene or incur runtime cost. Verify export, visibility and inherited scale in the target engine before relying on such techniques.
