"""Echo Garden pitch — a four-line game idea for the Hundred-Play Pitch Jam.

The game turns humming into gardening: shy plants wake only when they hear
the melody they crave, and the garden keeps a memory of every tune the
player has ever sung to it. The opening half-minute teaches the whole
loop by letting one sprout echo a single note back at you. Replay value
comes from the garden re-dealing which melodies each plant wants, so the
player keeps re-learning a garden they thought they already knew.
"""

import os

# The pitch itself: exactly four lines, one per required beat.
TEXT = """Name: Echo Garden — a puzzle game where you grow a garden by humming tunes to shy plants.
Hook: Every plant only blooms for one melody, and the garden remembers every song you ever sang.
Core loop: In the first 30 seconds you hum one note, a sprout wakes and copies it back, then you chain notes to wake a whole bed before the sun sets.
Why replay: Each run shuffles which melodies plants crave, so no two gardens ever bloom the same way."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")

print("Wrote /output/entry.txt (%d lines)" % len(TEXT.splitlines()))
