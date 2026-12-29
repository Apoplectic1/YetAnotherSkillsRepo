# Tasks

Each fix lands behind its case: the case is written and seen failing on the scripts at the base
commit, then the script is edited. "The base copy" is `git archive <base> skills` unpacked in
scratch; `check_rollover.py <path>` and `check_sweep.py --skills <dir>` run on it.

## 1. The rollover: order, live share, head, letters

- [x] 1.1 `check_rollover.py` gains the order cases (design D1): a one-day newest-first bullet
  journal whose header says so; a one-day journal ordered by its rolled file's head; one with no
  statement (refused, nothing written) and the same with `--order`; two statements that disagree
  (refused); `--order` against the dates (refused). The checker takes extra arguments per case
  and names which entries stay live. Verify: on the base copy the new cases fail, the first by
  keeping the oldest entries live, and the eleven existing cases pass
- [x] 1.2 `rollover.py`: the order from the dates, else from the statements, else `--order`; the
  usage names the option. Verify: the cases of 1.1 pass
- [x] 1.3 The live-share cases (D2): four 900-byte entries of one day under a 521-byte header;
  the same behind an older day; a header and undated section that leave less room than the keep
  share; an undated section past the budget alone (one entry stays, the output names the live
  size and the undated share, dry run and apply). Every case now also checks that the live file
  is within the budget unless it says otherwise. Verify: the four fail on the base copy
- [x] 1.4 `rollover.py`: one sum for the live share. Verify: the cases of 1.3 pass
- [x] 1.5 The head cases (D3): a day whose entries total the budget to the byte rolls as two
  files; every case checks that a rolled file of several entries is within the budget. The
  expected counts of `big-day-in-roll-set`, `big-newest-day` and `big-newest-day-bullets` become
  three entries to a file. Verify: these four fail on the base copy
- [x] 1.6 `rollover.py`: the head built before the packing. Verify: the cases of 1.5 pass
- [x] 1.7 The letter cases (D4): `refuse-past-z` becomes `continues-past-z` (`z` on disk, next
  `za`), and a second with `za` on disk (next `zb`, never a plain file). Then the name's form in
  one constant for `rollover.py` and `journal_index.py`. Verify: both fail on the base copy and
  pass after

## 2. The index

- [x] 2.1 `check_rollover.py` gains the index cases (D5): an index with a hand-edited header, a
  hand-edited section heading and sections for `z`, `za` and `zb` is byte-identical after a
  rollover once the new section is removed; a rolled file with no section gains one; a Markdown
  file with another name is named in the output. Verify: the three fail on the base copy
- [x] 2.2 `journal_index.py`: the insertion the rollover calls beside the whole rewrite, the
  unindexed names printed by both, and the note's sentence on what a rollover does. Verify: the
  cases of 2.1 pass
- [x] 2.3 `harness/journal-index-fixture/`: a `za` file added and `INDEX.expected.md`
  regenerated. Verify: the diff of the expected file is the note's sentence and the new section

## 3. The sweep

- [x] 3.1 `check_sweep.py` gains the M14 cases (D6): the split made and its line closed; "Held,
  each with its question" naming a VERIFICATION at three quarters of the budget; the same under
  "Held (M14)" (flagged); a pending split with no line (flagged); a hold naming a large source
  file beside a target under its size; an M14 heading with no target named (flagged). And D8: a
  journal of one day prints "one day". Verify: on the base copy the three that must not flag and
  the one-day case fail; every existing case and expected file passes unchanged on both
- [x] 3.2 `sweep.py`: the target on disk decides, the line says when no named target is past its
  size, and one day is "one day". Verify: `check_sweep.py` 0 failed, no `*.expected.txt` changed

## 4. The skill text and the docs that describe it

- [x] 4.1 The maintain SKILL.md: M17's clause on the newest day follows D2, and step 5 runs
  `--check` on this run's report before it is committed (D7). The setup SKILL.md: T5 says how a
  part is split again. Verify: the diff is those three clauses; the T5 path run as written on a
  scratch copy ends in `split_doc.py --check` with nothing stale
- [x] 4.2 The docstrings of the three scripts, `docs/docs-architecture-design/
  anti-staleness-design-principles.md` (the rollover paragraph), `VERIFICATION.md` and
  `harness/README.md` (what the check scripts cover). Verify: `grep -rn "past z\|letter past\|
  regenerated at each rollover"` over `skills/`, `docs/docs-architecture-design/`,
  `VERIFICATION.md` and `harness/README.md` finds only text that is true

## 5. Integration

- [x] 5.1 The repository's whole script-level verification (VERIFICATION): the rollover, sweep
  and split checks, the chain, survey, scope and indexer fixtures. Verify: every one passes
- [x] 5.2 The portfolio regression: the base and the new `rollover.py`, dry run and apply at
  40/20 and 12/6, on copies of every live journal with its overflow directory. Verify: every
  entry is found once and in order in both results; every rolled file of several entries and
  every live file is within the budget in the new one, or named; each difference between the
  two is listed with the decision (D1 to D5) that explains it
- [x] 5.3 Read-only `sweep.py --check` from the sources on each field repository that has a
  maintain report. Verify: before and after are listed, and every flag that goes silent is one
  whose named targets are within their size today
- [x] 5.4 CHANGELOG entry, ROADMAP digest (five) and the open item of 2026-12-29 closed.
  Verify: `openspec validate rollover-and-check-field-fixes --strict`, both journals within the
  budget

## Workflow follow-up

- Archive with `--yes`, judged by the output text, then `openspec validate --specs --strict`.
- On the owner's word: `main` fast-forwarded to the archive commit and `deploy.sh` run from it,
  then the deployed scripts compared with the source. No push.
