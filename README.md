# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/ziberwew/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/ziberwew/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

"The World in One Day" - a one-page newspaper image summing up the world's news of Thursday 3 December 2026: 36 verified stories across 9 regions, with a stat strip, a UTC timeline, three drawn lead stories with WHY IT MATTERS, a dotted world map with numbered pins, confidence labels (OFFICIAL / CONFIRMED / REPORTED / CLAIM / ONGOING) and a date-check box. The finished 1024x1024 image ships as `entry.png`; `main.py` only copies it to the output directory (Python standard library only, deterministic byte-for-byte). `render.py` and `stories.py` are the local build tools that produced the image from wire reporting (Reuters, AP, BBC, NYT, Le Monde, CNBC and others).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=ecrey62w&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
