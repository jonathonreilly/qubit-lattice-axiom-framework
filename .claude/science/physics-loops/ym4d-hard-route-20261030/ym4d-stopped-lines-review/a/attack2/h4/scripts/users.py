# rows 2472-2590: which log lines, or notes of the same job, mention the matched / re-selected November family?
import re,os,glob
strong=re.compile(r're-?select(ed|ion)|Lemma[s]? (198|323|410|411|1072|1103)\b|matched (construction|family|run|witness|example|setting|release)|November (family|construction)',re.I)
lib={os.path.basename(p)[:-3]:p for p in glob.glob('record/library/*.md')}
out=[]
for i,l in enumerate(open('record/FINISH.md',encoding='utf-8',errors='replace'),1):
    m=re.match(r'\|\s*(\d+)\s*\|([^|]*)\|',l)
    if not m: continue
    r=int(m.group(1))
    if not 2472<=r<=2590: continue
    jobs=re.findall(r'`([^`]+)`',m.group(2))
    names=[]
    for j in jobs:
        j=j.strip()
        for k in lib:
            if k==j or k==j.rstrip('.md') or k.startswith(j): names.append(k)
    hit=[]
    n=len(strong.findall(l))
    if n: hit.append('log line:%d'%n)
    for k in sorted(set(names)):
        L=[a for a,t in enumerate(open(lib[k],encoding='utf-8',errors='replace'),1) if strong.search(t)]
        if L: hit.append('%s.md L%s'%(k,','.join(map(str,L[:4]))+(',..' if len(L)>4 else '')))
    if hit: out.append((r,jobs[:1],hit))
for x in out: print(x[0],x[1],'; '.join(x[2]))
print(len(out),'rows:',[x[0] for x in out])
