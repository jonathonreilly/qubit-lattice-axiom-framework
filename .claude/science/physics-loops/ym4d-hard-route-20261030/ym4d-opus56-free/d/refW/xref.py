import re,sys
path=sys.argv[1]
lines=open(path,encoding='utf-8').read().split('\n')
# log section range excluded
def sec_range(start_pat,end_pat):
    s=e=None
    for i,l in enumerate(lines,1):
        if s is None and re.match(start_pat,l): s=i
        elif s is not None and re.match(end_pat,l): e=i;break
    return s,e
s7=sec_range(r'^## 7\.',r'^## 8\.')
print('section 7 range',s7)
inlog=lambda i: s7[0]<=i<s7[1]
# equation labels: (N.N) or (A.N) (B.N) with optional prime
lab=re.compile(r"\((\d\.\d{1,2}|[AB]\.\d{1,2})('?)\)")
defs={}
uses={}
for i,l in enumerate(lines,1):
    for m in lab.finditer(l):
        name=m.group(1)+m.group(2)
        # definition: label at end of line preceded by >=3 spaces
        tail=l[m.end():].strip()
        pre=l[:m.start()]
        isdef = tail in ('','.') and re.search(r"\s{3,}$",pre) is not None
        if isdef: defs.setdefault(name,[]).append(i)
        else: uses.setdefault(name,[]).append(i)
print('DEFS'); 
for k in sorted(defs,key=lambda x:(x[0],[int(t) if t.isdigit() else t for t in re.split(r"[.']",x)[1:2]])): print(k,defs[k])
print('USES without DEF')
for k in sorted(uses):
    if k not in defs:
        print(k,[u for u in uses[k] if not inlog(u)],'log:',[u for u in uses[k] if inlog(u)])
print('DEF without USE')
for k in sorted(defs):
    if k not in uses: print(k,defs[k])
