# Exact test with G=Q8 (subgroup of SU(2)): d=3, Y=Z/2 : sheets l0:(0->1), l1:(1->0).
# n spins on circle, twist h=(g0,g1).  Verify (3.1), Lemma 3.2, Lemma 3.5 (a=2: n in {2,4}, 2a=4).
import math, itertools, sys, time
from array import array
# Q8 elements as quaternions index: 0..7 = 1,-1,i,-i,j,-j,k,-k
Q=[(1,0,0,0),(-1,0,0,0),(0,1,0,0),(0,-1,0,0),(0,0,1,0),(0,0,-1,0),(0,0,0,1),(0,0,0,-1)]
def qm(a,b):
    return (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],
            a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
idx={q:i for i,q in enumerate(Q)}
MUL=[[idx[qm(a,b)] for b in Q] for a in Q]
INV=[idx[(a[0],-a[1],-a[2],-a[3])] for a in Q]
G=range(8)
def setup(b):
    w=[math.exp(-b*(1-Q[u][0])) for u in G]                       # w(U)
    # eigen-decomposition of convolution K (normalised Haar 1/8): K^{1/2} via characters
    # chars: trivial, three sign chars, 2-dim
    chars=[([1]*8,1)]
    for s in ((1,-1,-1),(-1,1,-1),(-1,-1,1)):
        chars.append(([1,1,s[0],s[0],s[1],s[1],s[2],s[2]],1))
    chars.append(([2,-2,0,0,0,0,0,0],2))
    ev=[sum(w[u]*c[u] for u in G)/8/d for c,d in chars]
    khalf=[sum(d*math.sqrt(max(e,0))*c[u] for (c,d),e in zip(chars,ev)) for u in G]  # density wrt normalised Haar
    return w,khalf,ev
def conv(psi,k,n):
    # apply convolution with class function k in every variable
    N=8**n
    for s in range(n):
        st=8**s
        out=[0.0]*N
        for base in range(N):
            if (base//st)%8==0:
                v=[psi[base+u*st] for u in G]
                for u in G:
                    r=0.0
                    for u2 in G: r+=k[MUL[u][INV[u2]]]*v[u2]
                    out[base+u*st]=r/8
        psi=out
    return psi
def expV(n,b,gl,gr):
    # bonds t->t+1 : 1/2 tr(A U(t+1) A'^-1 U(t)^-1), twist on bond 0->1
    N=8**n; out=[0.0]*N
    for s in range(N):
        U=[(s//8**t)%8 for t in range(n)]
        e=0.0
        for t in range(n):
            a=MUL[U[(t+1)%n]][INV[U[t]]] if t!=0 else MUL[MUL[MUL[gl][U[1%n]]][INV[gr]]][INV[U[0]]]
            e+=b*(1-Q[a][0])
        out[s]=math.exp(-e)
    return out
def top(n,b,gl,gr,kh,it=400):
    ev=expV(n,b,gl,gr); N=8**n
    x=[1.0]*N; lam=0
    for i in range(it):
        y=conv(x,kh,n); y=[a*c for a,c in zip(y,ev)]; y=conv(y,kh,n)
        nr=math.sqrt(sum(t*t for t in y)/N); y=[t/nr for t in y]
        d=max(abs(p-q) for p,q in zip(x,y)); x=y; lam=nr
        if d<1e-13: break
    return lam,x
def tracepow(n,L,b,gl,gr,w):
    # Tr t_{n,h}^L via dual reading on (t,x): sum over configurations by column transfer with kernel w and weights e^{-V}
    ev=expV(n,b,gl,gr); N=8**n
    tot=0.0
    # full matrix trace: use basis vectors (N small)
    for s in range(N):
        x=[0.0]*N; x[s]=N   # delta wrt normalised Haar
        for _ in range(L):
            x=[a*c for a,c in zip(x,ev)]; x=conv(x,w,n)
        tot+=x[s]/N
    return tot
t0=time.time()
b=float(sys.argv[1]) if len(sys.argv)>1 else 0.8
w,kh,ev=setup(b)
print("K eigenvalues (>=0):",[round(x,5) for x in ev])
n=2
lam,om=top(n,b,0,0,kh)
W22=tracepow(2,2,b,0,0,w); 
print("lambda(2)=",lam," W(2,2)=",W22," one-sheet S(2;2)=",W22/lam**2-1)
W24=tracepow(2,4,b,0,0,w); S42=W24/lam**4-1
lam4,om4=top(4,b,0,0,kh); S24=W24/lam4**2-1
print("one-sheet: S(4;2)=",S42," S(2;4)=",S24," lambda(4)=",lam4)
# two sheets: Y=Z/2 : W_Y=W^2, S_Y=(1+S)^2-1
SY=lambda s:(1+s)**2-1
s=max(SY(W22/lam**2-1),SY(S42),SY(S24)); print("s (from available sizes) =",s)
viol1=0; mx=0; mn=1; worst32=9
tops={}
for gl in G:
    for gr in G:
        tops[gl,gr]=top(n,b,gl,gr,kh)
        Tr2=tracepow(n,2,b,gl,gr,w)
        # (3.1) one sheet: |Tr t_{n,h}^L - lambda(L)^n| <= lambda(L)^n S(n;L) with L=n=2
        if abs(Tr2-lam**2)>lam**2*(W22/lam**2-1)+1e-12: viol1+=1
        if Tr2>W22+1e-12: viol1+=1
        worst32=min(worst32,(tops[gl,gr][0]/lam)**2)
        mx=max(mx,tops[gl,gr][0]/lam)
print("violations of (3.1):",viol1," max lambda0(h)/lambda =",mx," min (lambda0(h)/lambda)^2 =",worst32," 1-3S(one sheet) =",1-3*max(W22/lam**2-1,S42,S24))
# Lemma 3.5: overlap^2 for Y=Z/2 with v at y=0: left on l0, right on l1
def ov(x,y): return sum(p*q for p,q in zip(x,y))/len(x)
# G_Y(v)=<Om*,R_I(v)Om*> on 2a=4 sites, I={0,1}: one sheet left action, one sheet right action
N4=8**4
def GI(v,side):
    tot=0.0
    for s4 in range(N4):
        U=[(s4//8**t)%8 for t in range(4)]
        for t in (0,1): U[t]=MUL[INV[v]][U[t]] if side=='L' else MUL[U[t]][v]
        tot+=om4[s4]*om4[U[0]+8*U[1]+64*U[2]+512*U[3]]
    return tot/N4
for v in (1,2,4,6):
    g=GI(v,'L')*GI(v,'R')
    lo,hi=9,-9
    for g0 in G:
        for g1 in G:
            a0=ov(tops[g0,g1][1],tops[MUL[v][g0],g1][1]); a1=ov(tops[g1,g0][1],tops[g1,MUL[v][g0]][1])
            o=(a0*a1)**2; lo=min(lo,o); hi=max(hi,o)
    print("v=",Q[v]," G_Y(v)=%.6f  overlap^2 over all h in [%.6f,%.6f]  max dev %.6f <= 17 s=%.4f"%(g,lo,hi,max(abs(lo-g),abs(hi-g)),17*s))
print("time",round(time.time()-t0,1))
