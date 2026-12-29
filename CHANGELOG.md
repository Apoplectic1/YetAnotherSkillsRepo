# CHANGELOG.md: shipped history

**Charter:** the shipped-history journal: one dated entry per shipped unit, newest
first, append-only. Moved here from ROADMAP's Recently shipped on 2026-10-12 (SETUP A2;
the release-close audit of that day); ROADMAP keeps a five-line digest. A dated citation
resolves by grep over this file and, once it rolls past its budget, `CHANGELOG/` (T1).

- 2026-12-29: **The survey can be kept out of a directory, git included** (change
  `setup-survey-skips-directories`; one sentence of skill text). The gap the entry below named:
  run from an umbrella that holds a repository no session may read, `survey.py` walked it and named
  it as a sub-project.

  `survey.py --skip <dir>`, repeatable, means what it means in `scope.py`, with the same refusals.
  What the survey adds is the `git status` it runs:
  - Git opens a directory the surveyed repository tracks even when a pathspec excludes it, and it
    follows a junction. So under `--skip` the state comes from two queries that stay out: the
    tracked changes with the directory excluded, and the untracked paths with it ignored.
  - A git query that fails is now reported. A damaged index read as "clean tree".

  Without the option the output on a copy of this repository is the same byte for byte, clean and
  dirty. `--help` prints to stdout and exits 0.

  Checked: `harness/survey-fixture/check_survey.py`, new, runs the three byte-exact fixtures and
  21 cases (18 fail on the script before; the other three show the directory entered without the
  option); a version that used git's exclusion alone fails four. `check_scope.py` gains a link to a directory
  that holds the skipped one, which the deployed `scope.py` already passed. No reps: the sentence is
  the audit's, at the same step.
