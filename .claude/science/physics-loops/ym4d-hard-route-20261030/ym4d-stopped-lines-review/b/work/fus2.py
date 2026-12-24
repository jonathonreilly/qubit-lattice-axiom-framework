import json,re,sys,os
a,b=int(sys.argv[1]),int(sys.argv[2]); cap=int(sys.argv[3])
R=json.load(open('work/rows.json'))
it=R.items() if isinstance(R,dict) else [(e.get('n') or e.get('row'),e) for e in R]
for k,v in it:
    m=re.match(r'\d+',str(k))
    if not m or not a<=int(m.group())<=b: continue
    t=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)
    n=re.search(r'`([^`]+)`',t); n=n.group(1) if n else ''
    p=f'record/library/{n}.md'
    src=''
    if os.path.exists(p):
        s=open(p,encoding='utf-8',errors='replace').read()
        i=s.rfind('RESULT:'); src=s[i:] if i>=0 else s[-3000:]
    else: src=t
    hits=[x.start() for x in re.finditer(r'(?i)first (remaining |missing |open |unpaid |still )?(unproved|unpaid|missing|open)|remains? open|next (estimate|step)|is open|stays open',src)]
    out=src[hits[0]:hits[0]+cap] if hits else '(none) '+src[-cap:]
    print(k,n,'::',out.replace('\n',' '),'\n')
