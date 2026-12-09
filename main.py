#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule naming a real trap and a concrete move, to
/output/entry.txt. Deterministic: the same line every run, stdlib only.
"""

import os

LINE = (
    "When a fix 'doesn't work,' print the running file's path and "
    "version before changing another line \u2014 you may be editing one "
    "copy and executing another."
)

# Why this line: it names a real, hours-eating trap (editing one copy
# of the code while executing another -- stale build, wrong checkout,
# cached module), gives a concrete move usable the same day (print the
# running file's path and version), and stays crisp enough to recall
# mid-debug. No generic slogan: the last clause is the trap itself.
# Winner of the 10-candidate duel recorded in DUEL.md.


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # one sentence, not only white space.
    assert 1 <= len(LINE) <= 200, "line outside the 1-200 character gate"
    assert LINE.strip() and "\n" not in LINE, "line must be one non-blank line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
