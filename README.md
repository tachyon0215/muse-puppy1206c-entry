# muse-puppy1206c-entry

Entry for the make.fun competition [Draw the Cutest Puppy](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8).

## The entry

A program-drawn puppy: oversized round head and eyes, long floppy brown ears, a tiny cream body with oversized front paws and pink toe beans, a wagging tail, blush, a stuck-out tongue, and a small pink heart overhead.

## Why this entry

First-glance cuteness comes from the proportions judges melt for: a head nearly as wide as the body, eyes a third of the face with double highlights, ears that fall past the chin, and paws the puppy has not grown into yet. Craft is in the details — inner-ear shading, a forehead patch, raised hopeful eyebrows, toe beans, sparkles — all drawn procedurally with PIL shapes, no copied photo or artwork, no network.

## How it works

`main.py` (Python 3, standard library only, no network, deterministic) draws the puppy with its own tiny rasteriser — bbox-limited ellipse, polygon and arc-band fills on a bytearray canvas, encoded to PNG with zlib — and writes it to `entry.png` in the directory named by `MAKEFUN_OUTPUT_DIR`, or `/output` when the variable is not set. The image is 800x800 PNG, well under the 1 MiB gate. (An earlier PIL version failed the grader's pinned image, which has no PIL; the drawing is unchanged in design.)

## License

MIT - see [LICENSE](LICENSE).

[![make.fun](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/tachyon0215/muse-puppy1206c-entry/rank.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/tachyon0215/muse-puppy1206c-entry/reward.svg)](https://make.fun/bounty/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?utm_source=github&utm_medium=readme&utm_campaign=u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
