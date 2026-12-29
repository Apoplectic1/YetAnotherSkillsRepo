# Proposal

## Why

`audit-scope-skips-directories` (2026-12-29) let `scope.py` be kept out of a directory that is off
limits, and named `survey.py` as the one gap left. The survey walks only beneath its launch
directory, so it meets such a directory when it runs from an umbrella that holds one: it walks it,
names it as a sub-project and asks git about it. The owner asked for the same option there.

Measured before the design: `git status` opens the directory whenever it is not a repository of
its own. Excluding it by pathspec stops that for an untracked directory only; a tracked one is
still opened, and a junction leading there is followed.

## What Changes

- `survey.py` takes `--skip <dir>`, repeatable, with the meaning it has in `scope.py`: neither
  listed nor opened, by the script or by the git it runs, and not named; the report counts the
  directories skipped.
- The same refusals: a value that is not a directory or that holds the launch directory, a missing
  value, an argument the script does not know. `--help` prints to stdout and exits 0.
- A git query that fails is reported. Today its empty output reads as "clean tree".
- The setup SKILL.md, one sentence in procedure step 1, the same as the audit's.
- `harness/survey-fixture/check_survey.py`: runs the three byte-exact fixtures, which had no
  runner, and the new cases. What it shares with `check_scope.py` moves to `harness/probe.py`.

Without `--skip`, the output of a valid command does not change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `docs-architecture-setup`: four requirements ADDED (the directories left out, what is refused,
  a failed git query, when the skill passes the option).

## Impact

- `skills/docs-architecture-setup/survey.py` and one sentence of its SKILL.md.
- `harness/`: `probe.py`, `survey-fixture/check_survey.py`, `scope-fixture/check_scope.py`, and the
  lines on them in `harness/README.md` and `VERIFICATION.md`.
- Not in this change: `split_doc.py`. Its search for citations stays out of any directory with its
  own `CLAUDE.md` or `.git`, so an off-limits repository is not read.
