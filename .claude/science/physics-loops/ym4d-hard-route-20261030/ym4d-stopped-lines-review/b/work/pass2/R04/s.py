# usage: python3 -I s.py PATTERN [scope] [width] [max] [ci]
# scope: comma list of lib, big, log, plan, comm, all ; or path fragment "f:<substring>"
import sys, re, os
root="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record"
pat=sys.argv[1]; scope=sys.argv[2] if len(sys.argv)>2 else "all"
w=int(sys.argv[3]) if len(sys.argv)>3 else 150
mx=int(sys.argv[4]) if len(sys.argv)>4 else 60
flags=0 if (len(sys.argv)>5 and sys.argv[5]=="cs") else re.I
rx=re.compile(pat,flags)
big=["ym4d-fresh-attack-astra63/build.md","ym4d-method-transfer-astra63/transfer.md","ym4d-method-transfer-1214-astra63/transfer.md","ym4d-fresh-attack-b-astra63/build.md","ym4d-two-slab-astra63/solution.md","ym4d-two-slab-b-astra63/solution.md","ym4d-cube-attack-astra63/solution.md","ym4d-link-cov-astra63/solution.md"]
files=[]
sc=scope.split(",")
def walk(d,ext=(".md",".txt",".lean",".py",".out")):
    r=[]
    for a,b,c in os.walk(os.path.join(root,d)):
        for x in sorted(c):
            if x.endswith(ext) and not x.startswith("._"): r.append(os.path.relpath(os.path.join(a,x),root))
    return sorted(r)
for s in sc:
    if s in("lib","all"): files+=[f for f in walk("library",(".md",".txt"))]
    if s in("big","all"): files+=big
    if s in("log","all"): files+=["FINISH.md"]
    if s in("plan","all"):
        for d in sorted(os.listdir(root)):
            if d.startswith("ym4d-plan"): files+=walk(d,(".md",".txt"))
    if s in("comm","all"): files+=walk("committee-Y",(".md",".txt"))
    if s.startswith("f:"): files+=[f for f in walk("library",(".md",".txt"))+big+["FINISH.md"]+walk("committee-Y",(".md",".txt")) if s[2:] in f]
    if s.startswith("d:"): files+=walk(s[2:],(".md",".txt",".lean",".py",".out"))
n=0; tot={}
for f in dict.fromkeys(files):
    try: t=open(os.path.join(root,f),encoding="utf-8",errors="replace").read().split("\n")
    except Exception as e: continue
    for i,l in enumerate(t,1):
        m=rx.search(l)
        if m:
            tot[f]=tot.get(f,0)+1
            if n<mx:
                a=max(0,m.start()-w); b=min(len(l),m.end()+w)
                print(f"{f}:{i}: {'…' if a else ''}{l[a:b]}{'…' if b<len(l) else ''}")
                n+=1
print("== hits per file:", sum(tot.values()), "in", len(tot), "files")
for f,c in sorted(tot.items(), key=lambda x:-x[1])[:40]: print("  ",c,f)
