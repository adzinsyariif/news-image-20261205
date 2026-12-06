# Sum up 5 December's world news in one image

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/adzinsyariif/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/adzinsyariif/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the make.fun bounty [news-image-20261205](https://make.fun/bounty/news-image-20261205):
one image that sums up the world's news of **Saturday 5 December 2026**.

The image is a broadsheet front page naming the day, with 26 sourced stories
across regions and fields (war, disaster, politics, economy, tech, crime,
environment, sport, science) plus the day's market closes. Every headline
traces to a source recorded in `NOTES.md`.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) copies the committed
`entry.png` to the output directory. `draw_entry.py` is the local PIL
script that drew `entry.png`; the grader does not run it.
