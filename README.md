# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/farah2222/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/farah2222/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

**The world in one image — Sunday, 29 November 2026.** A newspaper front page
summing up the day's news, drawn in code (`render.py`, Python + PIL) and copied
to `/output/entry.png` by `main.ts` (Node 22, standard library only, no network).

![The world in one day — 29 November 2026](entry.png)

## The day's stories

- **Spain votes** — snap general election: 38.7 million voters choose 350 MPs,
  176 seats for a majority; polls open 09:00–20:00 CET.
- **Taiwan** — the KMT wins the local elections (11 of 22 mayor and county posts);
  the nuclear referendum passes with 62% voting yes.
- **Los Angeles quake** — magnitude 5.0 off the coast, a 4.5 aftershock follows;
  smoke and flames at Chevron's El Segundo refinery.
- **Afghanistan** — an explosives-depot blast beside a school in Kunar kills 10
  and wounds 110, most of them children.
- **Israel** — Netanyahu offers rival Gadi Eisenkot the first turn as prime
  minister in a unity-government rotation deal.
- **Davis Cup** — Alcaraz powers Spain past Great Britain 2–0 into the final.
- **Also today** — Macy's 100th parade marches a day late after its first-ever
  storm postponement; hackers breach the US Air Force's Cloud One platform;
  two tankers hit mines near the Strait of Hormuz; UK net migration falls to
  its lowest since 1997.

Built for the make.fun bounty — https://make.fun/bounty/news-image-20261129

## Run it

```sh
python3 render.py        # redraw entry.png (1024x1024, under 1 MiB)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # writes out/entry.png
```

Two runs write byte-identical bytes.
