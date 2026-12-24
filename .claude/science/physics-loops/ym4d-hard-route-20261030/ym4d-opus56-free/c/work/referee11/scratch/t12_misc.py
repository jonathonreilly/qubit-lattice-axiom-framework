import math
# (i) beta(1-r_{1/2})>=1.4 on beta>=5
def I(x,nu,n):
    s=0
    for k in range(n+1):
        t=math.pi*k/n; s+=(0.5 if k in(0,n) else 1)*math.exp(x*(math.cos(t)-1))*math.cos(nu*t)
    return s/n
mn=(9,0)
for i in range(0,800):
    x=5+0.25*i; n=int(200+12*math.sqrt(x)); v=x*(1-I(x,2,n)/I(x,1,n)); mn=min(mn,(v,x))
print("(i) min beta(1-r_1/2) on [5,205]:",mn)
# (ii) Lemma 3.2 with the full s: single sheet with two independent rotations = 1D chain on SU(2)-like characters; use Z_2 sheet matrices exactly
def tmat(n,b,h):
    S=2**n; e2=math.exp(-2*b)
    D=[]
    for s in range(S):
        c=0
        for i in range(n):
            u=(s>>i)&1; w=(s>>((i+1)%n))&1
            c+= (u^w)^(1 if (i==n-1 and h) else 0)
        D.append(math.exp(-b*c))
    return [[D[a]*D[c]*e2**bin(a^c).count("1")/S for c in range(S)] for a in range(S)]
def mul(A,B): 
    Bt=list(zip(*B)); return [[sum(x*y for x,y in zip(r,c)) for c in Bt] for r in A]
def tr(A): return sum(A[i][i] for i in range(len(A)))
def top(A):
    v=[1.0]*len(A); l=0
    for _ in range(400):
        w=[sum(x*y for x,y in zip(r,v)) for r in A]; l=max(w); v=[t/l for t in w]
    return l
b=0.15
a=2; sizes=(a,2*a,4*a)
W={}; lam={}; T={}
for n in (2,4):
    for h in (0,1):
        A=tmat(n,b,h); P=[None,A]; 
        A2=mul(A,A); A4=mul(A2,A2); A8=mul(A4,A4)
        T[n,h]=(tr(A2),tr(A4),tr(A8)); lam[n,h]=top(A)
# S(L;n) for n=2,4 ; for n=8 use W(L,8)=W(8,L), lam(8) from HT formula lam(8)=lim: power iteration on 256
A=tmat(8,b,0); lam8=top(A)
Sv=[]
for n in (2,4):
    for i,L in enumerate(sizes): Sv.append(T[n,0][i]/lam[n,0]**L-1)
for i,L in enumerate((2,4)): Sv.append(T[L,0][2]/lam8**L-1)   # W(L,8)=Tr t_L^8
s=max(Sv); print("(ii) s=",s)
for n in (2,4):
    for i,L in ((0,2),(1,4)):
        l0=lam[n,1]; r=l0**L/lam[n,0]**L; rest=(T[n,1][i]-l0**L)/lam[n,0]**L
        print("   n",n,"L",L," l0(h)^L/lam^L=",round(r,6),">=1-3s=",round(1-3*s,6)," rest=",round(rest,6),"<=4s=",round(4*s,6))
# (iii) beta_M=0: Z_f=(sum_j r_j(beta_T)^{n2 n3})^{n0 n1}; directions 0,1 give 0; direction 2 bracket for (1,1,M0,M0)
def rj(x,J):
    n=int(400+12*math.sqrt(x))+4*J; i1=I(x,1,n); return [I(x,m+1,n)/i1 for m in range(J)]
for bT in (1,10,100,1000):
    R=rj(bT,60)
    for M0 in range(1,400):
        f=lambda area: math.log(sum(max(q,0)**area for q in R))
        d=4*(2*f(M0*2*M0)-f(4*M0*M0))
        if d<=0.01: break
    print("(iii) beta_M=0 beta_T=",bT," smallest M0 with (1,1,M0,M0) passing:",M0," eps=",d)
