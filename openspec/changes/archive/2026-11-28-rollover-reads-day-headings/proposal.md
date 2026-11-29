## Why

`rollover.py` decided a journal's entry form by counting: dated `##` headings against dated
top-level bullets, the larger count winning. A journal that writes a day as a bare date heading
over dated bullets (`## 2026-11-06`, then `- 2026-11-06, **the title** ...`) has more bullets
than days, so it was read as a bullet journal: the bullets rolled and every day heading stayed
in the live file. A consumer met it on a CHANGELOG of that shape (2026-11-28) and rolled it by
a wrapper that disabled the bullet pattern. The same count misreads a journal of `##` entries
beside an undated section of dated bullets (an "Open threads" list longer than the entries
are many).

`journal_index.py` listed such a bullet with a space before the comma that follows its date
(`2026-11-06 , **the title**`) and at its day's own level, where a bold-lead bullet under a
bare date heading is indented under its day.

## What Changes

- `rollover.py`: one dated `##` heading makes the journal a `##` journal, however many dated
  bullets it holds; a bullet journal is a journal with no dated `##` heading. No count.
- `journal_index.py`: a comma after a dated bullet's date stays with the date, and a dated
  bullet under a bare date heading is indented under its day.
- `harness/rollover-fixture/check_rollover.py`: two cases, the day headings over dated bullets
  and the undated section of dated bullets; the script at HEAD fails both.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `docs-architecture-maintain`: two requirements ADDED, how a journal with dated headings and
  dated bullets is read, and how a dated bullet is indexed.

## Impact

The two scripts beside the maintain skill's SKILL.md and the fixture check. No skill text
changes, so no RED/GREEN rep. An index line written with the defect changes when its
directory is next indexed: the space before the comma goes, and under a bare date heading the
line is indented. No other index line changes (the portfolio regression), and the indexer's
own fixture is reproduced byte for byte.
