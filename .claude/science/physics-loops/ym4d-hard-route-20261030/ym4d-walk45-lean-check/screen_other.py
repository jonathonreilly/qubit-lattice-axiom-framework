"""Design-table rows q=27,d=9,r=10 and q=29,d=9,r=10 (non-load-bearing). Labels from the lane's key() hash, re-typed."""
import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"): os.environ[v]="1"
import numpy as np, pickle, math
from fractions import Fraction as Q
import lean_data as L
sel, oth, arcs, rules = pickle.load(open("geom.pkl","rb"))
def key(i, bits):
    limit = (1 << 64) - 1
    x = (i + 23) * 0x94d049bb133111eb & limit
    x = (x ^ (x >> 27)) * 0xbf58476d1ce4e5b9 & limit
    return (x ^ (x >> 31)) % (1 << bits)
def run(q, bits, depth, seed):
    nb = 1 << bits; moves = []
    for a,(rev,jump,l1,s1,l2,s2) in enumerate(rules):
        lab = np.array([key(32*((j+s1)%q)+l1,bits) ^ key(32*((j+s2)%q)+l2,bits) for j in range(q)])
        tgt = (((np.arange(q)+jump)%q)[:,None]*nb + (np.arange(nb)[None,:] ^ lab[:,None])).ravel()
        moves.append((tgt, [6*(rev//6)+i for i in range(6) if 6*(rev//6)+i != rev]))
    V = np.zeros((192, q*nb), dtype=np.uint64); V[seed,0] = 1; out=[]
    for n in range(1, depth+1):
        N = np.zeros_like(V)
        for a,(tgt,succ) in enumerate(moves):
            m = np.zeros(q*nb, dtype=np.uint64); m[tgt] = V[a]
            for b in succ: N[b] += m
        V = N
        if n % 2 == 0:
            row = V[seed].reshape(q,nb)[0]; out.append((int(row[0]), int(row.max())))
    return out
c0,c1 = L.counts[0], L.counts[1]
O = [0]+[4*a[0]+2*b[0] for a,b in zip(c0,c1)]
def Dr(V,r): return 6*5**r+16*sum((r-i)*5**(r-i-1)*V[i] for i in range(2,r))
rho, kappa = Q(154,225), Q(7153,2250)
for q,bits in ((27,9),(29,9)):
    A, B = run(q,bits,20,0), run(q,bits,20,4)
    Z0 = [0]+[4*a[0]+2*b[0] for a,b in zip(A,B)]; PK = [0]+[4*a[1]+2*b[1] for a,b in zip(A,B)]
    r = 10; best=None
    for j in range(1974,1991):
        x=Q(j,10000); w=25*x*x; T=(1+w+w*w)/(1-(1-3*(1-rho)/625)*w**3)
        u=2*(sum(O[i]*x**(2*i) for i in range(2,12))+Dr(O,12)*x**24*T)-48*x**6
        z=2*(sum(Z0[i]*x**(2*i) for i in range(2,r))+Dr(Z0,r)*x**(2*r)*T)
        h=4*(x**4+sum(PK[i]*x**(2*i) for i in range(4,r))+Dr(Z0,r)*x**(2*r)*T)
        if 2*u>=1: continue
        p=z+u*h/(1-2*u); c=Q(1+math.floor((p+x**14)*10**7),10**7); y=kappa*c
        m=x*(1-y+y*y/2-y**3/6)-Q(38,195)
        if best is None or m>best[0]: best=(m,x,c)
    print(q,bits,r, math.floor(best[0]*10**9), best[1], best[2], flush=True)
