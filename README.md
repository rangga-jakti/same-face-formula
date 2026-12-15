# Same Face Formula: Mara Vale, Locked

[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/rangga-jakti/same-face-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/rangga-jakti/same-face-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

One reusable AI image formula, written by a small Python program. Mara
Vale's face is locked with checkable anchors (wide-set amber eyes, a mole
on her left cheek, a brass star clip on the right, a black centre-part
jaw bob), the style is pinned to matte gouache in five named hex colours,
and the light is fixed: a soft 5200K key from camera-left, sage fill at
one third from the right, and a brass rim, so shadows always fall right.

The template changes one slot at a time (pose, wardrobe, scene, camera,
each with a default) and the lock always wins. Mara is carried through a
cafe, a market, and a library ladder to show the lock holding, and the
closing checklist rejects any render that drifts on face, light,
palette, grain, or hands.

## Run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the brief:
at most 1000 characters, a named character with both side anchors, the
pinned medium and light temperature, four template slots with defaults,
Mara in three scenes, and a pass or fail checklist.
