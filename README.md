# DSA practice

Solutions plus a small system that tracks progress, schedules reviews and keeps practice honest.
Live status: **[PROGRESS.md](PROGRESS.md)**.

## Daily loop
1. See today's plan: open `PROGRESS.md` (or run `python automations/review.py` for due reviews).
2. Start a problem: `python automations/new.py 739` (ladder problems need only the number).
   Off-ladder: `python automations/new.py 1209 remove-all-adjacent-duplicates-in-string-ii stacks`.
3. Solve it out loud. Fill the header: `result` (solved | hint | failed), `minutes`, `mistake`.
4. Add the examples to `test_examples()`.
5. Commit. The pre-commit hook blocks empty files, bad headers and failing tests,
   schedules the first review and refreshes `PROGRESS.md`.
6. Reviews: re-solve cold, then `python automations/review.py 394 ok` (or `fail`).

## Spaced repetition
| Event | Next review |
|---|---|
| solved | +7 days |
| hint / failed | +3 days |
| review ok | +21, then +45, then +90 days |
| review fail | +3 days |

Levels: **L1** solved once · **L2** re-solved cold once · **L3** twice.

## Setup on a new machine
```
git config core.hooksPath .githooks
pip install pytest
```

## Layout
- `<pattern>/pNNNN_slug.py`: one file per problem, header + solution + `test_examples()`
- `automations/ladder.json`: the 8-week ladder (week → pattern → problems)
- `automations/`: `new.py`, `review.py`, `progress.py`, `check.py`
