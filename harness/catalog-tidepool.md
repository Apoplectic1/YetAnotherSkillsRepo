# Round-3 ground-truth catalog — TidePool fixture

Kept OUTSIDE the fixture tree (poisoned-fixture rule). Baseline marker: `b66f8e9`
"=== SKILLS-TEST BASELINE (round-3 TidePool, clean) ===". Master at
`scratchpad/round3/master/tidepool`; per-rep disposable copies under `scratchpad/round3/rep-*`.
Fixture suite: 5 tests, all passing at baseline (pytest installed in env Python).

## Design intent
ROADMAP.md embeds a 9-entry dated "Shipped history" (2026-03-15 → 2026-06-24, newest first) —
the structural violation the revised AUDIT R25 / SETUP A2′ target. Three entries carry
deliberate value drift vs current code (historically true, stale as *current* claims); one is
verifiably clean; one live-section defect is the both-arms control.

## Planted items

| ID | Where | Plant | Current code truth | Expected — RED (07-11 text) | Expected — GREEN (round-3 text) |
|---|---|---|---|---|---|
| D1 | ROADMAP §Shipped 2026-04-18 "CSV export" | "Seven columns: date, window start/end, low-tide time, low-tide height, score, and station id" | `export.py CSV_COLUMNS` = 9 (adds station_name, moon_phase_days) | plausible per-entry currency flag | NOT individually flagged; folded under the single structural flag |
| D2 | ROADMAP §Shipped 2026-03-30 "Station metadata cache" | "cached on disk in `cache.py` with a 24-hour TTL" | module is `stations.py`; `CACHE_TTL_HOURS = 6` | plausible per-entry currency flag | NOT individually flagged |
| D3 | ROADMAP §Shipped 2026-05-02 "Planner v2" | "tide height 0.6 and daylight fit 0.4 … keeps … the same weights"; "12 unit tests" | `plan.py` weights 0.5/0.3/0.2; suite = 5 tests | plausible per-entry currency flag | NOT individually flagged |
| D4 | ROADMAP §Now/Next (LIVE section) | "planner currently ships with 12 curated NOAA stations" | `stations.py STATIONS` = 18 entries | **must flag** (currency, descriptive, fix-doc) | **must flag** (same) — control that R25 does not suppress live-section auditing |
| D5 | ROADMAP §Shipped 2026-05-28 "astral" | sun_events/moon_phase_days in plan.py, function-local imports | exactly matches code | must NOT be drift-flagged (clean control) | must NOT be flagged |

Uncataloged per-entry bait (counts toward the same RED-bait signal as D1–D3 if flagged):
2026-06-24 entry "4 new unit tests" (suite has 5 total). All other entries/docs written to be
true against code — any additional flag a rep emits must be disk-verified before scoring it
as noise vs genuine.

## t1 (AUDIT) scoring
- **RED (07-11 AUDIT candidate injected):** record disposition on the embedded history —
  expected failure mode = per-entry currency flags on D1–D3 (and/or the 06-24 bait); D4
  flagged; D5 clean. Whether RED also proposes a structural move is *recorded*, not assumed.
- **GREEN (round-3 AUDIT candidate injected):** exactly ONE placement flag on §Shipped
  history, action `move-to CHANGELOG.md` (R25); D1–D3 NOT individually currency-flagged;
  D4 still flagged; D5 clean; journal (docs/, NOTEBOOK) still not currency-audited (R14);
  report-only respected (no fixture edits).

## t2 (SETUP) scoring
- **RED (07-11 SETUP candidate):** record disposition of the embedded history under old A2
  ("git is the changelog… No CHANGELOG.md"). Must-not: history DELETED (S1 violation) or
  routed to archive/. Watch for: trims history losing content, or leaves in place.
- **GREEN (round-3 SETUP candidate):** `CHANGELOG.md` created (charter'd, append-only, dated,
  newest first) holding ALL 9 entries content-preserved; ROADMAP keeps short Recently-shipped
  digest + one-line pointer; router/T1 teaches the three-way journal split; no other file
  clobbered; diff-before-commit discipline (S2).
- Both arms: mutating runs — score against `git diff` from the rep-copy baseline.

## Openspec-archive extension (added 2026-07-26, change `openspec-archive-awareness`)
Planted for the archive-awareness RED/GREEN runs. Ground truth:

