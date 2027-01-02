# d=4 face model with G=Z_2 (centre), slice (x,t) = nx x nt, transverse (M2,M3). Tests T_2>=0, Lemma 3.6 mechanism:
# Z_Y[v]=Tr(T2^{M2-2}A_v), A_v=E^T E, 0<Z_Y[v]<=Z_Y[1], dependence on M2.
import math, itertools
def build(nx,nt,M3,bM,bT,I):
    pts=[(x,t,q) for x in range(nx) for t in range(nt) for q in range(M3)]
    ix={p:i for i,p in enumerate(pts)}; N=len(pts); D=1<<N
    s=lambda c,p: -1 if (c>>ix[p])&1 else 1
    def field_energy(c,mode):
        # mode 0: untwisted; 1: twisted like V3^{[v]} (links (0,3) at q=0 [left end] and q=M3-1 [right end]); 2: like g in L_v (only q=0)
        E=0
        for (x,t,q) in pts:
            E+=bM*(1-s(c,((x+1)%nx,t,q))*s(c,(x,t,q)))
            tw=1
            if t==0 and x in I:
                if mode==1:
                    if q==0: tw*=-1
                    if (q+1)%M3==0: tw*=-1
                if mode==2 and q==0: tw*=-1
            E+=bM*(1-tw*s(c,(x,(t+1)%nt,q))*s(c,(x,t,q)))
        return E
    ew=[[math.exp(-field_energy(c,m)) for c in range(D)] for m in (0,1,2)]
    # plaquette factor depends on dg=g(q)g(q+1), Phi*Phi'
    wT=[1.0,math.exp(-2*bT)]
    def shiftxor(g):
        r=0
        for (x,t,q) in pts:
            if ((g>>ix[(x,t,q)])&1)^((g>>ix[(x,t,(q+1)%M3)])&1): r|=1<<ix[(x,t,q)]
        return r
    sx=[shiftxor(g) for g in range(D)]
    pc=[bin(i).count("1") for i in range(D)]
    def Lk(mode):   # L(Phi^Phi') as function of the xor
        acc=[0.0]*D
        for g in range(D): acc[sx[g]]+=ew[mode][g]/D
        f=[0.0]*D
        for d in range(D):
            f[d]=sum(acc[e]*wT[1]**pc[d^e] for e in range(D) if acc[e])
        return f
    return D,ew,Lk(0),Lk(2)
def matmul(A,B):
    n=len(A); Bt=list(zip(*B))
    return [[sum(a*b for a,b in zip(r,c)) for c in Bt] for r in A]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def test(nx,nt,M3,bM,bT,I):
    D,ew,L0,Lv=build(nx,nt,M3,bM,bT,I)
    h0=[math.sqrt(x) for x in ew[0]]; hv=[math.sqrt(x) for x in ew[1]]
    T=[[h0[a]*L0[a^b]*h0[b]/D for b in range(D)] for a in range(D)]
    E=[[hv[a]*Lv[a^b]*h0[b]/D for b in range(D)] for a in range(D)]
    A=matmul(list(zip(*E)),E); T2=matmul(T,T)
    # positivity of T (random quadratic forms)
    import random; random.seed(3)
    mn=min(sum(x[a]*sum(T[a][b]*x[b] for b in range(D)) for a in range(D))/sum(y*y for y in x) for x in ([random.gauss(0,1) for _ in range(D)] for _ in range(25)))
    out=[]
    P=[[1.0 if i==j else 0.0 for j in range(D)] for i in range(D)]
    for M2 in range(2,13):
        zv=sum(P[i][j]*A[j][i] for i in range(D) for j in range(D)); z1=sum(P[i][j]*T2[j][i] for i in range(D) for j in range(D))
        out.append((M2,zv/z1)); P=matmul(P,T)
    print("slice",nx,"x",nt,"M3",M3,"bM",bM,"bT",bT," min <x,Tx>/|x|^2 =%.3e"%mn)
    print("   Z_Y[v]/Z_Y[1]:",["M2=%d: %.8f"%o for o in out if o[0] in (2,3,4,6,8,12)])
test(2,2,2,.4,.05,(0,)); test(2,1,3,.5,.3,(0,)); test(4,1,2,.7,.2,(0,1)); test(2,2,2,.4,0.0,(0,))
