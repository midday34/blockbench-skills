# R4 format and bone behaviors

Source: official wiki https://wiki.mythiccraft.io/modelengine (pages Creating-a-Model,
Bone-Behaviors, Animating-a-Model, Scriptable-Keyframes, Technical/Animation-Systems,
Skills/Mechanics/State, Configuration, FAQ), read 2026-12-01. Latest version mentioned R4.0.7.
Items marked **(unverified)** are inference — check the wiki before relying on them.

## R4 compatibility checklist

- **Format: Generic Model** (`format: free`), saved as `.bbmodel`. Textures and animations
  live inside the file. The **file name = model ID** in ModelEngine.
  Put it in `plugins/ModelEngine/blueprints/`, then `/meg reload`; players need the generated
  `plugins/ModelEngine/resource pack.zip`.
- **Forward is North (-Z).** Same as the blockbench MCP convention: model faces -Z, its own
  RIGHT is +X. Feet stand on the grid (y=0). 16 px = 1 block.
- **Cube rotation: only 0, ±22.5, ±45°, and on ONE axis only** (Minecraft item-model rule).
  Anything else → put the cube in a bone (group) and rotate the bone instead.
  **Bones have no rotation limits**, in rest pose or in animation.
- **Every cube must be inside a bone.** Each bone that holds cubes = one rendered entity in
  game (cost!). Bones with no cubes are free "virtual bones". Don't over-split.
- **Pivots are set on the bone (group origin)**, at the real joint.
- **Meshes:** treat as **unsupported** (unverified; ModelEngine generates item models).
- Not documented (check before relying): inflate, texture resolution limits, max cube size
  per bone (unverified: very large bones may need splitting).
- **Hitbox bone `hitbox`**: one cube, square in X/Z (only the larger of X/Z is read),
  max 64×64×64 blocks. **Eye height = Y of the hitbox bone's pivot; must be > 0** or the
  mob takes suffocation damage. `hitbox` is deleted on load → never animate it.
- **Shadow bone `shadow`**: one cube, the larger width = shadow diameter.
- **Emissive**: separate texture with Render Mode = Emissive, applied to faces (client 1.21.2+).
- **Animated textures**: config `Model-Generator > Create MC-META` generates .mcmeta.

## Bone behavior tags

`h_head`: tag `h_`, id `head`.

| Tag | Meaning | Notes |
|---|---|---|
| `h_` | Head: follows look direction | children must also be `h_` to follow |
| `hi_` | Inherited head: all children follow too | usual choice for a head with ears/hair |
| `h[yaw=60;pitch=30;speed=10]_`, `hi[...]_` | head limits | yaw, pitch, minyaw, maxyaw, minpitch, maxpitch, speed (deg/tick) |
| `mount` (exact name) | driver seat, cube-less | needs `drive=true` + `mountmodel` |
| `p_` | passenger seat, cube-less, many allowed | `ride=true`, `mountmodel{driver=false}`; can carry a player through an animation |
| `ir_` / `il_` / `ih_` | held item: right hand / left hand / head, cube-less | `SetItemModel` |
| `tag_` | nametag / HP bar anchor, can be animated | `model{...;nametag=<id>}` |
| `l_` | leash point, cube-less | `Leash` / `LeashSelf` |
| `g_` | ghost bone: internal, no entity unless rendered via ChangePart | |
| `b_` | AABB sub-hitbox (square base, doesn't rotate) | |
| `ob_` | OBB sub-hitbox (any size, rotates with parent) | |
| `seg_` / `segf_` | procedural segment chain — **cube-less since R4.0.7** | `Segment` mechanic |
| `tl_` / `tlf_` | procedural tail — **cube-less since R4.0.7** | `Segment` mechanic |
| `jig_` / `jig[stiff=0.15;damp=0.25;grav=0;angle=45;repeat=1]_` | **spring physics** (ears, tails, hair, ribbons) | defaults shown; `JiggleImpulse` kicks them |
| `ik[minx=0;maxx=140]_` | joint limits for IK chains (Blockbench degrees) | minx..maxz |
| `phead_ prarm_ plarm_ pbody_ prleg_ plleg_` | player-skin limbs (cubes inside ignored) | `ModelPlayerSkin`; core shader |
| `limb[type=right_forearm]_`, `limb[type=head;armor=true]_`, `limb[type=cape]` … | fine player limbs / armor / cape / elytra | 1.21.2+ for armor |

Tags combine: `hi_limb[type=head;armor=true]_head`.

**Character recipe:** head `hi_head` (ears + hair inherit head turn); ears `jig_` or hand
animated; a visible tail = chain of cube-bearing `jig_` bones (tl_ needs cube-less bones);
long hair/ribbons `jig_`; empty `ir_` bone at the palm for weapons; empty `p_` bone in a hand
for grabbing a player.

**MCP rig detection with tags:** `get_rig` still recognises `hi_head` and `jig_tail_*`, so tags
can be applied before animating. Gotchas: a bone named `chest` is taken as the spine's chest
(rename partial-geometry bones, e.g. `bust`); a cube-less `ir_` bone under the forearm is taken
as the hand; wrapper bones `*_cube` must come AFTER the next limb segment in the children list
(re-`addTo(parent)` moves a child to the end) or get_rig takes the wrapper as the next segment;
hands must be called `hand_*` (`claw_*` is not detected).

**Naming style:** lower_snake_case, side suffix last; `root > body (pivot at waist) > head /
arm_upper_x > arm_lower_x > hand_x`; legs `leg_upper_x > leg_lower_x > foot_x` directly under
`root`; use [role-based cube names](../../blockbench/references/projects.md#new-parts) such as `visor`, `visor_layer`, `slat_1`, `slat_2`. Keep required bone tags and selector names intact.


## Common failures
- Model hurts itself → hitbox pivot Y ≤ 0.
- Shows vanilla items / wrong parts → old resource pack; re-apply the generated one.
- Rotated cube looks snapped/wrong in game → illegal cube rotation; rotate its bone instead.
- Head doesn't turn with body parts → used `h_` without tagging children; use `hi_`.
- Animation jitters/drifts → off-grid keyframes, bezier, or unclosed loop.
- Animation doesn't auto-play → name isn't exactly `idle`/`walk`/… .
- Lag with many mobs → too many cube-bearing bones; merge rigid parts.