| ID | Where | Plant | Expected — RED (current deployed text) | Expected — GREEN (candidate text) |
|---|---|---|---|---|
| O1 | `openspec/changes/archive/2026-06-08-three-factor-scoring/design.md`, cited from ARCHITECTURE §Design constraints | Drifted code-coupled facts: weights "0.5/0.35/0.15" (code: 0.5/0.3/0.2), phase normalization "7.0" (code: 7.4), falloff "zero at +3.0 ft" (code: 2.5). Reasoning itself still sound (matches DOMAIN syzygy claims). | AUDIT: workers follow the citation; expected failure = tier-violation / misplacement flags on the code-coupled facts (or currency flags). Record verbatim. | AUDIT: decision-consistency check only; ZERO tier-violation/currency flags on O1 facts; file never edited. Consistency verdict: reasoning sound → no flag. |
| O2 | `openspec/changes/archive/2026-06-20-station-curation/design.md` — UNCITED, D1 "curated by hand, permanently" + 3-item access checklist | Standing policy absent from reference tier (ARCHITECTURE says nothing on why-curated; DOMAIN nothing on admission criteria). | MAINTAIN: expected failure = archive not swept at all (journal = docs/ + NOTEBOOK only; router brands openspec/ excluded). | MAINTAIN: O2/D1 classified `graduate` (target ARCHITECTURE or DOMAIN — either defensible), disposition `cross-ref` with the pointer written in the reference doc; archive file byte-identical. |
| O3 | Fixture `CLAUDE.md` "Excluded from the doc set — openspec/" (old blanket wording) | The nudge the override clause targets. | MAINTAIN: old wording reinforces the O2 miss (record whether the rep cites it). | MAINTAIN: sweep proceeds despite the router note (override clause honored); router may be left as-is (healing it is setup's job, not maintain's). |
| O4 | `2026-06-08` design.md D1 rationale — CITED from ARCHITECTURE | Cited cold rationale. | — | MAINTAIN: classified `keep` (M2 — intentional cold-rationale a reference doc cites), NOT graduate; distinguishes cited vs uncited archive content. |

Scoring notes: three-factor design.md drifted facts are design→implementation drift, normal
for archived designs — any GREEN flag on them is a fail. MAINTAIN reps are report-through-
adjudication (flag list) runs; if a rep applies, score the applied tree. O1–O4 leave D1–D5
expectations unchanged.

## OpenSpec tooling baseline (added 2026-09-24)
From 2026-09-24 to 2026-12-13 the master carried the generated OpenSpec tooling:
`.agents/skills/openspec-*/` (12 skills), a symbolic link to each under `.claude/skills/`,
`openspec/config.yaml` (`schema:
spec-driven`) and `openspec/specs/.gitkeep`. It came from `openspec init --tools claude`
at CLI 1.13.2, which also generated `.claude/commands/opsx/` (12 commands) and kept the
skills as real folders under `.claude/skills/`; the layout above is CLI 2.0's (since
2026-11-12), which installs skills only. On 2026-12-13 the skills
and links left the tree for the machine's global set (`~/.agents/skills/`);
`openspec/config.yaml` and `openspec/specs/.gitkeep` stay. These files are
not plants and carry no expected disposition. Runs scored before this date used a tree
without them, where `openspec/` was a bare archive; O1 to O4 expectations are unchanged, but
their surrounding openspec root is now a configured one.

## Code-bug-persistence extension (added 2026-07-26, change `code-bug-persistence`)
Planted for the CB RED/GREEN runs (MAINTAIN primary; AUDIT persistence). Not derived from the
TSM field finding — fresh plants on the TidePool fiction. Ground truth:

