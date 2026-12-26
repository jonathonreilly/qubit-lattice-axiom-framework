# The same random families as test_angle.py, at 80 digits (mpmath). GUIDE.
import numpy as np, mpmath as mp
mp.mp.dps=80
rng=np.random.default_rng(1); n=bad=0; best=mp.mpf(0); small=0
def one(T,H,D):
    m=T.rows; w,U=mp.eigsy(T); M=U.T*H*U
    Z=mp.fsum(x**D for x in w); p=[x**D/Z for x in w]; q=mp.fsum(x*x for x in p); k=[D*M[i,i]/w[i] for i in range(m)]
    c=mp.fsum(p[i]*k[i] for i in range(m))/D
    dd=2*(c*D-mp.fsum(p[i]**2*k[i] for i in range(m))/q)
    tan=mp.sqrt(mp.fsum(p[i]*p[j] for i in range(m) for j in range(m) if i!=j)/q)  # tan^2 = 1/q-1
    dth=dd/(2*tan); a=D//2-1
    C=mp.fsum((w[i]*w[j])**a*(M[i,j]-(c*w[i] if i==j else 0))**2 for i in range(m) for j in range(m))/Z
    return abs(dth)/(D*mp.sqrt(C)),1-q
for _ in range(4000):
    m=int(rng.integers(2,9)); G=rng.normal(size=(m,m)); H=rng.normal(size=(m,m))*rng.choice([.1,1,10]); D=2*int(rng.integers(1,8))
    G=mp.matrix(G.tolist()); H=mp.matrix(H.tolist()); r,e=one(G*G.T+mp.mpf('1e-3')*mp.eye(m),(H+H.T),D); n+=1; best=max(best,r); bad+=r>1; small+=e<mp.mpf('1e-13')
print("families",n,"violations",bad,"largest ratio",mp.nstr(best,8),"cases with 1-q below 1e-13:",small)
