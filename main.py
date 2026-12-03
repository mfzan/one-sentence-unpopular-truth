#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth -- make.fun entry.

The program writes exactly one sentence to /output/entry.txt: a brutally
honest, slightly unpopular truth about everyday life on the internet.

The line: your unread-notification badge is not a backlog left by a busy
life. It is a confession -- every unread message is one you already saw
and chose not to answer, because replying would mean admitting you saw it
days ago.

The output is fully deterministic: the same sentence, byte for byte, on
every run. No randomness, no clock, no network, no input files.
"""

import os
import sys

# The single entry sentence. One sentence, one trailing full stop, no
# other sentence-ending punctuation anywhere in it.
SENTENCE = (
    "You don't have 47 unread notifications because you're busy, "
    "you have them because replying would mean admitting you saw "
    "the message three days ago."
)

# The house gate: /output/entry.txt must hold UTF-8 text of 1 to 200
# characters, and not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 200


def is_single_sentence(text):
    """True when text holds exactly one sentence: one terminal full stop,
    at the very end, and no other sentence-ending mark."""
    if not text.endswith("."):
        return False
    body = text[:-1]
    return not any(mark in body for mark in (".", "!", "?", "\n"))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = SENTENCE

    # Refuse to emit anything outside the gate before writing. The file
    # holds the sentence plus one trailing newline, so the newline counts
    # toward the 200-character window too.
    if not MIN_CHARS <= len(text) + 1 <= MAX_CHARS:
        print(
            "entry is %d characters, outside the 1-200 window" % len(text),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if not is_single_sentence(text):
        print("entry is not exactly one sentence", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text + "\n")
    # The grader collects outputs as another user (65534:65534), so the
    # file must be world-readable. The output directory itself is left
    # alone: it is root-owned and chmod on it fails.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
