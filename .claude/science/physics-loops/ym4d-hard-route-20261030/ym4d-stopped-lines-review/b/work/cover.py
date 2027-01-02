import re,json,glob
R=json.load(open('work/rows.json'))
keys=set()
it=R.keys() if isinstance(R,dict) else [str(e.get('n') or e.get('row')) for e in R]
for k in it:
    m=re.match(r'\d+',str(k)); 
    if m: keys.add(int(m.group()))
cov={}
for f in sorted(glob.glob('work/tab?.md')):
    for i,l in enumerate(open(f,encoding='utf-8')):
        if not l.startswith('|') or l.startswith('|---') or l.startswith('| Rows'): continue
        c=l.split('|')[1]
        for a,b in re.findall(r'(\d{4})[a-z]?(?:\s*(?:–|-|to)\s*(\d{4}))?',c):
            a=int(a); b=int(b) if b else a
            for r in range(a,b+1): cov.setdefault(r,[]).append((f,i+1))
rng=[r for r in range(1924,2441) if r in keys]
miss=[r for r in rng if r not in cov]
absent=[r for r in range(1924,2441) if r not in keys]
print('rows in log:',len(rng),'missing from table:',miss,'\nnumbers with no log row:',absent)
multi=[(r,v) for r,v in cov.items() if len(v)>1 and 1924<=r<=2440]
print('in more than one table row:',len(multi)); print([r for r,_ in sorted(multi)][:80])
