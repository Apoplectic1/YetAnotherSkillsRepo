## Why

A maintain sweep of a consumer whose ROADMAP is split (2026-11-28) met three faults in the
tools. `sweep.py` listed `ROADMAP/` as "7 parts" and marked none past its budget while one part
was 68 KB and another 57 KB against 40 KB: the sources mode held the index to the budget and
never a part, though a graduate lands in a part (M9, M14). `sweep.py --check` read `ROADMAP.md`
alone, so the open line M15 asks for, which in a split ROADMAP sits in a part (there the
standing items part), was reported missing; the code-bug line M13 asks for is read the same way.
`rollover.py --help` took `--help` as the journal's path and died on a traceback.

The same usage fault is in `journal_index.py` (`--help` taken as the overflow directory, a
traceback) and `split_doc.py` (`--help` taken as the doc, a traceback). `sweep.py` handled
`--help`, but printed the usage to stderr and exited 1.

Fixing those turned up four more faults. Once `--check` read the parts, its M14 check could no
longer fail on a split ROADMAP: the regex for a split job matches `split_doc.py`'s own split note
in the index and every part's header blockquote, which name the split and its topics. On the
consumer, all six lines it counted were that apparatus. The sources mode printed a report whose
watermark slot says "no rolled files" as "watermark not stated -> M16", where `--check` reads the
same slot as stated. A split target's index was never held to the budget. And the maintain
skill's text said `--check` reads back what M13, M14 and M16 require, where the script reads
M15 too. Separately, survey.py's expected files for the base TidePool and `s8-field` have said 12
skills since the opsx refresh of 2026-11-25 gave the fixture a thirteenth (`openspec`). The
fixture-copy recipe never said a copy must keep symlinks, and MSYS `cp -r` skips them silently.

## What Changes

- `sweep.py`, the sources mode: under a split target's line, one line per part past the budget,
  its path and size and the M14 hold, as a target past the budget is marked; a part under the
  budget adds no line, so the output of an unsplit project is unchanged.
- `sweep.py --check`: the ROADMAP is read whole, the index and every part its `## Parts` list
  names, for the M13, M14 and M15 lines alike; a listed part that is missing stops the check,
  naming it.
- `sweep.py --check`: the split's own apparatus is not read as an open line. That covers the
  index's note paragraph (opening `Split (since YYYY-MM-DD): `), its `## Parts` list to the end
  of the file, and each part's lines before its first `## ` heading. These are the forms
  `split_doc.py` writes, and the same cut its `read_part()` makes.
- `sweep.py --check`: with the apparatus gone, the consumer's check named M14 missing against a
  report whose "Held" section says "None.". The report side counted every use of the word
  "held", including four prose lines. The holds are now read from the report's sections whose
  heading names held as a word or M14, at any level, since the tree's reports head them four
  ways:
  - a section whose first non-blank line says none holds none;
  - another section holds its top-level items, at least one.

  A report with no such heading counts only a line that says held and names M14, a promotion or
  a graduate. No report format is required, so no guidance changes. The printed line keeps its
  form. Three fixture reports gain "(M14)" on their held line so they keep their count.
- `sweep.py`, the sources mode: a watermark slot line that names no rolled file is printed as
  stated, quoted as `--check` quotes it, and the rolled directory's line says the last
  watermark names no rolled file. A split target's index past the budget carries the M14 hold
  on its line, as an unsplit target does.
- The maintain skill's SKILL.md: the one clause naming what `--check` reads back now says M13,
  M14, M15 and M16.
- `harness/survey-fixture/tidepool.expected.txt` and `s8-field.expected.txt`: the skill count is
  regenerated (13). VERIFICATION and `harness/README.md` say a fixture copy keeps symlinks, and
  give the command that does.
- `sweep.py`, `rollover.py`, `journal_index.py`, `split_doc.py`: `-h` or `--help` anywhere on the
  command line prints the module's usage to stdout and exits 0, reading and writing nothing. The
  usage line of each names the flag.
- `harness/sweep-fixture/check_sweep.py` runs every case of the sweep's fixtures in one pass:
  the six expected files VERIFICATION already names (until now compared by hand), plus the new
  cases. The new cases are the `split-roadmap/` fixture in both modes, the stated watermark,
  the index padded past the budget, the split-job line dropped (`-> M14`), the five report
  forms of the held-promotion reader, the missing part, and `-h` and `--help` on the four
  tools. The scripts at HEAD fail the 19 new cases and pass the six.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `docs-architecture-maintain`: seven requirements ADDED:
  - a split target's parts are held to the budget;
  - so is its index;
  - the check reads a split ROADMAP whole;
  - the split's apparatus is no open line;
  - a report's held promotions are read from its held sections first;
  - a watermark slot naming no rolled file is stated;
  - the maintain tools print their usage.
- `docs-architecture-setup`: one requirement ADDED: `split_doc.py` prints its usage.

## Impact

The three maintain scripts and the setup skill's `split_doc.py`, a fixture and a check script
under `harness/sweep-fixture/`, and two survey expected files. The maintain SKILL.md changes in
one clause: it corrects the list of rules `--check` reads back, a pointer to the tool, and
changes no guidance, so no RED/GREEN rep is run. The sources mode's output changes only in three
cases: a split target with a part or an index past the budget, and a report whose watermark slot
names no rolled file. The check's output changes only for a split ROADMAP. The six existing sweep
expected files are reproduced byte for byte, and on copies of every journal of the HDL tree and this
repository the old and new `rollover.py` and `journal_index.py` write the same bytes.
