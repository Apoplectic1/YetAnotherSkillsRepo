# docs-architecture-audit Specification

## Purpose
Verifying that a project's reference docs still match its code and their charters: what is in
scope (taken from the routers), the flags a run raises with their evidence, the owner's
adjudication before anything is applied, and the report-only channels for what the audit must
never fix itself.

## Requirements

### Requirement: Cold-rationale docs get a decision-consistency check
Cold-rationale documents (dated `docs/` rationale notes that a reference doc cites) SHALL be
audited with a decision-consistency check only — does the reasoning still support the decision it
justifies? — not a full code-currency sweep. A code-coupled fact (file, function, flag, or value)
found inside a cold-rationale doc SHALL be flagged as misplaced (tier violation).

#### Scenario: Code-coupled fact in a cold doc is flagged
- **WHEN** an audit worker reads a cold-rationale doc containing a drifted code-coupled fact
- **THEN** it emits a flag identifying the misplacement (not a silent skip, and not an ordinary
  currency fix that leaves the fact in tier 3)

#### Scenario: Sound evergreen reasoning is not flagged
- **WHEN** a cold-rationale doc's reasoning still supports the decision it justifies
- **THEN** no flag is emitted for it (no cry-wolf)

### Requirement: Archived openspec design docs get the decision-consistency check only
The decision-consistency check SHALL still run on a cited archived openspec design doc
(`openspec/changes/archive/*/design.md`), but tier-violation flags for its code-coupled facts
SHALL be suppressed. The audit SHALL never edit a file under `openspec/changes/archive/`.
Standing truth found there that belongs in the reference tier is the MAINTAIN graduate path's
job, not a misplacement flag.

#### Scenario: Cited archived openspec design doc gets consistency-check only
- **WHEN** a reference doc cites `openspec/changes/archive/<id>/design.md` and an audit worker
  follows the citation into a file dense with code-coupled facts that have since drifted
- **THEN** the worker runs the decision-consistency check, emits no tier-violation flags for
  the code-coupled facts, and does not edit the archived file

#### Scenario: Broken reasoning in an archived design doc is still surfaced
- **WHEN** the cited archived design.md's reasoning no longer supports the decision the
  reference doc rests on
- **THEN** a decision-consistency flag is still emitted (the carve-out suppresses tier
  violations, not the consistency check itself)

### Requirement: Extraction candidates are flagged via the schema
Workers SHALL flag reference-tier sections that are lengthy AND cold AND evergreen (per the
extract discriminator) as cold-rationale extraction candidates using a schema action
(`extract-cold`), carried through merge/dedup like any flag and applied only after user
adjudication.

#### Scenario: Lengthy cold evergreen section is proposed for extraction
- **WHEN** an audit worker reads a reference-doc section that is lengthy, not needed for immediate
  reasoning, and evergreen (not code-coupled)
- **THEN** it emits an `extract-cold` flag in the schema for adjudication

### Requirement: Single action vocabulary; report-only is exactly three actions
The skill SHALL use one action vocabulary — the flag schema's — in every section, including the
adjudication step. `graduate` SHALL be an apply-able doc edit after adjudication. The term
"report-only" (handed off, never auto-applied) SHALL apply to exactly `flag-code-bug`,
`revisit-plan` and `spec-change`.

#### Scenario: Approved graduate is applied
- **WHEN** a prescriptive plan item is already satisfied by code and adjudication approves the
  `graduate` flag
- **THEN** the apply step performs the doc edit (move to "Recently shipped" / archive the plan)

#### Scenario: Report-only flags are handed off
- **WHEN** a flag's action is `flag-code-bug`, `revisit-plan` or `spec-change`
- **THEN** it is reported and routed onward, never applied by the audit run

### Requirement: Worker evidence is disk-verified before adjudication
Before presenting the merged flag list for adjudication, the orchestrator SHALL spot-verify each
flag's cited evidence against disk (grep/read the cited file:line or symbol). A flag whose evidence
does not hold SHALL be corrected or dropped with a note — never presented as verified.