- 2026-12-29: **The scope step can be kept out of a directory** (change
  `audit-scope-skips-directories`; one sentence of skill text). Asked for by a consumer tree that
  holds a retired repository no session may list, search or read: `scope.py`, run from a sibling,
  walked it and named a file of it.

  `scope.py --skip <dir>`, repeatable:
  - Nothing at or beneath the directory is listed or opened, wherever it lies. Three routes led
    there, one of them reported: the sibling index; a router or a section citation naming a file
    there, which was opened; a launch from the umbrella, which walked it as a sub-project. A link
    or junction leading there is held to the same test.
  - The report counts the directories skipped and the citations into them, and does not name them.
    A citation into one is no longer listed as missing from the tree.
  - A value that is not a directory, or that holds the launch directory, is refused before anything
    is listed. So is any argument the script does not know: they were ignored, so a mistyped
    `--skip` would have walked the directory in silence. `--help` prints to stdout and exits 0.

  The audit skill's step 1 says when to pass it. `survey.py`, which walks only beneath its launch
  directory, has no such option.

  Checked: `harness/scope-fixture/check_scope.py`, new, runs the three byte-exact fixtures and 20
  cases judged by a log of what the process listed and opened (19 of them fail on the script
  before; the other shows the log sees the leak). Without the option the output on a copy of this
  repository is the same byte for byte. GREEN 2 of 2 on the sentence, from a sibling and from the
  umbrella (the change's design, D7).
- 2026-12-29: **A rollover keeps the order, the budget and the index it finds; the check asks
  for a split only while one is owed** (change `rollover-and-check-field-fixes`; three clauses of
  skill text describe the scripts, no guidance changed). Found by seven field sweeps of that day
  and by reproducing them (`docs/2026-12-29 - field-sweep-facts-reproduced.md`).

  `rollover.py`:
  - A journal of one day takes its order from what it states, in its live header and its rolled
    files' heads, or is refused until `--order` says it. Before, a newest-first one rolled its
    newest entries out and reported success. No field roll was misfiled.
  - The live file is held to the budget with its header, note and undated units, so a newest day
    splits when the file would stay past it; a file that must stay past it says why.
  - After the letter `z` come `za`, `zb` and on; a day past `z` was refused.
  - A rolled file's own head counts against the budget.

  The index: a rollover inserts the sections `INDEX.md` lacks and leaves every other byte, a
  heading or a header edited by hand included; `journal_index.py` still writes it whole. Both name
  a Markdown file they do not index.

  `sweep.py`: `--check` asks for M14's split line only while a target the hold names is past its
  size on disk; holds that wait for an answer, or whose split is made, are counted. A journal of
  one day is printed as "one day", no longer as "newest first".

  The skills: M17's clause on the newest day; the maintain procedure runs `--check` before the
  report is committed; SETUP's T5 says how a part of a split doc is split again.

  Checked: 27 rollover cases and 34 sweep cases (20 and 5 of them fail on the scripts before),
  every other script fixture unchanged. On copies of the portfolio's 38 journals at two budgets,
  no entry lost or out of order, and each difference from the script before has its decision. The
  largest field journal made whole again (2.5 MB, 837 entries) left a live file of 47.5 KB and six
  rolled files past the budget before, 39.7 KB and none now.
- 2026-11-29: **The sweep reads a split doc's parts, and the tools take `--help`** (change
  `maintain-tools-field-fixes`; one SKILL.md clause corrected, no guidance changed). Found by a consumer's maintain sweep of
  2026-11-28 on a split ROADMAP: the sources mode listed `ROADMAP/` as "7 parts" and marked none
  past the budget while two parts were 68 KB and 57 KB; now each part past the budget is listed
  under its target by path and size with the M14 hold. `--check` read `ROADMAP.md` alone and
  reported the M15 placement line missing, which sat in a part; now it reads the index and every
  part its `## Parts` list names (for M13, M14 and M15), and stops naming a listed part that is
  missing. `rollover.py`, `journal_index.py` and `split_doc.py` took `--help` as their path and
  died on a traceback, and `sweep.py` printed its usage to stderr with exit 1; all four now print
  the usage to stdout and exit 0, reading and writing nothing.

  Found while fixing those:
  - `--check`'s M14 check could not fail on a split ROADMAP: `split_doc.py`'s own split note and
    every part's header matched the split-job pattern (all six lines it counted on the
    consumer). The split's apparatus is now left out.
  - Then the report side counted every "held" in a report, four prose lines where the report's
    "Held" section said "None.". The holds are now read from the sections whose heading names
    held or M14 (none when the first line says none, else the top-level items). A report
    without one counts only a line that says held and names M14, a promotion, a graduate or a target doc.
    No report format is required.
  - The sources mode printed a "no rolled files" watermark as "not stated -> M16"; it is now
    read as `--check` reads it.
  - A split target's index was never held to the budget; it is now.
  - The maintain SKILL.md said `--check` reads back M13, M14 and M16; it now says M13 to M16.
  - The survey expected files for the base TidePool and `s8-field` carried a stale skill count
    (12; the fixture has 13 since the opsx refresh of 2026-11-25). VERIFICATION and
    `harness/README.md` now say a fixture copy keeps symlinks, which MSYS `cp -r` skips.

  `harness/sweep-fixture/check_sweep.py` runs every sweep case in one pass (26; the scripts
  before fail the 19 new ones), with a new `split-roadmap/` fixture. The portfolio regression:
  old and new `rollover.py` and `journal_index.py` write the same bytes on copies of all 30
  journals and 11 overflow directories. Standing truth: the two specs' eight ADDED
  requirements and the scripts' docstrings; VERIFICATION names the new check script and the
  symlink-keeping copy.
- 2026-11-28: **A dated heading makes a journal a heading journal** (change
  `rollover-reads-day-headings`; no skill text changed). `rollover.py` chose a journal's entry
  form by counting dated `##` headings against dated top-level bullets, so a journal that
  writes a day as a bare date heading over dated bullets (`## 2026-11-06`, then
  `- 2026-11-06, **the title** ...`) was read as a bullet journal: the bullets rolled and every
  day heading stayed live. A consumer met it on its CHANGELOG and rolled by a wrapper that
  disabled the bullet pattern. Now one dated `##` heading decides, and a bullet journal is a
  journal with none; the same count misread `##` entries beside an undated section of dated
  bullets. `journal_index.py` wrote such a bullet as `2026-11-06 , **the title**` at its day's
  own level: the comma now stays with the date and the line is indented under its day.
  `harness/rollover-fixture/check_rollover.py` gains two cases (11; the script before fails
  both). The portfolio regression: no dry run and no rolled file differs at 40/20 or 12/6, and
  27 index lines in two consumer directories change, each a comma line the defect wrote (they
  change when those directories are next indexed). On the consumer's CHANGELOG as it was
  before its roll, the new script writes the same files, byte for byte, as the wrapper did.
  Standing truth: the maintain spec's two ADDED requirements and the scripts' docstrings;
  VERIFICATION's indexer regression now allows a line the change names as written wrong.
