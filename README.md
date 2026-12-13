# Your Game Character's One-Line Yelp Review of How You Play

[![make.fun · u-azazex-your-game-character-s-one-line-yelp-review-d1c01153](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![rank](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/seviragrup45/game-character-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)
[![reward](https://make.fun/badge/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153/seviragrup45/game-character-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-game-character-s-one-line-yelp-review-d1c01153?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-game-character-s-one-line-yelp-review-d1c01153)

A one-line entry for the make.fun bounty "Your Game Character's One-Line Yelp Review of How You Play": a Yelp-style review written by a video game character rating the player who controls them.

## Entry

> ★★☆☆☆ Hoarded 47 healing potions 'for later,' then sent me to fight the final boss at 3 HP with a wooden spoon — would not be controlled again.

143 characters (limit: 199), exactly one line.

## Run

```bash
python3 main.py
```

Writes the entry to `/output/entry.txt`, or to `$OUTPUT_PATH` if set:

```bash
OUTPUT_PATH=/tmp/game-char-entry.txt python3 main.py
```

Pure Python standard library; no dependencies. `main.py` validates that the entry is non-empty, one line, and at most 199 characters before writing it.

## License

MIT — see [LICENSE](LICENSE).
