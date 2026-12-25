# Known problems and fixes

Common problems to start with. One entry per confirmed fix: symptom, cause, fix, what does not work. Add one only after it is verified in game.
Merge repeats.

## Players say the screen looks AI-made

- **Cause:** one even tone and no structure
- **Fix:** flat tones with drawn structure, hue-shifted shadows and lights, slots shaped by their use
- **Does not work:** per-pixel noise

## GUI does not show or has a wrong size

- **Cause:** wrong texture path or size, or an empty file
- **Fix:** check the path, the size and that the file is not 0 bytes

## Screenshots miss tooltips and animation

- **Cause:** a screenshot is still
- **Fix:** test hover and running state separately