- 2026-11-28: **The HDL journals' rollover notes state the split** (consumer adoption after
  `rollover-splits-a-day`; no skill text or script changed). Nine live headers in seven
  repositories said "its oldest whole days move" (EthernetLibrary, HlsLibrary,
  TxnContractLibrary's CHANGELOG, the Arty's two, the ATML umbrella's two, the Gpu, the
  KR260); each drops "whole" and gains the split in a sentence, one commit per repository, and
  the new `rollover.py` reads every header as a note. The Gpu's note now names
  `NOTEBOOK/INDEX.md`, without which the script refused that journal.
- 2026-11-28: **A day too large for a file splits at entry boundaries** (change
  `rollover-splits-a-day`; record `docs/2026-11-28 - rollover-splits-a-day-red-green.md`).
  `rollover.py` rolled whole days only, so a journal whose newest day alone passes the budget
  could not roll at all (TxnContractLibrary held 81 KB of one day). Whole days still stay
  together whenever they can; a day larger than the budget of more than one entry splits into
  files of its own named by the day and a letter, a newest day that large keeps its newest
  entries live (about the keep share), letters continue across runs, an entry larger than a
  file moves whole and is named, and a plain file of a day that must letter or a letter past
  `z` is refused. `harness/rollover-fixture/check_rollover.py` (9 cases; HEAD fails 5); the
  portfolio regression at 40/20 byte for byte. M17, T1 and the design doc say the split; M18
  says a thread's closing entry may be live and of the same day (found by a GREEN rep). Reps
  at Sonnet/medium on cell RO6: RED 2/2 left the file over the budget, GREEN 4 of 4 rolled it,
  the carry 3 of 4 (1 before M18's clause, 2 of 2 after), about 578k tokens.
- 2026-11-28: **`journal_index.py` indexes a day split into lettered files** (a fix, no
  skill text changed). A journal whose project rule splits one day at entry boundaries names
  the files by the day and a letter (`2026-11-15a.md`); the indexer matched `YYYY-MM-DD.md`
  alone, so it dropped every lettered file from the `INDEX.md` it wrote, against the
  requirement that the index lists every rolled entry. Found in TxnContractLibrary's setup
  run, whose index had carried those sections by hand. It now takes `YYYY-MM-DD[a-z].md`
  as well, in date order. The fixture gains a day split in two files (`2026-10-06a.md`,
  `2026-10-06b.md`): the old script indexes one file of three, the fixed one all three, the
  fixture's first section byte for byte. The portfolio regression (every HDL index
  regenerated on copies, old against new): no line changes anywhere but TxnContractLibrary's
  NOTEBOOK index, which gains its five lettered files.
- 2026-11-11: **The three HDL split indexes carry written lines** (consumer adoption after
  `split-index-written-lines`; no skill text or script changed). The ATML umbrella's
  `DOMAIN.md` (5 parts) and `ROADMAP.md` (4) and the Arty's `ARCHITECTURE.md` (7) had
  first-sentence extracts; each part's line is now written from the part's own headings and
  terms and set with `split_doc.py --reindex --lines`, which also refreshed the sizes
  (the umbrella's `ROADMAP/next-in-order.md` 46.4 KB to 67.5 KB). The cap of 320 refused
  three lines by one to three characters on the first run; `--check` passes on all three.
  No split on the machine carries an extract now.
- 2026-11-10: **The main specs pass strict validation** (change `main-specs-strict-clean`;
  record `docs/2026-11-10 - main-specs-strict-clean.md`). `openspec validate --specs --strict`
  failed four of the five main specs: 26 requirements past 500 characters and two placeholder
  Purposes. Each long requirement is cut in place to one behavior per requirement, its
  scenarios under the behavior they test (58 requirements become 115, plus two ADDED in
  setup); the eleven status notes are gone, the five rules two of them stated kept as
  requirements (three already stood as scenarios, two are the ADDED ones); provenance,
  field cases and why-clauses removed into the change's ledger; the audit and setup Purposes
  written. A clause check (`check_specs.py`) shows every old clause kept or ledgered and
  every requirement and scenario name present; reader reps at Sonnet/high, four plus two
  reruns, 454k tokens, found one misplaced rule in setup, fixed. `DOMAIN.md` states the
  convention for later work: a no-failed RED leaves a requirement with no note, its result
  in the records. Strict 1/5 to 5/5; no skill text changed.
- 2026-11-10: **The split index says what each part holds** (change
  `split-index-written-lines`; record `docs/2026-11-10 - split-index-written-lines-red-green.md`).
  `split_doc.py`'s line per part was the part's first sentence, in practice its first
  physical line, which rarely said what the part holds. The run that splits a doc now writes
  each line in a lines file the dry run prints the headings for; the apply refuses a part
  with no line, a line past 320 characters and a backticked term its part does not contain,
  and the first-sentence extract is gone. `--reindex` keeps every line, refreshes the sizes
  and lists a part whose size moved for review; a new `--check` reports an index its parts
  have outgrown, and `survey.py` and the audit skill's `scope.py` run it in place of their
  own list comparison, so an edited part now reaches the next survey or audit.
  `harness/split-fixture/check_split.py` runs the 27 script-level cases;
  `build_cells.py` builds the rep projects (cells SD6 to SD9). Reps through a Workflow at
  Sonnet/high, nine, 632k tokens: authoring 2/2 (each tripped the term check once and fixed
  it), reviewing and auditing pass, no skill text changed; reading by first pick 6/8 and 7/8
  against 6/8 on the fixture and a 7/8 tie on this repository's design doc, every miss of
  the written indexes on a question with a second defensible part. The design doc's
  fourteen lines are written; the three HDL split indexes are queued in ROADMAP. Decided by
  what lets an agent find a fact fastest: the bullet entry kept (one grep returns file and
  size), no content hash, no written line for a rolled journal's `INDEX.md`.
- 2026-10-12: **`split_doc.py` keeps a CRLF doc's headings clean** (no change: a script fix
  found by the EP7314600 adjudication, `docs/2026-10-12 - ep7314600-field-run.md`). The
  heading pattern captured each heading with the CRLF working copy's carriage return and
  wrote it into every part's title line and note and the index's Parts list, so git took
  the split's files as binary. The heading is now captured without it, and the apply and
  the reindex assert that nothing they write mixes line endings when the doc did not.
  `harness/split-fixture/eol_check.py` is the CRLF check (`VERIFICATION.md`); the entry
  below claimed a CRLF verification that read a file-type tool's "CRLF line terminators",
  which it prints when any CRLF is present, and missed this. The LF fixture checks are
  byte-exact as before.
