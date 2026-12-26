# every double-quoted passage of the report, paragraph by paragraph; reports those found in no cited file
import re,io,os
rep=io.open('work/pass2/R38.md',encoding='utf-8').read()
def norm(t): return re.sub(r'[\s`$*\\{}]+',' ',t).replace('–','-').strip()
names=set(re.findall(r'`([A-Za-z0-9_./-]+\.(?:md|txt|item))`',rep))
idx={}
for d,ds,fs in os.walk('record'):
    for f in fs:
        if not f.startswith('._'): idx.setdefault(f,[]).append(os.path.join(d,f))
files={'record/FINISH.md':0,'review.md':0}
for h in re.findall(r'^## Row \d+: (\S+\.md)',rep,re.M): files['record/library/'+h]=0
for n in names:
    b=os.path.basename(n)
    for p in idx.get(b,[])[:6]: files[p]=0
for p in list(files): files[p]=norm(io.open(p,encoding='utf-8',errors='replace').read())
blocks=re.split(r'\n(?=\s*(?:- |\d+\. |#|$))',rep)
tot=miss=odd=0
for b in blocks:
    c=b.count('"')
    if c%2:
        odd+=1; print('ODD',repr(b[:100]))
    for q in b.split('"')[1::2]:
        if len(q)<6: continue
        tot+=1
        parts=[norm(x).strip(' .,;:') for x in q.split('...')]
        hit=[p for p,t in files.items() if all(x in t for x in parts if x)]
        if not hit:
            miss+=1; print('MISSING',rep[:rep.find(q)].count('\n')+1,repr(q[:150]))
print('quotes',tot,'missing',miss,'odd blocks',odd)
