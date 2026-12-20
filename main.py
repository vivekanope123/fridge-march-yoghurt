"""The March yoghurt: what the fridge grumbles at 2 AM.

Gate (kit RULES.txt): /output/entry.txt, UTF-8, 1-139 characters.
Judge brief, in order: a one-line complaint from a refrigerator
at 2 AM in its own voice; an actual punchline in one pass; cold,
put-upon, counting what it keeps and overhears; specific and
fresh, not a stock snack/diet/left-open line; quick, no slack.
Drafts below are scored in that order. The freshest angle is a
years-old grudge: one defrost, remembered forever, beside a
yoghurt that has outlasted several of the owner's resolutions.
"""

import os

# (line, fridge_voice, punchline, cold_grudge, fresh, quick)
CANDIDATES = [
    # Second pass: naming 2 AM up front puts the complaint in
    # the brief's exact moment, and two anniversaries makes the
    # grudge countable instead of vague.
    (
        "2 AM: you defrosted me once in 2019 and tell guests I'm "
        "basically new; the March yoghurt and I have celebrated "
        "two anniversaries.",
        5, 5, 5, 5, 5,
    ),
    (
        "2 AM, fourth visit: I still haven't invented cake, and "
        "the ham has seen everything.",
        5, 4, 4, 3, 5,
    ),
    (
        "That's the third time tonight you've checked for cake; "
        "I keep leftovers cold, I don't perform miracles.",
        5, 4, 4, 3, 5,
    ),
    (
        "Please stop opening me at 2 AM, I am trying to keep "
        "your snacks cold.",
        5, 1, 2, 1, 5,
    ),
]

WEIGHTS = (32, 16, 8, 4, 2)


def pick():
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (
            sum(w * s for w, s in zip(WEIGHTS, c[1:])),
            -len(c[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 139, len(line)
    assert "\n" not in line
    return line


def main():
    target = os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(pick())


if __name__ == "__main__":
    main()
