# Two-bone IK and moving parents

Read [kinematics.js](../scripts/kinematics.js) when solving contacts. In a renderer script place the project guard first, then include the helper source up to the optional Node export. In Node use CommonJS. No editor globals are needed for the point solver.

```js
const pose = RigMath.solve([0, 20, 0], [1, 3, 0], [2, 12, -8], 10, 9);
```

All points use the same space. The pole is a point toward the desired knee or elbow. Use measured pivot distances including lateral offsets. The returned joint lies in the pole plane. The end is clamped to the reachable interval. If error exceeds tolerance, move the support or torso within the brief and solve again. When a pole degenerates, project the previous bend direction onto the new plane. Preserve a consistent branch through full extension.

Align the rest upper segment with joint minus root and the rest lower segment with end minus joint. Preserve authored twist. Convert world orientations into parent space, account for bind rotation and convert into the editor's rotation order. For an anchored foot, cancel the lower leg's world orientation relative to the desired foot orientation. Use `RigMath.unwrap(previous, degrees)` on neighboring Euler values when the intended arc is short. Preserve intentional spins.

For a carried prop, compute `offset = RigMath.relative(handWorld, propWorld)` once at capture. Each frame use `handWorld.clone().multiply(offset)` and convert with `RigMath.relative(parentWorld, desiredWorld)`. Subtract bind offsets before writing channels. Nonuniform parent scale can introduce shear. Compare reconstructed world corners and split the hierarchy if decomposition loses shape. Verify contact at every tick and between keys near fast changes.
