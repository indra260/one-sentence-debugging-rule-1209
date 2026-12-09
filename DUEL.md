# Duel — The One-Sentence Debugging Rule

Brief: one debugging rule naming a real trap plus a concrete move
usable the same day, crisp enough to recall mid-debug. Judge: on
subject, trap real, advice concrete, crisp, time saved. No generic
slogan. Gate: 1–200 characters.

Thesis: the best rule fires at the exact moment of frustration —
"my fix doesn't work" — and redirects the next action.

Rubric (each /10, total /50): On subject, Trap real, Advice concrete,
Crisp/recallable, Time saved.

| # | Mechanism | Candidate | Subj | Trap | Conc | Crisp | Time | Total |
|---|-----------|-----------|------|------|------|-------|------|-------|
| 1 | Stale-copy trap | When a fix 'doesn't work,' print the running file's path and version before changing another line — you may be editing one copy and executing another. | 10 | 10 | 10 | 9 | 10 | 49 |
| 2 | Heisenbug timing | If adding a print makes the bug vanish, stop chasing values and log timestamps instead — it's a timing bug, and the race will confess in the order of events. | 10 | 9 | 9 | 8 | 8 | 44 |
| 3 | Unexplained fix | When a fix works but you can't say why, revert it and reproduce the bug once more — an unexplained fix is just a second bug in disguise. | 10 | 9 | 8 | 9 | 7 | 43 |
| 4 | Repro first | Before changing code, write the failing input and expected output in one line; if you can't, you're guessing with extra steps. | 10 | 8 | 9 | 8 | 9 | 44 |
| 5 | Environment diff | If it works on your machine, diff the environments before the code: versions, env vars, and data, in that order. | 10 | 9 | 9 | 8 | 9 | 45 |
| 6 | One change at a time | Change one thing, rerun the failing case, write down what happened; two changes at once buys you a mystery, not a fix. | 10 | 8 | 9 | 8 | 8 | 43 |
| 7 | First error | Read the first error, not the last: everything after it is just the crash narrating its own echo. | 10 | 8 | 7 | 10 | 8 | 43 |
| 8 | Cache trap | If your change has no effect at all, suspect the cache before the code and force one clean rebuild. | 10 | 9 | 8 | 9 | 9 | 45 |
| 9 | Bisect | When you don't know which change broke it, bisect before you theorize — twenty minutes of git bisect beats two hours of staring. | 10 | 8 | 9 | 8 | 9 | 44 |
| 10 | Rubber-duck the assumption | State what you believe the code does out loud, then check that one belief — the bug lives in the gap. | 9 | 8 | 6 | 9 | 7 | 39 |

## Head-to-head (top 3)

- **1 vs 5:** Environment diff (5) is a real trap with a concrete
  order, but it fires in the rarer "works on my machine" moment.
  Candidate 1 fires on the far more common "my fix doesn't work"
  moment and its move (print path + version) takes ten seconds.
  1 wins on time saved.
- **1 vs 8:** The cache trap (8) is a special case of candidate 1's
  stale-copy trap; 1 covers cache, wrong checkout, and stale build in
  one rule, and its last clause names the trap memorably. 1 wins.
- **5 vs 8:** 5's ordered checklist beats 8's single suspect; 5 is
  runner-up.

Fatal-flaw check on the winner: not a slogan — it quotes the exact
frustrated thought, prescribes one print statement, and explains the
trap in the final clause. Usable the same day, recallable mid-debug.
Final line is candidate 1, unedited.
