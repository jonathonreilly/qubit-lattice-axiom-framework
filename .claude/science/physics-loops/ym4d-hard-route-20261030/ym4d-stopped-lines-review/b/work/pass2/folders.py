import os,re,json,io
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
R=json.load(io.open(B+"work/rows.json",encoding="utf-8"))
rng={k:v for k,v in R.items() if re.match(r"\d+",k) and 1924<=int(re.match(r"\d+",k).group())<=2440}
allr={k:v for k,v in R.items()}
rev=io.open(B+"review.md",encoding="utf-8").read()
for d in sorted(os.listdir(B+"record")):
    p=B+"record/"+d
    if not os.path.isdir(p) or d=="library": continue
    n=0;size=0;big=[]
    for root,ds,fs in os.walk(p):
        for f in fs:
            if f.endswith((".md",".txt")):
                n+=1; s=os.path.getsize(os.path.join(root,f)); size+=s; big.append((s,f))
    if not n: continue
    inr=sorted({k for k,v in rng.items() if d in v},key=lambda x:int(re.match(r"\d+",x).group()))
    out=sorted({k for k,v in allr.items() if d in v and k not in rng},key=lambda x:int(re.match(r"\d+",x).group()))
    big.sort(reverse=True)
    print("%-34s md/txt %4d %8d  in-range rows:%s other:%s  cited in review:%s  top:%s"%(d,n,size,",".join(inr)[:60],",".join(out)[:40],"yes" if d in rev else "no",";".join("%s(%dk)"%(f,s//1000) for s,f in big[:3])))
