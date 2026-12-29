# NOTEBOOK.md — lab notebook

**Charter:** chronological empirical findings from working on the skills — small
observations that don't warrant a standalone dated note. Newest at the top. Substantial
records go to `docs/YYYY-MM-DD - <name>.md` (older ones keep `YYYY-MM-DD-<slug>.md`;
existing example: the 2026-06-29 audit worker-model benchmark).

- 2026-12-29: **An exclusion in a `git status` pathspec hides a directory from the output and
  still opens it when it is tracked** (git 2.56.1 on Windows, by denying the listing; 2.34.1 on
  Linux, by `strace`: 3 opens and none reported). `--untracked-files=no` with the exclusion opens
  nothing, nor does `git ls-files --others -x /<dir>/`. About the test: an audit hook sees only
  Python, so git needs its own witness; the first log had CRLF endings and missed a listing of the
  directory itself (each checker now has a run that must see the leak); MSYS rewrote `-x /Retired/`
  typed in the shell, so a query that works looked broken.
- 2026-12-29: **Eleven facts from seven field sweeps, all reproduced; a twelfth found beside
  them** (record `docs/2026-12-29 - field-sweep-facts-reproduced.md`). The five on the CLI are
  in `.claude/rules/openspec.md`, the one on audit fix texts in the ROADMAP's AUDIT item, the
  scripts' in a ROADMAP item of their own, their fixes waiting for the owner. The twelfth is
  the worst: `rollover.py` takes a journal's order from its first and last dates, so a
  newest-first journal of one day rolls its newest entries out and reports success. No fixture
  had one day alone. Two of the facts blamed the wrong part: the index rewrite loses no line
  the tool wrote (the lost ones were written by hand, after the letters ran out at z), and
  `split_doc.py`'s refusal is its contract (the skill never says how a part is split again).
- 2026-11-25: **OpenSpec 2.2's `openspec` router does not take "what's next?" from
  whats-next** (no change; a selection RED with no fail). CLI 2.2.0 installs a router skill
  in every OpenSpec repo, its description claiming "where a change stands or what to do
  next", which read as an overlap with whats-next's triggers. Three fresh reps (Opus 5.5,
  medium effort) judged six messages against an OpenSpec project's full skill listing: all
  three sent "what's next?", "what should I work on next?", "where do things stand?" and
  "let's plan this session" to whats-next, and both messages naming a change to the
  router; its "a change" scopes it. A precedence clause for whats-next's description was
  drafted and not written: no failing test. If a flip ever shows, that description is the
  only lever, since `openspec update` regenerates the router's text and its profile always
  installs it. Margins were thin on the two bare questions (confidence 2 to 4 of 5), and
  three reps cannot see a rare flip. Disclosed: each rep's own context carried the
  session's real listing, which matched the RED arm.
- 2026-11-10: **A retrieval question is single-part only if no other part lets a reader
  derive its answer** (record `docs/2026-11-10 - split-index-written-lines-red-green.md`).
  The questions were checked by grepping each answer string over the parts, and all
  sixteen hit one part; three still had a second defensible part (the 0.7 ceiling follows
  from the weights in Window scoring, nineteen lines from "eighteen ... grows by one"), and
  every miss of the written indexes was one of them. Check a question by asking which other
  part would let a reader answer it, not by where its string sits. Beside it: the term
  check refused the same paraphrase from three independent authors (`` `id  name` `` for a
  part that writes the f-string), each fixed in one step, which is the check working.
- 2026-10-12: **"CRLF line terminators" is not a uniformity check** (record
  `docs/2026-10-12 - ep7314600-field-run.md`, the adjudication). A file-type tool prints it
  when a file holds any CRLF, so this evening's CRLF check of `split_doc.py` passed a split
  whose every file carried two lone carriage returns (the heading captured with its
  return). The adjudication's apply found it: its reader asserts no lone return after
  normalizing, and refused the first part file it read. The check is a byte count (CRLF,
  bare LF, lone CR per file), now `harness/split-fixture/eol_check.py`; the script asserts
  the same before it writes. Two more from the same apply, neither the skills': a fix in a
  document that travels must pass the document's own audience rule (two audit fixes named
  spec names in a document that leaves for the client), and a comment in a file the build
  tool tracks by time waits for a build.
