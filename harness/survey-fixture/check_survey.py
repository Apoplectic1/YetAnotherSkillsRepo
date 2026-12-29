"""Script-level cases of the setup skill's survey.py.

python check_survey.py [<scratch dir>] [--skills <skills dir>]

The scratch dir defaults to a new temporary directory and must lie outside this repository;
--skills runs another copy of the skills tree (default: this repository's skills/, e.g. a `git
archive` of an earlier commit). Cases:
- the three fixtures held byte for byte to <name>.expected.txt here: baselined copies of the base
  TidePool, the reefstack root and the s8-field variant;
- --skip, on trees built in scratch. Each case reads the report, what the script listed and opened
  (../probe.py), and what git does: the git commands the script started are run again while listing
  the skipped directory is denied, and git warns when it tries. Each kind of tree also runs without
  --skip and must show the directory entered, so a blind probe or a denial that denies nothing fails;
- a git query that fails, the refusals, and -h / --help.
Prints one PASS or FAIL line per case; exits 0 when every case passes.
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
HARNESS = os.path.join(REPO, 'harness')
sys.path.insert(0, HARNESS)
from probe import Probe, denied, link, rd, under  # noqa: E402

argv = sys.argv[1:]
SKILLS = os.path.join(REPO, 'skills')
if '--skills' in argv:
    k = argv.index('--skills')
    SKILLS = os.path.abspath(argv[k + 1])
    del argv[k:k + 2]
ROOT = os.path.abspath(argv[0]) if argv else tempfile.mkdtemp(prefix='check_survey-')
assert not ROOT.startswith(REPO), 'the scratch dir must lie outside this repository'
os.makedirs(ROOT, exist_ok=True)
SURVEY = os.path.join(SKILLS, 'docs-architecture-setup', 'survey.py')
QUIET = ['--global', 'none', '--memory', 'none']
failed = 0
probe = Probe(ROOT)


def case(label, good, detail=''):
    global failed
    print(f"{'PASS' if good else 'FAIL'} {label}")
    if not good:
        failed += 1
        print('   ' + detail.replace('\n', '\n   ')[:3000])


def git(d, *args):
    subprocess.run(['git', '-C', d, '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'core.autocrlf=false', *args],
                   capture_output=True, check=True)


def baseline(d):
    git(d, 'init', '-q')
    git(d, 'config', 'core.autocrlf', 'false')
    git(d, 'add', '-A')
    git(d, 'commit', '-qm', 'baseline')


def write(d, p, text):
    q = os.path.join(d, *p.split('/'))
    os.makedirs(os.path.dirname(q), exist_ok=True)
    with open(q, 'w', encoding='utf-8', newline='') as f:
        f.write(text)


def run(cwd, *args):
    return probe.run(SURVEY, cwd, *args)


def git_enters(off):
    """What git says of the directory off when the last run's git commands run again with listing it denied."""
    said = []
    with denied(off):
        for cmd, cwd in probe.commands:
            if 'git' in str(cmd).split('-C')[0]:
                r = subprocess.run(cmd, cwd=cwd, capture_output=True, encoding='utf-8', errors='replace')
                said += [l for l in r.stderr.split('\n') if 'could not open directory' in l]
    return said


# the fixtures, byte for byte
def fixture(name, base, variant=None):
    d = probe.fresh('fixture-' + name)
    shutil.copytree(os.path.join(HARNESS, base), d, ignore=shutil.ignore_patterns('__pycache__'))
    if variant:
        subprocess.run([sys.executable, os.path.join(HARNESS, base + '-variants', variant, 'build_variant.py'),
                        os.path.join(HARNESS, base), d], capture_output=True, check=True)
    baseline(d)
    code, out, err, _ = run(d, d, '--root', d, *QUIET)
    want = rd(os.path.join(HERE, name + '.expected.txt'))
    case(f'fixture: {name}', code == 0 and out == want, f'exit {code}; {err[-300:]}\n--- got\n{out}--- want\n{want}')


fixture('tidepool', 'tidepool-fixture')
fixture('reefstack', 'reefstack-fixture')
fixture('s8-field', 'tidepool-fixture', 's8-field')

