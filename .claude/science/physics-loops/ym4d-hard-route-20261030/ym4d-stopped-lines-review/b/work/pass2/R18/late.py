# late.py REGEX [-w W] [-m MAX] [-p PERFILE] [-r MINROW] : search only FINISH rows > MINROW (default 2026) and the notes that only those rows name as output, plus the big run files
import re,io,sys,os
root="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record"
a=sys.argv[1:]; rx=re.compile(a.pop(0)); W=140;M=40;P=3;R=2026
while a:
    t=a.pop(0)
    if t=="-w": W=int(a.pop(0))
    elif t=="-m": M=int(a.pop(0))
    elif t=="-p": P=int(a.pop(0))
    elif t=="-r": R=int(a.pop(0))
L=io.open(root+'/FINISH.md',encoding='utf-8',errors='replace').read().split('\n')
first={}
lines=[]
for i,s in enumerate(L,1):
    m=re.match(r'\|\s*(\d+)\s*\|\s*`?([^`|]*)',s)
    if not m: continue
    r=int(m.group(1)); nm=m.group(2).strip()
    lines.append((r,i,s))
    first.setdefault(nm,r)
late=set()
for r,i,s in lines:
    nm=re.match(r'\|\s*\d+\s*\|\s*`?([^`|]*)',s).group(1).strip()
    if r>R and first[nm]>R:
        for ext in ('.md',):
            p='library/'+nm+ext
            if os.path.isfile(root+'/'+p): late.add(p)
        for q in re.findall(r'[Oo]utput:? `?(?:record/)?(library/[A-Za-z0-9_\-\.\/]+\.md)',s):
            if os.path.isfile(root+'/'+q): late.add(q)
n=tot=0
def show(tag,s,m):
    global n
    b=max(0,m.start()-W); e=min(len(s),m.end()+W)
    print(tag+": …"+s[b:e].replace('\n',' ')+"…"); n+=1
for r,i,s in lines:
    if r<=R: continue
    c=0
    for m in rx.finditer(s):
        tot+=1
        if n<M and c<P: show('F:L%d row %d'%(i,r),s,m)
        c+=1
big=["ym4d-fresh-attack-astra63/build.md","ym4d-method-transfer-astra63/transfer.md","ym4d-method-transfer-1214-astra63/transfer.md","ym4d-fresh-attack-b-astra63/build.md","ym4d-two-slab-astra63/solution.md","ym4d-two-slab-b-astra63/solution.md","ym4d-cube-attack-astra63/solution.md","ym4d-link-cov-astra63/solution.md"]
extra=[]
for d in ("committee-Y",):
    for x,ds,fs in os.walk(root+'/'+d):
        for f in sorted(fs):
            if f.endswith('.md'): extra.append(os.path.relpath(os.path.join(x,f),root))
for d in sorted(os.listdir(root)):
    if d.startswith('ym4d-plan-') and os.path.isdir(root+'/'+d):
        for f in sorted(os.listdir(root+'/'+d)):
            if f.endswith('.md'): extra.append(d+'/'+f)
files=sorted(late)+big+extra
nf=0
for q in files:
    p=root+'/'+q
    if not os.path.isfile(p): continue
    T=io.open(p,encoding='utf-8',errors='replace').read().split('\n'); c=0
    for i,s in enumerate(T,1):
        m=rx.search(s)
        if m:
            tot+=1; c+=1
            if n<M and c<=P: show(q+':'+str(i),s,m)
    if c: nf+=1
print('== late notes %d, extra %d; matches %d in %d files; shown %d'%(len(late),len(extra)+len(big),tot,nf,n))
