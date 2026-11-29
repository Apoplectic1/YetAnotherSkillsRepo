# Tasks

## 1. The reproductions, on the scripts at HEAD

- [x] 1.1 `harness/sweep-fixture/split-roadmap/` is a split ROADMAP: an index of three parts in
  `split_doc.py`'s form, two of the parts past 40 KB of generated `###` items, a NOTEBOOK and a
  maintain report. The report's code-bug, split-job and placement lines sit in
  `ROADMAP/standing-items.md` only. Verify: `split_doc.py --check` on it. Done: "the index
  matches its 3 parts", exit 0
- [x] 1.2 The three defects reproduced on a scratch copy with the HEAD scripts. Verify:
  - the sources mode prints the ROADMAP line alone ("split: ROADMAP/ holds 3 parts") and no part;
  - `--check` names M13 and M15 missing ("ROADMAP lines carrying a code bug or naming the report:
    0 -> M13", "ROADMAP lines asking for the placement: 0 -> M15");
  - `--help` in an empty directory: `rollover.py`, `journal_index.py` and `split_doc.py` exit 1
    on a `FileNotFoundError` for `--help`, and `sweep.py` exits 1 with the usage on stderr.

  Done: as listed

## 2. The scripts

- [x] 2.1 `sweep.py`, the sources mode: under a split target's line, one line per part past the
  budget, `    ROADMAP/<part>.md <size>; past 40 KB -> M14 (...)`. Verify: the split-roadmap
  output names both large parts and not `done-items.md`. Done: `next-in-order.md 44.5 KB`,
  `standing-items.md 41.5 KB`
- [x] 2.2 `sweep.py --check`: `roadmap_text()` reads the index and every part its `## Parts`
  list names; a listed part that is missing exits, naming it. Verify: M13 and M15 found on the
  fixture; with the part removed, exit 1 and "ROADMAP.md lists ROADMAP/standing-items.md, not
  found". Done: code bug 1, placement 2, nothing missing
- [x] 2.3 `-h` and `--help` in `sweep.py`, `rollover.py`, `journal_index.py`, `split_doc.py`:
  the docstring on stdout and exit 0, before any path is read; each usage names the flag.
  Verify: the cases in 3.1

## 3. The harness and the regression

- [x] 3.1 `harness/sweep-fixture/check_sweep.py` covers the six existing sweep expected files,
  the split-roadmap fixture in both modes, the missing part, and `-h` and `--help` on the four
  tools (and the cases of sections 5 and 6). Verify: every case passes on the new scripts; on a
  `git archive HEAD skills` copy through `--skills`, the six existing cases pass and every new
  one fails. Done: 25 of 25 pass; HEAD `19 failed` (26 of 26 with the case the review added, a held line naming its target doc)
- [x] 3.2 The repository's whole script-level verification (VERIFICATION) on the final tree.
  Verify that each of these passes:
  - the indexer fixture, byte for byte;
  - `check_rollover.py`, all cases;
  - the chain fixture;
  - `check_split.py`, 0 failed;
  - the survey and scope expected files;
  - `check_sweep.py`, 0 failed.

  Done: every line OK (the survey count settled in 5.1)
- [x] 3.3 The portfolio regression: the old and new `rollover.py` dry-run and applied at 40/20
  on copies of every journal of the HDL tree and this repository, and both indexers on a copy of
  every overflow directory. Verify: nothing differs. Done: 30 journals, 0 differ; 11
  directories, 0 differ
- [x] 3.4 Read-only, `sweep.py --check` from the sources against the ATML umbrella. Verify: the
  M15 slot is found. Done: "ROADMAP lines asking for the placement: 1" (HEAD: 0, M15 named
  missing). After section 6 the held line reads "none mentioned". The check only reads; another
  session's audit edits to the umbrella's docs appeared in its status meanwhile

## 4. The record and the release

- [x] 4.1 `CHANGELOG.md` entry, ROADMAP digest (kept at five), VERIFICATION's sweep clause,
  the fixture's line in `harness/README.md`; `openspec validate maintain-tools-field-fixes
  --strict`
- [x] 4.2 Archive (`--yes`, judged by the output text), fast-forward `main`, `deploy.sh`, the
  deployed scripts identical to the source. Done 2026-11-29: archived at `4923583`, `main` at
  the archive commit, `deploy.sh` run from `main` with no docs session open, the four deployed
  skill directories identical to the source, and `check_sweep.py --skills ~/.claude/skills`
  on the deployed copies 0 failed

## 5. The faults found while fixing (the follow-up of 2026-11-29)

- [x] 5.1 Regenerate `harness/survey-fixture/tidepool.expected.txt` and `s8-field.expected.txt`
  from a symlink-keeping copy. VERIFICATION and `harness/README.md` say a fixture copy keeps
  symlinks and give the `shutil.copytree(..., symlinks=True)` command; `check_sweep.py` copies
  that way too. Verify: the diff is the count alone. Done: one line in each, `12 (openspec-apply-change,
  ...)` to `13 (openspec, openspec-apply-change, ...)`, the fixture having gained `openspec` at
  `61f586a` (2026-11-25)
- [x] 5.2 `roadmap_text()` leaves out the split's apparatus, in the forms `split_doc.py` writes
  it: the index's note paragraph opening `Split (since YYYY-MM-DD): `, `## Parts` to the end of
  the file, and a part's lines before its first `## ` (the same cut as `read_part()`). The
  fixture's index charter is reworded so that it names no split by topic, and the part gains a
  split-job line. Verify:
  - with the line, the check counts 1 and names nothing;
  - with the line dropped, it prints `0 -> M14`;
  - the first report's code fails both, counting 5 and 4.

  Done: as listed. On the ATML umbrella the count went from 6 to 0: all six were apparatus (the
  index's note, five part headers). It then named M14 missing, against a report whose "Held" section says
  "None.", because the report side counted every use of the word "held" (four prose uses
  there); settled in 6.1
- [x] 5.3 The sources mode reads a watermark slot that names no rolled file as stated, quoted
  as `--check` quotes it. Verify: the split-roadmap report ("watermark: no rolled files") is
  printed as `watermark "- watermark: no rolled files" (no rolled file named)`. Done; before:
  `watermark not stated -> M16`
- [x] 5.4 A split target's index past the budget carries the M14 hold on its line. Verify: the
  fixture's index padded to 44.3 KB is marked, its parts still listed. Done; before: the
  line had no mark
- [x] 5.5 The maintain SKILL.md: the clause "what M13, M14 and M16 require" now reads "what M13,
  M14, M15 and M16 require", and nothing else changes. No RED/GREEN rep: it corrects a pointer
  to the tool and changes no guidance (for the owner to strike)

## 6. The report side of the M14 check (the owner's decision of 2026-11-29)

- [x] 6.1 `held_promotions()` in `sweep.py`, used by `--check`:
  - a heading at any level naming held as a word or M14 opens a section, which runs to the next
    heading of its level or above;
  - a section whose first non-blank line is NEGATED holds none;
  - another section holds its top-level list items (`- `, `* `, `+ `, `1. ` at column 0), at
    least one;
  - with no such heading, a line counts when it says held, names M14, a promotion, a graduate or a target doc (a `.md` name; the session, in review: a hold written "ARCHITECTURE.md: **held**" was a silent pass under the stricter form, and the five sweep reports of the HDL tree read the same either way),
    is no heading and is not negated.

  The printed line keeps its form. Verify: the five cases, each failing on the tree before
  (round2) and passing after; the existing expected files unchanged. Done:

  | Case | Before | After |
  | --- | --- | --- |
  | the umbrella's form | `2 line(s)` | `none mentioned` |
  | the `## Graduates held (M14)` section, no line | `1 line(s) ... 0 -> M14` | `2 line(s) ... 0 -> M14` |
  | the same with the line | `1 line(s) ... : 1` | `2 line(s) ... : 1` |
  | the strict line beside prose | `3 line(s)` | `1 line(s)` |
  | prose only | `2 line(s)` | `none mentioned` |
- [x] 6.2 The fixture reports whose held line names no M14, promotion or graduate
  (`checked/`, `unchecked/`: "**held**, the target is past its budget"; `split-roadmap/`:
  "F2, held:") gain "(M14)", so their count and expected output stay byte for byte. Verify:
  `check_sweep.py` on round2 passes them, as does the new tree
- [x] 6.3 Read-only `--check` on the ATML umbrella, the Gpu, the KR260 and TxnContractLibrary.
  Done:
  - the umbrella: none mentioned;
  - the Gpu: 1, `-> M14`;
  - the KR260: 10, `-> M14`;
  - TxnContractLibrary: none mentioned.
