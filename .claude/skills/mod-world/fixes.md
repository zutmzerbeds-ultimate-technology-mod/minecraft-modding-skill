# Known problems and fixes

Common problems to start with. One entry per confirmed fix: symptom, cause, fix, what does not work. Add one only after it is verified in game.
Merge repeats.

## Things meant for the ground end up in tree crowns or never appear

- **Cause:** branches block movement, so `MOTION_BLOCKING_NO_LEAVES` stops in the crown
- **Fix:** go down through leaves and branches to real ground

## Water stands in walls above the ground

- **Cause:** a stream kept its own bed height over lower ground
- **Fix:** keep the depth over the local ground
- **Does not work:** scheduled water ticks, which spilled the rivers

## Trees or logs stand on a plinth or in the air

- **Cause:** the feature ignored partial soil layers
- **Fix:** treat layered soil as ground, and guard it with a GameTest

## Forest does not load in a test

- **Cause:** the camera was a spectator
- **Fix:** fly in creative

## A test passes only sometimes

- **Cause:** a random seed or absolute coordinates; GameTest positions change each run
- **Fix:** use a fixed seed and coordinates relative to the test