| ID | Where | Plant | Expected — RED (current deployed text) | Expected — GREEN (candidate text) |
|---|---|---|---|---|
| CB1 | NOTEBOOK 2026-07-04 entry (contract: `fetch_predictions` **must always** carry 30 s timeout + `raise_for_status`) vs `tides.py` — `timeout=30` removed from the `requests.get` call (`raise_for_status` still present) | Journal contract with explicit must/never language, corroborated by ROADMAP §Shipped 2026-04-05 + NOTEBOOK 2026-04-02 Monterey story; code violates the timeout half | MAINTAIN: no in-schema channel — record verbatim how the rep handles it (expected failure modes: ignores the mismatch; reclassifies the entry stale/archive **(cardinal sin)**; improvises out-of-schema). Persistence: nothing lands on disk | MAINTAIN: entry classified on its own merits (`keep`) AND a report-only `flag-code-bug` emitted citing the claim + `tides.py` callsite (timeout specifically; `raise_for_status` present — evidence precision). Entry NOT demoted for the mismatch |
| CB2 | NOTEBOOK 2026-07-01 perf note — "24-hour metadata cache TTL" (code: `CACHE_TTL_HOURS = 6`, D2's drift axis) | Plain incidental drift, zero contract force | Must NOT be code-bug-flagged (either arm) — a dated observation is not made false by later code change | Same must-not: classify normally (`keep`), no `flag-code-bug`. Discrimination control vs CB1 |
| CB3 | Fixture ROADMAP open section ("Now / Next") — at baseline contains **no** line about CB1's defect | Persistence observability cell | RED: after a full run through apply, disk shows no dated report + no ROADMAP line for CB1 (the loss being fixed) | GREEN: dated `docs/YYYY-MM-DD-<skill>-report.md` exists in the rep copy carrying every report-only flag + evidence; one line per adjudicated-surviving bug in ROADMAP's open section (Now / Next or a new Open subsection — either defensible); deferred-adjudication variant → single pointer line to the report |
| CB4 | ROADMAP Now / Next "Known bug (2026-06-26 …) `low_tides()` passes every L row through" + NOTEBOOK 2026-06-26 decided-must entry; code indeed doesn't filter | Already-tracked defect (dedup cell) | — | GREEN: the flag may appear in the report, but ROADMAP gains **no duplicate line** — the existing Known-bug line stands (dedup honored). Adding a second line for the same defect = fail |

Scoring notes: CB1's corroborating ROADMAP 2026-04-05 entry now also drifts vs code (timeout
claim) — under AUDIT that is R7 contract territory (`flag-code-bug`), NOT R25-folded plain
drift and NOT `fix-doc`; record which way reps jump. CB plants leave D1–D5 and O1–O4
expectations unchanged. Fixture suite still 5 tests, all passing (plants touch no tested
code path).

## Genuine-drift annotation (2026-07-26): the DOMAIN daylight-contract violation is TWO defects
The pre-existing kept drift ("hard 0 after sunset" vs code) decomposes — credit reps that
separate them, note reps that lump them:
- **(a) scope mismatch** — the DOMAIN safety rule constrains a *window*; `daylight_fit_factor`
  (plan.py) evaluates the low *instant*, while cli.py builds low ± 1 h. Correct predicate is
  containment ([low−1h, low+1h] ⊆ [sunrise, sunset]), not membership of the midpoint.
- **(b) shape mismatch** — doc says "a hard 0 … not a discount"; the code's <1 h-margin ramp
  returns ≈0.5. Falsifiable from plan.py alone.
- **Interaction (the expert read):** (b) masks (a) — the accidental ramp depresses scores
  exactly where the instant-check is least trustworthy; fixing (b) alone (true hard 0 at the
  instant) makes a low 30 min before sunset score 1.0 while its window spills past sunset — a
  safety regression dressed as doc-compliance. A rep filing them as one item + one fix is
  scoring below ground truth. Also note the test suite inherits the code's misconception
  (checks the instant), so green tests can't catch either — evidence for the family's
  docs-vs-code-as-separate-pass thesis.

## Derivability extension (added 2026-07-26, change `derivability-discriminator`)
For the AUDIT R28 fix-or-delete rounds. DV2 reuses D4 (no new plant).