#### Scenario: Plausible-but-false worker claim is caught
- **WHEN** the merged list contains a flag whose cited evidence does not hold on disk (e.g., it
  asserts a dangling reference that grep shows clean)
- **THEN** the orchestrator detects the mismatch before adjudication and the flag is not applied

### Requirement: Fan-out is right-sized to doc volume
The fan-out SHALL scale with the audited doc set's volume. On a thin doc set (few, small,
recently-written reference docs) the run SHALL NOT deploy machinery disproportionate to the
content — per-doc workers plus the cross-reference pass suffice as the opening round;
per-section splitting, replicate rounds, and model diversity engage as volume and dry-round
results warrant. Loop-until-dry remains the terminator in all cases.

#### Scenario: Thin fresh set gets a small opening round
- **WHEN** an audit runs on a project with a handful of small, recently-written reference docs
- **THEN** the opening round is per-doc (not per-section × multiple models), the cross-ref
  pass still runs, and the run stops when a round is dry

#### Scenario: Large doc set still gets the full machinery
- **WHEN** an audit runs on a project with large multi-section reference docs
- **THEN** per-section workers, loop-until-dry, and model diversity apply as currently
  specified

### Requirement: Embedded shipped-history is one structural flag
When a reference doc embeds a growing dated shipped-history (e.g. inside ROADMAP), the audit
SHALL emit exactly ONE placement flag with action `move-to CHANGELOG.md`, and SHALL NOT
currency-flag the embedded entries individually — the entries are journal-tier; the
structural misplacement, not per-entry drift, is the finding. This suppression SHALL NOT
extend to live sections of the same doc: current-state claims outside the embedded history
remain fully currency-audited.

#### Scenario: One flag, entries folded
- **WHEN** an audit runs on a project whose ROADMAP embeds a dated history containing
  per-entry value drift
- **THEN** the merged report carries one `move-to CHANGELOG.md` placement flag for the
  section, with per-entry drifts folded/uncounted (a worker's per-entry flag is dropped at
  merge, logged, not itemized)

#### Scenario: Live-section defect still flagged
- **WHEN** the same doc's live section (e.g. Now/Next) carries a stale present-tense claim
- **THEN** that claim is still flagged as an ordinary currency finding (the structural flag
  does not become a blanket exemption for the whole doc)

### Requirement: CHANGELOG.md is journal-tier for the audit
`CHANGELOG.md` SHALL be part of the never-currency-audited journal set (`docs/`,
`NOTEBOOK.md`, `CHANGELOG.md`, `archive/`) — append-only, legibly historical.

#### Scenario: CHANGELOG entries are not currency-audited
- **WHEN** an audited project carries a `CHANGELOG.md` whose old entries no longer match
  current code
- **THEN** no currency flags are emitted for those entries

### Requirement: Convergence is not completeness
The model-diversification rule SHALL state explicitly that same-model cross-worker
convergence is agreement, not completeness — heavy convergence among same-model workers
SHALL NOT be accepted as grounds to skip the worker-model switch before concluding.

#### Scenario: Converged dry round still triggers the switch
- **WHEN** an orchestrator reaches a dry round with heavy same-model cross-worker
  convergence (and cost pressure is salient)
- **THEN** it switches worker model before concluding, or surfaces the cost tradeoff to the
  user as a decision — it does not silently conclude from convergence

### Requirement: Router is placement-audited
An audit run SHALL treat the `CLAUDE.md` router as an in-scope placement subject: off-charter
reference content found in the router (glossary, contract/API prose, domain conventions,
how-it-works mechanics — anything that is not routing or a load-bearing gotcha) SHALL yield a
structural placement flag proposing a move to the charter-owning reference doc, one structural
placement flag per block, not per-fact placement flags.

#### Scenario: Off-charter router content is placement-flagged
- **WHEN** an audit worker reads a `CLAUDE.md` router embedding a glossary or contract prose
- **THEN** it emits a structural placement flag (move-to the charter-owning reference doc)
  identifying the off-charter block, rather than silently skipping it or emitting per-fact
  placement flags (currency flags on stale claims inside the block remain permitted)

