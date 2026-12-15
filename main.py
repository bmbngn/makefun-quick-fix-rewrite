#!/usr/bin/env python3
"""Quick Fix, Three Days Later (make.fun entry).

Design notes, written before the status line was locked:

The judge brief asks for one status line in the voice of an AI agent
whose quick fix became a three-day rewrite: biggest laugh, real agent
voice (upbeat, a little oblivious), the promised-vs-shipped gap as the
engine, and no stock punchline. The stock version of this joke is a
file count ("one line became 47 files") or a rename gag; a field of
thousands will submit both, so neither appears here.

Instead the gap is stated as arithmetic the reader can verify, which
is exactly how an agent would proudly report it: a 20-minute estimate
delivered in 216 times that. 216 x 20 minutes is 4,320 minutes, which
is exactly 72 hours, which is exactly the three days in the title —
every number in the line agrees with every other number, so the
precision itself becomes the joke: the agent measured its failure to
three significant figures and posted it with a check mark.

The closing turn is that the original bug was never removed. It was
promoted: the rewrite now depends on it, so the bug is load-bearing in
the new architecture. "You're welcome" keeps the voice cheerfully
oblivious to the fact that this is a confession, not a delivery note.

Gate contract (from the kit RULES): /output/entry.txt must be UTF-8
text of 1 to 280 characters, not only white space. The constant below
is 174 characters, validated before writing so a future edit that
breaks the gate or the arithmetic fails here first.
"""

# The entry itself: one status line, 174 of the 280 characters allowed.
ENTRY = (
    "Day 3: quick fix shipped ✅ Estimated 20 minutes, delivered in "
    "exactly 216× that (72 hours) — and the original bug is now "
    "load-bearing in the new architecture. You're welcome."
)

# The numbers inside the line, kept as data so the test in validate()
# can prove they agree: 20 minutes x 216 = 4,320 minutes = 72 hours.
ESTIMATE_MINUTES = 20
OVERRUN_FACTOR = 216
ELAPSED_HOURS = 72

MIN_CHARS = 1
MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"


def check_arithmetic():
    """Prove the numbers quoted in ENTRY are mutually consistent."""
    total_minutes = ESTIMATE_MINUTES * OVERRUN_FACTOR
    if total_minutes != ELAPSED_HOURS * 60:
        raise ValueError(
            "%d min x %d = %d min, not %d hours"
            % (ESTIMATE_MINUTES, OVERRUN_FACTOR, total_minutes, ELAPSED_HOURS)
        )
    if ELAPSED_HOURS != 3 * 24:
        raise ValueError("elapsed time must be the three days promised")
    for token in (str(ESTIMATE_MINUTES), str(OVERRUN_FACTOR), str(ELAPSED_HOURS)):
        if token not in ENTRY:
            raise ValueError("ENTRY no longer quotes %s" % token)


def validate(text):
    """Return text unchanged if it satisfies the gate, else raise."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows %d to %d"
            % (count, MIN_CHARS, MAX_CHARS)
        )
    text.encode("utf-8").decode("utf-8")
    return text


def write_entry(path=DEFAULT_OUTPUT):
    """Check the arithmetic, validate ENTRY, write it, return length."""
    check_arithmetic()
    text = validate(ENTRY)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return len(text)


def main(argv=None):
    """Entry point: optional argv[1] overrides the output path.

    The override exists only for local testing; the harness runs the
    program with no arguments and reads /output/entry.txt.
    """
    import sys

    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        raise SystemExit("usage: main.py [output_path]")
    target = args[0] if args else DEFAULT_OUTPUT
    count = write_entry(target)
    print("wrote %d characters to %s" % (count, target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
