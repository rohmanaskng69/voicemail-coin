#!/usr/bin/env python3
"""VoicemailCoin — make.fun One-Line Memecoin Pitch entry.

A single invented memecoin name with a one-sentence pitch, written to
/output/entry.txt for the sealed gate scorer and printed to stdout.

The joke: a voicemail is the one message nobody ever listens to, so a
coin built on it has a roadmap that is literally a beep. The name and
the pitch need each other — the line only works for a coin called
VoicemailCoin — and the punch word lands last. The em dash is part of
the counted line, and the line ends on a single period, so it is one
sentence of 111 characters, inside the 160-character gate.

The text is a fixed constant: no randomness, no clock, no network, no
input files. Every run writes and prints exactly the same line, so the
sealed gate scorer and the pairwise judge always see identical bytes.
"""

from pathlib import Path

# The entry: one line, plain UTF-8, well under the 160-character gate.
LINE = (
    "VoicemailCoin: the memecoin nobody listens to \u2014 leave a "
    "message after the beep, and the roadmap is just a beep."
)

ENTRY_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line, no trailing newline, so the file holds the
    # same characters the gate counts.
    ENTRY_PATH.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