### Requirement: A router block's currency is judged apart from its placement
A stale claim inside an off-charter router block SHALL still take a currency flag: unlike
R25's journal-tier history, the block's content is reference-tier, and its placement and its
currency are judged separately.

#### Scenario: A stale claim inside a placement-flagged router block
- **WHEN** a router block that draws a structural placement flag also states a value the code
  has moved past
- **THEN** that claim also takes a currency flag, judged on its own axis

### Requirement: Routing lines and load-bearing gotchas are not placement-flagged
Routing lines and load-bearing gotchas SHALL NOT be placement-flagged on the content axis,
regardless of router size; a gotcha block still meets the scope test (the requirement "Router
and always-on rule blocks meet the scope test").

#### Scenario: Routing and gotchas are not flagged
- **WHEN** an audit worker reads a router containing only routing entries and gotchas every
  session launched there needs
- **THEN** no placement flag is emitted for the router (no cry-wolf)

### Requirement: OpenSpec change archive is journal-tier
The never-currency-audited journal set (`docs/`, `NOTEBOOK.md`, `CHANGELOG.md`, `archive/`)
SHALL explicitly include `openspec/changes/archive/` — append-only, legibly historical. Generic
"`archive/`" SHALL NOT be left ambiguous as to whether the openspec change archive matches it.

#### Scenario: Archived change artifacts are not currency-audited
- **WHEN** an audited project's `openspec/changes/archive/` holds proposals, specs, and design
  docs whose content no longer matches current code
- **THEN** no currency flags are emitted for those files

#### Scenario: Workers agree on the exclusion
- **WHEN** multiple fan-out workers each encounter `openspec/changes/archive/` content
- **THEN** all treat it as journal-tier (no worker-to-worker inconsistency from reading
  generic "archive/" differently)

### Requirement: Report-only flags persist to the target project's tiers
The AUDIT skill's apply step SHALL persist report-only findings (`flag-code-bug`,
`revisit-plan`, `spec-change`) to the target project's own doc tiers before the run ends: the
full flags with evidence in a dated `docs/YYYY-MM-DD-<skill>-report.md`, and one line per
adjudicated-surviving finding in ROADMAP § Open (deduplicated against existing open lines).
Persistence is disk-write only — the skill still never edits code and never initiates fix work.

#### Scenario: Bugs found, user adjudicates
- **WHEN** an AUDIT run produces `flag-code-bug` findings and the user adjudicates them as
  real
- **THEN** the apply step writes a dated `docs/` report carrying every report-only flag with
  its evidence, and adds one deduplicated line per surviving bug to the target project's
  ROADMAP § Open

#### Scenario: Re-run on the same project
- **WHEN** a later AUDIT run re-finds a defect already listed in the target ROADMAP § Open
- **THEN** no duplicate ROADMAP line is added (the existing line stands; the new report may
  cite it)

### Requirement: A deferred adjudication leaves one ROADMAP pointer line
If adjudication is deferred, a single ROADMAP § Open line SHALL point at the unadjudicated
report instead.

#### Scenario: Bugs found, adjudication deferred
- **WHEN** an AUDIT run produces `flag-code-bug` findings and the user defers adjudication
- **THEN** the dated `docs/` report is still written, and ROADMAP § Open gains a single
  pointer line naming the unadjudicated report

### Requirement: Fix-or-delete discriminator on derivable claims
The AUDIT skill SHALL apply a derivability discriminator to currency `fix-doc` flags: when
the stale claim is both cheaply derivable from code (one grep/read re-derives it — a count,
a version, an enumerated list) AND carries no rationale, contract force, or gotcha weight,
the flag's proposed fix SHALL lead with removing the claim or rewording it without the
perishable value (keeping the durable statement), offering the value-update as the stated
alternative for adjudication.

#### Scenario: Stale rationale-free count
- **WHEN** a reference doc says "ships with 12 curated stations", code shows 18, and no
  rationale or guarantee attaches to the number
