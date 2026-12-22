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

## Material cues

Choose cues from the actual reference. Keep related surfaces consistent across parts. At small scales retain the strongest cue and omit finer texture.

| Material | Light, texture and wear |
|---|---|
| Painted metal | Broad enamel values, thin accents on exposed edges and small chips at contact points. Vary cluster lengths to avoid horizontal bands. |
| Bare metal | Separate the flat plate, bevel and recessed fastener with short directional highlights and dark contact edges. |
| Rubber | Compress highlights, let ribs follow the grip and soften worn contact areas. |
| Plastic | Use broad soft reflections and subtle changes near molded seams. Reserve sharp highlights for gloss. |
| Glass and lenses | Distinguish rim, tinted depth and a small reflection. Check transparency and readability with glow disabled. |
| Cloth | Follow tension and fold direction with broken clusters. Suppress weave below readable scale. |
| Leather | Use warm compressed midtones, raised seams and restrained polish on rubbed edges. |
| Stone | Group values into facets, break a few edges and concentrate dark pixels in meaningful cracks. |
| Wood | Run irregular grain along growth, turn it on end faces and lighten worn ridges. |
| Organic surfaces | Carry broad color gradients over joints. Align scales, fur or markings with anatomy and vary contrast near focal features. |

## Pixel review

Inspect the saved atlas at 100% and enlarge small motifs with nearest sampling. Compare the assembled object at gameplay distance, then inspect both sides and exposed undersides up close.

1. Trace diagonal steps, stroke width, gaps and tips of repeated symbols. Check alignment across seams and intended handedness. Compare repeats in their actual face orientation.
2. Check for stray pixels, broken borders, accidental halos and abrupt row changes. Preserve intentional highlights and asymmetric wear. Where lettering cannot fit, suggest its visual rhythm with a few clusters if appropriate.
3. Compare a quiet plane, a joint and a focal detail with the style sample. Check that shading describes the assembly across cube boundaries. After edits recheck every shared consumer and the saved image, including masks or animation frames when affected.

## Surface pass

After the base palette and primary details, compare a broad plane, a joint and a focal surface to the chosen style sample at matching scale. Check on the assembled object with emission off. Use the current base view for comparison.

1. Carry light across adjacent parts. Anchor contact shadows to actual supports and let them soften onto the receiving surface.
2. On unintended straight bands, bridge values with nearby midtones and vary the length of clusters along the form. Break continuous highlights where the edge turns or wears. Keep deliberate crisp edges, graphic stripes and quiet planes intact.
3. Add sparse correlated marks only where the material and reference support them. Avoid uniform per-pixel noise or repeating an identical ramp on every cube. For deliberately flat styles preserve the flat fields and check clean boundaries instead.
4. Compare the same views before and after at native resolution and gameplay size. Verify that the material reads, the focal hierarchy survives and surrounding surfaces remain calm. In the existing notes or review identify one observed improvement or intentional flat treatment.

## Small motifs

Estimate the motif's fraction of its host surface and convert it to physical pixels on the chosen UV island. Check its contrast and gaps at actual display size. A five-pixel cross can overwhelm a highlight that occupies one texel. Try a single point, a short stroke or omission for incidental marks. Preserve the spacing and visual weight of repeats. For text below readable scale suggest its rhythm only when appropriate. For required symbols that cannot fit, resolve placement or scale with the user before changing density. Recheck both sides after mirroring and inspect the smallest intended view.
