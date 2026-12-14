---
name: blockbench-texturing
description: Create or repair Blockbench UVs, pixel art, material shading, emissive layers and animated textures for items and creatures.
---

# Blockbench surfaces

Use [project handling](../blockbench/SKILL.md) for active file and Undo. Inspect texture dimensions, UV mode, render modes and shared islands before editing.

- For UV allocation, resizing, painting scripts and animated textures use [atlas techniques](references/atlas.md). Reserve occupied regions and padding across all affected layers. Partial packing can overwrite existing artwork.
- For noisy surfaces, local gradients, chips or fracture masks use [material readability](references/materials.md).
- For parallax or silhouettes consider [geometry](../blockbench-modeling/SKILL.md). For timed reveals coordinate with [secondary motion](../blockbench-animation/references/secondary.md).

Check front, rear, underside and grazing views, then the intended viewing distance. Verify unchanged texture regions, atlas bounds and the saved embedded images. Record hand-painted regions that automated passes must preserve.

For segmented objects check [assembly outlines](references/materials.md#assembly-outlines).
