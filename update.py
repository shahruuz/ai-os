#!/usr/bin/env python3
"""Local-only AI OS updater. Review a plan before applying; no network or logging of contents."""
import argparse, hashlib, json, os, re, stat, sys, tempfile, zipfile
from pathlib import Path
if sys.version_info < (3, 8): raise SystemExit('AI OS updater needs Python 3.8 or newer')

def digest(b): return hashlib.sha256(b).hexdigest()
def check(ok, message):
    if not ok: raise ValueError(message)
def linked(x):
    # Root-owned system links (macOS /var, /tmp, /etc) are trusted; any other symlink is refused.
    # Windows reports uid 0 for every file, so no symlink is trusted there.
    return x.is_symlink() and (os.name == 'nt' or x.lstat().st_uid != 0)
def read(p):
    check(not p.is_symlink() and not any(linked(x) for x in p.parents), 'Symlink path: '+str(p))
    if p.exists():
        check(p.is_file() and p.stat().st_nlink == 1, 'Not an ordinary file: '+str(p))
        return p.read_bytes()
    return None
def managed(body):
    b=body.strip('\n')+'\n'
    check('<!-- AIOS ' not in b, 'Nested managed block')
    return '<!-- AIOS '+digest(b.encode())+' -->\n'+b+'<!-- AIOS END -->\n'
PAT=re.compile(r'<!-- AIOS ([a-f0-9]{64}) -->\n(.*?)<!-- AIOS END -->\n',re.S)
def replace(old, body, skill=False, adopt=False):
    s=(old or b'').decode('utf-8'); matches=list(PAT.finditer(s)); block=managed(body)
    if matches:
        check(len(matches)==1 and s.count('<!-- AIOS ')==2, 'Multiple or damaged managed blocks')
        m=matches[0]; check(digest(m[2].encode())==m[1], 'Managed block edited locally; reconcile first')
        return (s[:m.start()]+block+s[m.end():]).encode()
    check('<!-- AIOS ' not in s, 'Damaged managed block')
    if skill:
        check(not s or adopt,'Existing unmarked skill; review migration with --adopt')
        return block.encode()
    return ((s.rstrip('\n')+'\n\n' if s and not adopt else '')+block).encode()
def render_skill(old, skill, profile, adopt):
    m=re.match(r'\A---\n.*?\n---\n',skill,re.S); check(m,'Missing skill front matter')
    head=m[0]; body=skill[m.end():].rstrip()+'\n'+profile
    if old and PAT.search(old.decode()):
        # Header is part of upstream skill metadata: refuse if local header differs, not silently overwrite.
        prior=re.match(r'\A---\n.*?\n---\n',old.decode(),re.S)
        check(prior and prior[0]==head,'Skill metadata changed; review and adopt manually')
        return head.encode()+replace(old[len(head.encode()):],body,skill=True,adopt=adopt)
    check(not old or adopt,'Existing unmarked skill; review migration with --adopt')
    return head.encode()+managed(body).encode()
def approved(zip_path, sha):
    b=zip_path.read_bytes(); check(re.fullmatch(r'[a-f0-9]{64}',sha) and digest(b)==sha,'Release digest mismatch')
    with zipfile.ZipFile(zip_path) as z:
        check(len(z.namelist())==len(set(z.namelist())), 'Duplicate ZIP entry')
        for n in ('CORE.md','skills/aios-checks/SKILL.md'):
            i=z.getinfo(n); check(i.file_size<65536,'Oversized instruction'); check(not stat.S_ISLNK(i.external_attr>>16),'Symlink in archive')
        return z.read('CORE.md').decode(),z.read('skills/aios-checks/SKILL.md').decode()
def outside_git(p):
    check(not any((x/'.git').exists() for x in [p,*p.parents]),'Generated plan and target files must be outside Git worktrees')
