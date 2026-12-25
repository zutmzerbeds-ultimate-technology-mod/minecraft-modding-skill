# Rules for making a Minecraft mod

Fill in first: mod name, loader and exact version, Minecraft version, Java version, mappings, build command.

Priorities, in this order: **it is playable, it looks good, it fits together, there is a lot of it.**

## Scope: overdetailing is a fault

- Build what was asked, then stop. List further ideas in one line each, unbuilt.
- Before a feature, state in at most 5 lines: what the player does with it, what is in, what is out, how it is checked.
- One finished, playable thing comes before tiers, more kinds or a framework for it.
- Blocks that cover large areas (rock, soil, trees, walls, floors) always get at least 3 different looks.
- Simulate a value only if the player can notice it and act on it. Otherwise use a constant.
- Search the mod for an existing helper before writing one. When you replace something, delete the old one.
- Every item needs both a source and a use.
- Detail goes where the player looks: much on hero machines and vehicles, clear structure on blocks and items, little on
  common or distant things. Flat is as wrong as noisy.

## Load the skill before the work

| Work | Skill |
|---|---|
| Mechanic, block, item, recipe | `mod-feature` |
| Texture | `mod-texture` |
| 3D model | `mod-model` |
| Smoke, clouds, fire, explosions, shaders | `mod-effects` |
| Terrain, trees, biomes, ores, spawning | `mod-world` |
| Screen, HUD, tooltip | `mod-gui` |
| Lag, low FPS, memory | `mod-performance` |
| Launching the game, screenshots | `mod-test` |

Read its `fixes.md` before trying a fix. After a fix is confirmed in game, add it there, with what did not work.

## Hard rules

- Use only the versions named above. Before using a method that is new to this mod, find it in the decompiled sources. If it
  is not there, it does not exist. Never mix Forge, NeoForge and Fabric code, or code from other game versions.
- Common code never touches client classes. Game logic runs on the server. After work on networking, rendering or
  registration, start a dedicated server too.
- Special renderers only for parts that move. Idle machines do no work per tick.
- Never remove a recipe or item source without a replacement.
- Every text goes through language files.
- Other mods and vanilla show the level to reach. Never copy their textures, models or code without a licence that allows it.
- Say "works" only for what you saw in game or what a test covers. Say what you did not check.
- Commit or push only when the user asks.
