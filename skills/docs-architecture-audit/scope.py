#!/usr/bin/env python3
"""Print what a docs-architecture audit of <dir> covers, one line per item with the rule it keys.

python scope.py [<launch dir>] [--skip <dir>]... [--lens release] [--root <dir>] [--global <file>|none]
                [--memory <file>|none]

The scope (R12 to R16), the chain row (R30, through chain_budget.py beside this script), the
structural findings a count can make (R25; a split index that no longer lists its parts), and
the seed of the cross-reference pass (R19): every path and section citation in the router and
the reference docs that does not resolve. With --lens release, the lines in the in-scope docs
that carry the phrases a release leaves behind (R29). Detection only: a claim's modality, what a
block of the router is, and whether a mismatch is drift or a contract are the workers' judgments.
Paths are relative to <dir>. A report, never a change.

An unresolved path is looked for in the sibling repositories too (the nearest ancestor with a
CLAUDE.md, else the parent directory, three levels deep). --skip <dir>, repeatable, names a
directory that is off limits: nothing at or beneath it is listed or opened, wherever it lies, by a
walk, a citation or a link; the report counts it and the citations into it, and names it only where
it quotes a line of the project's own docs. The chain row still measures what the harness itself
loads at launch. A --skip that is not a directory or that holds the launch directory is refused, as
is an argument not listed here. Directories are read against the current directory.
"""
import os
import re
import subprocess
import sys

CANON = ['ARCHITECTURE.md', 'ROADMAP.md', 'DOMAIN.md', 'VERIFICATION.md']
JOURNAL = ['NOTEBOOK.md', 'CHANGELOG.md']
EXCLUDED = ['vendor', 'third_party', 'node_modules', 'bin', 'obj', 'dist', 'target', 'out', '.claude', 'openspec']
ARCHIVES = ['docs/archive', 'openspec/changes/archive', 'archive']
LENS = ['waits for', 'wait for', 'waiting for', 'not yet', 'until', 'today', 'currently', 'pending',
        'in progress', 'for now']
EXT = ('.md', '.py', '.cs', '.json', '.toml', '.yaml', '.yml', '.txt', '.ps1', '.sh', '.csv', '.html',
       '.js', '.ts', '.c', '.h', '.cpp', '.vhd', '.v', '.sv', '.ini', '.cfg', '.xml', '.bat')
NUMBER = r'(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)'
DATED_HEAD = re.compile(r'^##+ +\**(\d{4}-\d{2}-\d{2})', re.M)
DATED_BULLET = re.compile(r'^- +\**(\d{4}-\d{2}-\d{2})', re.M)
TOKEN = re.compile(r'`([^`\n]+)`')
SECTION = re.compile(r'(root )?(?:`([^`]+\.md)`|\b([A-Z][A-Za-z_-]{2,})(?:\.md)?) § ([^,.;:)\n`"”]+)')
VERSION = re.compile(r'\bv\d+\.\d+|\b\d+\.\d+\.\d+\b|\b(?:release|version)\b', re.I)
COUNT = re.compile(r'\b' + NUMBER + r'\s+(?:[a-z-]{3,}\s+){0,2}[a-z]{3,}s\b', re.I)


def read(p):
    return open(p, encoding='utf-8', errors='replace', newline='').read()


def kb(n):
    return f'{n / 1024:.1f} KB'


def rel(p, d):
    return os.path.relpath(p, d).replace(os.sep, '/')


def is_pathlike(tok):
    dated = re.match(r'(?:[\w./-]+/)?\d{4}-\d{2}-\d{2} - [^/]+\.\w+$', tok)  # the spaced dated form, `docs/YYYY-MM-DD - name.md`
    if (' ' in tok and not dated) or any(c in tok for c in '<>*{}|$?…') or '...' in tok \
            or tok.startswith(('http://', 'https://', '--', '-')) or re.match(r'[\w.-]+\.(com|org|net|io|dev)/', tok) \
            or re.match(r'[A-Za-z]:[/\\]', tok) \
            or (tok.startswith('.') and tok.count('.') == 1 and '/' not in tok):  # a drive path (a tool's install), a bare extension `.cs`
        return False
    return '/' in tok or tok.lower().endswith(EXT)


