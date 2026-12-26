# robustness of scratch/zero_angle.py: other interpolations of log(a sqrt sigma), reading errors
import numpy as np, math
B=np.array([1.88,2.1768,2.2986,2.3714,2.427,2.452,2.509,2.60,2.65,2.70,2.75,2.80]); A=np.array([.773,.5149,.36590,.28779,.23750,.21791,.17857,.13279,.11342,.09698,.08375,.07242])
z={4:complex(2.197,.1503),6:complex(2.313,.1255)}
rng=np.random.default_rng(1)
def fit(deg,first,m=None):
    b=B[first:]; a=np.log(A[first:]); X=np.stack([(b-2.45)**k for k in range(deg+1)],1); c=np.linalg.lstsq(X,a,rcond=None)[0]
    return c,np.abs(X@c-a).max()
def f(c,b): return sum(ck*(b-2.45)**k for k,ck in enumerate(c))
for first in (0,1):
    for deg in (2,3,4,5,6):
        c,res=fit(deg,first); s='points from %.2f, degree %d, worst residual %.4f: '%(B[first],deg,res)
        for L in (4,6):
            w=math.log(L)+f(c,z[L]); s+=' L=%d |x0|=%.3f arg=%.3f'%(L,math.exp(w.real),w.imag)
        print(s)
c,_=fit(4,1); O=[]
for _ in range(4000):
    r=[]
    for L,(sr,si) in ((4,(.004,.005)),(6,(.003,.004))):
        w=math.log(L)+f(c,z[L]+complex(rng.normal(0,sr),rng.normal(0,si))); r+=[math.exp(w.real),w.imag]
    O.append(r)
O=np.array(O); print('with reading and statistical errors: |x0| %.3f(%.3f) %.3f(%.3f)  arg %.3f(%.3f) %.3f(%.3f)'%(O[:,0].mean(),O[:,0].std(),O[:,2].mean(),O[:,2].std(),O[:,1].mean(),O[:,1].std(),O[:,3].mean(),O[:,3].std()))
# what the L = 6 zero would have been if the 4^4 zero scaled: position predicted from L = 4 alone, no information from L = 6
w=math.log(4)+f(c,z[4]); b=complex(2.31,.13)
d=lambda b: sum(k*ck*(b-2.45)**(k-1) for k,ck in enumerate(c) if k)
for _ in range(50): b-=(math.log(6)+f(c,b)-w)/d(b)
print('L = 6 predicted from L = 4: %.3f + %.4f i ; read off: 2.313 + .1255 i'%(b.real,b.imag))