- 2026-10-12: **Field fixes from the EP7314600 run: the scripts, not the text** (no change;
  record `docs/2026-10-12 - ep7314600-field-run.md`). Three plan-only reps on a sensitive
  repository (nothing of it leaves the machine; its findings stay in its tree) and the
  applies there: VERIFICATION split by topic, the router 168 lines to 146 with two rule
  files, the audit's 25 flags persisted for adjudication. The reps and the applies found
  the scripts' defects, fixed the same evening: `scope.py` states a convention once (three
  or more paths written relative to one base) and names the base for fewer, indexes
  `.claude/` so a rule file resolves, reads a spec named by its directory, skips a split's
  template citations and a drive path, and looks beside a repository with no ancestor
  router; `sweep.py` finds reports under `NOTEBOOK/maintain/`, reads the last watermark
  line, and lists router-named documents outside the set as targets without a budget
  rule; `survey.py` reads a date anywhere in a heading, prints B1's archive marker, counts
  a digest's inline dates, and says what to do when `docs/` would be empty;
  `split_doc.py` keeps a CRLF doc's endings and finds the prose citation form. Twelve
  fixture outputs regenerated and byte-exact on fresh copies
  (`harness/{survey,scope,sweep}-fixture/`); the split checks re-run on LF and CRLF copies.
- 2026-10-12: **`split_doc.py` numbers a stale line as the part's line** (no change: a
  script fix from the HDL field run, `docs/2026-10-12 - hdl-leans.md`). The dry run's
  stale-line numbers omitted the six-line preamble each part opens with, so an operator
  editing by line number hit the wrong lines; the numbers now count the preamble and the
  listing says they are the parts' lines; `harness/split-fixture/dryrun.expected.txt`
  regenerated. The field run itself (HlsLibrary and the ATML umbrella leaned with the
  trimmed SETUP, nothing restored) is consumer work, recorded, not shipped.
- 2026-10-12: **Tools over prose, MAINTAIN: `sweep.py`, and the text to its actions**
  (change: `maintain-tools-first`; the last of the three trims). Before the run the sweep
  script prints the live journals against their budget, the rolled files newer than the last
  report's watermark, the dated records, the archived designs, the targets with their sizes
  (past the budget: a hold; past half of it: the M9 content test), a portfolio DOMAIN or its
  absence, the last report and the slices; after the run, `--check` reads the report back
  and names each required line it lacks (M16's three, the ROADMAP lines M13, M14 and M15
  require). The rules became their actions plus one boundary: 10.7 KB, 151 lines to 8.7 KB,
  130 lines. The gate: five plan-only reps (the base TidePool, `fat-arch`, `big-journal`,
  the reefstack from ReefDash with and without a portfolio DOMAIN), 446k tokens; every cell
  held, nothing restored. The reps found the check counting "held: none" as a hold; fixed,
  a third crafted fixture added. Byte-exact on three fixture copies and three crafted
  reports (`harness/sweep-fixture/`). The family: 29.3 KB of skill text from 38.7 this
  morning. Record: `docs/2026-10-12 - maintain-tools-first-regression.md`.
