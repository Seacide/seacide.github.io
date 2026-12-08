#!/usr/bin/env python3
"""Basic repository checks; reports paths, never credential values."""
import re, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent if Path(__file__).parent.name=='tools' else Path.cwd()
PATTERNS=[rb'github_pat_[A-Za-z0-9_]{20,}',rb'gh[pousr]_[A-Za-z0-9]{20,}',rb'-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----',rb'AKIA[0-9A-Z]{16}',rb'sk-(?:proj-)?[A-Za-z0-9_-]{20,}']
DENY={'.html','.htm','.xhtml','.svg','.js','.mjs','.cjs','.wasm','.php','.asp','.aspx','.exe','.msi','.bat','.cmd','.ps1','.sh','.jar','.hta','.xml'}
def main():
    try: names=subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0')
    except Exception: sys.exit('Run inside a Git checkout (not a downloaded ZIP), or run this in GitHub Actions.')
    failures=[]
    for n in filter(None,names):
        p=ROOT/n; low=p.name.lower()
        if not p.is_file(): continue
        if (low=='.env' or (low.startswith('.env.') and low!='.env.example') or low.startswith(('id_rsa','id_ed25519','owner-local')) or p.suffix.lower() in {'.pem','.key','.p12','.pfx'} or low in {'credentials.json','secrets.json'}): failures.append((n,'sensitive filename'))
        if n.startswith(('assets/','projects/')) and p.suffix.lower() in DENY: failures.append((n,'active web/executable file; package as a reviewed archive'))
        if p.stat().st_size<=25*1024*1024:
            if any(re.search(pattern,p.read_bytes()) for pattern in PATTERNS): failures.append((n,'possible credential'))
    for n in ('index.html','contact.html','owner.html'):
        p=ROOT/n
        if not p.exists() or 'Content-Security-Policy' not in p.read_text(encoding='utf-8'): failures.append((n,'missing CSP'))
    for n,why in failures: print(f'FAIL: {n}: {why}')
    print(f'{len(failures)} finding(s). Basic checks only: no Git history, archive contents, dependency or runtime scan.')
    return int(bool(failures))
if __name__=='__main__': sys.exit(main())
