"""Script-level cases of the maintain skill's rollover.py: journals of exact sizes built in a
scratch directory, each case held to its expected files, counts and refusals, every rolled file
of several entries and every live file to the budget, and INDEX.md to what a rollover may change.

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
BUDGET = 4 * 1024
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


def run(tmp, apply, extra=()):
    r = subprocess.run([sys.executable, SCRIPT, os.path.join(tmp, 'NOTEBOOK.md')] + ARGS + list(extra)
                       + (['--apply'] if apply else []), capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def files_of(tmp):
    d = os.path.join(tmp, 'NOTEBOOK')
    return sorted(f for f in os.listdir(d) if f != 'INDEX.md') if os.path.isdir(d) else []


def entries_in(path):
    t = open(path, encoding='utf-8', newline='').read()
    return len(re.findall(r'^(?:## |- \*\*)\d{4}-\d{2}-\d{2}', t, re.M))


def rd(path):
    return open(path, encoding='utf-8', newline='').read()


def live_numbers(text):
    """The numbers of the dated entries in a live file, in file order."""
    return [int(n) for n in re.findall(r'^(?:## |- \*\*)\d{4}-\d{2}-\d{2}\**: entry (\d+)', text, re.M)]


def without(index, names):
    """INDEX.md with the sections of NAMES taken out (a heading to the next one, or to the end)."""
    for n in names:
        index = re.sub(r'(?ms)^## `' + re.escape(n) + r'`.*?(?=^## |\Z)', '', index)
    return index.rstrip('\n')


def check(name, cond, detail=''):
    if not cond:
        fails.append(f'{name}: {detail}')
    return cond


def case(name, days, expect_files=None, expect_live=None, form='heading', newest_first=False,
         pre=None, refuse=None, over=None, header=None, live_has=(), index_has=(), index_lacks=(),
         args=(), live_is=None, live_over=False, out_has=(), index_kept=False):
    """ARGS: more command-line arguments. LIVE_IS: the numbers of the entries that stay live, in
    file order. LIVE_OVER: the live file may pass the budget (checked otherwise). OUT_HAS: in the
    output of the dry run and of the apply. INDEX_KEPT: with the sections of the files it did not
    list before taken out, INDEX.md is as it was."""
    tmp = tempfile.mkdtemp(prefix='rollcase-')
    try:
        kw = {'header': header} if header else {}
        text, units = journal(days, form, newest_first, **kw)
        open(os.path.join(tmp, 'NOTEBOOK.md'), 'w', encoding='utf-8', newline='').write(text)
        for f, body in (pre or {}).items():
            os.makedirs(os.path.join(tmp, 'NOTEBOOK'), exist_ok=True)
            open(os.path.join(tmp, 'NOTEBOOK', f), 'w', encoding='utf-8', newline='').write(body)
        before = files_of(tmp)
        idx = os.path.join(tmp, 'NOTEBOOK', 'INDEX.md')
        old_index = rd(idx) if os.path.isfile(idx) else ''
        rc, out = run(tmp, False, args)
        for want in out_has:
            check(name, want in out, f'the dry run lacks {want!r}: {out.strip()[:400]}')
        if over:
            check(name, f'{over}' in out and 'larger than a file' in out, f'dry run does not name {over} as larger than a file')
        rc, out = run(tmp, True, args)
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
        ok = not [f for f in fails if f.startswith(name + ': ')]
        for want in out_has:
            ok = check(name, want in out, f'the apply lacks {want!r}: {out.strip()[:400]}') and ok
        if expect_files is not None:
            new = [f for f in got if f not in before]
            spec = [(f, entries_in(os.path.join(tmp, 'NOTEBOOK', f))) for f in new]
            ok = check(name, spec == expect_files, f'files {spec} != {expect_files}') and ok
        for f in [f for f in got if f not in before]:
            n = os.path.getsize(os.path.join(tmp, 'NOTEBOOK', f))
            ok = check(name, n <= BUDGET or entries_in(os.path.join(tmp, 'NOTEBOOK', f)) == 1,
                       f'{f} is {n} bytes with its head, past {BUDGET}') and ok
        live_n = entries_in(os.path.join(tmp, 'NOTEBOOK.md'))
        if expect_live is not None:
            ok = check(name, live_n == expect_live, f'live entries {live_n} != {expect_live}') and ok
        live = rd(os.path.join(tmp, 'NOTEBOOK.md'))
        if live_is is not None:
            ok = check(name, live_numbers(live) == live_is, f'live entries {live_numbers(live)} != {live_is}') and ok
        n = len(live.encode('utf-8'))
        ok = check(name, live_over or n <= BUDGET, f'the live file is {n} bytes, past {BUDGET}') and ok
        # reconstruction: every entry once, in order, across the rolled files and the live file
        chrono = []
        for f in got:
            t = open(os.path.join(tmp, 'NOTEBOOK', f), encoding='utf-8', newline='').read()
            chrono.append(t)
        allt = ''.join(chrono) + open(os.path.join(tmp, 'NOTEBOOK.md'), encoding='utf-8', newline='').read()
        missing = [u for u in units if allt.count(u) != 1]
        ok = check(name, not missing, f'{len(missing)} entries not found exactly once') and ok
        if got:
            it = rd(idx)
            listed = re.findall(r'^## `([^`]+)`', it, re.M)
            rolled = [f for f in got if re.match(r'\d{4}-\d{2}-\d{2}', f)]
            ok = check(name, listed == rolled, f'INDEX lists {listed}, directory {rolled}') and ok
            if index_kept:
                was = re.findall(r'^## `([^`]+)`', old_index, re.M)
                ok = check(name, without(it, [f for f in listed if f not in was]) == old_index.rstrip('\n'),
                           'INDEX.md changed beside the sections it gained') and ok
            for want in index_has:
                ok = check(name, want in it, f'INDEX lacks {want!r}') and ok
            for bad in index_lacks:
                ok = check(name, bad not in it, f'INDEX holds {bad!r}') and ok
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
     expect_files=[('2026-02-01.md', 1), ('2026-02-02a.md', 3), ('2026-02-02b.md', 3),
                   ('2026-02-03.md', 1)], expect_live=2)
# 3. The newest day larger than the budget keeps its newest entries live (2 KB, at least one).
case('big-newest-day', [('2026-03-01', [K]), ('2026-03-02', [K] * 7)],
     expect_files=[('2026-03-01.md', 1), ('2026-03-02a.md', 3), ('2026-03-02b.md', 2)], expect_live=2)
# 4. The same in a newest-first bullet journal.
case('big-newest-day-bullets', [('2026-03-01', [K]), ('2026-03-02', [K] * 7)], form='bullet',
     newest_first=True,
     expect_files=[('2026-03-01.md', 1), ('2026-03-02a.md', 3), ('2026-03-02b.md', 2)], expect_live=2)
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
     expect_files=[('2026-06-01.md', 2)], expect_live=1, live_over=True)
# 8. Refused: a day that must roll lettered while a plain file of it exists.
case('refuse-plain-exists', [('2026-07-01', [K] * 6), ('2026-07-02', [K, K])],
     pre={'2026-07-01.md': entry('2026-07-01', 0, 900, 'heading')}, header=HEADER_NOTE,
     refuse='2026-07-01.md exists')
# 9. After z the letters go on with za, which sorts behind it; a day whose only lettered file is
#    past z rolls lettered too, never into a plain file.
case('continues-past-z', [('2026-08-01', [K, K, K]), ('2026-08-02', [K, K])],
     pre={'2026-08-01z.md': entry('2026-08-01', 0, 900, 'heading')}, header=HEADER_NOTE,
     expect_files=[('2026-08-01za.md', 3)], expect_live=2)
case('continues-past-za', [('2026-08-01', [K, K, K]), ('2026-08-02', [K, K])],
     pre={'2026-08-01za.md': entry('2026-08-01', 0, 900, 'heading')}, header=HEADER_NOTE,
     expect_files=[('2026-08-01zb.md', 3)], expect_live=2)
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


# The order of a journal of one day: its dates are silent, so what the journal states decides.
FIRST = '# NOTEBOOK\n\n> Charter: the fixture journal, newest first.\n\n'
LAST = '# NOTEBOOK\n\n> Charter: the fixture journal, newest last.\n\n'


def rolled_head(where):
    """The head of a rolled file as the script writes it, its statement wrapped over two lines."""
    return ('# NOTEBOOK, 2026-10-31 to 2026-10-31 (rolled over)\n\n> Each entry is a record. Newest at the\n'
            f'> {where}. A dated citation resolves by grep.\n\n')


# 12. A newest-first journal whose header says so keeps its newest entries live.
case('one-day-ordered-by-its-header', [('2026-11-01', [K] * 7)], form='bullet', newest_first=True, header=FIRST,
     expect_files=[('2026-11-01a.md', 3), ('2026-11-01b.md', 2)], live_is=[7, 6])
# 13. A header that states no order: the head of a rolled file does.
case('one-day-ordered-by-a-rolled-head', [('2026-11-01', [K] * 7)], form='bullet', newest_first=True,
     header=HEADER_NOTE, pre={'2026-10-31.md': rolled_head('top') + entry('2026-10-31', 0, 900, 'bullet')},
     expect_files=[('2026-11-01a.md', 3), ('2026-11-01b.md', 2)], live_is=[7, 6])
#     A note beside the rolled files that speaks of another order is no statement of this journal's.
case('one-day-another-file-states-nothing', [('2026-11-01', [K] * 7)], form='bullet', newest_first=True,
     header=HEADER_NOTE, pre={'2026-10-31.md': rolled_head('top') + entry('2026-10-31', 0, 900, 'bullet'),
                              'notes.md': '# Notes\n\nThe other journal is newest last.\n'},
     expect_files=[('2026-11-01a.md', 3), ('2026-11-01b.md', 2)], live_is=[7, 6])
# 14. No statement: refused, naming the option; with the option it rolls by it.
case('one-day-with-no-order-is-refused', [('2026-11-01', [K] * 7)], newest_first=True, refuse='--order newest-first')
case('one-day-ordered-by-the-option', [('2026-11-01', [K] * 7)], newest_first=True, args=['--order', 'newest-first'],
     expect_files=[('2026-11-01a.md', 3), ('2026-11-01b.md', 2)], live_is=[7, 6])
# 15. Refused: the header and a rolled head that disagree, and an option the dates contradict.
case('one-day-statements-disagree', [('2026-11-01', [K] * 7)], form='bullet', newest_first=True,
     header=HEADER_NOTE.replace('the fixture journal', 'the fixture journal, newest first'),
     pre={'2026-10-31.md': rolled_head('bottom') + entry('2026-10-31', 0, 900, 'bullet')}, refuse='--order newest-first')
case('order-option-against-the-dates', [('2026-11-01', [K, K]), ('2026-11-02', [K, K, K])],
     args=['--order', 'newest-first'], refuse='the dates say newest last')

# The live file is left within the budget, its header, note and undated units counted.
HEAD521 = LAST + '## Open threads\n\n' + '- a thread that stays open and is carried here\n' * 9
HEAD521 += '- ' + 'x' * (521 - len(HEAD521) - 4) + '\n\n'
assert len(HEAD521) == 521
# 16. A newest day under the budget (3 600 bytes) in a live file past it (4 121) splits.
case('newest-day-under-the-budget', [('2026-11-05', [900] * 4)], header=HEAD521,
     expect_files=[('2026-11-05a.md', 2)], live_is=[3, 4])
# 17. The same behind an older day, which alone would not bring the live file under it.
case('newest-day-under-the-budget-behind-an-older', [('2026-11-04', [900]), ('2026-11-05', [900] * 4)], header=HEAD521,
     expect_files=[('2026-11-04.md', 1), ('2026-11-05a.md', 2)], live_is=[3, 4])
# 18. An undated section that leaves less room than the keep share takes from the live entries: a
#     fourth entry, which the keep share would hold, leaves the live file at 4 546 bytes.
UNDATED = '## Open threads\n\n' + '- a thread that stays open and is carried here\n' * 38 + '\n'
case('undated-section-takes-from-the-share', [(f'2026-11-0{d}', [500]) for d in range(1, 9)], header=LAST + UNDATED,
     expect_files=[('2026-11-01.md', 5)], live_is=[1, 1, 1])
# 19. An undated section past the budget alone: the newest entry stays, and the output says why.
case('undated-section-past-the-budget', [('2026-11-05', [900] * 3)], header=LAST + UNDATED * 3, live_over=True,
     expect_files=[('2026-11-05a.md', 2)], live_is=[3], out_has=['past the budget', 'header and undated units'])

# A rolled file's own head counts.
# 20. A day whose entries fill the budget to the byte takes a second file.
case('day-of-the-budget-to-the-byte', [('2026-11-10', [1024] * 4), ('2026-11-11', [K, K])],
     expect_files=[('2026-11-10a.md', 3), ('2026-11-10b.md', 1)], expect_live=2)


# A rollover adds sections to INDEX.md and changes nothing else in it.
def index(*names):
    """An INDEX.md with a header and section headings edited by hand."""
    return ('# NOTEBOOK index (the rolled-over periods)\n\n> Every rolled entry, by file. Edited by hand: the file\n'
            '> of the release grew on 2026-12-28.\n\n'
            + '\n'.join(f'## `{n}`: {n[:10]}, 1:00 AM to 2:00 AM (0.9 KB)\n\n- {n[:10]}: entry 0\n' for n in names))


def old(*names):
    return {n: entry(n[:10], 0, 900, 'heading') for n in names}


# 21. The header, the hand-edited headings and the files past z stay as written.
PAST_Z = ('2026-12-05z.md', '2026-12-05za.md', '2026-12-05zb.md')
case('index-kept-byte-for-byte', [('2026-12-28', [K, K]), ('2026-12-29', [K, K, 500])], header=HEADER_NOTE,
     pre=dict(old(*PAST_Z), **{'INDEX.md': index(*PAST_Z)}), expect_files=[('2026-12-28.md', 2)], index_kept=True)
# 22. A rolled file with no section gains one, at its place.
case('index-gains-a-lost-file', [('2026-12-28', [K, K]), ('2026-12-29', [K, K, 500])], header=HEADER_NOTE,
     pre=dict(old('2026-12-01.md', '2026-12-03.md', '2026-12-05.md'), **{'INDEX.md': index('2026-12-01.md', '2026-12-05.md')}),
     expect_files=[('2026-12-28.md', 2)], index_kept=True)
# 23. A Markdown file with another name is named, never skipped in silence.
case('index-names-another-file', [('2026-12-28', [K, K]), ('2026-12-29', [K, K, 500])], header=HEADER_NOTE,
     pre=dict(old('2026-12-05.md'), **{'INDEX.md': index('2026-12-05.md'), 'notes.md': '# Notes\n'}),
     expect_files=[('2026-12-28.md', 2)], index_kept=True, out_has=['NOTEBOOK/notes.md: not named as a rolled file, not indexed'])

print(f'{len(fails)} failure(s)' if fails else 'all cases pass')
for f in fails:
    print('  ' + f)
sys.exit(1 if fails else 0)
