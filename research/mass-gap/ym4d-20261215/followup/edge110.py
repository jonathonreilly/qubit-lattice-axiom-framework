"""Round 110. Finite tests of weighted clipping and the ordinary product."""
from fractions import Fraction as F
from itertools import product
from math import sqrt, exp, log, isclose
from random import Random

rng = Random(110)
clipped = 0
for _ in range(500):
    n = rng.randint(3, 8)
    q = [F(rng.randint(1, 20)) for i in range(n)]
    q[0] /= 10**6
    q = [x/sum(q) for x in q]
    v = [F(rng.randint(-5,5)) for x in q]
    avg = sum(a*b for a,b in zip(v,q))
    v = [a*(b-avg) for a,b in zip(q,v)]
    scale = sum(b*b/a for a,b in zip(q,v))
    if not scale:
        continue
    t = F(rng.randint(1,100),100)
    ref = [a*b for a,b in product(q,repeat=2)]
    h = [t*a*b/scale for a,b in product(v,repeat=2)]
    signed = [a+b for a,b in zip(ref,h)]
    cut = [max(F(0),a) for a in signed]
    assert sum(signed) == 1
    clipped += sum(cut)>1
    def distance(row):
        return sum((a-b)**2/b for a,b in zip(row,ref))
    assert distance(cut) <= distance(signed) == t*t
    assert distance([a/sum(cut) for a in cut]) <= t*t
assert clipped>20
print("weighted tables with negative entries clipped",clipped)

# Opposite labels, conditional probability vector indexed by a latent quarter pair.
# Square roots of the two child diagonal masses give the ordinary p correction.
for _ in range(1000):
    p = rng.uniform(.0001,.9999)
    z0,z1 = rng.random(),rng.random()
    w = rng.random()
    r0 = [a/p for a in (z0,z1)]
    r1 = [(1-a)/(1-p) for a in (z0,z1)]
    norm = lambda x: sqrt(w*x[0]**2+(1-w)*x[1]**2)
    q = w*z0+(1-w)*z1
    z = w*(1-w)*(z0-z1)**2
    lam = sqrt(q*q+z)+sqrt((1-q)**2+z)
    assert isclose(p*norm(r0)+(1-p)*norm(r1),lam)
    assert 1-1e-12<=lam<=sqrt(2)+1e-12
    assert lam-1<=z/(2*q*(1-q))+1e-12
print("ordinary square-root factors",1000)
for S in [32,64,128,256]:
    # Compare a static doublet with one hidden positive level.
    r1B = exp(-exp(-S/4))
    r2B = S**(-2)
    r1 = r1B**(1/S)
    r2 = r2B**(1/S)
    Z = 1+r1B+r2B
    drop = log(Z/(1+r1B*r1*r1+r2B*r2*r2))
    assert drop<=1-r1*r1+r2B+1e-14
    print("side",S,"two-step log drop",format(drop,'.7g'))
print("No Wilson asymptotic is inferred.")
