import numpy as np, sys, warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'scratch')
from own_zeros import data,Fit,lowest
rng=np.random.default_rng(5)
# narrow windows around the expected zeros, existing data
for L,(lo,hi),degs in ((4,(1.9,2.5),(3,4,5)),(6,(2.1,2.5),(3,4,5,6)),(8,(2.15,2.6),(3,4,5,6)),(12,(2.25,2.66),(3,4,5,6))):
    b,s,e=data(L); k=(b>=lo-1e-9)&(b<=hi+1e-9); b,s,e=b[k],s[k],e[k]
    for deg in degs:
        if len(b)-deg-1<0: continue
        F,z0,zz=lowest(L,deg,b,s,e); B=[]
        for _ in range(16):
            try: B.append(lowest(L,deg,b,F.mean(F.a)+rng.normal(0,e),e)[1])
            except Exception: pass
        B=np.array(B); g=np.isfinite(B.real); B=B[g] if g.any() else np.array([complex(np.nan,np.nan)])
        print('L=%2d [%.2f,%.2f] %2d pts degree %d chi2/dof %6.1f/%d  lowest %.3f + %.4f i   bootstrap Re %.3f(%.3f) Im %.4f(%.4f) [%d of 16]'%(L,lo,hi,len(b),deg,F.chi2,F.dof,z0.real,z0.imag,B.real.mean(),B.real.std(),np.median(B.imag),B.imag.std(),g.sum()),flush=True)
