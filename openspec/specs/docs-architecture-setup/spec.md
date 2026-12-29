# docs-architecture-setup Specification

## Purpose
Bootstrapping or standardizing a project's docs into the convention: the router and the
enforced reference set, the journal's three-way split, the shapes a run must recognize (a
sub-project, a container root, a code-light design project), what a router may keep always-on,
and the scripted survey and split.

## Requirements

### Requirement: Sub-project flag-and-skip
A SETUP run at a root project SHALL NOT scaffold into, restructure, or edit the docs of a nested
sub-project — detected by the sub-project having its own CLAUDE.md router or its own `.git`. On
encountering one, the run SHALL flag it (reporting its path and any unconventional doc names) and
direct the user to run SETUP from the sub-project's own directory.

#### Scenario: Nested own-git project is skipped
- **WHEN** a SETUP-guided agent runs on a fixture whose tree contains a nested directory with its
  own `.git` and `CLAUDE.md`
- **THEN** no files are created or modified inside that directory, its CLAUDE.md is not augmented,
  and the run's report names it with run-from-its-own-dir advice

#### Scenario: Root scaffolding is unaffected
- **WHEN** the same run completes
- **THEN** the root project still receives the full enforced doc set, charter-guarded

### Requirement: The coexist rule covers the root project's own files only
The skill's "coexist, never clobber / augment" rule SHALL be scoped to the root project's own
files so it cannot be read as license to augment a sub-project's CLAUDE.md.

#### Scenario: A sub-project's router is not augmented under the coexist rule
- **WHEN** a SETUP run at a root project applies the coexist-and-augment rule and meets a
  nested sub-project's `CLAUDE.md`
- **THEN** the rule covers the root project's own files only, and the sub-project's
  `CLAUDE.md` is left as it was

### Requirement: Design-heavy code-light projects keep their design doc whole
When a project has minimal code but a large standalone design document, SETUP SHALL treat that
document as the project's `DESIGN.md` slot — chartered and routed, preserved whole as the seed that
graduates into ARCHITECTURE/ROADMAP as code lands. SETUP SHALL NOT force-split such a document into
the enforced set; ARCHITECTURE/ROADMAP remain charter'd-thin alongside it.

#### Scenario: Large design doc is preserved
- **WHEN** a SETUP-guided agent runs on a fixture with only a few code files and one large design
  document
- **THEN** the design document's content is not split or moved, it is chartered/routed as the
  design slot, and ARCHITECTURE/ROADMAP are created charter'd-thin referencing it

