# Spec Delta

## ADDED Requirements

### Requirement: The scope step leaves out the directories it is told to
The scope step SHALL take any number of directories to leave out, and SHALL neither list nor open
anything at or beneath one, whether it lies beside the launch directory, above it or inside it.
Its output SHALL NOT name one, except inside a line it quotes from the project's own docs. With
none given, the output SHALL be the same as without the option.

#### Scenario: A sibling holds a file whose name matches an unresolved path
- **WHEN** an in-scope doc cites a path that does not resolve, a sibling repository holds a file
  of that name, and the sibling is left out
- **THEN** nothing in the sibling is listed or opened, and the output does not name it; without
  the option the output names the sibling's file

#### Scenario: The other siblings are still read
- **WHEN** one sibling is left out and another holds a file matching an unresolved path
- **THEN** the output names the other sibling's file as before

#### Scenario: The router names a file in a directory left out
- **WHEN** the router or a reference doc names a file in a directory left out, or cites a section
  of one
- **THEN** the file is not in scope and is not opened

#### Scenario: The launch directory holds the directory left out
- **WHEN** the step runs from an umbrella directory and one of the repositories in it is left out
- **THEN** that repository is not listed, nor named as a sub-project, and the others are

#### Scenario: A link leads into a directory left out
- **WHEN** an in-scope doc cites a path through a link or junction that leads into a directory
  left out
- **THEN** the file it leads to is not opened

### Requirement: The scope step says how much it left out
The scope step's output SHALL state the number of directories left out and the number of citations
that lead into one, and SHALL NOT report such a citation as unresolved.

#### Scenario: Citations into a directory left out are counted
- **WHEN** an in-scope doc cites two paths in a directory left out, one written from the launch
  directory and one from an ancestor router's directory
- **THEN** the cross-reference part of the output counts two citations not checked and lists
  neither as missing from the tree

### Requirement: A directory that cannot be left out is refused
The scope step SHALL exit with an error, before it lists anything and with no report printed, when
a directory to leave out does not exist, when it holds the launch directory, when the option has
no value, or when an argument is not one the step knows.

#### Scenario: A mistyped directory
- **WHEN** the directory to leave out is not a directory on disk
- **THEN** the step exits with an error that names the value and the directory it was read against

#### Scenario: A mistyped option
- **WHEN** the option's own name is mistyped
- **THEN** the step exits with an error that names the argument, and lists nothing

### Requirement: The skill says when to leave a directory out
The skill text SHALL say, at the step that runs the scope script, that a directory a router or the
owner puts off limits is left out from the first run.

#### Scenario: A router puts a sibling off limits
- **WHEN** an audit runs in a repository whose ancestor router says a sibling is not to be listed,
  searched or read
- **THEN** the run's first scope command leaves that sibling out
