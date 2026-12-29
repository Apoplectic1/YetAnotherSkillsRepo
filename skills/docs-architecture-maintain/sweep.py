#!/usr/bin/env python3
"""Print a maintain sweep's sources and budgets, or read its report back, one line per item with the rule.

python sweep.py [<dir>] [--budget-kb 40]            the sources: the live journals against their budget
                                                    (M17), the rolled files newer than the last watermark
                                                    (M19), the dated records, the archived designs (M11),
                                                    the targets past their budget (M9, M14), a split
                                                    target's parts each held to the budget too, the last
                                                    report
python sweep.py [<dir>] --check [<report>]          the run's report read back: the accounting slot (M16),
                                                    the ROADMAP lines a code-bug flag (M13), a held
                                                    promotion (M14) and a portfolio-level graduate (M15)
                                                    require; the newest docs/*maintain-report*.md by default
python sweep.py -h | --help                         this text; nothing read or written

Detection only: what graduates, where, and with which disposition is the sweep's judgment. Paths are
relative to <dir>. A report, never a change. A split target is a doc whose directory of the same name
holds its parts (split_doc.py's T5 split): a graduate lands in a part, so each part past the budget is
marked as a target past it is, and the index past the budget is marked as well. --check reads a
split ROADMAP whole: the index and every part its `## Parts` list names (an entry line
`- **<heading>** (<path in backticks>, N KB)`, the path under ROADMAP/), since the open lines it looks
for sit in the parts; a listed part that is missing stops the check, naming it. The split's own
apparatus is not read as open lines: the index's split note (the paragraph split_doc.py opens with
`Split (since YYYY-MM-DD): `), its `## Parts` list (written last, to the end of the file), and a part's
lines before its first `## ` heading (its title and header note). The report's held promotions (M14)
are read from its sections whose heading names held or M14 (none when the first line says none, else
its top-level items, at least one); a report with no such heading counts a line saying held only
when it names M14, a promotion, a graduate or a target doc (a `.md` name). A split line is asked for only
while a target the holds name is past its size on disk: a doc past the budget, or a reference doc that is
missing; where the heading or the line names M14, also an unsplit reference doc past half the budget, and
a hold that names no target. The other holds (the split is made, or they wait for an answer) are counted
only. A journal, a rolled file and a dated record named beside a target are its sources. --check is the
run's own read-back, before its report is committed: a later run reads a closed report, whose
portfolio-level graduate may have been placed since. A report's watermark slot is read in both modes as
--check reads it: a slot line naming no rolled file (`no rolled files`) is stated.
"""
import os
import re
import sys

JOURNALS = ['NOTEBOOK.md', 'CHANGELOG.md']
TARGETS = ['ARCHITECTURE.md', 'ROADMAP.md', 'DOMAIN.md', 'VERIFICATION.md']
DATED_HEAD = re.compile(r'^##+ +\**(\d{4}-\d{2}-\d{2})', re.M)
DATED_BULLET = re.compile(r'^- +\**(\d{4}-\d{2}-\d{2})', re.M)
DATED_NAME = re.compile(r'^(\d{4}-\d{2}-\d{2})')


def read(p):
    return open(p, encoding='utf-8', errors='replace', newline='').read()


def kb(n):
    return f'{n / 1024:.1f} KB'


def rel(p, d):
    return os.path.relpath(p, d).replace(os.sep, '/')


def dated(text):
    heads, bullets = DATED_HEAD.findall(text), DATED_BULLET.findall(text)
    dates, form = (heads, 'dated headings') if len(heads) >= len(bullets) else (bullets, 'dated bullets')
    order = ''
    if len(dates) >= 2:  # one day has no order to read here: rollover.py takes it from what the journal states
        order = ', newest first' if dates[0] > dates[-1] else ', oldest first' if dates[0] < dates[-1] \
            else ', one day' if len(set(dates)) == 1 else ', no order in its dates'
    return len(dates), form, order


def reports(d):
    """Maintain reports, newest name last: a Markdown file whose name says maintain and report, under docs/,
    docs/maintain/, NOTEBOOK/ or NOTEBOOK/maintain/ (a project that keeps docs/ for what travels files them
    under the journal)."""
    out = []
    for sub in ('docs', os.path.join('docs', 'maintain'), 'NOTEBOOK', os.path.join('NOTEBOOK', 'maintain')):
        p = os.path.join(d, sub)
        if os.path.isdir(p):
            out += [rel(os.path.join(p, x), d) for x in os.listdir(p)
                    if x.endswith('.md') and 'maintain' in x.lower() and 'report' in x.lower()]
    return sorted(out, key=lambda r: os.path.basename(r))


