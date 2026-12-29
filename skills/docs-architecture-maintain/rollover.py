"""Journal rollover: a journal past its budget rolls its oldest days into an overflow
directory named for the file, one file per period, each under the budget.

python rollover.py <repo>/<JOURNAL>.md [--apply] [--budget-kb 40] [--keep-kb 20] [--today D]
                   [--order newest-first|newest-last]
python rollover.py -h | --help      this text; nothing read or written

Works on NOTEBOOK.md and CHANGELOG.md, newest first or last: the order is read from the dates.
Where the first and last entries share one date, it is read from what the journal states ("newest
first", "newest at the bottom") in its live header and in the heads of its rolled files; no
statement, or two that disagree, is refused until --order says it. Entry forms recognized: `## YYYY-MM-DD ...` headings (a `##` journal; column-0 bullets
inside an entry belong to it, dated ones too, so a day heading over dated bullets is one
entry), or, in a journal with no dated `##` heading, top-level `- YYYY-MM-DD ...` /
`- **YYYY-MM-DD** ...` bullets (a bullet journal; a bullet's indented lines belong to it). One
dated `##` heading makes the journal a `##` journal, however many dated bullets it holds.
Undated units (an "Open threads" section, an undated bullet) stay in the live file right
after its header.

Rules: whole days stay together whenever they can, and a rolled file of whole days is named by
the first (earliest) date it holds. About KEEP bytes of dated entries stay live, so the file
does not roll again the next day, and less where the header and the undated units leave less
room: the live file is left within the budget, or the output says why it is not. A day splits at
entry boundaries in two cases only: it does not fit one file, or it is the newest day and the live
file with it whole would pass the budget, when its newest entries (about KEEP, at least one) stay
live and its older ones roll. A rolled file is within the budget with its own head. A split day
rolls in files of its own named by the day and a letter (YYYY-MM-DDa.md, then b; after z, za, zb
and on), continuing the letters already rolled for that day; an entry larger than a file moves
whole as a file of its own. A day with lettered files rolls lettered; a day with a plain
YYYY-MM-DD.md that must roll lettered is refused. Entries move byte for byte (checked); a rolled
file is never rewritten. With --apply it writes the files, adds the rollover note to the live
header once, and inserts into <JOURNAL>/INDEX.md the sections it lacks, every other byte of it as
written (journal_index.py writes it whole). --today sets the date the rolled files and the note
state (a fixture's run).
Carrying an open thread out of an entry about to roll is the operator's step before --apply:
the dry run lists what will roll.
"""
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from journal_index import LETTERS, ROLLED, index_with  # noqa: E402

DATE = r'\d{4}-\d{2}-\d{2}'
HEAD_DATED = re.compile(r'^## (' + DATE + ')')
BULLET_DATED = re.compile(r'^- \**(' + DATE + ')')
FIRST_ENTRY = re.compile(r'(?m)^(?:## |- \**)' + DATE)  # where a rolled file's head ends
STATED = re.compile(r'\bnewest[\s>]+(?:(first|last)|at[\s>]+the[\s>]+(top|bottom))\b', re.I)  # across a wrapped quote line
ORDERS = ('newest-first', 'newest-last')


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


def order_of(path, dated, header, odir, given):
    """'newest-first' or 'newest-last': from the dates, or, where the first and last are one date,
    from --order (GIVEN) or the statements of the live header and the rolled files' heads."""
    first, last = dated[0][0], dated[-1][0]
    if first != last:
        order = ORDERS[0] if first > last else ORDERS[1]
        if given and given != order:
            sys.exit(f'{path}: --order {given}, but the dates say {order.replace("-", " ")}')
        return order
    if given or len(dated) == 1:
        return given or ORDERS[1]
    texts = [(os.path.basename(path), header)]
    for f in sorted(os.listdir(odir)) if os.path.isdir(odir) else []:
        if ROLLED.fullmatch(f):
            t = open(os.path.join(odir, f), encoding='utf-8', newline='').read()
            m = FIRST_ENTRY.search(t)
            texts.append((f'{os.path.basename(odir)}/{f}', t[:m.start()] if m else t))
    says = {}  # order -> the first place that states it
    for where, t in texts:
        for m in STATED.finditer(t):
            order = ORDERS[0] if (m.group(1) or m.group(2)).lower() in ('first', 'top') else ORDERS[1]
            says.setdefault(order, where)
    if len(says) == 1:
        return next(iter(says))
    why = ' and '.join(f'{w} says {o.replace("-", " ")}' for o, w in says.items()) \
        or 'neither the header nor a rolled file says the order'
    sys.exit(f'{path}: its first and last entries are both dated {first}, and {why}: '
             f'give --order {ORDERS[0]} or --order {ORDERS[1]}')


