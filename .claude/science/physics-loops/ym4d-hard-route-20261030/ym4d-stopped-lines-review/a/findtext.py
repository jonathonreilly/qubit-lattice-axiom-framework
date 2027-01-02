import sys,os
root=sys.argv[1]; pats=[p.lower() for p in sys.argv[2:]]
for d,_,fs in os.walk(root):
    for f in fs:
        if not f.endswith(('.md','.txt')): continue
        p=os.path.join(d,f)
        try: t=open(p,encoding='utf-8',errors='replace').read()
        except Exception: continue
        lo=t.lower()
        for q in pats:
            i=lo.find(q); n=0
            while i>=0 and n<4:
                ln=t.count('\n',0,i)+1
                print(f"{p.replace(root,'')}:{ln}: [{q}] {t[max(0,i-90):i+150]!r}")
                n+=1; i=lo.find(q,i+1)
