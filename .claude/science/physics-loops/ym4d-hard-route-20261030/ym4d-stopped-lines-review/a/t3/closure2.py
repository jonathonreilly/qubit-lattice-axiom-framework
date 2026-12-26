import os,re,sys,collections
root='_releases/OpenAI-YM-20261104/lean'
mods={}
for d,_,fs in os.walk(root):
    if '/.lake' in d: continue
    for f in fs:
        if f.endswith('.lean'):
            p=os.path.join(d,f); mods[os.path.relpath(p,root)[:-5].replace('/','.')]=p
rev=collections.defaultdict(set); imp={}
for m,p in mods.items():
    with open(p,encoding='utf-8') as h: t=h.read(20000)
    I=set()
    for l in t.split('\n'):
        l=l.strip()
        mm=re.match(r'(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?(.*)',l)
        if mm:
            for x in mm.group(1).split():
                x=x.replace('«','').replace('»','')
                if x in mods: I.add(x)
    imp[m]=I
    for x in I: rev[x].add(m)
def up(S):
    seen=set(S); st=list(S)
    while st:
        x=st.pop()
        for y in rev[x]:
            if y not in seen: seen.add(y); st.append(y)
    return seen
def down(S):
    seen=set(S); st=list(S)
    while st:
        x=st.pop()
        for y in imp[x]:
            if y not in seen: seen.add(y); st.append(y)
    return seen
names='''YM/Push/PRICE_COMPILER/Post
YM/Integration/WilsonMatrixTicketLengthsFares
YM/MergeProof/Snow
YM/PhysicalNext/AFTERNOON_INTERACTING_RANK_COMPARISON/Soft/Postsale
YM/Next/RANK/Brigade
YM/Next/RANK/Possible
YM/Next/RANK/Voucher
YM/Integration/WilsonThermometerWeakMatrixPanels
YM/MergeProof/East/Gran
YM/MergeProof/West/Commerce
YM/MergeProof/West/Shacks
YM/TraceExtension/Prom/Order/State
YM/TraceExtension/Prom/Order/Road
YM/RG12SharpGram/Weak/Panels
YM/RG12SharpGram/Weak/Clock
YM/RG12SharpGram/Weak/Plateau
YM/SharpGram/Dense/Slender
YM/SharpGram/Dense/Cover
YM/PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Pane/Divisors
YM/Integration/WilsonThermometerWeakMatrixClock'''.split('\n')
S=[]
for n in names:
    k=n.replace('/','.')
    if k in mods: S.append(k)
    else:
        tail='.'.join(k.split('.')[-3:]); c=[m for m in mods if m.endswith(tail)]
        print('??',n,c[:4])
        if len(c)==1: S.append(c[0])
print('modules',len(mods),'found',len(S))
print('dependents incl. themselves',len(up(S)))
for s in S: print(len(up([s])),s)
print('clock file alone',len(up([x for x in S if x.endswith('WeakMatrixClock')])))
