"""Script-level cases of the maintain skill's sweep.py, and the usage case of every journal and split tool.

python check_sweep.py [<scratch dir>] [--skills <skills dir>]

The scratch dir defaults to a new temporary directory and must lie outside this repository (a copy's
parent must hold no CLAUDE.md, or the portfolio line appears); --skills runs another copy of the
skills tree (default: this repository's skills/, e.g. a `git archive` of an earlier commit). Cases:
the sources mode on copies of the base TidePool, the big-journal and fat-arch variants and the
split-roadmap fixture, and --check on the crafted checked/, unchecked/, empty/ and split-roadmap/
fixtures, each held byte for byte to <name>.expected.txt here (split-roadmap's check to
split-roadmap-check.expected.txt); the sources mode reading a watermark slot that names no rolled
file as stated, and marking a split index padded past the budget; --check printing -> M14 for a
held promotion once the split-job line is dropped from the part (the split's apparatus, its note,
Parts list and part headers, never counted), and only while a target the hold names is past its size
on disk: seven crafted projects with the split made, holds that wait for an answer, a pending split, a
large source beside a small target, and no target named; the sources mode giving a journal of one day
no order; --check refusing a split index that lists a missing
part; and
-h / --help on sweep.py, rollover.py, journal_index.py and split_doc.py: the usage on stdout, exit
0, nothing on stderr, nothing written. Prints one PASS or FAIL line per case; exits 0 when every
case passes.
"""
import ast
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
FIX = os.path.join(REPO, 'harness', 'tidepool-fixture')
VAR = os.path.join(REPO, 'harness', 'tidepool-fixture-variants')
argv = sys.argv[1:]
SKILLS = os.path.join(REPO, 'skills')
if '--skills' in argv:
    k = argv.index('--skills')
    SKILLS = os.path.abspath(argv[k + 1])
    del argv[k:k + 2]
ROOT = os.path.abspath(argv[0]) if argv else tempfile.mkdtemp(prefix='check_sweep-')
assert not ROOT.startswith(REPO), 'the scratch dir must lie outside this repository'
os.makedirs(ROOT, exist_ok=True)
SWEEP = os.path.join(SKILLS, 'docs-architecture-maintain', 'sweep.py')
failed = 0


def case(label, good, detail=''):
    global failed
    print(f"{'PASS' if good else 'FAIL'} {label}")
    if not good:
        failed += 1
        print('   ' + detail.replace('\n', '\n   ')[:3000])


def rd(p):
    return open(p, encoding='utf-8', newline='').read()


def copy(src, name):
    d = os.path.join(ROOT, name)
    if os.path.exists(d):
        shutil.rmtree(d)
    shutil.copytree(src, d, symlinks=True, ignore=shutil.ignore_patterns('__pycache__'))
    return d


def run(script, *args, cwd=None):
    r = subprocess.run([sys.executable, script, *args], capture_output=True, cwd=cwd,
                       encoding='utf-8', errors='replace')
    return r.returncode, r.stdout, r.stderr


def expect(label, name, *args):
    code, out, err = run(SWEEP, *args)
    want = rd(os.path.join(HERE, name + '.expected.txt'))
    case(label, code == 0 and out == want,
         f'exit {code}; stderr: {err.strip()[-300:]}\n--- got\n{out}--- want\n{want}')


# the sources mode on the three TidePool copies (the variants built as harness/README describes)
expect('sources: base TidePool', 'tidepool', copy(FIX, 'tidepool'))
d = copy(FIX, 'big-journal')
shutil.copyfile(os.path.join(VAR, 'big-journal', 'NOTEBOOK.md'), os.path.join(d, 'NOTEBOOK.md'))
with open(os.path.join(d, 'ARCHITECTURE.md'), 'a', encoding='utf-8', newline='') as f:
    f.write(rd(os.path.join(VAR, 'big-journal', 'ARCHITECTURE-append.md')))
