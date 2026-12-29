# Design

## Context

See `proposal.md` for the motivation and `docs/2026-12-29 - field-sweep-facts-reproduced.md` for
each fault's input and output. What shapes the approach:

- `rollover.py` compares a day with the budget in one place, packs with `pack()`, and writes the
  head after the packing. The live header, the note and the undated units are never in the sum.
- Two field journals are down to one day today. Neither's live header states an order; the heads
  of their rolled files do ("Newest at the bottom"). Over the portfolio's 38 live journals, every
  statement found agrees with the journal's dates.
- Indexes in the field carry hand-written facts: 83 section headings with hours or sizes of their
  own, and two headers that say why a rolled file's size moved.
- Of the field reports with a held section, some head it for size and some for the owner's word.

## Goals / Non-Goals

**Goals:**
- No run that reports success leaves a journal misordered, a file past its budget unnamed, or an
  index line lost.
- `--check` flags only what is owed.

**Non-Goals:**
- Repairing indexes or rolled files already written. The portfolio's are complete.
- A journal whose dates are out of order within the file.
- `split_doc.py`: its refusal is the contract.

## Decisions

### D1: The order comes from the dates, and from statements only when there is one date

Two or more dates decide as they do now. With one date, collect the statements ("newest first",
"newest last", "newest at the top", "newest at the bottom", across a wrapped quote line) from
the live header and from every rolled file's head. They must agree. The heads alone are not
trusted over the header, since a run with the old fault would have written the wrong word there.

`--order` answers the refusal. Given with dates that contradict it, it is refused too.

Rejected: the file's name (NOTEBOOK last, CHANGELOG first): this repository's own NOTEBOOK is
newest first. Rejected: the hours in the titles, which most journals do not carry.

### D2: One sum decides the live share

`fixed` is the header, the note when it will be added, and the undated units. The room for dated
entries is the budget less `fixed`; the share is the smaller of the keep share and that room.

- The newest day stays whole when it fits the room, as now.
- Otherwise its newest entries stay, up to the share and at least one.
- Older whole days join while the sum fits the share.

So a journal with a small header behaves as before, and the change shows only where the live
file would have stayed past its budget. When one entry and `fixed` pass the budget the script
keeps the entry and prints the live size and the undated share: the operator's lever is the
undated section, and only the operator can shorten it.

### D3: The head is built before the packing

The head's text depends on the file's name and dates, so it is a function called while packing:
`pack()` takes the room of piece *n*, which is the budget less that piece's own head. A day needs
letters when it does not fit a whole-day file with its head. A single entry past the room is a
file alone, named in the output when the file is past the budget.

Rejected: a fixed allowance for the head. It is wrong by a few bytes in one direction or the
other, and the budget test would then need a tolerance.

### D4: Past z, the name grows

The successor of `z` is `za`, of `za` is `zb`, of `zz` is `zza`. The names sort in that order by
plain string comparison (`.` sorts before a letter), so the sweep's watermark and every sorted
listing stay right. It is also what the field did by hand for six files, which now read as
native. The accepted form is `z*[a-z]`, in one constant both scripts share.

### D5: A rollover inserts into the index; the indexer rewrites it

`write_index()` stays as the whole rewrite, reached from the command line. The rollover calls a
second function that reads `INDEX.md`, finds the sections by their `` ## `<file>` `` headings,
and inserts the sections that are missing at their place in file order. The rolled files never
change, so nothing already in the index can need rewriting. A rolled file with no section gains
one even if this run did not roll it, which closes a loss left by an earlier rewrite.

The index's note says "regenerated at each rollover". The text written for a new index says what
now happens; an existing one keeps its bytes until someone regenerates it by hand.

Rejected: keep regenerating and carry over the hand-written headings: it needs a rule for which
differences are deliberate.

### D6: M14 is judged against the target on disk

The held section (or, with no such section, the counted lines) is searched for `.md` names. Kept:
a doc of the target set, a part of one, or any path that exists under the project. Left out: a
journal, its rolled files and a dated record, which are sources. Then, for each:

- past the budget: owed;
- a doc of the target set that is not on disk: owed, since nothing shows it is within its size.

Where the heading or the line names M14, the report itself says the hold is for size, so two
more are owed: an unsplit doc of the target set past half the budget (M9's content test may
hold a graduate there), and a hold that names no target. Without M14 the half would flag holds
that only wait for an answer: one field report lists 28 of them, one naming a VERIFICATION of
30 KB (its ROADMAP has split lines of its own today, so the flag would come once they close). Tried on the newest report of every field repository that has holds (three), the rule
flags none, and none of the three has a target or part past its budget among those it names. The flag goes silent only on evidence. The existing expected files do
not change: their holds have either the line or a target that is absent or past its size.

Rejected: reading the ROADMAP as it stood at the report's commit: a report and its ROADMAP lines
may land in different commits.

### D7: M15 gets a moment, not a test

A placed graduate leaves nothing on disk that a script can tie to the report's sentence. The
check is the run's own read-back, so step 5 says when: before the report is committed. The flag
itself does not change.

### D8: The sweep's "newest first" for one day goes

`sweep.py` prints an order from `>=` on the first and last dates, so a one-day journal always
reads "newest first". An agent answering D1's refusal would look there. It prints "one day".

### D9: No subagent reps

The three clauses of skill text describe what the scripts do or when to run one. They add no
judgment for a rep to measure; the same call was made for `maintain-tools-field-fixes`. The
scripts carry the change, and their cases are seen failing first.

## Risks / Trade-offs

- [A one-day journal that states no order is now refused, where it used to roll] -> the message
  names `--order`. None in the portfolio is in that state today.
- [A header phrase such as "newest first" about something else is read as the order] -> it is
  read only when the dates are silent, and a disagreement with the rolled heads is refused.
- [A size hold in a section headed for the owner, its target written without `.md`, is no longer
  flagged] -> the sources mode still marks every target past its budget at the next sweep.
- [Rolled files now hold slightly less] -> three field files were over by 59 to 285 bytes; none
  is rewritten.
