# Java item routing from 1.21.4

Use the effective client pack, including overlays. An item with `minecraft:item_model=demo:devices` reads `assets/demo/items/devices.json`. Its selected model can live several directories deeper. Do not append a model folder to the item definition ID. Resource locations omit file extensions.

```json
{"model":{"type":"minecraft:select","property":"minecraft:custom_model_data","index":0,
  "cases":[{"when":"lens","model":{"type":"minecraft:model","model":"demo:item/devices/lens"}}],
  "fallback":{"type":"minecraft:model","model":"minecraft:item/paper"}}}
```

- A select case matches the exact string in `custom_model_data.strings[index]`. A list of values in one `when` shares a branch.
- A `minecraft:range_dispatch` over the same property reads `floats[index]`. After scaling, select the greatest qualifying threshold. Keep entries sorted and test below, on and above each boundary. An unmatched value uses fallback when present.
- Here `assets/demo/models/item/devices/lens.json` could use parent `minecraft:item/generated` and layer0 `demo:item/lens`. That texture resolves to `assets/demo/textures/item/lens.png`.
- Check tooltip styling independently. A `minecraft:tooltip_style` ID such as `demo:metal` uses GUI sprites under `assets/demo/textures/gui/sprites/tooltip/` named `metal_background.png` and `metal_frame.png`. Verify scaling metadata on the target client.

Run [check_item.py](../scripts/check_item.py) from its directory with the pack root, definition and actual component JSON.

```sh
python -B check_item.py PACK demo:devices '{"strings":["lens"]}'
```

The check follows one selected route, inherited textures, face aliases and PNG signatures. It assumes vanilla assets exist externally. It does not evaluate conditions, pack layering, rendering or client version compatibility.
