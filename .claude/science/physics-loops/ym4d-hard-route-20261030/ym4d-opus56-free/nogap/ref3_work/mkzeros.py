# zeros of the normalisation integrals a_0^(k)(beta) of the MK recursion (= zeros of the partition function of the hierarchical lattice of size 2^(k+1))
import numpy as np, math, sys, warnings
warnings.filterwarnings('ignore')
N=256; t=(np.arange(N)+0.5)*np.pi/N; nmax=64; n=np.arange(1,nmax+1)
S=np.sin(np.outer(t,n)); st=np.sin(t); Sinv=(2.0/N)*S.T
def a0(z,k):
    F=np.exp(z[None,:]*(np.cos(t)[:,None]-1))
    for i in range(k+1):
        G=F**4; a=(Sinv@(G*st[:,None]))/n[:,None]
        if i==k: return a[0]
        c=(a/a[0])**4; F=(S@(n[:,None]*c))/st[:,None]
C=2.72
for k in (6,8,10,12):
    xc=(k+1)*math.log(2)/C      # crossover x~1 lies near here plus a constant
    zs=(np.arange(xc-0.6,xc+0.9,0.03)[:,None]+1j*np.arange(0.24,0.36,0.03)[None,:]).ravel()
    for it in range(18):
        h=1e-6; f=a0(zs,k); d=(a0(zs+h,k)-a0(zs-h,k))/(2*h); s=f/d
        s=np.where(np.abs(s)>0.01,0.01*s/np.abs(s),s); zs=zs-s
    f=a0(zs,k); d=(a0(zs+1e-6,k)-a0(zs-1e-6,k))/2e-6
    ok=np.isfinite(f)&(np.abs(f/d)<1e-7)&(np.abs(f)<1e-5)&(zs.imag>0.05)&(zs.imag<0.6)
    r=np.unique(np.round(zs[ok],4)); r=r[np.argsort(r.imag)]
    print('size 2^%d: %d distinct zeros found; lowest:'%(k+1,len(r)),' '.join('%.3f%+.4fi'%(q.real,q.imag) for q in r[:7])); sys.stdout.flush()
print('pi/(4C)=%.4f, needed by (b): pi/(3C)=%.4f, claimed pi/(2C)=%.4f'%(math.pi/4/C,math.pi/3/C,math.pi/2/C))
