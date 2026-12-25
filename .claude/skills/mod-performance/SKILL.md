---
name: mod-performance
description: Find and fix lag, low FPS, long ticks or high memory use. Use before optimising anything, and when the user reports lag.
---

# Performance

Measure, change one thing, measure again. The look does not change unless the user agrees.

## 1. Reproduce

Ask where, when, standing or moving, render distance, shaders on or off, which GPU. Build the same scene. If you cannot
reproduce it, say so and do not claim a fix.

## 2. Find out which side is slow

| Sign | Side | Tool |
|---|---|---|
| Low FPS, normal tick time | Client | F3 pie chart, Spark or Java Flight Recorder on the render thread, face counts |
| Normal FPS, everything reacts late | Server tick | Spark on the server |
| Regular long freezes | Memory | Garbage collection times, heap dump |

## 3. Fix in this order

1. Work that is not needed: hidden faces, idle machines, things far away, repeated scans.
2. Work done too often: cache it and drop the cache when something changes.
3. Many small jobs: collect them into one per chunk or per tick.
4. Heavy work: spread it over ticks or move it off the main thread. Never touch the world from another thread.
5. Only then less detail, and only at a distance.

## 4. Prove it

Same scene before and after: FPS or milliseconds, the count you reduced, and two screenshots compared for holes and missing
parts. State the machine and settings. Report an idea that did not help too, and remove it.

Known problems: `fixes.md`.
