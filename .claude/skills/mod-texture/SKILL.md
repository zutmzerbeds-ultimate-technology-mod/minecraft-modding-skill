---
name: mod-texture
description: Make or change block, item or entity textures for a Minecraft mod, or a script that draws them. Use before touching a PNG or a texture generator.
---

# Textures

Noise and flat fill both fail. What works is **drawn structure with a few clean shades**.

## 1. Look first

Open a real photo of the material, a vanilla texture of the same kind, and the best texture the mod already has.
Name in one line what makes the material recognisable (oak: long broken vertical ridges). Draw that and little else.

## 2. Draw

1. Palette: one ramp of 4-7 shades per material. Shift the hue between shades, not only the brightness.
2. Big shapes, in 2-4 px patches and short uneven runs. Place them by hand as a 16-row letter map, or from the material's
   structure. Never from a random number per pixel.
3. Light from the top left. A transition shade between the darkest and the lightest.
4. One focal feature, two at most. Then stop.
5. One viewpoint for the whole object. From above you see the tops of all parts and never an underside, and a nearer part
   covers what is behind it.
6. Equal parts are drawn equal. A round body ends in a curve, not a straight cut.

Do not write: brightness times a random factor per pixel, a top-to-bottom gradient on a tiling block, a mineral over a
speckled rock, or a photo scaled down to 16 px.

## 3. By kind

- **Rock:** igneous is interlocked crystals or fine and even, sedimentary is layers or grains, metamorphic is bands.
- **Ore:** recognisable by shape in greyscale, on the lightest and the darkest host rock.
- **Item:** recognisable as a black silhouette. Outline in a dark shade of its own colour. Items that share a shape need a
  second difference besides hue.
- **Machine:** an obvious front. Running and stopped differ in brightness or shape.
- **Variants:** see section 4. If two can't be told apart, make one.
- **Size:** one resolution for the whole mod, normally 16x16.
- **Vanilla:** look and measure, never ship a recoloured vanilla PNG.

## 4. Repeated blocks always get variants

A block that covers large areas always has several looks: rock, soil, sand, bark, planks, leaves, walls, bricks, floors, roofs.
They are part of the finished texture, not an extra.

- At least 3 looks, 4-6 for what fills whole landscapes. Choose them at random in the blockstate:
  `"": [{"model": "a"}, {"model": "b"}, {"model": "c"}]`
- Each look has its own arrangement of shapes. A tint, a new noise seed, a mirrored or a rotated copy does not count (rotation
  also turns the light round).
- Same palette, same average brightness, and edges that fit every other look, so no block stands out.
- No eye-catching spot in a common look. A rare one may have it, with a low `weight`.
- Not for items, machines, or a pattern that must be regular.
- Check a mixed wall: `python3 tools/texture_check.py --wall /tmp/wall.png <all looks>`. If you can find the same block twice
  at a glance, redraw.

## 5. Check, every time

```
python3 tools/texture_check.py <files>
python3 tools/texture_check.py --sheet /tmp/sheet.png <new files> <reference files>
python3 tools/texture_check.py --compare /tmp/compare.png <changed files>
```

(`python` on Windows.) The sheet shows 1x, 8x, greyscale and tiled 3x3. Answer:

1. Can you say what it is at 1x?
2. Does a stripe, seam or spot repeat in the 3x3?
3. Does it sit beside the reference as if one person made both?
4. Is every part seen from the same viewpoint?
5. Which pixels can go without losing anything? Remove them.

At most 3 rounds, then a screenshot in game, and the user decides. Reading 16 px art is a weak point of yours, so never report
"looks good": show the picture. The limits in the script are starting values. Tune them with `--vanilla <client jar>`.

## 6. A batch

Make 2-3 textures of the family, show them, and wait for a yes. Then do the rest in the same style.
After any remark by the user, add its rule to `fixes.md`. Leave approved textures alone.
