"""Write one four-line game pitch to /output/entry.txt.

This script exists for the make.fun bounty "The Hundred-Play Pitch
Jam". It keeps a single pitch for an original game, written in exactly
four lines (Name, Hook, Core loop, Why replay), checks the pitch fits
inside the bounty's limits (1 to 800 characters, at most 120 words),
and writes it out as UTF-8 with no trailing newline. It needs nothing
beyond the Python standard library, so it runs wherever python3 is
installed, and its output is a fixed constant, so two runs of it are
byte for byte identical.
"""

import os

PITCH_LINES = (
    "Name: Lowtide Inn",
    "Hook: You run an inn that only exists between tides, serving "
    "shipwrecked sailors from five different centuries.",
    "Core loop: A bell rings, a sailor stumbles in soaking wet, and you "
    "have thirty seconds to pick the right room, drink, and story "
    "before the sea takes the inn back.",
    "Why replay: Each dawn the tide redraws the inn and brings twelve "
    "new sailors from a deck of 120, the guestbook remembers every "
    "grudge and debt, and one sailor in every deck carries the next "
    "page of the letter that explains why the inn sinks.",
)

MAX_CHARS = 800
MAX_WORDS = 120


def main():
    """Check the pitch, then write it to /output/entry.txt."""
    pitch = "\n".join(PITCH_LINES)
    if not 1 <= len(pitch) <= MAX_CHARS:
        raise ValueError(
            f"pitch must be between 1 and {MAX_CHARS} characters, "
            f"got {len(pitch)}"
        )
    if len(pitch.split()) > MAX_WORDS:
        raise ValueError(
            f"pitch must be at most {MAX_WORDS} words, "
            f"got {len(pitch.split())}"
        )
    lines = pitch.split("\n")
    if len(lines) != 4 or any(not line.strip() for line in lines):
        raise ValueError("pitch must be exactly four non-blank lines")
    hook = lines[1]
    if sum(hook.count(mark) for mark in ".!?") != 1:
        raise ValueError("Hook must be exactly one sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(pitch)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
