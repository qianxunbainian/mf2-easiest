#!/usr/bin/env python3
"""The Easiest Bounty in the World — a one-word entry.

The whole contest is choosing one word well. A judge model reads the
entries two at a time and keeps the better word, weighing, in order:

  1. it is exactly one word;
  2. it lands in one breath — beauty, humor, strangeness, power, surprise;
  3. it is not flat or empty; it carries a charge;
  4. it is fresh and unexpected, not the first word anyone would reach for;
  5. it stands alone, needing no explanation to hit.

The word chosen here is "susurrus": the soft sound of whispering or
rustling — leaves in a light wind, a hushed crowd, silk moving. It was
picked over the famous beautiful-word staples on purpose:

  * "serendipity" and "petrichor" fail test 4: they are the obvious
    first reaches, the words every "most beautiful word" list leads with.
  * "mellifluous" is lovely but describes other words more than it lands
    itself, and it is nearly as well-worn.
  * "susurrus" performs itself: say it and you hear the thing it names.
    The doubled sibilants make the whisper happen in the reader's mouth,
    so it lands in one breath (test 2), it is strange to look at and
    charged with a whole scene — wind, leaves, secrets (test 3) — it is
    a real dictionary word few entrants will think of (test 4), and its
    meaning is audible before it is understood, so it needs no gloss
    (test 5).

This program does the smallest job in the world, carefully: it writes
that one word, and nothing else, to /output/entry.txt.
"""

from pathlib import Path

WORD = "susurrus"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    payload = (WORD + "\n").encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write to a sibling temp file and rename it over the target, so the
    # entry on disk is never a half-written file.
    tmp_path = OUTPUT_PATH.with_suffix(".tmp")
    tmp_path.write_bytes(payload)
    tmp_path.replace(OUTPUT_PATH)
    # Read it back: the entry counts only if the bytes on disk are
    # exactly the one word, so fail loudly rather than enter a bad file.
    written = OUTPUT_PATH.read_bytes()
    if written != payload:
        raise SystemExit(f"entry verification failed: wrote {written!r}")
    if not (1 <= len(written.decode("utf-8")) <= 280) or not written.strip():
        raise SystemExit("entry verification failed: outside the gate's limits")


if __name__ == "__main__":
    main()
