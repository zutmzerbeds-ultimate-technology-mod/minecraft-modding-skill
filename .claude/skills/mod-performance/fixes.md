# Known problems and fixes

Common problems to start with. One entry per confirmed fix: symptom, cause, fix, what does not work. Add one only after it is verified in game.
Merge repeats.

## Very low FPS when looking at trees

- **Cause:** leaf models had faces without `cullface`
- **Fix:** add `cullface`
- **Does not work:** turning the far terrain off

## Low FPS in every forest

- **Cause:** the distant terrain renderer checked chunk cover for every tile each frame
- **Fix:** skip tiles far past the loaded chunks at once

## Millions of hidden leaf and branch faces

- **Cause:** faces deep in a crown were drawn
- **Fix:** skip faces between inner leaves and twigs closed in on all six sides
- **Does not work:** hiding only toward full leaf blocks, which loses part of the gain

## Far plants cost too much

- **Cause:** full models at any distance
- **Fix:** keep half of each kind of part, so the mix of leaves and flowers stays
- **Does not work:** every second part (thin meadow), only the largest parts (flowers vanish)

## Long freezes after a huge explosion

- **Cause:** one light job per removed block
- **Fix:** collect light checks per chunk and send one job per chunk per tick

## Server freezes near ungenerated land

- **Cause:** `getChunk` generates the world on the server thread, and `hasChunk` or `isLoaded` only check the ticket
- **Fix:** use `getChunkNow` and skip or wait for chunks that are not ready

## Tick lag while blocks fall

- **Cause:** the whole list of changes copied each tick
- **Fix:** resume an unfinished batch and report only the surface

## Low FPS on a laptop with two graphics chips

- **Cause:** Java ran on the built-in chip
- **Fix:** set `java.exe` of the JDK to high performance, and check `GL info` in the first log lines

## Moving a calculation to the GPU made it slower

- **Cause:** sending the world to the card took longer than the calculation
- **Fix:** time the transfer and the share of the parallel part before writing it
