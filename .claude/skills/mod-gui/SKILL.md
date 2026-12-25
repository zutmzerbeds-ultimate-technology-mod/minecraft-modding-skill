---
name: mod-gui
description: Make or change a screen, HUD, tooltip or other interface of a mod. Use before drawing or coding any GUI.
---

# Screens

A screen belongs to its machine. The player understands it in five seconds.

## Before

1. Name the one question this screen answers, such as "why is it not running?".
2. Fix its era and tech level: a clay furnace has no digital display.
3. Sketch the layout in text and show it to the user before drawing.

## Draw

- Structure instead of noise: panels, frames, slots shaped by their use, a few flat tones.
- Shift the hue in shadows and lights. No even computer-green screens and no flat grey boxes.
- One place draws the eye: the process itself (flame, level, rotor).
- Numbers have units. Bars have marks for the limits that matter.

## Behave

- Opens and closes with the usual keys. Shows its own controls.
- Says why the machine stands still and what to do about it.
- Every slot shows what goes in it. Shift-click works.
- Fits GUI scale 2, 3 and 4, and the longest translation.
- The server decides. The client only shows and asks.

## Check

Screenshots empty, running, blocked and full, in every language of the mod. Then ask: what would a player who never read the
notes click first?

Known problems: `fixes.md`.
