---
name: blockbench-uv
description: Plan, unwrap and audit Blockbench cube UVs, texture islands, mirroring, shared surfaces and texel density in bbmodel projects and Java item exports. Use before painting, when resizing geometry or when investigating atlas seams and overlap.
---

# UV layout

For direct requests apply [Blockbench scope and briefing](../blockbench/SKILL.md) once before work.

Before painting, run the [supported audit](references/audit.md) with `--groups` and known frame sizes. Inspect the atlas visually. Review the minimum and maximum axis density, worst stretch and one-pixel spacing even for approximate targets. Inspect thin outliers and possible bleed. Explain intentional tight packing or adjust it within scope. Trace one representative assembly through its caps, sides and neighboring parts. Check if a modeller could repaint it without hunting through unrelated islands. When most eligible cubes are split, explain the layout from intended reuse or painting needs. For new work regroup unexplained scatter before proceeding. Preserve deliberate grouped panels and shared artwork. For read-only reviews report findings only.

Use [project handling](../blockbench/references/projects.md) for editor identity, scope and Undo. Keep inspections read-only. Check any workspace art direction and the chosen reference at actual pixel size. A saved project can differ from the open tab.

1. Establish target format, cube UV mode, physical pixels per frame, logical UV dimensions, material slots and intended viewing distance. Check representative spans against the agreed density before packing. For a strict ceiling run the audit with `--max-density` and the agreed value. Resolve all excesses and account for unmeasured surfaces before claiming compliance. Use [layout and conversion rules](references/layout.md).
2. Map each assembly to a region. Decide what must remain independently paintable, what can mirror or repeat, which surfaces cross a seam and where to leave expansion space. Choose a connected net, grouped faces, shared or mirrored artwork, or separate atlases supported by the target. For new layouts compare [sharing and packing options](references/layout.md#reuse-and-atlas-size) before assigning unique islands to every repeat.
3. Build and orient islands before packing. Move complete islands together. On existing artwork preserve unaffected UVs, pixels, hidden faces and animation frames. Inventory every consumer before touching a shared region. Move UVs and the corresponding artwork together on authorized remaps.
4. [Audit the layout](references/audit.md) before [painting](../blockbench-texturing/SKILL.md) and after resizing or exporting. Check both the atlas and the assembled object. Inspect seams, scale, directional marks and mirrored text in rest and exposed poses. Treat metrics as review aids. Resolve unexplained collisions before painting.
5. For handoff record the frame size, density target, region ownership, intentional sharing, exceptions and unverified checks in existing project notes. Keep reference artwork and private project names out of portable instructions.
