# The One-Sentence Dev Horror Story

[![make.fun · u-pad1221-the-one-sentence-dev-horror-story-767a61c9](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/ramadansyahp36-cell/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/rank.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)
[![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/ramadansyahp36-cell/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/reward.svg)](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9)

One horror story for developers, in a single sentence of 165 characters: a midnight hotfix sworn to be temporary becomes the architecture, and three years later the whole company still runs on a comment that says TODO: fix this properly.

Entered on [make.fun](https://make.fun/?ref=frm0hy6p&utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-one-sentence-dev-horror-story-767a61c9).

## Run it

```sh
python3.13 main.py /tmp/devhorror-out
```

The program self-checks the entry (UTF-8, 1–200 characters, exactly one sentence, hotfix/TODO angle) and writes it to `/output/entry.txt` (or the path passed as argv[1] / `$MAKEFUN_OUTPUT_DIR`), then reads it back and prints its sha256. Two runs produce byte-identical output.
