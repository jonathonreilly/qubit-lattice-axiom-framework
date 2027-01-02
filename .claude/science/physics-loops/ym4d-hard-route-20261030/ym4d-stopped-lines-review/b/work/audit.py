import re,sys,io,os
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
L=B+"record/library/"
short={"B53":B+"record/ym4d-fresh-attack-astra63/build.md","T56":B+"record/ym4d-method-transfer-astra63/transfer.md","T63":B+"record/ym4d-method-transfer-1214-astra63/transfer.md"}
def find(n):
    for p in (L+n,B+"record/"+n,L+"../"+n,B+n):
        if os.path.exists(p): return p
cache={}
def line(p,k):
    if p not in cache: cache[p]=io.open(p,encoding='utf-8',errors='replace').read().split("\n")
    a=cache[p]; return a[k-1] if 0<k<=len(a) else None
t=io.open(sys.argv[1],encoding='utf-8').read().split("\n")
a,b=int(sys.argv[2]),int(sys.argv[3]); cap=int(sys.argv[4]) if len(sys.argv)>4 else 260
for i,s in enumerate(t,1):
    if not a<=i<=b: continue
    for m in re.finditer(r'`([^`]+\.md)`[^`]{0,40}?((?:,? ?(?:and )?\(?L\d+(?:–\d+)?)+)|\b(B53|T56|T63)\b[^`;|]{0,12}?((?:,? ?(?:and )?L\d+(?:–\d+)?)+)',s):
        n=m.group(1) or m.group(3); nums=re.findall(r'L(\d+)',m.group(2) or m.group(4))
        p=short.get(n) or find(n)
        for k in nums:
            print("%d| %s L%s: %s"%(i,n[:44],k,(line(p,int(k)) or "??")[:cap] if p else "NOFILE"))
