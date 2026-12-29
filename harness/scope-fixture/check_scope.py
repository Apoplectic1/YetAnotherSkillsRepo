"""Script-level cases of the audit skill's scope.py.

python check_scope.py [<scratch dir>] [--skills <skills dir>]

The scratch dir defaults to a new temporary directory and must lie outside this repository;
--skills runs another copy of the skills tree (default: this repository's skills/, e.g. a `git
archive` of an earlier commit). Cases:
- the three fixtures held byte for byte to <name>.expected.txt here: the base TidePool, the
  audit-scope variant from PulseMonitor/, the fat-chain root;
- --skip, on umbrellas built in scratch (a router, the launch repository, a retired sibling, an
  open one). Each case reads the report and what the process touched: a sitecustomize.py put on
  PYTHONPATH logs every directory listed and file opened, by the script and its child processes.
  The first case runs without --skip and must see the retired sibling in both, so a blind probe
  fails;
- the refusals: an error, no report, nothing listed; and -h / --help, the usage.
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
argv = sys.argv[1:]
SKILLS = os.path.join(REPO, 'skills')
if '--skills' in argv:
    k = argv.index('--skills')
    SKILLS = os.path.abspath(argv[k + 1])
    del argv[k:k + 2]
ROOT = os.path.abspath(argv[0]) if argv else tempfile.mkdtemp(prefix='check_scope-')
assert not ROOT.startswith(REPO), 'the scratch dir must lie outside this repository'
os.makedirs(ROOT, exist_ok=True)
SCOPE = os.path.join(SKILLS, 'docs-architecture-audit', 'scope.py')
QUIET = ['--global', 'none', '--memory', 'none']
failed = 0

PROBE = os.path.join(ROOT, 'probe')
LOG = os.path.join(ROOT, 'touched.log')
os.makedirs(PROBE, exist_ok=True)
with open(os.path.join(PROBE, 'sitecustomize.py'), 'w', encoding='utf-8', newline='') as f:
    f.write('''import os, sys
_log = os.environ.get('SCOPE_TOUCH_LOG')
if _log:
    _fd = os.open(_log, os.O_WRONLY | os.O_CREAT | os.O_APPEND | getattr(os, 'O_BINARY', 0))
    def _hook(event, args):
        if event in ('os.scandir', 'os.listdir', 'open') and args and isinstance(args[0], str):
            os.write(_fd, f'{event}\\t{os.path.abspath(args[0])}\\n'.encode('utf-8', 'replace'))
    sys.addaudithook(_hook)
''')


def case(label, good, detail=''):
    global failed
    print(f"{'PASS' if good else 'FAIL'} {label}")
    if not good:
        failed += 1
        print('   ' + detail.replace('\n', '\n   ')[:3000])


def rd(p):
    return open(p, encoding='utf-8', newline='').read()


def fresh(name):
    d = os.path.join(ROOT, name)
    if os.path.exists(d):
        shutil.rmtree(d)
    return d


def tree(name, files):
    """A directory of ROOT holding files, a dict of relative path to text."""
    d = fresh(name)
    for p, text in files.items():
        q = os.path.join(d, *p.split('/'))
        os.makedirs(os.path.dirname(q), exist_ok=True)
        with open(q, 'w', encoding='utf-8', newline='') as f:
            f.write(text)
    return d


def run(cwd, *args):
    """scope.py in cwd: exit code, report, error text, and the (event, path) pairs of what it touched."""
    if os.path.exists(LOG):
        os.remove(LOG)
    env = dict(os.environ, PYTHONPATH=PROBE, SCOPE_TOUCH_LOG=LOG)
    r = subprocess.run([sys.executable, SCOPE, *args], capture_output=True, cwd=cwd, env=env,
                       encoding='utf-8', errors='replace')
    return r.returncode, r.stdout, r.stderr, [tuple(l.split('\t', 1)) for l in rd(LOG).split('\n') if l]


def under(touched, *dirs):
    roots = [os.path.normcase(os.path.abspath(x)) for x in dirs]
    return [f'{e} {p}' for e, p in touched
            if any(os.path.normcase(p) == r or os.path.normcase(p).startswith(r + os.sep) for r in roots)]


def link(target, at):
    if os.name == 'nt':
        import _winapi
        _winapi.CreateJunction(target, at)
    else:
        os.symlink(target, at, target_is_directory=True)


# the fixtures, byte for byte
def fixture(name, base, variant=None, launch='.'):
    d = fresh('fixture-' + name)
    shutil.copytree(os.path.join(HARNESS, base), d, ignore=shutil.ignore_patterns('__pycache__'))
    if variant:
        shutil.copytree(os.path.join(HARNESS, base + '-variants', variant), d, dirs_exist_ok=True)
    code, out, err, _ = run(d, os.path.join(d, launch), '--root', d, *QUIET)
    want = rd(os.path.join(HERE, name + '.expected.txt'))
    case(f'fixture: {name}', code == 0 and out == want, f'exit {code}; {err[-300:]}\n--- got\n{out}--- want\n{want}')


fixture('tidepool', 'tidepool-fixture')
fixture('pulsemonitor', 'reefstack-fixture', 'audit-scope', 'PulseMonitor')
fixture('fat-chain-root', 'reefstack-fixture', 'fat-chain')

# --skip: an umbrella whose launch repository cites two paths it does not hold, one in each sibling
BASE = {
    'CLAUDE.md': '# Umbrella\n\nThree repositories.\n',
    'Launch/CLAUDE.md': '# Launch\n\n- `ARCHITECTURE.md`: the shape.\n',
    'Launch/ARCHITECTURE.md': '# Architecture\n\nThe pins are in `docs/pinout.md`, the clocks in `docs/clocks.md`.\n',
    'Retired/CLAUDE.md': '# Board\n',
    'Retired/DOMAIN.md': '# Domain\n\n## Clocks\n',
    'Retired/docs/pinout.md': '# Pins\n',
    'Open/CLAUDE.md': '# Open\n',
    'Open/docs/clocks.md': '# Clocks\n',
}


def skip_case(label, code, out, err, touched, gone, dirs, *want, absent=()):
    """Passes when the report lacks every string of gone and absent and holds every one of want, and nothing in dirs
    was touched."""
    seen = under(touched, *dirs)
    bad = [s for s in (*gone, *absent) if s in out]
    lacks = [s for s in want if s not in out]
    case(label, code == 0 and not seen and not bad and not lacks,
         f'exit {code}; {err[-300:]}\ntouched: {seen}\nnamed: {bad}\nmissing: {lacks}\n{out}')


ONE = '  skipped by --skip: 1 directory, never listed or opened\n'
u = tree('umbrella', BASE)
launch, retired, opened = (os.path.join(u, x) for x in ('Launch', 'Retired', 'Open'))
code, out, err, touched = run(launch, '.', '--root', u, *QUIET)
case('without --skip: the report names the retired sibling\'s file and the probe sees it listed',
     code == 0 and '../Retired/docs/pinout.md' in out and '../Open/docs/clocks.md' in out
     and f'os.scandir {retired}' in under(touched, retired) and 'skip' not in out,
     f'exit {code}; {err[-300:]}\ntouched: {under(touched, retired)}\n{out}')
skip_case('--skip: the sibling is not entered nor named, the open sibling still is',
          *run(launch, '.', '--root', u, *QUIET, '--skip', '../Retired'), ['Retired'], [retired],
          '`docs/pinout.md`: not in the tree -> R19', '../Open/docs/clocks.md', ONE,
          '  citations into a skipped directory: 0, not checked\n')
skip_case('--skip given before the launch directory, both absolute, from elsewhere',
          *run(ROOT, '--skip', retired, launch, '--root', u, *QUIET), ['Retired'], [retired],
          '../Open/docs/clocks.md', ONE)
skip_case('--skip twice: neither sibling',
          *run(launch, '.', '--root', u, *QUIET, '--skip', '../Retired', '--skip', '../Open'), ['Retired', 'Open'],
          [retired, opened], '`docs/clocks.md`: not in the tree', 'skipped by --skip: 2 directories')
skip_case('--skip from the umbrella: no sub-project line for it, the others kept',
          *run(u, '.', '--root', u, *QUIET, '--skip', 'Retired'), ['Retired'], [retired],
          'sub-project Launch/', 'sub-project Open/', ONE)
n = tree('no-router', {k: v for k, v in BASE.items() if k != 'CLAUDE.md'})
skip_case('--skip with no router above (the parent directory indexed)',
          *run(os.path.join(n, 'Launch'), '.', '--root', n, *QUIET, '--skip', '../Retired'), ['Retired'],
          [os.path.join(n, 'Retired')], 'beside this repository at ../Open/docs/clocks.md', ONE)

# citations that lead into the skipped directory
c = tree('cited', BASE | {
    'Launch/CLAUDE.md': '# Launch\n\n- `ARCHITECTURE.md`: the shape.\n- `../Retired/DOMAIN.md`: the board.\n',
    'Launch/ARCHITECTURE.md': '# Architecture\n\nPins: `Retired/docs/pinout.md`.\nClocks: `../Retired/DOMAIN.md` § Clocks.\n'})
skip_case('--skip: a file the router names there is not in scope nor opened, four citations counted',
          *run(os.path.join(c, 'Launch'), '.', '--root', c, *QUIET, '--skip', '../Retired'), ['Retired', 'DOMAIN.md'],
          [os.path.join(c, 'Retired')], '  none\n', ONE,
          '  citations into a skipped directory: 4, not checked\n')
two = tree('two-citations', BASE | {
    'Launch/ARCHITECTURE.md': '# Architecture\n\nPins: `Retired/docs/pinout.md`. Domain: `../Retired/DOMAIN.md`.\n'})
skip_case('--skip: a citation from the launch directory and one from the umbrella, two counted',
          *run(os.path.join(two, 'Launch'), '.', '--root', two, *QUIET, '--skip', '../Retired'), ['Retired'],
          [os.path.join(two, 'Retired')], '  none\n', '  citations into a skipped directory: 2, not checked\n')
j = tree('linked', BASE | {
    'Launch/CLAUDE.md': '# Launch\n\n- `ARCHITECTURE.md`: the shape.\n- `board/DOMAIN.md`: the board.\n'})
link(os.path.join(j, 'Retired'), os.path.join(j, 'Launch', 'board'))
skip_case('--skip: a link in the launch directory that leads there',
          *run(os.path.join(j, 'Launch'), '.', '--root', j, *QUIET, '--skip', '../Retired'), ['Retired', 'board/'],
          [os.path.join(j, 'Retired'), os.path.join(j, 'Launch', 'board')],
          '  citations into a skipped directory: 1, not checked\n')

# directories inside the launch directory, each one the script lists by name
i = tree('inside', BASE | {
    'Launch/docs/old/pinout.md': '# Pins\n', 'Launch/docs/2026-01-02 - a record.md': '# A record\n',
    'Launch/docs/archive/spent.md': '# Spent\n', 'Launch/NOTEBOOK/2026-01-01.md': '## 2026-01-01\n',
    'Launch/openspec/specs/pins/spec.md': '# pins\n', 'Launch/ARCHITECTURE/pins.md': '# ARCHITECTURE: Pins\n'})
il = os.path.join(i, 'Launch')
skip_case('--skip docs/old: a directory inside the launch directory, its parent still read',
          *run(il, '.', '--root', i, *QUIET, '--skip', 'docs/old'), ['docs/old'], [os.path.join(il, 'docs', 'old')],
          'docs/ (1 unrouted dated records)', ONE)
names = ['docs', 'NOTEBOOK', 'openspec', 'ARCHITECTURE']
skip_case('--skip docs, NOTEBOOK, openspec, ARCHITECTURE: each directory the script would list by name',
          *run(il, '.', '--root', i, *QUIET, *[a for x in names for a in ('--skip', x)]),
          ['docs/ ', 'docs/archive', 'NOTEBOOK/', 'openspec/', 'ARCHITECTURE/'], [os.path.join(il, x) for x in names],
          'skipped by --skip: 4 directories')


# the refusals
def refused(label, says, *args):
    code, out, err, touched = run(launch, *args)
    listed = [x for x in under(touched, u) if not x.startswith('open ')]
    case(label, code != 0 and not out and says in err and 'Traceback' not in err and not listed,
         f'exit {code}; stderr: {err[-500:]}\nlisted: {listed}\nstdout: {out}')


refused('refused: --skip names no directory', '../Retird', '.', '--root', u, *QUIET, '--skip', '../Retird')
refused('refused: --skip names a file', 'CLAUDE.md', '.', '--root', u, *QUIET, '--skip', 'CLAUDE.md')
refused('refused: --skip holds the launch directory', 'holds the launch directory', '.', '--root', u, *QUIET, '--skip', '..')
refused('refused: --skip is the launch directory', 'holds the launch directory', '.', '--root', u, *QUIET, '--skip', '.')
refused('refused: --skip with no value', '--skip', '.', '--root', u, *QUIET, '--skip')
refused('refused: a mistyped option', '--skp', '.', '--root', u, *QUIET, '--skp', '../Retired')
refused('refused: a second directory', '../Open', '.', '../Open', '--root', u, *QUIET)
for flag in ('-h', '--help'):
    code, out, err, touched = run(launch, flag)
    case(f'{flag}: the usage on stdout, exit 0, nothing listed',
         code == 0 and not err and '--skip <dir>' in out and not under(touched, u), f'exit {code}; stderr: {err[-300:]}')

print(f'{failed} failed' if failed else 'all cases pass')
sys.exit(1 if failed else 0)
