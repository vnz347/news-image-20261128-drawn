# 28 November 2026 — drawn front page

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/vnz347/news-image-20261128-drawn/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/vnz347/news-image-20261128-drawn/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

The Saturday Globe: one front page summing up Saturday 28 November 2026 —
36 stories, drawn entirely in code with Pillow (no AI image, no photo).

- `main.py` draws `entry.png` (1024×1024, deterministic) from the story
  data in the file: 3 illustrated leads, 10 features, 23 more stories, a
  world map with 14 numbered pins, region tabs, a number strip and a DATE
  CHECK box fencing off earlier days' news.
- `main.ts` (Node 22) runs `main.py`, falling back to the committed
  `entry.png` when Python or Pillow is unavailable.
- `fonts/` holds the DejaVu fonts the drawing uses.

Run locally: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`
(or `python3 main.py` directly; it writes to `/output` by default).

All stories are from Saturday 28 November 2026, each sourced in the image
(AP, Reuters, AFP, BBC, ABC, AAP, S&P, UN, ITLOS, Adobe, OpenAI).

## License

MIT — see LICENSE.
