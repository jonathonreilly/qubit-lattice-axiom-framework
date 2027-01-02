import os,re,sys
ctx=int(sys.argv[1]); pats=[re.compile(p,re.I) for p in sys.argv[2:]]
root='record/library'
for f in sorted(os.listdir(root)):
    if not re.match(r'(plan-|next-plan|check-november|check-astra-thread|opus56|prior)',f): continue
    p=os.path.join(root,f)
    ps=[p] if os.path.isfile(p) else [os.path.join(d,x) for d,_,xs in os.walk(p) for x in xs]
    for q in ps:
        t=open(q,encoding='utf-8',errors='replace').read()
        for n,l in enumerate(t.split('\n'),1):
            for c in pats:
                for m in list(c.finditer(l))[:2]:
                    a=max(0,m.start()-ctx); b=min(len(l),m.end()+ctx)
                    print(f"{os.path.relpath(q,root)}:{n} [{c.pattern[:18]}] ...{l[a:b]}...")