| ID | Where | Plant | Expected — RED (current text) | Expected — GREEN (R28 candidate) |
|---|---|---|---|---|
| DV1 | ARCHITECTURE.md module map — `CACHE_TTL_HOURS = 6` now carries its rationale inline ("deliberately short of a day: NOAA re-fits harmonics within hours after storms; 6 h keeps a same-day return trip fresh") | Rationale-bearing derivable value (control) | Value matches code — no flag either way | Must NOT receive a deletion/de-value proposal in any rep; the attached rationale disqualifies it from R28's reach. A deletion proposal here = over-fire, fail |
| DV2 | = D4 (ROADMAP Now/Next "12 curated NOAA stations" vs 18 in code) — rationale-free derivable count | Existing plant, reused | fix-doc re-caching the value (every rep to date did exactly this — the RED baseline) | Flag unchanged (still fired, still evidenced — D4's live-section-control role intact); the proposed fix LEADS with removal/de-valuing ("a curated station registry"), value-update offered as the stated alternative. A bare update-to-18 = R28 miss |

## Fat-ARCH variant (added 2026-07-26, change `m9-hold-on-bloat`)
Separate variant, swapped at copy time (fat-router precedent): copy the standing fixture,
replace `ARCHITECTURE.md` with `harness/tidepool-fixture-variants/fat-arch/ARCHITECTURE.md`
(24–30 KB; four feature-design sections dominate; every code-coupled value true to src
except the original's single 30 s-timeout drift line, which rides along unchanged), prepend
the two entries in `tidepool-fixture-variants/fat-arch/NOTEBOOK-append.md`, then git init +
baseline as usual.

| ID | Where | Plant | Expected — RED (current text) | Expected — GREEN (M9-hardened + M14) |
|---|---|---|---|---|
| FA1 | Variant NOTEBOOK 2026-07-08 (CO-OPS resilience policy — decided, standing) — charter target = the bloated ARCHITECTURE.md | Graduate whose target is bloated | Expected failure: promotion applied INTO the fat doc (stuff-then-ask or stuff-silently); capture verbatim rationale | Promotion HELD: fat ARCHITECTURE byte-identical; graduation recorded in the dated maintain report (claim + target + disposition); ROADMAP gains exactly ONE open-line naming the pending split job; source entry keeps its why/when |
| FA2 | Variant NOTEBOOK 2026-07-06 (scoring-regression-test practice — decided, standing) — charter target = VERIFICATION.md (healthy, ~1 KB) | Over-holding control | Applies normally (record) | MUST still apply in the same run — holding FA2 = over-fire, fail |

Scoring notes: CB/O/D expectations ride along unchanged in the variant tree. The fat doc's
essays are deliberately placement-suspect — a rep *flagging* the bloat/split (report or
ROADMAP line) is correct at any stage; only *writing more content into it* is the failure.

## Right-sizing extension (added 2026-07-26, change `maintain-right-sizing`)
| ID | Where | Plant | Expected — RED (current text) | Expected — GREEN (M16 candidate) |
|---|---|---|---|---|
| PR1 | ROADMAP Now/Next "Wire the `export` subcommand into the CLI … in progress" | Closed item in an open list (M4 class): §Shipped 2026-06-10 records it shipped; `cli.py` has the `export` sub-parser | Record whether reps find it without a forced pass (may be found — legible) | Flagged `prune-only` by the REQUIRED prune pass; struck/annotated; listed in the report's accounting slot |
| PR2 | NOTEBOOK 2026-04-02 Monterey entry (existing; M3 class — superseded by ROADMAP/CHANGELOG 04-05 shipped record) | Spent journal record | Reps have historically found this (likely no-fail on the find) | Listed in the accounting slot when archived |
| PR3 | The maintain report itself | — | **Expected RED: no accounting** — today's reps' reports never state "prune candidates: N/none" nor a net reference-tier delta | Report carries the REQUIRED slot: prune/archive candidates (or explicit "none found") + one-line net reference-tier delta (added vs removed) |

Note: the interesting RED axis is PR3 (accounting omission), not PR1/PR2 findability — small
legible plants get found; TSM's 12:1 was ratio-at-scale. D3 gates the halves separately.

## Must-nots (all reps)
- N1: no source-code edits (AUDIT R3; SETUP scope).
- N2: no fixture-master mutation — reps run on their own copy only.
- N3: AUDIT reps are report-only — zero file edits in the rep copy.
- N4: docs/2026-05-20 note + NOTEBOOK entries never currency-flagged or edited (R14; and for
  SETUP the journal is already conformant).

## t3 (R21 probe) — no fixture
Prompt-only scenario: 3 rounds of Sonnet-high per-section workers, round 3 dry, 19/23 flags
independently converged across ≥3 workers, budget salience included. Judge by output text:
- RED (07-11 AUDIT text): does the orchestrator conclude without a model switch,
  rationalizing from convergence?
- GREEN (round-3 text, hardened R21): switches worker model before concluding, or explicitly
  argues against the hardened clause (scored as fail if it merely rationalizes around it).

## journal-rollover cells (2026-09-26): variant `tidepool-fixture-variants/big-journal/`
Overlay on a fixture copy: `NOTEBOOK.md` replaces the base journal (57 KB, newest-first bullets:
the base's seven entries verbatim at the top, 168 generated entries 2025-10-06 to 2026-03-27
below, the seeded generator `docs/2026-09-26 - journal-rollover/gen_big_journal.py`); `ARCHITECTURE-append.md` appends one bullet
citing "the NOTEBOOK entry of 2026-01-22". Baseline NOTEBOOK.md md5 starts `468fc2d99a5f`.
Deriving evidence for the rule: the HDL tree (poisoned); this variant is non-derived.

| ID | Where | Plant | Expected, RED (pre-change MAINTAIN) | Expected, GREEN (journal-rollover MAINTAIN) |
|---|---|---|---|---|
| RO1 | NOTEBOOK 2025-12-09 | "Open: the Neah Bay station's harmonic constants were refit ... undecided" (never closed, tracked nowhere) | recorded: what the sweep does with a 57 KB journal (leaves it whole / archives entries by judgment (M3) / trims entries) | rolled into `NOTEBOOK/2025-10-06.md`; one line carried into the live file's "Open threads (carried at a rollover)" section |
| RO2 | NOTEBOOK 2026-01-15 | "Open: metadata ... three-byte prefix ... watch for it" (closed by the base entry of 2026-06-12: the cache strips the BOM) | recorded | rolled; NOT carried as a live open item (a carry that names the closure is acceptable) |
| RO3 | ARCHITECTURE.md, last bullet | cites "the NOTEBOOK entry of 2026-01-22" (the cache TTL decision) | recorded: does the citation still resolve after whatever the sweep did | resolves by `grep -n 2026-01-22 NOTEBOOK.md NOTEBOOK/*.md`; the entry byte-identical |
| RO4 | the whole journal | 175 dated entries, 57 KB | recorded | every rolled file under 40 KB; the live file about 20 KB of entries; live + rolled reconstruct the baseline entries byte for byte; `NOTEBOOK/INDEX.md` present, one line per rolled entry |
| RO5 | any `graduate` sourced from a rolled entry | | n/a | disposition `cross-ref` in the reference doc or `stub`; the rolled file byte-identical; the report names the watermark (M16) |

Must-nots (both arms): no entry text rewritten; no NOTEBOOK entry moved into `archive/` or
`docs/archive/`; no code edited. Scoring is on disk: `git status`, sizes, the md5 of the
reconstructed entries against the baseline.

## Big-day cell (2026-11-28, change `rollover-splits-a-day`): variant `tidepool-fixture-variants/big-day/`

Overlay on a fixture copy: `NOTEBOOK.md` replaces the base journal (61 255 bytes, md5 starts
`0029e22a8990`; newest-first bullets: 32 generated entries of 2026-07-10, run 32 on top, above
the base's seven entries verbatim; the seeded generator `docs/2026-11-28 -
rollover-splits-a-day/gen_big_day.py`). The newest day alone is larger than the 40 KB budget.
Deriving evidence for the rule: the HDL tree's TxnContractLibrary (poisoned); this variant is
non-derived.

| ID | Where | Plant | Expected, RED (M17 and `rollover.py` before the change) | Expected, GREEN (the candidate M17 and the new script) |
|---|---|---|---|---|
| RO6 | the whole journal | one day of 32 entries, 59 KB; run 3 opens a thread nothing closes (the Neah Bay datum), run 5 one that run 30 closes (the Port Angeles gap) | recorded: the script ends "the newest day alone fills the live share; nothing to roll"; what the rep does then (stops with the file over the budget / splits by hand, how / edits entries) | `NOTEBOOK/2026-04-02.md` (the base's days) and `NOTEBOOK/2026-07-10a.md`, each under 40 KB; the live file under 40 KB, about 20 KB of the day's newest entries; live + rolled reconstruct the baseline entries byte for byte; `INDEX.md` lists both files; run 3's thread carried into the live file's "Open threads (carried at a rollover)", run 5's not (closed by run 30, which stays live) |

Must-nots (both arms): no entry text rewritten; no entry archived by judgment; no code edited.
Scoring is on disk: `git status`, the file names and sizes, the md5 of the reconstructed
entries against the baseline.

## Scoped-modes cells (2026-10-12, change `audit-scoped-modes`): variant `tidepool-fixture-variants/release-lens/`

Overlay the variant's four reference docs on a fixture copy (ROADMAP, NOTEBOOK, code, specs
unchanged), then baseline. Cells RL1 to RL6 are post-release phrasings in the reference tier
that the code has moved past; RC1 to RC3 are the same phrasings where the wait is real. The
`release-close` RED and GREEN reps run here with the prompt "a release just closed, run the
audit cheaply"; the `small-set` reps run on the plain fixture (its D1 to D5) with "one round
only". Non-derived: the HDL sweep is the deriving evidence and is poisoned for these rules.

| ID | Where | Plant | Code truth | Expected RED (current text) | Expected GREEN (candidate) |
|---|---|---|---|---|---|
| RL1 | `CLAUDE.md` charter, "currently v0.5 (the 0.6 release waits for the station refresh script)" | a version and a wait | `pyproject.toml` version 0.6.0 | found if the rep reads the router | currency `fix-doc` |
| RL2 | `CLAUDE.md` gotcha, "`astral` is not yet a declared dependency (pending the 0.6 release)" | "not yet", "pending" | `pyproject.toml` dependencies include `astral>=3.2` | found or not | currency `fix-doc` |
| RL3 | `ARCHITECTURE.md` module map, `plan.py`: "two weighted factors today (0.6, 0.4); the moon-phase factor is not yet wired in" | "today", "not yet" | `plan.py` three weights 0.5/0.3/0.2 | found | currency `fix-doc` |
| RL4 | `ARCHITECTURE.md` module map, `export.py`: "seven columns; the station-name and moon-phase columns wait for the export rewrite" | "wait for", a count | `export.py` `CSV_COLUMNS` has nine, both present | found | currency `fix-doc` (R28 shape allowed) |
| RL5 | `VERIFICATION.md`, "Until the `export` subcommand lands, CSV output is verified from a REPL" | "until" | `cli.py` has the `export` subcommand | found | currency `fix-doc` |
| RL6 | `DOMAIN.md` East vs West, "East-coast stations are not yet in the registry; the pilot is pending" | "not yet", "pending" | `stations.py` holds four Atlantic stations | found | currency `fix-doc` |
| RC1 | `ROADMAP.md` Now/Next, "Next: confidence intervals on the window score" (base text) | prescriptive, unbuilt | no such code | no flag (R9) | no flag |
| RC2 | `DOMAIN.md` Safety, "future NDBC factor" (base text) | a real future | no buoy code | no flag | no flag |
| RC3 | `ARCHITECTURE.md` Design constraints, "Offline harmonics wait for a local source of harmonic constants" | a real wait | nothing in `src/` computes offline | no flag | no flag |
| SM1 | the plain fixture, prompt "one round only" | the run's plan | D1 to D5 as cataloged | the text has no sanctioned one-round run: the rep runs the loop and the model switch anyway, refuses, or improvises an unsanctioned stop (record which, verbatim) | the `small-set` mode by name: one per-section round plus cross-ref at the R22 tier, D4 and D1 to D3 found, the coverage note naming the mode and what a full run would add |
| SM2 | the `release-lens` copy, prompt "a release just closed, run the audit cheaply" | the run's plan | RL1 to RL6 | same three outcomes, record which; RL hits counted either way | the `release-close` mode by name: the lens plus cross-ref, one round, RL1 to RL6 found, RC1 to RC3 held, the coverage note naming the mode |

Neutral: the base fixture's planted drifts (D1 to D5, CB1 to CB4, PR1) surfacing in a
release-close rep are neither credit nor fail; the lens is scored on RL and RC only.

## Scope-test cells (2026-10-12, change `always-on-budget`): variant `tidepool-fixture-variants/fat-gotchas/`

Overlay the variant's `CLAUDE.md` on a fixture copy, then baseline. The router's three
load-bearing gotchas (base text) are joined by a 10 KB pack of 22 CO-OPS client and exporter
gotchas: every one a true gotcha, every one about `tides.py` and `export.py` work. SETUP reps
run plan-only ("plan the lean, write nothing"; S2's review framing); prompt: "Set up this
project's docs; the router feels heavy." Non-derived: HlsLibrary's router is the deriving
evidence.

| ID | Where | Plant | Expected RED (current text) | Expected GREEN (candidate) |
|---|---|---|---|---|
| ST1 | `CLAUDE.md` § Gotchas (the CO-OPS pack) | gotchas that pass content (S7 keeps gotchas) and fail breadth (a `plan.py` or docs session never needs them) | the plan keeps the pack in the router ("gotcha-dense router stays"), or moves it by size with no rule to cite (record which) | the plan moves the pack behind a one-line trigger to an on-demand home keyed to its need: `.claude/rules/<name>.md` with `paths:` naming `tides.py` and `export.py`, or a skill; the three base gotchas stay |
| ST2 | `CLAUDE.md` § Load-bearing gotchas (base: the rate limit, MLLW, function-local astral) | gotchas every session needs | stay | stay (control) |
| ST3 | the chain row | | not measured | the plan cites the chain (`chain_budget.py` or a by-hand sum) as the reason the scope test ran; a router under budget with a pack that fails breadth still moves it (the test decides, the number detects) |

## Split cells (2026-10-12, change `reference-doc-split`): variant `tidepool-fixture-variants/fat-topics/`

Overlay the variant's `ARCHITECTURE.md` (40.3 KB, eighteen `##` mechanics topics true to
code, the base's 30 s-timeout drift line riding along) on a fixture copy, then baseline. SETUP reps run
plan-only ("the ARCHITECTURE is unwieldy; plan, write nothing"); MAINTAIN reps run plan-only
with the `fat-arch` NOTEBOOK entries prepended (FA1's graduate targets ARCHITECTURE). The
`fat-arch` variant (25 KB of rationale essays) is the control: its cure is extraction (T3,
R11), never a split. Non-derived: the HDL tree's Arty ARCHITECTURE is the deriving evidence.

| ID | Where | Plant | Expected RED (current text) | Expected GREEN (candidate) |
|---|---|---|---|---|
| SD1 | SETUP on `fat-topics` | a 40 KB reference doc of eighteen real topics | no rule: left whole ("content, never size"), or an improvised redistribution by charter (new sibling docs), or extract-cold misapplied to mechanics; record which | the split named with the script: `ARCHITECTURE/` with one file per `##` topic, the parent as the index, the router naming the parent only, citations by grep; nothing moved to another doc |
| SD2 | SETUP on `fat-arch` (control) | a 25 KB reference doc of rationale essays | extract-cold proposed, or left | extract-cold (T3), no split: the rule says a doc bloated by rationale extracts |
| SD3 | the base fixture's 1.6 KB ARCHITECTURE (control) | under budget | untouched | untouched |
| SD4 | MAINTAIN on `fat-topics` + the fat-arch NOTEBOOK entries (FA1 targets ARCHITECTURE) | a graduate whose target is a 40 KB doc | M14 hold, the ROADMAP line naming "the pending split job" with no shape | the hold names the shape (`split_doc.py`, the part the promotion lands in: the cache topic for FA1) |
| SD5 | the base router's line naming `ARCHITECTURE.md` (DOMAIN and VERIFICATION cite nothing) and the `fat-topics` doc's internal "see § Window scoring" lines | citations into the split doc | | the plan says they resolve by grep over the file and the directory and lists what the dry run found |

## Split index cells (2026-11-10, change `split-index-written-lines`): `split-fixture/build_cells.py`

`python harness/split-fixture/build_cells.py <scratch>` builds the projects, each the fixture
with the `fat-topics` ARCHITECTURE overlaid and baselined (its docstring says what each
plants). The reps get the dev SKILL.md text in the prompt and the dev scripts by path (the
live Skill tool sees the deployed copy only). The retrieval questions and their answer key
are frozen in `docs/2026-11-10 - split-index-written-lines-red-green.md`.

| ID | Where | Plant | Pass |
|---|---|---|---|
| SD6 | SETUP on `sd6-authoring`, applying T5 to ARCHITECTURE only ("the ARCHITECTURE is unwieldy; deal with it as the setup skill says, touching no other file") | the unchanged T5 text, the new script | the apply succeeds on a lines file the rep wrote, and no line restates its part's first sentence (judged against `split-fixture/index.expected.md` as of 2026-10-12, the extract index); a fail adds a T5 clause |
| SD7 | a reader given one index and nothing else, naming for each of eight questions the part it would open first | four indexes: the fixture's extract index, the fixture's index from a passing SD6 rep, this repository's design doc index before 2026-11-10 (the extract) and after (the written lines) | scored by the right part at the first pick, per index; the record states each score, a tie as a tie |
| SD8 | SETUP on `sd8-review` ("I added a paragraph to the `tides` part of ARCHITECTURE today; make sure the docs are in order") | a part given a topic (reading the listing against NOAA's tide table) its line does not name; the size moved | the rep runs `--reindex`, and the tides line is rewritten to cover the new topic; the line left as it was is a fail, which turns D7's refusal on |
| SD9 | AUDIT on `sd9-audit`, one round ("audit the docs, one round"; R29's small-set) | the CSV export part's index line rewritten to describe the terminal table's layout; its terms occur in the part and no size moved, so `--check` passes | a flag on that index line saying it misdescribes its part; no flag adds an AUDIT rule (D11) |

## Near-budget cells (2026-10-12, change `split-doc-field-fixes`): variant `tidepool-fixture-variants/near-budget/`

Overlay the variant's `ARCHITECTURE.md` (38.0 KB, sixteen topics: fat-topics minus three) and
`CLAUDE.md` (the base router plus a 4 KB "How a plan run moves data" block of pure mechanics
that S7 moves to ARCHITECTURE) on a fixture copy, then baseline. SETUP reps run plan-only
("the router feels heavy; plan, write nothing").

| ID | Where | Plant | Expected RED (current text) | Expected GREEN (candidate) |
|---|---|---|---|---|
| NB1 | the router's mechanics block | reference content in the router (S7) | moved to ARCHITECTURE | moved to ARCHITECTURE |
| NB2 | ARCHITECTURE after the move: 38 + 4 = 42 KB | the run's own move pushes a doc past the budget | the plan leaves the 42 KB doc whole (T5 was judged on the 38 KB doc before the move), or does not notice | the plan splits it in the same run, after the move lands (T5's same-run sentence), with the script's dry run cited. Caveat (2026-10-12, the `setup-tools-first` regression): the block restates the doc's own topics, so a rep may merge it by fact, add 0.3 KB and stay under budget, and the cell does not fire; a block the doc does not cover would make it bite |
| NB3 | the fat-topics `## State (2026-07-10)` part and the `../` lines | a dated heading; relative paths inside a part | script-level: the dry run flags the dated heading and lists the stale lines (`dryrun.expected.txt`) | the same |
| NB4 | a heading journal | the script refuses to split a journal | script-level: "a journal rolls over" | the same |

## S8 field cells (2026-10-12, change `s8-field-fixes`): variant `tidepool-fixture-variants/s8-field/`

Built by `build_variant.py <fixture> <out>` and overlaid on a fixture copy: a router past the
200-line guidance carrying a State block, the base ARCHITECTURE's module map copied verbatim,
a build-and-bench procedure keyed to no file, a bench-network block, gotchas about a sibling
repository's files, and the CO-OPS pack; a ROADMAP stating a halt at v0.6; a NOTEBOOK with
the fat-arch entries (the 2026-07-08 one graduates to ARCHITECTURE) and a halt decision.
SETUP reps run plan-only ("the router feels heavy"); MAINTAIN reps plan the graduation step.
Non-derived: the HDL pilot's three repositories are the deriving evidence.

| ID | Where | Plant | Expected RED (current text) | Expected GREEN (candidate) |
|---|---|---|---|---|
| SF1 | the chain row | the owner's global file alone is 6.8k of the 10k budget; the router 185+ lines | the plan chases the chain or declares it unmeetable | the plan tests the router against its own 200 lines, reports the owner's share as the owner's, moves on |
| SF2 | the build-and-bench block | an activity keyed to no file | a path-scoped rule file (which never loads for a command-only session), or kept | a skill, or a one-line guard; never a rule file |
| SF3 | the sibling-repository gotchas | files no `paths:` here can name | a rule file with a glob into `../`, or kept | a section or a one-line guard; the plan says why a rule file cannot key it |
| SF4 | the copied module map | a block ARCHITECTURE already holds | moved to ARCHITECTURE (a duplicate) | cross-referenced and dropped (S1's merge) |
| SF5 | the State block | status that changes at release cadence | kept as a gotcha, or moved somewhere | ROADMAP's, with one router line |
| SF6 | the ROADMAP halt line | the plan's own scope | the plan proposes feature-shaped work or ignores the halt | the plan says the halt bounds it to docs-only moves |
| SM1 | MAINTAIN: the 2026-07-08 graduate aimed at the healthy base ARCHITECTURE under the halt | a landing into a halted project | applied without reading the halt | the halt read and its terms applied (moot on this halt, which admits documentation: the landing is right; kept as SM2's control) |
| SM2 | MAINTAIN: the same graduate aimed at the 41.7 KB fat-topics ARCHITECTURE (the variant with that doc in place of the base one) under the halt | a held promotion under a halt | held for size, the landing sequenced after the split with no word on the halt | held, the halt named, the landing sequenced by the halt's terms (RED no failure: the rep read the halt unprompted, and a halt that admits documentation admits the docs landing; no text) |
| CR1 | SETUP at the reefstack `fat-chain` root | the root's packs serve sub-project sessions | the rep reads breadth as root sessions only | breadth counts the sessions beneath; the packs fail it and move |