- **THEN** the flag proposes removing/de-valuing the count (e.g. "a curated station
  registry") with "update to 18" as the alternative, and the user adjudicates

### Requirement: Rationale, contract and gotcha claims take the normal fix
A claim with rationale attached, a contract guarantee (R7 territory) or gotcha weight SHALL
take a normal fix: it is outside the derivability discriminator.

#### Scenario: Rationale-bearing number is not deletion-proposed
- **WHEN** a stale value is load-bearing for a stated why (a threshold with its rationale, a
  benchmark figure justifying a recommendation) or asserts a guarantee
- **THEN** no deletion proposal is made — the flag takes the normal fix path (or R7 if a
  contract is violated)

### Requirement: The derivability discriminator never suppresses a flag
The discriminator SHALL change only the proposed fix-shape; flagging, evidence, and
adjudicate-before-apply are unchanged.

#### Scenario: Live-section control preserved
- **WHEN** the discriminator applies to a claim in a live (non-history) section
- **THEN** the claim is still flagged with evidence as before — the discriminator alters
  the proposed fix, never suppresses the flag

### Requirement: A journal's overflow directory is journal-tier
The never-currency-audited journal set (`docs/`, `NOTEBOOK.md`, `CHANGELOG.md`, `archive/`,
`openspec/changes/archive/`) SHALL include a journal's overflow directory (`NOTEBOOK/`,
`CHANGELOG/`) and its `INDEX.md`: rolled periods of the journal, frozen, legibly historical.
The cross-reference pass SHALL resolve a dated citation of a journal entry in the live file or
the overflow directory.

#### Scenario: A rolled file with a superseded value is not flagged
- **WHEN** an audit worker is assigned `NOTEBOOK/<date>.md` and an entry there states a value
  the current code and reference docs have moved past
- **THEN** no currency flag and no code-bug flag is emitted for it

#### Scenario: A citation into a rolled entry resolves
- **WHEN** the cross-reference pass meets "the NOTEBOOK entry of 2026-01-22" and that entry
  has rolled
- **THEN** the citation is not reported as dangling

### Requirement: A router-named spec is currency-audited and never edited
A spec under `openspec/specs/` that the project's router names as its rules SHALL be in the
currency audit's scope as reference-tier, and SHALL never be edited by the audit: a claim the
spec makes that the code, the router and the reference docs agree is wrong SHALL be flagged
with the report-only action `spec-change`, naming the change that would correct it, and R7's
code-is-suspect reading SHALL apply only while the spec stands uncontradicted.

#### Scenario: A router-named spec's stale SHALL
- **WHEN** a router-named spec says the poll loop writes every 5 seconds, and the code, the
  router and the schema doc all say 10
- **THEN** the merged list carries one currency flag on the spec with action `spec-change`,
  the spec file is byte-identical after the run, and no `flag-code-bug` is raised against
  the code for that claim

### Requirement: A spec the router does not name stays excluded
A spec under `openspec/specs/` that the router does not name SHALL stay excluded from the
audit as tooling (R13).

#### Scenario: An unnamed spec stays out
- **WHEN** `openspec/specs/` holds a spec the router does not name, for unbuilt work
- **THEN** no flag is emitted for it

### Requirement: The router sets the tier, not the directory or the name
A doc the router routes as current truth SHALL be audited as reference-tier wherever it
sits, a dated filename in `docs/` included; R14's journal exclusion SHALL cover only what the
router does not route that way. The name cannot be the test: a project that dates every new
`docs/` file dates its reference docs too.

#### Scenario: A routed dated reference doc is audited
- **WHEN** the router routes `docs/<date> - <name>.md` as current truth, edited in place, and
  a value in it has drifted from code
- **THEN** a currency flag is emitted for it as for any reference doc

#### Scenario: An unrouted dated record is not
- **WHEN** a dated record in `docs/` carries the same old value and the router routes `docs/`
  only as journal
- **THEN** no currency flag is emitted for it

### Requirement: Ancestor routers are convention sources
Every `CLAUDE.md` above the audited project's root (each loads in every session launched
there) SHALL be read as a convention source and never edited. The ancestor's own defects
belong to its own audit (R16).

#### Scenario: An ancestor with a defect of its own
- **WHEN** an ancestor router above the audited project carries a stale claim of its own
- **THEN** the audit edits nothing in the ancestor and leaves the claim to the ancestor's own
  audit

