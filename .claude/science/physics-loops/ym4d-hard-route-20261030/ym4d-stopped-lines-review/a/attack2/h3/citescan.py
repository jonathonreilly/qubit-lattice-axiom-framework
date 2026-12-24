import os,re,sys
pat=re.compile(sys.argv[1]); skip=('stopped-lines','review-a','review-b','review-c','review-draft','refute-','sweep','cross.md')
roots=sys.argv[2:]
n=0
for root in roots:
    it=[(os.path.dirname(root),[],[os.path.basename(root)])] if os.path.isfile(root) else os.walk(root)
    for d,_,fs in it:
        for f in fs:
            if any(s in f for s in skip): continue
            if not f.endswith(('.md','.txt','.jsonl','.tex')): continue
            p=os.path.join(d,f)
            for i,l in enumerate(open(p,encoding='utf-8',errors='replace'),1):
                m=pat.search(l)
                if m:
                    n+=1
                    if n<=60: print(p+':'+str(i),'|',l[max(0,m.start()-130):m.end()+170].strip().replace('\n',' '))
print('hits',n)