expect('sources: big-journal', 'big-journal', d)
d = copy(FIX, 'fat-arch')
shutil.copyfile(os.path.join(VAR, 'fat-arch', 'ARCHITECTURE.md'), os.path.join(d, 'ARCHITECTURE.md'))
entries = rd(os.path.join(VAR, 'fat-arch', 'NOTEBOOK-append.md')).split('\n', 2)[2]  # without its heading line
nb = rd(os.path.join(d, 'NOTEBOOK.md'))
i = nb.index('\n- **') + 1
open(os.path.join(d, 'NOTEBOOK.md'), 'w', encoding='utf-8', newline='').write(nb[:i] + entries + nb[i:])
expect('sources: fat-arch', 'fat-arch', d)

# the split ROADMAP: two parts past the budget, the report's required lines in a part
d = copy(os.path.join(HERE, 'split-roadmap'), 'split-roadmap')
expect('sources: split-roadmap (each part past the budget marked by path and size)', 'split-roadmap', d)
code, out, err = run(SWEEP, d)
case('sources: a watermark slot naming no rolled file is stated, as --check reads it',
     code == 0 and '"- watermark: no rolled files" (no rolled file named)' in out and 'not stated' not in out, out)
big = copy(os.path.join(HERE, 'split-roadmap'), 'split-index-big')
idx = rd(os.path.join(big, 'ROADMAP.md'))
i = idx.index('Split (since ')
pad = ''.join(f'Preamble line {n:04d}: the index grew past the budget before its split note.\n' for n in range(600))
open(os.path.join(big, 'ROADMAP.md'), 'w', encoding='utf-8', newline='').write(idx[:i] + pad + '\n' + idx[i:])
code, out, err = run(SWEEP, big)
case('sources: a split index past the budget is marked as an unsplit target is',
     code == 0 and '`##` topics; past 40 KB -> M14 (a graduate aimed here is held; an index splits no further: '
     'its preamble and its lines are the lever); split: ROADMAP/ holds 3 parts' in out
     and '    ROADMAP/next-in-order.md 44.5 KB; past 40 KB -> M14' in out, out)

# the check mode on the crafted report fixtures
for name in ('checked', 'unchecked', 'empty'):
    expect(f'--check: {name}', name, copy(os.path.join(HERE, name), name), '--check')
expect('--check: split-roadmap (the index and every part it lists read)', 'split-roadmap-check', d, '--check')
nj = copy(os.path.join(HERE, 'split-roadmap'), 'split-no-job')
sp = os.path.join(nj, 'ROADMAP', 'standing-items.md')
st = rd(sp)
j = st.index('- Split job, ')
open(sp, 'w', encoding='utf-8', newline='').write(st[:j] + st[st.index('\n- ', j) + 1:])  # the split-job line dropped
code, out, err = run(SWEEP, nj, '--check')
held = [l for l in out.split('\n') if l.startswith('  held promotions:')]
case('--check: a held promotion with no split-job line in a split ROADMAP prints -> M14 (its apparatus not counted)',
     code == 0 and len(held) == 1 and held[0].endswith('(T5, split_doc.py): 0 -> M14 (one open line naming the pending split job and its shape)'),
     out)
# the report side of M14: a section whose heading names held or M14 first, a strict line after
SLOT = '\n## Accounting\n\n- prune candidates: none found\n- net reference-tier delta: +1, 0 removed\n- watermark: no rolled files\n'
PROSE = '- `main` is held until the review.\n- a count is held to what the link carries.\n'
JOB = '- Split VERIFICATION.md by `##` topic (SETUP T5, `split_doc.py`); held at the 2026-11-29 sweep.\n'
SECTION2 = ('## Graduates held (M14)\n\nHeld for `VERIFICATION.md` (past its budget):\n\n'
            '- **G1:** the retry policy, cross-ref.\n- **G2:** the regression practice, cross-ref.\n')
