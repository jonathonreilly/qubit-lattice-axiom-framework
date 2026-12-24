# usage: rgrep.py lo hi regex [ctx]
import sys,re
F="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/FINISH.md"
lo,hi=int(sys.argv[1]),int(sys.argv[2]); rx=re.compile(sys.argv[3],re.I); ctx=int(sys.argv[4]) if len(sys.argv)>4 else 200
for i,l in enumerate(open(F,encoding='utf-8',errors='replace').read().split('\n'),1):
    m=re.match(r'\|\s*([0-9]+)([A-Za-z0-9]*)\s*\|',l)
    if not m: continue
    n=int(m.group(1))
    if n<lo or n>hi: continue
    hits=list(rx.finditer(l))
    if hits:
        print(f'### row {m.group(1)}{m.group(2)} line {i} hits {len(hits)}')
        last=-10**9
        for h in hits[:6]:
            if h.start()<last: continue
            s=max(0,h.start()-ctx); e=min(len(l),h.end()+ctx)
            print('   ...'+l[s:e]+'...')
            last=e