def plan(a):
    a.sha256=a.sha256.strip().lower()  # Windows Get-FileHash prints uppercase
    core,skill=approved(a.release,a.sha256); profile={'core':'','skill':''}
    if a.profile:
        raw=read(a.profile); check(raw is not None,'Profile not found: '+str(a.profile)); profile=json.loads(raw.decode()); check(set(profile)=={'core','skill'} and all(isinstance(v,str) for v in profile.values()),'Invalid profile')
    home=Path.home(); ch=a.claude_home or Path(os.environ.get('CLAUDE_CONFIG_DIR',home/'.claude')); co=a.codex_home or Path(os.environ.get('CODEX_HOME',home/'.codex')); ag=a.agents_home or home/'.agents'
    paths=[(ch/'CLAUDE.md',False),(co/'AGENTS.md',False),(ch/'skills/aios-checks/SKILL.md',True),(ag/'skills/aios-checks/SKILL.md',True)]
    dest=a.directory.absolute(); outside_git(dest); check(not dest.exists(),'Plan directory already exists'); check(len({p.absolute() for p,_ in paths})==4,'Duplicate destinations')
    entries=[]
    for p,is_skill in paths:
        p=p.absolute(); outside_git(p.parent); old=read(p)
        # Windows editors may save CRLF: work on LF text, then write CRLF if every line or the AI OS block used it.
        crlf=old is not None and b'\r\n' in old and (old.count(b'\n')==old.count(b'\r\n') or b'<!-- AIOS END -->\r\n' in old); text=old.replace(b'\r\n',b'\n') if crlf else old
        new=render_skill(text,skill,profile['skill'],a.adopt) if is_skill else replace(text,core.rstrip()+'\n'+profile['core'],adopt=a.adopt)
        if crlf: new=new.replace(b'\n',b'\r\n')
        entries.append({'path':str(p),'old':None if old is None else old.hex(),'new':new.hex()})
    dest.mkdir(mode=0o700,parents=True); data=json.dumps({'release_sha256':a.sha256,'files':entries},indent=2).encode(); (dest/'plan.json').write_bytes(data); os.chmod(dest/'plan.json',0o600)
    for i,e in enumerate(entries):
        for k in ('old','new'):
            if e[k] is not None:
                f=dest/f'{i}-{k}.md'; f.write_bytes(bytes.fromhex(e[k])); os.chmod(f,0o600)
    print('Plan SHA256:',digest(data)); print('Review numbered old/new files locally. Do not upload this directory.')
def write(p,b):
    read(p); p.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    if b is None: p.unlink(missing_ok=True); return
    mode=stat.S_IMODE(p.stat().st_mode) if p.exists() else 0o600
    fd,tmp=tempfile.mkstemp(dir=p.parent)
    try:
        with os.fdopen(fd,'wb') as f: f.write(b); f.flush(); os.fsync(f.fileno())
        os.chmod(tmp,mode)  # os.fchmod is missing on Windows before Python 3.13
        os.replace(tmp,p)
    finally:
        if os.path.exists(tmp): os.chmod(tmp,0o600); os.unlink(tmp)  # Windows cannot delete a read-only file
def apply(a):
    p=a.directory.absolute(); outside_git(p); data=read(p/'plan.json'); check(digest(data)==a.plan_sha,'Plan digest mismatch'); obj=json.loads(data); forward=a.action=='apply'; src,dst=('old','new') if forward else ('new','old'); entries=[]
    for e in obj['files']:
        f=Path(e['path']); outside_git(f.parent); before=None if e[src] is None else bytes.fromhex(e[src]); after=None if e[dst] is None else bytes.fromhex(e[dst]); check(read(f)==before,'Local changes or unexpected state: '+str(f)); entries.append((f,before,after))
    changed=[]
    try:
        for f,b,n in entries:
            check(read(f)==b,'Concurrent change: '+str(f)); write(f,n); changed.append((f,b,n)); check(read(f)==n,'Read-back failed: '+str(f))
        check(all(read(f)==n for f,b,n in entries),'Final read-back failed')
    except Exception:
        for f,b,n in reversed(changed):
            if read(f)==n: write(f,b)
        raise
    print(a.action+' verified: '+str(len(entries))+' files. Keep the private plan for rollback.')
def main():
    p=argparse.ArgumentParser(); s=p.add_subparsers(dest='action',required=True); q=s.add_parser('plan'); q.add_argument('release',type=Path); q.add_argument('--sha256',required=True); q.add_argument('--profile',type=Path); q.add_argument('--directory',type=Path,required=True); q.add_argument('--adopt',action='store_true',help='Replace legacy unmanaged instructions only after reviewing plan');
    for n in ('claude-home','codex-home','agents-home'): q.add_argument('--'+n,type=Path)
    for n in ('apply','rollback'):
        q=s.add_parser(n); q.add_argument('directory',type=Path); q.add_argument('--plan-sha',required=True)
    a=p.parse_args(); plan(a) if a.action=='plan' else apply(a)
if __name__=='__main__':
    try: main()
    except (ValueError,OSError,KeyError,zipfile.BadZipFile) as e: raise SystemExit(str(e))