# --skip on an umbrella: the directory a repository of its own, untracked in it, or tracked by it
ONE = '  skipped by --skip: 1 directory, never listed or opened\n'
UMBRELLA = {'CLAUDE.md': '# Umbrella\n\nCharter: the map.\n', 'Open/CLAUDE.md': '# Open\n', 'Open/a.md': 'a\n'}
RETIRED = {'Retired/board.md': '# Board\n', 'Retired/src/pins.c': 'int a;\n', 'Retired/docs/pinout.md': '# Pins\n'}


def control(label, d, off, *want):
    code, out, err, touched = run(d, '.', '--root', d, *QUIET)
    seen, entered = under(touched, off), git_enters(off)
    lacks = [s for s in want if s not in out]
    case(label, code == 0 and f'os.scandir {off}' in seen and entered and not lacks and 'skip' not in out.replace('flag-and-skip', ''),
         f'exit {code}; {err[-300:]}\ntouched: {seen}\ngit: {entered}\nmissing: {lacks}\n{out}')


def skip_case(label, d, off, args, gone, *want, dirs=None):
    """Passes when the report lacks every string of gone and holds every one of want, nothing in dirs (off) was
    touched by the script, and git does not try to open off."""
    code, out, err, touched = run(d, '.', '--root', d, *QUIET, *args)
    seen, entered = under(touched, *(dirs or [off])), git_enters(off)
    bad, lacks = [s for s in gone if s in out], [s for s in want if s not in out]
    case(label, code == 0 and not seen and not entered and not bad and not lacks,
         f'exit {code}; {err[-300:]}\ntouched: {seen}\ngit: {entered}\nnamed: {bad}\nmissing: {lacks}\n{out}')


def changed(d):
    """Two paths outside Retired, two in it."""
    write(d, 'Open/a.md', 'changed\n')
    write(d, 'new.md', 'n\n')


own = probe.tree('own-repository', UMBRELLA | RETIRED | {'Retired/CLAUDE.md': '# Board\n'})
git(os.path.join(own, 'Retired'), 'init', '-q')
write(own, '.gitignore', '/Retired/\n')
baseline(own)
skip_case('--skip: a repository of its own is not entered nor named, the other sub-project is', own,
          os.path.join(own, 'Retired'), ['--skip', 'Retired'], ['Retired'], 'sub-project Open/', ONE, 'git: clean tree')

loose = probe.tree('untracked', UMBRELLA)
baseline(loose)
for p, text in RETIRED.items():
    write(loose, p, text)
changed(loose)
off = os.path.join(loose, 'Retired')
control('without --skip, untracked: the probe and git both enter it', loose, off, 'git: 3 changed or untracked')
skip_case('--skip, untracked: neither the script nor git enters it, the git state counts the rest', loose, off,
          ['--skip', 'Retired'], ['Retired'], ONE, 'git: 2 changed or untracked')

held = probe.tree('tracked', UMBRELLA | RETIRED)
baseline(held)
changed(held)
write(held, 'Retired/board.md', 'changed\n')
write(held, 'Retired/new.md', 'n\n')
off = os.path.join(held, 'Retired')
control('without --skip, tracked: the probe and git both enter it', held, off, 'git: 4 changed or untracked')
skip_case('--skip, tracked: neither the script nor git enters it, the git state counts the rest', held, off,
          ['--skip', 'Retired'], ['Retired'], ONE, 'git: 2 changed or untracked')
if os.name == 'nt':
    skip_case('--skip, tracked, its name typed in another case', held, off, ['--skip', 'RETIRED'], ['Retired'], ONE,
              'git: 2 changed or untracked')

# a launch beneath the repository's root, the name one that a pattern would read as a class
deep = probe.tree('beneath', {'top.md': 't\n'} | {'area/' + k: v for k, v in UMBRELLA.items()}
                  | {k.replace('Retired', 'area/old [board]'): v for k, v in RETIRED.items()})
baseline(deep)
area, off = os.path.join(deep, 'area'), os.path.join(deep, 'area', 'old [board]')
changed(area)
write(deep, 'area/old [board]/new.md', 'n\n')
control('without --skip, a launch beneath the repository\'s root: both enter it', area, off, 'git: 3 changed or untracked')
skip_case('--skip, a launch beneath the repository\'s root, a name with brackets and a space', area, off,
          ['--skip', 'old [board]'], ['old [board]'], ONE, 'git: 2 changed or untracked')

# links: one to the skipped directory, one to a directory that holds it
far = probe.tree('linked', {'Launch/' + k: v for k, v in UMBRELLA.items()}
                 | {k.replace('Retired', 'Out/Retired'): v for k, v in RETIRED.items()} | {'Out/other.md': 'o\n'})
