# Tasks

The cases are written and seen failing on the script at the base commit before it is edited. "The
base copy" is `git archive 007e1a2 skills` unpacked in scratch. Everything runs on scratch trees;
nothing under the HDL tree is opened or written.

## 1. The checker

- [x] 1.1 `harness/scope-fixture/check_scope.py [<scratch dir>] [--skills <skills dir>]`: the three
  byte-exact fixtures, and the probe (design D6). Verify: the three pass on the base copy
- [x] 1.2 The skip cases on a built umbrella (a router; the launch repository; a retired sibling; an
  open sibling): without the option, the report names the retired sibling's file and the probe logs
  it; with it, neither, and the open sibling's file is still named; the same with no router above;
  the router and a section citation naming a file there; a launch from the umbrella; two
  directories; a directory inside the launch directory; a junction leading there; the two counts.
  Verify: on the base copy the case without the option passes and every case with it fails
- [x] 1.3 The refusals (design D5): not a directory, the launch directory's own parent, no value, a
  mistyped option. Each exits non-zero, prints no report, and the probe logs no listing of the
  scratch tree. Verify: all four fail on the base copy. Added after 3.2: `-h` and `--help` print
  the usage to stdout and exit 0; both fail on the base copy

## 2. The script

- [x] 2.1 `scope.py`: `--skip`, the refusals, the gate in front of every disk access and both walks,
  the two counts, the usage text. Verify: every case of group 1 passes, and a grep finds no
  `os.path.isfile`, `isdir`, `exists` or `os.listdir` left in `main()` outside the gate
- [x] 2.2 The other callers. Verify: `check_split.py` and `check_sweep.py` report 0 failed
- [x] 2.3 `harness/README.md` and `VERIFICATION.md`: the checker and its cases; `ARCHITECTURE.md`:
  the option, on the line that describes `scope.py`. Verify: the command as documented runs

## 3. The skill text

- [x] 3.1 The audit SKILL.md, step 1: "Where a router or the owner puts a directory off limits (a
  retired sibling, say), add `--skip <that directory>` from the first run, once for each: without
  it the script lists the siblings." Verify: read in place
- [x] 3.2 The two reps of design D7, through a Workflow pinned [sonnet/high]. Verify: both pass by
  their command and the probe's log, not by their report. A failure reworks the sentence and runs
  both again

## 4. The record

- [x] 4.1 `CHANGELOG.md` entry, `ROADMAP.md` digest (the oldest line leaves), the standing-truth
  answer in the commit message. Verify: `openspec validate audit-scope-skips-directories --strict`
  passes and `git ls-files --eol` shows no CRLF in the files touched

## Workflow follow-up

- Archive (`--yes`, judged by its output text), then validate the main specs strictly.
- Fast-forward `main`, run `deploy.sh`, compare the deployed skill directory with the source and run
  `check_scope.py --skills` on the deployed copies.
- Ask before `git push origin main`.
- Report to the HDL session: the option, the exact command line, anything narrower than asked.