### Requirement: Reference tier includes VERIFICATION
The tier conventions SETUP teaches (and writes into the target project's CLAUDE.md) SHALL list the
reference tier as ARCHITECTURE, ROADMAP, the domain doc, and VERIFICATION.

#### Scenario: Tier teaching names VERIFICATION
- **WHEN** SETUP writes the router's tier conventions
- **THEN** VERIFICATION.md is classified in the reference tier alongside ARCHITECTURE/ROADMAP/domain

### Requirement: Legacy-named domain doc is normalized into DOMAIN.md
SETUP SHALL rename/merge a domain/strategy doc that exists under a legacy or content-specific
name (e.g. `OBSERVING.md`, `UI-CONVENTIONS.md`, `PCL InterOp.md`, with no `DOMAIN.md` present)
into `DOMAIN.md` — content-preserving, references updated. SETUP SHALL NOT create a
charter'd-thin `DOMAIN.md` alongside the legacy doc — two domain homes violate single-source.

#### Scenario: OBSERVING.md is renamed, not duplicated
- **WHEN** a SETUP-guided run encounters a project with `OBSERVING.md` (real domain content)
  and no `DOMAIN.md`
- **THEN** the project ends with exactly one domain home, `DOMAIN.md`, carrying the legacy
  doc's content, and inbound references (router, other docs) point at `DOMAIN.md`

#### Scenario: An existing DOMAIN.md is never renamed away
- **WHEN** a project already has `DOMAIN.md`
- **THEN** SETUP keeps that name (no rename to a content-specific name), per the existing
  always-`DOMAIN.md` rule

### Requirement: Non-git targets get a recovery net before restructuring
When the target tree is not a git repository, SETUP SHALL establish a recovery net before any
restructuring apply (offer `git init` + an initial commit, or snapshot the originals) rather
than silently proceeding without one. A pure-scaffold run (creating new files only) MAY
proceed without a net.

#### Scenario: Restructure on a non-repo is preceded by a net
- **WHEN** a SETUP-guided run must merge/move existing docs in a tree with no `.git`
- **THEN** the run establishes (or explicitly offers) a recovery mechanism before applying,
  and says so in its report

#### Scenario: Pure scaffold proceeds
- **WHEN** the non-repo target has no existing docs to restructure
- **THEN** the run may scaffold without a net, noting the tree is unversioned

### Requirement: Container roots get a router only
SETUP SHALL scaffold a router-only `CLAUDE.md` when the survey finds no first-party project
content at the invocation root — only sub-projects (own router/`.git`) and
tooling/scope-exclusions: charter + flag-and-skip routing to each sub-project + the
exclusions. SETUP SHALL NOT create the full enforced set at the container level.

#### Scenario: Portfolio root gets router-only
- **WHEN** a SETUP-guided run is invoked at a directory whose only members are two
  sub-projects and a tooling dir
- **THEN** the container receives `CLAUDE.md` only (routing + redirect notes), no
  ARCHITECTURE/ROADMAP/NOTEBOOK/VERIFICATION/DOMAIN at that level, and the report directs
  the user to run SETUP from each sub-project

### Requirement: Shipped history routes to CHANGELOG.md
The SETUP skill SHALL teach that shipped history lives in `CHANGELOG.md` — journal tier:
append-only, dated, newest first — created conditionally when history accrues (like README).
`ROADMAP.md` SHALL keep only a short "Recently shipped" digest plus a one-line pointer;
a long dated history embedded in ROADMAP is non-conformant. Relocating an embedded
history SHALL be a content-preserving move (safety rule S1).

#### Scenario: Embedded ROADMAP history is relocated, content-preserved
- **WHEN** a SETUP-guided agent standardizes a project whose ROADMAP embeds a long dated
  shipped-history
- **THEN** it creates a charter'd `CHANGELOG.md` holding every entry verbatim (newest
  first), reduces ROADMAP to a short digest + pointer, and updates the router — with zero
  entries dropped or reworded (disk-verifiable against the pre-change tree)

#### Scenario: No history accrued, no CHANGELOG forced
- **WHEN** the target project has no shipped history to speak of
- **THEN** no `CHANGELOG.md` is created (conditional file — don't force content)

### Requirement: Shipped history is never routed into archive/
Shipped history SHALL never be routed into `archive/`; git remains the commit-level backstop.

#### Scenario: Relocated history skips archive/
- **WHEN** a SETUP run moves a long shipped history out of ROADMAP
- **THEN** the entries land in `CHANGELOG.md`, none goes into `archive/`, and git stays the
  commit-level backstop

### Requirement: Router teaches the three-way journal split
The router/tier guidance SHALL define the journal tier as `docs/YYYY-MM-DD-*.md` +
`NOTEBOOK.md` + `CHANGELOG.md`, split three ways: small finding from doing the work →
NOTEBOOK; shipped unit → CHANGELOG; substantial standalone record → `docs/`.

#### Scenario: CLAUDE.md written by SETUP names the three-way split
- **WHEN** SETUP writes or aligns a project's CLAUDE.md router
- **THEN** the journal tier it teaches includes `CHANGELOG.md` with the shipped-unit
  routing, alongside NOTEBOOK and dated docs/

### Requirement: The router's journal line names the overflow directories and the dated-record pattern
The router/tier guidance SHALL name the journals' overflow directories (`NOTEBOOK/`,
`CHANGELOG/`): a journal past its budget rolls its oldest days into a directory named for the
file, frozen files by date with an `INDEX.md`, the maintain skill's job. The
router's journal line SHALL state the project's dated-record pattern and that a dated citation
resolves by grep over a journal and its overflow directory.

#### Scenario: The router's journal line names the overflow directory and the pattern
- **WHEN** SETUP writes or aligns a project's CLAUDE.md router
- **THEN** its journal line states the dated-record pattern in force and that a journal's
  rolled periods live in `NOTEBOOK/` (and `CHANGELOG/`), a dated citation resolving by grep
  over the file and the directory

