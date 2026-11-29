## ADDED Requirements

### Requirement: A split target's parts are held to the budget
The sweep script's sources mode SHALL hold each part of a split target (a target whose directory
of the same name holds its parts) to the budget as it holds a target: a part past the budget is
listed under the target's line by its path and size, keyed to M14, and a part under it adds no
line.

#### Scenario: A part past the budget is marked
- **WHEN** `sweep.py` runs on a project whose `ROADMAP.md` is a split index and two of the parts
  in `ROADMAP/` are past the budget while the index is not
- **THEN** under the ROADMAP line it prints one line for each of the two parts, naming its path
  and size and the M14 hold, and none for the part under the budget

#### Scenario: The split fixture is byte-exact
- **WHEN** the sources mode runs on a copy of `harness/sweep-fixture/split-roadmap/`
- **THEN** its output matches `harness/sweep-fixture/split-roadmap.expected.txt` byte for byte

### Requirement: A split target's index is held to the budget
The sweep script's sources mode SHALL mark a split target's index past the budget on the
target's line as it marks an unsplit target past it, keyed to M14, beside the split and its
parts.

#### Scenario: A split index past the budget is marked
- **WHEN** the index of a split ROADMAP is past the budget
- **THEN** the ROADMAP line carries the M14 hold for the index, and each part past the budget
  is still listed under it

### Requirement: The check reads a split ROADMAP whole
`sweep.py --check` SHALL read a split ROADMAP whole: the index and every part its `## Parts` list
names, for each open line M13, M14 and M15 ask for. A part the list names that is missing SHALL
stop the check with a nonzero exit naming the part.

#### Scenario: The open lines sit in a part
- **WHEN** `--check` reads a report with a code-bug flag, a held promotion and a portfolio-level
  graduate, and the ROADMAP lines for all three sit in a part of a split ROADMAP, never in its
  index
- **THEN** it finds each line and names nothing missing, and its output matches
  `harness/sweep-fixture/split-roadmap-check.expected.txt` byte for byte

#### Scenario: A listed part is missing
- **WHEN** the index's `## Parts` list names a part that is not in `ROADMAP/`
- **THEN** the check prints nothing to stdout and exits nonzero naming that part

### Requirement: The split's own apparatus is no open line
`sweep.py --check` SHALL NOT count the split's own apparatus as an open line: the index's split
note (the paragraph `split_doc.py` opens with `Split (since YYYY-MM-DD): `), its `## Parts` list,
and each part's lines before its first `##` heading.

#### Scenario: A held promotion with no split-job line
- **WHEN** a report holds a promotion and no line of a split ROADMAP names a pending split job,
  though the split note and every part's header name the split and its topics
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
- **WHEN** a report's `## Graduates held (M14)` section lists two items and no ROADMAP line
  names a split job
- **THEN** the check counts two and names the missing line by M14; with such a line it names
  nothing

#### Scenario: A report without a held section
- **WHEN** a report has no such heading, and one line says `held: <claim> into VERIFICATION.md
  (M14)` while others use "held" in prose
- **THEN** the check counts that line alone; with only the prose lines, it reports none

### Requirement: A watermark slot naming no rolled file is stated
The sweep script's sources mode SHALL read the last report's watermark slot as `--check` reads
it: a slot line that names no rolled file (`watermark: no rolled files`) is a stated watermark,
printed as written, and only a report without the line is marked M16.

#### Scenario: No rolled files is stated
- **WHEN** the last report's slot says `watermark: no rolled files`
- **THEN** the sources mode prints the slot line as the report's watermark and does not mark it
  M16

### Requirement: The maintain tools print their usage
`sweep.py`, `rollover.py` and `journal_index.py` SHALL take `-h` or `--help` anywhere on the
command line as a request for the usage: the module's usage on stdout, exit 0, nothing on
stderr, and nothing read or written.

#### Scenario: Help is not a path
- **WHEN** any of the three runs with `--help` or `-h` as its only argument, in an empty directory
- **THEN** it prints its usage and exits 0, and the directory stays empty
