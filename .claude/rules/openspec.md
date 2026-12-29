---
paths: ["openspec/**"]
---

# openspec CLI gotchas (loads when an openspec file is touched)

Moved out of `CLAUDE.md` on 2026-10-12 (SETUP S8: an activity's gotchas go behind a trigger
line); the router's trigger names this file.

- **openspec CLI:** always `openspec archive <name> --yes` (it prompts interactively and dies
  in non-interactive shells) and judge success by **output text, never exit code** (archive
  can exit 0 on a validation abort — don't chain with `&&`). The spec validator wants
  SHALL/MUST on a requirement's **lead line**, and only validates files a change touches.
  A MODIFIED block may not drop a scenario name the main spec still has, and a rename
  counts as a drop: rename the `#### Scenario:` heading directly in the main spec and
  carry the new name in the delta. A change with no delta (a Purpose edit, prose only)
  needs `skip_specs: true` in its `.openspec.yaml` or validate refuses it with "no
  deltas". (Field origins: NOTEBOOK 2026-07-07/10, 2026-09-26.)
- `openspec new change <name>` scaffolds into the openspec root nearest the shell's working
  directory, and the Bash tool's directory persists across calls: `cd` to the repo root in
  the same command (NOTEBOOK 2026-10-12).
- `openspec validate --strict` fails a spec on a warning, and a requirement whose text is
  longer than 500 characters raises one ("Requirement text is very long (>500
  characters)"; seen at CLI 2.0.0, read again at 2.2.0 on 2026-11-29): keep a requirement's
  text under 500 characters with its examples and edge cases in scenarios, or validate
  without `--strict`. (Field origin: a consumer repository's journal, 2026-11-12.) In a
  change, a MODIFIED requirement past 500 raises it only when its text is longer than the main
  spec's (600 to 600 or to 590 passes, 600 to 601 fails), so a change can pass `--strict`
  while the main spec it leaves still fails. (Tried at CLI 2.4.1 on 2026-12-29; field origin:
  a consumer repository's maintain report of that day.)
- `openspec archive` has no strict form (`--strict` is an unknown option; its one validation
  switch is `--no-validate`) and archives a change that only `validate --strict` fails: run
  `openspec validate <name> --strict` before it. (Tried at CLI 2.4.1 on 2026-12-29; field
  origin: a consumer repository's maintain report, 2026-11-28, at 2.1.1.)
- One delta may rename and modify a requirement: the MODIFIED block carries the **new** name
  (the old one is refused) and the requirement keeps its place in the spec. (Tried at CLI
  2.4.1 on 2026-12-29; field origin: a consumer repository's maintain report of that day.)
- **Two open changes that modify one requirement: the second archive replaces the first's
  text, with no warning** (a MODIFIED block is the whole requirement, and `validate --changes
  --strict` passes both). The CLI refuses only when the first added a scenario that the second
  lacks. After the first archives, rewrite the second's block from the main spec. (Tried at
  CLI 2.4.1 on 2026-12-29; field origin: two designs of a consumer repository that planned
  around it.)
- A scenario leaves by a REMOVED and an ADDED requirement, since MODIFIED refuses the drop:
  the ADDED one needs a new name (one name in both is refused), and it lands at the **end** of
  the spec. To keep its name or its place, edit the main spec directly. (Tried at CLI 2.4.1 on
  2026-12-29; field origin: a consumer repository's journal, 2026-12-03, at 2.3.0.)