- 2026-10-12: **The second field run of the day, on a sensitive repository: the
  scripts' defects outnumber the text's** (record
  `docs/2026-10-12 - ep7314600-field-run.md`; the project's findings stay in its tree).
  Three plan-only reps, each quoting its script first, none chasing the owner's share;
  the applies landed there in five commits. What the run taught: (1) the seed's false
  positives were one convention, twenty paths written relative to the design tool's
  project directory, and the seed now says so once (three or more under one base) and
  names the base for fewer instead of guessing a rename; (2) a split's own template
  text, `DOC § <heading>` and the parts' head line, reads as a citation to a citation
  scanner: a scanner has to know the artifacts the family writes; (3) a project places
  its reports where its own rules say (home-only under `NOTEBOOK/` when `docs/`
  travels), and a script that reads one directory reported a first sweep where there
  had been three; (4) CRLF worktrees: anchors miss, heads mismatch bodies, and the fix
  is to read normalized and write the doc's own ending; (5) an apply script with `;`
  between its steps commits a partial apply when an anchor misses: all-`&&`, and skip
  an edit already present so a re-run is safe; (6) the questions the skill leaves open
  were the owner's: a second sweep on the same day with nothing newer, T5's parts count
  against a project's planned split, an activity whose body already lives in a section.
  The text changed nowhere; every fix was a script's, which is what the morning's trims
  bought: a defect in a script is a regenerated fixture line, not a RED/GREEN round.
- 2026-10-12: **The HDL leans applied with the trimmed SETUP: two real routers, one
  tool defect, and the first lean whose reps chased nothing** (record
  `docs/2026-10-12 - hdl-leans.md`). HlsLibrary's router 39.9 KB to 5.1 with its set
  scaffolded and 16.7 KB of gotchas behind two rule files and a skill; the ATML
  umbrella's 12.8 to 7.1 with ARCHITECTURE opened, its DOMAIN and ROADMAP split and its
  CHANGELOG rolled; the Arty's deferred under the halt. The morning's pilot reps, under
  the 14.6 KB text, had each chased the chain; the evening's, under 10.4 KB with
  `survey.py`, named the ancestors' and the owner's shares as theirs in their first
  paragraph and planned from the survey's lines. What the applies taught: the moves
  are safest as line ranges sliced by a script with anchors, then a lost-nothing check
  that greps every old line in the new files (24 and 71 lines not found, every one
  expected); a table moves whole or not at all; a bullet splits at a sentence boundary
  or not at all. The tool defect: `split_doc.py`'s dry run numbered the stale lines
  without the part's six-line preamble, so the operator's first `sed` hit the wrong
  lines and changed nothing (a line-addressed edit that misses is silent); fixed, the
  dry run now says the numbers are the parts' lines. A second thing the field showed:
  the survey's charter detector is a keyword test and says so now in the record, not
  the code; both reps read past it. EP7314600 is next, the owner's suggestion: its
  first look found one convention behind twenty seed lines (paths relative to the
  Libero project directory), which the seed should state once.
- 2026-10-12: **The third trim closes the family: MAINTAIN to 8.7 KB from 10.7 with
  `sweep.py`, nothing restored** (record `docs/2026-10-12 - maintain-tools-first-regression.md`).
  Five plan-only reps, 446k tokens, the costliest regression of the three: the big journal's
  175 entries read by one agent, which clustered them into nine graduates with a scratch
  script of its own. What the day's three regressions say together: 15 families, 16 reps,
  one sentence restored (R29's mapping), and the trimmed texts produced the morning's plans
  in every other cell. The tools changed the reps' work more than the trims changed their
  output: every rep quoted its script and planned from the lines, several asked whether the
  script's words were binding, and the one defect each script had was found by a rep in its
  first run (a spaced dated name for `scope.py`, a negated "none" for `sweep.py --check`).
  The check is new in kind: the first script in the family that reads what the skill wrote
  rather than what the project holds, and the reps wrote their reports to pass it before a
  report existed, which is the point of a lint. Closing numbers: 38.7 KB of skill text at
  the start of the day, 29.3 KB at the end, about 7.3k tokens from 9.7k, four scripts
  beside three skills.
- 2026-10-12: **The second trim, AUDIT to 10.2 KB from 13.4 with `scope.py`, and the first
  clause a regression restored** (record `docs/2026-10-12 - audit-tools-first-regression.md`).
  Five report-only reps, 344k tokens, then one re-run. The restored clause is R29's second
  sentence, "The user names one, or asks for one round or a cheap run and the run names
  which fits and says so": I had cut it as a restatement of "invoked by the user, never
  chosen by the run", and the rep asked to "run the audit cheaply" read the principle
  literally and ran the full text, mode unnamed. The sentence is not rationale; it is the
  mapping from a user's words to a mode, and a rule's second sentence can be the only place
  a mapping lives. The lesson for the next trim: a sentence that maps an input to an action
  is action, however much it resembles the sentence before it. The other finding was the
  tool's: the PulseMonitor rep overrode `scope.py`, which had listed the router-named
  `docs/2026-07-01 - probe-wiring.md` as unrouted because the owner's dated form has spaces
  and a token with spaces was not a path; the rep cited R12 and R2 and audited it, which is
  the judgment the script exists to spare, and the fix shipped with the change. The seed
  earned its place on the first run: the real dangling paths in every fixture (`cache.py`,
  `scripts/refresh_stations.py`, `src/calib.py`, `src/sched.py`) and the sibling's
  `SCHEMA.md` resolved under the ancestor, with the bare filenames that litter prose no
  longer listed.
- 2026-10-12: **The first trim: SETUP to 10.4 KB from 14.6 with `survey.py` beside it, and
  the regression found nothing to restore** (record
  `docs/2026-10-12 - setup-tools-first-regression.md`). Five plan-only reps, one per fixture
  family, 355k tokens: the same plans the 14.6 KB text produced in the morning (the s8-field
  rep's plan is the sf3 plan to the block). What changed in the reps' behavior was the
  survey: every one quoted it and planned from its lines, and two said what it "does not
  detect" (a mutual pointer, an unverified citation), which is the line between detection
  and judgment made visible. Three things worth keeping. The measurement first: italic
  rationale was 10 percent of each skill; the weight was prose restating scripts and shape
  rules told to a reader, so "strip the rationale" would have bought a tenth and "tools
  first" bought a third with the judgment intact. Second, a fixture caveat: the near-budget
  rep merged the router's mechanics block by fact into the 37 KB ARCHITECTURE (one fact
  missing, 0.3 KB) and stayed under budget, so the same-run split cell did not fire; the
  block restates the doc's topics, and a block the doc does not cover would make it bite.
  Third, a rep's idea: a gotcha a test can enforce ("a test pinning `datum=MLLW`") has no
  home among a rule file, a skill and a section; a test is the cheapest always-on guard
  there is, and S8's homes do not name it. The leak check held its usual shape: one rep
  worried about the owner's em-dash rule, which no fixture states. Next: AUDIT (`scope.py`)
  and MAINTAIN (`report_check.py`), the same gate.
- 2026-10-12: **S8's field fixes RED/GREEN'd: three clauses earned text, five did not, and
  the halt's terms decide a held landing** (record `docs/2026-10-12 - s8-field-fixes-red-green.md`).
  The per-file budget (RED 3/3: every rep chased a chain the owner's 6.8k-token global file
  had already spent), the homes' load triggers with B1's skill (RED 3/3: two of three wrote
  a rule file that never fires for a command-only session) and the sibling's files (RED 1/2:
  a glob into `../`) all GREEN 2/2. The duplicate, the status block, the halt bound and
  container-root breadth were no-failure again on fixtures built to carry them: the Sonnet
  reps read S1, ROADMAP's charter and the halt without being told, which is the iron law
  doing its job (the pilot's AtmlBoards misreading stays the one field counterexample). The
  MAINTAIN cell taught the most: a held promotion under a halt that admits documentation
  lands after the split, and the rep said so unprompted; the clause I had drafted from the
  Arty ("stays held until the halt lifts") would have been wrong there, because the Arty's
  halt is on all work and the fixture's is not. A halt is a contract with terms, not a flag;
  the rule that would have caught my own miss that afternoon is "read the halt", which the
  reps already do. `split_doc.py --reindex` came out of editing this repo's own design-doc
  part twice in a day: the index's sizes went stale each time, and the index is the file the
  deployed footers land on. Seven reps, 582k tokens.
- 2026-10-12: **The HDL pilot: three real repositories through the deployed SETUP skill, and
  eight findings in common** (record `docs/2026-10-12 - hdl-pilot.md`). Plan-only reps on
  HlsLibrary, ArtyZ7 and the AtmlBoards umbrella, Sonnet/high through a Workflow (320k
  tokens). What held: T5 on the Arty's ARCHITECTURE (applied the same day, seven parts,
  byte-exact; the first field apply of the rule), `chain_budget.py`'s row on every repo, the
  reps running both scripts' dry runs unprompted. What failed, on all three: the budget a
  unit cannot meet (11.1k tokens of global file and ancestors before the project's router
  counts; S8 has no instruction for it); a rule file keyed to files never fires for a
  command-only session and cannot reach a sibling repository, while B1 forbids the skill S8
  offers; S1 against S8 on a block a reference doc already holds. And the container-root
  breadth clause recorded as no-failure in the morning failed in the afternoon: a rep
  believed a board session never loads the umbrella router. Two changes queued
  (`s8-field-fixes`, `split-doc-field-fixes`); the three router leans wait on them. The
  lesson the day keeps teaching: a rule derived from a tree and GREEN'd on a 10-file
  fixture meets its real cases only in the tree, and a plan-only rep there costs 100k
  tokens against a wrong lean's cost of a repository's router. A correction the owner made
  the same hour: the Arty is halted at contract v5 and takes no further work, so the ten
  promotions held against its ARCHITECTURE stay held after the split (the 2026-09-26
  maintain report sequences them after an unhalt); the split itself, docs-only and
  byte-exact, stays (the owner's call). Two of the tree's own records disagreed on whether
  the split waits for the unhalt, and I surfaced neither before applying: a halt rule is a
  convention of the kind R29's candidate text was written for, and a plan rep working below
  the umbrella should have read it as a contract.
- 2026-10-12: **T5 on this repo's own design doc: the first real split, and a naming rule it
  met.** `docs/docs-architecture-design.md` was 65.6 KB in thirteen `##` topics, one of them
  ("The phased arc", 34 KB, nineteen dated provenance blocks) journal-shaped; `split_doc.py`
  made thirteen parts and a 4.6 KB index, the arc one part under budget, the parts
  reconstructing the committed original byte for byte, the two live section citations (both
  in this NOTEBOOK) resolving by grep into `the-phased-arc.md`. The deployed footers' URL
  still lands on the file, now the index, which reads better than 65 KB did. The A2 reading
  (the dated blocks to a CHANGELOG) was the judgment call T5 exists to skip; it stays open
  for a later maintain. The naming rule: the owner's global rule dates every new file under
  `docs/`, and the parts live under `docs/` only because the design doc does; the owner
  chose heading names (the parts are reference, not records; the grep form and the script
  depend on them) and the router says so. A split directory under `docs/` is the one shape
  where T5 and that rule meet; elsewhere reference docs live at the repo root.
- 2026-10-12: **A tool the rule names is read as part of the rule** (change
  `reference-doc-split`; record `docs/2026-10-12 - reference-doc-split-red-green.md`). Every
  GREEN rep ran `split_doc.py`'s dry run before planning and reasoned from its output: the
  split reps from the parts and the sixteen citations it listed, the control rep from its
  refusal ("under budget, nothing to split") as the rule's own answer. The same held for
  `chain_budget.py` in the morning's audit reps. A mechanical script beside a SKILL.md does
  more than save the operator typing: it makes the rule's threshold and its exceptions
  executable, so a rep cannot misjudge them. Two smaller findings. The fat-topics fixture
  needed three cuts to pass 40 KB (17, 30, 38, 40.3): true-to-code mechanics prose about a
  9 KB package is dense, and the honest fixture ended 0.3 KB over the line, which one rep
  noticed. And the RED reps' strongest argument against a split, "it would break every
  internal § cross-reference" (S1, B2), is the objection the heading-keeps-its-text mechanism
  exists for; the dry run's citation list made GREEN's reps say so in the plan.
- 2026-10-12: **The harness already has three facts the family had been guessing at**
  (change `always-on-budget`; record `docs/2026-10-12 - always-on-budget-red-green.md`).
  Checked against the Claude Code docs on 2026-10-12: (a) `.claude/rules/<name>.md` with
  `paths:` frontmatter loads only when a matching file is read, written or edited, which is
  the file-keyed on-demand home the ROADMAP item asked to "verify first"; without `paths:`
  it loads at launch and counts; (b) `@imports` expand at launch, so an import is inline text
  at inline cost; (c) the harness warns at 200 lines per CLAUDE.md and at an undocumented
  combined size, which HlsLibrary's router (397 lines) and the Arty's (346) trip today. Also:
  the owner's global file is 26.7 KB, up from 22.5 on 2026-09-26, and a third of every chain
  on this machine. Three process findings. The effort pin matters: six RED reps through the
  Agent tool (effort inherited, the session at max) cost 137k to 203k tokens each; six GREEN
  reps through a Workflow pinned Sonnet/high cost about 73k each and found every plant, so
  reps go through a Workflow from now on (memory `rep-fanouts-via-workflow`). A tripwire
  fixture has to trip: the first `fat-chain` root came in 38 tokens under budget. And the
  harness's safety check refuses `rm -rf "$d"` when `d` is built from variables; build fresh
  copies under new names, or remove by a literal absolute path.
- 2026-10-12: **A RED can fail for want of a path, with every rep doing the right thing**
  (change `audit-scoped-modes`; record `docs/2026-10-12 - audit-scoped-modes-red-green.md`).
  Asked for one cheap round, four reps on the unconditional coverage text each said "no
  sanctioned way", ran the round anyway and disclosed the gap by extending R23 on their own
  judgment. That is a failure of the text (no shape, no sanction) rather than of behavior,
  the opposite of the morning's ancestor-router cells (right behavior, silent text, no
  failure): the difference is that here the reps had to break a rule to serve the user and
  said so. Two operational lessons. (a) `openspec new change` scaffolds into whichever
  openspec root is nearest the shell's working directory, and the Bash tool's directory
  persists across calls: one `cd` into the fixture earlier in the session put the change
  scaffold inside `harness/tidepool-fixture/`, and four RED copies carried it; always `cd`
  to the repo root in the same command, or pass absolute paths. (b) A single-agent rep
  cannot show a lens's cost saving: it reads everything whether lensed or not; the saving
  is in the fan-out, so a cost claim needs a real fan-out run or stays unclaimed.
- 2026-10-12: **A fixture for an unprompted behavior needs a target that gives no prompt**
  (change `audit-scope-from-routers`, the AUDIT scope RED/GREEN; record `docs/2026-10-12 -
  audit-scope-red-green.md`). The ancestor-router cells first ran on ReefDash, whose router
  points up to the root twice, and every rep read the root; that proves nothing about an
  uncited umbrella rule, the field case. Two more cells on DoseKeeper (router never points
  up) passed the same way, the reps reading the parent "as an ancestor, auto-loaded"
  unprompted, so the half no-failed honestly. Second finding: when six reps each list the
  same "the skill does not say" line while behaving right, that is the no-failure pattern,
  not a RED; the gate held (status notes) at the owner's call. Third: the spec half failed
  for want of an *action*, not scope. Both PulseMonitor reps put the router-named spec in
  scope under R13 and still filed the stale SHALL as `flag-code-bug` because R7 names the
  code as suspect and the schema had nowhere else to put it. Single-agent reps at about 75k
  tokens each (eight reps, 0.7M) were enough for scope rules, which a single reader either
  applies or not; the fan-out machinery would have tested nothing more here.
- 2026-10-12: **The rolled index's bold-lead rule had to be narrowed to a bare date heading**
  (change `rolled-index-titled-entries`). The first cut indexed a bold-lead top-level bullet
  under any dated heading; regenerating the six HDL rolled indexes caught it before GREEN:
  under a titled heading (`## 2026-09-20 JTAG bring-up`) the notebooks write `- **What:**`,
  `- **Surprise:**`, `- **Toolchain gotcha:**` as the entry's structure, and Arty's NOTEBOOK
  alone would have gained 90 such lines. With the rule keyed on a *bare* date heading
  (nothing after the date), five directories regenerate with every entry line as it was and
  Arty's `CHANGELOG/` (bare dates over bold-lead shipped units) gains 33 real titles. Lesson:
  for a mechanical indexer, regenerating every existing index in the portfolio is the
  cheapest and sharpest regression, and it found a rule error a hand-written fixture had
  passed. Adjacent: the six HDL `INDEX.md` headers still carry the pilot script's blockquote
  (the em-dash clause, `grep -n "^## <date>"`), not the shipped script's; the next rollover
  there rewrites those header lines and no entry line. Not standing; noted so the diff is
  not read as drift. The six HDL indexes were then regenerated and committed, which showed
  that the three 2026-10-01 rollovers (the R4 sessions) ran a copy of the script dividing
  by 1000 for the KB figure, not the shipped 1024. EP7314600's index was regenerated from
  here too (43 titled lines): the live project is its F: working copy, not the E:
  repository, which has no doc set; the other session's path came from `~/.claude/projects/` (the session folder
  is named for its cwd), after Glob and the auto-mode classifier both came up empty on E:.
