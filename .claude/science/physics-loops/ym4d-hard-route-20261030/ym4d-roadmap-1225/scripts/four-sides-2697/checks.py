import numpy as np, math
from scipy.special import ive
# (1) one-plaquette integral of SU(n): c0 = int exp(-(n/lam)|U-1|^2) = e^{-2n^2/lam} sum_q det I_{j-k+q}(2n/lam)
def logc0(n,lam):
    x=2*n/lam; tot=0.0
    J=np.arange(n)[:,None]-np.arange(n)[None,:]
    vals=[]
    for q in range(-40,41):
        s,l=np.linalg.slogdet(ive(np.abs(J+q),x)); vals.append(s*math.exp(l) if l>-700 else 0.0)
    return math.log(sum(vals))         # ive = e^{-x} I, and n*x = 2n^2/lam cancels the prefactor
print("log c0 (exact), bound -(n^2-1)/2 log(1/lam) - .49 n^2, difference >= 0 wanted")
for n in (2,3,4,5,6):
    print(n,[(lam,round(logc0(n,lam),3),round(-(n*n-1)/2*math.log(1/lam)-.49*n*n-logc0(n,lam),3)) for lam in (1.0,0.5,0.2,0.05)])
# (2) 2D Yang-Mills on the torus, SU(n), twist w: Z = sum_r e^{-a C2(r)} e^{2 pi i w |r|/n}, via free fermions
def Z2D(n,a,w,R=None):
    if R is None: R=int(n/2+math.sqrt(2*60/a)+3)
    off=0.5 if n%2==0 else 0.0
    ls=[l+off for l in range(-R,R+1)] if n%2 else [l+0.5 for l in range(-R-1,R+1)]
    # shift so that sums are integers P in a window; dp[count] = array over P
    Pmax=n*n+n+5; size=2*Pmax+1
    twice=2 if n%2==0 else 1
    # use integer variable u = l*twice, sum U = twice*P ; for n even sum of n half-integers is an integer when n even
    scale=twice; M=scale*Pmax; dp=np.zeros((n+1,2*M+1)); dp[0,M]=1.0
    e0=n*(n*n-1)/12.0
    # distribute the vacuum energy over the fermions to avoid underflow
    mu=e0/n
    for l in sorted(ls,key=abs):
        u=int(round(l*scale)); wt=math.exp(-0.5*a*(l*l-mu))
        for c in range(n-1,-1,-1):
            src=dp[c]
            if u>=0: dp[c+1,u:]+=wt*src[:len(src)-u] if u>0 else wt*src
            else: dp[c+1,:u]+=wt*src[-u:]
    tot=0.0
    for P in range(-(n//2),-(n//2)+n):
        tot+=dp[n,M+scale*P]*math.exp(0.5*a*P*P/n)*math.cos(2*math.pi*w*(P)/n)
    return tot
# checks: SU(2) against the explicit sum
for a in (0.3,1.0):
    ex=sum((-1)**(d-1)*math.exp(-a*(d*d-1)/4) for d in range(1,80)); print("SU(2) check",a,Z2D(2,a,1),ex)
def D(n,a,w): return 4*math.log(Z2D(n,a,w))-math.log(Z2D(n,4*a,w))
print("2D: max over area of D_w = 4 log Z_w(A) - log Z_w(4A), and the small-area end -3 log n")
for n in (2,3,4,5,6,7,8,10,12,16,20):
    best=None
    for w in range(1,n//2+1):
        if math.gcd(w,n)!=1: continue
        xs=np.exp(np.linspace(math.log(0.05),math.log(12),45))/n
        v=[]
        for a in xs:
            try: v.append((D(n,a,w),a*n))
            except ValueError: pass
        m=max(v); 
        if w==1: first=m
        if best is None or m<best[0]: best=(m,w)
    print(" n=%d  w=1: max D=%.4f at g^2 n A/2=%.2f ; best w=%d: max D=%.4f at %.2f ; end %.2f"%(n,first[0],first[1],best[1],best[0][0],best[0][1],-3*math.log(n)))
