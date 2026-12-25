---
name: mod-effects
description: Make or change smoke, clouds, fire, explosions, particles or other visual effects and shaders. Use before writing any effect.
---

# Effects

Most failed attempts came from tuning random noise by hand. Start from footage, and change the method when tuning stalls.

## Before

1. Find real footage or photos at several moments. Describe the shape at each: start, growth, peak, fade.
2. Ask the user which moment matters most and how much FPS it may cost.
3. Pick the cheapest method that can give that shape:

| Look | Method |
|---|---|
| Sparks, thin smoke, dust kicks | Particles |
| A flash, a ring, a glow | One mesh or a screen effect |
| Thick smoke or clouds you can fly round | A volume drawn by a shader |

## Build

- Large silhouette first, in one flat tone. Show it. Billows and colour come after the shape is right.
- Real motion is uneven in time and strength. An even push gives a perfect ball.
- Time in seconds and size in blocks, never "per frame".
- Texture detail moves with the smoke. It does not slide over it.
- Always have a cheap version and an off switch.

## Stop rule

After 3 rounds of tuning that the user still rejects, stop. Say what the method cannot do and propose another one.

## Check

Screenshots at fixed moments from near, far, above and from the edge, with FPS. With and without a shader pack.
Two at once. On a slow and a fast machine if you can.

Known problems: `fixes.md`.
