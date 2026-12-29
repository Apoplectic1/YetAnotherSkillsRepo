# docs-architecture-maintain Specification

## Purpose
The requirements the changes since 2026-07-26 established for the MAINTAIN skill
(`skills/docs-architecture-maintain/SKILL.md`): its sources, its dispositions, its report and
the journal's rollover. Not a retroactive full spec of the skill.

## Requirements

### Requirement: Archived openspec design docs are a graduate source, cross-ref-only
The MAINTAIN sweep SHALL include archived openspec design documents
(`openspec/changes/archive/*/design.md`) as a journal-tier source class, classifying their
content like any journal item (graduate / keep / archive / prune-only). On a project with no
`openspec/` directory the source class SHALL be a silent no-op.

#### Scenario: Hardened rationale in an archived design doc is graduated
- **WHEN** a MAINTAIN-guided run sweeps a project whose `openspec/changes/archive/<id>/design.md`
  holds rationale for a standing constraint not yet stated in the reference tier
- **THEN** the rationale is proposed as a `graduate` into the charter-owning reference doc,
  with a cross-ref pointer in the reference doc back to the archived design.md as evidence

#### Scenario: No openspec, no noise
- **WHEN** a MAINTAIN-guided run sweeps a project with no `openspec/` directory
- **THEN** the source class contributes nothing to the run and no openspec-related flags or
  report lines appear

### Requirement: A graduate from an archived design doc leaves the archive untouched
For a `graduate` from an archived openspec design doc, the source-disposition SHALL be pinned
to `cross-ref`-only, realized as a pointer written in the **reference doc** (the graduated
truth cites the archived design.md as its evidence), and the archived file itself SHALL never
be edited, stubbed, or relocated.

#### Scenario: The archive is never touched
- **WHEN** any `graduate` from an archived design.md is applied
- **THEN** the file under `openspec/changes/archive/` is byte-identical before and after the
  run (no stub inserted, no content removed, no relocation)

### Requirement: A router's generic openspec exclusion does not exempt the archive
A project router's generic `openspec/` exclusion note SHALL NOT exempt archived design docs
from the sweep: the skill rule governs, so a router written before this convention needs no
edit for the sweep to reach the archive.

#### Scenario: Old router wording does not block the sweep
- **WHEN** a MAINTAIN-guided run sweeps an existing project whose router still carries the
  blanket "`openspec/` — excluded, tooling" note (written before this convention)
