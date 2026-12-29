# Design

## Context

See `proposal.md` for the motivation and the three routes. What shapes the approach:

- `scope.py` touches the disk in two walks (`subprojects`, `tree_index`) and in about twenty
  `isfile`, `isdir`, `exists`, `listdir` and `read` calls spread through `main()`. Any of them can
  be led outside the launch directory by a path with `..` in a doc.
- `chain_budget.py` and `split_doc.py --check` run as child processes. The first opens the
  instruction files the harness loads at launch, the second the parts of a split doc.
- An unknown argument is ignored today, `--skip ../Retired` included.

## Goals / Non-Goals

**Goals:**
- One test decides whether a path may be touched, and every disk access in the script passes it.
- The proof is what the process did, not what its output says.

**Non-Goals:**
- Reading the off-limits rule out of a router. The script detects; what a sentence of a router
  forbids is the reader's judgment.
- The same option on `survey.py`, `sweep.py` or `split_doc.py`.
- Hiding a directory's name where the project's own doc writes it and the report quotes the line.

## Decisions

### D1: A directory to skip, not a switch that stays inside the launch directory

`--skip <dir>` covers a launch from a sibling and a launch from the umbrella that holds the
directory. It also keeps the matches in the siblings that are allowed, which tell a sibling's file
from a renamed one.

Rejected: a switch that never indexes above the launch directory. It leaves the umbrella launch
walking the directory, and a router's `../Retired/DOMAIN.md` would still need a rule of its own.
Rejected: both. One option covers every case asked for.

### D2: The value is a path, read against the current directory

As `--root` is. A bare name matched at any depth would be shorter to type, and would also drop an
unrelated directory of the same name without a word. A path that is wrong is refused (D5).

### D3: One gate in front of the disk

A path is skipped when it is at or beneath a skipped directory, compared first as written
(absolute, normalized, case folded where the platform folds it) and then with links resolved. The
first comparison never touches the disk, so a plain path into the directory is not even tested for
existence. The second catches a link or junction that leads there.

`main()` gets its own `isfile`, `isdir`, `exists` and `listing`, each false or empty for a skipped
path, and uses no other. Both walks drop skipped directories before they descend and before they
index a directory's name.

The one exception is the chain row: it measures what the harness itself loads at launch, so a
`--skip` on the launch directory's own `.claude/` does not change it.

### D4: Counted, not named

Two lines, printed only when `--skip` is given: under "out of scope", the number of directories
skipped; at the end of the cross-references, the number of citations that lead into one. Silence
would hide a gap in the audit, and listing them as "not in the tree" would be a false orphan.

A citation is tried as written from its own doc, from the launch directory and from each ancestor
router's directory, since an umbrella's docs name its repositories from the umbrella. A candidate
that resolves outside the skipped directories wins over one inside.

### D5: What cannot be honored is refused

Not a directory, holding the launch directory, no value, or an argument left over after parsing:
an error on stderr, exit 1, before the first walk. A run that went on would do the one thing the
option exists to prevent.

The message points at `--help`, which printed the usage to stderr and exited 1, and one of the reps
of D7 read that as a refusal. It now prints to stdout and exits 0, as the maintain and split tools
do.

### D6: The test records what the process touched

A `sitecustomize.py` that the checker writes to scratch and puts on `PYTHONPATH` adds an audit hook
to the script and to its child processes, and logs each `os.scandir`, `os.listdir` and `open`.
Tried on the scratch tree with today's script: it logs the retired sibling listed twice and its
`DOMAIN.md` opened three times. The case without `--skip` must keep logging it, which shows the
probe still sees.

### D7: Two reps for the sentence

The sentence tells a run when to pass the option, which is guidance, so it is tested. The failing
side is on record: the units of 2026-12-29 ran the current text and crossed the rule. Two reps
[sonnet/high] get the candidate text and a scratch umbrella whose router puts one repository off
limits, and do procedure step 1 only: one launched from a sibling, one from the umbrella. Each
passes when its first scope command skips the directory and the probe logs nothing in it.

Result, 2026-12-29: 2 of 2, on copies of the reefstack fixture whose root router says DoseKeeper is
retired and that no session lists, searches or reads it. Read from the transcripts: the first scope
command was `scope.py . --skip ../DoseKeeper` from ReefDash and `scope.py . --skip DoseKeeper` from
the root, and no other command went there. Replayed under the probe, those two commands touch
nothing in it; without the option they touch it 3 and 7 times. Both reps also said, unasked, that
the workers' briefs must carry the limit. The orchestrator's own instruction files reached both reps,
as in every run of this harness.

## Risks / Trade-offs

- [The option protects only the runs that pass it] -> the skill says when. The surer place is the
  consumer's router, which can state the exact command.
- [The audit's workers and greps can still enter the directory] -> outside the script's reach; the
  router's own rule governs them.
- [Audit hooks do not report existence tests] -> D3 orders the comparisons so a plain path is
  dropped before any such test.
- [Some command in use passes an argument the script ignores today] -> it is now refused by name.
  The callers in this repository are the harness checks, and they run in the tasks.
