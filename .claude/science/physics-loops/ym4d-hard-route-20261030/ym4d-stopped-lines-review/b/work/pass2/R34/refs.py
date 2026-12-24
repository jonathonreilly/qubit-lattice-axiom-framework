import re,os
t=open('work/pass2/R34.md',encoding='utf-8').read()
seen=set()
for m in re.finditer(r'`((?:library/|record/|ym4d-)?[A-Za-z0-9_./-]+\.(?:md|py|tex))(?::(\d+)(?:-(\d+))?)?`(?:((?:,? ?(?:and )?`:\d+`)+)|((?:,? L\d+(?:[-–]\d+)?)+))?',t):
    f=m.group(1); ls=[]
    if m.group(2): ls.append((int(m.group(2)),int(m.group(3) or m.group(2))))
    for x in re.findall(r'`:(\d+)`',m.group(4) or ''): ls.append((int(x),int(x)))
    for a,b in re.findall(r'L(\d+)(?:[-–](\d+))?',m.group(5) or ''): ls.append((int(a),int(b or a)))
    cands=[f,'record/'+f,'record/library/'+f]
    p=next((c for c in cands if os.path.exists(c)),None)
    if (f,tuple(ls)) in seen: continue
    seen.add((f,tuple(ls)))
    if not p: print('MISSING',f); continue
    L=open(p,encoding='utf-8',errors='replace').read().split('\n')
    for a,b in ls:
        if b>len(L): print('BEYOND',f,a,b,len(L)); continue
        print(f'{f}:{a}-{b} | {L[a-1][:110]}')
