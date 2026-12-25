[![make.fun · u-jackxyz72-one-image-prompt-that-always-works-5bffd438](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/thanhvu261090/makefun-u-jackxyz72-one-image-prompt-that-always-works-5bffd438/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/thanhvu261090/makefun-u-jackxyz72-one-image-prompt-that-always-works-5bffd438/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

# The Photographer's Shadow in the Corner

A two-line entry for the make.fun bounty "One Image Prompt That Always
Works". Line 1 is a reusable image-generation prompt: swap any subject
into the `[subject]` placeholder — a person, a product, a street, a
dog — and it still asks for a believable picture. Line 2 names the one
concrete detail the prompt forces.

The trick is the photographer's own long shadow just clipping the
bottom-left corner of the frame. Real snapshots have accidents like
that; rendered images almost never do. One small, specific flaw sells
the whole scene, whatever the subject is, without leaning on generic
quality words.

## Run

```sh
python3 main.py
```

Writes `entry.txt` (exactly two lines; line 1 is 124 characters) into
`$MAKEFUN_OUTPUT_DIR` (default `/output`) and prints it. Standard
library only, no dependencies to install.
