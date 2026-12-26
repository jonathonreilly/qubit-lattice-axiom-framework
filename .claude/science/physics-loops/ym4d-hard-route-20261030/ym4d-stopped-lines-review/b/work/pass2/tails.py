# list the parts of long lines beyond CAP characters in the notes that I read myself with a cutting tool
import io,re,sys,glob
CAP=int(sys.argv[1]) if len(sys.argv)>1 else 1400
mine=["R02","R05","R06","R09","R10","R11","R12","R13","R14","R19","R20","R21","R22","R23","R24","R25","R26","R27"]
seen={}; tot=0; rowsz=[]
for n in mine:
    for l in io.open(f"work/pass2/{n}.list",encoding="utf-8"):
        if l.startswith("#") or "|" not in l: continue
        p=[x.strip() for x in l.split("|")]
        f=[x for x in p if x.endswith(".md")]
        if not f: continue
        f="record/"+f[0]
        if f in seen: continue
        try: L=io.open(f,encoding="utf-8",errors="replace").read().split("\n")
        except Exception as e: print("?",f,e); continue
        c=0;k=0
        for x in L:
            y=re.sub(r"\]\([^)]*\)","]",x)
            if len(y)>CAP: c+=len(y)-CAP; k+=1
        seen[f]=(c,k); tot+=c
        if c: rowsz.append((c,k,p[0],n,f))
rowsz.sort(reverse=True)
print("total beyond cap",tot,"files",len(rowsz),"of",len(seen))
for r in rowsz[:70]: print(*r)
