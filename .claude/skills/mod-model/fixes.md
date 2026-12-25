# Known problems and fixes

Common problems to start with. One entry per confirmed fix: symptom, cause, fix, what does not work. Add one only after it is verified in game.
Merge repeats.

## Faces flicker when the camera moves

- **Cause:** two faces less than 0.1 px apart fight for the same depth
- **Fix:** move them at least 0.25 px apart, or put them in one plane without overlap
- **Does not work:** moving them by a hair more

## OBJ parts ignore their tint colour

- **Cause:** the material has no tint index
- **Fix:** on NeoForge, add `neoforge_TintIndex 0` to the material in the .mtl file

## Stretched textures

- **Cause:** UVs were fitted to the face, not to its size
- **Fix:** give every face the same pixel density

## Parts float or do not match

- **Cause:** parts were modelled one by one without checking what carries them
- **Fix:** walk through the parts and name the support of each; keep one cross-section per part

## Low FPS from a bushy model

- **Cause:** inner faces had no `cullface`
- **Fix:** set `cullface` on every face a neighbour can cover