- 2026-10-12: **Tools over prose, AUDIT: `scope.py`, and the text to its actions** (change:
  `audit-tools-first`). The scope script prints what is in and out with its rule (the
  router's names, the canonical set, a split index's parts, a router-named doc under
  `docs/`, a router-named spec, a router-named leaf in an excluded tree; the journal,
  archives, excluded trees, unnamed specs and sub-projects out), the ancestor routers, the
  cold docs the reference tier cites, the structural counts (R25, a stale split index), the
  chain row with its largest items, and the seed of the cross-reference pass (every path and
  section citation that does not resolve, a rename-orphan named with where its basename
  lives, a sibling's file named as the ancestor's); `--lens release` lists R29's lines. The
  rules became their actions plus one boundary: 13.4 KB, 182 lines to 10.2 KB, 149 lines.
  The gate: five report-only reps, one per family (the base TidePool, `audit-scope` from
  PulseMonitor, the `fat-chain` root and ReefDash beneath it, `release-lens`); every cell
  held but one: the release-lens rep did not name the mode, because the trim had cut R29's
  mapping sentence ("asks for one round or a cheap run and the run names which fits");
  restored whole and re-run, it named `release-close`. The PulseMonitor rep caught the
  script misreading a spaced dated name; fixed. Byte-exact on three fixture copies
  (`harness/scope-fixture/`). MAINTAIN follows. Record:
  `docs/2026-10-12 - audit-tools-first-regression.md`.
- 2026-10-12: **Tools over prose, SETUP: `survey.py`, and the text to its actions** (change:
  `setup-tools-first`; the owner's direction after the day's eight changes: remove the
  bloat, favor tools over prose). The survey prints one line per finding with the rule it
  keys (the shapes, the set and its charters, the router's names, exclusions and chain row,
  journals and reference docs past budget, a stale split index, embedded history, the
  ignore file over nested repositories, the `docs/` naming forms, the git state) and
  changes nothing; the rules became their actions plus one boundary, a script's behavior
  left to the script, rationale to the design doc: 14.6 KB, 188 lines to 10.4 KB, 143 lines.
  The gate is a regression GREEN, not a RED: five plan-only reps, one per fixture family
  (the base TidePool, the reefstack root, `near-budget`, `s8-field`, the `fat-chain` root);
  every cell that fired held, NB2 not exercised (the rep merged the block by fact and stayed
  under budget). The survey's output is byte-exact on three baselined fixture copies
  (`harness/survey-fixture/`). AUDIT and MAINTAIN follow (ROADMAP). Record:
  `docs/2026-10-12 - setup-tools-first-regression.md`.
- 2026-10-12: **S8 field fixes: the budget per file, the homes' load triggers, B1's skill**
  (change: `s8-field-fixes`; from the HDL pilot's findings 1 to 4, 6 and 7). Every file that
  loads at launch has 200 lines, the harness's own guidance; the chain's 5 percent is met
  when every level meets its own, the ancestors' and the owner's shares reported, never
  chased from below. A rule file loads on a matching file's first touch (files in this
  repository and nothing else), a skill on invocation (an activity), a section on a read; a
  guard keyed to neither keeps one router line; B1 lets S8 write the skill; the router names
  what S8 writes; stability reads "changes less often than a release". AUDIT R30's row
  carries each file against its own line; `chain_budget.py` lists the files over it;
  `split_doc.py --reindex` refreshes a split index after a part is edited. RED 3/3, 3/3 and
  1/2 on the TidePool `s8-field` variant and the reefstack `fat-chain` root; GREEN 2/2. Five
  clauses no-failure and status-noted (the duplicate rule, a status block to ROADMAP, the
  halt bound, breadth beneath a container root, a held promotion under a halt: the halt's
  terms decide); B4 for an umbrella with first-party content and the other-docs row wait
  for a cell. Record: `docs/2026-10-12 - s8-field-fixes-red-green.md`.
