"""Finite diagnostics for MC107. Only the Python standard library is needed."""
from fractions import Fraction as Q
from itertools import product
from math import log, log1p, exp

def marginal(law, indices):
    result = {}
    for x, w in law.items():
        y = tuple(x[i] for i in indices)
        result[y] = result.get(y, 0) + w
    return result

def entropy(law):
    return -sum(float(w)*log(float(w)) for w in law.values() if w)

def prediction(law, past, i):
    m = marginal(law, past)
    p = {x: Q(0) for x in m}
    for x, w in law.items():
        y = tuple(x[j] for j in past)
        p[y] += w*x[i]/m[y]
    return {x: p[tuple(x[j] for j in past)] for x in law}

def test_projection(marks):
    # Independent noisy signs sharing an unobserved bit.
    n = len(marks)
    law = {}
    for x in product((-1, 1), repeat=n):
        total = Q(0)
        for bit in (-1,1):
            w = Q(1,2)
            for f, sign in zip(marks, x):
                w *= (1 + bit*f*sign)/2
            total += w
        law[x] = total
    assert sum(law.values()) == 1
    parts = ([0,1,2], [3,4], [5,6,7])
    defect = sum(entropy(marginal(law, a)) for a in parts)-entropy(law)
    dsum = 0.
    l2 = Q(0)
    for a in parts:
        for i in a:
            p = prediction(law, list(range(i)), i)
            q = prediction(law, [j for j in a if j<i], i)
            l2 += sum(w*(p[x]-q[x])**2 for x,w in law.items())
            dsum += sum(float(w)*log(float((1+x[i]*p[x])/(1+x[i]*q[x])))
                        for x,w in law.items())
    assert abs(defect-dsum) < 2e-12 and float(l2) <= 2*defect+2e-12
    print("inter-prism divergence, sum of squared changes",f"{defect:.8f}",f"{float(l2):.8f}")

for row in ((1,)*8, (1,-1,2,-2,3,0,2,1), (3,)*8):
    test_projection(tuple(Q(j,6) for j in row))

# Independent bits by x, all yz signs at each x are identical.
# Values in bits, for comparison only.
M = 16
tc = M*(M*M-1)
aligned = 2*(M-1)*M
assert tc > aligned
print("repeated plane bits: conditional total correlation, aligned cut sum",tc,aligned)
# Floors and the case k=M in the proof.
checks = 0
for m in (2,4,16,64,256,4096,1<<20):
    for M in (1,2,4,16,32,128,1024):
        for h in (0,1,3,8,64,1024):
            k=min(M,max(1,int((m*(1+h))**0.25)))
            count=((M+k-1)//k)**2-1
            assert 1<=k<=M and count >= 0
            assert (count==0) == (k==M)
            if k<M:
                assert count*h/M**2 <= 16*h/(m*(1+h))**0.5+1e-12
            checks += 1
print("area checks",checks)
# A true time-chain information comparison for independent symmetric signs.
for r in (Q(1,1000),Q(1,5),Q(1,2),Q(9,10)):
    c=float(r)/4
    info=((1+c)*log1p(c)+(1-c)*log1p(-c))/2
    assert c*c <= 2*info+1e-15
print("single-site binary time inequalities",4)
for S in (256,1024,4096,16384):
    T=log(S)
    massive=S**3*log1p(exp(-4*T))
    soft=S**3*log1p(exp(-T/S))
    hidden=log1p(exp(-T/S**2))
    assert massive <= 1/S+1e-14 and soft > S**3/2 and hidden <= log(2)
print("finite fair-spin heat controls",4)
layouts = 0
for M in range(1,65):
    for k in range(1,M+1):
        positions=[j+k*(j//k) for j in range(M)]
        assert positions[-1]<2*M
        for j in range(1,M):
            assert positions[j]-positions[j-1] == (1 if j%k else k+1)
        layouts += 1
print("longer-gap layouts",layouts)
