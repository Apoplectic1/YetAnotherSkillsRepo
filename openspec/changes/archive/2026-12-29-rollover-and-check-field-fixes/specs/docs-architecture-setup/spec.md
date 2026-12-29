# Spec Delta

## ADDED Requirements

### Requirement: A part of a split doc is split again by hand and reindexed
The skill text SHALL say how a part of a split doc past its budget is split again: the new parts
are written by hand in the same directory, each with its own `##` heading, and `split_doc.py
--reindex --lines` on the parent enters them. The script SHALL keep refusing to split into a
directory that exists.

#### Scenario: A part past the budget is split again
- **WHEN** an author moves half of a part into a new file of the same directory under a `##`
  heading of its own, and runs `--reindex` on the parent with a lines file naming that heading
- **THEN** the index lists both parts with their sizes and lines, the shrunk part is put to
  review, and `--check` finds nothing stale

#### Scenario: A second split into the directory is refused
- **WHEN** `split_doc.py --apply` runs on a doc past the budget whose directory exists
- **THEN** it exits naming the directory and writes nothing
