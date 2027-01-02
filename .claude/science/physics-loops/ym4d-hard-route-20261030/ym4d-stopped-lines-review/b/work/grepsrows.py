import json,re,sys
R=json.load(open('work/rows.json'))
a,b=int(sys.argv[1]),int(sys.argv[2]); pat=re.compile(sys.argv[3],re.I); w=int(sys.argv[4]) if len(sys.argv)>4 else 160
it=R.items() if isinstance(R,dict) else [(e.get('n') or e.get('row'),e) for e in R]
for k,v in it:
    m=re.match(r'\d+',str(k)); 
    if not m or not a<=int(m.group())<=b: continue
    t=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
    for x in list(pat.finditer(t))[:4]:
        print(k,'|',t[max(0,x.start()-w):x.end()+w].replace('\n',' '))
