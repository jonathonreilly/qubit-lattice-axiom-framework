# excerpt search: ex.py REGEX [-w WIDTH] [-m MAXTOTAL] [-p MAXPERFILE] [-x EXCLUDE_REGEX_ON_PATH] paths...
import sys,re,os,io
root="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record"
a=sys.argv[1:]
rx=re.compile(a.pop(0)); W=140; M=60; P=4; X=None; paths=[]; ci=False
while a:
    t=a.pop(0)
    if t=="-w": W=int(a.pop(0))
    elif t=="-m": M=int(a.pop(0))
    elif t=="-p": P=int(a.pop(0))
    elif t=="-x": X=re.compile(a.pop(0))
    else: paths.append(t)
if not paths: paths=["library","FINISH.md"]
files=[]
for p in paths:
    q=os.path.join(root,p)
    if os.path.isfile(q): files.append(q)
    else:
        for d,ds,fs in os.walk(q):
            ds.sort()
            for f in sorted(fs):
                if f.endswith((".md",".txt",".item")) : files.append(os.path.join(d,f))
n=0; tot=0; nf=0
for q in files:
    r=os.path.relpath(q,root)
    if X and X.search(r): continue
    try:
        if os.path.getsize(q)>30000000: continue
        L=io.open(q,encoding="utf-8",errors="replace").read().split("\n")
    except Exception as e: continue
    c=0
    for i,s in enumerate(L,1):
        for m in rx.finditer(s):
            tot+=1; c+=1
            if c<=P and n<M:
                b=max(0,m.start()-W); e=min(len(s),m.end()+W)
                print(r+":"+str(i)+": …"+s[b:e]+"…"); n+=1
            break
    if c: nf+=1
print("== lines matched",tot,"in files",nf,"shown",n)
