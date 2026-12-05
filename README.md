# The World — Friday 4 December 2026

[![Make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/hioraeriska/news-image-20261204-v2/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/hioraeriska/news-image-20261204-v2/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image that sums up Friday 4 December 2026: 36 real dated stories
from 7 regions, drawn as a newspaper front page.

- 3 hero stories (Kyiv strikes, Bitcoin crash, Nvidia slide), each with
  its own drawn scene, a data-viz number, and a WHY IT MATTERS line.
- 10 standard stories, each with its own drawn scene and data-viz.
- 23 more stories as one-line briefs, each with a source.
- A top numbers strip, region-count chips, a horizontal UTC timeline,
  a schematic world map, an EXCLUDED strip naming stories from other
  days, a confidence legend (OFFICIAL / CONFIRMED / REPORTED / CLAIM),
  and an EDITOR'S NOTE.

Every story is dated Friday 4 December 2026 only. Stories from other
days are named in the EXCLUDED strip with the reason they were left out.
All scenes are drawings, not photographs.

`draw.py` renders the page once into `assets/entry.png` (1024x1024).
`main.ts` (and the `main.py` fallback) copy that PNG byte-for-byte to
the output directory, so the program is deterministic: two runs give
identical bytes.
