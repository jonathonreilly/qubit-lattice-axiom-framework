import os,re,sys
R='_releases/OpenAI-YM-20261104/lean'
mods={}
for d,_,fs in os.walk(R):
    for f in fs:
        if f.endswith('.lean'):
            p=os.path.join(d,f); m=os.path.relpath(p,R)[:-5].replace('/','.')
            mods[m]=p
imp={}
pat=re.compile(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?(\S+)',re.M)
def imports(p):
    s=open(p,encoding='utf-8',errors='replace').read(60000)
    out=[]
    for l in s.split('\n'):
        t=l.strip()
        if t.startswith(('import ','public import ','meta import ','public meta import ')):
            out+=[x for x in t.replace('public','').replace('meta','').replace('import','',1).split() if x!='all']
        elif t and not t.startswith(('--','/-','module','prelude')) and out: break
    return out
for m,p in mods.items(): imp[m]=[x for x in imports(p) if x in mods]
print('modules',len(mods))
P=open('record/ym4d-lean-replay-astra63/draft-proposed.patch',encoding='utf-8').read()
ch=[f[5:-5].replace('/','.') for f in sorted(set(re.findall(r'^\+\+\+ (?:b/)?(\S+)',P,re.M)))]
extra=set()
for f in ch:
    q='work/t3/rel/lean/'+f.replace('.','/')+'.lean'
    if os.path.exists(q): extra|={x for x in imports(q) if x in mods}
    imp[f]=[x for x in imports(q) if x in mods] if os.path.exists(q) else imp[f]
def fwd(S):
    seen=set(S); st=list(S)
    while st:
        a=st.pop()
        for b in imp.get(a,[]):
            if b not in seen: seen.add(b); st.append(b)
    return seen
rev={}
for a,l in imp.items():
    for b in l: rev.setdefault(b,[]).append(a)
def back(S):
    seen=set(S); st=list(S)
    while st:
        a=st.pop()
        for b in rev.get(a,[]):
            if b not in seen: seen.add(b); st.append(b)
    return seen
F=fwd(ch); B=back(ch)
print('changed',len(ch),'forward closure',len(F),'reverse closure',len(B),'forward closure of reverse closure',len(fwd(B)))
for m in ('YM.Integration.WilsonGraphPaperCorrelations','YM.Integration.WilsonThermometerWeakMatrixClock'):
    print(m,len(fwd([m])))
