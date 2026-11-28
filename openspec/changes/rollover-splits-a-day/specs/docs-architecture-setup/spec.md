## MODIFIED Requirements

### Requirement: The router's journal line names the overflow directories and the dated-record pattern
The router/tier guidance SHALL name the journals' overflow directories (`NOTEBOOK/`,
`CHANGELOG/`): a journal past its budget rolls its oldest days into a directory named for the
file, frozen files by date with an `INDEX.md`, the maintain skill's job. The
router's journal line SHALL state the project's dated-record pattern and that a dated citation
resolves by grep over a journal and its overflow directory.

#### Scenario: The router's journal line names the overflow directory and the pattern
- **WHEN** SETUP writes or aligns a project's CLAUDE.md router
- **THEN** its journal line states the dated-record pattern in force and that a journal's
  rolled periods live in `NOTEBOOK/` (and `CHANGELOG/`), a dated citation resolving by grep
  over the file and the directory
