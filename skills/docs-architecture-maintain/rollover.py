"""Journal rollover: a journal past its budget rolls its oldest days into an overflow
directory named for the file, one file per period, each under the budget.

python rollover.py <repo>/<JOURNAL>.md [--apply] [--budget-kb 40] [--keep-kb 20] [--today D]
python rollover.py -h | --help      this text; nothing read or written

Works on NOTEBOOK.md (newest last) and CHANGELOG.md (newest first): the order is read from the
dates. Entry forms recognized: `## YYYY-MM-DD ...` headings (a `##` journal; column-0 bullets
inside an entry belong to it, dated ones too, so a day heading over dated bullets is one
entry), or, in a journal with no dated `##` heading, top-level `- YYYY-MM-DD ...` /
`- **YYYY-MM-DD** ...` bullets (a bullet journal; a bullet's indented lines belong to it). One
dated `##` heading makes the journal a `##` journal, however many dated bullets it holds.
Undated units (an "Open threads" section, an undated bullet) stay in the live file right
after its header.

Rules: whole days stay together whenever they can, and a rolled file of whole days is named by
the first (earliest) date it holds; about KEEP bytes of dated entries stay live, so the file
does not roll again the next day. A day splits at entry boundaries in two cases only: it is
larger than the budget, or it is the newest day and larger than the budget, when its newest
entries (about KEEP, at least one) stay live and its older ones roll. A split day rolls in
files of its own named by the day and a letter (YYYY-MM-DDa.md, then b), continuing the letters
already rolled for that day; an entry larger than a file moves whole as a file of its own. A
day with lettered files rolls lettered; a day with a plain YYYY-MM-DD.md that must roll
lettered, or a letter past z, is refused. Entries move byte for byte (checked); a rolled file
is never rewritten. With --apply it writes the files, adds the rollover note to the live
header once, and regenerates <JOURNAL>/INDEX.md. --today sets the date the rolled files and
the note state (a fixture's run).
Carrying an open thread out of an entry about to roll is the operator's step before --apply:
the dry run lists what will roll.
"""
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from journal_index import write_index  # noqa: E402

DATE = r'\d{4}-\d{2}-\d{2}'
HEAD_DATED = re.compile(r'^## (' + DATE + ')')
BULLET_DATED = re.compile(r'^- \**(' + DATE + ')')


def parse(text):
    """Split a journal into (header, units); a unit is (date or None, text)."""
    lines = text.split('\n')
    heads = sum(1 for l in lines if HEAD_DATED.match(l))
    bullets = sum(1 for l in lines if BULLET_DATED.match(l))
    if heads == 0 and bullets == 0:
        sys.exit('no dated entries recognized (## YYYY-MM-DD headings or - YYYY-MM-DD bullets)')
    # A dated `##` heading decides it: the bullets under a heading belong to that entry, dated
    # or not. Counting the two forms against each other read a journal of day headings over
    # dated bullets, or of entries beside an undated section of dated bullets, as a bullet
    # journal, and left its headings in the live file.
    form = 'heading' if heads else 'bullet'
    if form == 'heading':
        starts = [i for i, l in enumerate(lines) if l.startswith('## ')]
        dated = HEAD_DATED
    else:
        starts = [i for i, l in enumerate(lines) if l.startswith('- ') or l.startswith('#')]
        dated = BULLET_DATED
    if not starts:
        sys.exit('no entry boundaries found')
    # the top title line (# ...) and the charter before the first unit are the header
    first = starts[0]
    if form == 'bullet':
        # a '# title' line above the first bullet is header, not a unit
        while first < len(lines) and lines[first].startswith('#') and not lines[first].startswith('## '):
            starts.pop(0)
            if not starts:
                sys.exit('no entry boundaries found')
            first = starts[0]
    header = '\n'.join(lines[:first]) + '\n' if first else ''
    units = []
    for k, s in enumerate(starts):
        e = starts[k + 1] if k + 1 < len(starts) else len(lines)
        body = '\n'.join(lines[s:e])
        if k + 1 < len(starts):
            body += '\n'
        m = dated.match(lines[s])
        units.append((m.group(1) if m else None, body))
    assert header + ''.join(b for _, b in units) == text
    return header, units


