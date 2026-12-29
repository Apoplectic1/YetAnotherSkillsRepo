# ARCHITECTURE.md — how this project works

**Charter:** subsystem mechanics — repo layout, the skill family's structure, and the
dev→deploy pipeline. Read before changing structure or adding a skill. The full design
rationale (tier model, anti-staleness principles, RED/GREEN provenance) is the canonical
design doc: `docs/docs-architecture-design.md`.

## Layout
- `skills/<name>/SKILL.md` — one directory per skill; the SKILL.md *is* the product.
  `docs-architecture-maintain/` also carries `rollover.py` and `journal_index.py` (the
  journal rollover, M17) and `sweep.py` (the sweep's sources and budgets before the run, the
  report read back after it), deployed with it; `docs-architecture-audit/` carries
  `chain_budget.py` (the always-on chain, R30) and `scope.py` (the scope step: what is in
  and out with its rule, the chain row, the structural findings, the cross-reference seed,
  the release-close lens; it looks for an unresolved path in the sibling repositories, and
  `--skip <dir>` keeps every walk, citation and link of it out of a directory that is off
  limits; it runs `chain_budget.py` beside it and the setup skill's
  `split_doc.py --check`), and `docs-architecture-setup/` carries
  `split_doc.py` (the reference-doc split, T5: the parts, the index with a written line per
  part, `--reindex`, and `--check`, the stale-index test) and `survey.py` (the survey step:
  one line per finding with the rule it keys; `--skip <dir>` as in `scope.py`, held to the git
  it runs too; it runs `split_doc.py --check` beside it and
  `chain_budget.py` from beside the audit skill, so the two skills deploy side by side); the
  pilot's copies under
  `docs/2026-09-26 - journal-rollover/` are the frozen record of the first run.
- `docs/` — journal (dated records) + the canonical design doc (its index, with the parts in
  `docs/docs-architecture-design/`) + benchmark data
  (`docs/audit-benchmark/` — scripts, sweeps, raw workflow outputs behind the 2026-06-29 note);
  spent dated records move to `docs/archive/` (MAINTAIN's archive disposition).
- `deploy.sh` — copies `skills/*/` → `~/.claude/skills/`, marker-stamps each copy, prunes
  family-stale deployed dirs (see `RELEASING.md`).
- `openspec/`, `.claude/` — tooling, excluded from the doc set (exception: archived
  `openspec/changes/archive/*/design.md` are historical records the MAINTAIN sweep reads).

## The skill family (all 4 built + deployed)
A 3-tier doc model (journal · reference · cold-rationale) + 4 skills, built in order:
1. **SETUP** (`docs-architecture-setup`) — bootstraps the doc skeleton (enforced filename
   set, charter-guarded) + the CLAUDE.md router + conventions in any project. (Generalizes
   WBPP Phase 1.) RED/GREEN-validated.
2. **AUDIT** (`docs-architecture-audit`) — placement (vs charter) + currency (vs live code)
   via a structured-schema fan-out + cross-ref pass + loop-until-dry; evidence-carrying
   flags → adjudicate → fix; report-only flags persist to the target's tiers (R27).
   (Generalizes WBPP Phase 2.) RED/GREEN-validated.
3. **MAINTAIN** (`docs-architecture-maintain`) — graduate journal → reference +
   prune-the-source (preserve the why/when); also sources archived openspec design docs
   (M11: first-class, `cross-ref`-only, archive never edited) and carries a report-only
   code-bug channel with persistence (M12/M13); reuses AUDIT's fan-out.
   (Generalizes WBPP graduate/prune.) RED/GREEN-validated.
4. **TRIAGE** (`whats-next`) — sweep every backlog source → categorized/prioritized backlog +
   coverage manifest + accepted-constraints list; live-vs-accepted crux; reuses AUDIT's
   fan-out. (Planning layer; consumes the trio's outputs.) RED/GREEN-validated.

**Dependency:** AUDIT, MAINTAIN, and TRIAGE assume the docs-architecture conventions are
already in place (a CLAUDE.md router + charter'd reference set) — **SETUP must have run
first**. On a raw project run SETUP before the other three. `whats-next` composes after
AUDIT when doc currency is in doubt — a stale reference tier yields a stale backlog.

## Pipeline
Author here (version-controlled) → validate via the RED/GREEN subagent harness (see
`VERIFICATION.md`) → merge `dev` → `main` → `deploy.sh` copies to `~/.claude/skills/`, the
live harness location (deploy mechanics + the never-edit-the-deployed-copy rule:
`RELEASING.md`). Genesis: the WBPP docs-reorg, 2026-06-28 — full record in
`docs/docs-architecture-design.md`.
