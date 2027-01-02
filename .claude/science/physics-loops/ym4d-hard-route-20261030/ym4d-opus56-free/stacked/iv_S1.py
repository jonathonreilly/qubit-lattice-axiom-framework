# Computer-assisted bound for K_{N,1} (Theorem E, S = 1). Every number printed as a bound is a rigorous enclosure, assuming that numpy's
# exp/log/sqrt/sin have a relative error below 1e-13 (every elementary value is widened by REL = 1e-12 below).
#   K_{N,1} = (N^3/(2 pi^2)) int_{[-pi,pi]^3} F(omega(a)) d^3a,  F = pi (T1 - T2 + T3 - T4),  X = N omega, tau = 2N tanh(omega/2), C = cosh X, s = sinh X,
#   T1 = tau^2 (2C^2-2C+1)/(8 s^5), T2 = 9C/(8 s^3), T3 = 3 tau (2C^2+1)/(4 s^4), T4 = tau^2 C (2C^2+3)/(4 s^5).
# Step 1: fine cells in omega (ratio q); numerators and denominators are increasing in omega, so end points give the enclosure of each T.
# Step 2: cells in a = pi u (1,v,z), 0<=u,v,z<=1, u graded; kappa^2 is increasing in u, v, z, so end points give the omega-range; F is enclosed by the max/min over that range.
# Step 3: |a| < delta: |F| <= 160/X for X <= 1 (Schwarz lemma, see the text), omega >= 0.9 |a|.
import numpy as np, sys
REL=1e-12
def run(N,q=1.00004,nu=500,nv=60,du=2e-4):
    om0=1.8*np.arcsinh(np.sin(np.pi*du/2)); om1=2*np.arcsinh(np.sqrt(12.)/2)*1.001
    m=int(np.log(om1/om0)/np.log(q))+2; g=om0*q**np.arange(m+1)
    up=lambda x: x*(1+REL); dn=lambda x: x*(1-REL)
    X=N*g; C=np.cosh(X); s=np.sinh(X); t=2*N*np.tanh(g/2); a,b=slice(0,-1),slice(1,None)
    n1=t*t*(2*C*C-2*C+1)/8; n2=9*C/8; n3=.75*t*(2*C*C+1); n4=t*t*C*(2*C*C+3)/4
    U=lambda n,k: up(up(n[b])/dn(s[a]**k)); L=lambda n,k: dn(dn(n[a])/up(s[b]**k))
    hi=np.pi*(U(n1,5)-L(n2,3)+U(n3,4)-L(n4,5)); lo=np.pi*(L(n1,5)-U(n2,3)+L(n3,4)-U(n4,5)); hi=hi+abs(hi)*REL; lo=lo-abs(lo)*REL
    # sparse tables for range maximum/minimum
    TH=[hi]; TL=[lo]; k=1
    while 2*k<=len(hi):
        TH.append(np.maximum(TH[-1][:-k],TH[-1][k:])); TL.append(np.minimum(TL[-1][:-k],TL[-1][k:])); k*=2
    def rng(i,j):       # cells i..j inclusive
        l=np.floor(np.log2(j-i+1)).astype(int); A=np.empty(i.shape); B=np.empty(i.shape)
        for lv in np.unique(l):
            w=l==lv; A[w]=np.maximum(TH[lv][i[w]],TH[lv][j[w]-2**lv+1]); B[w]=np.minimum(TL[lv][i[w]],TL[lv][j[w]-2**lv+1])
        return B,A
    u=du*(1/du)**(np.arange(nu+1)/nu); u[-1]=1.; v=np.arange(nv+1)/nv; Kh=Kl=0.
    S=lambda x: 4*np.sin(np.pi*x/2)**2
    V0,Z0=np.meshgrid(v[:-1],v[:-1],indexing='ij'); V1,Z1=np.meshgrid(v[1:],v[1:],indexing='ij')
    for u0,u1 in zip(u[:-1],u[1:]):
        k0=dn(S(u0)+S(u0*V0)+S(u0*Z0)); k1=up(S(u1)+S(u1*V1)+S(u1*Z1))
        w0=dn(2*np.arcsinh(np.sqrt(k0)/2)); w1=up(2*np.arcsinh(np.sqrt(k1)/2))
        i=np.searchsorted(g,w0,side='right')-1; j=np.searchsorted(g,w1,side='left')-1; assert i.min()>=0 and j.max()<len(hi)
        B,A=rng(i,j); vol=np.pi**3*(u1**3-u0**3)/3/nv**2; Kh+=(A.sum()+abs(A).sum()*1e-9)*vol; Kl+=(B.sum()-abs(B).sum()*1e-9)*vol
    pre=8*3*N**3/(2*np.pi**2); R=np.pi*du*np.sqrt(3); core=(N**3/(2*np.pi**2))*160/(N*.9)*2*np.pi*R*R   # region u < du lies in |a| < R
    return pre*Kl-core,pre*Kh+core,core,len(hi)
for N in (3,5,7,9,11,13,15):
    l,h,c,m=run(N); print("N=%2d   %.4f <= K_{N,1} <= %.4f    (region |a|<delta: +-%.4f, %d fine cells)"%(N,l,h,c,m),flush=True)
