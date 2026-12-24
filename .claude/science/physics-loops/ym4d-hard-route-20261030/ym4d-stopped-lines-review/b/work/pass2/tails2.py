# print the parts of long lines beyond CAP characters (web links removed) for my batches, without the contract notes
import io,re,sys
CAP=int(sys.argv[1]); 
mine=["R02","R05","R06","R09","R10","R11","R12","R13","R14","R19","R20","R21","R22","R23","R24","R25","R26","R27"]
seen=set(); out=[]
for n in mine:
    for l in io.open(f"work/pass2/{n}.list",encoding="utf-8"):
        if l.startswith("#") or "|" not in l: continue
        p=[x.strip() for x in l.split("|")]
        f=[x for x in p if x.endswith(".md")]
        if not f: continue
        f=f[0]
        if f in seen or "contract" in f or "test-registry" in f: continue
        seen.add(f)
        L=io.open("record/"+f,encoding="utf-8",errors="replace").read().split("\n")
        for i,x in enumerate(L,1):
            y=re.sub(r"\]\([^)]*\)","]",x)
            if len(y)>CAP+40: out.append(f"[{p[0]} {f.split('/')[-1]} L{i}] ..."+y[CAP-60:])
s="\n".join(out); io.open("work/pass2/tails.txt","w",encoding="utf-8").write(s)
print(len(out),len(s))
