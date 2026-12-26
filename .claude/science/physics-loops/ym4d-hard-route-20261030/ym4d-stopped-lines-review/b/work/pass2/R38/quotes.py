# Checks that every double-quoted passage in the Table check occurs in the record or in review.md (whitespace and line breaks ignored).
import re,glob
rep=open('work/pass2/R38.md',encoding='utf-8').read()
part=rep[rep.index('## Table check'):rep.index('## Not read')]
quotes=[q for q in re.findall(r'"([^"]{12,})"',part)]
def norm(t): return re.sub(r'[\s`$*\\]+',' ',t).strip()
names=set(re.findall(r'`([A-Za-z0-9_./-]+\.md)`',rep))|{'record/FINISH.md','review.md'}
files={}
for n in names:
    c=[n] if '/' in n else ['record/library/'+n]
    if n in('review.md',): c=['review.md']
    if n.startswith('carbon2/'): c=['record/ym4d-exercise-1208/committee-snapshot/'+n]
    for f in c:
        try: files[f]=norm(open(f,encoding='utf-8',errors='replace').read())
        except Exception as e: print('no file',f)
for q in quotes:
    parts=[norm(x).strip(' .,;') for x in q.split('...')]
    hit=[f for f,t in files.items() if all(x in t for x in parts if x)]
    print('OK ' if hit else 'MISSING', repr(q[:90]), [h.split('/')[-1] for h in hit][:3])
