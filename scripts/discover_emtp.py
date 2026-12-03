"""Read-only discovery of likely EMTP installation files; standard library only."""
import argparse
import json
import os
import platform
from pathlib import Path
import shutil
import sys


def roots(extra):
    found = list(extra)
    for key in ('ProgramFiles', 'ProgramFiles(x86)', 'ProgramW6432', 'LOCALAPPDATA', 'APPDATA'):
        base = os.environ.get(key)
        if not base:
            continue
        try:
            found.extend(p for p in Path(base).iterdir() if p.is_dir() and 'emtp' in p.name.lower())
        except OSError:
            pass
    for exe in ('emtpopt.exe', 'emtpworks.exe'):
        p = shutil.which(exe)
        if p:
            found.append(Path(p).parent)
    return sorted({str(Path(p).expanduser().resolve()) for p in found})


def classify(p):
    n, s = p.name.lower(), p.suffix.lower()
    if n in ('emtpopt.exe', 'emtpworks.exe') or (s == '.exe' and 'emtp' in n):
        return 'executables'
    if s == '.dwj':
        return 'javascript_examples'
    if s in ('.py', '.pyi', '.pyd', '.whl'):
        return 'python_candidates'
    if s in ('.pdf', '.chm', '.html', '.htm', '.md', '.txt') and any(t in str(p).lower() for t in ('help', 'doc', 'script', 'api', 'example', 'readme')):
        return 'documentation'
    if s == '.net':
        return 'netlist_examples'
    if n == 'emtpstate.ini':
        return 'state_ini_paths_only'
    return None


def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument('--root', action='append', type=Path, default=[])
    a.add_argument('--out', type=Path, required=True)
    a.add_argument('--max-per-category', type=int, default=250)
    args = a.parse_args()
    if args.max_per_category < 1:
        a.error('--max-per-category must be positive')
    report = {'platform': platform.platform(), 'python': sys.executable, 'roots': roots(args.root), 'candidates': {}, 'counts': {}, 'errors': [], 'note': 'File inventory only; not API or license verification.'}
    def onerror(e):
        report['errors'].append(str(e))
    for root in report['roots']:
        if not Path(root).is_dir():
            report['errors'].append('Missing root: ' + root)
            continue
        for directory, dirs, files in os.walk(root, onerror=onerror, followlinks=False):
            dirs[:] = sorted(d for d in dirs if not Path(directory, d).is_symlink() and d.lower() not in ('.git', '__pycache__'))
            for name in sorted(files):
                p = Path(directory, name)
                k = classify(p)
                if k:
                    report['counts'][k] = report['counts'].get(k, 0) + 1
                    bucket = report['candidates'].setdefault(k, [])
                    if len(bucket) < args.max_per_category:
                        bucket.append(str(p))
    report['truncated_categories'] = [k for k, n in report['counts'].items() if n > args.max_per_category]
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open('x', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(f'Inventory written: {args.out}')
    if not report['roots']:
        print('No installation root found; supply --root with the actual Windows installation path.')

if __name__ == '__main__':
    main()
