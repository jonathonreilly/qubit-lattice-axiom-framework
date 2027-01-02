import re,sys
path,itemf,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
items={}; secs=[]
for l in open(itemf):
    p=l.split()
    if len(p)!=3 or not p[2].isdigit(): continue
    ln,k,n=p; items.setdefault((k,int(n)),int(ln))
    if k=='sec': secs.append((int(ln),int(n)))
secs.sort()
def secof(ln):
    r=None
    for s,n in secs:
        if s<=ln: r=n
        else: break
    return r
cnt={}
with open(path,encoding='utf-8') as f:
    for i,l in enumerate(f,1):
        if i<a: continue
        if i>b: break
        for m in re.finditer(r'(?:Lemmas?|Theorems?|Propositions?|Corollar(?:y|ies)) (\d+)(?:(?:, | and |–|-)(\d+))?',l):
            for g in (1,2):
                if m.group(g): cnt.setdefault(('item',int(m.group(g))),[]).append(i)
        for m in re.finditer(r'§§?(\d+)(?:(?:, |–|-| and )(\d+))?',l):
            for g in (1,2):
                if m.group(g): cnt.setdefault(('sec',int(m.group(g))),[]).append(i)
        for m in re.finditer(r'\((\d{2,4})\)',l):
            n=int(m.group(1))
            if ('eq',n) in items: cnt.setdefault(('eq',n),[]).append(i)
out=[]
for k,v in cnt.items():
    ln=items.get(k)
    if ln is None or a<=ln<=b: continue
    out.append((ln,k,len(v)))
out.sort()
print('; '.join(f"s{secof(ln)}:{ln} {k[0]} {k[1]} x{c}" for ln,k,c in out))
