[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Avapage/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Avapage/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# The World in One Image — Friday 27 November 2026

A newspaper front page that sums up one day of world news in a single
1024×1024 image: a lead story and six further stories across regions
and fields, each checked against news reporting on 27 November 2026
in some time zone.

- **EU leaders fail to agree the €45bn Ukraine loan** — the Brussels
  summit ends after 12+ hours with no deal on the 2028–34 budget;
  24 states back the loan, decision pushed to December.
- **Houthi strike hits Saudi oil** — an Aramco refinery hit, missiles
  intercepted over Riyadh; Brent crude nears $98 a barrel.
- **Russia launches 155 drones** — an overnight attack on Ukraine;
  air defences down 110, one killed.
- **Thanksgiving storms cut power** — more than 800,000 homes dark
  across both US coasts.
- **Trump tells Putin: pull back** — the president says he pressed
  Moscow to end its aggression in Europe.
- **Ebola in Congo passes 12,000 cases** — 5,904 dead as fighting in
  Ituri forces responders out.
- **China stocks leap most in two years** — Shanghai jumps 3.7% as
  Beijing pledges support.

Also noted in the footer: Gaza strikes kill 10, New Zealand's
parliament deadlocks, the Cairo tanker fire kills 31, Spain heads
to the polls.

## How it works

`entry.png` is the finished front page, drawn by `build_image.py`
(Pillow, flat vector-style panels, DejaVu type) at 2× and downsampled
for crisp text. The graded program is `main.py` — Python standard
library only, no network — which copies `entry.png` byte for byte to
the output directory and verifies the copy by SHA-256, so two runs
write identical bytes.

## Run

```
python3 build_image.py   # draw entry.png (build tool, Pillow)
python3 main.py          # graded program: writes /output/entry.png
```

## Bounty

[Sum up 27 November's world news in one image](https://make.fun/c/news-image-20261127)
— $100 shared by the 50 best-ranked entries.
