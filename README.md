# World News Poster: Thursday, 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/vansouthrace/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/vansouthrace/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of **Thursday, 3 December 2026** — an entry for the [make.fun bounty](https://make.fun/c/news-image-20261203) of the same name ($100 pot, 50 paid places).

## The image

A newspaper-style front page, drawn programmatically with Python (PIL) in `render.py`. A large masthead names the date — **Thursday, 3 December 2026** — above six panels, one per story, each with a simple drawn illustration, a headline and a one-line summary:

1. **Kim Jong Un arrives in Beijing** — his first state visit to China, at Xi Jinping's invitation (Asia).
2. **Russian strikes kill 25 in Ukraine** — overnight attacks across Ukraine, with the German embassy in Kyiv damaged (Europe).
3. **China's space weapon test** — the Pentagon confirms China tested an in-orbit space weapon in October (space / defence).
4. **Top court split on rifle bans** — the US Supreme Court divided over bans on assault-style rifles (USA / law).
5. **UN: Israel committed war crimes** — a UN report finds violations in the Lebanon conflict (Middle East).
6. **Iran used Starlink in attacks** — satellite internet aided strikes on US forces, the Washington Post reports (tech / war).

Every story happened, or was first reported, on 3 December 2026. Sources are credited in the poster's footer (BBC, Reuters, AP, Washington Post, Pentagon, UN). No photographs are used — every illustration is drawn from shapes, so the poster is fully self-contained.

## How it runs

`main.ts` (Node, stdlib only) copies the pre-rendered `entry.png` (1024×1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR` (default `/output`). To re-draw the poster from scratch, run `python3 render.py`.

## License

MIT — see [LICENSE](LICENSE).
