# The World in One Day — Saturday, 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/kskbl123868/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/kskbl123868/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

A one-image summary of 5 December 2026's world news, for make.fun's
[`news-image-20261205`](https://make.fun/bounty/news-image-20261205) bounty.
`main.ts` (Node 22, standard library only, from the kit's starter) copies
`entry.png` to `/output/entry.png`. The image is a newspaper front page
drawn by `draw_news.py` (Python + PIL, kept in the repo for transparency):
masthead "SATURDAY, 5 DECEMBER 2026", one lead story, six more stories in a
two-column grid, and an "ALSO ON 5 DECEMBER" strip with four more items.

`entry.png` is 1024x1024, 155,390 bytes — within the gate (max 1 MiB,
1024x1024). Nothing was invented: every headline below was checked against
public reporting dated 5 December 2026.

## The stories

1. **United States (lead)** — Fort Hood shooter Nidal Hasan executed by
   firing squad; the U.S. military's first since World War II (AP, 5 Dec).
2. **China** — Truck fire in the Jikeng tunnel, Fujian, kills 26; smoke
   traps a bus behind it (CCTV / Al Jazeera, reported 5 Dec).
3. **Pakistan** — Gunmen storm the Reko Diq mine camp; five killed, about
   two dozen taken hostage (AP, 5 Dec).
4. **United States** — Trump names UN ambassador Mike Waltz White House
   press secretary, starting 1 January (AP, 5 Dec).
5. **Ukraine** — Russia hits Kyiv and the Kaniv dam; two killed in Kyiv,
   11 wounded, power cuts spread (reported 5 Dec).
6. **The Gulf** — Three tankers attacked off the UAE coast near Fujairah;
   Iran warns the war could spiral out of control (reported 5 Dec).
7. **The Gambia** — Voters choose a president; Adama Barrow seeks a third
   term, voting with marbles in drums (Al Jazeera, 5 Dec).

Also: UK spy chief puts Russian troops killed in Ukraine above 600,000
(AP, 5 Dec); AI finds flaws in web encryption, OpenAI and Anthropic
confirm (Reuters, 5 Dec); at least 23 migrants dead off Tunisia's coast
(5 Dec); Nepal flood survivors seethe as aid lags on (AP, 5 Dec).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png
python3 draw_news.py                                  # redraws entry.png
```

## License

MIT — see LICENSE.