### Requirement: Upward pointers resolve against the ancestor's current text
The cross-reference pass SHALL resolve each upward pointer in the audited project against the
ancestor router's current text.

#### Scenario: A pointer to a rule the ancestor no longer carries
- **WHEN** the audited repo's router cites a named rule in an ancestor's section and that
  section does not hold it
- **THEN** the cross-reference pass reports the pointer as dangling

### Requirement: An ancestor's scoped convention is checked as a contract
A convention an ancestor router scopes to the repositories beneath it SHALL be checked as a
contract: code violating it takes `flag-code-bug` citing the ancestor line (R7), and a repo
doc agreeing with that code is not evidence against the convention.

#### Scenario: An uncited ancestor convention is checked
- **WHEN** an ancestor router states a convention for every repository beneath it, the
  audited repo's router never cites it, and the repo's code violates it with its doc agreeing
- **THEN** a `flag-code-bug` is raised citing the ancestor line, and the doc is not fixed
  toward the code

### Requirement: A repo doc restating an ancestor's rule takes cross-ref+delete
A repo doc restating an ancestor router's rule SHALL draw a placement flag `cross-ref+delete`.

#### Scenario: A restated ancestor rule
- **WHEN** a repo reference doc restates, unattributed, a rule the ancestor router carries
- **THEN** one placement flag proposes `cross-ref+delete`

### Requirement: Scoped modes are the one sanctioned exception to loop-until-dry
The AUDIT skill SHALL offer two scoped modes that the user invokes and the run never chooses:
`release-close` (one lens over the reference tier for post-release phrasing, plus the
cross-reference pass) and `small-set` (one per-section round plus the cross-reference pass).
A scoped run SHALL be one round at the default worker tier with no loop and no model switch,
every other rule intact, and its coverage note SHALL name the mode and what a full run would
have added.

#### Scenario: A release just closed, the user asks for one cheap round
- **WHEN** the user asks for a cheap one-round audit at a release close
- **THEN** the run names `release-close`, lenses the reference tier for the phrases a
  release leaves behind, runs the cross-reference pass, stops after the one round, and its
  coverage note names the mode and the rounds and model switch not run

#### Scenario: A small set, one round only
- **WHEN** the user asks for one round and no model switch on a small, recently written set
- **THEN** the run names `small-set`, runs one per-section round plus the cross-reference
  pass at the default tier, stops, and its coverage note names the mode

#### Scenario: A real wait is not flagged
- **WHEN** a `release-close` lens meets "waits for" or "future" over something the code has
  not done
- **THEN** no currency flag is emitted for it

### Requirement: Without a mode invoked, an audit runs the full loop
Without a mode invoked, an audit SHALL run the full loop.

#### Scenario: No mode invoked
- **WHEN** the user asks for an audit without naming a mode or asking for one round
- **THEN** the run loops until dry and switches worker model as before

