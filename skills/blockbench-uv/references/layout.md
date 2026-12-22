# Planning the atlas

## Measure in physical texels

Use logical dimensions U,V for the relevant texture in the current format. For a Java model JSON with explicit face UVs use 16,16 even when the PNG or editor texture_size differs. Let W,H be the physical width and height of **one frame**. Confirm these against the PNG, animation metadata and target format. A tall image alone cannot establish the frame count.

- Convert each corner to (u × W / U, v × H / V). On a 64 by 64 Java texture, u = 3.25 maps to pixel edge 13. Inspect fractional physical edges for bleed. Keep signed endpoints and face rotation for actual mapping. Sort endpoints only to measure bounds.
- Face dimensions before rotation are X,Y on north/south, Z,Y on east/west and X,Z on up/down. Swap axes for 90 or 270 degrees. Measure each axis in texels per model unit. An area average can hide stretching. For animated scale or inflation also judge the pose and size the player sees.
- Choose integer pixel spans near the target density for pixel art. Give small readable marks enough room. Check thin faces individually. A flat element can have two valid surfaces and several zero-area sides. Do not inflate hidden or disabled sides just to silence an audit.

## Choose a layout per assembly

| Need | Layout | Check |
|---|---|---|
| Paint continuous skin or a wraparound stripe | Connected cube net | Consecutive side edges meet in the correct direction |
| Mechanical panels or unequal detail | Group per-face islands by part and material | Adjacent joints read at the same scale |
| Paired limbs or paired plates | Mirror compatible islands | Lettering, wear and lighting remain correct |
| Identical fasteners or repeated fragments | Reuse the same rectangle or net | A repaint is supposed to affect every user |
| Swappable weapons, eyes, effects | Separate atlases if runtime and draw cost permit | Export includes every slot and intended state |

A per-face project can hold connected nets. For a cuboid of physical spans X,Y,Z, start with a side strip of height Y and widths Z, X, Z, X in east, north, west, south order. Attach X by Z caps along compatible edges. Allow rotation or reversed UVs. Verify the three-dimensional corners and the direction of a stripe around the strip. A touching edge in the atlas alone does not establish a correct seam. Use the editor's Box UV mode when its generated net and shared scale fit. Preserve existing modes on revisions.

## Place and revise

- Reserve zones for anatomy or working assemblies. Reuse an existing island only after checking every user, including mirrored sides and detached variants. Give unique wear its own space. Keep a little room near likely additions. A high fill percentage is optional.
- Place large nets first. Move smaller islands as groups. Keep shared edges inside a continuous net flush. Separate unrelated islands with padding appropriate to the target filtering and mip levels. Check the exported mip chain where relevant.
- Use automatic packing only when it preserves required adjacency, sharing and orientation. For additions build occupancy per texture in physical pixels with outward-rounded bounds, padding, hidden users and all affected layers. Protect painted but unreferenced areas too. Search for a free footprint for the entire island near its assembly. Avoid partial auto-packing over existing art.
- For existing paint, snapshot UVs, face rotation, bindings and bitmaps first. If size changes, check whether retained mapping is acceptable. For a remap copy pixels from the snapshot with nearest sampling, including every frame and linked mask. Preserve old pixels while any consumer remains. Check outside the intended changes against the snapshot.
- Inspect an asymmetric seam marker on a disposable preview when authorized. For read-only work follow an existing directional feature. Confirm both ends of a moving stripe, mirrored sides, light direction, transparency and layer registration. Examine the object with emission off and again in the target renderer.

## Reuse and atlas size

For repeated parts, test one representative pair. Share a net only if dimensions, orientation, material, lighting and future edits agree. Separate markings, directional wear, asymmetric shading and independently edited variants. Joint edits should have predictable effects. Recheck all consumers after packing.

For a sparse new atlas, trial a smaller supported frame with the same physical spans, grouping, padding and room for planned additions. Compare occupied bounds and actual fit. Keep the larger frame when the smaller one breaks a constraint or makes assemblies difficult to edit. Connectivity alone cannot establish paintability. Do not repack approved work just to improve coverage.

For a strict density cap D, a mapped span of length L admits at most floor(L × D) whole texels. If that is zero, resolve the conflict before detailing. Consider painting a flat detail onto its support or revising an unapproved dimension. Keep approved geometry and limits intact unless the user chooses a change. Check both axes after rotation and every resize.
