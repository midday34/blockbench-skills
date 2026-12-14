// SPDX-FileCopyrightText: 2026 midday34
// SPDX-License-Identifier: GPL-3.0-only
// Pure helpers for a guarded Blockbench script or Node. Points share one coordinate space.
const RigMath = (() => {
  const sub = (a, b) => a.map((v, i) => v - b[i]);
  const along = (a, b, d) => a.map((v, i) => v + b[i] * d);
  const dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0);
  const length = v => Math.hypot(...v);
  const unit = v => v.map(x => x / length(v));

  function solve(root, target, pole, upper, lower) {
    for (const point of [root, target, pole]) {
      if (point.length !== 3 || !point.every(Number.isFinite)) throw Error("Invalid point");
    }
    if (![upper, lower].every(n => Number.isFinite(n) && n > 0)) throw Error("Invalid length");
    const delta = sub(target, root), reach = length(delta);
    if (reach < 1e-9) throw Error("Coincident target needs a bend direction");
    const axis = unit(delta);
    const d = Math.max(Math.abs(upper - lower), Math.min(upper + lower, reach));
    const x = (upper * upper - lower * lower + d * d) / (2 * d);
    const height = Math.sqrt(Math.max(0, upper * upper - x * x));
    const guide = sub(pole, root);
    const bend = along(guide, axis, -dot(guide, axis));
    if (height > 1e-8 && length(bend) < 1e-9) throw Error("Pole lies on reach axis");
    const center = along(root, axis, x);
    return {
      joint: height > 1e-8 ? along(center, unit(bend), height) : center,
      end: along(root, axis, d),
      error: Math.abs(reach - d)
    };
  }

  function unwrap(previous, degrees) {
    return degrees + 360 * Math.round((previous - degrees) / 360);
  }

  // THREE.Matrix4 arguments. Preserve both input matrices.
  function relative(parent, world) {
    if (Math.abs(parent.determinant()) < 1e-12) throw Error("Singular parent transform");
    return parent.clone().invert().multiply(world);
  }
  return {solve, unwrap, relative};
})();
if (typeof module !== "undefined" && module.exports) module.exports = RigMath;