- 2026-10-12: **`split_doc.py` field fixes: a journal refused, the scan kept inside the unit,
  stale lines listed, dated headings warned** (change: `split-doc-field-fixes`; from the HDL
  pilot's findings 5 and 8). The script refuses a doc whose `##` headings are dates (a journal
  rolls, T1), keeps its citation scan out of sub-projects and child repositories, lists per part
  the lines a move one directory down leaves stale (relative paths, "this file"), warns on a
  dated heading, prints UTF-8. T5 names the operator's steps around them. The same-run split
  and the single-part case were RED 2/2 no failure on the new `near-budget` variant and are
  status-noted. Record: `docs/2026-10-12 - split-doc-field-fixes-red-green.md`.
- 2026-10-12: **A reference doc past its budget splits by topic: SETUP T5, `split_doc.py`**
  (change: `reference-doc-split`; the Open item "The split job's owner"). The overflow rule's
  other half: each `##` section moves byte for byte into a directory named for the doc, one
  charter'd file per topic named by its heading; the doc stays as the index (charter, split
  note, one line per part); the router keeps naming the doc; a heading keeps its text so a
  section citation resolves by grep over the file and the directory, the dry run listing
  every citation to check. Never below `##`; rationale bloat extracts (T3); a design doc in a
  code-light project stays whole (B5). MAINTAIN's M9 and M14 name the shape and the landing
  part; AUDIT's R12 reaches the parts through the index. RED 2/2 kept a 40 KB doc whole ("no
  rule"), the MAINTAIN hold shapeless; GREEN 4/4 through a Workflow at Sonnet/high. Derived
  on the Arty's 70 KB ARCHITECTURE (dry run, scratch apply byte-exact); its apply queued
  above. Record: `docs/2026-10-12 - reference-doc-split-red-green.md`.
- 2026-10-12: **Always-on is a scope, not a size: SETUP S8, AUDIT R30, `chain_budget.py`**
  (change: `always-on-budget`; the Open item of 2026-09-26). An item loads at launch only if
  it passes breadth (every session launched there needs it) and stability (it changes less
  often than the audit cadence); that test is what "load-bearing" means. A failing block goes
  behind a one-line trigger to the home its need is keyed to: a path-scoped rule file
  (`.claude/rules/<name>.md` with `paths:`, verified against the harness docs), a skill, or a
  reference-doc section read by heading. `chain_budget.py` beside the audit skill measures
  the chain a session loads (the owner's global file, every ancestor, the router, always-on
  rules, the memory index) against 5 percent of the window, marks files over the harness's
  200-line guidance, subtotals the project's part; AUDIT's coverage note carries the row, an
  ancestor is reported never flagged below it; R26's carve-out holds on the content axis
  only. RED 6/6 (TidePool `fat-gotchas`, reefstack `fat-chain`): an invented criterion, an
  invisible ancestor, a shielded pack. GREEN 6/6 through a Workflow at Sonnet/high, half the
  cost of RED. The HDL pilot queued above. Record:
  `docs/2026-10-12 - always-on-budget-red-green.md`.