class Disk:
    """The disk tests of a run, each false or empty at or beneath a directory in skip. A path is compared as written
    first, so a plain path into one is never touched, then with links resolved."""
    def __init__(self, skip):
        self.written = [os.path.normcase(os.path.abspath(s)) for s in skip]
        self.real = [os.path.normcase(os.path.realpath(s)) for s in skip]

    def skipped(self, p):
        def under(q, roots):
            q = os.path.normcase(q)
            return any(q == r or q.startswith(r.rstrip(os.sep) + os.sep) for r in roots)
        return bool(self.written) and (under(os.path.abspath(p), self.written) or under(os.path.realpath(p), self.real))

    def isfile(self, p):
        return not self.skipped(p) and os.path.isfile(p)

    def isdir(self, p):
        return not self.skipped(p) and os.path.isdir(p)

    def exists(self, p):
        return not self.skipped(p) and os.path.exists(p)

    def listing(self, p):
        return sorted(os.listdir(p)) if self.isdir(p) else []

    def walk(self, d):
        """os.walk, a skipped directory dropped before it is entered or named."""
        for cur, dirs, files in os.walk(d):
            dirs[:] = [x for x in dirs if not self.skipped(os.path.join(cur, x))]
            yield cur, dirs, files


def ancestors(d, root_):
    """Parent directories carrying a CLAUDE.md, nearest first, up to --root (inclusive) or the drive root."""
    found, cur = [], os.path.dirname(d)
    stop = os.path.abspath(root_) if root_ else None
    while True:
        if os.path.isfile(os.path.join(cur, 'CLAUDE.md')):
            found.append(cur)
        if (stop and os.path.normcase(cur) == os.path.normcase(stop)) or os.path.dirname(cur) == cur:
            break
        cur = os.path.dirname(cur)
    return found


def subprojects(d, disk):
    found = []
    for cur, dirs, files in disk.walk(d):
        dirs[:] = sorted(x for x in dirs if not x.startswith('.') and x not in EXCLUDED)
        if cur != d and ('CLAUDE.md' in files or os.path.isdir(os.path.join(cur, '.git'))):
            found.append(cur)
            dirs[:] = []
            continue
        if cur != d and rel(cur, d).count('/') >= 1:
            dirs[:] = []
    return found


def tree_index(d, disk, depth=None):
    """Basename -> relative paths (files, and directories as 'name/'), for the rename-orphan check; .git and
    generated trees skipped, sub-projects and .claude/ included (a router names a sub-project's file, a rule file)."""
    index = {}
    for cur, dirs, files in disk.walk(d):
        if depth is not None and cur != d and rel(cur, d).count('/') + 1 >= depth:
            dirs[:] = []
        dirs[:] = [x for x in dirs if x == '.claude' or (not x.startswith('.') and x not in EXCLUDED)]
        for x in dirs:
            index.setdefault(x + '/', []).append(rel(os.path.join(cur, x), d) + '/')
        for f in files:
            index.setdefault(f, []).append(rel(os.path.join(cur, f), d))
    return index


def line_of(text, tok):
    for i, line in enumerate(text.split('\n'), 1):
        if tok in line:
            return i, line.strip()
    return 0, ''


def heading_in(text, heading):
    return bool(re.search(r'^#+\s.*' + re.escape(heading.strip()), text, re.M | re.I))


