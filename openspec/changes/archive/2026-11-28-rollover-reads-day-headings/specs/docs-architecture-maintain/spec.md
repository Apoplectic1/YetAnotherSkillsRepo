## ADDED Requirements

### Requirement: A dated heading makes a journal a heading journal
The rollover scripts SHALL read a journal that has a dated `##` heading as a heading journal
however many dated bullets it holds: a top-level bullet belongs to the entry or the undated
section it sits under, and a day written as a bare date heading over dated bullets is one
entry.

#### Scenario: Day headings over dated bullets roll as days
- **WHEN** `rollover.py` meets a journal past its budget whose days are bare date headings
  (`## 2026-10-04`) over dated top-level bullets (`- 2026-10-04, **the title** ...`), the
  bullets outnumbering the days
- **THEN** each day rolls whole with its heading, and no heading stays in the live file
  without its bullets

#### Scenario: An undated section of dated bullets stays live
- **WHEN** a journal of dated `##` entries also holds an undated section (`## Open threads`)
  of dated bullets, more of them than there are entries
- **THEN** the entries roll as in a journal without the section, and the section stays in the
  live file with its bullets

### Requirement: A dated bullet is indexed as written and under its day
`journal_index.py` SHALL list a dated top-level bullet with its date as written, a comma after
the date staying with the date, and indented under its day when it sits under a bare date
heading.

#### Scenario: A dated bullet under its day's heading
- **WHEN** `journal_index.py` meets a rolled file whose days are bare date headings over dated
  top-level bullets (`## 2026-10-04`, then `- 2026-10-04, **the title** ...`)
- **THEN** `INDEX.md` lists the day and, indented under it, each bullet as
  `2026-10-04, **the title** ...` with no space before the comma, while a dated bullet in a
  file without date headings is listed at the top level
