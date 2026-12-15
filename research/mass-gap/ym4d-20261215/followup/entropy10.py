"""Small controls for entropy10.md. No claim of a Wilson seed."""
from collections import Counter
from itertools import product
from math import comb, exp, log
import numpy as np

# Binary spins on a pair of cycles. Brute force vs transfer and deletion.
for n,p in [(3,3),(3,4),(4,3)]:
    edges = [(i*n+j, i*n+(j+1)%n) for i in range(p) for j in range(n)]
    edges += [(i*n+j, ((i+1)%p)*n+j) for i in range(p) for j in range(n)]
    d,w = .03,.7
    counts = Counter()
    total = 0.
    for spins in product([0,1],repeat=p*n):
        b = sum(spins[i]!=spins[j] for i,j in edges)
        s = sum(spins)
        total += d**b*w**s
        if not spins[0]:
            continue
        reached={0}
        while True:
            old=len(reached)
            for i,j in edges:
                if i in reached and spins[j]:
                    reached.add(j)
                if j in reached and spins[i]:
                    reached.add(i)
            if len(reached)==old:
                break
        if len(reached)==s:
            counts[s,b]+=1
    for (s,b),count in counts.items():
        assert count<=comb(s+b-1,b)
    rows=list(product([0,1],repeat=n))
    weights=np.array([w**sum(x)*d**sum(x[i]!=x[i-1] for i in range(n)) for x in rows])
    t=np.array([[d**sum(a!=b for a,b in zip(x,y)) for y in rows] for x in rows])
    t*=np.sqrt(np.outer(weights,weights))
    eig=np.linalg.eigvalsh(t)
    assert eig[0]>=-1.e-12
    assert abs(sum(eig**p)-total)<1.e-11
    assert 1+w**(n*p) <= total <= 1+w**(n*p)+2*((1+2*d)**len(edges)-1)
    assert 1<=eig[-1]+1.e-14<=(1+2*d)**(2*n)
    assert abs(sum((eig[:-1]/eig[-1])**p)-(total/eig[-1]**p-1))<1.e-11
print("Rooted counts, edge deletion, transfer and pressure normalization passed")

# Constant sectors. Finite truncation with explicit integral tail bound.
for v in [10**4,10**6,10**8]:
    lo,hi=.25*log(v),log(v)
    k=np.arange(1, int(15*v**.5/lo)+2,dtype=float)
    def heat(y,q):
        return sum(np.exp(-q*(y+(k*y)**2/v)))
    assert heat(lo,1)>.25>heat(hi,1)
    for _ in range(55):
        mid=(lo+hi)/2
        if heat(mid,1)>.25:
            lo=mid
        else:
            hi=mid
    y=(lo+hi)/2
    left,center,right=[heat(y,q) for q in [.5,1.,2.]]
    for q in [.5,1.,2.]:
        c=q*y*y/v
        assert exp(-c*k[-1]**2)/(2*c*k[-1])<1.e-36
    assert abs(center-.25)<1.e-10
    assert left>=center*exp(y/2)
    assert right<=center*exp(-y)
    assert center**3<=left**2*right
    print("V=%d theta at half, test, double %.6g %.6g %.6g"%(v,left,center,right))
