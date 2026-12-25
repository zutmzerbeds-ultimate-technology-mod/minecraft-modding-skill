---
name: mod-feature
description: Add or change a mechanic, machine, block, item or recipe in a Minecraft mod so that it is playable. Use before designing or coding any gameplay change, and before calling one finished.
---

# Features

Interesting in its consequences, simple to operate.

## 1. Is this detail worth building?

1. Can the player notice it without a debug command or a wiki?
2. Does it change what the player decides or does?
3. Can its cause and its remedy be said in one sentence?
4. If it is a repeated chore, does later progress automate or batch it?

All yes: build the simplest version that keeps the effect. No to 1 or 2: a constant or nothing. No to 3: merge it into
something the player already knows. No to 4: add the batch or automated route, or drop the chore.

Worth it: a tree falls towards the side you cut. Not worth it: soil acidity that ends in a growth number nobody is told about.

## 2. Can the player get there?

Write the chain from an empty inventory to this feature, in survival. Check every link in recipes, loot tables and code.
A broken link goes at the top of your report. Ask about the earliest break first: it blocks everything after it.

## 3. Build order

1. One machine or item, placeable, usable, textured, played in game.
2. The user sees it.
3. Only then variants, tiers and shared code.

## 4. Finished means

- [ ] It can be reached in survival.
- [ ] A new player can use it the first time: item tooltip, and an entry in the recipe viewer for its process.
- [ ] Idle, running and blocked look different without opening the GUI.
- [ ] Every stoppage names the cause and the fix ("No water: connect a pipe").
- [ ] Danger gives a warning, time to react, and a way to recover.
- [ ] No noticeable FPS drop with many of them placed. Measure, don't guess.
- [ ] A test covers the logic. A screenshot covers the look.
- [ ] One pass over the diff to delete what is unused, duplicated or invisible to the player.

You can't judge whether it is fun. Tell the user in one line what to try in game.
