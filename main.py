#!/usr/bin/env python3
"""Funniest Error Message for Real Life — round 3 (final).

The brief: write the funniest error message for real life, as a program
that prints one line. Three blind rounds; the latest entry by the final
cutoff is judged.

Round history:
- Round 1 ranked 2926 of 2962 with a 37-word snooze paragraph: too long,
  too slow, and the snooze/alarm angle is one of the most-written
  real-life error jokes.
- Round 2 ranked 1353 of 3941 with the Check Engine light line (214 days
  ignored; the car stops asking and starts telling the other cars):
  one scene, one countable detail, a twist that grows out of the setup.
- Round 3 must beat that without re-skinning the car: a new angle, the
  same shape — a fake error code, one specific real-life failure, and a
  sting in the tail.

WIN METHOD — three ORIGINAL candidates drafted first, only the sharpest
one shipped:

Candidate A (SHIPPED — the winner):
    "ERROR: Card declined for a $4 coffee. Insufficient funds, it says,
    while your $12-a-month subscription to an app you opened once
    renews quietly in the background."
    Why it wins: the most specific (three money details — $4 coffee,
    $12-a-month, an app opened once — that make the hypocrisy concrete);
    the freshest angle (the bank as a hypocritical judge, not snooze,
    wifi, password, motivation, teapot, dryer, sock, or the round-2 car);
    the most surprising twist (the declined coffee is not the money
    problem — the subscription quietly renewing in the background is);
    the tightest wording (162 characters, 26 words, one scene); the best
    fit to the brief (a real error format — ERROR with a named failure —
    applied to a universal lived experience, the card judging a coffee
    while the real leak goes unnoticed).

Candidate B (REJECTED — relatable setup, soft twist):
    "ERROR: Your smoke alarm has chirped every 47 seconds since Tuesday.
    It is no longer warning you about fire. It is counting down how much
    longer you can take it."
    Why it loses: the chirp is genuinely universal and the 47-second
    detail is concrete, but the twist only restates the setup — the alarm
    counting down your patience is the same joke as the alarm chirping.
    No new sting arrives in the last sentence.

Candidate C (REJECTED — charming image, weak punchline):
    "WARNING: Your umbrella has inverted for the 3rd time in one storm.
    It has filed for early retirement and left you in the rain, holding
    its handle like an apology."
    Why it loses: a fresh angle and a vivid image, but "filing for early
    retirement" is anthropomorphism without an error-code feel, and the
    closing image is poetic rather than a punchline — it ends on a
    metaphor instead of a sting.

The shipped line is assembled from named values below so the countable
details are visible, then gated (exactly one line, under 200 characters,
opening with a fake error code, the required beats present, the tired tropes
and the round-2 line's own beats absent) before it is written.
"""

import os
from pathlib import Path

# The entry must read as an error: a fake error code, one specific
# real-life failure, a sting in the tail. The gate enforces the code.
ERROR_PREFIX = "ERROR:"
MAX_CHARS = 200

# The evidence: the coffee the card judged, and the subscription it ignored.
COFFEE_PRICE = 4
SUBSCRIPTION_PRICE = 12

LINE = (
    "ERROR: Card declined for a "
    f"${COFFEE_PRICE} coffee. Insufficient funds, it says, "
    "while your "
    f"${SUBSCRIPTION_PRICE}-a-month subscription "
    "to an app you opened once renews quietly in the background."
)

# Tired tropes the round-1 and round-2 diagnoses ban: the most-written
# real-life error jokes, the angles crowding our neighbours, and the
# round-2 line's own beats (this entry must be a new angle, not a re-skin).
BANNED_TROPES = (
    "snooze",
    "alarm",
    "wifi",
    "wi-fi",
    "password",
    "motivation",
    "teapot",
    "dryer",
    "sock",
    "404",
    "check engine",
    "other cars",
    "gossip",
)


def gate(line: str) -> None:
    """Refuse to ship a line that drifted from the brief: exactly one
    line, under 200 characters, opening with a fake error code, the
    load-bearing beats present, and none of the banned tired tropes in it."""
    assert "\n" not in line, "entry must be a single line"
    assert line.startswith(ERROR_PREFIX), "entry must open with an error code"
    assert len(line) < MAX_CHARS, f"entry is {len(line)} characters"
    words = line.split()
    assert 10 <= len(words) <= 30, f"entry is {len(words)} words"
    for token in (
        f"${COFFEE_PRICE}",
        f"${SUBSCRIPTION_PRICE}-a-month",
        "opened once",
        "renews quietly",
    ):
        assert token in line, f"missing required beat: {token}"
    lowered = line.lower()
    for trope in BANNED_TROPES:
        assert trope not in lowered, f"banned tired trope present: {trope}"


def main() -> None:
    gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir) / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    else:
        # No output dir given: write beside the program, nowhere else.
        target = Path("entry.txt")
    target.write_text(LINE + "\n", encoding="utf-8")
    # Read it back and verify what is on disk is exactly the line.
    assert target.read_text(encoding="utf-8") == LINE + "\n"
    print(LINE)


if __name__ == "__main__":
    main()