launch, off = os.path.join(far, 'Launch'), os.path.join(far, 'Out', 'Retired')
baseline(launch)
link(off, os.path.join(launch, 'board'))
link(os.path.join(far, 'Out'), os.path.join(launch, 'all'))
changed(launch)
skip_case('--skip, links to it and to a directory that holds it: not followed into it', launch, off,
          ['--skip', '../Out/Retired'], ['Retired', 'board'], ONE, 'git: 2 changed or untracked',
          dirs=[off, os.path.join(launch, 'board'), os.path.join(launch, 'all', 'Retired')])

# each directory the survey lists by name
named = probe.tree('named', {
    'CLAUDE.md': '# P\n\nCharter: the router. `ARCHITECTURE.md`, `NOTEBOOK.md`.\n', 'src/a.py': 'a = 1\n',
    'ARCHITECTURE.md': '# A\n\nCharter: mechanics.\n\n## Pins\n', 'ARCHITECTURE/pins.md': '# Pins\n',
    'NOTEBOOK.md': '# N\n\nCharter: findings.\n', 'NOTEBOOK/2026-01-01.md': '## 2026-01-01\n',
    'docs/2026-01-02 - a record.md': '# R\n', 'docs/archive/spent.md': '# S\n',
    'openspec/changes/archive/x/design.md': '# D\n', '.claude/skills/pins/SKILL.md': '# S\n',
    '.claude/rules/pins.md': '# always on\n'})
baseline(named)
NAMES = ['docs', 'NOTEBOOK', 'ARCHITECTURE', 'openspec', '.claude/skills', '.claude/rules']
skip_case('--skip on each directory the survey lists by name: none listed, none reported present or missing', named,
          os.path.join(named, 'docs'), [a for x in NAMES for a in ('--skip', x)],
          ['docs/', 'NOTEBOOK/', 'ARCHITECTURE/', 'openspec', '.claude/skills', '.claude/rules', 'split:'], 'skipped by --skip: 6 directories',
          'git: clean tree', dirs=[os.path.join(named, x) for x in NAMES[:5]])  # the chain row reads the rules, as the harness does

# a git query that fails
bad = probe.tree('damaged', UMBRELLA | RETIRED)
baseline(bad)
write(bad, '.git/index', 'not an index\n' * 9)
for args in ([], ['--skip', 'Retired']):
    code, out, err, _ = run(bad, '.', '--root', bad, *QUIET, *args)
    case(f'a damaged index{", --skip" if args else ""}: the state is said to be unread, never a clean tree',
         code == 0 and 'git: the state was not read (' in out and 'clean tree' not in out, f'exit {code}; {err[-300:]}\n{out}')


# the refusals and the usage
def refused(label, says, *args):
    code, out, err, touched = run(held, *args)
    listed = [x for x in under(touched, held) if not x.startswith('open ')]
    case(label, code != 0 and not out and says in err and 'Traceback' not in err and not listed,
         f'exit {code}; stderr: {err[-500:]}\nlisted: {listed}\nstdout: {out}')


refused('refused: --skip names no directory', 'Retird', '.', '--root', held, *QUIET, '--skip', 'Retird')
refused('refused: --skip names a file', 'CLAUDE.md', '.', '--root', held, *QUIET, '--skip', 'CLAUDE.md')
refused('refused: --skip holds the launch directory', 'holds the launch directory', '.', '--root', held, *QUIET, '--skip', '..')
refused('refused: --skip is the launch directory', 'holds the launch directory', '.', '--root', held, *QUIET, '--skip', '.')
refused('refused: --skip with no value', '--skip', '.', '--root', held, *QUIET, '--skip')
refused('refused: a mistyped option', '--skp', '.', '--root', held, *QUIET, '--skp', 'Retired')
refused('refused: a second directory', 'Open', '.', 'Open', '--root', held, *QUIET)
for flag in ('-h', '--help'):
    code, out, err, touched = run(held, flag)
    case(f'{flag}: the usage on stdout, exit 0, nothing listed',
         code == 0 and not err and '--skip <dir>' in out and not under(touched, held), f'exit {code}; stderr: {err[-300:]}')

print(f'{failed} failed' if failed else 'all cases pass')
sys.exit(1 if failed else 0)
