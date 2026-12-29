# VERIFICATION.md — how to verify a change

**Charter:** what to run to verify a skill change before merging/deploying. There is no
build or unit-test suite — verification is the RED/GREEN subagent harness against a fixture
project.

## RED/GREEN harness
TDD for documentation: **RED** (watch an *unguided* agent attempt the task and see how it
falls short) → write/edit the skill → **GREEN** (watch a guided agent comply) → REFACTOR.
Inject the candidate `SKILL.md` text into the test agents — the live Skill tool reads
`~/.claude/skills/`, so it only ever sees the deployed copy (normally `main`; see
`RELEASING.md`); this is what lets you test on `dev` without deploying.

Four method rules (the first two learned the hard way — provenance in
`docs/docs-architecture-design.md`; the third adopted 2026-07-10, first self-audit; the
fourth a recurring disclosure across the 2026-07-12/13 validation runs):
- **Validate on a project the skill was *not* derived from** — the source project is a
  poisoned fixture (already-conformant, or it literally contains the spec).
- **Disk-verify agent claims** — a validation pass once asserted a broken reference that
  `grep` showed was already fixed. Trust the disk, not the claim.
- **Downstream project state is never validation evidence** — consumer projects are the
  skills' *outputs*, not oracles: their existence/commits are checkable facts, their
  conformance is not. Field findings enter the spec only via RED→GREEN on a non-derived
  fixture.
- **Disclose the orchestrator-context leak** — the orchestrating session's own CLAUDE.md /
  router context leaks into every nested test agent's prompt. The bias is conservative for
  the GREEN-delta claim (RED gets convention vocabulary for free), so it doesn't invalidate
  results — but disclose it per run (per-run bias-direction analyses live in the dated
  arm/ecological/round-3 results docs).

## Test fixture — harness source + create-on-demand recipe
A **standing fixture source** lives at `harness/tidepool-fixture/` (round-3 synthetic:
cataloged planted defects + verified genuine drift; ground truth in
`harness/catalog-tidepool.md`, usage + derivation caveats in `harness/README.md`). Per-run
copies are still disposable: copy to scratch (`cp -r harness/tidepool-fixture
<scratch>/<name>`), `git init`, baseline marker commit.

