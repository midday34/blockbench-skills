# Stage checks

Use the relevant rows as a working checklist. Keep observations in the current plan or existing notes. A standalone report is optional. At a review point show the result only after checking it. Record a concrete observation, an intentional exception or a missing check for each applicable stage. Revisit downstream checks after changes to an earlier decision.

| Stage | Evidence before proceeding |
|---|---|
| Plan | Target format supports the chosen rotations, scale and materials. Check the [reference breakdown](../../blockbench-modeling/references/shape.md#reference-breakdown), material boundaries, budget by assembly, detail split and agreed density. Test thin parts against the one-texel minimum. |
| Silhouette | Compare a neutral blockout to a matched reference view and a second angle. Measure transformed extents, ground or mount and one key proportion. Check gameplay size. Show the blockout before detailing in collaborative mode. |
| Geometry | Check off the planned features against matching views, including the opposite side and visible attachments. Inspect openings, joints at extremes, symmetry and working axes, hidden supports, duplicate planes, names and hierarchy. Run the [simplification pass](../../blockbench-modeling/references/shape.md#simplification-pass) and compare the resulting count with the brief. Show the detailed unpainted result in collaborative mode. |
| UV | Run the [UV review](../../blockbench-uv/references/audit.md) for supported data. Inspect the atlas at native size and a checker or directional marks on the object. Review axis density range, peak stretch and spacing even without a hard cap. Trace seams, evaluate reuse and compare fit on a smaller atlas before finalizing a sparse new layout. |
| Base colors | Inspect the applicable style model and its native atlas. Use its [material cues](../../blockbench-texturing/references/materials.md#material-cues) to establish material blocks, broad light and shadow, focal accent and quiet areas. Compare with the reference at viewing distance with glow off. Show this pass before fine marks in collaborative mode. |
| Surface refinement | After basic details apply the [surface pass](../../blockbench-texturing/references/materials.md#surface-pass) and scale motifs to available pixels. Compare an actual before and after view at the same scale. |
| Finish | Compare painted front, side and exposed surfaces with the reference. Check both excessive local contrast and lost form. Complete the [pixel review](../../blockbench-texturing/references/materials.md#pixel-review) on the saved texture and assembled model. |
| Motion and display | Test the intended grip, GUI view or poses, transitions and event timing as applicable. Inspect newly visible surfaces. Check constraints in the actual target format. |
| Handoff | Revisit the applicable specialist checks and original request. Review the saved file, visual result and editability as a fresh audit. Verify requested exports separately. Identify remaining runtime checks. |

When no visual reference exists, compare to agreed dimensions, style and approved earlier views. When a view or tool is unavailable, state the gap and use available measurements without claiming a visual pass. Preserve the editable source and remove temporary guides from deliverables.
