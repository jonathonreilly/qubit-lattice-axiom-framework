import re,json,io,sys,collections
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
rows=json.load(io.open(B+"work/rows.json",encoding="utf-8"))
runs={"B53":"record/ym4d-fresh-attack-astra63/build.md","T56":"record/ym4d-method-transfer-astra63/transfer.md","T63":"record/ym4d-method-transfer-1214-astra63/transfer.md","B67":"record/ym4d-fresh-attack-b-astra63/build.md"}
import os
notes=sorted(f[:-3] for f in os.listdir(B+"record/library") if f.endswith(".md"))
# notes of my rows: name appears in the row title
mine={}
for k,v in rows.items():
    try: n=int(k)
    except: continue
    if not(1924<=n<=2440) or not v: continue
    m=re.search(r"`([A-Za-z0-9._-]+)`",v if isinstance(v,str) else json.dumps(v))
    if m: mine[m.group(1).replace(".md","")]=n
cnt=collections.defaultdict(lambda: collections.defaultdict(list))
for r,p in runs.items():
    for i,l in enumerate(io.open(B+p,encoding="utf-8"),1):
        for m in re.finditer(r"([a-z][A-Za-z0-9-]{5,})\.md",l):
            nm=m.group(1)
            if nm in mine: cnt[nm][r].append(i)
out=[]
for nm in sorted(cnt,key=lambda x:mine[x]):
    out.append("%d %s | %s"%(mine[nm],nm,"; ".join("%s %s"%(r,",".join(map(str,sorted(set(v))))) for r,v in cnt[nm].items())))
print(len(mine),len(out)); print("\n".join(out))
