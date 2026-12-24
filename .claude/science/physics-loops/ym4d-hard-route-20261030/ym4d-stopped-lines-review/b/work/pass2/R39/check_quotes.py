import re,os,sys,glob
root=sys.argv[1]
rep=open(os.path.join(root,'work/pass2/R39.md'),encoding='utf-8').read()
names=set(re.findall(r'[A-Za-z0-9_./-]+\.(?:md|txt)',rep))
# index the record by basename
idx={}
for base in ('record','_astra-thread','_releases'):
    for dp,dn,fn in os.walk(os.path.join(root,base)):
        for f in fn:
            if f.endswith(('.md','.txt')): idx.setdefault(f,[]).append(os.path.join(dp,f))
files=set()
for n in names:
    p=os.path.join(root,n)
    if os.path.isfile(p): files.add(p); continue
    c=[q for q in idx.get(os.path.basename(n),[]) if q.endswith(n)]
    if not c: c=idx.get(os.path.basename(n),[])
    files.update(c[:3])
    if not c: print('NO FILE for',n)
files.add(os.path.join(root,'record/FINISH.md')); files.add(os.path.join(root,'review.md'))
def norm(t):
    t=t.replace('\u2019',"'").replace('\u201c','"').replace('\u201d','"')
    return re.sub(r'\s+',' ',t)
corp={}
for f in files:
    try: corp[f]=norm(open(f,encoding='utf-8',errors='replace').read())
    except Exception as e: print('ERR',f,e)

blocks=[];cur=[];start=1
for k,l in enumerate(rep.split('\n'),1):
    if (not l.strip()) or re.match(r'\s*(\d+\.|-|\||#|\*\*|\*)\s*',l):
        if cur: blocks.append((start,'\n'.join(cur)))
        cur=[l];start=k
    else:
        cur.append(l)
if cur: blocks.append((start,'\n'.join(cur)))
n=miss=0
for st,b in blocks:
    if b.count('"')%2: print(f'R39 L{st}: ODD number of quotes: {b[:80]!r}')
    for m in re.finditer(r'"([^"]{6,}?)"',b,flags=re.S):
        q=norm(m.group(1))
        ln=st+b.count('\n',0,m.start())
        ctx=b[max(0,m.start()-60):m.start()]
        for p in [x.strip() for x in re.split(r'\s*\.\.\.\s*',q) if len(x.strip())>=6]:
            n+=1
            p2=p.rstrip('.,;:')
            hits=[os.path.basename(f) for f,c in corp.items() if p2 in c]
            if not hits:
                miss+=1; print(f'R39 L{ln}: NOT FOUND: {p[:200]}')
print('checked',n,'missing',miss,'files',len(corp))
