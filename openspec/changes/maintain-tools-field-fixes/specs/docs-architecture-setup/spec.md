## ADDED Requirements

### Requirement: The split tool prints its usage
`split_doc.py` SHALL take `-h` or `--help` anywhere on the command line as a request for the
usage: the module's usage on stdout, exit 0, nothing on stderr, and nothing read or written.

#### Scenario: Help is not a doc
- **WHEN** `split_doc.py` runs with `--help` or `-h` as its only argument, in an empty directory
- **THEN** it prints its usage and exits 0, and the directory stays empty
