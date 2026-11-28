## MODIFIED Requirements

### Requirement: Journals roll over by date into a frozen overflow directory
The MAINTAIN skill SHALL roll over, before its fan-out, any journal (`NOTEBOOK.md`,
`CHANGELOG.md`) whose size passes the budget (40 KB by default): the oldest days move into a
directory named for the file (`NOTEBOOK/`, `CHANGELOG/`), whole days together in files of at
most the budget named by their first date, with about half the budget left in the live file;
entries move byte for byte and keep their text. The rollover also runs on its own whenever a
journal passes the budget.

#### Scenario: A journal past its budget is rolled before the sweep
- **WHEN** a MAINTAIN run meets a `NOTEBOOK.md` past the budget
- **THEN** before any graduation worker runs, `NOTEBOOK/` exists with rolled files each under
  the budget and an `INDEX.md`, the live file holds the newest entries with the rollover note
  in its header, and the live entries plus the rolled entries reconstruct the original entries
  byte for byte

### Requirement: Open threads are carried into the live file before their entry rolls
Before applying, the operator SHALL carry each open thread of an entry about to roll (not
closed by a later entry, tracked in no ROADMAP) into the live file's "Open threads (carried at
a rollover)" section. A later entry includes one that stays live, of the same day when a day
splits.

#### Scenario: An open thread is carried, a closed one is not
- **WHEN** an entry about to roll carries an open item that no later entry closes and no
  ROADMAP tracks
- **THEN** the live file's "Open threads (carried at a rollover)" section gains one line for it
  naming the rolled file, while an item a later entry closed is not carried as open

#### Scenario: A thread closed by a live entry of its own day is not carried
- **WHEN** a split day's older entry about to roll opens an item that a newer entry of the same
  day, staying live, closes
- **THEN** the item is not carried as open

## ADDED Requirements

### Requirement: A day too large for a file splits at entry boundaries
The rollover SHALL split a day at entry boundaries, never below an entry, when the day is
larger than the budget and holds more than one entry, and when the newest day is larger than
the budget, whose newest entries (about the keep share, at least one) then stay live. An entry
larger than the budget SHALL move whole, named in the dry run.

#### Scenario: A day larger than the budget rolls in pieces
- **WHEN** the roll set holds a day of several entries larger than the budget
- **THEN** the day rolls in pieces each under the budget and holding that day alone, while the
  whole days beside it roll in files named by their first date

#### Scenario: A newest day larger than the budget keeps its newest entries live
- **WHEN** the newest day alone is larger than the budget
- **THEN** its newest entries, at most the keep share and at least one, stay in the live file
  and its older entries roll as its pieces

#### Scenario: A day of one entry is never split
- **WHEN** a day of a single entry is larger than the budget
- **THEN** in the roll set it is a plain `YYYY-MM-DD.md` alone, named in the dry run as an entry
  larger than a file, and as the newest day it stays live whole

### Requirement: A split day rolls in lettered files of its own
A split day's pieces SHALL be files of their own named by the day and a letter
(`YYYY-MM-DDa.md`, then `b`), continuing the letters already rolled for that day, and a day
with lettered files SHALL roll lettered. A lettered roll the directory cannot take SHALL be
refused.

#### Scenario: A day split by an earlier run continues its letters
- **WHEN** a day being rolled already has `YYYY-MM-DDa.md` and `b` in the directory
- **THEN** its entries roll as `YYYY-MM-DDc.md` and on, never as `YYYY-MM-DD.md`, and the index
  lists the day's files in date order

#### Scenario: A lettered roll the directory cannot take is refused
- **WHEN** a day must roll lettered while a plain `YYYY-MM-DD.md` of it exists, or its pieces
  would need a letter past `z`
- **THEN** the script exits non-zero naming the file or the letter, and writes nothing
