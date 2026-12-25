# Known problems and fixes

Common problems to start with. One entry per confirmed fix: symptom, cause, fix, what does not work. Add one only after it is verified in game.
Merge repeats.

## Smoke looks solid, like rock or a ball

- **Cause:** hand-tuned noise and an even push
- **Fix:** change the method: a real fluid or volume, with bursts uneven in time and strength
- **Does not work:** more rounds of noise tuning

## A flat wall cuts the cloud

- **Cause:** the simulation box ends in a straight band
- **Fix:** fade it out along an uneven dome
- **Does not work:** a band along the box edge

## Amount of smoke depends on FPS

- **Cause:** bursts were sampled once a frame
- **Fix:** give the gas a fixed total volume and average each burst over the step

## Texture slides over the smoke

- **Cause:** noise drifts with time
- **Fix:** fix the noise to the smoke and let it move with the cloud

## Smoke comes through walls

- **Cause:** bursts start behind the block
- **Fix:** stop the burst at the first block on the way from the blast

## Wrong colour or missing under shader packs

- **Cause:** the pack draws over the effect
- **Fix:** draw the effect over the finished picture of the pack
