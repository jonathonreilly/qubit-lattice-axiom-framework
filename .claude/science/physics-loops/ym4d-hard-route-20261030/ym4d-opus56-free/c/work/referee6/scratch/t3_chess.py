# Lemma B.2 on the 4x4 torus, s=2, N_0=N_1=2, two-valued spins, symmetric w>0 NOT positive definite, random F_k on S^Q (|Q|=9)
import random, itertools, math
random.seed(11)
L=4; s=2; N=2
sites=[(i,j) for i in range(L) for j in range(L)]
idx={p:i for i,p in enumerate(sites)}
edges=[(idx[p],idx[((p[0]+1)%L,p[1])]) for p in sites]+[(idx[p],idx[(p[0],(p[1]+1)%L)]) for p in sites]
Q=[(a,b) for a in range(3) for b in range(3)]
cells=[(k,l) for k in range(2) for l in range(2)]
def r(k,z):
    return tuple(((s*k[m]+z[m]) if k[m]%2==0 else (s*(k[m]+1)-z[m]))%L for m in (0,1))
maps=[[idx[r(k,z)] for z in Q] for k in cells]
# every point: consistent z
seen={}
for m in maps:
    for zi,i in enumerate(m): assert seen.setdefault(i,Q[zi])==Q[zi]
def run(wtab,Fs):
    # enumerates 2^16 configurations
    lhs=0.0; Z=0.0; rhs=[0.0]*4
    for c in range(1<<16):
        W=1.0
        for a,b in edges: W*=wtab[(c>>a)&1][(c>>b)&1]
        cod=[]
        for m in maps:
            v=0
            for zi,i in enumerate(m): v|=((c>>i)&1)<<zi
            cod.append(v)
        Z+=W
        lhs+=W*Fs[0][cod[0]]*Fs[1][cod[1]]*Fs[2][cod[2]]*Fs[3][cod[3]]
        for k in range(4):
            F=Fs[k]; rhs[k]+=W*F[cod[0]]*F[cod[1]]*F[cod[2]]*F[cod[3]]
    p=1.0
    for x in rhs: p*=(x/Z)**0.25
    return lhs/Z,p
worst=0
for t in range(10):
    o=random.uniform(0.3,3.0)
    wt=[[random.uniform(.5,1.5),o],[o,random.uniform(.5,1.5)]]
    kind=t%3
    if kind==0: Fs=[[random.random() for _ in range(512)] for _ in range(4)]
    elif kind==1: Fs=[[1.0 if random.random()<.05 else 0.0 for _ in range(512)] for _ in range(4)]
    else: Fs=[[random.random()**8 for _ in range(512)] for _ in range(4)]
    a,b=run(wt,Fs); worst=max(worst,a/b if b else 0)
    print('w=%s det=%.2f  E prod F = %.4e  <=  %.4e   ratio %.4f'%([['%.2f'%x for x in y] for y in wt],wt[0][0]*wt[1][1]-o*o,a,b,a/b if b else float('nan')))
print('largest ratio',worst)
