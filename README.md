# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/indra260/one-sentence-debugging-rule-1209/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/indra260/one-sentence-debugging-rule-1209/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

## About

Entry for the make.fun bounty "The One-Sentence Debugging Rule": one
debugging rule naming a real trap (editing one copy of the code while
executing another) plus a concrete move usable the same day (print the
running file's path and version), crisp enough to recall mid-debug.
The 10-candidate duel behind the choice is in [DUEL.md](DUEL.md).

## The line

> When a fix 'doesn't work,' print the running file's path and version before changing another line — you may be editing one copy and executing another.

## Run

`main.py` (Python 3, stdlib only) writes that one line to
`/output/entry.txt`. It is deterministic: the same bytes on every run.

```sh
python3 main.py
cat /output/entry.txt
```

## Repository

indra260/one-sentence-debugging-rule-1209

## License

MIT — see [LICENSE](LICENSE).
