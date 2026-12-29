# ROADMAP.md — forward plan

**Charter:** forward-looking design + a short Recently-shipped digest (shipped history →
`CHANGELOG.md` when it accrues; git backstops commits). The design doc's own open-items
section closed 2026-07-07 with nothing open.

## Open
- **Always-on pilot on the HDL tree** (2026-10-12, consumer adoption after `always-on-budget`;
  from HDL sessions, each repository from its own): HlsLibrary's router (39.9 KB, 397 lines:
  the 12.6 KB element maps to the class READMEs that already hold them, the 16.2 KB of HLS
  synthesis gotchas to a path-scoped rule file on the HLS sources or a skill, about 9 KB
  left), the ATML umbrella's DOMAIN (past the budget, four headings) read by section, then the Arty's
  26.6 KB, 346-line router. `python ~/.claude/skills/docs-architecture-audit/chain_budget.py
  <dir>` before and after; the HDL chain is 83 KB, 2.1x the budget, today. The owner's global
  file (26.7 KB, 187 lines) is a third of every chain on the machine and the owner's own call.
  The Arty's ARCHITECTURE split landed 2026-10-12 (seven parts, byte-exact, the first field
  apply of T5; docs only). The ATML umbrella's ten held promotions stay held: they are Arty
  work, and the Arty is halted at contract v5 with no further work until an unhalt (its
  ROADMAP; the 2026-09-26 maintain report sequences the landings after it). Applied
  2026-10-12 with the trimmed text (`docs/2026-10-12 - hdl-leans.md`): HlsLibrary's
  router 39.9 KB to 5.1 KB with its set scaffolded, the umbrella's 12.8 KB to 7.1 KB with
  ARCHITECTURE opened, DOMAIN and ROADMAP split and the CHANGELOG rolled. Still open: the
  Arty's router lean (26.6 KB, 346 lines; deferred under the halt, the owner's call), the
  HDL router's and the owner's global file's own leans (the chains stay at 1.2x to 1.3x,
  all of it theirs), and the umbrella's `ROADMAP/next-in-order.md`: its items carry
  `###` headings since 2026-11-05, which serve a reader and no tool (T5 never cuts below
  `##`); closed the same day at 32.8 KB by the doc's own charter, a done item keeps one
  line, the six done items' text moved byte for byte to a dated record.
- **Portfolio-convention consumer adoption** (post-`b4-portfolio-domain`, shipped
  2026-07-26): in their own sessions. (a) Astronomy container: done (the portfolio
  `DOMAIN.md` exists since 2026-08-16 and the router's Data-flow hubs point into it; found
  by the 2026-10-12 release-close audit). (b) TSM + siblings: resolve the glossary loop to
  one-way pointers against the portfolio DOMAIN (TP and IS point up; TSM's loop unverified).
- **Strike superfluous text, by review** (proposed 2026-10-25 from a consumer's field finding:
  its ROADMAP, NOTEBOOK and overview document had accrued session narrative, "what landed in
  which commit" lists, old-to-new mappings, effort levels, tooling and presentation tweaks, and
  an attribution on nearly every sentence; none of it bears on the design, every token is paid
  on every read, and no skill removes it: M2 keeps it, M8 and M17 protect it, AUDIT checks
  currency, and the MAINTAIN spec denies reference-tier deletion authority). The shape as
  sketched: a MAINTAIN step with appended rule IDs, over the journal and the reference tier,
  that only proposes. A strike candidate passes three tests: no design weight (it states no
  fact, decision or its reason, rejected alternative, open item or gotcha; narrative only);
  nothing cites it (section names, ids, anchors, rule IDs and dated citations searched); and
  the owner reviews every candidate before anything is removed, each listed verbatim with its
  location, the tests it meets and the commit that keeps the record, declined items recorded so
  the next sweep does not re-offer them. M8 and M17 stay as they are for the graduate step.
  Open: A1 (MAINTAIN strikes in both tiers, the review replacing the spec's no-deletion
  clause as the safeguard) or A2 (MAINTAIN strikes the journal, AUDIT gains a strike lens for
  the reference tier). Harness: a fixture variant with planted superfluous text and planted
  look-alikes (a cited section, a rejected alternative with its reason, an attribution that
  records an acceptance); RED on the current skill, GREEN lists the plants verbatim and none of
  the look-alikes and removes nothing before approval; `sweep.py --check` reads the new slot.
  Pairs with a writing-time rule in the consumer's router (the journal charter narrowed to
  findings that affect the design or how it is built and checked), cheaper than any sweep.
  Deferred by the owner: a diversion from the consumer's design work.
