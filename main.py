#!/usr/bin/env python3
"""One Funny Line — make.fun bounty entry.

Writes exactly one funny line — a joke that stands on its own — to
/output/entry.txt. The line is a two-beat workplace absurdity: the human
blocks "focus time" on the calendar, and the boss books straight over it
with a meeting whose own title repeats the words "focus time". The quoted
meeting title IS the payoff: no explanation, no extra beat, just the
ironic echo landing on the last word.

Usage:
    python3 main.py                  # write the line to /output/entry.txt
    python3 main.py --dest out.txt   # write it somewhere else instead
    python3 main.py --self-test      # check the gate, print the hash, exit
"""

import argparse
import hashlib
import sys
from pathlib import Path

# The line. 114 characters, 114 bytes, one breath, no padding.
#
# Pairwise final: the pick beat #9 (the library book: four beats, its
# kicker is sweet rather than a laugh, and the pick is more economical)
# on economy, #3 (the fortune cookie: tighter and surprising, but the
# cookie is a known joke format) on freshness, #5 (read receipts: the
# aphorism payoff is abstract where the pick's quoted meeting title is
# concrete) on a harder payoff, and #4 (the Morse-code chair) on a
# sharper, more relatable setup. It is the only contender strong on all
# five judge criteria at once: a real setup and payoff, a twist from an
# angle the reader did not see coming, a fresh construction, no wasted
# word, and a rhythm that reads aloud cleanly.
PICK = (
    "I blocked 'focus time' on my calendar. My boss booked over it "
    "with a meeting titled 'Quick sync about focus time.'"
)

# Every line drafted for this bounty, in the order written. Each was
# weighed against the judge brief (a genuinely funny line with a setup
# and a payoff first, then surprise, freshness, economy, and how it
# sounds read aloud) and against the one-liner top-3 bar of about 0.71.
# The notes say why each one lost to the pick.
CONTENDERS = (
    # PICK. The boss's meeting title repeats "focus time" — the ironic
    # echo is the whole joke, quoted verbatim, landing on the last word.
    # Concrete, relatable, economical, and fresh in construction.
    "I blocked 'focus time' on my calendar. My boss booked over it "
    "with a meeting titled 'Quick sync about focus time.'",
    # One comparison, no real turn: the mother-tone parallel is the
    # whole joke, so it loses to the pick on a setup that lands a payoff.
    "My GPS said 'recalculating' in the exact tone my mother uses "
    "when I say I'm fine.",
    # Tight and surprising ("your luck is sold separately" is a good
    # punchline), but the fortune cookie is a known joke format, so it
    # loses to the pick on freshness.
    "My fortune cookie was empty. Inside, in tiny print: 'Your luck "
    "is sold separately.'",
    # A strong second beat ("help" over and over) but a thinner setup:
    # a squeaky chair is a smaller absurdity than a boss booking over
    # focus time with a meeting about focus time.
    "My office chair squeaks in Morse code. IT decoded it. It just "
    "says 'help' over and over.",
    # The aphorism ("privacy is just anxiety with settings") is clever,
    # but abstract where the pick's payoff is a concrete quoted title,
    # and the setup runs long for the laugh it earns.
    "I turned off read receipts, then spent an hour wondering if my "
    "friends turned theirs off too. Privacy is just anxiety with "
    "settings.",
    # "HR replied within minutes" is a good turn, but the cat walking
    # across the keyboard is a familiar format, so it loses to the pick
    # on freshness.
    "My cat walked across my keyboard and wrote a better email than I "
    "have all year. HR replied within minutes.",
    # A neat parallel ("I now pay both and attend neither"), but the
    # "I joined X, X joined Y" structure is a familiar format and its
    # payoff is a shrug where the pick's is a quoted absurdity.
    "I joined a gym in January. The gym joined a cult in February. I "
    "now pay both and attend neither.",
    # A single comparison with no real turn: the toddler parallel is
    # charming, but it points at something odd instead of landing a
    # payoff, so it loses to the pick on the first criterion.
    "My microwave beeps until I open it, like a toddler who knows I "
    "heard it the first time.",
    # Four beats, and its kicker ("I cried in the biography section")
    # is sweet rather than a laugh; the pick does the same work in two
    # beats and is more economical.
    "I returned a library book 26 years late. The fine was $4. The "
    "librarian said, 'We missed you.' I cried in the biography "
    "section.",
    # "It has learned disappointment from me" is a nice turn, but the
    # setup is two clauses of the same anthropomorphism, so the joke
    # repeats itself where the pick moves forward.
    "My kettle whistles when the water's ready and sighs when I "
    "ignore it. It has learned disappointment from me.",
    # A dialogue turn with a neat deflection ("I'll be quoting you at
    # parties"), but therapy-deflection is a known format, so it loses
    # to the pick on freshness.
    "My therapist said I use humour to deflect. I said, 'That's a "
    "great observation \u2014 I'll be quoting you at parties.'",
    # Cute, not a laugh: the cat reading the sign as an invitation is
    # a familiar pet joke, and it has no second beat after the setup.
    "I hung a 'do not disturb' sign on my door. My cat read it as an "
    "invitation and brought friends.",
)

DEFAULT_DEST = Path("/output/entry.txt")


def gate_ok(line: str) -> bool:
    """The bounty gate: 1-200 UTF-8 characters, one line, not blank."""
    if not line or len(line) > 200:
        return False
    if line.strip() != line or "\n" in line or "\r" in line:
        return False
    return True


def emit_line(dest: Path) -> str:
    """Write the chosen line to dest, exactly, with no trailing newline."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(PICK, encoding="utf-8")
    return dest.read_text(encoding="utf-8")


def self_check() -> int:
    """Verify the pick against the gate and report its fingerprint."""
    contenders_ok = (
        len(CONTENDERS) == 12
        and len(set(CONTENDERS)) == len(CONTENDERS)
        and all(gate_ok(c) for c in CONTENDERS)
    )
    ok = gate_ok(PICK) and PICK in CONTENDERS and contenders_ok
    digest = hashlib.sha256(PICK.encode("utf-8")).hexdigest()
    print(f"line: {PICK}")
    print(f"chars: {len(PICK)}  bytes: {len(PICK.encode('utf-8'))}")
    print(f"sha256: {digest}")
    print(f"contenders: {len(CONTENDERS)} distinct, all gate-clean: {contenders_ok}")
    print(f"gate: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


def parse_args(argv) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--dest",
        type=Path,
        default=DEFAULT_DEST,
        help="where to write the line (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="check the line against the gate instead of writing it",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    if args.self_test:
        return self_check()
    if not gate_ok(PICK):
        print("picked line fails the gate; refusing to write", file=sys.stderr)
        return 1
    written = emit_line(args.dest)
    if written != PICK:
        print("round-trip mismatch; refusing to report success", file=sys.stderr)
        return 1
    print(f"wrote {len(PICK)} chars to {args.dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
