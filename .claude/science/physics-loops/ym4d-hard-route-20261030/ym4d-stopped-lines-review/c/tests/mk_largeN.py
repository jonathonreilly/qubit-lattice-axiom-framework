# Decimation inequality in the 2D O(N) model at N = infinity (exact saddle point on finite tori).
# Bond weight exp(N h(S.S')).  F_L[h] = lim (1/N) log Z on the L x L torus.  Delta_L = 4 F_L - F_2L.
# One step: h -> b h (bond moving, d = 2), then b bonds in series.  Test: Delta_{bD}[h] <= Delta_D[R_b h].
import numpy as np, sys
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
def khat(L):
    k=2*np.pi*np.arange(L)/L; c=np.cos(k); return (c[:,None]+c[None,:]).ravel()   # cos k1 + cos k2
def torus(L,h,dh,cmin=1e-9,cmax=1-1e-12):
    s=khat(L)
    # for given kappa solve sum 1/(m-2 kappa s)/L^2 = 1 for m > 4 kappa ; return c(kappa), logdet part
    def solve(kap):
        g=lambda x: np.mean(1/(x+2*kap*(2-s)))-1.0     # m = 4 kappa + x
        lo=1.0/len(s)*0.5; hi=2.0+0*kap
        lo=1e-14; 
        while g(hi)>0: hi*=2
        x=brentq(g,lo,hi,xtol=1e-16,rtol=1e-14,maxiter=500)
        D=x+2*kap*(2-s); c=np.mean((s/2)/D); return x,c,D
    # self-consistency kappa = h'(c)
    f=lambda c: solve(max(dh(c),1e-12))[1]-c
    # start from fixed point by bracketing on a grid (choose the solution of largest F)
    cs=np.linspace(1e-6,1-1e-6,400); 
    sols=[]
    fv=np.array([f(c) for c in cs]) if NONLIN else None
    if NONLIN:
        for i in range(len(cs)-1):
            if fv[i]==0 or fv[i]*fv[i+1]<0: sols.append(brentq(f,cs[i],cs[i+1],xtol=1e-15,rtol=1e-14))
    else:
        sols=[solve(dh(0.5))[1]]
    best=None
    for c in sols:
        kap=dh(c); x,cc,D=solve(kap); m=4*kap+x; V=len(s)
        F=2*V*(h(c)-kap*c)+0.5*V*m-0.5*np.sum(np.log(D))
        if best is None or F>best[0]: best=(F,c,kap,x)
    return best
def series(h1,h2,grid):
    # convolution of two bonds at N = infinity: max over (ca,cb) of h1(ca)+h2(cb)+ (1/2) log perp
    out=[]
    from scipy.optimize import minimize
    x0=np.array([0.5,0.5])
    for cp in grid[::-1]:
        def obj(z):
            ca,cb=np.tanh(z); p=1-(ca*ca+cb*cb-2*ca*cb*cp)/(1-cp*cp)
            if p<=0: return 1e6
            return -(h1(ca)+h2(cb)+0.5*np.log(p))
        best=None
        for st in (np.arctanh(np.clip(x0,-.999999,.999999)),np.array([0.1,0.1]),np.array([1.5,1.5])):
            r=minimize(obj,st,method='Nelder-Mead',options=dict(xatol=1e-11,fatol=1e-14,maxiter=4000,maxfev=8000))
            if best is None or r.fun<best.fun: best=r
        x0=np.tanh(best.x); out.append(-best.fun)
    return np.array(out[::-1])
def image_linear(beta,b,grid):
    # h = beta c ; moved: b beta c ; b bonds in series
    lin=lambda c: b*beta*c
    h=lin
    for _ in range(b-1):
        v=series(h,lin,grid); sp=CubicSpline(grid,v); h=sp
    return sp
if __name__=="__main__":
    pass