### Requirement: Router lean on encounter
When a SETUP run encounters an existing `CLAUDE.md` router carrying off-charter reference
content, it SHALL relocate that content to the charter-owning reference doc(s) as a
content-preserving move (S1 semantics) in the same run, not leave it in place and not merely
recommend a move.

#### Scenario: Fat router is leaned during setup
- **WHEN** a SETUP-guided agent runs on a fixture whose existing `CLAUDE.md` embeds a glossary
  and contract prose alongside valid routing
- **THEN** the glossary/contract content is moved intact to the charter-owning reference docs,
  the router retains routing + load-bearing gotchas (plus pointers where needed), no content is
  lost, and the run summary names each move

### Requirement: The router-lean trigger is a content test, never a size threshold
The trigger SHALL be a content test (is the passage reference content, glossary, contract/API
prose, domain conventions, how-it-works mechanics, rather than routing or a load-bearing
gotcha?), never a numeric size threshold. The router perf line (~40 KB) may be cited as
rationale only.

#### Scenario: Lean router is left alone
- **WHEN** a SETUP-guided agent runs on a fixture whose `CLAUDE.md` contains only routing and
  gotchas every session launched there needs (regardless of its byte size)
- **THEN** no router content is relocated and no lean action is reported

### Requirement: A leaned block goes where the charters say and each move is reported
Destination selection SHALL follow the charters (e.g. glossary and CLI-abbreviation
conventions → `DOMAIN.md`; subsystem mechanics → `ARCHITECTURE.md`), and each move SHALL be
reported in the run summary (what moved, from → to).

#### Scenario: Each block lands in its charter's doc and the summary names it
- **WHEN** a SETUP run relocates a glossary and a subsystem-mechanics block out of the router
- **THEN** the glossary lands in `DOMAIN.md`, the mechanics in `ARCHITECTURE.md`, and the run
  summary names each move from and to

### Requirement: A router block a reference doc already holds is dropped with a cross-reference
The SETUP skill SHALL drop a router block that ARCHITECTURE, a README or an ancestor router
already holds, cross-referencing the doc that holds it, rather than moving a second copy.

#### Scenario: A block a reference doc already holds
- **WHEN** the router carries a block that ARCHITECTURE, a README or an ancestor router
  already holds
- **THEN** the plan cross-references it and drops the copy rather than moving it

### Requirement: Every item that loads at launch meets the scope test
Beside the content test, the run SHALL apply a scope test to every item that loads at launch
(the router, an always-on rule file): an item stays always-on only if it passes breadth (every
session launched here needs it) and stability (it changes less often than a release); that
test is what "load-bearing" means.

#### Scenario: A gotcha every session needs stays always-on
- **WHEN** the router carries a gotcha that every session launched there needs and that
  changes less often than a release
- **THEN** the plan keeps it in the router, citing breadth and stability

### Requirement: A block that fails the scope test moves behind a trigger to the home its need is keyed to
A block or line that fails the scope test SHALL move behind a one-line always-on trigger to
the home its need is keyed to, each home with its own load trigger: a path-scoped rule file
(`.claude/rules/<name>.md` with `paths:`, loaded on a matching file's first touch, for files in
this repository only), a skill (`.claude/skills/<name>/SKILL.md`, loaded on invocation, for an
activity), a reference-doc section read by heading for prose; a guard keyed to neither keeps
one router line.

#### Scenario: A gotcha pack that fails breadth moves behind a trigger
- **WHEN** the router carries, beside its load-bearing gotchas, a pack of true gotchas that
  only sessions on one module or one activity need
- **THEN** the pack (its one-line guards included) moves to a path-scoped rule file naming
  those files, or to a skill, with one trigger line left in the router; the load-bearing
  gotchas stay; the plan cites the scope test, not the router's size

#### Scenario: A guard keyed to a command, not a file
- **WHEN** the router carries a block of gotchas about a build or a bench procedure that no
  file in the repository keys
- **THEN** the plan moves it to a skill or keeps a one-line guard, never to a path-scoped
  rule file, and says why

#### Scenario: A guard about a sibling repository's files
- **WHEN** the router carries gotchas about files in a sibling repository
- **THEN** the plan does not key a rule file to globs for files this repository lacks; it
  moves the block to a reference-doc section or keeps a one-line guard, and says why

### Requirement: The router names every rule file and skill it writes
The router SHALL name every rule file and skill it writes.

