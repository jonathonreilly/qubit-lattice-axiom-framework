# NOTE: scan steps over the thin boundary curve; only classify() is used, by mk3.py.
# finer scan of the confining basin of the MK recursion over one log-period (Delta beta = log2/C ~ .254), several Re beta at once
import numpy as np, math
N=512; t=(np.arange(N)+0.5)*np.pi/N; nmax=100; n=np.arange(1,nmax+1)
S=np.sin(np.outer(t,n)); st=np.sin(t); Sinv=(2.0/N)*S.T
def classify(z,kmax=40):
    # returns array: 1 confined, 0 not (within kmax) ; and Re sigma
    z=np.asarray(z).ravel(); m=len(z)
    F=np.exp(z[None,:]*(np.cos(t)[:,None]-1)); out=np.zeros(m,int); sig=np.full(m,np.nan); act=np.arange(m)
    for k in range(kmax):
        G=(F/np.max(np.abs(F),axis=0))**4
        a=(Sinv@(G*st[:,None]))/n[:,None]
        c=(a/a[0])**4
        x=np.abs(c[1]); good=(x<1e-9)&(np.max(np.abs(c[2:]),axis=0)<1e-5)
        out[act[good]]=1; sig[act[good]]=(-np.log(x[good])-(4/3)*math.log(4))/4.0**(k+1)
        bad=~np.isfinite(x)|(np.max(np.abs(c),axis=0)>1e8)
        keep=~good&~bad
        act=act[keep]; c=c[:,keep]
        if len(act)==0: break
        F=(S@(n[:,None]*c))/st[:,None]
    return out,sig
ys=np.arange(0.0,0.7001,0.004)
print('Re beta, first Im beta that is not in the basin, number of non-basin points below .45')
best=9
for x in np.arange(4.00,4.27,0.01):
    o,s=classify(x+1j*ys)
    bad=np.nonzero(o==0)[0]
    f=ys[bad[0]] if len(bad) else None
    best=min(best,f if f is not None else 9)
    print('  %.2f   %s   %d'%(x,('%.3f'%f) if f is not None else 'none',int(((o==0)&(ys<.45)).sum())))
print('minimum over one period:',best,'  bound pi/(4C) with C=2.7239..2.7296:',math.pi/4/2.7239)
