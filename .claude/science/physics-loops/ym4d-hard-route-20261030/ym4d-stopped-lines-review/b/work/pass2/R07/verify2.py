import re,io,os,glob
def norm(s):
    s=s.replace('**','').replace('*','').replace('$','')
    s=re.sub(r'\s+',' ',s)
    return s.strip()
t=io.open('work/pass2/R07.md',encoding='utf-8').read()
files=glob.glob('record/library/*.md')+glob.glob('record/library/prior/*.md')+glob.glob('record/ym4d-*/*.md')+glob.glob('record/ym4d-exercise-1208/committee-snapshot/*/*')+glob.glob('record/ym4d-exercise-1208/committee-snapshot/*.md')+glob.glob('record/committee-Y/*/*.md')+['record/FINISH.md','review.md']
corp=[]
for f in files:
    if os.path.isfile(f):
        try: corp.append((f,norm(io.open(f,encoding='utf-8',errors='replace').read())))
        except Exception as e: pass
qs=[]
for i,l in enumerate(t.split('\n'),1):
    for m in re.finditer(r'"([^"\n]{10,})"',l): qs.append((i,m.group(1)))
print(len(qs),'quotes',len(corp),'files')
miss=0
for i,q in qs:
    parts=[p.strip(' ;,') for p in re.split(r'\.\.\.',norm(q)) if len(p.strip())>5]
    ok=False
    for f,c in corp:
        if all(p in c for p in parts): ok=True;break
    if not ok:
        miss+=1; print('R07 L%d: %s'%(i,q[:200]))
print('missing',miss)