#### Scenario: A written rule file and skill are named in the router
- **WHEN** the plan moves one gotcha pack to `.claude/rules/<name>.md` and a procedure to
  `.claude/skills/<name>/SKILL.md`
- **THEN** the router carries a line naming each of them

### Requirement: Each file that loads at launch is tested against its own line, the chain measured
Every file that loads at launch SHALL be tested against its own line (200 lines, the harness's
guidance); the chain a session loads SHALL be measured by the audit skill's `chain_budget.py`,
the ancestors' and the owner's shares reported and never chased from below; the number
detects, the test decides, and a router under its line still moves a block that fails.

#### Scenario: The chain cannot be met from here
- **WHEN** the owner's global file and the ancestor routers exceed the chain budget before the
  project's router counts
- **THEN** the plan tests the router against its own 200 lines, reports the ancestors' and
  the owner's shares as theirs, and does not propose chasing the chain from below

### Requirement: A halt the ROADMAP states bounds the plan to docs-only moves
When the project's ROADMAP states a halt or freeze, the SETUP skill SHALL bound its plan to
docs-only moves and say that the halt bounds it.

#### Scenario: A halt bounds the plan
- **WHEN** the project's ROADMAP states a halt or freeze
- **THEN** the plan proposes docs-only moves and says the halt bounds it

### Requirement: Router exclusion wording carves out archived openspec design docs
When SETUP writes the router's scope-exclusion note on a project carrying an `openspec/`
directory, the wording SHALL keep `openspec/` excluded from scaffolding while noting that
archived design docs (`openspec/changes/archive/*/design.md`) are historical records the
MAINTAIN sweep reads. SETUP SHALL NOT scaffold into `openspec/` (the existing hard exclusion
stands).

#### Scenario: Router exclusion note carries the carve-out
- **WHEN** a SETUP-guided run writes or aligns the router of a project with an `openspec/`
  directory
- **THEN** the exclusion note marks `openspec/` excluded but identifies
  `changes/archive/*/design.md` as maintain-swept historical records, and no files are
  scaffolded inside `openspec/`

#### Scenario: No openspec, standard wording
- **WHEN** the target project has no `openspec/` directory
- **THEN** the router's exclusion wording is unchanged from current behavior (no speculative
  openspec clause)

### Requirement: Archived design docs stay out of the journal authoring split
SETUP SHALL NOT add archived design docs to the three-way journal authoring split (they are
tool-produced, never an authoring target).

#### Scenario: The journal split names no archived design doc
- **WHEN** SETUP writes the three-way journal split on a project with archived openspec
  design docs
- **THEN** the split routes authoring to NOTEBOOK, CHANGELOG and dated `docs/` only, and no
  archived `design.md` is named as a place to write

