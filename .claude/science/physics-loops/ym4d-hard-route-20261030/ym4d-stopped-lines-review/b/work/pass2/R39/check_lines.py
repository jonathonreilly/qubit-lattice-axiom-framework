import re,os,sys
root=sys.argv[1]
rep=open(os.path.join(root,'work/pass2/R39.md'),encoding='utf-8').read()
idx={}
for base in ('record','_astra-thread','_releases'):
    for dp,dn,fn in os.walk(os.path.join(root,base)):
        for f in fn:
            if f.endswith(('.md','.txt')): idx.setdefault(f,[]).append(os.path.join(dp,f))
def find(n):
    p=os.path.join(root,n)
    if os.path.isfile(p): return p
    c=[q for q in idx.get(os.path.basename(n),[]) if q.endswith('/'+n)] or idx.get(os.path.basename(n),[])
    return c[0] if c else None
def norm(t): return re.sub(r'\s+',' ',re.sub(r'\*\*|\*|`','',t.replace('\u2019',"'")))
cache={}
def load(f):
    if f not in cache:
        L=open(f,encoding='utf-8',errors='replace').read().split('\n')
        text='';starts=[]
        for l in L:
            starts.append(len(text)); text+=norm(l).strip()+' '
        cache[f]=(text,starts)
    return cache[f]
def linesof(f,q):
    t,st=load(f); out=[]; i=t.find(q)
    import bisect
    while i>=0 and len(out)<6:
        out.append(bisect.bisect_right(st,i)); i=t.find(q,i+1)
    return out
cur=None; blocks=[];b=[];start=1
sect=None
for k,l in enumerate(rep.split('\n'),1):
    m=re.match(r'## Row \d+, `([^`]+)`',l)
    if m: cur=find(m.group(1))
    if l.startswith('# '): cur=None
    if (not l.strip()) or re.match(r'\s*(\d+\.|-|\||#|\*\*|\*)\s*',l):
        if b: blocks.append((start,own,'\n'.join(b)))
        b=[l];start=k;own=cur
    else: b.append(l)
if b: blocks.append((start,own,'\n'.join(b)))
tot=bad=0
for st,own,bl in blocks:
    for m in re.finditer(r'"([^"]{14,}?)"',bl,flags=re.S):
        q=norm(m.group(1))
        part=[x.strip().rstrip('.,;:') for x in re.split(r'\s*\.\.\.\s*',q) if len(x.strip())>=14]
        if not part: continue
        pre=bl[:m.start()]; post=bl[m.end():m.end()+60]
        files=[find(x) for x in re.findall(r'`?((?:[A-Za-z0-9_.-]+/)*[A-Za-z0-9_.-]+\.md)',pre)]
        cand=[f for f in ([own] if own else [])+files+[os.path.join(root,'record/FINISH.md'),os.path.join(root,'review.md')] if f]
        found=[(os.path.basename(f),linesof(f,part[0])) for f in dict.fromkeys(cand)]
        found=[(f,l) for f,l in found if l]
        nums=re.findall(r'(?:L|:)(\d+)(?:-(\d+))?',pre[-170:])+re.findall(r'(?:L|:)(\d+)(?:-(\d+))?',post)
        rng=[(int(a),int(b2) if b2 else int(a)) for a,b2 in nums]
        ok=any(any(a-1<=x<=b2+1 for a,b2 in rng) for f,l in found for x in l)
        tot+=1
        if not ok:
            bad+=1
            print('R39 L%d: %r\n    cited %s  actual %s'%(st+bl.count(chr(10),0,m.start()),part[0][:90],rng[-4:],found[:3]))
print('quotes',tot,'to look at',bad)
