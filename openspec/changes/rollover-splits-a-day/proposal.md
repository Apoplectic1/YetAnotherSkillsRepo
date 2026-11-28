# Proposal: rollover-splits-a-day

## Why

`rollover.py` rolls a journal's oldest whole days and never splits one. A journal whose days
are larger than its budget defeats it. In the HDL tree, TxnContractLibrary's `NOTEBOOK.md` held
81 KB of a single day on 2026-11-28, and the script could not bring it under 40 KB: with whole
days only, the newest day stays live whole, and "the newest day alone fills the live share"
ends the run. That repository split such days by hand, at entry boundaries, into files named
by the day and a letter (`2026-11-15a.md` to `c`, `2026-11-28a.md` and `b`), a rule its own
NOTEBOOK header states and no skill does. The indexer learned the lettered names the same day
(a fix); the rollover did not, so the next roll there would write `2026-11-28.md` beside
`2026-11-28a.md` and `b`, a file that sorts before the entries it follows. The owner chose to
promote the split into the skill (2026-11-28) over stating it as one project's form.

## What Changes

- `rollover.py`: whole days still stay together whenever they can. A day splits at entry
  boundaries when it is larger than the budget and holds more than one entry, and the newest
  day, when it is larger than the budget, keeps its newest entries live (about the keep share,
  at least one) while its older entries roll. A split day rolls in files of its own named by
  the day and a letter, continuing the letters already rolled for that day; an entry larger
  than a file moves whole and the dry run names it. Refused: a day that must roll lettered
  while a plain `YYYY-MM-DD.md` of it exists, and a letter past `z`. `--today` sets the date
  the files state, for a fixture's run. The live header's rollover note states the split.
- `journal_index.py`: unchanged (it reads lettered files since the fix of 2026-11-28).
- The maintain spec's rollover requirement reads "the oldest days", the split ADDED as its own
  requirement; the setup spec's journal-line requirement the same words.
- Skill text: the maintain skill's M17 and the setup skill's T1 say "whole days"; each gains
  the split in a clause (RED/GREEN by the iron law). The design doc's Anti-staleness part the
  same clause.
- `harness/rollover-fixture/`: a generator and a check script holding every case by bytes.

## Impact

- Every journal whose days fit its budget rolls exactly as before (the portfolio regression:
  every HDL journal and this repository's own, at 40/20, rolled trees byte for byte).
- Consumers: seven HDL journals carry the old note ("whole days move"); each is corrected in
  a sentence after the release, one commit per repository. TxnContractLibrary's header
  already states the rule.