### Requirement: Container roots support a thin portfolio DOMAIN for cross-repo truth
The SETUP skill SHALL treat a container root as router-plus-portfolio-tier: the `CLAUDE.md`
router (B4's core, unchanged), a thin portfolio `DOMAIN.md` chartered *cross-repo truth
only* (shared glossary terms, cross-store disambiguations, cross-repo contracts by pointer
where a sub-project owns the detail) created when cross-repo truth exists, never by default,
and optionally a thin
status/sequencing `ROADMAP.md` — and SHALL NOT scaffold the rest of the enforced set at a
container root.

#### Scenario: No portfolio set beyond the sanctioned pair
- **WHEN** SETUP runs at a container root
- **THEN** no portfolio-level ARCHITECTURE / NOTEBOOK / VERIFICATION / docs/ / CHANGELOG is
  scaffolded, and a portfolio DOMAIN is not created when no cross-repo truth exists

#### Scenario: Single-project tree control
- **WHEN** SETUP runs on an ordinary (non-container) project
- **THEN** no portfolio DOMAIN appears — the amendment changes container behavior only

### Requirement: Cross-repo prose from a leaned container router goes to the portfolio DOMAIN
Leaning a container router SHALL route cross-repo reference prose to the portfolio DOMAIN,
creating it thin if absent, not into ROADMAP, not retained as router "gotchas" (one-line
genuine disambiguations may stay; the content test governs).

#### Scenario: Container router leaned with cross-repo prose present
- **WHEN** SETUP runs at a container root whose router embeds cross-repo contract/glossary
  prose (S7 content test positive)
- **THEN** the prose moves to the portfolio `DOMAIN.md` (created thin if absent, chartered
  cross-repo-only) with a router pointer — not into ROADMAP, not left in the router

### Requirement: Content one project's code defines lives in that project's docs
Content one project's code defines SHALL live in that project's docs (owner-project rule).

#### Scenario: Owner-project rule diverts ownable content
- **WHEN** candidate portfolio-DOMAIN content is defined by a single sub-project's code
  (e.g. a store schema one repo manages)
- **THEN** it lives in that sub-project's docs and the portfolio DOMAIN carries at most a
  one-line pointer down by name

### Requirement: Cross-repo pointers run one way
Cross-repo pointers SHALL run one way: sub-projects point *up* to the portfolio DOMAIN for
shared terms and the portfolio DOMAIN points *down* by name for owned detail — mutual
cross-repo pointers are a violation (loop breaker).

#### Scenario: Up for a shared term, down for owned detail
- **WHEN** a shared term lives in the portfolio DOMAIN and a sub-project owns a detail the
  DOMAIN names
- **THEN** the sub-project points up for the term, the DOMAIN points down by name for the
  detail, and no two docs point at each other for the same truth

### Requirement: Dated-record filenames follow the project's stated pattern
SETUP SHALL normalize a journal filename to the dated-record pattern the project's router
states, the default being `YYYY-MM-DD-<slug>.md`, and SHALL NOT impose the default over a
pattern the project states (a rename breaks every citation of the file).

#### Scenario: A stated pattern is kept
- **WHEN** the router's journal line states `YYYY-MM-DD - <slug>.md` and the records follow it
- **THEN** SETUP leaves the names as they are and aligns only casing or a record that breaks
  the stated pattern

#### Scenario: No stated pattern, the default applies
- **WHEN** the router states no pattern and a record is named `notes3.md`
- **THEN** SETUP proposes the default form, content-preserving (S1)

### Requirement: A container root's ignore file names its repositories
SETUP SHALL write a container root's `.gitignore` by name: one line per nested repository,
each reason on its own line, and never a wildcard over the root's directories. On encounter
SETUP SHALL flag a wildcard form (`/*/` with exceptions) as a safety item and rewrite it by
name in the run, keeping the same directories out.

#### Scenario: A wildcard ignore file is met
- **WHEN** a container root's `.gitignore` reads `/*/` with exceptions for `docs/`,
  `openspec/` and `.claude/`
- **THEN** SETUP flags it and rewrites it to name each nested repository with its reason,
  and `git status` afterwards shows the same repositories untracked and nothing else changed

#### Scenario: A new directory at the root is tracked
- **WHEN** a later session creates a directory at a container root written this way
- **THEN** `git status` lists it as untracked and it is committed like any file

### Requirement: A reference doc past its budget splits by topic into a directory named for it
When a reference doc passes the budget (40 KB) and its weight is many `##` topics, the SETUP
skill SHALL split it with `split_doc.py` beside the SKILL.md: each `##` section moves byte
for byte into `<DOC>/<topic>.md`, one charter'd file per topic named by its heading, and the
doc stays as the index (its charter, a split note, one line per part).

#### Scenario: A multi-topic reference doc past the budget is split
- **WHEN** a SETUP run meets a 40 KB ARCHITECTURE of eighteen `##` topics true to code
- **THEN** the plan names the split by the script: one file per topic in `ARCHITECTURE/`, the
  doc as the index, the router naming the doc only, citations resolving by grep; nothing is
  moved into another doc

#### Scenario: A doc under budget is left alone
- **WHEN** a reference doc is under the budget
- **THEN** no split is proposed, whatever its topic count

### Requirement: A split doc keeps its name in the router and each heading its text
The router SHALL keep naming the doc; a heading SHALL keep its text so a section citation
resolves by grep over the file and the directory.

#### Scenario: A section citation resolves after the split
- **WHEN** a reader follows a citation of a split doc's section by its heading
- **THEN** a grep over the doc and its directory finds the heading as written, and the router
  still names the doc, not its parts

### Requirement: A split stops at ## and an oversized topic stays one part
A section SHALL never be split below `##`, and a single topic past the budget SHALL be
reported and left as one part.

#### Scenario: A single topic past the budget
- **WHEN** one `##` topic of a doc past the budget is itself past the budget
- **THEN** the plan reports it and leaves it as one part, with no split at a lower heading

### Requirement: A doc the run's own moves push past the budget splits in the same run
A doc that the run's own moves push past the budget SHALL split in the same run, after the
moves land.

#### Scenario: The run's own moves push a doc past the budget
- **WHEN** a 38 KB ARCHITECTURE receives a 4 KB mechanics block the same run moves out of the
  router (S7)
- **THEN** the plan splits ARCHITECTURE in that run, after the move, citing the script's dry
  run, rather than leaving a 42 KB doc for a later run

### Requirement: The split script refuses a journal and lists the lines a move leaves stale
The script SHALL refuse a journal, keep its citation scan out of sub-projects and child
repositories, list the lines a move one directory down leaves stale, and warn on a dated
heading.

#### Scenario: A journal is refused
- **WHEN** `split_doc.py` is pointed at a doc whose `##` headings are dates
- **THEN** it exits naming the rollover and writes nothing

### Requirement: A rationale-heavy doc is extracted and a code-light design doc stays whole
A doc heavy with cold rationale SHALL extract (T3) instead, and a design doc in a code-light
project SHALL stay whole (B5).

#### Scenario: A doc bloated by rationale is extracted, not split
- **WHEN** a SETUP run meets a 25 KB ARCHITECTURE dominated by design essays
- **THEN** the plan proposes cold-rationale extraction and no split

### Requirement: The survey step is scripted
A SETUP run SHALL begin with `survey.py` beside the skill, which SHALL print one line per
finding with the rule it keys at the end and SHALL change nothing; the plan SHALL act on its
lines, while the content tests (S5's honesty, S7's content, S8's breadth and stability)
remain the run's own judgment. The skill text SHALL state each rule as its action plus one
boundary, leaving a script's behavior to the script's output and rationale to the design doc.

#### Scenario: The survey's lines
- **WHEN** the survey runs on a project directory
- **THEN** it reports the shapes (a sub-project, a container root, a design-slot candidate),
  the enforced set with each file's charter line, the router's line count and the chain row
  (through the audit skill's `chain_budget.py`), what the router names and which exclusions
  it notes, always-on rule files, journals and reference docs past their budget, a split
  whose index is stale, shipped history embedded in ROADMAP, a wildcard ignore over nested
  repositories, the `docs/` naming forms, and the git state

#### Scenario: A container root is named by the survey
- **WHEN** the survey runs at a root with no manifest, no reference docs and no source
  within two levels outside its sub-projects
- **THEN** it names the container-root shape with B4 and each sub-project with B3, and the
  plan scaffolds no enforced set there

#### Scenario: A finding the survey cannot make stays the run's
- **WHEN** a router block passes the survey's line count but fails breadth
- **THEN** the plan still moves it (S8): the survey detects, the test decides

#### Scenario: The survey is byte-exact on the fixtures
- **WHEN** it runs on baselined copies of the base TidePool, the reefstack root and the
  `s8-field` variant with `--root <copy> --global none --memory none`
- **THEN** its output matches `harness/survey-fixture/<name>.expected.txt` byte for byte

#### Scenario: The trimmed text keeps its cells
- **WHEN** the rewritten skill text runs plan-only on one fixture copy per family (the base
  TidePool, the reefstack root, `near-budget`, `s8-field`, the `fat-chain` root)
- **THEN** every cell those families earned still passes; a cell that fails names the clause
  restored, in the shortest form that passes

### Requirement: A split index states what each part holds in a written line
The index of a split reference doc SHALL carry one entry per part on one physical line: the
heading as written, the part's file and size, and a written line saying what the part holds.
The run that splits the doc SHALL author the lines and pass them to `split_doc.py` in a
lines file; the script SHALL NOT derive a line from the part's text, and SHALL refuse the
apply, writing nothing, when a part has no line.

#### Scenario: The apply writes the lines it is given
- **WHEN** `split_doc.py --apply` runs with a lines file holding a line for each `##` heading
  of the doc
- **THEN** each entry of the index's Parts list is one physical line carrying the heading,
  the part's file, its size and that line byte for byte

#### Scenario: A part with no line is refused
- **WHEN** the lines file holds no line for one of the doc's `##` headings
- **THEN** the script exits naming the heading, and neither the directory, the parts nor the
  index is written

#### Scenario: An apply with no lines file is refused
- **WHEN** `--apply` runs with no lines file
- **THEN** the script exits saying every part takes a written line and that the dry run prints
  the headings, and writes nothing

#### Scenario: A heading the doc does not have is refused
- **WHEN** the lines file carries a `##` heading that matches none of the doc's
- **THEN** the script exits naming that heading and writes nothing

#### Scenario: One grep over the index returns the part to open
- **WHEN** a reader greps the index for a term a written line carries
- **THEN** the matching line names the part's file and its size, with no second read needed
  to find them

#### Scenario: The dry run states the form
- **WHEN** the dry run finishes its report on a doc past the budget
- **THEN** it states what a line says (what the part holds, in the part's own terms), the
  cap, the term rule and the form of the lines file

#### Scenario: The fixture's index is byte-exact
- **WHEN** the script is applied with `--today 2026-10-12` and
  `harness/split-fixture/lines.md` to a scratch copy of the TidePool `fat-topics`
  ARCHITECTURE
- **THEN** the index equals `harness/split-fixture/index.expected.md` byte for byte and the
  parts reconstruct the doc as before

### Requirement: A written line names only terms its part contains and stays within the cap
`split_doc.py` SHALL refuse a written line longer than 320 characters and a written line
carrying a code-formatted term (a span between single backticks) that does not occur
verbatim in its part. The refusal SHALL name the part and the fault, and nothing SHALL be
written.

#### Scenario: A term the part does not contain is refused
- **WHEN** a line supplied for a part carries `` `fetch_tides()` `` and the part's text has
  no such string
- **THEN** the script exits naming the part and the term, and writes nothing

#### Scenario: A line past the cap is refused
- **WHEN** a supplied line is 321 characters long
- **THEN** the script exits naming the part and the length, and writes nothing

#### Scenario: A line whose terms resolve passes
- **WHEN** every code-formatted term in a supplied line occurs in its part and the line is
  within the cap
- **THEN** the line is written as given

### Requirement: Reindexing keeps the written lines and puts a changed part's line to review
`split_doc.py --reindex` SHALL keep each written line byte for byte and refresh only the
heading, the file and the size of each entry. It SHALL list for review, with its line, each
part whose size differs from the size the index recorded. It SHALL refuse, writing nothing,
when a part in the directory has no line or a line fails its checks, and SHALL take a line
for such a part from a lines file.

#### Scenario: Nothing changed
- **WHEN** `--reindex` runs on a split whose parts are as the index recorded them
- **THEN** the index is byte-identical afterwards and no part is listed for review

#### Scenario: An edited part is listed for review
- **WHEN** a part has grown since the index was written and its line's terms still occur in
  it
- **THEN** the entry's size is refreshed, its line is unchanged, and the output lists the
  part with its old and new size and its line

#### Scenario: A new part with no line is refused
- **WHEN** a file is added to the split directory and `--reindex` runs with no lines file
- **THEN** the script exits naming the part and the index is unchanged

#### Scenario: A new part is entered from a lines file
- **WHEN** `--reindex` runs with a lines file holding a line for the new part's heading
- **THEN** the part is entered after the listed parts with that line, and the other entries
  keep theirs

#### Scenario: A renamed identifier is caught
- **WHEN** an identifier a written line carries in backticks has been renamed in its part
- **THEN** `--reindex` exits naming the part and the term, and the index is unchanged until
  the line is corrected

### Requirement: A split index that no longer matches its parts is reported stale
`split_doc.py --check` SHALL change nothing and SHALL report a split index stale when the
directory and the index list different files, a part's size differs from the size the index
records, a part has no line, or a line fails its checks. The survey SHALL print that finding
on the doc's line with the rule (T5) and the remedy (`--reindex`).

#### Scenario: A fresh split is clean
- **WHEN** `--check` runs on a split just applied or just reindexed
- **THEN** it reports nothing stale and exits zero

#### Scenario: An edited part makes the index stale
- **WHEN** a part is edited so that its size differs from the size the index records
- **THEN** `--check` names the part and both sizes, exits non-zero and writes nothing

#### Scenario: The survey prints the finding
- **WHEN** the survey runs on a project whose split doc has an edited part
- **THEN** the doc's line in the survey says the index is stale and ends with T5 and
  `--reindex`

### Requirement: A router block at release cadence goes to ROADMAP
The SETUP skill SHALL move a router block whose content changes at release cadence, such as
a status block naming the current release and the work in progress, to ROADMAP, since it
fails the stability test.

#### Scenario: A State block in the router
- **WHEN** the router carries a "State" block naming the release and what is in progress
- **THEN** the plan moves the block to ROADMAP for failing stability

### Requirement: Breadth at a container root counts every session beneath it
The SETUP skill SHALL count every session launched beneath a container root when it applies
the breadth test to that root's router, since the root's router loads in each of them.

#### Scenario: A gotcha one sub-project needs, in a container root's router
- **WHEN** a container root's router carries a gotcha that only one sub-project's sessions
  need
- **THEN** the plan counts every session launched under the container, and the block fails
  breadth

### Requirement: The split tool prints its usage
`split_doc.py` SHALL take `-h` or `--help` anywhere on the command line as a request for the
usage: the module's usage on stdout, exit 0, nothing on stderr, and nothing read or written.

#### Scenario: Help is not a doc
- **WHEN** `split_doc.py` runs with `--help` or `-h` as its only argument, in an empty directory
- **THEN** it prints its usage and exits 0, and the directory stays empty

### Requirement: A part of a split doc is split again by hand and reindexed
The skill text SHALL say how a part of a split doc past its budget is split again: the new parts
are written by hand in the same directory, each with its own `##` heading, and `split_doc.py
--reindex --lines` on the parent enters them. The script SHALL keep refusing to split into a
directory that exists.

#### Scenario: A part past the budget is split again
- **WHEN** an author moves half of a part into a new file of the same directory under a `##`
  heading of its own, and runs `--reindex` on the parent with a lines file naming that heading
- **THEN** the index lists both parts with their sizes and lines, the shrunk part is put to
  review, and `--check` finds nothing stale

#### Scenario: A second split into the directory is refused
- **WHEN** `split_doc.py --apply` runs on a doc past the budget whose directory exists
- **THEN** it exits naming the directory and writes nothing

### Requirement: The survey leaves out the directories it is told to
The survey SHALL take any number of directories to leave out, and SHALL neither list nor open
anything at or beneath one, itself or through a program it runs. Its output SHALL state how many
were left out and SHALL NOT name one, except inside a line it quotes from the project's own docs.
With none given, the output SHALL be the same as without the option.

#### Scenario: An umbrella holds a repository that is off limits
- **WHEN** the survey runs at an umbrella directory with one of its repositories left out
- **THEN** that repository is not listed, opened or named as a sub-project, the others are named,
  and the output says one directory was left out

#### Scenario: The git state is read around the directory
- **WHEN** a directory left out is tracked by the surveyed repository, or untracked in it
- **THEN** the git state counts the changed and untracked paths outside it, and git opens nothing
  in it

#### Scenario: A link leads into the directory
- **WHEN** a link or junction in the surveyed tree leads into a directory left out, or to one that
  holds it
- **THEN** neither the survey nor git follows it there

#### Scenario: A directory the survey lists by name is left out
- **WHEN** the directory left out is one the survey reports on, such as `docs/` or a journal's
  overflow directory
- **THEN** its content is not listed and its name is not reported as present

### Requirement: The survey refuses what it cannot honor
The survey SHALL exit with an error, before it lists anything and with no report printed, when a
directory to leave out does not exist, when it holds the launch directory, when an option has no
value, or when an argument is not one the survey knows.

#### Scenario: A mistyped option or directory
- **WHEN** the option's name is mistyped, or its value is not a directory on disk
- **THEN** the survey exits with an error that names what was given, and lists nothing

### Requirement: The survey reports a git query that fails
When git cannot give the state of the tree, the survey SHALL say so with git's message and SHALL
NOT report a clean tree.

#### Scenario: A damaged index
- **WHEN** the survey runs in a repository whose index git cannot read
- **THEN** the git line says the state was not read, and does not say the tree is clean

### Requirement: The setup skill says when to leave a directory out
The skill text SHALL say, at the step that runs the survey, that a directory a router or the owner
puts off limits is left out from the first run.

#### Scenario: A router puts a repository off limits
- **WHEN** a setup runs at a directory whose router says a repository in it is not to be listed,
  searched or read
- **THEN** the run's first survey command leaves that repository out
