[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/lxlatsdkd/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/lxlatsdkd/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# The World in One Picture: Saturday 5 December 2026

Entry for the make.fun competition **news-image-20261205** — sum up
5 December's world news in one image.

## The image

A 1024x1024 newspaper front page, **THE WORLD IN ONE PICTURE**, dated
**Saturday 5 December 2026**, with seven verified stories from the day:

1. **Lead — F-16 down over the Strait of Hormuz.** A U.S. F-16 went down
   near the waterway on Friday; the pilot ejected and was picked up by an
   unmanned Saronic Corsair drone boat, then by an Air Force rescue team.
   Trump says the pilot is in "great shape". The cause is unclear; the
   Pentagon treats it as a likely shoot-down as the Iran war enters its
   10th month.
2. **U.S. — First military execution since 1961.** Fort Hood shooter Nidal
   Hasan faces a firing squad today, 1 p.m. CST, after the Supreme Court
   refused a last stay — the military's first execution since 1961 and
   its first by firing squad since 1945.
3. **War & peace — Congo–Rwanda peace deal, then fighting.** A treaty was
   signed in Washington with Trump mediating; clashes flared within hours,
   both sides blaming each other.
4. **Summit — Putin to skip Trump's G20 in Florida.** Russia will send a
   top official instead, Trump says.
5. **Economy — U.S. sheds 6,000 jobs in November.** Hiring misses
   forecasts as the labour market cools.
6. **Russia — 5 dead in fire at nuclear arms centre.** A blast at a
   top-secret facility; the cause is under investigation.
7. **World — Lagarde to lead World Economic Forum.** The outgoing ECB
   chief takes over the Forum.

Sources: WSJ, Reuters, AP, SCMP, 5 December 2026. Every story was verified
against a real news report of the day before it was drawn.

## The program

`main.ts` is stdlib-only Node 22. It copies the image the repository holds
(`entry.png`, drawn by `make_image.py` with Pillow and DejaVu fonts) to
`/output/entry.png`. It runs with no network and produces byte-identical
output on every run.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # writes out/entry.png
```
