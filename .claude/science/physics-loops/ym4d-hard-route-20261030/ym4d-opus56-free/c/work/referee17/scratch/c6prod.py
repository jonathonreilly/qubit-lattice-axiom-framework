# C.6(b) in the SU(2) product model (beta_01, beta_23), arbitrary D (f=1..4), unequal/odd sides; F = Wilson loops / line pairs in plane (0,1)
import random,sys
src=open('su2prod.py').read().split("random.seed")[0]
exec(src)
random.seed(int(sys.argv[1])); w={}
def solve2(f,target,lo,hi,n=36):
    for _ in range(n):
        mid=(lo+hi)/2
        if f(mid)>target: hi=mid
        else: lo=mid
    return lo
for it in range(int(sys.argv[2])):
    D=[i for i in range(4) if random.random()<0.6] or [random.randrange(4)]
    f=len(D); N0=[random.choice([1,1,2,3,5,8]) for _ in range(4)]
    cap=4.0**(1-f)/100; tg=cap*random.choice([0.999,random.random()])
    def uL(b):
        M=Model(N0,b,0.0,4); m=0
        for i in D:
            if i<2:
                X=[2*x if (j in D and j!=i) else x for j,x in enumerate(N0)]; m=max(m,M.di(i,X))
        return m
    def uT(b):
        M=Model(N0,0.0,b,4); m=0
        for i in D:
            if i>=2:
                X=[2*x if (j in D and j!=i) else x for j,x in enumerate(N0)]; m=max(m,M.di(i,X))
        return m
    bL=solve2(uL,tg,0.0,20.0) if any(i<2 for i in D) else random.uniform(0,3)
    bT=solve2(uT,tg*random.random(),0.0,20.0) if any(i>=2 for i in D) else random.uniform(0,3)
    M=Model(N0,bL,bT,4); uu=M.eps(N0,D)
    if not(0<uu<=cap): continue
    N1=[2*N0[i] if i in D else N0[i] for i in range(4)]
    for _ in range(12):
        N=[N0[i]*random.choice([2,3,5,17,400])+random.choice([0,0,1,N0[i]-1]) if i in D else N0[i] for i in range(4)]
        T=random.randint(1,N0[0] if 0 in D else max(1,N0[0]-1)); R=random.randint(1,N0[1] if 1 in D else max(1,N0[1]-1))
        if T<N1[0] and R<N1[1]:
            r=abs(M.W(N,T,R)-M.W(N1,T,R))/(25*(4**f-1)*uu)
            k=('loop',f); a=w.get(k,(0,0,None)); w[k]=(max(a[0],r),a[1]+1,(D,N0,N,T,R,uu) if r>a[0] else a[2])
        if 0 not in D and 1 in D:
            r=abs(M.cR(N,R)-M.cR(N1,R))/(25*(4**f-1)*uu)
            k=('line pair',f); a=w.get(k,(0,0,None)); w[k]=(max(a[0],r),a[1]+1,(D,N0,N,R,uu) if r>a[0] else a[2])
for k in sorted(w): print(k,"cases",w[k][1],"worst |dF|/(25(4^f-1)u) = %.5f"%w[k][0],w[k][2])
