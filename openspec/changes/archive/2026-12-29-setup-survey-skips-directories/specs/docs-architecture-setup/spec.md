# Spec Delta

## ADDED Requirements

### Requirement: The survey leaves out the directories it is told to
The survey SHALL take any number of directories to leave out, and SHALL neither list nor open
anything at or beneath one, itself or through a program it runs. Its output SHALL state how many
were left out and SHALL NOT name one, except inside a line it quotes from the project's own docs.
With none given, the output SHALL be the same as without the option.

#### Scenario: An umbrella holds a repository that is off limits
- **WHEN** the survey runs at an umbrella directory with one of its repositories left out
- **THEN** that repository is not listed, opened or named as a sub-project, the others are named,
  and the output says one directory was left out

#### Scenario: The git state is read around the directory
- **WHEN** a directory left out is tracked by the surveyed repository, or untracked in it
- **THEN** the git state counts the changed and untracked paths outside it, and git opens nothing
  in it

#### Scenario: A link leads into the directory
- **WHEN** a link or junction in the surveyed tree leads into a directory left out, or to one that
  holds it
- **THEN** neither the survey nor git follows it there

#### Scenario: A directory the survey lists by name is left out
- **WHEN** the directory left out is one the survey reports on, such as `docs/` or a journal's
  overflow directory
- **THEN** its content is not listed and its name is not reported as present

### Requirement: The survey refuses what it cannot honor
The survey SHALL exit with an error, before it lists anything and with no report printed, when a
directory to leave out does not exist, when it holds the launch directory, when an option has no
value, or when an argument is not one the survey knows.

#### Scenario: A mistyped option or directory
- **WHEN** the option's name is mistyped, or its value is not a directory on disk
- **THEN** the survey exits with an error that names what was given, and lists nothing

### Requirement: The survey reports a git query that fails
When git cannot give the state of the tree, the survey SHALL say so with git's message and SHALL
NOT report a clean tree.

#### Scenario: A damaged index
- **WHEN** the survey runs in a repository whose index git cannot read
- **THEN** the git line says the state was not read, and does not say the tree is clean

### Requirement: The setup skill says when to leave a directory out
The skill text SHALL say, at the step that runs the survey, that a directory a router or the owner
puts off limits is left out from the first run.

#### Scenario: A router puts a repository off limits
- **WHEN** a setup runs at a directory whose router says a repository in it is not to be listed,
  searched or read
- **THEN** the run's first survey command leaves that repository out
