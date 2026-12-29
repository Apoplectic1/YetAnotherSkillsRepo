"""Index a journal's overflow directory: write <JOURNAL>/INDEX.md whole, from its rolled files.

python journal_index.py <path to the overflow directory, e.g. NOTEBOOK/>
python journal_index.py -h | --help      this text; nothing read or written

One section per rolled file (`YYYY-MM-DD.md`, or `YYYY-MM-DDa.md` and on for a day split at
entry boundaries, `za`, `zb` after `z`: its date span and size), one line per entry (its title
as written; a dated sub-heading indented under its entry). A Markdown file of the directory with
another name is named in the output, not indexed. A rollover does not run this: rollover.py
inserts the sections the index lacks and leaves the rest as written, a heading or a header edited
by hand included, which this script writes over. Entry forms recognized: a `## YYYY-MM-DD ...` heading, or a top-level `- YYYY-MM-DD ...` /
`- **YYYY-MM-DD** ...` bullet (the same detection as rollover.py); and, under a bare date
heading (`## 2026-10-04`, nothing after the date) until the next heading, each top-level
bullet that opens with a bold run (`- **E24: the P6 addition closed.** ...`) is an entry
titled by that run, indented under its day. A journal that writes a bare date heading over
bold-lead bullets is thus indexed by its titles, not by its dates alone; under a titled
heading (`## 2026-10-04 the P6 addition`) a bold-lead bullet is body, not an entry. A dated
bullet under a bare date heading is indented under its day the same way. A dated bullet is
listed as written: a comma after its date stays with the date (`2026-10-04, **the title**`),
a colon there is dropped.
"""
import os
import re
import sys

DATE = r'\d{4}-\d{2}-\d{2}'
HEAD = re.compile(r'^(#{2,3}) (' + DATE + r'.*)$')
ANY_HEAD = re.compile(r'^#{1,6} ')
BULLET = re.compile(r'^- \**(' + DATE + r')\**([:,]?)\s*(.*)$')
BOLD_LEAD = re.compile(r'^- \*\*(.+?)\*\*')
TITLE_MAX = 110
LETTERS = r'z*[a-z]'  # a split day's pieces: a to z, then za, zb and on; '.' sorts before a letter, so they stay in order
ROLLED = re.compile('(' + DATE + ')(' + LETTERS + r')?\.md')
SECTION = re.compile(r'(?m)^## `([^`\r\n]+)`')


def trim(title):
    if len(title) > TITLE_MAX:
        title = title[:TITLE_MAX].rsplit(' ', 1)[0] + ' ...'
    return title


def entry_lines(text):
    """Yield (level, date or None, title) for every entry line of a rolled file."""
    under = None  # the level of the bare date heading the bold-lead bullets fall under
    for line in text.splitlines():
        m = HEAD.match(line)
        if m:
            title = m.group(2)
            under = len(m.group(1)) if title.strip() == title[:10] else None
            yield (len(m.group(1)), title[:10], title)
            continue
        if ANY_HEAD.match(line):
            under = None
            continue
        m = BULLET.match(line)
        if m:
            sep = ', ' if m.group(2) == ',' else ' '
            yield (under + 1 if under else 2, m.group(1), m.group(1) + sep + trim(m.group(3).strip()))
            continue
        m = BOLD_LEAD.match(line)
        if m and under:
            yield (under + 1, None, trim(m.group(1).strip()))


def rolled_files(names):
    """The rolled files among NAMES, in date order, and the other Markdown files (never INDEX.md)."""
    files = sorted(f for f in names if ROLLED.fullmatch(f))
    return files, sorted(f for f in names if f.endswith('.md') and f != 'INDEX.md' and f not in files)


def index_head(stem):
    return (f"# {stem} index (the rolled-over periods)\n\n"
            f"> Every entry rolled out of `../{stem}.md`, by file: its date span, then one\n"
            f"> line per entry, its date and title as written. The rolled files never\n"
            f"> change, so a rollover adds the sections this index lacks and leaves its\n"
            f"> existing lines as they are. The live entries are in `../{stem}.md`. To read one\n"
            f"> entry: `grep -n \"<date>\" {stem}/*.md`, then read from that line to the\n"
            f"> next entry.\n\n")


def section(where, f, text):
    """The index's section for one rolled file, from its text: the heading, then a line per entry."""
    entries = list(entry_lines(text))
    dates = [d for _, d, _ in entries if d]
    if not dates:
        sys.exit(f'{where}/{f}: no dated entries recognized')
    kb = len(text.encode('utf-8')) / 1024
    out = [f"## `{f}`: {min(dates)} to {max(dates)} ({kb:.1f} KB)\n\n"]
    for level, _, title in entries:
        title = title.replace(' \u2014 ', ': ').replace('\u2014', ':').replace('\u2013', '-')
        out.append('  ' * (level - 2) + '- ' + title + '\n')
    return ''.join(out)


def read(p):
    return open(p, encoding='utf-8', newline='').read()


def index_with(odir, new):
    """What a rollover writes: INDEX.md with a section for each rolled file that has none, those of
    NEW ({name: text}, not on disk yet) among them, each at its place in file order; every other
    byte is as written. Nothing is written here. Returns (the text, the names not indexed)."""
    stem = os.path.basename(odir)
    files, others = rolled_files(set(os.listdir(odir) if os.path.isdir(odir) else []) | set(new))
    path = os.path.join(odir, 'INDEX.md')
    text = read(path) if os.path.isfile(path) else index_head(stem)
    nl = '\r\n' if '\r\n' in text else '\n'
    have = SECTION.findall(text)
    for f in files:
        if f in have:
            continue
        sec = section(stem, f, new[f] if f in new else read(os.path.join(odir, f))).replace('\n', nl)
        at = next((m.start() for m in SECTION.finditer(text) if m.group(1) > f), None)
        if at is None:
            gap = '' if text.endswith(nl * 2) else nl if text.endswith(nl) else nl * 2
            text += gap + sec
        else:
            text = text[:at] + sec + nl + text[at:]
    return text, others


def write_index(odir):
    odir = odir.rstrip('/\\')
    files, others = rolled_files(os.listdir(odir))
    if not files:
        sys.exit(f'{odir}: no rolled files')
    stem = os.path.basename(odir)
    text = index_head(stem) + '\n'.join(section(odir, f, read(os.path.join(odir, f))) for f in files)
    open(os.path.join(odir, 'INDEX.md'), 'w', encoding='utf-8', newline='').write(text)
    print(f'{odir}/INDEX.md: {len(text.encode())} bytes, {len(files)} files')
    for f in others:
        print(f'  {stem}/{f}: not named as a rolled file, not indexed')


if __name__ == '__main__':
    if '-h' in sys.argv[1:] or '--help' in sys.argv[1:]:
        print(__doc__, end='')
        sys.exit(0)
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    write_index(sys.argv[1])