def field(text, *keys):
    """The last line carrying every key (case-insensitive), stripped, or '': the accounting slot ends a
    report, so the last mention is the slot's, not the scope's."""
    hit = ''
    for line in text.split('\n'):
        low = line.lower()
        if all(k in low for k in keys):
            hit = line.strip()
    return hit


NEGATED = re.compile(r'\bnone\b|: no\b|\bnothing\b|\bno [a-z-]+ (?:is|are|was|were)\b', re.I)


def count(text, pattern):
    """Lines carrying the pattern; a heading (it names a section, not an item) and a line that says none,
    no or nothing beside the word are not counted."""
    return len([l for l in text.split('\n')
                if re.search(pattern, l, re.I) and not l.lstrip().startswith('#') and not NEGATED.search(l)])


HEADING = re.compile(r'^(#{1,6}) ')
HELD_HEAD = re.compile(r'^#{1,6} .*(?:\bheld\b|\bM14\b)', re.I)  # a section that records the holds
ITEM = re.compile(r'^(?:[-*+]|\d+[.)]) ')  # a top-level list item: one held promotion
HELD_NAMES = re.compile(r'\bM14\b|promotion|promoted|graduate|\.md\b', re.I)  # what makes a line a hold: the rule, the act or a target doc


def held_promotions(text):
    """The held promotions a report records (M14): (their count, [(names M14, text)], one per held
    section or per line). A heading at any level that names held as a word or M14 opens a section, to
    the next heading of its level or above; the holds are read from those sections alone: a section
    whose first non-blank line says none, no or nothing (NEGATED) holds none, another holds its
    top-level list items, at least one. With no such heading, a line counts when it carries held as a
    word and names M14, a promotion, a graduate or a target doc (a `.md` name), and is no heading and
    not negated: plain prose ("`main` is held") never counts. Such a line's text is its whole list item
    or paragraph, since the target may sit on a wrapped line."""
    lines = [l.rstrip('\r') for l in text.split('\n')]
    total, found, blocks, i = 0, False, [], 0
    while i < len(lines):
        if not HELD_HEAD.match(lines[i]):
            i += 1
            continue
        found, level, j = True, len(HEADING.match(lines[i]).group(1)), i + 1
        while j < len(lines) and not (HEADING.match(lines[j]) and len(HEADING.match(lines[j]).group(1)) <= level):
            j += 1
        body = lines[i + 1:j]
        first = next((l for l in body if l.strip()), '')
        if first and not NEGATED.search(first):
            total += max(1, sum(1 for l in body if ITEM.match(l)))
            blocks.append(('M14' in lines[i], '\n'.join(body)))
        i = j
    if found:
        return total, blocks
    for i, l in enumerate(lines):
        if re.search(r'\bheld\b', l, re.I) and HELD_NAMES.search(l) and not l.lstrip().startswith('#') \
                and not NEGATED.search(l):
            a, b = i, i + 1
            while a > 0 and lines[a - 1].strip() and not ITEM.match(lines[a]) and not HEADING.match(lines[a - 1]):
                a -= 1
            while b < len(lines) and lines[b].strip() and not ITEM.match(lines[b]) and not HEADING.match(lines[b]):
                b += 1
            item = '\n'.join(lines[a:b])
            total += 1
            blocks.append(('M14' in item, item))
    return total, blocks


def named_targets(d, text):
    """The documents a hold's text names as [(path, bytes or None when missing)]: a reference doc of the
    set, on disk or not, and any other `.md` under D that exists. A journal, its rolled files and a dated
    record are where a hold comes from, not where it lands."""
    ticked = [m.group(1) for m in re.finditer(r'`([^`\n]+?\.md)\b[^`\n]*`', text)]
    plain = re.findall(r'[\w./-]+\.md\b', re.sub(r'`[^`\n]*`', ' ', text))
    out = {}
    for tok in ticked + plain:
        r = os.path.normpath(tok).replace(os.sep, '/')
        steps = r.split('/')
        if os.path.isabs(tok) or steps[0] in ('..', 'NOTEBOOK', 'CHANGELOG') + tuple(JOURNALS) or any(DATED_NAME.match(x) for x in steps):
            continue
        p = os.path.join(d, r)
        if os.path.isfile(p):
            out[r] = os.path.getsize(p)
        elif r in TARGETS:
            out[r] = None
    return list(out.items())


