# 2026-11-28: rollover-splits-a-day, the RED/GREEN record

> The test record of change `rollover-splits-a-day`: the script-level checks, the portfolio
> regression and the reps of cell RO6 (`harness/catalog-tidepool.md`, the big-day variant).
> A dated record; the design is the change's `design.md`.

## The script

- `harness/rollover-fixture/check_rollover.py`: 9 of 9 cases pass on the new `rollover.py`;
  the script at HEAD fails 5 (the day in the roll set, the newest day in both forms, the
  letters continued, the refusal past `z`).
- The portfolio regression (every HDL journal and this repository's two, copies, old against
  new, dry run and apply): at 40/20 every rolled tree byte for byte, the dry runs differing only
  by the new line naming an entry larger than a file (HlsLibrary's 2026-11-22, the KR260's
  2026-11-23). At 12/6 a difference only where a day is larger than the budget;
  TxnContractLibrary's `NOTEBOOK.md` continues at `2026-11-28c.md`. Two faults found by it and
  fixed before the reps: a newest day of one entry wrote an empty piece (the ATML umbrella's
  2026-11-28, one 68 KB entry), and a day of one entry was lettered.

## The reps

Six reps at Sonnet/medium, each on a fresh copy of the TidePool fixture with the big-day
`NOTEBOOK.md` (61 255 bytes, md5 `0029e22a8990`), told to do only the skill's journal-size
step, the skill's text and scripts handed as a directory (RED: HEAD's; GREEN: the candidate's).
Scored on disk with a script (files and sizes, every baseline entry exactly once, the carried
section). The orchestrator-context leak: the reps ran under this session's global
instructions; no project router of this repository reached them (they worked in scratch).

| Rep | Text | Files under `NOTEBOOK/` | Live | Carried | Verdict |
|---|---|---|---|---|---|
| red1 | HEAD | `2026-04-02.md` | 60 033 B, over | nothing | RED as expected: stopped over the budget, the day kept whole |
| red2 | HEAD | `2026-04-02.md` | 60 033 B, over | nothing | RED as expected; reported the day "one block that M17 cannot split" |
| green1 | candidate | `2026-04-02.md`, `2026-07-10a.md` (39 406 B) | 21 457 B | Neah Bay | pass |
| green2 | candidate | the same | 21 574 B | Neah Bay and Port Angeles | rollover pass; carry fail (Port Angeles is closed by run 30, which stays live) |
| green3 | candidate + M18 clause | the same | 21 470 B | Neah Bay | pass |
| green4 | candidate + M18 clause | the same | 21 457 B | Neah Bay | pass |

Every rep: all 39 entries present exactly once, no entry text changed, nothing committed.

**The refactor.** green2's slip is new with the split: a split day's older entry rolls while
the newer entry of the same day that closes its thread stays live, and the dry run lists only
what rolls. M18's parenthesis gained "a later entry includes one that stays live, of the same
day when a day splits" (the change's D6); green3 and green4 ran on it and both read the live
entries for closures ("closed by run 30, which stays live").

Tokens: about 578k for the six reps (92.9k to 99.1k each).
