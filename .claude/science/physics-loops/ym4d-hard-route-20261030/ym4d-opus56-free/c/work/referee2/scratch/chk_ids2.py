import math, random, itertools
random.seed(8)
Q=[(1,0,0,0),(-1,0,0,0),(0,1,0,0),(0,-1,0,0),(0,0,1,0),(0,0,-1,0),(0,0,0,1),(0,0,0,-1)]
def qm(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
idx={q:i for i,q in enumerate(Q)}
MUL=[[idx[qm(a,b)] for b in Q] for a in Q]; INV=[idx[(a[0],-a[1],-a[2],-a[3])] for a in Q]
G=range(8); b=.9
w=[math.exp(-b*(1-Q[u][0])) for u in G]
def m(*a):
    r=a[0]
    for x in a[1:]: r=MUL[r][x]
    return r
# t_n ~ e^{-V_h}K on n=2 spins, 64x64 kernel (Haar weight 1/8 per variable)
st=[(u,v) for u in G for v in G]; ix={s:i for i,s in enumerate(st)}
def eV(tw):  # tw: list of (gl,gr) per bond t->t+1 (t=0,1)
    out=[]
    for s in st:
        r=1
        for t in (0,1):
            gl,gr=tw[t]; r*=w[m(gl,s[(t+1)%2],INV[gr],INV[s[t]])]
        out.append(r)
    return out
K=[[w[m(s[0],INV[q[0]])]*w[m(s[1],INV[q[1]])]/64 for q in st] for s in st]
def dm(d,A): return [[d[i]*x for x in A[i]] for i in range(len(A))]
def mm(A,B):
    Bt=list(zip(*B)); return [[sum(x*y for x,y in zip(r,c)) for c in Bt] for r in A]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def rot(hs): # (R psi)(U)=psi(h^-1.U), hs=[(gl,gr)] per site x
    A=[[0.0]*64 for _ in st]
    for i,s in enumerate(st):
        A[i][ix[(m(INV[hs[0][0]],s[0],hs[0][1]),m(INV[hs[1][0]],s[1],hs[1][1]))]]=1.0
    return A
T0=dm(eV([(0,0),(0,0)]),K); T02=mm(T0,T0)
e1=e2=0
for _ in range(12):
    h=(random.randrange(8),random.randrange(8)); v=random.randrange(8)
    Th=dm(eV([h,(0,0)]),K); e1=max(e1,abs(tr(mm(Th,Th))-tr(mm(T02,rot([h,h])))))
    hv=(m(v,h[0]),h[1]); Thv=dm(eV([hv,(0,0)]),K)
    lhs=tr(mm(Th,Thv)); rhs=tr(mm(T02,mm(rot([(v,0),(0,0)]),rot([h,h])))); rhs2=tr(mm(T02,mm(rot([(0,0),(v,0)]),rot([h,h]))))
    e2=max(e2,abs(lhs-rhs),abs(lhs-rhs2))
print("(A) max |Tr t_{n,h}^L - Tr(t_L^n R(h))| =",e1,"  max |Tr(t_h t_{vh}) - Tr(t_2^2 R_I(v)R(h))| =",e2, " (scale",tr(T02),")")

# (B) full toy gauge-matter model, G=Z_2, d=3, Y=Z/2, box n x N: links A_y(x), matter U_l(x); check
#  Z = Tr_phys(P K e^{-V})^n <= Tr_phys(P^n T^n) = Tr_inv(P'T')^N  and symmetry n<->N of Z
def toy(n,N,bL,bM):
    q=math.exp(-2*bL); p=[1/(1+q),q/(1+q)]          # density on Z_2 (prob.)
    ww=[1.0,math.exp(-2*bM)]
    bits=4*N   # A0(x),A1(x),U0(x),U1(x)
    D=1<<bits
    g=lambda s,k,x:(s>>(4*(x%N)+k))&1
    V=[]
    for s in range(D):
        r=1.0
        for x in range(N):
            for l in (0,1):
                r*=ww[g(s,0,x)^g(s,1,x)^g(s,2+l,x)^g(s,2+l,x+1)]
        V.append(r)
    pw=lambda pr,k:[(1+(pr[0]-pr[1])**k)/2,(1-(pr[0]-pr[1])**k)/2]
    kM=[ww[0]/2,ww[1]/2]
    def conv(vec,ker,ks):   # XOR-convolution on listed bit types
        for x in range(N):
            for k in ks:
                b_=1<<(4*x+k); out=vec[:]
                for s in range(D): out[s]=ker[0]*vec[s]+ker[1]*vec[s^b_]
                vec=out
        return vec
    # gauge projection
    gens=[]
    for x in range(N):
        for y in (0,1):
            mask=(1<<(4*x+y))^(1<<(4*((x-1)%N)+y))^(1<<(4*x+2))^(1<<(4*x+3))   # A_y(x),A_y(x-1), both sheets contain y
            gens.append(mask)
    def proj(vec):
        for mk in gens: vec=[(vec[s]+vec[s^mk])/2 for s in range(D)]
        return vec
    def trace(op):
        t=0
        for s in range(D):
            v=[0.0]*D; v[s]=1.0
            t+=op(v)[s]
        return t
    def Zop(v):
        v=proj(v)
        for _ in range(n):
            v=[a*b_ for a,b_ in zip(v,V)]; v=conv(v,kM,(2,3)); v=conv(v,p,(0,1))
        return v
    def ALT(v):
        v=proj(v)
        for _ in range(n):
            v=[a*b_ for a,b_ in zip(v,V)]; v=conv(v,kM,(2,3))
        return conv(v,pw(p,n),(0,1))
    return trace(Zop),trace(ALT)
def col(n,N,bL,bM):
    # Tr_inv (P'^{1/2}T'P'^{1/2})^N : variables g0,g1 and U_l(t), t in Z_n ; P' convolution with p^{(n)}
    q=math.exp(-2*bL); p=[1/(1+q),q/(1+q)]; r=(p[0]-p[1])**n; pn=[(1+r)/2,(1-r)/2]
    ww=[1.0,math.exp(-2*bM)]; bits=2+2*n; D=1<<bits
    u=lambda s,l,t:(s>>(2+2*(t%n)+l))&1
    V=[]
    for s in range(D):
        tw=(s&1)^((s>>1)&1); r_=1.0
        for l in (0,1):
            for t in range(n): r_*=ww[u(s,l,t)^u(s,l,t+1)^(tw if t==0 else 0)]
        V.append(r_)
    allU=sum(1<<i for i in range(2,bits))
    def conv(vec,ker,bs):
        for b_ in bs:
            vec=[ker[0]*vec[s]+ker[1]*vec[s^(1<<b_)] for s in range(D)]
        return vec
    t=0
    for s in range(D):
        v=[0.0]*D; v[s]=1.0
        v=[(v[i]+v[i^allU])/2 for i in range(D)]     # rotation U_l -> A_y U_l A_y'
        for _ in range(N):
            v=[a*b_ for a,b_ in zip(v,V)]; v=conv(v,[ww[0]/2,ww[1]/2],range(2,bits)); v=conv(v,pn,(0,1))
        t+=v[s]
    return t
for (n,N) in ((2,2),(4,2),(2,1),(4,1)):
    for (bL,bM) in ((1.0,.5),(1.7,.9)):
        Z,Alt=toy(n,N,bL,bM); C=col(n,N,bL,bM)
        print("(B) n,N=%d,%d bL=%.1f bM=%.1f: Z=%.10f  Tr_phys(P^nT^n)=%.10f  Tr_inv(..)^N=%.10f  Z<=ALT:%s equal:%s"%(n,N,bL,bM,Z,Alt,C,Z<=Alt+1e-14,abs(Alt-C)<1e-12))
a=toy(2,1,1.0,.5)[0]; b2=toy(1,2,1.0,.5)[0]
print("symmetry Z(2,1)=Z(1,2) (common normalisation):",a,b2)
