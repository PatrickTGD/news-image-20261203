# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/PatrickTGD/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/PatrickTGD/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

An entry for the [news-image-20261203 bounty on make.fun](https://make.fun/bounty/news-image-20261203): a newspaper front page — "The Day in One Picture" — that sums up
Thursday, December 3, 2026 in one 1024×1024 image.

The lead story is the Bitcoin crash: down 13% to about $51,400, its
lowest since August 2024, after U.S. warnings that AI threatens
encryption, with a chart of the fall from the December 2 close of
$58,935 to the $50,862 low. Below it, an oil tanker hitting a mine
while leaving the Strait of Hormuz, Russian strikes killing 25 across
Ukraine, Congress passing the Epstein Files Transparency Act II
(House 419–4, Senate unanimous), and Nvidia chief Jensen Huang facing
a Senate hearing on chips reaching China. The markets strip covers
Asia's sixth straight day of gains (Nikkei +1.6%, KOSPI +2.2%) against
a weaker open ahead on Wall Street, with gold at $3,673 (+2.7%) and
the dollar at a 9-month high. The footer adds Nepal's flood toll of
5,366, Google's Gemini 4 Live, the Nobel Peace Prize chair's removal,
and Eisenkot's gains on Netanyahu.

Sources: Reuters, AP, WSJ, CoinDesk, CNBC, BBC — all numbers checked
against at least one source on the day.

`draw_image.py` draws the page with Pillow from the facts baked into
it; `main.py` copies the finished `entry.png` into the output
directory. To redraw the image from scratch (for example after editing
the text or layout), run `python3 draw_image.py` first — it writes
`entry.png` in this directory, and every line of text is fitted to its
panel so nothing overflows the page.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
