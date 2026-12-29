# Field sweep facts, reproduced: record (2026-12-29)

Seven maintain sweeps in the HDL tree handed over eleven facts for this repository: five on
the OpenSpec CLI, five on the scripts, one on the audit skill. Each was tried in scratch before
it was written anywhere. All eleven hold; four are narrower than they were told (3, 5, 7, 9),
and one more defect was found beside fact 6. No script and no skill text was edited.

Setup: CLI 2.4.1; a one-spec scratch project per case; the scripts of this repository at
`c1cd576`, which are the deployed ones; journals and docs of exact sizes, most at a budget of
4 KB. Field copies were read, never written.

## Placed

- Facts 1 to 5: `.claude/rules/openspec.md`.
- Fact 11: ROADMAP, the open item on AUDIT full mode.
- Facts 6 to 10 and the added one: one ROADMAP open item; the fixes wait for the owner's word.

## The OpenSpec CLI

**1. `--strict` and a long MODIFIED requirement: holds.** Against a main requirement of 600
characters, a MODIFIED text of 590 and of 600 passes; 601 and 620 fail. A short requirement
grown to 600 fails, and so does an ADDED one of 600. The main spec fails before and after.

**2. Renamed and modified in one delta: holds.** It archives (1 modified, 1 renamed) and the
requirement keeps its place. The MODIFIED block must carry the new name: under the old one both
`validate` and `archive` refuse ("MODIFIED references old name from RENAMED").

**3. Two changes, one requirement: holds for the text.** Both pass `validate --changes
--strict`; after the first archives the second still passes; after the second archives the
first's text is gone and nothing says so. Narrower: when the first added a scenario, the second
is refused ("omits scenario(s) the current spec still has").

**4. No strict form of `archive`: holds.** `--strict` is an unknown option. A change that
`validate --strict` fails (an ADDED requirement of 600 characters) archives with exit 0, and
the main spec then fails strict.

**5. A dropped scenario moves the requirement: holds under a new name.** REMOVED with ADDED
puts the requirement last. Narrower: the same name in both sections is refused ("present in
both ADDED and REMOVED"), so the requirement is also renamed. MODIFIED refuses the drop.

## The scripts

**6. A newest day under its budget never splits: holds.** Four entries of 900 bytes under a
521-byte header make a live file of 4,121 bytes against 4,096: "the newest day alone fills the
live share; nothing to roll", exit 1. Behind an older day, the older day rolls, the live file
is still 4,805 bytes, and a second run rolls nothing while `sweep.py` marks M17. The script
compares the day with the budget, never the file it leaves.

**Beside 6, new: a newest-first journal of one day is read backwards.** The order comes from
the first and last dates, so a file of one date counts as newest last. Seven entries, 7 the
newest and on top: entries 7 to 3 rolled, 2 and 1 stayed live, exit 0. It is reachable today
when the one day is larger than the budget, and a fix of fact 6 alone would reach it oftener.

**7. The index rewrite: holds, with its cause.** The letters stop at z (a day past it is
refused), so the field named six files `za` to `zf` by hand; the indexer's pattern takes one
letter and drops them. On copies of two field indexes the regeneration dropped those six
sections and changed 83 headings, and not one entry line of a kept section. The changed
headings were written by hand: KB as 1,000 bytes, and in one repository the hours of the day.

**8. The head is not counted: holds.** Ten entries of 4,090 bytes at the default budget make a
file of 41,275 bytes, 315 over. Of 273 rolled files in the portfolio, three are over by their
head (59, 131 and 285 bytes); four more are single entries larger than a file, as designed.

**9. A part cannot be split again: holds as a missing instruction, not as a defect.** The
refusal ("exists: a split is never rewritten") is the documented contract, and meets a parent
made whole again. On the part itself the script reports one topic, since a part has one `##`.
What works: write the new parts by hand, then `--reindex --lines` on the parent; `--check` then
passes. SETUP's T5 does not say so.

**10. `--check` after the split is made: holds, and has a second face.** With the split made
and both ROADMAP lines closed, the M14 and M15 flags come back, since the check reads the
report and the ROADMAP and never the target. Second face: every held item counts as a hold for
size. One field report's 11 holds wait for the owner, a home or another repository, and the
check asks for a split line for them. In the two repositories that met the flag, no target or
part is past the budget today.

## The audit skill

**11. Fix texts need a last check: holds by reading, not by a run.** The field journal of
2026-11-29 has the figures: later rounds disputed 83 earlier fix texts, the last check
corrected 57, and another audit's re-check corrected six. Neither the ROADMAP item nor the
audit skill's stop rule (R20, loop until dry) said so; the skill's step 5 re-verifies after the
apply, which is later than the sheet the owner decides on.

## Standing truth

The CLI facts are standing and are in the rule file. The scripts' facts are not standing: they
end with their fixes.
