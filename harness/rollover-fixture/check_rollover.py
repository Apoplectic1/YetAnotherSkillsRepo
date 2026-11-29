"""Script-level cases of the maintain skill's rollover.py: journals of exact sizes built in a
scratch directory, each case held to its expected files, counts and refusals.

python check_rollover.py [<path to rollover.py>]   (default: the maintain skill's, beside this repo)

The budget is 4 KB and the keep share 2 KB throughout, so an entry of 1 000 bytes is a quarter
of a file. Exits 0 when every case passes; prints one line per case and one per failure.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT = os.path.join(HERE, '..', '..', 'skills', 'docs-architecture-maintain', 'rollover.py')
SCRIPT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else DEFAULT)
ARGS = ['--budget-kb', '4', '--keep-kb', '2', '--today', '2026-11-28']
HEADER_NOTE = ('# NOTEBOOK\n\n> Charter: the fixture journal.\n\n'
               'Rollover: see `NOTEBOOK/INDEX.md`.\n\n')
fails = []


def entry(date, n, size, form):
    """One entry of exactly SIZE bytes: a `##` heading entry or a top-level bullet."""
    if form == 'heading':
        head = f'## {date}: entry {n}\n\n'
        tail = '\n\n'
    else:
        head = f'- **{date}**: entry {n} '
        tail = '\n'
    fill = size - len(head) - len(tail)
    words = ('lorem ipsum dolor sit amet ' * (fill // 27 + 2))[:fill]
    return head + words + tail


def journal(days, form='heading', newest_first=False, header='# NOTEBOOK\n\n> Charter: fixture.\n\n'):
    """DAYS: [(date, [entry sizes])], oldest first. Returns the text and the entry list."""
    units = []
    for date, sizes in days:
        if form == 'days':
            # one entry a day: a bare date heading over dated bullets, the day's bytes the sum of
            # SIZES (the heading and the closing blank line ride the first bullet's share)
            head = f'## {date}\n\n'
            body = ''
            for k, s in enumerate(sizes):
                lead = f'- {date}, **entry {k + 1}** '
                fill = s - (len(head) + 1 if k == 0 else 0) - len(lead) - 1
                body += lead + ('lorem ipsum dolor sit amet ' * (fill // 27 + 2))[:fill] + '\n'
            units.append(head + body + '\n')
            continue
        for k, s in enumerate(sizes):
            units.append(entry(date, k + 1, s, form))
    ordered = list(reversed(units)) if newest_first else units
    return header + ''.join(ordered), units


def run(tmp, apply):
    r = subprocess.run([sys.executable, SCRIPT, os.path.join(tmp, 'NOTEBOOK.md')] + ARGS
                       + (['--apply'] if apply else []), capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def files_of(tmp):
    d = os.path.join(tmp, 'NOTEBOOK')
    return sorted(f for f in os.listdir(d) if f != 'INDEX.md') if os.path.isdir(d) else []


def entries_in(path):
    t = open(path, encoding='utf-8', newline='').read()
    return len(re.findall(r'^(?:## |- \*\*)\d{4}-\d{2}-\d{2}', t, re.M))


def check(name, cond, detail=''):
    if not cond:
        fails.append(f'{name}: {detail}')
    return cond


def case(name, days, expect_files=None, expect_live=None, form='heading', newest_first=False,
         pre=None, refuse=None, over=None, header=None, live_has=(), index_has=(), index_lacks=()):
    tmp = tempfile.mkdtemp(prefix='rollcase-')
    try:
        kw = {'header': header} if header else {}
        text, units = journal(days, form, newest_first, **kw)
        open(os.path.join(tmp, 'NOTEBOOK.md'), 'w', encoding='utf-8', newline='').write(text)
        for f, body in (pre or {}).items():
            os.makedirs(os.path.join(tmp, 'NOTEBOOK'), exist_ok=True)
            open(os.path.join(tmp, 'NOTEBOOK', f), 'w', encoding='utf-8', newline='').write(body)
        before = files_of(tmp)
        rc, out = run(tmp, apply=False)
        if over:
            check(name, f'{over}' in out and 'larger than a file' in out, f'dry run does not name {over} as larger than a file')
        rc, out = run(tmp, apply=True)
        if refuse:
            ok = check(name, rc != 0 and refuse in out, f'expected a refusal naming {refuse!r}, got rc={rc}: {out.strip()[:200]}')
            ok = check(name, files_of(tmp) == before, 'a refused run wrote files') and ok
            ok = check(name, open(os.path.join(tmp, 'NOTEBOOK.md'), encoding='utf-8', newline='').read() == text,
                       'a refused run changed the live file') and ok
            print(f'{"PASS" if ok else "FAIL"} {name}')
            return
        if not check(name, rc == 0, f'rc={rc}: {out.strip()[:300]}'):
            print(f'FAIL {name}')
            return
        got = files_of(tmp)
        ok = True
        if expect_files is not None:
            new = [f for f in got if f not in before]
            spec = [(f, entries_in(os.path.join(tmp, 'NOTEBOOK', f))) for f in new]
            ok = check(name, spec == expect_files, f'files {spec} != {expect_files}') and ok
        live_n = entries_in(os.path.join(tmp, 'NOTEBOOK.md'))
        if expect_live is not None:
            ok = check(name, live_n == expect_live, f'live entries {live_n} != {expect_live}') and ok
        # reconstruction: every entry once, in order, across the rolled files and the live file
        chrono = []
        for f in got:
            t = open(os.path.join(tmp, 'NOTEBOOK', f), encoding='utf-8', newline='').read()
            chrono.append(t)
        allt = ''.join(chrono) + open(os.path.join(tmp, 'NOTEBOOK.md'), encoding='utf-8', newline='').read()
        missing = [u for u in units if allt.count(u) != 1]
        ok = check(name, not missing, f'{len(missing)} entries not found exactly once') and ok
        idx = os.path.join(tmp, 'NOTEBOOK', 'INDEX.md')
        if got:
            it = open(idx, encoding='utf-8').read()
            listed = re.findall(r'^## `([^`]+)`', it, re.M)
            ok = check(name, listed == got, f'INDEX lists {listed}, directory {got}') and ok
            for want in index_has:
                ok = check(name, want in it, f'INDEX lacks {want!r}') and ok
            for bad in index_lacks:
                ok = check(name, bad not in it, f'INDEX holds {bad!r}') and ok
        live = open(os.path.join(tmp, 'NOTEBOOK.md'), encoding='utf-8', newline='').read()
        for want in live_has:
            ok = check(name, want in live, f'the live file lacks {want!r}') and ok
        print(f'{"PASS" if ok else "FAIL"} {name}')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


K = 1000
# 1. Whole days that fit roll as before: files of whole days named by their first date.
case('whole-days', [('2026-01-01', [K, K]), ('2026-01-02', [K]), ('2026-01-03', [K, K]),
                    ('2026-01-04', [K]), ('2026-01-05', [K, K])],
     expect_files=[('2026-01-01.md', 3), ('2026-01-03.md', 3)], expect_live=2)
# 2. A day in the roll set larger than the budget rolls in lettered pieces of its own.
case('big-day-in-roll-set', [('2026-02-01', [K]), ('2026-02-02', [K, K, K, K, K, K]),
                             ('2026-02-03', [K]), ('2026-02-04', [K, K])],
     expect_files=[('2026-02-01.md', 1), ('2026-02-02a.md', 4), ('2026-02-02b.md', 2),
                   ('2026-02-03.md', 1)], expect_live=2)
# 3. The newest day larger than the budget keeps its newest entries live (2 KB, at least one).
case('big-newest-day', [('2026-03-01', [K]), ('2026-03-02', [K] * 7)],
     expect_files=[('2026-03-01.md', 1), ('2026-03-02a.md', 4), ('2026-03-02b.md', 1)], expect_live=2)
# 4. The same in a newest-first bullet journal.
case('big-newest-day-bullets', [('2026-03-01', [K]), ('2026-03-02', [K] * 7)], form='bullet',
     newest_first=True,
     expect_files=[('2026-03-01.md', 1), ('2026-03-02a.md', 4), ('2026-03-02b.md', 1)], expect_live=2)
# 5. A day split by an earlier run continues its letters.
prior = {'2026-04-01a.md': entry('2026-04-01', 0, 900, 'heading'),
         '2026-04-01b.md': entry('2026-04-01', 0, 901, 'heading')}
case('letters-continue', [('2026-04-01', [K, K, K]), ('2026-04-02', [K, K])], pre=prior,
     header=HEADER_NOTE, expect_files=[('2026-04-01c.md', 3)], expect_live=2)
# 6. A day of one entry larger than the budget is a plain file alone, named in the dry run.
case('one-entry-day', [('2026-05-01', [K]), ('2026-05-02', [5000]), ('2026-05-03', [K, K])],
     expect_files=[('2026-05-01.md', 1), ('2026-05-02.md', 1)], expect_live=2, over='2026-05-02.md')
# 7. A newest day of one entry larger than the budget stays live whole.
case('one-entry-newest', [('2026-06-01', [K, K]), ('2026-06-02', [5000])],
     expect_files=[('2026-06-01.md', 2)], expect_live=1)
# 8. Refused: a day that must roll lettered while a plain file of it exists.
case('refuse-plain-exists', [('2026-07-01', [K] * 6), ('2026-07-02', [K, K])],
     pre={'2026-07-01.md': entry('2026-07-01', 0, 900, 'heading')}, header=HEADER_NOTE,
     refuse='2026-07-01.md exists')
# 9. Refused: a letter past z.
case('refuse-past-z', [('2026-08-01', [K, K, K]), ('2026-08-02', [K, K])],
     pre={'2026-08-01z.md': entry('2026-08-01', 0, 900, 'heading')}, header=HEADER_NOTE,
     refuse='past 2026-08-01z.md')
# 10. Bare day headings over dated bullets are a `##` journal though the bullets outnumber the
#     days: a day is one entry, rolls with its heading, and is indexed with its bullets under it.
case('day-headings-over-dated-bullets', [(f'2026-09-0{d}', [500, 500]) for d in range(1, 6)],
     form='days', newest_first=True, expect_files=[('2026-09-01.md', 3)], expect_live=2,
     index_has=['- 2026-09-01\n  - 2026-09-01, **entry 1**'], index_lacks=[' , '])
# 11. A `##` journal beside an undated section of dated bullets, more of them than entries, is
#     a `##` journal still: the section stays live and the entries roll as in case 1.
THREADS = '## Open threads\n\n' + ''.join(f'- 2026-10-0{k}: a thread carried here\n' for k in range(1, 10)) + '\n'
case('undated-section-of-dated-bullets', [('2026-10-01', [K, K]), ('2026-10-02', [K]), ('2026-10-03', [K, K]),
                                          ('2026-10-04', [K]), ('2026-10-05', [K, K])],
     header='# NOTEBOOK\n\n> Charter: fixture.\n\n' + THREADS,
     expect_files=[('2026-10-01.md', 3), ('2026-10-03.md', 3)], expect_live=2,
     live_has=['## Open threads\n\n- 2026-10-01: a thread carried here\n'])

print(f'{len(fails)} failure(s)' if fails else 'all cases pass')
for f in fails:
    print('  ' + f)
sys.exit(1 if fails else 0)
