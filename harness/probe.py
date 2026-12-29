"""What check_scope.py and check_survey.py share: trees built in scratch, and a run of a script with a log of
what it touched.

The log is written by a sitecustomize.py that a run puts on PYTHONPATH: an audit hook, in the script and in
the Python processes it starts, that records every directory listed, every file opened and every command
started. What another program does (git) is not in it: replay its command inside denied().
"""
import contextlib
import getpass
import json
import os
import shutil
import subprocess
import sys

HOOK = '''import json, os, sys
_log = os.environ.get('PROBE_LOG')
if _log:
    _fd = os.open(_log, os.O_WRONLY | os.O_CREAT | os.O_APPEND | getattr(os, 'O_BINARY', 0))
    def _hook(event, args):
        if event in ('os.scandir', 'os.listdir', 'open') and args and isinstance(args[0], str):
            os.write(_fd, f'{event}\\t{os.path.abspath(args[0])}\\n'.encode('utf-8', 'replace'))
        elif event == 'subprocess.Popen':
            os.write(_fd, ('run\\t' + json.dumps([args[1], args[2]]) + '\\n').encode('utf-8', 'replace'))
    sys.addaudithook(_hook)
'''


def rd(p):
    return open(p, encoding='utf-8', newline='').read()


class Probe:
    def __init__(self, root):
        self.root, self.log, self.hook = root, os.path.join(root, 'touched.log'), os.path.join(root, 'probe')
        self.commands = []  # (command, cwd) of each process the last run started
        os.makedirs(self.hook, exist_ok=True)
        with open(os.path.join(self.hook, 'sitecustomize.py'), 'w', encoding='utf-8', newline='') as f:
            f.write(HOOK)

    def fresh(self, name):
        d = os.path.join(self.root, name)
        if os.path.exists(d):
            shutil.rmtree(d, onexc=self._writable)
        return d

    @staticmethod
    def _writable(func, path, _):
        os.chmod(path, 0o700)  # git writes its objects read-only
        func(path)

    def tree(self, name, files):
        """A directory of the root holding files, a dict of relative path to text."""
        d = self.fresh(name)
        for p, text in files.items():
            q = os.path.join(d, *p.split('/'))
            os.makedirs(os.path.dirname(q), exist_ok=True)
            with open(q, 'w', encoding='utf-8', newline='') as f:
                f.write(text)
        return d

    def run(self, script, cwd, *args):
        """The script in cwd: exit code, report, error text, and the (event, path) pairs of what it touched."""
        if os.path.exists(self.log):
            os.remove(self.log)
        env = dict(os.environ, PYTHONPATH=self.hook, PROBE_LOG=self.log)
        r = subprocess.run([sys.executable, script, *args], capture_output=True, cwd=cwd, env=env,
                           encoding='utf-8', errors='replace')
        rows = [l.split('\t', 1) for l in rd(self.log).split('\n') if l]
        self.commands = [tuple(json.loads(x)) for e, x in rows if e == 'run']
        return r.returncode, r.stdout, r.stderr, [(e, x) for e, x in rows if e != 'run']


def under(touched, *dirs):
    """The entries of touched at or beneath one of dirs."""
    roots = [os.path.normcase(os.path.abspath(x)) for x in dirs]
    return [f'{e} {p}' for e, p in touched
            if any(os.path.normcase(p) == r or os.path.normcase(p).startswith(r + os.sep) for r in roots)]


def link(target, at):
    if os.name == 'nt':
        import _winapi
        _winapi.CreateJunction(target, at)
    else:
        os.symlink(target, at, target_is_directory=True)


@contextlib.contextmanager
def denied(path):
    """Listing path, or reading a file beneath it, fails inside this block."""
    def icacls(*a):
        subprocess.run(['icacls', path, *a], capture_output=True, check=True)
    if os.name == 'nt':
        icacls('/deny', f'{getpass.getuser()}:(OI)(CI)(RD)')
    else:
        os.chmod(path, 0)
    try:
        yield
    finally:
        if os.name == 'nt':
            icacls('/remove:d', getpass.getuser())
        else:
            os.chmod(path, 0o755)