NONE = '0 -> M14 (one open line naming the pending split job and its shape)'
for k, (label, body, job, want) in enumerate([
        ('the heading, then "None." with more prose, prose "held" elsewhere: none',
         '## Findings\n\n' + PROSE + '\n## Held (M9, M14)\n\nNone. VERIFICATION.md is 38.8 KB, so the next promotion into'
         ' it is a split job first.\n', False, 'none mentioned'),
        ('"## Graduates held (M14)", two items, no split-job line: -> M14', SECTION2, False,
         f'2 line(s) saying held; ROADMAP lines naming a split job (T5, split_doc.py): {NONE}'),
        ('"## Graduates held (M14)", two items, the split-job line: found', SECTION2, True,
         '2 line(s) saying held; ROADMAP lines naming a split job (T5, split_doc.py): 1'),
        ('no heading, one strict held line (M14) beside prose: a hold',
         '## Findings\n\n- held: the retry policy into VERIFICATION.md (M14)\n' + PROSE, False,
         f'1 line(s) saying held; ROADMAP lines naming a split job (T5, split_doc.py): {NONE}'),
        ('no heading, a held line naming its target doc and no M14: a hold',
         '## Findings\n\n- ARCHITECTURE.md: **held**, the target is past its budget\n' + PROSE, False,
         f'1 line(s) saying held; ROADMAP lines naming a split job (T5, split_doc.py): {NONE}'),
        ('no heading, prose uses of "held" only: none', '## Findings\n\n' + PROSE, False, 'none mentioned')]):
    hd = os.path.join(ROOT, f'held-{k}')
    if os.path.exists(hd):
        shutil.rmtree(hd)
    os.makedirs(os.path.join(hd, 'docs'))
    open(os.path.join(hd, 'docs', '2026-11-29-maintain-report.md'), 'w', encoding='utf-8', newline='').write(
        '# Maintain report, 2026-11-29 (crafted)\n\n' + body + SLOT)
    open(os.path.join(hd, 'ROADMAP.md'), 'w', encoding='utf-8', newline='').write(
        '# ROADMAP.md\n\n## Open\n\n- The scoring work.\n' + (JOB if job else ''))
    code, out, err = run(SWEEP, hd, '--check')
    line = [l for l in out.split('\n') if l.startswith('  held promotions:')]
    case(f'--check, held promotions: {label}', code == 0 and line == [f'  held promotions: {want}'],
         f'exit {code}; got {line}; want held promotions: {want}')
