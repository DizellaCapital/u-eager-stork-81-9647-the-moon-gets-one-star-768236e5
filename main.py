"""The Moon Gets One Star — make.fun entry.

Writes one one-star review of the Moon, at most 120 characters,
to entry.txt. Standard library only.
"""

import os
import sys

REVIEW = (
    "One star. It promised a full moon for our first date "
    "and showed up as a sliver. I paid for dinner."
)
MAX_CHARS = 120


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def check_review(text):
    if not isinstance(text, str):
        fail("review is not text")
    if not text.strip():
        fail("review is empty or only whitespace")
    if len(text) > MAX_CHARS:
        fail("review is %d characters, over the 120 limit" % len(text))
    if "\n" in text or "\r" in text:
        fail("review must be a single line")
    return text


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main():
    line = check_review(REVIEW)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        stored = handle.read()
    if stored != line:
        fail("read-back mismatch: entry.txt does not hold the review")
    if len(stored.encode("utf-8")) != len(line.encode("utf-8")):
        fail("read-back mismatch: byte length changed on disk")
    if stored.endswith("\n") or stored.endswith("\r"):
        fail("read-back mismatch: trailing newline slipped in")
    print(
        "wrote %d characters (%d bytes) to %s"
        % (len(line), len(line.encode("utf-8")), path)
    )


if __name__ == "__main__":
    main()
