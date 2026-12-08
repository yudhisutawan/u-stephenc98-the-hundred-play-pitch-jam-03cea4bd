"""Entry for The Hundred-Play Pitch Jam.

Writes the winning four-line game pitch to /output/entry.txt.
Standard library only; writes nothing inside the repository itself.

The pitch is Mimic Market, winner of a 14-pitch head-to-head tournament
(6 local candidates plus 8 Hermes candidates) judged on the
competition's own criteria: replayability first, then originality,
clarity, and buildability. See TOURNAMENT.md for every matchup.
"""

import os

PITCH = (
    "Name: Mimic Market\n"
    "Hook: You run the only shop in town where the stock bites, and spotting a mimic before it eats a customer is the whole job.\n"
    "Core loop: In the first 30 seconds, a chest winks at you, you tag it with chalk before it snaps, and you sell the real sword beside it to a nervous knight.\n"
    "Why replay: Each run adds a new mimic species with new tells to your bestiary, while customer types, shop layout, and which shelf hides the biter all reshuffle, so your hundredth shift still hides a biter you have never met.\n"
)

# Gate from the competition brief: exactly four lines, at most 120 words
# or 800 characters, plain text. Enforced here so a broken pitch can
# never be written out silently.
MAX_WORDS = 120
MAX_CHARS = 800


def main():
    lines = PITCH.strip().split("\n")
    assert len(lines) == 4, "pitch must be exactly four lines"
    assert len(PITCH.split()) <= MAX_WORDS, "pitch exceeds 120 words"
    assert len(PITCH) <= MAX_CHARS, "pitch exceeds 800 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
