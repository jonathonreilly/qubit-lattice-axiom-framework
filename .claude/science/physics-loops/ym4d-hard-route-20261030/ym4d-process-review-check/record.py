"""Offline FINISH inventory. Python 3, no imports from the target."""
from pathlib import Path
import re, hashlib, sys, collections, subprocess
H = Path('~')
ROOT = H/'ym4d-lead'
L = ROOT/'clone/.claude/science/physics-loops/ym4d-hard-route-20261030'
C = ROOT/'committee'
M = H/'.claude/projects/-Users-jonreilly-Projects-Physics/memory'
R = ROOT/'process-review/process-review-2026-12-12-fable.md'
rev = 'df68501ccfa770bd8c3676e9b3cbedc0698debd4'
def base(name):
    return subprocess.check_output(['git','show',rev+':./'+name],cwd=L)
def digest(data):
    return hashlib.sha256(data).hexdigest()
def read(data):
    rows = []
    for line,t in enumerate(data.decode().split('\n'),1):
        m = re.match(r'^\| (\d+) \| ([^|]*)\|', t)
        if m:
            n=int(m[1])
            rows.append((n,line,m[2].strip().strip(chr(96)),t))
    return rows
F = base('FINISH.md')
rows = read(F)
def inventory(r):
    freq=collections.Counter(t[0] for t in r)
    print(len(r),len(freq),min(freq),max(freq),'duplicate ids',[(k,v) for k,v in freq.items() if v>1])
    print("missing:", sorted(set(range(min(freq),max(freq)+1))-set(freq))[:120])
    assert len(r)==len([t for t in F.decode().split('\n') if re.match(r'^\|\s*\d+\s*\|',t)])
if __name__=='__main__':
    if len(sys.argv)==1:
        for name in ['FINISH.md','GOAL.md','library/cmtev-contract-r8.md','library/cmtev-skeleton-r1.md','library/test-registry.md']:
            b=base(name)
            print(name,len(b),digest(b),'matches file',b==(L/name).read_bytes())
        inventory(rows)
        for low,high in [(2196,2450),(2358,2450),(2410,2450)]:
            r=[t for t in rows if low<=t[0]<=high]
            print(low,high,len(r),'name contains check', sum('check' in t[2] for t in r))
    else:
        for arg in sys.argv[1:]:
            a,_,b=arg.partition('-')
            for n,i,key,t in rows:
                if int(a)<=n<=int(b or a): print(i,t)