# M14 is judged against the target on disk: DOCS gives each named doc its size in KB
PAST = 'ROADMAP lines naming a split job (T5, split_doc.py): 0'
OWED = PAST + ' -> M14 (one open line naming the pending split job and its shape)'
NOT_OWED = PAST + ' (no target they name is past its size today: no split is owed)'
QUESTIONS = '- **A:** the retry policy. Target: `VERIFICATION.md`. **Question:** every run, or this one?\n- **B:** no doc yet.\n'
for k, (label, body, docs, want) in enumerate([
        ('the split is made (the index small, its parts within the budget): not owed',
         '## Held for size (M14)\n\n- the pump, held: aimed at `DOMAIN.md`, 45 KB against 40.\n',
         {'DOMAIN.md': 1, 'DOMAIN/the-pump.md': 30}, '1 line(s) saying held; ' + NOT_OWED),
        ('a part since brought within the budget: not owed',
         '## Held for size (M14)\n\nAimed at\n`ROADMAP/standing-items.md`, 44.8 KB against 40:\n\n- the pump\n- the link\n',
         {'ROADMAP/standing-items.md': 35}, '2 line(s) saying held; ' + NOT_OWED),
        ('holds that wait for an answer, one naming a doc at three quarters of the budget: not owed',
         '## Held, each with its question\n\n' + QUESTIONS, {'VERIFICATION.md': 30}, '2 line(s) saying held; ' + NOT_OWED),
        ('the same under a heading that names M14: owed (M9 holds past half the budget)',
         '## Held (M14)\n\n' + QUESTIONS, {'VERIFICATION.md': 30}, '2 line(s) saying held; ' + OWED),
        ('the target still past its budget, no heading, its name on the wrapped line: owed',
         '## Findings\n\n- held (M14): the retry policy, a promotion aimed at\n  `DOMAIN.md`.\n', {'DOMAIN.md': 45},
         '1 line(s) saying held; ' + OWED),
        ('a rolled file and a dated record past the budget are sources, the target is small: not owed',
         '## Held (M14)\n\n- the pump. Target: `DOMAIN.md`. Source: `NOTEBOOK/2026-11-23.md`, `docs/2026-11-20 - pump.md`.\n',
         {'DOMAIN.md': 10, 'NOTEBOOK/2026-11-23.md': 90, 'docs/2026-11-20 - pump.md': 60}, '1 line(s) saying held; ' + NOT_OWED),
        ('a heading that names M14 and no target: owed',
         '## Held promotions (M14)\n\n- the pump, until its doc is split.\n', {}, '1 line(s) saying held; ' + OWED)]):
    hd = os.path.join(ROOT, f'target-{k}')
    if os.path.exists(hd):
        shutil.rmtree(hd)
    for rel, kb in dict(docs, **{'docs/2026-11-29-maintain-report.md': 0, 'ROADMAP.md': 0}).items():
        p = os.path.join(hd, *rel.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        text = {'docs/2026-11-29-maintain-report.md': '# Maintain report, 2026-11-29 (crafted)\n\n' + body + SLOT,
                'ROADMAP.md': '# ROADMAP.md\n\n## Open\n\n- The scoring work.\n'}.get(rel, '# Doc\n\n## Topic\n\n')
        open(p, 'w', encoding='utf-8', newline='').write(text + ('x' * 63 + '\n') * (kb * 16))
    code, out, err = run(SWEEP, hd, '--check')
    line = [l for l in out.split('\n') if l.startswith('  held promotions:')]
    case(f'--check, the hold\'s target on disk: {label}', code == 0 and line == [f'  held promotions: {want}'],
         f'exit {code}; got {line}; want held promotions: {want}\n{err[-300:]}')
od = os.path.join(ROOT, 'one-day')
if os.path.exists(od):
    shutil.rmtree(od)
os.makedirs(od)
open(os.path.join(od, 'NOTEBOOK.md'), 'w', encoding='utf-8', newline='').write(
    '# NOTEBOOK\n\n' + ''.join(f'## 2026-12-29, {h}:00 AM: entry\n\ntext\n\n' for h in (6, 7, 8)))
code, out, err = run(SWEEP, od)
case('sources: a journal of one day is given no order', code == 0 and '3 dated headings, one day' in out
     and 'newest first' not in out and 'oldest first' not in out, out)
os.remove(os.path.join(d, 'ROADMAP', 'standing-items.md'))
code, out, err = run(SWEEP, d, '--check')
case('--check: a split index listing a missing part stops, naming it',
     code != 0 and 'ROADMAP/standing-items.md' in err and out == '', f'exit {code}; stdout: {out}; stderr: {err}')

# -h / --help on every journal and split tool: the usage, exit 0, nothing read or written
for tool in ('docs-architecture-maintain/sweep.py', 'docs-architecture-maintain/rollover.py',
             'docs-architecture-maintain/journal_index.py', 'docs-architecture-setup/split_doc.py'):
    script = os.path.join(SKILLS, *tool.split('/'))
    doc = ast.get_docstring(ast.parse(rd(script)), clean=False)
    for flag in ('--help', '-h'):
        cwd = os.path.join(ROOT, 'help-' + os.path.basename(tool)[:-3] + flag)
        if os.path.exists(cwd):
            shutil.rmtree(cwd)
        os.makedirs(cwd)
        code, out, err = run(script, flag, cwd=cwd)
        case(f'{flag}: {os.path.basename(tool)} prints its usage', code == 0 and out == doc and err == ''
             and os.listdir(cwd) == [], f'exit {code}; wrote: {os.listdir(cwd)}\nstdout: {out[:300]}\nstderr: {err[-400:]}')

print(f'{failed} failed; scratch: {ROOT}')
sys.exit(1 if failed else 0)
