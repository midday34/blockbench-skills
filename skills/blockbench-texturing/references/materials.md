# Material readability

## Visual hierarchy

Identify the primary focal feature, secondary accents and background material. Compare the silhouette and value groups at gameplay distance before adding pixel noise. If the whole surface competes with the focal feature, reduce local contrast or group small marks into larger planes. Sample existing assets at native resolution. Match texel density across adjacent faces and avoid smoothing.

## Paint across the assembly

Read the workspace art guide when available. Sample the intended reference at native resolution. Compare the same planes across several segments, recording values for the top, side, underside and focal accent. Build a few anchor colors per material with intermediate tones where needed. Match the visual contrast and scale of marks without imposing a fixed palette count. Start with a broad transition across the silhouette, then add directional clusters, contact shading and rare highlights. Recheck the joins in motion and in a flat preview without emission.

## Painting by contact and growth

| Surface | Where the value changes | Check |
|---|---|---|
| Embedded mineral | Darken contact with the socket and reserve a few bright internal facets | Follow the actual contact boundary |
| Growing shard | Start in shadow at its attachment, move toward lighter tips along the local growth axis | Inspect mirrored, downward and sideways shards separately |
| Exposed chip | Use a short edge highlight and a broader fresh plane | Check whether the edge actually catches light |
| Recess | Shade the rim and inner wall separately | View from an angle to judge depth |
| Fracture | Place intermittent accents on the edges that separate | Keep intact slabs quiet and inspect detached pieces |

Use fewer ramp steps on small features. Avoid a full bright outline around each part. Check buried end faces in extreme poses before leaving them flat or disabled. A shared UV rectangle propagates a painted mark to every user. Allocate a separate island when the mark is local.

## Emissive reveal

Keep a readable base layer with glow disabled. Sample the model's own palette and reserve the brightest value for sparse highlights. For a branching reveal, place short masks on the moving pieces, order them from the energy source outward and verify the first silent frame, each exposure and the settled pose. Before choosing overlapping surfaces, test depth flicker, scaling, visibility and draw cost in the target renderer.

## Assembly outlines

Mark continuous surfaces across adjacent cubes. For a segmented rim trace both its inner and outer contours, suppress seams between coplanar faces and align highlights across the joints. Preserve real gaps. Rotate the assembly and examine joints at maximum separation before suppressing hidden faces. Judge contrast at gameplay distance.

Share a static atlas when UV density and material rules allow. Separate pulsing pixels if they need an independent frame sequence. Verify the exported frame order, bleed at small mip levels and loop seam.
