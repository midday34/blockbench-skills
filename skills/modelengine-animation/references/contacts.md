# Contact and prop recipes

Use the dimensions and timing below as examples. Measure the actual model and preserve authored contacts.

## Generated clips and contacts

- Inspect generated keys on dynamic, wrapper and attachment bones. Remove only unintended tracks. Snap contacts to the runtime grid and close loops. When moving the body independently of the feet, solve the legs after changing the torso trajectory.
- Confirm what the analyzer calls a hand or foot. On short chains it may report an elbow, knee or attachment. Track a named point on the visible part.
- Sample the lowest world vertex through sitting, collapse and recovery. Exclude designated helpers. Compare intentional overlaps against the starting pose.
- Use [two-bone IK](ik.md) for a simple limb. For multi-axis grips or additional constraints, minimize target error under joint limits and a continuity penalty. Restore temporary search poses. Check reachability before solving.
- If the legs and torso share a root, carry pelvic translation into each hip. Solve for a fixed ankle. For a planar X-only chain the local foot angle cancels the sum of thigh and shin angles. Sample between poses to catch interpolation dips.
- Lying poses: lying on the back = root X +90 (everything behind the body goes into the floor —
  lift root, re-pose tail/ears); on the side = root Z +90 + lift ≈ half body width. Long `jig_`
  hair doesn't collide → key it out of the floor in sitting/lying clips.
- **Consider explicit transition clips for large pose changes** (`X_down`/`stand_up`): ModelEngine's `li`/`lo` is
  a per-bone linear blend (legs pass through each other, bodies topple like planks). Copy the
  first/last keys from the target loop; record the handoff tick.
- **Auto-ground loop:** for a freely moving object with one support, per tick shift `root` y so the lowest non-physics
  vertex sits at the baseline; repeat the sweep until no dips remain.
- Strike targeting: solve arm angles so the hand/claw centre is at the target height (player
  chest ≈ y 20) with maximum reach; recoil at ~45 % of the strike angles (not the wind-up pose,
  or the hand flies up on the way back).
- **Lunges and steps.** Solve per phase (with the root's z shift and the
  hip dip): trailing foot stays on its ground point, lead foot lifted on the wind-up, planted
  N px ahead on the strike (body travels ~N/2), lifted again and returned on the step back.
  Choose the lead leg from stance and intended reach. Verify the trailing foot's drift (~0) per tick.
- **Carrying a player** (`p_` seat bone): solve the arm per key so the seat bone's world
  position hits targets (grab height in front, lift heights, release point); limit the
  shoulder's sideways angle between keys or the arm swings sideways; check a player box
  (≈10×29 px around the seat, seat ≈12 px above the feet) against the robot every tick.
  Gameplay timing: mount at the grab tick, dismount + velocity at the release tick.
  **Two-handed carry:** put a cube-less `p_` seat bone in the body (not in one hand) and key
  its position to the world carry points; set those keys by numeric Newton on the bone's
  world position (the analytic parent-inverse was off by several px). Solve each arm so its
  claw sits at seat ± (half player width + ~2 px), slightly behind the player; derive hold /
  squeeze ticks from the solved pose and only move AWAY from the player (claw squeeze, tremble
  upward) or the forearms go through the player box. Solve only anchor poses with bounded
  angles and a continuity penalty — a free warm-started search drifts into twisted arms.
  Grabbing by the shoulders: put the CLAW CENTRE target on the shoulder (from the side: just
  outside the shoulder at shoulder height, claw aimed inward; from above: over the shoulder
  top, claw aimed down) and the wrist target 2–3 px behind it along the claw; keep the
  shoulder's sideways swing small and bound it to one sign per arm (otherwise the solver
  flips between mirrored branches between keys), let the elbow turn instead, then aim the
  claw with a 2-axis wrist search near the neighbour key (no 180° flips). Choose the grip direction from the brief. Penalise arms inside separate torso and head boxes.
  Tremble on a held pose can re-graze thin parts — tremble the claws/body instead.
  `execute_script` has a ~60 s limit: split heavy searches per arm / per pose.
- **Limbs vs. thin parts (plates, rails):** solve arm poses with a collision penalty for every
  tick, not only for keys, and verify with SEVERAL sample grids (3,4,5,6 per axis, boxes shrunk
  0.1) — a single grid misses grazes on 1-px plates. Penalise only parts that are not
  intersecting by design (shoulder roots inside the body). Fix grazes with the minimal
  per-tick nudge that reaches zero; "outward" flips sign when the arm is raised overhead, so
  search both directions instead of assuming one. Re-derive carried props after any arm change.
- **Picking up / throwing a prop bone:** at the grab tick capture
  `Rel = hand.matrixWorld⁻¹ · prop.matrixWorld`; for every carried tick the prop's world matrix
  is `hand(t)·Rel`, converted to the prop bone's keys in its parent's space. Unwrap solved arm
  angles (−205° ≡ 155°) or linear interpolation spins the arm a full turn. A 1-tick swing
  can drag the prop through the body in a straight line — give big arcs ≥2 ticks. Release at
  the top of the swing (velocity from the last two carried ticks: forward/up, not down).
  A grab must read as a grab, not as gluing: claw opens wide before, snaps shut in 1 tick
  (fingers may bite a little into the prop), the prop stays put for a tug tick while the arm
  strains and the body leans back, then is yanked free; a prop held by an EDGE hangs tilted
  about that edge (rotation about the grip line, sign = the one that lowers its centre),
  swings with the arm's jerks, straightens on the throw. Reduce the tilt per tick if it hits.
  Keep the visible flight short, then hide (scale 0 with `step`) and mark the
  handoff frame; "magic" return = scale keys with step blinks at the rest pose.
  `BoneAnimator.interpolate` / Euler unwrap apply here too.
- Left/right variants: author one track, mirror rotations (x, −y, −z) and positions
  (−x, y, z), swap limb sides. For spasms, shape an intensity envelope and add irregular accents. Sample every tick only if the intended shake requires it.
- Style knobs that users ask for: smooth (catmullrom, spaced poses) vs mechanical/jerky
  (linear, holds = duplicate keys, 1–2-tick moves, 1-tick glitches, limbs lag the body by a
  tick). Record the chosen style per model in the project journal when available.
