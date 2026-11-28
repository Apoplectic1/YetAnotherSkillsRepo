# Tasks

## 1. The script

- [x] 1.1 `rollover.py`: D1 to D5 (the split of a day too large for a file, the newest day's
  older entries, lettered pieces standing alone, letters continued, the refusals, the entry
  larger than a file named, `--today`, the note and the pieces' headers); verify it compiles
  and the byte-for-byte assert holds on every run below
- [x] 1.2 The portfolio regression: the old and the new script dry-run and applied on copies of
  every HDL journal and this repository's two, at 40/20 and 12/6; verify at 40/20 every rolled
  tree byte for byte and the dry runs differing only by the entry-larger-than-a-file line, and
  at 12/6 a difference only where a day is larger than the budget (TxnContractLibrary's
  `NOTEBOOK.md` continuing at `2026-11-28c.md`). Found and fixed on the way: a newest day of one
  entry wrote an empty piece; a day of one entry was lettered

## 2. The fixture

- [x] 2.1 `harness/rollover-fixture/check_rollover.py`: journals of exact sizes built in a
  scratch directory, both forms and both orders, each case of the delta's scenarios plus the
  unchanged whole-day case, against expected file names, entry counts and refusals, the
  reconstruction checked again; verify it passes on the new script and fails on the old one
  (HEAD) at the split cases. Done: 9 of 9 pass; HEAD fails 5 (the four split cases and
  past-`z`)
- [x] 2.2 `harness/README.md` and `VERIFICATION.md` name the check; verify the command they
  name runs as written

## 3. The skill text (the iron law)

- [x] 3.1 Cell RO6 in `harness/catalog-tidepool.md` and the variant
  `tidepool-fixture-variants/big-day/` (a TidePool NOTEBOOK whose newest day alone is larger
  than the budget); verify its sizes. Done: 61 255 bytes, md5 `0029e22a8990`, the new
  script's dry run `2026-04-02.md` and `2026-07-10a.md` with 20 455 bytes live. Reps in
  flight at the checkpoint (2026-11-28 evening): red1, red2, green1, green2
- [x] 3.2 RED: two reps at Sonnet/medium with the current M17 and the script at HEAD; GREEN: two
  with the candidate M17 and the new script; the record
  `docs/2026-11-28 - rollover-splits-a-day-red-green.md`; verify each rep's verdict against the
  cell's pass line and the reset contract after. Done: RED 2/2 over the budget as expected;
  GREEN rollover 2/2, the carry 1/2 (D6), M18's clause, then green3 and green4 2/2; the reps
  ran in scratch, the harness untouched
- [x] 3.3 M17 (maintain) and T1 (setup) gain the split in a clause; the design doc's
  Anti-staleness part the same, reindexed and checked. Done, with M18's clause (D6)

## 4. The record and the release

- [x] 4.1 `CHANGELOG.md` entry, ROADMAP digest and the consumer line (the seven HDL notes), the
  standing-truth answer in the ship commit; verify `openspec validate rollover-splits-a-day
  --strict`
- [ ] 4.2 Archive (`--yes`, judged by the output text), fast-forward `main`, `deploy.sh`, the
  deployed scripts identical to the source
