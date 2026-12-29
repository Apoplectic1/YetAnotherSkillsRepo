# Spec Delta

## MODIFIED Requirements

### Requirement: The sweep's sources and the report's check are scripted
A maintain run SHALL begin with `sweep.py` beside the skill (the sources and budgets, one
line per item with its rule, changing nothing) and SHALL end with `sweep.py --check`, which
names each required line the report lacks by its rule; what graduates, where and with which
disposition remain the sweep's judgment. The skill text SHALL state each rule as its action
plus one boundary, a script's behavior left to the script and rationale to the design doc.

#### Scenario: The sources mode
- **WHEN** the script runs on a project directory
- **THEN** it lists the live journals against their budget (a journal past it keyed to M17),
  each rolled directory with the files newer than the last report's watermark (M19), the
  dated records, the archived openspec designs (M11), the targets with their sizes and
  splits (one past its budget keyed to M14, one past half of it to M9's content test), a
  portfolio DOMAIN beside the ancestor router or its absence (M15), the last report with its
  watermark, and the slices (M10)

#### Scenario: The check mode
- **WHEN** `--check` runs after a sweep whose report lacks one of the accounting slot's lines,
  or mentions a code-bug flag, a held promotion whose target is still past its size or a
  portfolio-level graduate that the ROADMAP carries no line for
- **THEN** it names each missing line by its rule (M16, M13, M14, M15), says nothing against
  a report and ROADMAP that carry them, and counts no line that says none, no or nothing
  beside the word it looks for

#### Scenario: The script is byte-exact on the fixtures
- **WHEN** the sources mode runs on baselined copies of the base TidePool, `big-journal` and
  `fat-arch`, and the check mode on the crafted `checked/`, `unchecked/` and `empty/` fixtures
- **THEN** its output matches `harness/sweep-fixture/<name>.expected.txt` byte for byte

#### Scenario: The trimmed text keeps its cells
- **WHEN** the rewritten skill text runs plan-only on one fixture copy per family (the base
  TidePool, `fat-arch`, `big-journal`, the reefstack from `ReefDash/` with and without a
  portfolio DOMAIN)
- **THEN** every cell those families earned still passes; a cell that fails names the clause
  restored, in the shortest form that passes

### Requirement: A day too large for a file splits at entry boundaries
The rollover SHALL split a day at entry boundaries, never below an entry, when the day does not
fit one file and holds more than one entry, and when the newest day whole would leave the live
file past the budget; its newest entries (about the keep share, at least one) then stay live.
An entry larger than a file SHALL move whole, named in the dry run.

#### Scenario: A day larger than the budget rolls in pieces
- **WHEN** the roll set holds a day of several entries larger than the budget
- **THEN** the day rolls in pieces each under the budget and holding that day alone, while the
  whole days beside it roll in files named by their first date

#### Scenario: A newest day larger than the budget keeps its newest entries live
- **WHEN** the newest day alone is larger than the budget
- **THEN** its newest entries, at most the keep share and at least one, stay in the live file
  and its older entries roll as its pieces

#### Scenario: A newest day under the budget in a live file past it is split
- **WHEN** a live file past the budget holds one day of several entries, the day alone under
  the budget and the header, the undated units and the day together past it
- **THEN** the day's older entries roll as its pieces, its newest stay, and the live file is
  within the budget

#### Scenario: A day of one entry is never split
- **WHEN** a day of a single entry is larger than the budget
- **THEN** in the roll set it is a plain `YYYY-MM-DD.md` alone, named in the dry run as an entry
  larger than a file, and as the newest day it stays live whole

### Requirement: A split day rolls in lettered files of its own
A split day's pieces SHALL be files of their own named by the day and a letter
(`YYYY-MM-DDa.md`, then `b`; after `z`, `za`, `zb` and on, which sort in the same order),
continuing the letters already rolled for that day, and a day with lettered files SHALL roll
lettered. A lettered roll the directory cannot take SHALL be refused.

#### Scenario: A day split by an earlier run continues its letters
- **WHEN** a day being rolled already has `YYYY-MM-DDa.md` and `b` in the directory
- **THEN** its entries roll as `YYYY-MM-DDc.md` and on, never as `YYYY-MM-DD.md`, and the index
  lists the day's files in date order

#### Scenario: A day past z continues with za
- **WHEN** a day being rolled already has `YYYY-MM-DDz.md`, or `YYYY-MM-DDza.md` after it
- **THEN** its next piece is `YYYY-MM-DDza.md`, or `zb`, and the index lists it after `z`

#### Scenario: A lettered roll the directory cannot take is refused
- **WHEN** a day must roll lettered while a plain `YYYY-MM-DD.md` of it exists
- **THEN** the script exits non-zero naming the file, and writes nothing

### Requirement: The split's own apparatus is no open line
`sweep.py --check` SHALL NOT count the split's own apparatus as an open line: the index's split
note (the paragraph `split_doc.py` opens with `Split (since YYYY-MM-DD): `), its `## Parts` list,
and each part's lines before its first `##` heading.

#### Scenario: A held promotion with no split-job line
- **WHEN** a report holds a promotion into a target still past its size and no line of a split
  ROADMAP names a pending split job, though the split note and every part's header name the
  split and its topics
- **THEN** the check names the missing line by M14

### Requirement: A report's held promotions are read from its held sections first
`sweep.py --check` SHALL read a report's held promotions from its sections whose heading, at any
level, names held as a word or M14: a section whose first non-blank line says none holds none,
another holds its top-level items, at least one. In a report with no such heading, a line SHALL
count only when it says held and names M14, a promotion, a graduate or a target doc, and is not negated.

#### Scenario: A held section that says none
- **WHEN** a report's `## Held (M9, M14)` section opens with "None." followed by more prose,
  and other lines of the report use "held" in prose
- **THEN** the check reports no held promotion

#### Scenario: A held section with items
- **WHEN** a report's `## Graduates held (M14)` section lists two items for a target still past
  its size and no ROADMAP line names a split job
- **THEN** the check counts two and names the missing line by M14; with such a line it names
  nothing

#### Scenario: A report without a held section
- **WHEN** a report has no such heading, and one line says `held: <claim> into VERIFICATION.md
  (M14)` while others use "held" in prose
- **THEN** the check counts that line alone; with only the prose lines, it reports none

## ADDED Requirements

### Requirement: A one-day journal's order is read from what it states
Where every dated entry of a journal has one date, `rollover.py` SHALL take the order from what
the journal states, in its live header and in the heads of its rolled files, or from `--order`
when given. No statement, statements that disagree, or an `--order` that contradicts the dates
SHALL be refused with a nonzero exit and nothing written.

#### Scenario: A newest-first journal of one day keeps its newest entries
- **WHEN** a `CHANGELOG.md` past the budget says "newest first" in its header and holds seven
  entries of one date
- **THEN** its older entries roll and its newest stay in the live file

#### Scenario: A rolled file's head states the order
- **WHEN** a one-day journal's live header states no order and the heads of its rolled files say
  "Newest at the bottom"
- **THEN** the journal is read newest last

#### Scenario: No order is stated
- **WHEN** a one-day journal of several entries states no order in its header and has no rolled
  file that does
- **THEN** the script exits naming `--order newest-first|newest-last` and writes nothing; with
  the option, it rolls by it

#### Scenario: Two statements disagree
- **WHEN** a one-day journal's header says "newest first" and a rolled file's head says "Newest
  at the bottom"
- **THEN** the script exits naming both statements and `--order`, and writes nothing

#### Scenario: The sweep gives a one-day journal no order
- **WHEN** the sources mode of `sweep.py` meets a journal of several entries of one date
- **THEN** its line says "one day" and names no order

### Requirement: The live file a rollover leaves is within the budget
The rollover SHALL leave the live file within the budget, its header, the rollover note and its
undated units counted. Where those and the newest entry alone pass the budget, it SHALL keep
that entry live and SHALL state the live file's size and the undated share, in the dry run too.

#### Scenario: A large undated section takes from the live share
- **WHEN** a journal's header and undated units leave less room under the budget than the keep
  share
- **THEN** the dated entries that stay live fit in that room, and the live file is within the
  budget

#### Scenario: The undated share alone is too large
- **WHEN** the header, the undated units and the newest entry together pass the budget
- **THEN** the newest entry stays live, the older ones roll, and the output names the live
  file's size and the bytes that are header and undated units

### Requirement: A rolled file's own head counts against the budget
A rolled file SHALL be within the budget with the head the script writes into it; a file of one
entry larger than that is the only exception, named in the output.

#### Scenario: Entries that fill the budget exactly take a second file
- **WHEN** a day's entries total the budget to the byte
- **THEN** they roll as two files, each within the budget with its head

### Requirement: A rollover adds to the index and rewrites nothing in it
A rollover SHALL insert into an existing `INDEX.md` one section for each rolled file that has
none, in file order, and SHALL leave every other byte of it as written. `journal_index.py` run
on its own SHALL write the whole index from the rolled files. Both SHALL name each Markdown file
of the directory whose name is not a rolled file's.

#### Scenario: Earlier sections survive a rollover
- **WHEN** a rollover adds `YYYY-MM-DD.md` to a directory whose index has a header and section
  headings edited by hand and sections for `...z.md`, `...za.md` and `...zb.md`
- **THEN** the index gains the new file's section in date order, and with that section removed
  it is byte-identical to the index before

#### Scenario: A file the index had lost is listed again
- **WHEN** a rollover runs on a directory holding a rolled file with no section in the index
- **THEN** the index gains that file's section too

#### Scenario: A file with another name is named
- **WHEN** the directory holds a Markdown file that is neither `INDEX.md` nor named as a rolled
  file
- **THEN** the output names it as not indexed

### Requirement: A hold asks for a split line only while its target is past its size
`sweep.py --check` SHALL ask for M14's split-job line only while a hold's target is past its
size today: a named document past the budget, or a named target doc not on disk. Where the
heading or the line names M14, an unsplit target doc past half the budget SHALL count as past
its size, and holds that name no target SHALL be flagged. Other holds SHALL be counted only.

#### Scenario: The split is made
- **WHEN** a report's hold names `DOMAIN.md`, since split with its index under the budget, and
  no ROADMAP line names a split job
- **THEN** the check counts the hold, says that no named target is past its size, and names
  nothing missing

#### Scenario: The holds wait for the owner
- **WHEN** a report's section "Held, each with its question" lists items of which one names an
  unsplit `VERIFICATION.md` at three quarters of the budget
- **THEN** the check counts them and names nothing missing; under the heading "Held (M14)" the
  same items are flagged

#### Scenario: The split is still pending
- **WHEN** the named target or part is past its budget and no ROADMAP line names a split job
- **THEN** the check names the missing line by M14

#### Scenario: A source named beside the target is not a target
- **WHEN** a hold names the journal file or dated record it came from, larger than the budget,
  beside a target under it
- **THEN** the check does not ask for a split line on that account

### Requirement: The check reads the run's own report before it is committed
The skill text SHALL have a run read its own report with `sweep.py --check` before that report
is committed: a later run reads a closed report, whose portfolio-level graduate may since have
been placed and its ROADMAP line closed.

#### Scenario: The step names its moment
- **WHEN** an agent follows the maintain procedure to its last step
- **THEN** the step has it run `--check` on the report it wrote, before the commit
