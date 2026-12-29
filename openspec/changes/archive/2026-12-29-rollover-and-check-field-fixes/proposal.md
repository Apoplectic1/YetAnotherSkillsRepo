# Proposal

## Why

Seven maintain sweeps of 2026-12-29 met faults in the rollover and in the report's check, and
reproducing them turned up a worse one: `rollover.py` takes a journal's order from its first and
last dates, so a newest-first journal of one day rolls its newest entries out, keeps its oldest
live and reports success. The others are a live file left past its budget, a day that cannot
roll past the letter z (whose hand-named files the index rewrite then drops), rolled files over
the budget by their own head, and a check that asks for a split already made. The evidence is
`docs/2026-12-29 - field-sweep-facts-reproduced.md`.

## What Changes

- `rollover.py`, the order: when every entry has one date, the order is read from what the
  journal states, in its live header and in the heads of its rolled files. No statement, or two
  that disagree, is refused, naming a new `--order newest-first|newest-last`.
- `rollover.py`, the live file: it is left within the budget with its header, note and undated
  units counted. The newest day splits when the file would otherwise stay past the budget, not
  only when the day alone is. Where the header, the undated units and one entry already pass the
  budget, the script says so.
- `rollover.py`, the letters: after `z` come `za`, `zb` and on. The refusal past `z` goes.
- `rollover.py`, the packing: a rolled file's own head counts against the budget.
- The index: a rollover inserts a section for each rolled file that has none and changes nothing
  else in `INDEX.md`, its header included. `journal_index.py` run by hand still writes the whole
  index. Both read names past `z`, and both name a Markdown file they do not index.
- `sweep.py --check`, M14: a hold asks for a split line only while a target it names is past its
  size. A hold that waits for the owner, or whose split is made, is counted and not flagged.
- `sweep.py`, the sources mode: a journal of one day is printed as "one day". Today it is printed
  "newest first" whatever its order, which would mislead whoever answers the new refusal.
- The maintain SKILL.md, two clauses: M17's on the newest day, and step 5, where `--check` reads
  this run's report before it is committed.
- The setup SKILL.md, one clause in T5: a part is split again by hand, then `--reindex --lines`
  on the parent. `split_doc.py` does not change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `docs-architecture-maintain`: five requirements MODIFIED (the day split, the lettered files,
  the scripted sources and check, the split's apparatus, the held sections) and six ADDED (a
  one-day journal's order, the live file within the budget, the rolled file's head, the index
  added to, the hold's target, the check read before the commit).
- `docs-architecture-setup`: one requirement ADDED, a part split again.

## Impact

- `skills/docs-architecture-maintain/`: `rollover.py`, `journal_index.py`, `sweep.py`, and the
  two clauses of its SKILL.md. `skills/docs-architecture-setup/SKILL.md`: one clause.
- `harness/rollover-fixture/check_rollover.py` and `harness/sweep-fixture/check_sweep.py` gain
  cases. Three rollover cases get new expected counts, since the head now counts, and
  `refuse-past-z` becomes `continues-past-z`.
- Consumers: nothing to do. Existing rolled files and indexes are read as they are. The order
  fault has misfiled nothing in the field: in each of the twelve overflow directories every
  rolled head that states an order states the same one.
- Not in this change: AUDIT's last check of fix texts (its own ROADMAP item).
