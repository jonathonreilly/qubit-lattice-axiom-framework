# usage: python3 -I near.py REGEX WIDTH FILE [LINES...]  prints text around regex matches with file:line (links stripped)
import sys,re
rx=re.compile(sys.argv[1],re.I); w=int(sys.argv[2]); f=sys.argv[3]; only=set(map(int,sys.argv[4:]))
for i,l in enumerate(open(f,encoding='utf-8',errors='replace').read().split('\n'),1):
    if only and i not in only: continue
    s=re.sub(r'\]\([^)]*\)',']',l); s=re.sub(r'<[A-Za-z0-9_./#-]+\.(md|py|txt)[^>]*>','',s)
    last=-1
    for m in rx.finditer(s):
        if m.start()<last: continue
        a=max(0,m.start()-w); b=min(len(s),m.end()+w); last=b
        print(f"{f.split('/')[-1]}:{i}: ..{s[a:b]}..")
