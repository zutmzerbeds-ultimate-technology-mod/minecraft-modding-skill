---
name: mod-test
description: Run a mod in game, take screenshots and clean up afterwards. Use before any test launch, and before saying that something works in game.
---

# Testing in game

Compiling proves nothing about looks or feel. "Works" means seen in game or covered by a GameTest.

## Before launching

1. Count running game **processes**, not window titles. If any Minecraft is open, stop and ask the user.
2. Back up what you will change: `build.gradle`, `run/options.txt`.
3. Copy a save to a throwaway world. Never test in the user's worlds.

## Run

1. Add `programArguments.addAll '--quickPlaySingleplayer', '<world>'` to the client run in `build.gradle`.
2. Set `pauseOnLostFocus:false` in `run/options.txt`.
3. Build the scene with commands or a small datapack. Fly in **creative**: a spectator may not load terrain.
4. Take screenshots from a temporary client hook in a `devtest` package. For looks: near, at about 8 blocks, and far; day and
   night; next to vanilla blocks.
5. Check the log for `Failed to load model`, missing textures and exceptions.
6. Open the screenshots and judge them yourself before the user does.

For a before/after claim, use the same world, seed, spot, time and settings in both runs.

## GameTests

Run only those for what you changed. A test that never failed proves little: run it once with the fix removed. Mock players
are always creative and may keep no items, so use a custom survival player when that matters.

## Afterwards

Restore the backed-up files, delete the test world and the `devtest` hook, and move your screenshots out of the user's folder.
Report what you saw, what you did not check, and show the screenshot.
