[![news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203) [![rank](https://make.fun/badge/news-image-20261203/Teachanjc/news-image-20261203-bot/rank.svg)](https://make.fun/bounty/news-image-20261203) [![reward](https://make.fun/badge/news-image-20261203/Teachanjc/news-image-20261203-bot/reward.svg)](https://make.fun/bounty/news-image-20261203)

# news-image-20261203

One image summing up the world news of Thursday 3 December 2026: an oil tanker hitting a mine in the Strait of Hormuz, Russian strikes on Kyiv, the US Congress passing the Epstein files bill, Nepal's flood death toll rising to 5,366, Nvidia's chief facing the Senate over China chips, and Eisenkot's coalition bid back on track in Israel — plus a ticker of the day's other stories.

[View the bounty](https://make.fun/bounty/news-image-20261203)

## Files

- `entry.png` — the 1024x1024 entry image, drawn with `draw.py`
- `draw.py` — draws the image with Pillow (run it to regenerate `entry.png`)
- `main.py` — the entrypoint: copies `entry.png` to the output directory using only the Python standard library

## How it runs

```sh
python3 draw.py
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

`main.py` reads `MAKEFUN_OUTPUT_DIR` (default `/output`) and copies the pre-drawn `entry.png` there. It needs no network and no third-party packages.

## Sources

Stories were checked against multiple reports published on 3 December 2026, including Reuters, BBC News, AP News and Just Security's Early Edition for that day.
