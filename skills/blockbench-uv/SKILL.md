---
name: blockbench-uv
description: Plan, unwrap and audit Blockbench cube UVs, texture islands, mirroring, shared surfaces and texel density in bbmodel projects and Java item exports. Use before painting, when resizing geometry or when investigating atlas seams and overlap.
---

# UV layout

Use [project handling](../blockbench/references/projects.md) for editor identity, scope and Undo. Keep inspections read-only. Check any workspace art direction and the chosen reference at actual pixel size. A saved project can differ from the open tab.

1. Establish target format, cube UV mode, physical pixels per frame, logical UV dimensions, material slots and intended viewing distance. Measure representative surfaces before choosing density. Use [layout and conversion rules](references/layout.md).
2. Map each assembly to a region. Decide what must remain independently paintable, what can mirror or repeat, which surfaces cross a seam and where to leave expansion space. Choose a connected net, grouped faces, shared or mirrored artwork, or separate atlases supported by the target. Mix approaches as needed.
3. Build and orient islands before packing. Move complete islands together. On existing artwork preserve unaffected UVs, pixels, hidden faces and animation frames. Inventory every consumer before touching a shared region. Move UVs and the corresponding artwork together on authorized remaps.
4. [Audit the layout](references/audit.md) before [painting](../blockbench-texturing/SKILL.md) and after resizing or exporting. Check both the atlas and the assembled object. Inspect seams, scale, directional marks and mirrored text in rest and exposed poses. Treat metrics as review aids. Resolve unexplained collisions before painting.
5. For handoff record the frame size, density target, region ownership, intentional sharing, exceptions and unverified checks in existing project notes. Keep reference artwork and private project names out of portable instructions.
