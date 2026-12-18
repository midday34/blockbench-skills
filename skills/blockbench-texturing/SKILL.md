---
name: blockbench-texturing
description: Paint or repair Blockbench textures, pixel art, material shading, emissive layers and animated textures for items and creatures.
---

# Blockbench surfaces

Use [project handling](../blockbench/SKILL.md) for active file and Undo. Inspect texture dimensions, UV mode, render modes and shared islands before editing.

- Before new paint or a remap, plan and verify the [UV layout](../blockbench-uv/SKILL.md). For resizing, painting scripts and animated textures use [atlas techniques](references/atlas.md). Reserve occupied regions and padding across all affected layers. Partial packing can overwrite existing artwork.
- For noisy surfaces, local gradients, chips or fracture masks use [material readability](references/materials.md).
- For parallax or silhouettes consider [geometry](../blockbench-modeling/SKILL.md). For timed reveals coordinate with [secondary motion](../blockbench-animation/references/secondary.md).

Review the atlas at native resolution. Keep related islands easy to locate, share UVs for identical finishes and isolate unique wear. Check density and continuity across cube seams with glow off. Paint an assembled surface as one material, limiting noise, outlines and highlights to features that explain its shape or wear. Check front, rear, underside and grazing views, then the intended viewing distance. Verify unchanged texture regions, atlas bounds and the saved embedded images. Record hand-painted regions that automated passes must preserve.

For segmented objects check [assembly outlines](references/materials.md#assembly-outlines).