- 2026-09-26: **Two more openspec CLI gotchas (1.13.2), from six spec-cleanup changes on the
  HDL tree.** (a) A MODIFIED requirement block is refused at validate and at archive when it
  drops a scenario name the main spec still carries, and a renamed scenario is a drop
  (`specs-apply.js:387`, `validator.js:642`); the way through is to rename the heading in the
  main spec directly, as a Purpose is edited, and carry the new name in the delta. (b) A
  change with no spec delta at all (a Purpose reworded) fails validate with "no deltas";
  the CLI's own marker `skip_specs: true` in the change's `.openspec.yaml` lets it validate
  (with an INFO line) and archive. Both now in the router's openspec gotcha.
- 2026-09-26: **Field feedback from the HDL tree: a maintain sweep after a release, the
  journal rollover piloted, the always-on chain measured.** The sweep (the ATML umbrella's
  `docs/2026-09-26 - maintain-report.md`): 14 sweep workers over six journals and 69 archived
  design records in three rounds, about 2.6M subagent tokens (round 1, nine slice workers,
  1.76M; round 2, three lenses, 0.48M; round 3, two lenses, 0.39M), then six apply workers,
  0.77M; about 120 items applied across six repositories, ten promotions held on targets past
  40 KB. The three candidates the ROADMAP had named were all already graduated (shift-left
  working). The yield came from elsewhere: one 188k-token lens for stale values in the
  reference tier found 13 corrections ("waits for", "not yet", a version, a count: the
  phrases a release leaves behind), a class that is AUDIT's currency pass, not graduation; a
  round-3 lens over the openspec main specs found 12 false SHALL claims (a contract library's
  specs three versions behind) that no default sweep reaches, since the family treats specs as
  workflow-only while that tree's routers cite them by name as its rules. Every worker was one
  model (Opus, the owner's choice), so the dry round is one model's ceiling (R21). The apply
  phase needed hand-written per-repository briefs (verify first, style rules, no code): the
  family has a flag schema and no apply schema. Journals: the biggest was 311 KB (three
  workers for one file); the same day the owner chose chronological rollover into a
  directory named for the file, piloted across seven journals (ROADMAP, "Journal rollover and
  the overflow directory"), and one journal met on the way is a newest-first bullet list
  (TidePool's, the fixture's), so the rollover must accept both entry forms. Always-on chain
  measured (bytes): the owner's global file 22.5 KB, the portfolio root 4.6, the HDL umbrella
  12.1, the ATML umbrella 12.7, the Arty 27.3, the KR260 3.5, HlsLibrary 32.6, the contract
  library 16.5; a session loads 52 to 79 KB before its first question. HlsLibrary's router:
  gotchas 12.8 KB and element register maps 9.9 KB of 32.6; two routers enumerate their
  `docs/` with a paragraph per record (3.5 KB and 2.8 KB, growing per record, T4). The
  owner's `YYYY-MM-DD - name` rule (global, 2026-09-06) collides with the family's hyphen
  form and B2's normalization. Followed up in ROADMAP: always-on budget, the split job's
  owner, the release-close currency lens, scope precedence and router-named specs.
- 2026-07-26 — **Field feedback: TSM's candid self-assessment of the family (best
  calibration data to date).** Key measurements from a real consumer: (a) usage stratifies
  by load path — auto-loaded (CLAUDE.md, memory) ≫ task-shaped (checklists) ≫ opt-in
  reference prose ("as grep target, not reading" — which is the intended mode, but no
  more); (b) **add:remove ratio 12:1** — prune (M3/M4) is vestigial in practice, the
  graduate ratchet caused the very bloat the sweep then diagnosed; (c) cost disproportion —
  ~2.4M tokens/6 rounds for 12 one-line claims, maybe 5 load-bearing; rules that block
  expensive re-litigation carry the value and mostly came from incidents, not sweeps;
  (d) the ARCH split created SUBSYSTEMS prose beside normative openspec/specs — two homes
  for one truth, unenforced agreement (self-confessed); (e) recommendations adopted into
  DOMAIN § When-to-reach same day: trigger-don't-schedule, audit>maintain ranking,
  **shift-left** (the archive-time standing-truth question). Counterpoints kept: first-sweep
  12:1 is partly maturation; shift-left drains only the change-shaped class — incident
  truth still needs the backstop. Gated candidates queued in ROADMAP (maintain description
  wording; prune-teeth).
- 2026-07-26 — **Field signal #2 for B4 (TSM glossary loop) → shipped same day** as SETUP
  B4′ + MAINTAIN M15 (change `b4-portfolio-domain`) — full trail: probe record
  `docs/2026-07-26-b4-portfolio-probe.md` → user Option A → RED/GREEN record
  `docs/2026-07-26-b4-red-green.md`. Unique note: specific TSM loop details still pending
  from that session; its resolution to one-way pointers is queued consumer adoption
  (ROADMAP Open).
- 2026-07-26 — **Field RED (TSM maintain run): M9 stuff-then-ask → shipped same day** as
  M9′ (apply-time check) + M14 (hold procedure) — full record:
  `docs/2026-07-26-batch2-red-green.md` (+ design-doc batch-2 provenance entry). Unique
  note: synthetic RED classified the mechanism as a *noticing* failure, not
  knows-rule-skips — the framed probes passed while the on-disk rep stuffed silently
  (fat-router scale lesson, second confirmation).
- 2026-07-26 — **Field finding (same TSM run): a "dry" round from an overloaded worker is
  not evidence.** Worker holding 16 records skimmed (found 2); re-partitioning the same set
  four ways found 2 more; the dedicated dry-check emptied at round 3 while a critic worker
  kept finding. Hole in loop-until-dry semantics (M10/R20): dryness only means exhaustion if
  partition size stays small enough to force depth — candidate: partition-size cap or
  re-partition-before-dry clause. Natural batch-mate for the AUDIT scaled-coverage backlog
  item (both touch round/coverage mechanics). Ungated; needs synthetic RED.
- 2026-07-26 — **Candidate: fix-or-delete discriminator → shipped same day as AUDIT R28** —
  full record: `docs/2026-07-26-batch2-red-green.md` (+ design-doc batch-2 provenance
  entry). Origin: user design question "are we documenting what's better derived from
  code?"; RED baseline 4/4 re-cache of the D4 station count.
- 2026-07-26 — **Candidate severity heuristic (from a TSM-session exchange, ungated):**
  fail-closed→fail-soft contract violations (doc guarantees "hard 0"/abort, code ships a
  ramp/fallback) deserve top severity — graceful degradation converts a loud, fixable
  violation into plausible wrong answers (rhymes with the user's global fail-fast rule).
  Companion insight: a test suite often inherits the code's misconception (TidePool tests
  check the low instant because the code does; TSM's SyncMarksTests keyed by Id because
  TsInboundDiff did) — green tests measure code-fixture agreement, not contract conformance,
  which is the argument for docs-vs-code audit as a separate pass. No RED evidence yet that
  reps *misrank* these; iron-law gate before any severity-rule text ships. TidePool's
  daylight two-defect decomposition (catalog annotation, same date) is the worked example.
- 2026-07-26 — **Field finding → shipped same day: code-bug flags had no persistence path
  (MAINTAIN-on-TSM).** Full decision + RED/GREEN record:
  `docs/2026-07-26-code-bug-persistence-red-green.md` (+ design-doc provenance entry);
  shipped as AUDIT R27 + MAINTAIN M12/M13. Unique note: the TSM run's own findings were
  saved manually in that session — this repo's fix is forward-looking only.
- 2026-07-26 — **superpowers plugin retired; writing-skills conventions vendored** → single
  source: DOMAIN.md § Authoring conventions (v6.2.0 frozen digest). Unique notes: deployed
  skills never referenced superpowers → zero runtime impact; historical superpowers mentions
  in dated docs / opsx archive left as record.
- 2026-07-26 — **Openspec-archive RED failure mode: non-determinism, not absence** → full
  provenance: design doc § Openspec-archive awareness (M11 pins scope + disposition
  vocabulary). Unique note: TidePool fixture now carries `openspec/changes/archive/` plants
  (catalog O1–O4) — reusable for future archive-related rules, but any rule *derived from*
  these plants poisons them (non-derived rule stands).
- 2026-07-20 — **Repo relocated to `E:\Projects\AI\Skills\doc-architecture`** (was
  `E:\Projects\AI\Skills` root). deploy.sh needed no change (self-locates via `dirname "$0"`);
  skill footers unaffected (GitHub URL, remote unchanged). Updated the live absolute paths:
  design-doc header + the two `docs/audit-benchmark/score*.py` `DOCS` constants. Old paths in
  dated docs / openspec archive left as historical record.
- 2026-07-17 — **TestProjects/ hidden via `.git/info/exclude`** (local-only, untracked file —
  nothing reaches the mirror): still on disk, still per the 2026-07-13 keep-until-B4-probe
  decision; it just no longer shows in `git status`.
- 2026-07-17 — **fat-router-lean GREEN 4/4 — S7 + R26 ship.** Candidate text (SETUP S7 lean
  rule with explicit B2 carve-out; AUDIT R26 router-placement clause): SETUP GREEN 2/2 on the
  real TP router — 24 KB → 3.5/4.3 KB, every off-charter block to its charter home
  (glossary/conventions→DOMAIN, mechanics/contracts→ARCHITECTURE, build/run→VERIFICATION),
  hybrid gotchas split one-liner-stays+pointer, disk-verified content-preserving (verbatim
  phrase checks incl. the perf-budget sentence); lean-router control 1/1 no-trigger (no
  cry-wolf); AUDIT GREEN 1/1 — one structural `move-to` flag per block citing R26, currency
  flags inside blocks correctly preserved (two-axis), routing/gotchas untouched. GREEN ran
  where RED reproduced (TP), not the small fixture that passed under current text — plan
  amended mid-run. **R26 number now taken** by the router-placement clause: the 2026-07-17
  scaled-coverage backlog item's informal "field R26" alias needs a new number when it ships
  (its ROADMAP entry updated). Ground truth: `harness/catalog-fat-router.md`.
  0/3 on the small synthetic.** Small tidepool fat-router variant (3 planted blocks, ~3.5 KB
  router): SETUP 0/2 — both reps leaned perfectly unprompted (F1→DOMAIN, contracts→ARCH,
  hybrid split correct); AUDIT 0/1 — router placement-flagged under existing R10+R12. Real
  24 KB TP router (`TestProjects/` copies): SETUP 2/2 reproduced — both did the A2 history
  move + scaffolding but left glossary/conventions/contract in the router and **grew** it
  (24.3→26.1 KB and 24.3→25.9 KB; the ecological 24→26 KB replay). Mechanism captured by rep
  2 verbatim: it *saw* the fat, then read **B2 "coexist, never clobber" as forbidding the
  trim** — a rule collision, not inattention; S7 wording must explicitly carve moves out of
  B2. Also: probe currency-flagged stale claims *inside* a misplaced router block — correct
  per the two-axis frame; R26 must suppress only per-fact *placement* flags, not currency
  (unlike R25, router fat is reference-tier, not journal-tier). Fixture evidence in
  scratchpad reps; ground truth `harness/catalog-fat-router.md`.
  gated.** Added mid-session from another (small) project straight into the skill text — repo
  copy *and* live deployed copy, bypassing dev→main→deploy.sh — reviewed and reverted same day
  (live copy restored to main's state). Concept accepted, wording deferred. Target shape from
  review: predicate = **small doc set AND low expected drift** (not source-file count); mode =
  one per-section round + the R19 cross-reference pass, **pinned to the R22 default tier**
  (else R22's "first sweep only" cheap-tier allowance legally covers the whole audit), no loop
  / no model switch; coverage note announces the mode + what a full run would add; full loop
  stays default for large/drift-prone sets and on request. Companion edits found mandatory:
  Procedure step 3 gains the branch (else the unconditional loop-until-dry checklist wins),
  R18 gains a sanctioned-exception clause (its "never any fixed N" contradicts the rule),
  italic rationale marks it a **user-set cost tradeoff, not an empirical ceiling**, provenance
  date goes to the design doc (whose coverage section still mandates the unconditional loop —
  needs a dated addendum), and the "~12–15 workers" instance-overfit count drops (count falls
  out of section count). Gate: GREEN-only — preference rule, no failure to reproduce (cf.
  2026-07-07 "AUDIT right-sizing" passed RED no-failure): TidePool scaled-branch reps + one
  not-small control that must NOT trigger, + a catalog entry. Est. ~150–200k subagent tokens;
  natural batch-mate for the fat-router-lean AUDIT clause (same fixture family, one deploy).
  Open sub-question: audit-only or family-wide (MAINTAIN / whats-next also mandate
  loop-until-dry)?
- 2026-07-13 — **TestProjects/ stays untracked — decided, don't re-propose.** Nested `.git`
  means a plain add records only a contentless gitlink stub, and committing real content
  would publish the user's TargetPlanner source through the public mirror on the next
  `main` push. Backup, if ever wanted, = push the fixture's own nested repo to a private
  remote. Keep until fat-router-lean + the B4 portfolio probe ship (it holds the real 24 KB
  router those need); recreatable-with-effort from real TP history after that.
- 2026-07-13 — **fat-router-lean backlog item refined** (disposition of the user's held
  q1.txt question, now deleted; source: ecological field finding 1 — both skill generations
  left a 24 KB router's glossary/contract weight in place, and the audit didn't placement-flag
  it). Two linked pieces, both gated on RED→GREEN: **(a) lean rule** — SETUP relocates
  off-charter router weight to charter-selected reference docs on encounter (glossary →
  DOMAIN.md; abbreviations-for-CLI-use are an authoring convention, squarely DOMAIN charter),
  plus one AUDIT clarifying clause making the router itself explicitly placement-audited.
  Leaning: content test ("reference content vs routing/gotchas") over a numeric size
  threshold, with the ~40 KB perf line as the *why*. Est. ~450–500k subagent tokens
  (SETUP 2+2 reps + narrow AUDIT probe; `harness/tidepool-fixture` + fat-router variant —
  not poisoned: rule derives from the TP ecological run, not TidePool). **(b) B4 amendment**
  — portfolio-shared DOMAIN.md at a container root (user's Astronomy-portfolio glossary
  idea): collides with shipped B4 ("router only; portfolio-level set is noise"), so it's a
  rule change with a single-sourcing design question (per-project DOMAIN.md cross-refs up?).
  Cheap probe first: run SETUP at `E:\Projects\Astronomy` and observe (expected:
  router-only per B4; old non-portfolio projects get B3 flag-and-skip lines — not a blocker).
- 2026-07-10 — **openspec archive prompts interactively** (third CLI gotcha, joins the
  2026-07-07 pair): `archive` asks "Proceed with spec updates?" and dies in a
  non-interactive shell ("User force closed the prompt", exit 1 — *after* printing
  "Task status: ✓ Complete"). Run `openspec archive <name> --yes`; keep judging by output
  text, never exit code.
- 2026-07-10 — **AUDIT worker-death hardening** → full provenance (field workflow ID, dead
  span, JSON-parsing-vs-schema-API mechanism, GREEN 2/2 detail): design doc § AUDIT
  worker-death hardening — 2026-07-10. Shipped: step 1 retry-once, step 3 coverage note, one
  mistakes bullet.
- 2026-07-10 — **first self-audit** (AUDIT on this repo: 4 rounds, 16 workers,
  Sonnet→Opus→Fable; 36 findings, zero code-contract violations). Lessons: (a)
  **running-commentary tense is the dominant staleness class** (17 of 18 design-doc flags) —
  "awaits / in-flight / queued" rots within days; write past-tense immediately or stamp a
  date. Systemic cure: the SETUP-spec survey is now an explicit dated derivation snapshot.
  (b) **Model diversity beat same-model reps**, exactly as the 2026-06-29 benchmark
  predicted — 17/9/10 new finds per tier, each catching what the prior tier's dry rounds
  missed. (c) **Mid-audit edits ripple** — adding VERIFICATION's third method rule made
  README's "two lessons" stale within the hour (caught by the loop, round 3). (d) `deploy.sh`
  was add/refresh-only — a renamed skill would have left a stale live copy; now
  marker-stamps + prunes.
- 2026-07-07 — **openspec CLI gotchas** (hit during the round-2 archive): (a) the spec
  validator requires SHALL/MUST on a requirement's **lead line** — put the normative verb in
  the first sentence, not after a "When…" clause; a requirement only gets validated when its
  file is *updated*, so offenders can hide in specs created by an earlier change. (b)
  `openspec archive` **exits 0 on validation abort** — check the output text, never the exit
  code, and don't chain it with `&&`.