- 2026-10-12: **AUDIT scoped modes: `release-close` and `small-set`, R29** (change:
  `audit-scoped-modes`; the Open items "Release-close currency lens" and "AUDIT
  scaled-coverage mode", the owner's call to ship them as one rule). The user invokes a mode,
  by name or by asking for one round or a cheap run; the run names which fits and says so.
  `release-close`: one lens over the reference tier for the phrases a release leaves behind,
  plus the cross-reference pass. `small-set`: one per-section round plus the cross-reference
  pass. One round at the R22 tier, no loop, no model switch; the coverage note names the mode
  and what a full run would have added. RED 4/4: the unconditional text left "one round" with
  no sanctioned path, every rep improvising the disclosure; GREEN 4/4 on the new TidePool
  `release-lens` variant (RL 6/6, controls held) and the plain fixture. DOMAIN § When to
  reach names the release-close mode as the shift-left for currency. Record:
  `docs/2026-10-12 - audit-scoped-modes-red-green.md`.
- 2026-10-12: **AUDIT scope from the routers: `spec-change` shipped, two halves status-noted**
  (change: `audit-scope-from-routers`; the Open items "Ancestor-router conventions" and
  "Scope precedence; router-named specs", whose sub-bullet (c) journal-rollover had already
  shipped). A router-named spec is currency-audited and never edited, its stale claim the
  third report-only action `spec-change` naming the correcting change (R4, R13, the schema;
  RED 2/2 failed as `flag-code-bug`, GREEN 2/2). The router setting the tier over R14's
  `docs/` exclusion, and ancestor routers as convention sources (cited and uncited), no-failed
  6/6 single-agent reps on the new reefstack `audit-scope` variant: spec requirements with
  status notes, the candidate text held in the design record (the owner's call: status notes
  only). Record: `docs/2026-10-12 - audit-scope-red-green.md`.
- 2026-10-12: **the rolled-journal index lists bold-lead entries under a bare date heading**
  (change: `rolled-index-titled-entries`; from EP7314600's maintain sweep, whose
  `NOTEBOOK/INDEX.md` named none of its about 30 entries; the owner chose this over a
  hand-written summary line per rolled file, and combining both stays open if the titles
  alone read poorly). `journal_index.py`: under a bare date heading, each top-level bullet
  opening with a bold run is an entry titled by that run, indented under its day; under a
  titled heading such a bullet stays body (the HDL notebooks' `- **What:**`). Script-level
  RED/GREEN on `harness/journal-index-fixture/`; the six HDL indexes regenerate with no
  entry line changed, Arty's `CHANGELOG/` gaining 33. M17, T1 and the design doc say it.
  Record: NOTEBOOK 2026-10-12.
- 2026-09-26 — **journal rollover shipped: MAINTAIN M17 to M19 + SETUP B2/B6/T1/T4** (change:
  `journal-rollover`; piloted on seven HDL journals the same day, then RED/GREEN on the new
  `big-journal` TidePool variant). A journal past 40 KB rolls its oldest whole days into a
  directory named for the file, one frozen file per period by first date, `INDEX.md`,
  entries byte for byte, open threads carried first, a watermark for the next sweep; the
  scripts ship with the maintain skill. A container root's ignore file names its
  repositories (a wildcard dropped the directory silently); dated-record names follow the
  project's stated pattern. AUDIT and whats-next halves no-failed, status-noted. Record:
  `docs/2026-09-26 - journal-rollover-red-green.md`.
- 2026-07-26 — **maintain right-sizing shipped: MAINTAIN M16** (change:
  `maintain-right-sizing`): the dated report now ends with a REQUIRED accounting slot —
  prune/archive candidates (or explicit "none found") + one-line net reference-tier delta,
  making the add:remove ratchet visible per run. Two proposed halves no-failed and shipped
  no text (description rewording; forced prune pass) — status-noted in the spec. Record:
  `docs/2026-07-26-right-sizing-red-green.md`.
- 2026-07-26 — **B4 portfolio DOMAIN shipped: SETUP B4′ + MAINTAIN M15** (change:
  `b4-portfolio-domain`; probe → user Option A → RED/GREEN on the new ReefStack container
  fixture). Container root = router + optional thin portfolio DOMAIN (cross-repo truth
  only) + optional thin status ROADMAP; owner rule; one-way pointers; M15
  portfolio-graduate targeting with flag-and-ask on M13 rails. Records:
  `docs/2026-07-26-b4-portfolio-probe.md`, `docs/2026-07-26-b4-red-green.md`.
- 2026-07-26 — **batch 2 shipped: AUDIT R28 + MAINTAIN M9′/M14** (changes:
  `derivability-discriminator`, `m9-hold-on-bloat`). R28: stale derivable rationale-free
  values get deletion-led fix proposals (stop re-caching greps). M9 hardened (apply-time
  content test; stuff-then-ask is the violation) + M14 hold procedure (report + one
  ROADMAP split-job line; promotions land post-split). RED/GREEN on TidePool DV/FA cells +
  generated fat-ARCH variant; record: `docs/2026-07-26-batch2-red-green.md`.
- 2026-07-26 — **code-bug persistence shipped: AUDIT R27 + MAINTAIN M12/M13** (change:
  `code-bug-persistence`; field RED from a MAINTAIN-on-TSM run). Report-only flags now
  persist to the target project's tiers before a run ends (dated `<skill>-report.md` +
  deduplicated ROADMAP open-lines; deferred → pointer line); MAINTAIN gains the in-schema
  `flag-code-bug` channel (code is the suspect; archived-design values and corroborated
  history are never contracts). RED/GREEN on TidePool + CB1–CB4 plants, two GREEN-round
  refactors, final wording micro-tested 2/2. Record:
  `docs/2026-07-26-code-bug-persistence-red-green.md`.
- 2026-07-26 — **openspec-archive awareness shipped: MAINTAIN M11 + AUDIT R14/R15 + SETUP B1**
  (change: `openspec-archive-awareness`). Archived `openspec/changes/archive/*/design.md` is
  now a first-class MAINTAIN source (graduate disposition pinned `cross-ref`-only; archive
  never edited; router's generic exclusion overridden), AUDIT never currency-audits the
  openspec archive and R15 suppresses tier-violations on cited archived design docs
  (consistency check only), SETUP's router exclusion wording carves the archive out. RED/GREEN
  on the TidePool fixture extended with planted archives (catalog O1–O4); RED failure mode =
  non-deterministic hedged sourcing + unpinned disposition, GREEN clean. Record in the design
  doc; supersedes half of the 2026-07-17 "no openspec integration" decision (in-flight/specs
  exclusions stand).
- 2026-07-17 — **fat-router-lean shipped: SETUP S7 + AUDIT R26** (change: `fat-router-lean`).
  Router lean on encounter (content test, perform via S1 move, B2 carve-out) + router
  placement-audited (one structural flag per block, currency orthogonal). RED reproduced only
  at scale (real 24 KB TP router, 2/2; small synthetic 0/3) — mechanism: B2 misread as
  forbidding the trim. GREEN 4/4 disk-verified. Fixture catalog: `harness/catalog-fat-router.md`.
- 2026-07-13 — **hybrid-rulebook family shipped + CHANGELOG convention** (change:
  `apply-hybrid-rewrite`): all four SKILL.md replaced with the RED/GREEN-validated hybrid
  candidates (rule IDs, −21% words, portable GitHub-URL footers); SETUP A2′ + AUDIT
  R25/R14/R21 encode shipped-history→`CHANGELOG.md`; deployed + pushed. Validation:
  `docs/2026-07-13-round3-red-green-results.md`. TidePool fixture promoted to `harness/`.
- 2026-07-11 — **README Agent-Skills portability shipped** (change:
  `openspec/changes/archive/2026-07-11-readme-portability/design.md`): README reframed as
  standard Agent Skills (agentskills.io), plus a "Beyond Claude Code" usage-notes section —
  marquee adopters, worker-model/fan-out degradation caveats, CLAUDE.md-vs-AGENTS.md
  adaptation note. *(Digest line added by the 2026-07-26 MAINTAIN sweep — the ship predates it.)*
- 2026-07-10 — **GitHub mirror renamed** `docs-architecture` → `YetAnotherSkillsRepo`
  (redirects live); README reframed as skills home (flagship: docs-architecture family);
  `github-distribution` spec Purpose filled + URL updated; RELEASING's stale "No remote
  yet" replaced with the mirror section (missed at publication).
- 2026-07-10 — **published to GitHub** (`github.com/Apoplectic1/docs-architecture`, MIT):
  fresh public README (OpenSpec-style Why / Updating / Usage Notes backbone), LICENSE,
  `origin` wired, `main` pushed — `dev` stays local (change: `publish-to-github`).
- 2026-07-10 — **AUDIT worker-death hardening** (field RED from TSM's live audit run — a
  section worker died on an API 5xx and vanished silently; synthetic RED→GREEN on a
  non-derived fixture, GREEN 2/2): fan-out step 1 gains retry-a-dead-worker-once, step 3 a
  coverage note naming lost spans + their fallback coverage. On `dev`; deploys with the next
  `main` merge.
- 2026-07-10 — **first self-audit** (4 rounds, 3 models, 36 findings; lessons in NOTEBOOK):
  design-doc running-commentary staleness fixed (SETUP-spec survey stamped as a 2026-06-28
  derivation snapshot), `README.md` dissolved into `DOMAIN.md`/`ARCHITECTURE.md` (the
  publish-to-GitHub candidate retired with it — a public README would be rewritten fresh at
  publish time), `deploy.sh` now marker-stamps deployed skills and prunes family-stale
  dirs, VERIFICATION gains the downstream-state method rule.
- 2026-07-07 — review round 2, behavioral batch (RED→GREEN, archived): SETUP gains the
  non-git recovery net + container-root router-only rules (both GREEN 2/2); legacy-domain
  rename, scoped audit-first, and AUDIT right-sizing all passed RED (no-failure gate —
  status-noted in specs, no text). Deployed.
- 2026-07-07 — family review round 2, mechanical half: MAINTAIN SDO description, README tier
  line gains VERIFICATION, whats-next `flag-code-bug` term, design-doc reconciliations,
  benchmark catalog addendum (C19/C20/C21).
- 2026-07-07 — doc set scaffolded by SETUP's first run here (dogfooding); domain doc always
  named `DOMAIN.md` (dropped the elicited-name model).
- 2026-07-06/07 — `fix-skill-review-findings` batch (openspec change, archived): review
  fixes across SETUP / AUDIT / whats-next specs.
- 2026-06-28/29 — all four skills built + deployed; AUDIT worker-model benchmark
  (`docs/2026-06-29-audit-model-benchmark.md`).
