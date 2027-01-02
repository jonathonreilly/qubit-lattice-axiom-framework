import json,re,sys,os
R=json.load(open('work/rows.json'))
it=R.items() if isinstance(R,dict) else [(e.get('n') or e.get('row'),e) for e in R]
want=set(sys.argv[1:])
for k,v in it:
    if str(k) in want:
        t=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
        n=re.search(r'`([^`]+)`',t).group(1)
        p=f'record/library/{n}.md'
        L=sum(1 for _ in open(p,encoding='utf-8')) if os.path.exists(p) else 0
        print(k,n,L,'lines', os.path.getsize(p) if L else '')
