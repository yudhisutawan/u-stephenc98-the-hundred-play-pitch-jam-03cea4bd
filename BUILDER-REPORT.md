# Builder Report — The Hundred-Play Pitch Jam

- Slug: `u-stephenc98-the-hundred-play-pitch-jam-03cea4bd`
- Prize pool: $2 (1st $0.63 … 10th $0.02), free entry
- Deadline: 2026-12-08T16:35:00Z (9 Des 2026, 00:35 WITA)
- Work dir: `~/workspace/makefun/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/`
- Local commit: `1f8e745` — "Mimic Market: Hundred-Play Pitch Jam entry (tournament winner 8-0)"
- Status: built + verified locally. NOT pushed, NOT submitted (main agent's job).

## Winning pitch (what main.py writes to /output/entry.txt)

```
Name: Mimic Market
Hook: You run the only shop in town where the stock bites, and spotting a mimic before it eats a customer is the whole job.
Core loop: In the first 30 seconds, a chest winks at you, you tag it with chalk before it snaps, and you sell the real sword beside it to a nervous knight.
Why replay: Each run adds a new mimic species with new tells to your bestiary, while customer types, shop layout, and which shelf hides the biter all reshuffle, so your hundredth shift still hides a biter you have never met.
```

Gate: exactly 4 lines, **100 words, 524 characters** (cap 120 words / 800 chars).
Verified by running `python3 -S -P main.py` in a clean directory; output
byte-identical before and after the revision edit.

## Tournament summary (full bracket in TOURNAMENT.md)

14 pitches: 6 local (`CANDIDATES.md`) + 8 Hermes (`CANDIDATES-HERMES.md`),
judged pairwise on the competition's criteria in order — replayability,
originality, clarity, buildability; margins 1–5.

- Tahap A (round-robin lokal, 15 game): L1 Mimic Market 5-0, L2 The Blinking
  Deep 4-1, L3 Choir of Rust 3-2, L4 Snowplow Serenade 2-3, L6 Secondhand
  Sun 1-4, L5 Ferryman's Ledger 0-5.
- Tahap B (2 terbaik lokal vs 3 terbaik Hermes, 6 game): L1 3-0, L2 3-0.
  Hermes' best lost all six: H1 Echo Freight's first 30 seconds end with
  the player dying (weakens the fun picture); H2 Drift Heist varies only
  2 elements; H3 Lexi Forge is abstract on clarity.
- Tahap C (final): L1 beat L2 by margin 1 — a bestiary that grows every run
  is the most honest "play a hundred times" engine; L2's 200 rooms are a
  fixed pool being reshuffled, and blink-reshuffle risks frustration.

**Winner: L1 Mimic Market, 8-0.** Strongest replayability (4 varying
elements + growing bestiary + a closing line that answers the brief
directly), a concrete original twist (not a generic label), a complete
vivid 30-second scene, and a small buildable scope (one shop room).

## Verification

- `python3 -S -P main.py` in a clean dir → `/output/entry.txt` exactly the
  pitch above (4 lines, 100 words, 524 chars, UTF-8). stdlib only, no
  network, writes nothing inside the repo.
- Kit check (kit's own CLI, sha256 `c8ee37bb…`): **4 passed**
  (competition_open, snapshot, license_osi, entrypoint), **1 failed**
  (transcripts_present — expected; transcripts are bundled by the main
  agent at submit), 14 skipped, 5 at-submission checks (repo_public,
  repo_owner, repo_created_after_open, commit_in_repo,
  duplicate_snapshot — all submit-time, main agent's job).
- main.py revised in a separate edit after first write (expanded docstring
  + gate guard: 4 lines / ≤120 words / ≤800 chars asserted); output
  verified byte-identical after the edit.

## Files

- `main.py` — entry program (stdlib only)
- `README.md`, `LICENSE` (MIT, SPDX identifier)
- `CANDIDATES.md` — 6 local candidates
- `CANDIDATES-HERMES.md` — 8 Hermes candidates (as received)
- `TOURNAMENT.md` — full bracket with every matchup reason
- `BUILDER-REPORT.md` — this report
- `requirements.json` — brief copy (pre-existing, from the watch run)
