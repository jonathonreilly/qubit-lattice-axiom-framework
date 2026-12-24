import json,re,collections
R=json.load(open('work/rows.json'))
it=R.items() if isinstance(R,dict) else [(e.get('n') or e.get('row'),e) for e in R]
names=collections.defaultdict(list)
for k,v in it:
    m=re.match(r'\d+',str(k))
    if not m: continue
    n=int(m.group())
    if n<1924: continue
    t=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
    for x in re.finditer(r'((?:[A-Za-z0-9\-]+/)?brief[-A-Za-z0-9_.]*\.txt|briefs? \d[^.;|]{0,40})',t):
        names[x.group(1)].append((n,t[max(0,x.start()-60):x.end()+130].replace('\n',' ')))
for k,v in sorted(names.items(),key=lambda kv:kv[1][0][0]):
    print(k,'| rows',sorted(set(a for a,_ in v)))
