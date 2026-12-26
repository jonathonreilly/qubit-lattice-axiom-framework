# Referee 3: cosh effective masses with block jackknife from r3_mc output
import sys, math, numpy as np
def cosh_mass(c0,c1,t,T):
    # solve C(t)/C(t+1) = cosh(m(T/2-t))/cosh(m(T/2-t-1))
    r=c0/c1
    if not (r>1): return float('nan')
    lo,hi=1e-9,20.0
    f=lambda m: math.log(math.cosh(m*(T/2-t))) - math.log(math.cosh(m*(T/2-t-1))) if m*T<600 else m
    for _ in range(200):
        mid=.5*(lo+hi)
        if f(mid)<math.log(r): lo=mid
        else: hi=mid
    return .5*(lo+hi)
for fn in sys.argv[1:]:
    hdr=open(fn).readline().split()
    T=int(hdr[hdr.index('T')+1]); n1=int(hdr[hdr.index('n1')+1])
    d=np.loadtxt(fn)
    if d.ndim==1: d=d[None,:]
    B=len(d)
    def jk(f):
        full=f(d.mean(0)); js=np.array([f(np.delete(d,i,0).mean(0)) for i in range(B)])
        return full, np.sqrt((B-1)/B*((js-js.mean(0))**2).sum(0))
    print(fn.split('/')[-1],'|',' '.join(hdr[1:]),'| blocks',B)
    for name,col in (('plaq',1),('plaq12',2),('<Q^2>',3),('m2',4)):
        a,e=jk(lambda x: x[col]); print('   %-6s %.6f +- %.6f'%(name,a,e))
    half=T//2
    a,e=jk(lambda x: np.array([cosh_mass(x[5+t],x[6+t],t,T) for t in range(half-1)]))
    print('   cosh  m(t->t+1):',' '.join('%.4f(%.4f)'%(u,w) for u,w in zip(a[:8],e[:8])))
    print('   n1*cosh m      :',' '.join('%.3f(%.3f)'%(u*n1,w*n1) for u,w in zip(a[:8],e[:8])))
    a,e=jk(lambda x: np.array([math.log(x[5+t]/x[6+t]) if x[5+t]/x[6+t]>0 else float('nan') for t in range(half-1)]))
    print('   log   m(t->t+1):',' '.join('%.4f(%.4f)'%(u,w) for u,w in zip(a[:8],e[:8])))
