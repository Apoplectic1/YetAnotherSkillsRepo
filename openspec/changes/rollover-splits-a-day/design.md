# rollover-splits-a-day: design

## Context

See `proposal.md`. The script before this change groups a journal's entries into days, keeps
whole days live newest first while they fit the keep share (the newest day always), and packs
the rest into files of at most the budget, each named by its first date; a day is never split,
so a day larger than the budget becomes one file over it, and a newest day larger than the
budget stays live whole. The indexer reads `YYYY-MM-DD[a-z].md` since 2026-11-28.

## Decisions

### D1: A day splits only when it cannot fit

Whole days stay together whenever they can. Two cases split a day at entry boundaries, never
below an entry: a day in the roll set larger than the budget with more than one entry, and the
newest day larger than the budget, which keeps its newest entries live (as many as fit the
keep share, at least one) and rolls the rest. A day of one entry is never split: in the roll
set it is a plain file alone, over the budget; as the newest day it stays live whole.
Rejected: splitting at the keep boundary on every run (a day of the work in hand would split
whenever the live share is full, though the live file stays under the budget).

### D2: A split day's pieces are lettered and stand alone

Every piece of a split day is named by the day and a letter, from `a` (`2026-11-15a.md`), and
holds no other day. Files of whole days keep their names (the first date). Rejected: the first
piece unlettered (two names for one shape) and pieces packed with neighbouring days (a
lettered file would then span days, and its letter would not say which day it parts).

### D3: Letters continue across runs

A day with lettered files already rolls lettered, its new pieces taking the next free letters,
so the rest of a day split by an earlier run (or by hand) never lands in a plain file that
sorts before it. A plain `YYYY-MM-DD.md` of a day that must roll lettered is refused (a rolled
file is never rewritten, and two names for one day would misorder), as is a letter past `z`.

### D4: An entry larger than a file moves whole

The split never goes below an entry. An entry larger than the budget is a file of its own, and
the dry run names it, so a journal of very long entries is visible and not silently over.

### D5: The note and the pieces' headers say it

A piece's header names its part (`# NOTEBOOK, 2026-11-28, part c (rolled over)`). The note a
first rollover adds to the live header states the split; a header that already carries a note
is not rewritten (the consumers' notes are corrected by hand after the release).

### D6: A thread's closing entry may be live and of the same day

Found by the GREEN reps (RO6, green2): a split day's older entry rolls while the newer entry
of the same day that closes its thread stays live, and the dry run lists only what rolls, so
a rep that reads only those entries carries a closed thread. M18's parenthesis gains "a later
entry includes one that stays live, of the same day when a day splits", and the open-threads
requirement a sentence and a scenario.

## Verification

`harness/rollover-fixture/check_rollover.py` builds journals with exact sizes in a scratch
directory and runs every case against expected names, sizes and refusals, the byte-for-byte
reconstruction checked by the script's own assert and again by the check. The portfolio
regression dry-runs and applies the old and the new script on copies of every journal at 40/20
and 12/6. The skill text gets RED/GREEN reps (the iron law): cell RO6, a journal whose newest
day is larger than the budget.
