# compare the October and the November Lean files at the same relative path, after removing comments and white space
import os,re
A='_releases/OpenAI-YM-20261028'; B='_releases/OpenAI-YM-20261104/lean'
def strip(s):
    out=[];i=0;d=0;n=len(s)
    while i<n:
        if s.startswith('/-',i): d+=1;i+=2;continue
        if d and s.startswith('-/',i): d-=1;i+=2;continue
        if d: i+=1;continue
        if s.startswith('--',i):
            j=s.find('\n',i); i=n if j<0 else j; continue
        out.append(s[i]); i+=1
    return re.sub(r'\s+','',''.join(out))
want=['YM/OS','YM/Euclid','YM/Hilbert','YM/Phase','YM/Spec','YM/Heat','YM/Nonperturbative','YM/Minkowski','YM/Mink','YM/SNAG','YM/Boundary','YM/BOUNDARY','YM/Labels']
import collections
tot=collections.Counter(); diff=collections.defaultdict(list)
for r,ds,fs in os.walk(os.path.join(A,'YM')):
    for f in fs:
        if not f.endswith('.lean'): continue
        p=os.path.join(r,f); rel=os.path.relpath(p,A); top='/'.join(rel.split('/')[:2])
        q=os.path.join(B,rel)
        if not os.path.exists(q): tot[(top,'missing')]+=1; continue
        a=open(p,encoding='utf-8',errors='replace').read(); b=open(q,encoding='utf-8',errors='replace').read()
        if a==b or strip(a)==strip(b): tot[(top,'same')]+=1
        else: tot[(top,'changed')]+=1; diff[top].append(rel)
tops=sorted({t for t,_ in tot})
S=collections.Counter()
for t in tops:
    x=[tot[(t,k)] for k in('same','changed','missing')]
    for k,v in zip(('same','changed','missing'),x): S[k]+=v
    if t in want or x[1]+x[2]==0 and x[0]>40: print(t,x,diff[t][:12])
print(dict(S))
for f in ['YM/OS/Slabs.lean','YM/Phase/Mixture.lean','YM/Euclid/Stress.lean','YM/Euclid/Null.lean','YM/Euclid/Differential.lean','YM/Euclid/Words.lean','YM/Spec/Closed.lean','YM/Heat/Lift.lean','YM/Hilbert/Kolmogorov.lean','YM/Hilbert/Schwinger.lean','YM/Hilbert/Dynamics.lean','YM/Nonperturbative/HeadlineSpec.lean']:
    pa=os.path.join(A,f); pb=os.path.join(B,f)
    if not os.path.exists(pa): print(f,'not at this path in October'); continue
    if not os.path.exists(pb): print(f,'missing in November'); continue
    a=open(pa,encoding='utf-8').read(); b=open(pb,encoding='utf-8').read()
    print(f,'code identical' if strip(a)==strip(b) else 'CODE DIFFERS')
