import json,io,re,os
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
R=json.load(io.open(B+"work/rows.json",encoding="utf-8"))
S=B+"record/ym4d-exercise-1208/committee-snapshot/"
names={}
for k,v in R.items():
    m=re.match(r"\d+",k)
    if not m: continue
    n=int(m.group())
    if 2190<=n<=2500:
        c=v.split("|"); names[k]=c[2].strip().strip("`") if len(c)>2 else ""
for d in sorted(os.listdir(S)):
    p=S+d
    if not os.path.isdir(p): continue
    for f in sorted(os.listdir(p)):
        if f.startswith("brief-"):
            key=f[6:-4]
            # rows whose text names the brief path
            hit=[k for k,v in R.items() if (d+"/"+f) in v]
            nm=[k for k,x in names.items() if key.replace("-","") in x.replace("-","")]
            if not hit: print("%-9s %-32s path:%-22s name-match:%s"%(d,f,",".join(hit)[:22],",".join(nm)[:60]))