def main(argv):
    args = argv[1:]
    if '-h' in args or '--help' in args:
        print(__doc__.strip())
        return

    def opt(name, default=None):
        if name in args:
            i = args.index(name)
            if i + 1 == len(args):
                sys.exit(f'{name}: no value given')
            v = args[i + 1]
            del args[i:i + 2]
            return v
        return default

    lens = opt('--lens')
    glob_, memory, root_ = opt('--global'), opt('--memory'), opt('--root')
    skip = []
    while '--skip' in args:
        skip.append(opt('--skip'))
    unknown = [a for a in args if a.startswith('-')] or args[1:]
    if unknown:
        sys.exit(f'{" ".join(unknown)}: not an argument of scope.py (see --help)')
    d = os.path.abspath(args[0]) if args else os.getcwd()
    if not os.path.isdir(d):
        sys.exit(f'{d}: not a directory')
    for s in skip:
        if not os.path.isdir(s):
            sys.exit(f'--skip {s}: not a directory (read against {os.getcwd()})')
        if Disk([s]).skipped(d):
            sys.exit(f'--skip {s}: holds the launch directory {d}')
    disk = Disk(skip)
    out = []
    say = out.append
    say('docs-architecture-audit scope (a line ending in -> <rule> names the rule that governs it)')

    # The router and its ancestors
    say('')
    say('the router')
    rp = os.path.join(d, 'CLAUDE.md')
    router = read(rp) if disk.isfile(rp) else ''
    if router:
        say(f'  CLAUDE.md {router.count(chr(10))} lines, {kb(len(router.encode("utf-8")))} (placement-audited itself: R26, R30)')
    else:
        say('  no CLAUDE.md: nothing routes this directory; the canonical set is the scope -> R12')
    for a in ancestors(d, root_):
        say(f'  ancestor router {rel(os.path.join(a, "CLAUDE.md"), d)} ({kb(os.path.getsize(os.path.join(a, "CLAUDE.md")))}): '
            'loads in every session here; its weight is its own audit\'s (R30)')
    subs = subprojects(d, disk)
    index = tree_index(d, disk)

    # What the router names
    tokens = [t for t in TOKEN.findall(router) if is_pathlike(t) or re.fullmatch(r'[a-z0-9][a-z0-9-]*', t)]
    named_files, named_specs = [], []
    for t in tokens:
        p = os.path.normpath(os.path.join(d, t))
        if disk.isfile(p):
            r = rel(p, d)
            if r not in named_files:
                named_files.append(r)
        elif disk.isdir(p):
            m = re.fullmatch(r'openspec/specs/([^/]+)/?', rel(p, d) + ('/' if t.endswith('/') else ''))
            if m and disk.isfile(os.path.join(p, 'spec.md')):  # a spec named by its directory
                s = f'openspec/specs/{m.group(1)}/spec.md'
                if s not in named_specs:
                    named_specs.append(s)
            continue
        elif re.fullmatch(r'[a-z0-9][a-z0-9-]*', t) and disk.isfile(os.path.join(d, 'openspec', 'specs', t, 'spec.md')):
            s = f'openspec/specs/{t}/spec.md'
            if s not in named_specs:
                named_specs.append(s)
    for f in list(named_files):
        if f.startswith('openspec/specs/') and f.endswith('spec.md'):
            named_files.remove(f)
            if f not in named_specs:
                named_specs.append(f)

    say('')
    say('in scope (R12)')
    reference = []
    for f in CANON + ['RELEASING.md']:
        if disk.isfile(os.path.join(d, f)):
            reference.append(f)
            how = 'named by the router' if f in named_files else 'present, not named by the router'
            say(f'  {f:16} {kb(os.path.getsize(os.path.join(d, f))):>9}   {how}')
    routed_dated, routed_leaves = [], []
    for f in named_files:
        if f in reference or os.path.basename(f) == f and f in JOURNAL + ['CLAUDE.md', 'README.md']:
            continue
        top = f.split('/')[0]
        n, line = line_of(router, f)
        if not n:
            n, line = line_of(router, os.path.basename(f))
        quote = line[:100] + ('...' if len(line) > 100 else '')
        if f.startswith('docs/'):
            routed_dated.append(f)
            kind = 'a dated doc' if re.match(r'docs/\d{4}-\d{2}-\d{2}', f) else 'an undated doc under docs/'
            say(f'  {f}: {kind} the router names (line {n}: "{quote}") -> R12 (named: in scope; its role is the line\'s)')
        elif top in EXCLUDED:
            routed_leaves.append(f)
            say(f'  {f}: a router-named leaf inside an excluded tree (line {n}: "{quote}") -> R13 (in scope)')
        elif f.endswith('.md'):
            reference.append(f)
            say(f'  {f}: named by the router outside the canonical set (line {n}: "{quote}") -> R12')
    for s in named_specs:
        say(f'  {s}: a router-named spec: currency-audited, never edited -> R13 (a wrong SHALL is spec-change)')
    parts = {}
    for f in reference:
        stem = f[:-3]
        sd = os.path.join(d, stem)
        if disk.isdir(sd):
            ps = [x for x in disk.listing(sd) if x.endswith('.md')]
            parts[f] = [f'{stem}/{x}' for x in ps]
            stale = split_check(os.path.join(d, f))
            say(f'  {stem}/: {len(ps)} parts of the split {f}, each the index\'s tier and charter -> R12'
                + ('' if not stale else f' (the index is stale, {len(stale)} finding(s): split_doc.py --reindex)'))
            for x in stale[:8]:
                say(f'    {x}')
            if len(stale) > 8:
                say(f'    ... {len(stale) - 8} more (split_doc.py --check)')

    say('')
    say('out of scope')
    journal = [j for j in JOURNAL if disk.isfile(os.path.join(d, j))]
    docs = os.path.join(d, 'docs')
    records = []
    if disk.isdir(docs):
        records = [f'docs/{x}' for x in disk.listing(docs) if x.endswith('.md') and disk.isfile(os.path.join(docs, x))
                   and f'docs/{x}' not in routed_dated]
    rolled = [j[:-3] + '/' for j in JOURNAL if disk.isdir(os.path.join(d, j[:-3]))]
    if journal or records or rolled:
        say(f'  journal, never currency-audited: {", ".join(journal + rolled)}'
            + (f'{"; " if journal or rolled else ""}docs/ ({len(records)} unrouted dated records)' if disk.isdir(docs) else '')
            + ' -> R14')
    arch = [a + '/' for a in ARCHIVES if disk.isdir(os.path.join(d, a))]
    if arch:
        say(f'  archives: {", ".join(arch)} -> R14')
    excl = [x + '/' for x in EXCLUDED if disk.isdir(os.path.join(d, x))]
    if excl:
        say(f'  excluded trees present: {", ".join(excl)} (unrouted content; a router-named leaf is in) -> R13')
    specs_dir = os.path.join(d, 'openspec', 'specs')
    if disk.isdir(specs_dir):
        unnamed = [f'openspec/specs/{x}/spec.md' for x in disk.listing(specs_dir)
                   if disk.isfile(os.path.join(specs_dir, x, 'spec.md')) and f'openspec/specs/{x}/spec.md' not in named_specs]
        if unnamed:
            say(f'  specs the router does not name: {", ".join(unnamed)} -> R13 (out)')
    for s in subs:
        why = 'own CLAUDE.md' if disk.isfile(os.path.join(s, 'CLAUDE.md')) else 'own .git'
        say(f'  sub-project {rel(s, d)}/ ({why}): flag-and-skip, its own audit -> R16')
    if skip:
        say(f'  skipped by --skip: {len(skip)} director{"y" if len(skip) == 1 else "ies"}, never listed or opened')
    if len(out) and out[-1] == 'out of scope':
        say('  nothing beyond the defaults')

    # Cold docs cited from the reference tier
    scope_docs = (['CLAUDE.md'] if router else []) + reference + routed_dated + routed_leaves + [p for ps in parts.values() for p in ps]
    cold = []
    for f in scope_docs:
        text = read(os.path.join(d, f))
        for t in TOKEN.findall(text):
            if not is_pathlike(t):
                continue
            p = os.path.normpath(os.path.join(d, t))
            r = rel(p, d) if disk.isfile(p) else None
            if r and (r.startswith('docs/') and r not in routed_dated or re.match(r'openspec/changes/archive/.*/design\.md$', r)):
                n, _ = line_of(text, t)
                cold.append((r, f'{f}:{n}'))
    if cold:
        say('')
        say('cold docs cited from the reference tier (consistency check only) -> R15')
        seen = set()
        for r, where in cold:
            if r in seen:
                continue
            seen.add(r)
            kind = 'an archived design: its values are design-time, never a tier violation' if 'openspec/changes/archive' in r \
                else 'a dated record: a code-coupled fact inside it is a tier violation'
            say(f'  {r}, cited by {where} ({kind})')

    # Structure
    say('')
    say('structure')
    rm = os.path.join(d, 'ROADMAP.md')
    if disk.isfile(rm):
        t = read(rm)
        for m in re.finditer(r'^## +(.*?)\s*$', t, re.M):
            if 'shipped' in m.group(1).lower() or 'history' in m.group(1).lower():
                nxt = re.search(r'^## ', t[m.end():], re.M)
                sec = t[m.end(): m.end() + nxt.start()] if nxt else t[m.end():]
                n = len(DATED_HEAD.findall(sec)) + len(DATED_BULLET.findall(sec))
                inline = len(re.findall(r'\b\d{4}-\d{2}-\d{2}\b', sec))
                say(f'  ROADMAP.md "{m.group(1)}": {n} dated entries'
                    + (f', {inline} dates inline in prose' if n == 0 and inline else '')
                    + (' -> R25 (one structural flag, move-to CHANGELOG.md; the entries are journal-tier)' if n > 5
                       else ' -> R25 if the prose is a history (a digest keeps five lines)' if n == 0 and inline > 5 else ''))
    for f in reference:
        b = os.path.getsize(os.path.join(d, f))
        if b > 40 * 1024 and f not in parts:
            say(f'  {f} {kb(b)}: past the budget and unsplit (a SETUP T5 job, reported here)')
    out.extend(chain_lines(d, glob_, memory, root_))

    # The cross-reference seed
    say('')
    say('cross-references that do not resolve (the seed of the R19 pass; code identifiers are the workers\')')
    n0 = len(out)
    resolved = 0
    anc = ancestors(d, root_)
    sibling_index = None
    into_skipped = 0

    def leads_into_skipped(path, base):
        """A citation into a --skip directory, written from its own doc, from here or from an ancestor router."""
        return any(disk.skipped(os.path.join(b, path)) for b in [base, d] + (anc or [os.path.dirname(d)]))

    found = []  # (file, line, token, occurrences, elsewhere, near): printed after the conventions are known
    for f in scope_docs:
        text = read(os.path.join(d, f))
        base = os.path.dirname(os.path.join(d, f))
        seen = {}
        for t in TOKEN.findall(text):
            if not is_pathlike(t) or t.startswith(('~', '/')):
                continue
            if t in seen:
                seen[t] += 1
                continue
            seen[t] = 1
            cands = [os.path.normpath(os.path.join(base, t)), os.path.normpath(os.path.join(d, t))]
            name = os.path.basename(t.rstrip('/')) + ('/' if t.endswith('/') else '')
            if any(disk.exists(c) for c in cands) or ('/' not in t.rstrip('/') and name in index):
                resolved += 1
                seen[t] = 0
                continue
            if leads_into_skipped(t, base):
                into_skipped += 1
                continue
            n, _ = line_of(text, t)
            elsewhere = [p for p in index.get(name, []) if p != t]
            near = []
            at_root = root_ and os.path.normcase(os.path.abspath(root_)) == os.path.normcase(os.path.abspath(d))
            above = anc[0] if anc else (None if at_root else os.path.dirname(d))
            if not elsewhere and above:  # a sibling's file: under the nearest ancestor router, or beside this repository
                if sibling_index is None:
                    sibling_index = tree_index(above, disk, depth=3)
                near = [rel(os.path.join(above, p), d) for p in sibling_index.get(name, [])]
            found.append((f, n, t, seen, elsewhere, near))
        for m in SECTION.finditer(text):
            is_root, doc, heading = bool(m.group(1)), m.group(2) or (m.group(3) + '.md'), m.group(4).strip()
            if '<' in heading:  # a template ("DOC § <heading>"), not a citation
                continue
            targets = []
            if doc == 'CLAUDE.md' and (is_root or f != 'CLAUDE.md' and not router):
                targets = [os.path.join(a, 'CLAUDE.md') for a in anc]
            if not targets:
                targets = [os.path.join(d, doc)] + [os.path.join(d, p) for p in parts.get(doc, [])]
                if doc == 'CLAUDE.md':
                    targets += [os.path.join(a, 'CLAUDE.md') for a in anc]
            hit = next((tg for tg in targets if disk.isfile(tg) and heading_in(read(tg), heading)), None)
            if hit:
                resolved += 1
                continue
            if leads_into_skipped(doc, base):
                into_skipped += 1
                continue
            n, _ = line_of(text, m.group(0))
            where = ', '.join(rel(tg, d) for tg in targets if disk.isfile(tg)) or f'{doc} (absent)'
            say(f'  {f}:{n} "{doc} § {heading}": no such heading in {where} -> R19')
    # A convention: three or more paths that resolve under one directory are written relative to it.
    prefixes = {}
    for f, n, t, seen, elsewhere, near in found:
        tail = t.lstrip('./')
        for p in elsewhere:
            if p.endswith('/' + tail):
                prefixes.setdefault(p[:len(p) - len(tail)], set()).add(t)
    conventions = {pre: toks for pre, toks in prefixes.items() if len(toks) >= 3}
    for pre, toks in sorted(conventions.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        say(f'  {len(toks)} paths written relative to `{pre}` resolve under it: the docs\' convention, not orphans '
            f'(the workers read them so; the first: `{sorted(toks)[0]}`)')
    for f, n, t, seen, elsewhere, near in found:
        if any(t in toks for toks in conventions.values()):
            continue
        more = f' ({seen[t] - 1} more occurrence{"s" if seen[t] > 2 else ""})' if seen[t] > 1 else ''
        name = os.path.basename(t.rstrip('/')) + ('/' if t.endswith('/') else '')
        tail = t.lstrip('./')
        under = [p[:len(p) - len(tail)] for p in elsewhere if p.endswith('/' + tail)]
        if under:
            say(f'  {f}:{n} `{t}`: written relative to `{under[0]}`, resolves under it -> R19 (name the base, or write it '
                f'from the root){more}')
        elif elsewhere:
            say(f'  {f}:{n} `{t}`: not at that path; {name} is at {", ".join(elsewhere[:3])} -> R19 (a rename-orphan?){more}')
        elif near:
            say(f'  {f}:{n} `{t}`: not in this tree; {"under the ancestor" if anc else "beside this repository"} at '
                f'{", ".join(near[:2])} -> R19 (a sibling\'s file){more}')
        else:
            say(f'  {f}:{n} `{t}`: not in the tree -> R19{more}')
    if len(out) == n0:
        say('  none')
    say(f'  ({resolved} paths and section citations resolve)')
    if skip:
        say(f'  citations into a skipped directory: {into_skipped}, not checked')

    # The lens
    if lens:
        say('')
        say(f'the {lens}-close lens: lines the phrases a release leaves behind are on (R29; the workers judge each)')
        n0 = len(out)
        for f in scope_docs:
            for i, line in enumerate(read(os.path.join(d, f)).split('\n'), 1):
                low = line.lower()
                hits = [p for p in LENS if p in low]
                if VERSION.search(line):
                    hits.append('a version')
                if COUNT.search(low):
                    hits.append('a count')
                if hits:
                    s = line.strip()
                    say(f'  {f}:{i} [{", ".join(hits)}] {s[:110]}{"..." if len(s) > 110 else ""}')
        if len(out) == n0:
            say('  none')
    print('\n'.join(out))


def split_check(doc):
    """The setup skill's split_doc.py --check on a split doc: the index's stale findings, [] when current."""
    sd = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..',
                                       'docs-architecture-setup', 'split_doc.py'))
    if not os.path.isfile(sd):
        return [f'split_doc.py not found beside the setup skill ({sd}): run its --check by hand']
    r = subprocess.run([sys.executable, sd, doc, '--check'], capture_output=True, text=True,
                       encoding='utf-8', errors='replace')
    if r.returncode == 0:
        return []
    found = [l.strip() for l in r.stdout.split('\n')[1:] if l.strip()]
    return found or [f'split_doc.py --check: {(r.stderr or r.stdout).strip()[:200]}']


