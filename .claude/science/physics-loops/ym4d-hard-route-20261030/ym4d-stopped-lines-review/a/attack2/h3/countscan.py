# count pattern hits per file
import os,re,sys
roots=sys.argv[1].split(','); pats=[(q,re.compile(q)) for q in sys.argv[2:]]
skipdirs=('work/attack2','work/refute','work/sweep')
for root in roots:
    files=[root] if os.path.isfile(root) else [os.path.join(d,f) for d,_,fs in os.walk(root) for f in fs]
    for p in sorted(files):
        if os.path.splitext(p)[1] in ('.gz','.npz','.zip','.png'): continue
        if os.path.getsize(p)>4e7: continue
        t=open(p,encoding='utf-8',errors='replace').read()
        r=[(q,len(c.findall(t))) for q,c in pats]
        r=[x for x in r if x[1]]
        if r: print(p,r)
