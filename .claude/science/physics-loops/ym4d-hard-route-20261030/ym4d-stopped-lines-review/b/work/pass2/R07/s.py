# search helper: python3 -I s.py REGEX [WIDTH] [MAX] [scope]
# scope: lib (library/*.md), log (FINISH.md), big (large run files), oth (other md/txt that are prose), all
import sys,re,os,io
P="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/record/"
rx=re.compile(sys.argv[1],re.I)
W=int(sys.argv[2]) if len(sys.argv)>2 else 200
M=int(sys.argv[3]) if len(sys.argv)>3 else 80
sc=sys.argv[4] if len(sys.argv)>4 else "all"
big=["ym4d-fresh-attack-astra63/build.md","ym4d-method-transfer-astra63/transfer.md","ym4d-method-transfer-1214-astra63/transfer.md","ym4d-fresh-attack-b-astra63/build.md","ym4d-two-slab-astra63/solution.md","ym4d-two-slab-b-astra63/solution.md","ym4d-cube-attack-astra63/solution.md","ym4d-link-cov-astra63/solution.md"]
F=[]
if sc in("lib","all"): F+=["library/"+f for f in sorted(os.listdir(P+"library")) if f.endswith(".md")]
if sc in("log","all"): F+=["FINISH.md","QUEUE_DONE.md"]
if sc in("big","all"): F+=big
if sc in("oth","all"):
    for r,d,fs in os.walk(P):
        rel=os.path.relpath(r,P)
        if rel.startswith("library") and "/guide" in rel: d[:]=[]; continue
        if rel=="library": continue
        for f in sorted(fs):
            q=(rel+"/"+f) if rel!="." else f
            if q in big or q in("FINISH.md","QUEUE_DONE.md"): continue
            if f.endswith(".md") or (f.endswith(".txt") and ("brief" in f.lower() or "prompt" in f.lower() or "STATEMENT" in f)): F.append(q)
n=0
for f in F:
    try: L=io.open(P+f,encoding="utf-8",errors="replace").read().split("\n")
    except Exception as e: continue
    for i,s in enumerate(L):
        m=rx.search(s)
        if m:
            n+=1
            if n<=M:
                t=re.sub(r"\[([^\]]*)\]\((https?:[^)]*)\)",r"[\1]",s)
                m2=rx.search(t)
                if not m2: m2=m
                a=max(0,m2.start()-W); b=min(len(t),m2.end()+W)
                print(f+":"+str(i+1)+": "+("…" if a else "")+t[a:b]+("…" if b<len(t) else ""))
print("hits",n)
