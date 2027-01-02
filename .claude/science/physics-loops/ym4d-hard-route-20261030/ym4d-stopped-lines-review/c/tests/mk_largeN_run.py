import sys, numpy as np
sys.path.insert(0,'work/tests')
from scipy.optimize import brentq, minimize
from scipy.interpolate import CubicSpline
def modes(L):
    k=2*np.pi*np.arange(L)/L; c=np.cos(k); return (c[:,None]+c[None,:]).ravel()
S={}
def solve(L,kap):
    if L not in S: S[L]=modes(L)
    s=S[L]; e=2*kap*(2-s)
    g=lambda lx: np.mean(1/(np.exp(lx)+e))-1.0
    lx=brentq(g,-60,5,xtol=1e-14,rtol=1e-14,maxiter=400); x=np.exp(lx)
    D=x+e; return x,np.mean((s/2)/D),D
def F(L,h,dh,linear=None):
    V=L*L
    if linear is not None:
        kap=linear; x,c,D=solve(L,kap); return V*0+2*V*(h(c)-kap*c)+0.5*V*(4*kap+x)-0.5*np.sum(np.log(D)),c
    f=lambda c: solve(L,max(dh(c),1e-10))[1]-c
    if L==1:
        kap=dh(1-1e-9); return 2*h(1-1e-9)+0.5,1.0
    cs=np.concatenate([np.geomspace(1e-9,0.01,40)[:-1],np.linspace(0.01,0.9995,170)]); fv=[f(c) for c in cs]; best=None;n=0
    for i in range(len(cs)-1):
        if fv[i]*fv[i+1]<=0:
            c=brentq(f,cs[i],cs[i+1],xtol=1e-14,rtol=1e-13); kap=dh(c); x,cc,D=solve(L,kap); n+=1
            val=2*V*(h(c)-kap*c)+0.5*V*(4*kap+x)-0.5*np.sum(np.log(D))
            if best is None or val>best[0]: best=(val,c)
    if n!=1: print("   number of saddles",n,"L",L)
    return best
grid=np.concatenate([np.linspace(-0.6,0.9,151)[:-1],0.9+0.1*(1-np.exp(-np.linspace(0,9,60)))])
grid=np.unique(np.clip(grid,-0.6,0.99999))
def series(h1,h2):
    out=[]; x0=np.array([1.0,1.0])
    for cp in grid[::-1]:
        def obj(z):
            ca,cb=np.tanh(z); p=1-(ca*ca+cb*cb-2*ca*cb*cp)/(1-cp*cp)
            return 1e6 if p<=0 else -(h1(ca)+h2(cb)+0.5*np.log(p))
        best=None
        for st in (x0,np.array([0.05,0.05]),np.array([0.4,0.4])):
            r=minimize(obj,st,method='Nelder-Mead',options=dict(xatol=1e-10,fatol=1e-15,maxiter=6000,maxfev=12000))
            if best is None or r.fun<best.fun: best=r
        x0=best.x; out.append(-best.fun)
    return CubicSpline(grid,np.array(out[::-1]))
def image(h,dh,b):
    hb=lambda c: b*h(c)
    if b==2:   # one interior site, symmetric saddle
        v=[]
        for cp in grid:
            cm=np.sqrt((1+cp)/2)
            ob=lambda c:-(2*hb(c)+0.5*np.log(max(1-2*c*c/(1+cp),1e-300)))
            cc=np.linspace(-cm*0.999,cm*0.999999,4001); i=int(np.argmin([ob(c) for c in cc])); lo=cc[max(i-1,0)]; hi=cc[min(i+1,4000)]
            from scipy.optimize import minimize_scalar
            r=minimize_scalar(ob,bounds=(lo,hi),method='bounded',options=dict(xatol=1e-13)); v.append(-r.fun)
        sp=CubicSpline(grid,np.array(v))
    else:
        cur=hb
        for _ in range(b-1): cur=series(cur,hb)
        sp=cur
    return sp,sp.derivative()
def Delta(L,h,dh,linear=None): return 4*F(L,h,dh,linear)[0]-F(2*L,h,dh,linear)[0]
if __name__=="__main__":
    b=int(sys.argv[1]); Ds=[int(x) for x in sys.argv[2].split(',')]; betas=[float(x) for x in sys.argv[3].split(',')]
    for be in betas:
        h=lambda c: be*c; dh=lambda c: be
        h1,dh1=image(h,dh,b)
        for D in Ds:
            A=Delta(b*D,h,dh,be); B=Delta(D,h1,dh1)
            print("b %d D %2d beta/N %.3f  Delta[h](bD) %.6e  Delta[R h](D) %.6e  diff %.3e  %s"%(b,D,be,A,B,B-A,"ok" if B>=A else "VIOLATED"),flush=True)