- **AUDIT full mode: when to run it and where to stop** (proposed 2026-11-29 from two full
  audits of HDL tree consumers that day; the owner asked that the recommendation not be
  forgotten; not designed). The recommendation, a consumer session's:
  - Run a full audit at two moments, never on a calendar: before a doc set is handed to
    readers who cannot ask its authors, and after a large change.
  - Two full rounds on the strongest worker model, then stop: no third round and no loop
    until dry.
  - Lows are answered by class, never one by one.
  - Keep the lens that reads the docs against the code: the findings worth most were code
    defects the docs exposed (scripts reporting figures they had not measured, a test judge
    that passed a target that did nothing, a lock-order inversion), reported and not fixed.
  - After the last round, check every fix text against the code before the sheet goes to the
    owner: no round reads the last round's fix texts (added 2026-12-29). In the larger audit the
    later rounds disputed 83 earlier fix texts and the last check corrected 57; the other
    audit's re-check, after its apply, corrected six.

  The field figures behind it, from the larger of the two: rounds 1, 2 and 3 raised 277, 226
  and 50 new flags for 5.5M, 5.4M and 2.8M worker tokens, so the third round returned about
  a third of the first's flags per token, none of them high; 490 entries in all, 404 of them
  low; 20.2M tokens with the merges, checks and apply. What the skill would change is full
  mode's stop rule (a round cap by default, the loop until dry an opt-in) and the sheet's
  form for lows; a change of its own, with the harness.
- **The rollover, the report check and the re-split: six findings, no script edited yet**
  (2026-12-29, from seven field sweeps; each reproduced in `docs/2026-12-29 -
  field-sweep-facts-reproduced.md`; the owner has the plan). In the order of what each costs:
  - `rollover.py` reads a newest-first journal of one day backwards: it rolls the newest
    entries and keeps the oldest live, with no error.
  - It leaves a live file past its budget when the newest day alone is under it.
  - It refuses a day past the letter z, and the index rewrite then drops the files named `za`
    on by hand and any heading written by hand.
  - A rolled file's own head can take it past the budget.
  - `sweep.py --check` asks for a split line when a hold is not for size, or its split is made.
  - SETUP's T5 does not say how a part of a split doc is split again.
- **Deferred until a second skill family onboards** (decided 2026-07-10: flat `skills/` stays):
  restructure into per-family dirs (`skills/docs-architecture/…`) — requires deploy.sh
  two-level glob + prune re-verify, README/CLAUDE/ARCHITECTURE link updates, one commit.
  Trigger: onboarding `diagnose`/`graphify`/etc. into this repo.

## Recently shipped

- 2026-11-29: **The sweep reads a split doc's parts, and the tools take `--help`** (change `maintain-tools-field-fixes`; a part past the budget is marked, `--check` reads every part the index lists but not the split's apparatus, the index held to the budget, a "no rolled files" watermark stated, `-h`/`--help` prints the usage in all four tools; `check_sweep.py` runs every sweep case; one SKILL.md clause corrected)
- 2026-11-28: **A dated heading makes a journal a heading journal** (change `rollover-reads-day-headings`; `rollover.py` no longer counts headings against bullets, `journal_index.py` keeps a date's comma and indents a dated bullet under its day; two fixture cases, no skill text changed)
- 2026-11-28: **A day too large for a file splits at entry boundaries** (change `rollover-splits-a-day`; lettered pieces, letters continued, the newest day's older entries rolled; M17, T1, M18; RED 2/2, GREEN 4/4 rolled)
- 2026-11-28: **`journal_index.py` indexes a day split into lettered files** (`2026-11-15a.md`; a fix, the fixture gains a split day, no other index changes)
- 2026-11-10: **The main specs pass strict validation** (change `main-specs-strict-clean`; one behavior per requirement, 58 to 115 plus two ADDED; the eleven status notes gone, their five rules kept; a clause check and six reader reps, one fix; strict 1/5 to 5/5, no skill text changed)

The full history, every shipped unit as a dated entry, is `CHANGELOG.md` (newest
first).