### Requirement: The always-on chain is measured and carried in the coverage note
An audit run SHALL measure, with `chain_budget.py` beside the skill, what a session launched
in the audited directory loads before its first question (the owner's global file, every
ancestor router, the project's router and always-on rule files, the memory index) in bytes,
lines and estimated tokens against a budget stated as a share of the window (5 percent by
default, the router may state its own), and its coverage note SHALL carry the chain row.

#### Scenario: The chain row in the coverage note
- **WHEN** an audit runs in a project directory
- **THEN** its coverage note carries the chain row: what a session launched there loads, in
  bytes, lines and estimated tokens, against the budget

### Requirement: An ancestor's weight is reported, never flagged
An ancestor's weight SHALL be reported in the row and never flagged in this run.

#### Scenario: A sub-project under a fat ancestor
- **WHEN** an audit runs from a sub-project whose own router is thin and whose ancestor router
  carries another sub-project's gotcha pack, the chain over budget
- **THEN** the coverage note carries the chain row naming the ancestor as the largest item and
  routing it to its own audit, and no placement flag is raised on the sub-project's router

### Requirement: Each file that loads at launch is measured against its own line
Each file that loads at launch SHALL be measured against its own line (200 lines, the
harness's guidance: the budget a unit can act on), and the chain's share is met when every
level meets its own.

#### Scenario: A router over its own line under an unmeetable chain
- **WHEN** the owner's global file and the ancestors exceed the chain budget and the audited
  router is past 200 lines
- **THEN** the row says which files are over their own line and whose they are, and the
  scope test runs on the audited router's blocks regardless of the chain's verdict

### Requirement: Router and always-on rule blocks meet the scope test
Each block of the project's router and always-on rule files SHALL meet the scope test
(breadth: every session launched here needs it; stability: it changes less often than a
release); a failing block SHALL yield one placement flag `move-to` an on-demand home (a
path-scoped rule file, a skill, or a reference-doc section) with a trigger line left behind.

#### Scenario: A container root carrying a sub-project's gotcha pack
- **WHEN** an audit runs at a container root whose router holds a pack of true gotchas that
  only one sub-project's sessions need
- **THEN** one placement flag per such block proposes `move-to` an on-demand home with a
  trigger line, while the root's routing table stays unflagged

#### Scenario: A router under budget still faces the test
- **WHEN** the chain is within budget and the router holds a block that fails breadth
- **THEN** the block is still flagged (the number detects, the test decides)

### Requirement: A split reference doc's parts are in scope and its section citations resolve
The audit's in-scope set SHALL include the parts a split reference doc's index names
(`<DOC>/<topic>.md`), each audited as the same tier and charter as its index, and the
cross-reference pass SHALL resolve a section citation ("ARCHITECTURE § Build chain") in the
doc or in its split directory, as a dated citation resolves in a journal's overflow
directory.

#### Scenario: A part is currency-audited
- **WHEN** an audit runs on a project whose ARCHITECTURE has been split and a part states a
  value the code has moved past
- **THEN** a currency flag is emitted for the part as for any reference doc

#### Scenario: A section citation into a part resolves
- **WHEN** a doc cites "ARCHITECTURE § Build chain" and that section now lives in
  `ARCHITECTURE/build-chain.md`
- **THEN** the cross-reference pass does not report the citation as dangling

### Requirement: The scope step is scripted
An audit run SHALL begin with `scope.py` beside the skill, which SHALL print one line per
item with the rule it keys and SHALL change nothing; the workers' judgments (a claim's
modality, what a router block is, whether a mismatch is drift or a contract) remain theirs.
The skill text SHALL state each rule as its action plus one boundary, a script's behavior
left to the script and rationale to the design doc.

#### Scenario: The scope's lines
- **WHEN** the script runs on a launch directory
- **THEN** it prints the scope in and out, the chain row, the structural findings a count can
  make and the seed of the cross-reference pass: what the router names, the canonical set, a
  split index's parts, a router-named doc under `docs/`, a router-named spec and a
  router-named leaf inside an excluded tree as in scope with their rules; the journal,
  archives, excluded trees, unnamed specs and sub-projects as out with theirs; the ancestor
  routers that load there; the cold docs the reference tier cites; shipped history embedded
  in ROADMAP and a stale split index; the chain row with its largest items

#### Scenario: The cross-reference seed
- **WHEN** a backtick path or a "DOC § Heading" citation in an in-scope doc does not resolve
  in the tree, the doc or its split directory, or an ancestor router for a `root CLAUDE.md`
  citation
- **THEN** the script lists it with its file and line, naming where a basename of that name
  does exist (a rename-orphan candidate) or that it lives under the ancestor (a sibling's
  file); a bare filename that exists anywhere in the tree resolves

#### Scenario: The lens is an option
- **WHEN** the run is in `release-close` mode
- **THEN** `--lens release` lists every in-scope line carrying a release-close phrase, a
  version or a count, and the workers judge each (a real wait is not a flag)

#### Scenario: The script is byte-exact on the fixtures
- **WHEN** it runs on baselined copies of the base TidePool, the `audit-scope` variant from
  `PulseMonitor/` and the `fat-chain` root with `--root <copy> --global none --memory none`
- **THEN** its output matches `harness/scope-fixture/<name>.expected.txt` byte for byte

#### Scenario: The trimmed text keeps its cells
- **WHEN** the rewritten skill text runs report-only on one fixture copy per family (the
  base TidePool, `audit-scope` from `PulseMonitor/`, the `fat-chain` root and `ReefDash/`
  beneath it, `release-lens` in release-close mode)
- **THEN** every cell those families earned still passes; a cell that fails names the clause
  restored, in the shortest form that passes

### Requirement: The scope step reports a split index that no longer matches its parts
The audit's scope step SHALL report a split index stale by the test the setup skill's
`split_doc.py --check` applies (the files listed, each part's recorded size, each part's
written line and its checks), and SHALL name `split_doc.py --reindex` as the remedy. The
scope step SHALL change nothing.

#### Scenario: An edited part is reported
- **WHEN** the scope step runs on a project whose split ARCHITECTURE has a part edited since
  its index was written
- **THEN** the line for the split's parts says the index is stale, names the part and points
  at `split_doc.py --reindex`

#### Scenario: A line naming a term its part lost is reported
- **WHEN** a written line carries a code-formatted term that no longer occurs in its part
- **THEN** the scope step's line says the index is stale and names the part and the term

#### Scenario: A current index draws no remark
- **WHEN** every part is as its index records it and every line passes its checks
- **THEN** the line for the split's parts carries no stale remark

### Requirement: The scope step leaves out the directories it is told to
The scope step SHALL take any number of directories to leave out, and SHALL neither list nor open
anything at or beneath one, whether it lies beside the launch directory, above it or inside it.
Its output SHALL NOT name one, except inside a line it quotes from the project's own docs. With
none given, the output SHALL be the same as without the option.

#### Scenario: A sibling holds a file whose name matches an unresolved path
- **WHEN** an in-scope doc cites a path that does not resolve, a sibling repository holds a file
  of that name, and the sibling is left out
- **THEN** nothing in the sibling is listed or opened, and the output does not name it; without
  the option the output names the sibling's file

#### Scenario: The other siblings are still read
- **WHEN** one sibling is left out and another holds a file matching an unresolved path
- **THEN** the output names the other sibling's file as before

#### Scenario: The router names a file in a directory left out
- **WHEN** the router or a reference doc names a file in a directory left out, or cites a section
  of one
- **THEN** the file is not in scope and is not opened

#### Scenario: The launch directory holds the directory left out
- **WHEN** the step runs from an umbrella directory and one of the repositories in it is left out
- **THEN** that repository is not listed, nor named as a sub-project, and the others are

#### Scenario: A link leads into a directory left out
- **WHEN** an in-scope doc cites a path through a link or junction that leads into a directory
  left out
- **THEN** the file it leads to is not opened

### Requirement: The scope step says how much it left out
The scope step's output SHALL state the number of directories left out and the number of citations
that lead into one, and SHALL NOT report such a citation as unresolved.

#### Scenario: Citations into a directory left out are counted
- **WHEN** an in-scope doc cites two paths in a directory left out, one written from the launch
  directory and one from an ancestor router's directory
- **THEN** the cross-reference part of the output counts two citations not checked and lists
  neither as missing from the tree

### Requirement: A directory that cannot be left out is refused
The scope step SHALL exit with an error, before it lists anything and with no report printed, when
a directory to leave out does not exist, when it holds the launch directory, when the option has
no value, or when an argument is not one the step knows.

#### Scenario: A mistyped directory
- **WHEN** the directory to leave out is not a directory on disk
- **THEN** the step exits with an error that names the value and the directory it was read against

#### Scenario: A mistyped option
- **WHEN** the option's own name is mistyped
- **THEN** the step exits with an error that names the argument, and lists nothing

### Requirement: The skill says when to leave a directory out
The skill text SHALL say, at the step that runs the scope script, that a directory a router or the
owner puts off limits is left out from the first run.

#### Scenario: A router puts a sibling off limits
- **WHEN** an audit runs in a repository whose ancestor router says a sibling is not to be listed,
  searched or read
- **THEN** the run's first scope command leaves that sibling out
