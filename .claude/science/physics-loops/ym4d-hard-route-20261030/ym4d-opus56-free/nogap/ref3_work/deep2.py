# zeros of the LAST-level integral only (= zeros of Z of the hierarchical lattice of size 2^(k+1)); deep region size > e^(4.0376 Re beta)
import numpy as np, math, warnings
warnings.filterwarnings('ignore')
src=open('mkzeros.py').read().split("C=2.72")[0]; exec(src)
def argcount(k,x1,x2,y1,y2,m=4000):
    # number of zeros minus poles of a0(.,k) in the rectangle, by the argument principle (sanity check of Newton)
    e=[np.linspace(x1+1j*y1,x2+1j*y1,m),np.linspace(x2+1j*y1,x2+1j*y2,m),np.linspace(x2+1j*y2,x1+1j*y2,m),np.linspace(x1+1j*y2,x1+1j*y1,m)]
    f=np.concatenate([a0(q,k) for q in e]); d=np.angle(f[1:]/f[:-1]); return d.sum()/(2*math.pi),np.abs(d).max()
for k in (8,10,12,14):
    lim=(k+1)*math.log(2)/4.0376
    zs=(np.arange(lim-0.55,lim,0.02)[:,None]+1j*np.arange(0.25,0.36,0.01)[None,:]).ravel()
    w=zs.copy(); h=1e-8
    for it in range(60):
        f=a0(w,k); d=(a0(w+h,k)-a0(w-h,k))/(2*h); s=f/d
        cap=2e-3; s=np.where(np.abs(s)>cap,cap*s/np.abs(s),s); w=w-s
    f=a0(w,k); d=(a0(w+h,k)-a0(w-h,k))/(2*h)
    ok=np.isfinite(f)&(np.abs(f/d)<1e-8)&(np.abs(f)<1e-3)&(w.imag>0.05)&(w.imag<0.5)&(w.real<lim)&(w.real>lim-0.6)
    r=np.unique(np.round(w[ok],5)); r=r[np.argsort(r.imag)]
    print('size 2^%d, %.2f < Re beta < %.2f: %d distinct zeros; nearest:'%(k+1,lim-.6,lim,len(r)),' '.join('%.3f%+.4fi'%(q.real,q.imag) for q in r[:6]),'| below .385:',int((r.imag<.385).sum()))
    # nearest zero in each fifth of the interval
    bins=np.linspace(lim-0.6,lim,6); print('    nearest per fifth of the interval:',['%.3f'%min(r.imag[(r.real>=a)&(r.real<b)],default=9) for a,b in zip(bins[:-1],bins[1:])])
print(argcount(6,1.35,1.75,0.02,0.24),argcount(6,1.35,1.75,0.02,0.33))
