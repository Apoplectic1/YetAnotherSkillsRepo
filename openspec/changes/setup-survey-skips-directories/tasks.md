# Tasks

"The base copy" is `git archive f6f8449 skills` unpacked in scratch. The cases are seen failing on
it before `survey.py` is edited. Everything runs on scratch trees.

## 1. The checkers

- [x] 1.1 `harness/probe.py`: the probe and the tree helpers out of `check_scope.py`, the log gaining
  the commands started. Verify: `check_scope.py` passes its 23 cases, and fails the same 19 on
  `git archive 007e1a2 skills`
- [x] 1.2 `harness/survey-fixture/check_survey.py [<scratch dir>] [--skills <skills dir>]`: the three
  byte-exact fixtures; the skip cases of the spec (an umbrella; a tracked and an untracked directory
  with the git commands replayed under a denial; a launch beneath the repository's root; a link to
  the directory and one to a directory that holds it; each directory the survey lists by name); the
  refusals; a damaged index; `-h` and `--help`. Verify: on the base copy the fixtures and the cases
  without the option pass and every other case fails

## 2. The script

- [x] 2.1 `survey.py`: `--skip`, the gate, the refusals, the two git queries, the failed query, the
  usage. Verify: every case passes, no `os.path.isfile`, `isdir`, `os.listdir` or `os.walk` on the
  surveyed tree is left outside the gate, and `check_split.py` reports 0 failed

## 3. The skill text and the record

- [x] 3.1 The setup SKILL.md, step 1: the audit's sentence, for the survey. Verify: read in place
- [x] 3.2 `harness/README.md`, `VERIFICATION.md`, `ARCHITECTURE.md`, `CHANGELOG.md`, the `ROADMAP.md`
  digest, the standing-truth answer in the commit message. Verify: the documented commands run,
  `openspec validate setup-survey-skips-directories --strict` passes, no CRLF in the files touched

## Workflow follow-up

- Archive, validate the main specs strictly, fast-forward `main`, `deploy.sh`, both checkers on the
  deployed copies.
- Ask before `git push origin main`.