def split_owed(d, blocks, budget):
    """Is a split job still pending for these holds: is a target they name past its size today (M9, M14)?"""
    for m14, text in blocks:
        targets = named_targets(d, text)
        if m14 and not targets:
            return True
        for r, n in targets:
            unsplit = r in TARGETS and not os.path.isdir(os.path.join(d, r[:-3]))
            if n is None or n > (budget // 2 if m14 and unsplit else budget):
                return True
    return False


def sources(d, budget, say):
    say(f'docs-architecture-maintain sweep (budget {budget // 1024} KB per journal; a line ending in -> <rule> names the rule)')
    last = reports(d)
    watermark, wm = '', ''
    if last:  # the slot as --check reads it: any watermark line is stated; a rolled file it names is the mark
        wm = field(read(os.path.join(d, last[-1])), 'watermark')
        m = re.search(r'(?:NOTEBOOK|CHANGELOG)/[\w.-]+\.md', wm)
        watermark = m.group(0) if m else ''
    say('')
    say('the journal (the live files)')
    n0 = len(say.out)
    slices = []
    for j in JOURNALS:
        p = os.path.join(d, j)
        if not os.path.isfile(p):
            continue
        t = read(p)
        b = len(t.encode('utf-8'))
        n, form, order = dated(t)
        line = f'  {j} {kb(b)}, {n} {form}{order}'
        if b > budget:
            line += f'; past {budget // 1024} KB -> M17 (rollover.py, a dry run first; carry the open threads, M18)'
        elif n == 0 and b > 4096:
            line += '; no dated entries -> M17 (rollover.py refuses it: a SETUP finding)'
        say(line)
        slices.append(j)
        rolled = os.path.join(d, j[:-3])
        if os.path.isdir(rolled):
            files = sorted(f for f in os.listdir(rolled) if f.endswith('.md') and f != 'INDEX.md')
            stem = j[:-3]
            newer = [f for f in files if not watermark or f'{stem}/{f}' > watermark]
            line = f'  {stem}/ (rolled, frozen): {len(files)} files' \
                   + ('' if os.path.isfile(os.path.join(rolled, 'INDEX.md')) else ', no INDEX.md -> M17 (journal_index.py)')
            if files:
                line += (f'; newer than the watermark: {", ".join(newer)}' if watermark and newer
                         else '; none newer than the watermark' if watermark
                         else '; every file is a slice (the last watermark names no rolled file)' if wm
                         else '; every file is a slice (no watermark yet)') + ' -> M19'
            say(line)
            slices += [f'{stem}/{f}' for f in newer]
    docs = os.path.join(d, 'docs')
    if os.path.isdir(docs):
        recs = [x for x in sorted(os.listdir(docs)) if x.endswith('.md') and DATED_NAME.match(x)
                and os.path.isfile(os.path.join(docs, x)) and 'maintain-report' not in x and 'audit-report' not in x]
        say(f'  docs/: {len(recs)} dated records (a spent one archives, M3 and M7; the reports are not sources)')
        if recs:
            slices.append(f'docs/ ({len(recs)} records)')
    arch = os.path.join(d, 'openspec', 'changes', 'archive')
    if os.path.isdir(arch):
        designs = sorted(f'openspec/changes/archive/{x}/design.md' for x in os.listdir(arch)
                         if os.path.isfile(os.path.join(arch, x, 'design.md')))
        say(f'  openspec/changes/archive/: {len(designs)} design docs -> M11 (a first-class source; cross-ref only, never edited)')
        if designs:
            slices.append(f'openspec/changes/archive/ ({len(designs)} designs)')
    if len(say.out) == n0:
        say('  no journal: nothing to sweep (a SETUP finding)')
    say('')
    say('the last report')
    if last:
        t = read(os.path.join(d, last[-1]))
        stated = watermark or (f'"{wm[:90]}" (no rolled file named)' if wm else 'not stated -> M16')
        say(f'  {last[-1]}: watermark {stated}; '
            f'{count(t, r"\bheld\b")} lines saying held; {count(t, r"flag-code-bug")} lines naming flag-code-bug'
            + (f'; {len(last) - 1} earlier' if len(last) > 1 else ''))
    else:
        say('  none (docs/, docs/maintain/, NOTEBOOK/, NOTEBOOK/maintain/): the first sweep '
            '(every rolled file is a slice; the report starts the watermark, M16)')
    say('')
    say('the targets (where a graduate lands)')
    for r in TARGETS:
        p = os.path.join(d, r)
        if not os.path.isfile(p):
            say(f'  {r:16}  missing (a SETUP finding; a graduate aimed here has no home)')
            continue
        t = read(p)
        b = len(t.encode('utf-8'))
        topics = len(re.findall(r'^## ', t, re.M))
        line = f'  {r:16} {kb(b):>9}   {topics} `##` topics'
        sd = os.path.join(d, r[:-3])
        if os.path.isdir(sd):
            parts = sorted(x for x in os.listdir(sd) if x.endswith('.md'))
            if b > budget:  # the index is held to the budget as an unsplit target is
                line += (f'; past {budget // 1024} KB -> M14 (a graduate aimed here is held; '
                         f'an index splits no further: its preamble and its lines are the lever)')
            line += f'; split: {r[:-3]}/ holds {len(parts)} parts (a promotion lands in the part whose heading it belongs under, M14)'
            say(line)
            for x in parts:  # a part is where a graduate lands: held to the budget as a target is
                pb = os.path.getsize(os.path.join(sd, x))
                if pb > budget:
                    say(f'    {r[:-3]}/{x} {kb(pb)}; past {budget // 1024} KB -> M14 (a graduate aimed here is held; '
                        f'one topic past the budget stays one part, its `###` headings are the lever)')
            continue
        if b > budget:
            line += f'; past {budget // 1024} KB -> M14 (a graduate aimed here is held; the split is SETUP\'s T5)'
        elif b > budget // 2:
            line += f'; past half the budget: the M9 content test decides (held if dominated by content a split would relocate)'
        say(line)
    rp = os.path.join(d, 'CLAUDE.md')
    if os.path.isfile(rp):  # the reference docs the router names outside the set (an HTML document has no budget rule)
        others = []
        for tok in re.findall(r'`([^`\n]+)`', read(rp)):
            if not tok.lower().endswith(('.md', '.html')) or any(c in tok for c in '<>*{}'):
                continue
            p = os.path.normpath(os.path.join(d, tok))
            r_ = rel(p, d)
            if os.path.isfile(p) and r_ not in TARGETS + JOURNALS + ['CLAUDE.md', 'README.md', 'RELEASING.md'] and r_ not in others:
                others.append(r_)
        if others:
            say('  router-named documents outside the set (no budget rule for an HTML document; the M9 content test is the reader\'s): '
                + ', '.join(f'{o} ({kb(os.path.getsize(os.path.join(d, o)))})' for o in others))
    up = os.path.dirname(d)
    pd = os.path.join(up, 'DOMAIN.md')
    if os.path.isfile(os.path.join(up, 'CLAUDE.md')):
        say(f'  portfolio DOMAIN: ' + (f'../DOMAIN.md present ({kb(os.path.getsize(pd))}) -> M15 (the portfolio-level target)'
                                       if os.path.isfile(pd) else 'none beside the ancestor router -> M15 (a portfolio-level graduate is flag-and-ask)'))
    say('')
    say('the slices (M10): ' + ', '.join(slices))


PART = re.compile(r'^- \*\*.*?\*\* \(`([^`]+)`, \d+\.\d KB\)')  # an entry of a split index's `## Parts` list


SPLIT_NOTE = re.compile(r'^Split \(since \d{4}-\d{2}-\d{2}\): ')  # the index's note, as split_doc.py opens it
SECTION = re.compile(r'^## ', re.M)  # a part's section starts here; the lines above are its title and note


def roadmap_text(d):
    """ROADMAP.md, or '' when absent. A split ROADMAP (a `## Parts` list naming files under ROADMAP/) is
    read whole, since an open line M13, M14 or M15 asks for may sit in a part, and without the split's
    own apparatus, which names the split and is no open line: the index's split note paragraph, its
    `## Parts` list (split_doc.py writes it last, to the end of the file), and each part's lines before
    its first `## ` heading."""
    rm = os.path.join(d, 'ROADMAP.md')
    if not os.path.isfile(rm):
        return ''
    text = read(rm)
    lines = text.split('\n')
    heads = [l.rstrip('\r') for l in lines]
    if '## Parts' not in heads:
        return text
    k = heads.index('## Parts')
    keep, note = [], False
    for l in lines[:k]:
        if SPLIT_NOTE.match(l):
            note = True
        elif note and not l.strip():
            note = False
        if not note:
            keep.append(l)
    out = '\n'.join(keep)
    for l in lines[k + 1:]:
        m = PART.match(l)
        if m and m.group(1).startswith('ROADMAP/'):
            p = os.path.join(d, m.group(1))
            if not os.path.isfile(p):
                sys.exit(f'ROADMAP.md lists {m.group(1)}, not found: the split index is stale (split_doc.py --check)')
            part = read(p)
            s = SECTION.search(part)
            out += '\n' + (part[s.start():] if s else part)
    return out


def check(d, report, budget, say):
    if report is None:
        rs = reports(d)
        if not rs:
            sys.exit('no docs/*maintain-report*.md to check: the run has not persisted its report (M13, M16)')
        report = rs[-1]
    p = os.path.join(d, report)
    if not os.path.isfile(p):
        sys.exit(f'{report}: not found')
    t = read(p)
    roadmap = roadmap_text(d)
    say(f'docs-architecture-maintain check of {report} (a line ending in -> <rule> names what is missing)')
    say('')
    name = os.path.basename(report)
    say('  the name: ' + ('dated' if DATED_NAME.match(name) else 'not dated -> M13 (a dated report)'))
    prune = field(t, 'prune', 'candidate')
    say('  prune/archive candidates: ' + (f'"{prune[:90]}"' if prune else 'no line -> M16'))
    delta = field(t, 'net', 'delta') or field(t, 'reference-tier delta')
    say('  net reference-tier delta: ' + (f'"{delta[:90]}"' if delta else 'no line -> M16'))
    wm = field(t, 'watermark')
    say('  watermark: ' + (f'"{wm[:90]}"' if wm else 'no line -> M16'))
    bugs = count(t, r'flag-code-bug')
    if bugs:
        lines = [l for l in roadmap.split('\n') if re.search(r'code bug|flag-code-bug|' + re.escape(name), l, re.I)]
        say(f'  flag-code-bug in the report: {bugs} mention(s); ROADMAP lines carrying a code bug or naming the report: {len(lines)}'
            + ('' if lines else ' -> M13 (one line per surviving bug, or one line pointing at the report)'))
    else:
        say('  flag-code-bug in the report: none')
    held, blocks = held_promotions(t)
    if held:
        lines = [l for l in roadmap.split('\n') if re.search(r'split', l, re.I) and re.search(r'T5|split_doc|by `##`|topic', l, re.I)]
        say(f'  held promotions: {held} line(s) saying held; ROADMAP lines naming a split job (T5, split_doc.py): {len(lines)}'
            + ('' if lines else ' -> M14 (one open line naming the pending split job and its shape)' if split_owed(d, blocks, budget)
               else ' (no target they name is past its size today: no split is owed)'))
    else:
        say('  held promotions: none mentioned')
    port = count(t, r'flag-and-ask|portfolio-level')
    if port:
        lines = [l for l in roadmap.split('\n') if re.search(r'portfolio', l, re.I) and re.search(r'DOMAIN|placement|home', l, re.I)]
        say(f'  portfolio-level graduates: {port} mention(s); ROADMAP lines asking for the placement: {len(lines)}'
            + ('' if lines else ' -> M15 (one open line for the placement decision)'))
    else:
        say('  portfolio-level graduates: none mentioned')


def main(argv):
    args = argv[1:]
    if '-h' in args or '--help' in args:
        print(__doc__, end='')
        return
    budget = 40 * 1024
    if '--budget-kb' in args:
        i = args.index('--budget-kb')
        budget = int(args[i + 1]) * 1024
        del args[i:i + 2]
    report = None
    checking = '--check' in args
    if checking:
        i = args.index('--check')
        if i + 1 < len(args) and not args[i + 1].startswith('--'):
            report = args[i + 1]
            del args[i:i + 2]
        else:
            del args[i]
    d = os.path.abspath(args[0]) if args else os.getcwd()
    if not os.path.isdir(d):
        sys.exit(f'{d}: not a directory')
    out = []

    def say(line):
        out.append(line)
    say.out = out
    if checking:
        check(d, report, budget, say)
    else:
        sources(d, budget, say)
    print('\n'.join(out))


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace', newline='\n')
    main(sys.argv)
