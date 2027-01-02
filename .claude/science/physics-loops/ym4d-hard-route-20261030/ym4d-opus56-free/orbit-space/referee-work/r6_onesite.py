# One-site model, D=2, L=1:  H=(s/2)(-Lap_U-Lap_V)+t(1-1/2 tr U V U^-1 V^-1), s=g^2,t=4/g^2, on Ad-invariant functions of (U,V).
# coordinates a=1/2trU,b=1/2trV,c=1/2trUV ; 1/2 tr[U,V]=2a^2+2b^2+2c^2-4abc-1 ; polynomial Galerkin with exact rational moments, 70-digit linear algebra.
import math, sys
from fractions import Fraction as Fr
from decimal import Decimal as De, getcontext
getcontext().prec=70
from functools import lru_cache
@lru_cache(None)
def gh(n): # Gamma(n+1/2)/sqrt(pi)
    r=Fr(1)
    for k in range(n): r*=Fr(2*k+1,2)
    return r
@lru_cache(None)
def I(p,m): # E[a^p (1-a^2)^(m/2)], a=1/2 tr U Haar, m even
    if p%2: return Fr(0)
    return 2*gh(p//2)*gh((m+2)//2)/math.factorial((p+m+2)//2)
@lru_cache(None)
def mom(i,j,k):
    if (i+k)%2 or (j+k)%2: return Fr(0)
    return sum((Fr(math.comb(k,m),m+1)*I(i+k-m,m)*I(j+k-m,m) for m in range(0,k+1,2)),Fr(0))
assert mom(0,0,0)==1 and mom(2,0,0)==Fr(1,4) and mom(0,0,2)==Fr(1,4) and mom(1,1,1)==Fr(1,16)
def pmul(P,Q):
    R={}
    for (a,b,c),x in P.items():
        for (d,e,f),y in Q.items(): k=(a+d,b+e,c+f); R[k]=R.get(k,0)+x*y
    return R
def der(P,v):
    R={}
    for k,x in P.items():
        if k[v]:
            l=list(k); l[v]-=1; R[tuple(l)]=R.get(tuple(l),0)+x*k[v]
    return R
def E(P): return sum((x*mom(*k) for k,x in P.items()),Fr(0))
q=Fr(1,4)
G={(0,0):{(0,0,0):q,(2,0,0):-q},(1,1):{(0,0,0):q,(0,2,0):-q},(2,2):{(0,0,0):2*q,(0,0,2):-2*q},(0,2):{(0,1,0):q,(1,0,1):-q},(1,2):{(1,0,0):q,(0,1,1):-q}}
Vp={(0,0,0):Fr(2),(2,0,0):Fr(-2),(0,2,0):Fr(-2),(0,0,2):Fr(-2),(1,1,1):Fr(4)}
def basis(deg,sector):
    B=[]
    for n in range(deg+1):
        for i in range(n+1):
            for j in range(n-i+1):
                k=n-i-j
                pa,pb=(i+k)%2,(j+k)%2
                if sector=="even" and pa==0 and pb==0 and i<=j: B.append({(i,j,k):Fr(1)} if i==j else {(i,j,k):Fr(1),(j,i,k):Fr(1)})
                if sector=="odd" and pa==1 and pb==0: B.append({(i,j,k):Fr(1)})
    return B
def mats(B):
    n=len(B); dB=[[der(P,v) for v in range(3)] for P in B]; GD=[]
    for i in range(n):
        o=[]
        for v in range(3):
            R={}
            for u in range(3):
                g=G.get((min(u,v),max(u,v)))
                if g:
                    for k,x in pmul(g,dB[i][u]).items(): R[k]=R.get(k,0)+x
            o.append(R)
        GD.append(o)
    VB=[pmul(Vp,P) for P in B]
    dec=lambda f: De(f.numerator)/De(f.denominator)
    def ip(P,Q):
        s=Fr(0)
        for (a,b,c),x in P.items():
            for (d,e,f),y in Q.items():
                if not ((a+d+c+f)&1 or (b+e+c+f)&1): s+=x*y*mom(a+d,b+e,c+f)
        return s
    M=[[None]*n for _ in range(n)]; K=[[None]*n for _ in range(n)]; W=[[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            M[i][j]=M[j][i]=dec(ip(B[i],B[j])); K[i][j]=K[j][i]=dec(sum((ip(GD[i][v],dB[j][v]) for v in range(3)),Fr(0))); W[i][j]=W[j][i]=dec(ip(VB[i],B[j]))
    return M,K,W
def ldl(A):
    n=len(A); L=[[De(0)]*n for _ in range(n)]; D=[De(0)]*n
    for i in range(n):
        Li=L[i]; y=[De(0)]*i
        for j in range(i):
            Lj=L[j]; s=A[i][j]
            for k in range(j): s-=y[k]*Lj[k]
            y[j]=s; Li[j]=s/D[j]
        D[i]=A[i][i]-sum((y[k]*Li[k] for k in range(i)),De(0)); Li[i]=De(1)
    return L,D
def solve(LD,b):
    L,D=LD; n=len(D); y=[]
    for i in range(n): y.append(b[i]-sum((L[i][k]*y[k] for k in range(i)),De(0)))
    y=[a/d for a,d in zip(y,D)]; x=[De(0)]*n
    for i in range(n-1,-1,-1): x[i]=y[i]-sum((L[k][i]*x[k] for k in range(i+1,n)),De(0))
    return x
def low(M,K,W,g2,sh,it=60):
    n=len(M); s=De(repr(g2)); t=4/s; H=[[s/2*K[i][j]+t*W[i][j] for j in range(n)] for i in range(n)]
    A=[[H[i][j]-De(repr(sh))*M[i][j] for j in range(n)] for i in range(n)]; LD=ldl(A)
    neg=sum(1 for d in LD[1] if d<0)
    x=[De(1)/(i+1) for i in range(n)]; e=None
    for _ in range(it):
        b=[sum((M[i][j]*x[j] for j in range(n)),De(0)) for i in range(n)]; z=solve(LD,b); nr=max(z,key=abs); x=[a/nr for a in z]
        Mx=[sum((M[i][j]*x[j] for j in range(n)),De(0)) for i in range(n)]; Hx=[sum((H[i][j]*x[j] for j in range(n)),De(0)) for i in range(n)]
        en=sum(a*b for a,b in zip(x,Hx))/sum(a*b for a,b in zip(x,Mx))
        if e is not None and abs(en-e)<De('1e-22'): e=en; break
        e=en
    return e,x,neg
if __name__=="__main__":
    dE,dO=int(sys.argv[1]),int(sys.argv[2])
    Be=basis(dE,"even"); Me=mats(Be); Bo=basis(dO,"odd"); Mo=mats(Bo); print("basis sizes",len(Be),len(Bo),flush=True)
    pi=De('3.14159265358979323846264338327950288419716939937510582097494')
    def coss(x): # cos for Decimal
        t=De(1); s=De(1); n=0
        while abs(t)>De('1e-68'): n+=2; t*=-x*x/(n*(n-1)); s+=t
        return s
    for g2 in (8.0,4.0,2.0,1.5,1.0,0.7,0.5):
        e0,x,neg=low(*Me,g2,0.0); e1,xo,_=low(*Mo,g2,0.0)
        lam=2*(e1-e0)/De(repr(g2))
        def Om(th): # flat circle U=exp(th T3), V=1
            c=coss(th/2); return sum((De(k.numerator)/De(k.denominator))*x[n]*c**(m[0]+m[2]) for n,P in enumerate(Be) for m,k in P.items())
        if Om(De(0))<0: x=[-v for v in x]   # overall sign of the eigenvector
        assert all(Om(pi*De(k)/De(40))>0 for k in range(41)), 'truncated ground state not positive on the circle'
        h=De('1e-8'); out=[]
        for f in (0,0.25,0.5,0.75,1.0):
            th=pi*De(repr(f)); a,b,c_=Om(th-h),Om(th),Om(th+h)
            if min(a,b,c_)<=0: out.append(float("nan")); continue
            l2=(a.ln()+c_.ln()-2*b.ln())/(h*h); out.append(float(De('0.5')-2*l2))
        print("g0^2=%.1f  E0=%.6f  lambda(centre-odd)=%.6f | 1/2|c'|^2-2 Hess log Omega(c',c') at holonomy angle 0,pi/4,pi/2,3pi/4,pi: %s | log Om(pi)-log Om(0)=%.3f"%(g2,float(e0),float(lam),["%.3f"%v for v in out],float((Om(pi)/Om(De(0))).ln()) if Om(pi)>0 else float("nan")),flush=True)
