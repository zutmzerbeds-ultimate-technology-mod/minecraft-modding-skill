---
name: mod-model
description: Make or change a 3D model for a machine, vehicle, item or block, as JSON or OBJ. Use before writing or generating any model.
---

# 3D models

Shape carries the detail. Surfaces stay calm.

## Before

1. Look at real photos from the front, the side and above. Write down the real size in metres and keep it (1 block = 1 m).
2. Decide the budget by role: a hero vehicle or machine gets a lot, a common or distant block gets few faces.
3. JSON boxes for blocks and simple machines. OBJ for round or slanted shapes.

## Build

- Every part touches what carries it. Walk through the parts one by one: what holds this?
- A part keeps one cross-section: a round lever does not get a square knob.
- An obvious front. Inputs and outputs visible, and marked the same way on every machine.
- Running and stopped look different without opening the GUI.
- Set `cullface` on every face that a neighbour can cover.
- Two faces are either in the same plane and not overlapping, or at least 0.25 px apart.

## Texture on the model

- Same pixel density everywhere, normally 16 px a block. Never stretch.
- Grain follows the part: wood along the beam, brushed metal along the pipe.
- A pattern continues round a corner. Bricks do not restart at an edge.

## Check

Render or photograph it from the front, back, above, below and in first person. Ask:

1. Does anything float, or pass through something else?
2. Is any texture stretched or mirrored text?
3. Does it flicker when you move?
4. Can you name it from 8 blocks away?
5. Which faces are never seen? Delete them.

Known problems: `fixes.md`.
