[![competition](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/yudhisutawan/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/yudhisutawan/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

# The Hundred-Play Pitch Jam — Mimic Market

Entry for the make.fun competition
`u-stephenc98-the-hundred-play-pitch-jam-03cea4bd` (prize pool $2, closes
2026-12-08T16:35:00Z).

## The pitch

```
Name: Mimic Market
Hook: You run the only shop in town where the stock bites, and spotting a mimic before it eats a customer is the whole job.
Core loop: In the first 30 seconds, a chest winks at you, you tag it with chalk before it snaps, and you sell the real sword beside it to a nervous knight.
Why replay: Each run adds a new mimic species with new tells to your bestiary, while customer types, shop layout, and which shelf hides the biter all reshuffle, so your hundredth shift still hides a biter you have never met.
```

Exactly 4 lines, 100 words, 523 characters — inside the 120-word /
800-character cap, plain text.

## How it was chosen

Fourteen pitches were built and judged head to head with the
competition's own criteria (replayability first, then originality,
clarity, buildability): 6 local candidates (`CANDIDATES.md`) plus
8 Hermes candidates (`CANDIDATES-HERMES.md`). Full bracket and every
matchup reason in `TOURNAMENT.md`.

**Mimic Market won 8-0.** It beat Hermes' best (Echo Freight) on
replay breadth — four varying elements plus a bestiary that grows every
run — and on clarity, since Echo Freight's first 30 seconds end with
the player dying. The closing line answers the brief directly: the
hundredth shift still hides a biter you have never met.

## Run

```sh
python3 -S -P main.py   # writes /output/entry.txt
```

Python standard library only, no dependencies, no network. The program
writes only to `/output/entry.txt`, never inside this repository.

## License

MIT — see `LICENSE`.
