# Design

## Context

The option's form, the gate in front of the disk, the counting and the refusals are decided in
`openspec/changes/archive/2026-12-29-audit-scope-skips-directories/design.md` (D1 to D5) and hold
here unchanged. This design covers what `survey.py` adds: a program it runs over the tree, git.

What git does with a directory `Retired/` in the surveyed tree (2.56.1 on Windows, with listing
denied on the directory; 2.34.1 on Linux, by `strace`):

- `git status --porcelain .`: opens it when it is tracked or untracked; not when it is a repository
  of its own or ignored.
- the same with `':(exclude)Retired'`: still opens it when it is tracked.
- `git status --untracked-files=no` with that exclusion: opens nothing in it.
- `git ls-files --others -x /Retired/`: opens nothing in it, tracked or not.
- a junction to a directory is followed as a directory.

## Goals / Non-Goals

**Goals:**
- With `--skip`, git is held to what the script is held to.

**Non-Goals:**
- `split_doc.py`, and any git command a run types itself.

## Decisions

### D1: With --skip, two git queries in place of one

Tracked changes come from `git status --untracked-files=no` with an exclusion per directory, and
untracked paths from `git ls-files --others --directory` with an ignore pattern per directory. The
sum is the count the single query gives, less what lies in the directories. Without `--skip` the
single query stays, so existing output cannot move.

Submodules are compared by commit only (`--ignore-submodules=dirty`): the default runs a status
inside each one, where the exclusions do not reach.

Rejected: leaving the git state out under `--skip`. The run would then type `git status` itself,
which opens the directory. Rejected: the exclusion alone, by the measurement above.

### D2: The patterns come from a walk, not from the option's value

The script walks its launch directory once more, under `--skip` only, and collects each directory
the gate drops, by the name the tree has for it. That gives git the right letter case, and catches
a link that leads into a skipped directory or to one that holds it. The walk stops at a nested
repository, as git does. A pattern's base is git's own prefix for the launch directory, so a launch
beneath the repository's root is right too.

### D3: The gate is copied, not imported

`survey.py` finds the audit skill's `chain_budget.py` beside it when that skill is installed and
says so when it is not. An imported gate would make `--skip` depend on the other skill. The two
scripts already carry their own `subprojects()` for the same reason, and each copy has its checker.

### D4: How the checker sees git

The audit hook logs the commands the script starts, but not what those programs do. So the checker
takes the git commands from the log, denies listing on the skipped directory, and runs them again:
git warns when it tries to open it. The same case without `--skip` must draw the warning, so a
denial that denies nothing fails.

### D5: No reps for the sentence

It is the audit's sentence, at the same place (the step that runs the script), passed 2 of 2 there,
one rep from an umbrella. A rep here would test the same words again.

## Risks / Trade-offs

- [The extra walk on a large tree] -> only under `--skip`, and not into nested repositories.
- [Git changes how it reads excluded directories] -> the checker's git cases fail then.