def pack(entries, budget, size):
    """Split one day's entries (oldest first) at entry boundaries into pieces of at most
    BUDGET bytes each; an entry larger than BUDGET is a piece of its own."""
    pieces, cur = [], []
    for b in entries:
        if cur and size(cur) + size([b]) > budget:
            pieces.append(cur)
            cur = []
        cur.append(b)
    pieces.append(cur)
    return pieces


def main(argv):
    if '-h' in argv[1:] or '--help' in argv[1:]:
        print(__doc__, end='')
        return
    if len(argv) < 2:
        sys.exit(__doc__)
    path = argv[1]
    apply = '--apply' in argv
    budget = 40 * 1024
    keep = 20 * 1024
    if '--budget-kb' in argv:
        budget = int(argv[argv.index('--budget-kb') + 1]) * 1024
    if '--keep-kb' in argv:
        keep = int(argv[argv.index('--keep-kb') + 1]) * 1024
    if '--today' in argv:
        today = argv[argv.index('--today') + 1]
    else:
        today = datetime.date.today().isoformat()
    repo, fname = os.path.split(os.path.abspath(path))
    stem = fname[:-3]
    odir = os.path.join(repo, stem)

    src = open(path, encoding='utf-8', newline='').read()
    if len(src.encode('utf-8')) <= budget:
        sys.exit(f'{path}: under budget ({len(src.encode()) // 1024} KB of {budget // 1024}), nothing to roll')
    header, units = parse(src)
    dated = [(d, b) for d, b in units if d]
    undated = [b for d, b in units if not d]
    size = lambda bs: sum(len(b.encode('utf-8')) for b in bs)
    newest_first = len(dated) > 1 and dated[0][0] > dated[-1][0]
    chrono = list(reversed(dated)) if newest_first else dated

    days = []  # (date, entries oldest first)
    for d, b in chrono:
        if days and days[-1][0] == d:
            days[-1][1].append(b)
        else:
            days.append((d, [b]))

    # The live share: whole days, newest first, while they fit in KEEP (the newest day always
    # stays). A newest day larger than the budget cannot stay whole: its newest entries stay,
    # about KEEP of them and at least one, and its older entries roll as a piece of the day.
    live, acc, partial = [], 0, None
    for d, bs in reversed(days):
        if acc + size(bs) > keep and live:
            break
        if not live and size(bs) > budget:
            k = len(bs) - 1
            while k > 0 and size(bs[k - 1:]) <= keep:
                k -= 1
            live.insert(0, (d, bs[k:]))
            partial = (d, bs[:k]) if k else None  # a day of one entry has nothing older to roll
            break
        live.insert(0, (d, bs))
        acc += size(bs)
    roll = days[:len(days) - len(live)]
    if partial:
        roll.append(partial)
    if not roll:
        sys.exit(f'{path}: the newest day alone fills the live share; nothing to roll')

    existing = os.listdir(odir) if os.path.isdir(odir) else []

    def letters_of(d):
        return sorted(f[10] for f in existing if re.fullmatch(re.escape(d) + r'[a-z]\.md', f))

    # A day is rolled in lettered pieces of its own when it splits (larger than the budget and
    # of more than one entry), when part of it stays live, or when earlier pieces of it are
    # already rolled; every other day packs whole with its neighbours into files named by
    # their first date (a day of one entry larger than the budget is such a file, alone).
    files = []  # (name, first, last, entries oldest first, part letter or None)
    cur = []
    def flush():
        if cur:
            files.append((cur[0][0], cur[-1][0], [b for _, xs in cur for b in xs], None))
            cur.clear()
    for d, bs in roll:
        lettered = len(pack(bs, budget, size)) > 1 or (partial and d == partial[0]) or letters_of(d)
        if lettered:
            flush()
            if os.path.exists(os.path.join(odir, f'{d}.md')):
                sys.exit(f'{stem}/{d}.md exists and {d} must roll in lettered pieces: '
                         f'a rolled file is never rewritten, rename it by hand first')
            have = letters_of(d)
            nxt = ord(have[-1]) + 1 if have else ord('a')
            for piece in pack(bs, budget, size):
                if nxt > ord('z'):
                    sys.exit(f'{stem}/: {d} would need a piece past {d}z.md')
                files.append((d, d, piece, chr(nxt)))
                nxt += 1
            continue
        if cur and size([b for _, xs in cur for b in xs]) + size(bs) > budget:
            flush()
        cur.append((d, bs))
    flush()

    def body(entries):
        return ''.join(reversed(entries)) if newest_first else ''.join(entries)

    where = 'top' if newest_first else 'bottom'
    out = []  # (file name, header, body, entries, first, last, part)
    for first, last, entries, part in files:
        name = f'{first}{part or ""}.md'
        if os.path.exists(os.path.join(odir, name)):
            sys.exit(f'{stem}/{name} exists: a rolled file is never rewritten')
        if part:
            head = (f"# {stem}, {first}, part {part} (rolled over)\n\n"
                    f"> Entries of `../{fname}` of {first}, part {part}: the day was split at\n"
                    f"> entry boundaries, rolled out on {today} when the live file passed its\n"
                    f"> budget. Each entry is a record: its text is unchanged. Newest at the\n"
                    f"> {where}. A dated citation resolves by `grep -n \"<date>\" {fname}\n"
                    f"> {stem}/*.md`; `{stem}/INDEX.md` lists every rolled entry.\n\n")
        else:
            head = (f"# {stem}, {first} to {last} (rolled over)\n\n"
                    f"> Entries of `../{fname}` from {first} to {last}, rolled out on {today}\n"
                    f"> when the live file passed its budget. Each entry is a record: its text\n"
                    f"> is unchanged. Newest at the {where}. A dated citation resolves by\n"
                    f"> `grep -n \"<date>\" {fname} {stem}/*.md`; `{stem}/INDEX.md` lists every\n"
                    f"> rolled entry.\n\n")
        out.append((name, head, body(entries), entries, first, last, part))
    live_entries = [b for _, xs in live for b in xs]
    live_body = body(live_entries)

    orig = ''.join(b for _, b in dated)
    rolled = [o[2] for o in sorted(out)]
    joined = (live_body + ''.join(reversed(rolled))) if newest_first else (''.join(rolled) + live_body)
    assert joined == orig, 'the rollover would not preserve the entries byte for byte'

    note = (f"Rollover (since {today}): when this file passes {budget // 1024} KB, its oldest\n"
            f"days move to `{stem}/`, until about {keep // 1024} KB stays here: whole days\n"
            f"together, one file per period named by its first date and each under\n"
            f"{budget // 1024} KB; a day larger than that, or one whose newest entries stay\n"
            f"here, splits at entry boundaries into files of its own named by the day and\n"
            f"a letter (`{stem}/YYYY-MM-DDa.md`, then `b`), an entry larger than a file\n"
            f"moving whole. Entries move byte for byte and keep their text; a dated\n"
            f"citation resolves by `grep -n \"<date>\" {fname} {stem}/*.md`, and\n"
            f"`{stem}/INDEX.md` lists every rolled entry. An open thread in a rolled entry\n"
            f"is carried into this file's open list first.\n\n")
    has_note = f'`{stem}/INDEX.md`' in header
    if os.path.isdir(odir) and not has_note:
        sys.exit(f'{stem}/ exists but the live header carries no rollover note: check by hand')

    print(f'form: {"newest first" if newest_first else "newest last"}; '
          f'{len(dated)} dated entries, {len(undated)} undated units kept live')
    for name, h, b, entries, first, last, part in out:
        n = len((h + b).encode())
        span = f'{first}, part {part}' if part else f'{first} to {last}'
        over = ''
        if len(entries) == 1 and size(entries) > budget:
            over = f'; over the budget: one entry of {size(entries)} bytes, larger than a file, moves whole'
        print(f'  {stem}/{name}: {n} bytes, {len(entries)} entries, {span}{over}')
    split = ''
    if partial:
        parts = [o[6] for o in out if o[4] == partial[0] and o[6]]
        split = f' (the day\'s older entries rolled as part {", ".join(parts)})'
    print(f'  live: {len(live_body.encode())} bytes of entries from {live[0][0]}{split}')
    if not apply:
        print('  dry run: scan the entries above for open threads to carry, then --apply')
        return
    os.makedirs(odir, exist_ok=True)
    for name, h, b, *_ in out:
        open(os.path.join(odir, name), 'w', encoding='utf-8', newline='').write(h + b)
    new_header = header if has_note else header + note
    open(path, 'w', encoding='utf-8', newline='').write(new_header + ''.join(undated) + live_body)
    write_index(odir)
    print('  applied')


if __name__ == '__main__':
    main(sys.argv)
