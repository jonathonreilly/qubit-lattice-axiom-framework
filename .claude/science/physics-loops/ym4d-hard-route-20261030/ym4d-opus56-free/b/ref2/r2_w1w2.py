# Referee 2: attempts to break Lemma W1 / W2 with exact symmetric two-axis systems G(x,y)=sum_i mu_i(y)^x (integer multiplicities, simple top).
#  (A) random N-state spin models on the x*y torus: pair weight W(a,b) (positive entries, positive definite, same in both directions), site weight h(a).
#  (B) sums of area laws G = sum_j a_j^{xy} (2D gauge theory type), products with free bosons, q^x+q^y type sums.
import numpy as np, math, itertools, sys
rng=np.random.default_rng(7)
def spec(W,h,y):
    N=len(h); n=N**y
    # kernel: T(s,s') = sqrt(B(s)) prod W(s_i,s'_i) sqrt(B(s')),  B = prod h(s_i) W(s_i,s_{i+1})
    idx=np.array(np.unravel_index(np.arange(n),(N,)*y)); b=np.ones(n)
    for i in range(y): b*=h[idx[i]]*W[idx[i],idx[(i+1)%y]]
    K=np.ones((1,1))
    for i in range(y): K=np.kron(K,W)
    r=np.sqrt(b); return np.sort(np.linalg.eigvalsh(r[:,None]*K*r[None,:]))[::-1]
def Sx(mu,x): w=np.clip(mu/mu[0],0,None); return float((w[1:]**x).sum())
def test(W,h,D,ymax):
    S={y:spec(W,h,y) for y in range(D,ymax+1)}
    f=lambda x,y: x*math.log(S[y][0])+math.log1p(Sx(S[y],x))
    sym=max(abs(f(x,y)-f(y,x)) for x in range(D,ymax+1) for y in range(D,ymax+1))
    s0=Sx(S[2*D],D); out={"s0":s0,"sym":sym}
    if s0<=1/40:
        s4=Sx(S[4*D],D) if 4*D<=ymax else float('nan'); s1=Sx(S[4*D],2*D) if 4*D<=ymax else float('nan')
        out["r1"]=s4/s0; out["r2"]=s1/s0**2
        out["r3"]=max(Sx(S[M],D)/s0 for M in range(2*D,min(4*D-1,ymax)+1))
        gaps=[math.log(S[M][0]/max(S[M][1],1e-300)) for M in range(2*D,ymax+1)]
        out["gap/bound"]=min(gaps)/(math.log(1/(18*s0))/D)
        out["ok"]=(not s4>4.21*s0*(1+1e-9)) and (not s1>18*s0**2*(1+1e-9)) and out["r3"]<=4.2 and out["gap/bound"]>=1-1e-9
    return out
def rndmodel(N,scale):
    # W = exp of a small symmetric form made positive definite: W = 1 + sum_k c_k v_k v_k^T with entries kept positive
    V=rng.normal(size=(N,N))*scale; W=np.ones((N,N))+V@V.T
    if W.min()<=0: W=W-W.min()+0.05   # shift by a constant keeps positivity of entries; positive definiteness re-checked
    if np.linalg.eigvalsh(W)[0]<0: return None
    return W/W.max(),np.exp(rng.normal(size=N)*scale)
stat={}
for (N,D,ymax,cnt) in ((2,2,8,400),(3,2,7,120),(2,3,10,120),(4,2,5,60)):
    used=bad=tried=0; R=[0,0,0]; g=9; worstsym=0
    while used<cnt and tried<60*cnt:
        tried+=1; m=rndmodel(N,math.exp(rng.uniform(-2.5,0.5)))
        if m is None: continue
        # cheap pre-screen on s0
        s0=Sx(spec(m[0],m[1],2*D),D)
        if not (1e-9<s0<=1/40) : continue
        o=test(m[0],m[1],D,ymax); used+=1; bad+=not o["ok"]; worstsym=max(worstsym,o["sym"])
        R[0]=max(R[0],np.nan_to_num(o["r1"])); R[1]=max(R[1],np.nan_to_num(o["r2"])); R[2]=max(R[2],o["r3"]); g=min(g,o["gap/bound"])
    print("spin models N=%d D=%d sizes<=%d: %d with s0<=1/40, violations %d; max s(D;4D)/s0=%.3f (<=4.21), max s(2D;4D)/s0^2=%.3f (<=18), max s(D;M)/s0=%.3f (<=4.2), min gap/bound=%.3f, symmetry %.0e"%(N,D,ymax,used,bad,R[0],R[1],R[2],g,worstsym))
# (B) exact infinite families: spectrum given as list of (log mu, multiplicity) for every y
def fam_area(coefs):    # G = sum_j m_j a_j^{xy}, a_0=1
    return lambda x,y: math.fsum(m*a**(x*y) for m,a in coefs)
bad=used=0; R=[0,0]
for t in range(20000):
    k=rng.integers(1,6); c=[(1,1.0)]+[(int(rng.integers(1,2000)),float(math.exp(-rng.uniform(0.001,1.0)))) for _ in range(k)]
    D=int(rng.integers(3,9)); s=lambda x,y: math.fsum(m*a**(x*y) for m,a in c[1:])   # excited part only (a_0=1)
    s0=s(D,2*D)
    if not 1e-60<s0<=1/40: continue
    used+=1; R[0]=max(R[0],s(D,4*D)/s0); R[1]=max(R[1],s(2*D,4*D)/s0**2)
    bad+= s(D,4*D)>4.21*s0 or s(2*D,4*D)>18*s0**2 or any(s(D,M)>4.2*s0 for M in range(2*D,4*D)) or any(max(a for m,a in c[1:])**M>(18*s0)**(1/D) for M in (2*D,3*D,7*D))
print("area-law families: used",used,"violations",bad,"max ratios",R)
for q in (2,3,5):
    print("q^x+q^y, q=%d: s(D;2D) for D=3..6:"%q,[q**D for D in range(3,7)],"(gap log q for every y; hypothesis fails)")
