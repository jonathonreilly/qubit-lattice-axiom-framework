import json,re,sys
idx=json.load(open('(SSD)/Mac Storage/Work/Codex/ym4d/review-b/work/rows.json'))
a,b=int(sys.argv[1]),int(sys.argv[2])
cap=int(sys.argv[3]) if len(sys.argv)>3 else 900
pre=int(sys.argv[4]) if len(sys.argv)>4 else 160
for n in range(a,b+1):
    l=idx.get(str(n))
    if not l: print(n,'MISSING'); continue
    parts=[p.strip() for p in l.split(' | ')]
    body=l
    # find result portion
    ms=[m.start() for m in re.finditer(r'(RESULT|VERDICT|Verdict|Ended|\bLead|STOPPED|Stopped|PARKED|NOT RUN|HELD|CANCELLED)',body)]
    name=re.findall(r'`([^`]+)`',body[:200])
    nm=name[0] if name else ''
    # portion from first Ended/RESULT
    st=None
    for kw in ['RESULT','VERDICT','Verdict','Ended','ended']:
        i=body.rfind(kw) if kw in('x',) else body.find(kw)
        if i>=0 and (st is None or kw in('RESULT','VERDICT')):
            st=i; break
    q=re.sub(r'\s+',' ',body[:pre+60])
    res=body[st:st+cap] if st is not None else body[pre+60:pre+60+cap]
    print(f'#{n} [{nm}] len={len(l)}\n   Q: {q[len(str(n))*2:]}\n   R: {res}\n')
