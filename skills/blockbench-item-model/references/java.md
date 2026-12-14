# Java item format, display and export

These are conservative Java Block/Item constraints for the described pipeline. Check the target client and codec for newer rotation support.

- Coordinates of every cube within **−16..32** on each axis.
- Cube rotation: **one axis, 0 / ±22.5 / ±45°** only. Groups don't rotate in this format;
  they only organise the outliner.
- No meshes. Textures embedded in the `.bbmodel`; exported separately.
- Pick an orientation and keep it: e.g. long axis along **+X**, centred on z = 8 or 9,
  bottom near y = 0. Blockbench world space is shifted by −8 in x and z versus model
  coordinates (matters for custom camera targets).
- Positive Z rotation turns +X toward +Y.
- **Rotated cubes: check their real extent.** `from`/`to` don't show where a rotated
  corner ends up; measure world vertices (`mesh.geometry.attributes.position` +
  `localToWorld`) — a 22.5° slab can poke above the part it should hide under.
- Coplanar faces of different cubes flicker: offset by 0.05–0.1 (`check_model` lists them).
- **Flat (zero-thickness) parts** — fins, antennae: set one axis from = to, disable the
  four edge faces (`face.texture = null`); export keeps only the two flat faces. `check_model`
  then reports `degenerate_size` / `no_texture` for that cube — expected, tell the user.
- **After resizing one part, re-check its neighbours' proportions** (a bevel piece that no longer fits). Say so and offer options.

## Display settings

Use the project guard before each snippet. Wrap display edits in an Undo transaction for display slots.
```js
const k = 'thirdperson_righthand';
Project.display_settings[k] ??= new DisplaySlot(k);
Project.display_settings[k].extend({rotation:[90,90,0], translation:[0,3.5,-1.5], scale:[0.5,0.5,0.5]});
Modes.options.display.select(); DisplayMode.loadThirdRight();
// loadThirdLeft, loadFirstRight, loadFirstLeft, loadGUI, loadGround, loadFixed, loadHead
```
Then `screenshot` (no `view`) shows the real preview: player with the item, first-person
frame, inventory slot, item frame, ground block. `screenshot` with `view:'right'` gives a
side view of the player in third person. Iterate value → screenshot. Finish with
`Modes.options.edit.select()`.

Starting values for a **long item lying along +X** (staff ~42 px), tune from there:

| Slot | rotation | translation | scale |
|---|---|---|---|
| thirdperson_righthand | 90, 90, 0 | 0, 3.5, −1.5 | 0.5 |
| thirdperson_lefthand | 90, −90, 0 | same | same |
| firstperson_righthand | 0, 95, 0 | −1.5, 3.5, −2.5 | 0.45 |
| firstperson_lefthand | 0, −95, 0 | same | same |
| gui | 0, 0, 35 | 0, 0, 0 | 0.45 |
| fixed (item frame) | 0, 180, 35 | 0, 0, 0 | 0.5 |
| ground | 0, 0, 0 | 0, 3, 0 | 0.5 |

- Y ±90 decides whether the tip points forward or back; X 90 in third person stands the
  item upright in the fist. Left hand = mirror the Y sign, same translation.
- Third person: move so the grip sits in the fist (side view). First person: lower-right
  quarter of the screen, tip slightly toward the crosshair (Y 95 instead of 90).
- Scale ≈ the size the item should read at; 16 / length fits a GUI slot without rotation,
  a 35° diagonal allows a bit more. Users find ground items under ~0.5 too small.
- Lift ground/translation when scaling up so the lowest part doesn't sink into the block.
- Skip `head` unless the item is worn.

## Export to a resource pack

Create destination directories first. Set `base` to the editor host's namespace directory with a trailing slash. Use forward slashes and substitute valid resource identifiers. Start the script with the [project guard](../../blockbench/references/projects.md).

```js
if (Texture.all.length !== 1) throw Error("Expected one atlas");
let m = Codecs.java_block.compile({raw:true}); if (typeof m==='string') m = JSON.parse(m);
for (const k in m.textures) m.textures[k] = '<ns>:item/<name>';
delete m.credit; delete m.groups; delete m.format_version;   // Blockbench-only keys
Blockbench.writeFile(base+'models/item/<name>.json', {content: JSON.stringify(m,null,'\t')});
Blockbench.writeFile(base+'items/<name>.json', {content: JSON.stringify(
  {model:{type:'minecraft:model', model:'<ns>:item/<name>'}}, null, '\t')});
Blockbench.writeFile(base+'textures/item/<name>.png',
  {content: Texture.all[0].canvas.toDataURL('image/png'), savetype:'image'});
```
For a single embedded texture use the snippet above. For multiple textures preserve each ID and write all referenced files. The items definition and give example assume a compatible modern client.

### Layout
```
<pack>/pack.mcmeta
<pack>/assets/<ns>/items/<name>.json          item definition (1.21.4+)
<pack>/assets/<ns>/models/item/<name>.json    model + display
<pack>/assets/<ns>/textures/item/<name>.png
```
- Give in game: `/give @p minecraft:carrot_on_a_stick[minecraft:item_model="<ns>:<name>"]`.
- Non-square textures (64×128) work: UVs are exported in 0–16 per axis plus `texture_size`.
- Verify after export: JSON parses, element count, texture id, all coordinates in −16..32,
  PNG header. Ask the user for the namespace; if they don't care, say which one you chose.
- **(unverified)** `pack_format` for the user's exact client version — look it up or say
  it's a guess; inside an existing pack `pack.mcmeta` isn't needed.
- Honor the requested output path and preserve existing pack metadata.
