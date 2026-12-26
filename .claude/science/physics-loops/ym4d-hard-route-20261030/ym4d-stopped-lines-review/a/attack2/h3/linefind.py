import sys,re
# usage: linefind.py file ctx pattern...
f=sys.argv[1]; ctx=int(sys.argv[2]); pats=[re.compile(p,re.I) for p in sys.argv[3:]]
with open(f,encoding='utf-8',errors='replace') as h:
    for n,l in enumerate(h,1):
        for p in pats:
            for m in p.finditer(l):
                a=max(0,m.start()-ctx); b=min(len(l),m.end()+ctx)
                print(f"{n}: ...{l[a:b].strip()}...")