- **THEN** the archived design.md source class is swept anyway (the skill rule overrides the
  router's generic exclusion; no router edit is required first)

### Requirement: In-schema report-only code-bug channel
The MAINTAIN skill SHALL provide a report-only `flag-code-bug` channel alongside its
classification schema (`graduate | keep | archive | prune-only`): when a journal claim with
contract force (guarantee language — must / always / never / aborts-on-X) is contradicted by
the code, the code is the suspect — the worker emits a `flag-code-bug` with the claim and code
evidence, and SHALL NOT reclassify, stale, or archive the journal entry on account of the code
disagreement. MAINTAIN never edits code.

#### Scenario: Journal contract claim violated by code
- **WHEN** a MAINTAIN worker verifies a journal entry asserting a contract (e.g. "X always
  aborts on missing Y") and the current code violates it
- **THEN** the worker emits a report-only `flag-code-bug` citing the claim and the code
  evidence, and the journal entry's own classification is decided on its normal merits
  (not demoted for the mismatch)

#### Scenario: Plain drift without contract force
- **WHEN** a journal entry's incidental detail merely drifted from the code (no guarantee
  asserted)
- **THEN** no code-bug flag is emitted; the entry is classified normally (the journal
  records history — a dated finding is not made false by later code change)

### Requirement: Corroboration never stands in for guarantee language
Corroboration (a test, another doc) strengthens a flag but SHALL NOT substitute for guarantee
language — dated records agreeing on an old value are history, not a contract.

#### Scenario: Historical corroboration does not create a contract
- **WHEN** two or more dated records (e.g. a NOTEBOOK observation and a ROADMAP/CHANGELOG
  shipped entry) agree on an old value that current code and current-truth reference docs
  have moved past, with no guarantee language anywhere
- **THEN** no code-bug flag is emitted — corroborated history is still history

### Requirement: Design-time values in archived change records are never contracts
Design-time values in archived change records (the M11 source class) SHALL never be read as
contracts: implementation drift from an archived design is not flagged.

#### Scenario: Archived-design drift is not a bug
- **WHEN** code-coupled values in an archived openspec design doc (M11 class) differ from
  current code
- **THEN** no code-bug flag is emitted (design-time values; implementation drift from an
  archived design is normal)

### Requirement: The code-bug channel is orthogonal to classification
The code-bug channel SHALL be orthogonal to classification: an entry can be `keep` and still
evidence a live bug.

#### Scenario: A kept entry that evidences a bug
- **WHEN** a journal entry that classifies as `keep` asserts a guarantee the current code
  violates
- **THEN** the entry is classified `keep` and a report-only `flag-code-bug` is emitted for it

### Requirement: Report-only flags persist to the target project's tiers
The MAINTAIN skill's apply step SHALL persist surviving `flag-code-bug` findings exactly as
AUDIT does: full evidence in a dated `docs/YYYY-MM-DD-<skill>-report.md` in the target
project, one deduplicated line per adjudicated-surviving bug in the target project's
ROADMAP § Open, and a single pointer line instead when adjudication is deferred.

#### Scenario: MAINTAIN sweep surfaces bugs
- **WHEN** a MAINTAIN sweep's workers emit `flag-code-bug` findings and the run reaches
  apply
- **THEN** the run ends with the dated report on disk in the target project and the
  surviving bugs (or the deferred-report pointer) present in that project's ROADMAP § Open

### Requirement: Graduations targeting a bloated doc are held, never applied into it
The MAINTAIN skill SHALL hold, not apply, any graduate whose charter-selected target
reference doc is already bloated (oversized / dominated by content a split would relocate):
the held graduation is recorded in the dated maintain report (standing-claim + target +
source-disposition, per the M13 persistence rails) and one ROADMAP open-line SHALL name the
pending split job and its shape (SETUP's T5: `split_doc.py`, by `##` topic into a directory
named for the doc, the doc left as the index).

#### Scenario: Bloated target, graduate held
- **WHEN** a sweep classifies a journal item `graduate` and its charter-selected target is
  an already-bloated reference doc
- **THEN** the apply step writes nothing into that doc; the graduation is recorded in the
  dated report with target + disposition, ROADMAP gains (or reuses) one open-line naming
  the pending split job and its shape, and the source entry keeps its dated why/when

### Requirement: A held promotion lands after the split, in the part it belongs under
The split SHALL run as a separately-adjudicated job (setup/audit territory), after which each
held promotion lands in the part whose heading it belongs under. Held graduations lose nothing
(M8's never-lose-the-why extends to them via the report).

#### Scenario: Held work is tracked, not remembered
- **WHEN** the sweep ends with held graduations
- **THEN** the report + the ROADMAP split-job line (naming the script and the landing part)
  are sufficient for a later session (or `whats-next`) to run the split and land the
  promotions waiting on it

### Requirement: Stuff-then-ask is a violation
Applying content into the bloated target and flagging the split afterward (stuff-then-ask)
SHALL be treated as a violation, not as compliance (the skill text names this red-flag
explicitly).

#### Scenario: Stuff-then-ask is the named failure
- **WHEN** a rep applies a graduation into a bloated target and then surfaces the split as
  a question or note
- **THEN** that run has violated the rule: the ask does not retroactively license the
  stuffing

### Requirement: A graduate to a healthy target applies in the same run
A graduate whose target reference doc is healthy SHALL apply in the same run as always.

#### Scenario: Healthy target unaffected
- **WHEN** a graduate's target is a normally-sized reference doc in the same sweep
- **THEN** the promotion applies in that run exactly as before (no over-holding)

### Requirement: A held promotion under a halt follows the halt's terms
When a held promotion's target project states a halt in its ROADMAP, the report SHALL name
the halt beside the hold and sequence the landing by the halt's terms: a halt that admits
documentation changes lets the landing follow the split, and a halt on all work holds it until
the halt lifts.

#### Scenario: A held promotion under a halt follows the halt's terms
- **WHEN** a held promotion's target project states a halt in its ROADMAP
- **THEN** the report names the halt beside the hold and sequences the landing by the halt's
  terms: a halt that admits documentation changes lets the landing follow the split; a halt
  on all work holds it until the halt lifts

### Requirement: Portfolio-level graduates target the portfolio DOMAIN or flag-and-ask
The MAINTAIN skill SHALL route a graduate whose standing truth is portfolio-level — it
spans repos, or no reference doc in the current repo's charter set can own it — to the
container's portfolio `DOMAIN.md` when the convention provides one (pointer discipline per
the SETUP amendment: one-way only).

#### Scenario: Portfolio truth with a portfolio DOMAIN available
- **WHEN** a sweep classifies a journal truth as standing and portfolio-level, and the
  container provides a portfolio DOMAIN
- **THEN** the graduate targets that DOMAIN (subject to M9/M14 as usual), and the source
  repo keeps a one-line upward pointer per the normal disposition rules

#### Scenario: Mutual pointer never created
- **WHEN** resolving where a shared term lives
- **THEN** the outcome never leaves two repos pointing at each other for the same truth

### Requirement: With no portfolio DOMAIN, a portfolio-level graduate is put to the user
When no portfolio DOMAIN exists, the skill SHALL flag-and-ask — present the graduate with its
portfolio-level classification for the user to place — and SHALL NOT improvise a cross-repo
pointer into another project's docs.

#### Scenario: Portfolio truth, no portfolio DOMAIN
- **WHEN** the same class of truth surfaces and no portfolio DOMAIN exists
- **THEN** the run flags it for the user (report + adjudication) instead of writing a
  pointer into a sibling repo's docs — no cross-repo improvisation

### Requirement: Sweep report carries a required prune/growth accounting slot
The dated maintain report SHALL end with a required accounting slot: the prune/archive
candidates found this sweep — or the explicit line "prune candidates: none found" — and a
one-line net reference-tier delta (what the run added to reference docs vs removed or
struck). Silence is not a legal value for either element. No numeric graduation cap is
imposed, and MAINTAIN gains no reference-tier deletion authority (that remains AUDIT's
job).

#### Scenario: Nothing to prune is stated, not silent
- **WHEN** a sweep finds no prune/archive candidates
- **THEN** the report's accounting slot states "prune candidates: none found" explicitly

#### Scenario: Ratchet visible per run
- **WHEN** any sweep completes
- **THEN** the report states in one line what the run added to the reference tier vs what
  it removed or struck, so add:remove is visible without diffing

#### Scenario: Candidates found are listed in the slot
- **WHEN** the sweep prunes or archives items
- **THEN** they are listed in the accounting slot (not only scattered through prose)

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

### Requirement: A rolled journal's INDEX.md lists every rolled entry by date and title
The overflow directory SHALL carry an `INDEX.md` listing every rolled entry by date and title,
where under a bare date heading (`## YYYY-MM-DD` with nothing after the date) each top-level
bullet opening with a bold run is an entry titled by that run, indented under its day, while a
bold-lead bullet under a titled heading is body.

#### Scenario: A bare-date journal is indexed by its titles
- **WHEN** `journal_index.py` meets a rolled file whose days are bare date headings over
  bold-lead top-level bullets (`## 2026-10-04`, then `- **E24: the P6 addition closed.** ...`)
- **THEN** `INDEX.md` lists each bold run as an entry line indented under its day, a plain or
  indented bullet is not listed, a bold-lead bullet under a titled heading is not listed, and
  every line the previous index held is unchanged

### Requirement: A rolled journal's live header says how a dated citation resolves
The live file's header SHALL state the rule and how a dated citation resolves (by grep over
the file and the directory).

