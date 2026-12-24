# Exact test of Remark 1.6 and of the sharpness example of C.0 on solvable models.
#  (1) 2D SU(2) (only beta_01 != 0): Z(N) = c^{|N|}(1+sum r_j^A)^{|Y|}, r(N)=|Y| log(1+sum_j r_j^A), f = -log c.
#  (2) Ising model on an a x b torus (Kaufman), as a stand-in for a system with positive transfer operators.
# Checked: r(E_iN) = 2r(N)-d_i(N); r(2^k n) <= 2 delta_k with delta_k = 0.6(8.2 eps(2^{k-1}n))^2; eps(n) <= 2^d r(n);
#          sigma_01 -> -log r_{1/2}.
from math import log,exp,lgamma,log1p,sqrt,cosh,sinh,tanh,acosh,pi,cos
def I(nu,x):   # modified Bessel, integer nu, by series in log form
    s=0.0; k=0; L=None
    terms=[]
    for k in range(0,int(4*x)+200):
        terms.append((2*k+nu)*log(x/2)-lgamma(k+1)-lgamma(k+nu+1))
    m=max(terms); return m+log(sum(exp(t-m) for t in terms))
def rj(beta,jmax=60):
    l1=I(1,beta); return [exp(I(n+1,beta)-l1) for n in range(1,jmax)]   # n=2j
def r2d(rs,A): return log1p(sum(x**A for x in rs))
bad=0; n=0
print("sharpness example")
for beta in (0.5,1,2,4,8,16):
    rs=rj(beta); st=-log(rs[0]); row=[]
    for m in (2,4,8,16,32,64):
        # test box (m,m,1,1): directions 0,1 bracket: |Y|=4, area 2m^2 ; directions 2,3: 0
        A=2*m*m; x=A*log(rs[0])          # log of r_{1/2}^A ; for tiny eps use log eps = log 8 + x + O(tiny)
        eps=4*(2*r2d(rs,A)-r2d(rs,2*A)) if x>-600 else 0.0
        leps=log(eps) if eps>0 else log(8)+x
        if leps<=log(0.01):
            sig=(-log(50)-leps)/A; row.append("%d:%.4f"%(m,sig)); n+=1
            if sig>st*(1+1e-12): bad+=1; print("VIOLATION",beta,m,sig,st)
            lead=8*rs[0]**(2*m*m)
            if 0<eps<1e-4 and abs(eps/lead-1)>0.02: bad+=1; print("leading form off",beta,m,eps,lead)
    print("beta",beta,"exact",round(st,4),row)
print("Remark 1.6, 2D gauge theory times transverse copies")
for beta in (0.5,1,2,4,8):
    rs=rj(beta)
    def r(N): return N[2]*N[3]*r2d(rs,N[0]*N[1])
    def d(i,N):
        M=list(N); M[i]*=2; return 2*r(N)-r(M)
    def eps(nn):
        v=[]
        for i in range(4):
            N=[2*x for x in nn]; N[i]=nn[i]; v.append(d(i,N))
        return max(v)
    for nn in ((1,1,1,1),(2,2,1,1),(3,2,1,2),(4,4,1,1),(4,4,4,4),(8,8,2,2),(2,8,1,3)):
        e0=eps(nn)
        n+=1
        if e0>16*r(nn)*(1+1e-9)+1e-15: bad+=1; print("eps<=2^d r fails",beta,nn)
        if e0<=0.01:
            for k in range(1,6):
                nk=[x*2**k for x in nn]; nk1=[x*2**(k-1) for x in nn]
                dk=0.6*(8.2*eps(nk1))**2; n+=1
                if r(nk)>2*dk*(1+1e-9)+1e-300: bad+=1; print("r<=2 delta fails",beta,nn,k,r(nk),dk)
print("cases",n,"violations",bad)
# Ising
def lnZ(a,b,K):   # Kaufman's formula, a x b torus
    def g(q): 
        c=cosh(2*K)*cosh(2*K)/sinh(2*K)-cos(pi*q/a)
        return acosh(max(1.0,c))
    g0=2*K+log(tanh(K))
    G=[g(q) for q in range(2*a)]; G[0]=g0
    def lc(x): x=abs(x); return x+log1p(exp(-2*x))
    def ls(x):
        s=1 if x>0 else -1; x=abs(x)
        return s,(x+log(-(__import__('math').expm1(-2*x))) if x>0 else float('-inf'))
    base=a*b/2*log(2*sinh(2*K))-log(2)
    t=[]
    t.append((1,sum(lc(b/2*G[2*q+1]) for q in range(a))))
    t.append((1,sum(ls(b/2*G[2*q+1])[1] for q in range(a))))
    t.append((1,sum(lc(b/2*G[2*q]) for q in range(a))))
    s=1; u=0
    for q in range(a):
        sg,x=ls(b/2*G[2*q]); s*=sg; u+=x
    t.append((s,u))
    m=max(x for _,x in t)
    return base+m+log(sum(s*exp(x-m) for s,x in t))
import itertools
def brute(a,b,K):
    tot=0
    for c in itertools.product((1,-1),repeat=a*b):
        e=sum(c[i*b+j]*(c[((i+1)%a)*b+j]+c[i*b+(j+1)%b]) for i in range(a) for j in range(b)); tot+=exp(K*e)
    return log(tot)
for K in (0.2,0.3,0.6): assert abs(brute(3,4,K)-lnZ(3,4,K))<1e-9,(brute(3,4,K),lnZ(3,4,K))
def finf(K,M=4000):
    # free energy per site by the exact integral (midpoint rule)
    s=0; k=2*sinh(2*K)/cosh(2*K)**2
    for i in range(M):
        th=(i+0.5)*pi/M/2*1.0
        s+=log(0.5*(1+sqrt(max(0,1-k*k*__import__('math').sin(th)**2))))
    return log(2*cosh(2*K))+s/M/2*1.0*1.0*1.0
for K in (0.2,0.3,0.35,0.6,0.8):
    f=finf(K)
    out=[]
    for m in (4,8,16,32):
        r=lnZ(m,m,K)-f*m*m; 
        e=2*(lnZ(m,2*m,K))-lnZ(2*m,2*m,K); out.append((m,"%.3e"%r,"%.3e"%e)); 
        if e>4*r+1e-9: print("eps<=4r fails",K,m,e,r)
    print("Ising K",K,out,"log 2 = 0.6931" if K>0.4407 else "")
