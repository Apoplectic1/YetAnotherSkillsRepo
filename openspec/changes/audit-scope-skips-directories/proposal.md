# Proposal

## Why

`scope.py` cannot be run in a tree where one directory is off limits. When a path in an in-scope
doc does not resolve, it indexes the nearest ancestor three levels deep, every sibling repository
included, and prints what matches. A consumer tree holds a retired repository that no session may
list, search or read: on 2026-12-29 one audit unit crossed that rule through the script, another
wrapped it, and the later ones did the scope by hand.

Reproduced on a scratch tree, the sibling index is one of three routes into such a directory:

- the sibling index, as reported;
- a router that names a file there (`../Retired/DOMAIN.md`): the file enters the scope and is
  opened, and a `DOC § Heading` citation into it opens it again;
- a launch from the umbrella itself, where the directory is walked as a sub-project.

## What Changes

- `scope.py` takes `--skip <dir>`, repeatable: a directory it neither lists nor opens, wherever it
  lies (beside the launch directory, above it or inside it), by a walk or by a citation.
- The report says how many directories were skipped and how many citations lead into one, without
  naming either. Those citations are no longer reported as unresolved.
- A `--skip` that cannot be honored is refused before any walk: not a directory, or one that holds
  the launch directory. So is an argument the script does not know, which today is ignored: a
  mistyped `--skip` would walk the directory and say nothing.
- The audit SKILL.md, one sentence in procedure step 1: when to pass it.
- `harness/scope-fixture/check_scope.py`: runs the three byte-exact fixtures, which had no runner,
  and the new cases, with a probe that records every directory listed and file opened.

Without `--skip`, the output of a valid command does not change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `docs-architecture-audit`: four requirements ADDED (the directories left out, what the report
  says of them, what is refused, when the skill passes the option).

## Impact

- `skills/docs-architecture-audit/scope.py` and one sentence of its SKILL.md.
- `harness/scope-fixture/`, and the lines on it in `harness/README.md` and `VERIFICATION.md`.
- Consumers: a tree with a directory off limits passes the option. Nothing else changes for them.
- Not in this change: `survey.py` (setup) walks only beneath its launch directory, so it meets an
  off-limits directory only when launched from an umbrella that holds one. It has no such option.