The maintain skill's scripts get a script-level check, no subagent: `journal_index.py` on a
scratch copy of `harness/journal-index-fixture/NOTEBOOK/` must reproduce that fixture's
`INDEX.expected.md` byte for byte, and the sharpest regression for an indexer change is to
regenerate every existing `INDEX.md` in the portfolio (the HDL tree's) on copies and
diff old against new: no entry line may change but one the change names as written wrong
(2026-10-12, `rolled-index-titled-entries`; the comma lines of `rollover-reads-day-headings`,
2026-11-28).
`rollover.py` has `harness/rollover-fixture/check_rollover.py` (every case passes, exit 0; given
the path of an earlier commit's script, it runs on that),
and its sharpest regression is the same shape: the old and the new script dry-run and applied
on copies of every journal in the portfolio at 40/20, the rolled trees byte for byte
(2026-11-28, `rollover-splits-a-day`), or each difference explained by a decision of the change
(2026-12-29, `rollover-and-check-field-fixes`).
The audit skill's `chain_budget.py` has the same shape: `harness/chain-fixture/gen_chain_fixture.py`
writes a tree with exact sizes into scratch, and the script's output for its leaf must match
`harness/chain-fixture/chain.expected.txt` byte for byte (2026-10-12, `always-on-budget`).
The setup skill's `split_doc.py`, applied with `--today 2026-10-12 --lines
harness/split-fixture/lines.md` to a scratch copy of
`harness/tidepool-fixture-variants/fat-topics/ARCHITECTURE.md`, must leave
`harness/split-fixture/index.expected.md` as the index, and its parts' bodies after the
preamble must reconstruct the doc byte for byte (2026-10-12, `reference-doc-split`); its dry
run on that doc, run from the doc's directory, must print `harness/split-fixture/dryrun.expected.txt`
(the dated heading flagged, the stale lines listed, the line's form and the headings to
fill), and pointed at a doc whose `##` headings are dates it must refuse (2026-10-12,
`split-doc-field-fixes`). Applied (and then `--reindex`ed) on a copy of that doc converted to
CRLF, every file it writes must pass `harness/split-fixture/eol_check.py` (one ending per
file, no lone carriage return), and the output converted back must equal the LF run's but for
the sizes (2026-10-12, the EP7314600 adjudication). The apply must refuse, writing nothing, a
missing lines file, a heading with no line, a heading the doc lacks, a backticked term its
part lacks and a line past 320 characters; `--reindex` must keep every line, refresh a grown
part's size and list it for review, and refuse a new part until a lines file names it or a
renamed term until its line is fixed; `--check` must exit 0 on a fresh split and name each
stale finding otherwise, writing nothing; and `survey.py` and the audit skill's `scope.py`
must print the stale finding for an edited part (2026-11-10, `split-index-written-lines`).
`python harness/split-fixture/check_split.py [<scratch dir>]` runs every case in this
paragraph and prints one PASS or FAIL line each; `--write` regenerates the two expected
files from the current script first. Its `survey.py`, run on
baselined copies (the harness recipe) of the base TidePool, the reefstack root and the
`s8-field` variant with `--root <copy> --global none --memory none`, must print
`harness/survey-fixture/<name>.expected.txt` byte for byte (2026-10-12, `setup-tools-first`).
`python harness/survey-fixture/check_survey.py [<scratch dir>] [--skills <skills dir>]` builds the
copies, runs those three, and holds `--skip` to the same as `scope.py`'s below; since the audit hook
does not see what git does, the git commands the script started run again while listing the skipped
directory is denied, and git's warning is the sign that it went in (2026-12-29,
`setup-survey-skips-directories`).
The audit skill's `scope.py`, run the same way on baselined copies of the base TidePool, the
reefstack `audit-scope` variant from `PulseMonitor/` (`--root` the copy's root) and the
`fat-chain` root, must print `harness/scope-fixture/<name>.expected.txt` byte for byte
(2026-10-12, `audit-tools-first`). `python harness/scope-fixture/check_scope.py [<scratch dir>]
[--skills <skills dir>]` runs those three and the `--skip` cases (2026-12-29,
`audit-scope-skips-directories`): a skipped directory beside, beneath or linked into the launch
directory is neither listed nor opened nor named, the citations into one are counted, and a
`--skip` that cannot be honored or an unknown argument is refused with nothing listed. What the
script touched is read from an audit hook's log, never from its report, and the first case, with
no `--skip`, must find the retired sibling in that log. Never run `scope.py` in place on a
repository under a tree that holds an off-limits directory to compare versions: copy it to scratch. The maintain skill's `sweep.py` must print
`harness/sweep-fixture/<name>.expected.txt` byte for byte: the sources mode on copies of the
base TidePool and the `big-journal` and `fat-arch` variants, and `--check` on the three
crafted report fixtures there (`checked/`, `unchecked/`, `empty/`) run as the project
directory (2026-10-12, `maintain-tools-first`), and both modes on the `split-roadmap/` fixture
there, a split ROADMAP with two parts past the budget and the report's required lines in a
part (2026-11-29, `maintain-tools-field-fixes`). `python harness/sweep-fixture/check_sweep.py
[<scratch dir>] [--skills <skills dir>]` runs every sweep case in this sentence; the sources
mode reading a watermark slot that names no rolled file as stated and marking a split index
padded past the budget; the check printing `-> M14` once the part's split-job line is dropped
(the split's own note, Parts list and part headers never counted), reading a report's held
promotions from five crafted report forms (a held section saying none, a held section with
items, with and without the split-job line, a strict held line beside prose, prose alone), asking
for a split line only while a target the hold names is past its size on disk (seven crafted
projects), and refusing a listed part that is missing; the sources mode giving a journal of one day no
order; and `-h` and `--help` on `sweep.py`, `rollover.py`,
`journal_index.py` and `split_doc.py` (the usage on stdout, exit 0, nothing written), one PASS
or FAIL line each; `--skills` runs it on another copy of the skills tree, such as a `git
archive` of an earlier commit.

For tests the standing fixture can't serve (derivation caveat, or a different project
shape), create one on demand: copy a **pristine, skills-unmodified** project —
close-to-worst-case is best (missing/scattered docs, no router, drift) — to a scratch
location, and commit an empty marker commit ("SKILLS-TEST BASELINE") to name the baseline.
(The original rounds used a pristine TargetPlanner copy, since deleted; arms 1–2 used
FermCtl/TrailKit, which died with the Cowork container.)

A third source for at-scale tests: `TestProjects/` — copies of real projects (e.g. the 24 KB
TP router behind fat-router-lean), **untracked by design and never `git add`ed**: the copies
carry nested `.git` dirs (a plain add records only a contentless gitlink stub), and committing
real content would publish private project source through the public mirror on the next `main`
push. Hidden locally via `.git/info/exclude`; lifecycle + keep-until rationale: NOTEBOOK
2026-07-13/17.

**Reset contract** — restore baseline after every test run that mutated the tree:
```
git reset --hard <baseline-marker> && git clean -fd
```
**Gotcha:** the marker only *names* the baseline — `reset --hard` rewinds tracked files but
leaves behind any **untracked** files a skill dropped in, so the `git clean -fd` is
mandatory, not optional.