def following(letters):
    """The name after LETTERS: '' -> a, a -> b, z -> za, zz -> zza; plain string order keeps them in sequence."""
    if not letters or letters[-1] == 'z':
        return letters + 'a'
    return letters[:-1] + chr(ord(letters[-1]) + 1)


def pack(entries, room, size):
    """Split one day's entries (oldest first) at entry boundaries into pieces, piece N of at most
    ROOM(N) bytes (the budget less that piece's head); a larger entry is a piece of its own."""
    pieces, cur = [], []
    for b in entries:
        if cur and size(cur) + size([b]) > room(len(pieces)):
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
    given = None
    if '--order' in argv:
        given = argv[argv.index('--order') + 1] if argv.index('--order') + 1 < len(argv) else ''
        if given not in ORDERS:
            sys.exit(f'--order takes {ORDERS[0]} or {ORDERS[1]}, not {given!r}')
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
    newest_first = order_of(path, dated, header, odir, given) == ORDERS[0]
    chrono = list(reversed(dated)) if newest_first else dated

    days = []  # (date, entries oldest first)
    for d, b in chrono:
        if days and days[-1][0] == d:
            days[-1][1].append(b)
        else:
            days.append((d, [b]))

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
    new_header = header if has_note else header + note

    # The live share: whole days, newest first, while they fit in KEEP or, where the header, the
    # note and the undated units leave less, in the room under the budget (the newest day stays
    # whole while it fits that room). A newest day that does not is split: its newest entries
    # stay, about that share of them and at least one, and its older entries roll.
    fixed = size([new_header]) + size(undated)
    room = budget - fixed
    share = min(keep, room)
    live, acc, partial = [], 0, None
    for d, bs in reversed(days):
        if live and acc + size(bs) > share:
            break
        if not live and size(bs) > room:
            k = len(bs) - 1
            while k > 0 and size(bs[k - 1:]) <= share:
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
        sys.exit(f'{path}: one dated entry of {size(live[0][1])} bytes and {fixed} bytes of header and '
                 f'undated units; nothing to roll')

    where = 'top' if newest_first else 'bottom'

    def head(first, last, part=None):
        if part:
            return (f"# {stem}, {first}, part {part} (rolled over)\n\n"
                    f"> Entries of `../{fname}` of {first}, part {part}: the day was split at\n"
                    f"> entry boundaries, rolled out on {today} when the live file passed its\n"
                    f"> budget. Each entry is a record: its text is unchanged. Newest at the\n"
                    f"> {where}. A dated citation resolves by `grep -n \"<date>\" {fname}\n"
                    f"> {stem}/*.md`; `{stem}/INDEX.md` lists every rolled entry.\n\n")
        return (f"# {stem}, {first} to {last} (rolled over)\n\n"
                f"> Entries of `../{fname}` from {first} to {last}, rolled out on {today}\n"
                f"> when the live file passed its budget. Each entry is a record: its text\n"
                f"> is unchanged. Newest at the {where}. A dated citation resolves by\n"
                f"> `grep -n \"<date>\" {fname} {stem}/*.md`; `{stem}/INDEX.md` lists every\n"
                f"> rolled entry.\n\n")

    def left(first, last, part=None):  # the bytes of entries a file holds under the budget beside its head
        return budget - size([head(first, last, part)])

    existing = os.listdir(odir) if os.path.isdir(odir) else []

    def letters_of(d):
        return sorted(f[10:-3] for f in existing if re.fullmatch(re.escape(d) + LETTERS + r'\.md', f))

    # A day is rolled in lettered pieces of its own when it splits (more than one entry, and more
    # than one file holds), when part of it stays live, or when earlier pieces of it are already
    # rolled; every other day packs whole with its neighbours into files named by their first date
    # (a day of one entry larger than a file is such a file, alone).
    files = []  # (first, last, entries oldest first, part letters or None)
    cur = []
    def flush():
        if cur:
            files.append((cur[0][0], cur[-1][0], [b for _, xs in cur for b in xs], None))
            cur.clear()
    for d, bs in roll:
        if (len(bs) > 1 and size(bs) > left(d, d)) or (partial and d == partial[0]) or letters_of(d):
            flush()
            if os.path.exists(os.path.join(odir, f'{d}.md')):
                sys.exit(f'{stem}/{d}.md exists and {d} must roll in lettered pieces: '
                         f'a rolled file is never rewritten, rename it by hand first')
            names = [following((letters_of(d) or [''])[-1])]
            while len(names) < len(bs):
                names.append(following(names[-1]))
            for n, piece in enumerate(pack(bs, lambda n: left(d, d, names[n]), size)):
                files.append((d, d, piece, names[n]))
            continue
        if cur and size([b for _, xs in cur for b in xs]) + size(bs) > left(cur[0][0], d):
            flush()
        cur.append((d, bs))
    flush()

    def body(entries):
        return ''.join(reversed(entries)) if newest_first else ''.join(entries)

    out = []  # (file name, header, body, entries, first, last, part)
    for first, last, entries, part in files:
        name = f'{first}{part or ""}.md'
        if os.path.exists(os.path.join(odir, name)):
            sys.exit(f'{stem}/{name} exists: a rolled file is never rewritten')
        out.append((name, head(first, last, part), body(entries), entries, first, last, part))
    live_entries = [b for _, xs in live for b in xs]
    live_body = body(live_entries)

    orig = ''.join(b for _, b in dated)
    rolled = [o[2] for o in sorted(out)]
    joined = (live_body + ''.join(reversed(rolled))) if newest_first else (''.join(rolled) + live_body)
    assert joined == orig, 'the rollover would not preserve the entries byte for byte'

    print(f'form: {"newest first" if newest_first else "newest last"}; '
          f'{len(dated)} dated entries, {len(undated)} undated units kept live')
    for name, h, b, entries, first, last, part in out:
        n = len((h + b).encode())
        span = f'{first}, part {part}' if part else f'{first} to {last}'
        over = ''
        if n > budget:
            assert len(entries) == 1, f'{stem}/{name} would pass the budget with {len(entries)} entries'
            over = f'; over the budget: one entry of {size(entries)} bytes, larger than a file, moves whole'
        print(f'  {stem}/{name}: {n} bytes, {len(entries)} entries, {span}{over}')
    split = ''
    if partial:
        parts = [o[6] for o in out if o[4] == partial[0] and o[6]]
        split = f' (the day\'s older entries rolled as part {", ".join(parts)})'
    print(f'  live: {len(live_body.encode())} bytes of entries from {live[0][0]}{split}')
    if fixed + size([live_body]) > budget:
        print(f'  the live file stays past the budget: {fixed + size([live_body])} bytes, '
              f'{fixed} of them header and undated units')
    index, others = index_with(odir, {o[0]: o[1] + o[2] for o in out})
    for f in others:
        print(f'  {stem}/{f}: not named as a rolled file, not indexed')
    if not apply:
        print('  dry run: scan the entries above for open threads to carry, then --apply')
        return
    os.makedirs(odir, exist_ok=True)
    for name, h, b, *_ in out:
        open(os.path.join(odir, name), 'w', encoding='utf-8', newline='').write(h + b)
    open(path, 'w', encoding='utf-8', newline='').write(new_header + ''.join(undated) + live_body)
    open(os.path.join(odir, 'INDEX.md'), 'w', encoding='utf-8', newline='').write(index)
    print('  applied')


if __name__ == '__main__':
    main(sys.argv)
