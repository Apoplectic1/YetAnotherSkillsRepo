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
  without `--strict`. (Field origin: a consumer repository's journal, 2026-11-12.)
- In a repository whose `core.symlinks` is `false`, git writes each skill link
  (`.claude/skills/<name>`, a link to `.agents/skills/<name>`) back as a small text file
  whenever it rewrites the path (a branch switch, a restore, a stash), and a session then
  finds no skill there; `openspec update` repairs the links. (Same origin; not reproduced
  here, where `core.symlinks` is `true`.)
