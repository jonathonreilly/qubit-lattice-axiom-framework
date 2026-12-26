import re,sys,glob,os
ctx=int(sys.argv[1]); pats=[re.compile(p,re.I) for p in sys.argv[2:]]
files=["record/FINISH.md"]+sorted(glob.glob("record/library/**/*.md",recursive=True))
n=0
for f in files:
    try: L=open(f,encoding="utf8",errors="replace").read().split("\n")
    except Exception: continue
    for i,l in enumerate(L,1):
        for p in pats:
            for m in p.finditer(l):
                n+=1
                if n<=60: print("%s:%d ...%s..."%(f[7:],i,l[max(0,m.start()-ctx):m.end()+ctx]))
print("hits",n)