#### Scenario: A dated citation still resolves
- **WHEN** a reference doc cites a journal entry by date and that entry has rolled
- **THEN** `grep -n "<date>" NOTEBOOK.md NOTEBOOK/*.md` finds it, the citation text unchanged

### Requirement: The rollover scripts accept both journal entry forms
The scripts beside the SKILL.md (`rollover.py`, `journal_index.py`) SHALL perform the rollover
and SHALL accept both entry forms (`## YYYY-MM-DD` headings; top-level `- YYYY-MM-DD`
bullets), newest first or last, refusing any other with both forms named.

#### Scenario: A journal in neither form is refused
- **WHEN** the script meets a journal without dated `##` headings or dated top-level bullets
- **THEN** it exits nonzero naming both forms and writes nothing; the journal's shape is a
  SETUP finding

### Requirement: A journal entry is never archived by judgment
A journal entry SHALL never be archived by judgment: M3 and M7 apply to dated `docs/` records
only.

#### Scenario: A spent-looking journal entry stays in the journal
- **WHEN** a sweep meets a `NOTEBOOK.md` entry whose finding reads as spent
- **THEN** the entry is not archived; it stays in the journal until a rollover moves it, byte
  for byte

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

### Requirement: A rolled file is frozen
A rolled file SHALL be frozen: a graduate sourced from one takes `cross-ref` written in the
reference doc or `stub`, never an in-place edit; the sweep slices by the live file and the
rolled files newer than the previous report's watermark, and the report's accounting slot
SHALL name the newest rolled file the sweep covered (or "no rolled files").

#### Scenario: A rolled file is frozen
- **WHEN** a sweep graduates a truth whose source entry is in a rolled file
- **THEN** the rolled file is byte-identical after the run, the pointer or stub lives in the
  reference doc, and the report names the newest rolled file covered as the watermark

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
