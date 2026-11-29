# Tasks

## 1. The scripts

- [x] 1.1 `rollover.py`: the form read from the presence of a dated `##` heading, no count;
  the docstring says so. Verify: it compiles and the byte-for-byte assert holds on every run
  below
- [x] 1.2 `journal_index.py`: the comma after a dated bullet's date kept with the date, a dated
  bullet under a bare date heading indented under its day; the docstring says so

## 2. The fixture and the regression

- [x] 2.1 `harness/rollover-fixture/check_rollover.py`: cases 10 and 11. Verify: 11 of 11 pass
  on the new script; the script at HEAD passes the nine and fails both new cases (the day
  headings left live, the rolled file holding no heading; the undated section's bullets taken
  for the entries). Done: `all cases pass`; HEAD `6 failure(s)` in the two cases
- [x] 2.2 The portfolio regression: the old and the new `rollover.py` dry-run and applied on
  copies of every journal of the HDL tree and this repository at 40/20 and 12/6, and both
  indexers on a copy of every overflow directory. Verify: no dry run differs, no file but
  `INDEX.md` differs, and an index differs only in lines the defect wrote. Done: 17 journals,
  0 differ; 11 directories, 2 indexes differ, 27 lines, each a dated bullet whose date a comma
  follows
- [x] 2.3 The shape met in the field: a consumer's CHANGELOG as it was before its roll (18 day
  headings over 27 dated bullets, 84 KB), rolled at 40/20 by both scripts. Verify: the script at
  HEAD leaves every day heading live; the new one rolls days whole. Done: the new script's two
  rolled files and its live file equal, byte for byte, the ones the consumer holds (rolled
  there by a wrapper that disabled the bullet pattern)
- [x] 2.4 `journal_index.py` on a copy of `harness/journal-index-fixture/NOTEBOOK/`. Verify:
  `INDEX.expected.md` reproduced byte for byte

## 3. The record and the release

- [x] 3.1 `CHANGELOG.md` entry, ROADMAP digest, the fixture's line in `harness/README.md`,
  VERIFICATION's clause on an index line a defect wrote, the standing-truth answer in the ship
  commit; verify `openspec validate
  rollover-reads-day-headings --strict`
- [x] 3.2 Archive (`--yes`, judged by the output text), fast-forward `main`, `deploy.sh`, the
  deployed scripts identical to the source, `git push origin main`. Done: archived (`+ 2 added`), the
  main specs 5 of 5 strict, `main` at the archive commit, the two deployed scripts identical to
  the source and the deployed `rollover.py` passing 11 of 11, the mirror at the same commit
