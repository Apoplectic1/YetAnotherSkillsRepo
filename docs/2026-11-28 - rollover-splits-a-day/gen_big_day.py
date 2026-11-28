"""Write the big-day variant's NOTEBOOK.md: the TidePool base journal's entries verbatim below
one day, 2026-07-10, of 32 generated entries (newest first, about 61 KB), so the newest day
alone is larger than the 40 KB budget. Seeded: the output is the same on every run.

python gen_big_day.py <fixture NOTEBOOK.md> <output NOTEBOOK.md>

Plants (catalog cell RO6): the day's run 3 opens a thread nothing closes (the Neah Bay datum,
undecided); its run 5 opens one that run 30 closes (the Port Angeles gap, refetched).
"""
import random
import sys

STATIONS = ['Monterey', 'Pillar Point', 'La Push', 'Neah Bay', 'Port Angeles', 'Friday Harbor',
            'Seaside', 'Charleston', 'Crescent City', 'Point Reyes']
FACETS = ['the harmonic constants', 'the metadata cache', 'the low-tide filter', 'the daylight factor',
          'the window score', 'the export columns', 'the retry budget', 'the datum offset']

random.seed(20261110)


def para(n_words):
    words = ('the sweep compared predictions against the logbook and the cached copy agreed on '
             'every low within a minute while the daylight factor moved only at the margins of '
             'dawn and dusk where the solar band dominates the score').split()
    return ' '.join(random.choice(words) for _ in range(n_words))


def run_entry(k):
    st = STATIONS[k % len(STATIONS)]
    fa = FACETS[(k * 3) % len(FACETS)]
    head = f'- **2026-07-10**: Station sweep, run {k} ({st}): {fa} checked against the logbook.'
    extra = ''
    if k == 3:
        extra = (' Open: the Neah Bay station reports its datum as MLLW in one feed and MLW in '
                 'the other; which one `plan.py` should trust is undecided.')
    if k == 5:
        extra = (' Open: the Port Angeles predictions have a six-hour gap on 07-12; refetch '
                 'before the trip.')
    if k == 30:
        extra = ' Closed: the Port Angeles gap of run 5 refetched, the six hours present.'
    body = para(300)
    lines, cur = [], '  '
    for w in (head + extra + ' ' + body).split(' '):
        if len(cur) + len(w) + 1 > 92:
            lines.append(cur.rstrip())
            cur = '  '
        cur += w + ' '
    lines.append(cur.rstrip())
    text = '\n'.join(lines)
    return text[2:] + '\n'  # the first line starts at column 0


def main(src, dst):
    base = open(src, encoding='utf-8', newline='').read()
    first = base.index('\n- **')
    header, entries = base[:first + 1], base[first + 1:]
    day = ''.join(run_entry(k) for k in range(32, 0, -1))  # newest first: run 32 on top
    open(dst, 'w', encoding='utf-8', newline='').write(header + day + entries)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
