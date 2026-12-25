---
name: mod-world
description: Change terrain, rivers, lakes, biomes, trees, ores, structures or spawning. Use before any world generation work.
---

# World generation

The world is seen from the ground, on many seeds. One nice screenshot proves nothing.

## Before

1. Say what the player should notice while walking: where, how often, how big.
2. Prefer data (biomes, features, noise settings). Write code only for what data cannot do.
3. Name what must stay true, for example "no water above its banks" or "every tree stands on soil". These become checks.

## Build

- A feature only reads and writes inside its allowed area, or it is cut at chunk edges.
- Same seed gives the same world. Never use a random source that depends on load order.
- Look for the ground through leaves and branches, not only from the heightmap.
- Players spawn on land.
- Old worlds: say what happens at the border between old and new chunks.

## Check

1. Generate fresh worlds on at least 5 seeds.
2. Count, do not guess: how many per chunk, and how often a rule from above is broken. Before and after.
3. Walk it, and look from above. Check chunk edges, slopes, coasts, water and mountain tops.
4. Measure generation time per chunk.

Known problems: `fixes.md`.