def chain_lines(d, glob_, memory, root_):
    cb = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chain_budget.py')
    if not os.path.isfile(cb):
        return [f'  the chain: chain_budget.py not found beside this script ({cb})']
    cmd = [sys.executable, cb, d]
    for flag, val in (('--global', glob_), ('--memory', memory), ('--root', root_)):
        if val:
            cmd += [flag, val]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    rows, keep = [], []
    for l in r.stdout.split('\n'):
        m = re.match(r'\s*([\d.]+)\s+(\d+)\s+(\d+)\s+(\S.*)$', l)
        if m and 'total' not in l:
            rows.append((int(m.group(3)), m.group(1), m.group(2), m.group(4).strip()))
        elif 'total:' in l or "this project's part" in l or 'files over their own line' in l:
            keep.append(l.split())
    if not keep:
        return ['  the chain: chain_budget.py printed nothing' + (f' ({r.stderr.strip()})' if r.stderr.strip() else '')]
    first = keep[0]
    head = (f'total {first[0]} KB, {first[1]} tokens: ' + ' '.join(first[3:]) if len(first) > 3 and first[2] == 'total:'
            else ' '.join(first))
    lines = ['  the chain (chain_budget.py) -> R30 (the row goes in the coverage note): ' + head]
    lines += ['    ' + ' '.join(k) for k in keep[1:]]
    for tok, k, ln, rest in sorted(rows, reverse=True)[:3]:
        lines.append(f'    largest: {rest} ({k} KB, {ln} lines, {tok} tokens)')
    return lines


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8', errors='replace', newline='\n')
    main(sys.argv)
