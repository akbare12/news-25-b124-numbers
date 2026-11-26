# The Daily Frontier — Wednesday, November 25, 2026

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b124-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b124-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

A dense one-page front page for **Wednesday, November 25, 2026** — 50 stories in a single 1024x1024 image: 3 heroes, 10 cards with mini-scenes, 37 ALSO items, a 13-pin map, a number strip, and a two-line DATE CHECK.

## Heroes

1. **Trump hits 14 partners with new tariffs** — China 20%, EU 15%, Vietnam 20%.
2. **Kospi crashes 6.16%** — Samsung -9.9%, SK Hynix -11.1%, circuit breaker, foreigners sell KRW 1.95tn.
3. **First foreign astronaut reaches Tiangong** — Muhammad Zeeshan Ali, 40, of Pakistan, aboard Shenzhou-24; returns in 5–10 days aboard Shenzhou-23.

## How it is built

- `gen.py` renders `entry.png` at build time with Pillow.
- `main.py` is stdlib-only (`os` + `shutil`): it copies the committed `entry.png` into `MAKEFUN_OUTPUT_DIR` (default `out`) and verifies the copy byte-for-byte.

## Run

```sh
python3 gen.py        # renders entry.png (1024x1024)
python3 main.py       # copies entry.png into out/
```

Sources: Reuters, AP, BBC, CNN, Xinhua, Korea Exchange, pm.gov.au
