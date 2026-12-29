"""CE278. Exact binary arc checks. Uses half-shift units with equal arc ratio s."""
from fractions import Fraction as F
from itertools import product
from math import comb


def test(k, s):
    Z = 1+s**(2*k)
    x = s**k
    ell = {t: (1+t*s**(2*k-1))/Z for t in (-1,1)}
    c = ((s+s**(2*k-1))/Z)**k
    total = true_inv = chain_inv = endpoint_inv = 0
    for path in product((-1,1),repeat=k):
        sig = 1
        p = v = F(1)
        for t in path:
            sig *= t
            p *= (1+t*s)/2
            v *= ell[t]
        omega = p*(1+x*sig)/Z
        mu = p*v
        total += omega
        true_inv += omega/v
        chain_inv += mu/v
        endpoint_inv += omega*(1+x*sig)/(1+c*sig)
    assert total == chain_inv == 1
    assert Z*(endpoint_inv-1) == (c-x)*(Z*c-2*x)/(1-c*c)
    assert endpoint_inv <= 1
    if s > F(999,1000):
        assert true_inv > 1
        limit = sum(F(comb(k,f),(2*k-1)**f) for f in range(0,k+1,2))
        assert abs(true_inv-limit) < F(1,1000)
    # Conditional-information density ratio at the first split.
    for a,b,r in product((-1,1),repeat=3):
        triple = (1+a*b*s)*(1+b*r*s)*(1+a*r*s**(2*k-2))/(8*Z)
        ab = (1+a*b*s)*(1+a*b*s**(2*k-1))/(4*Z)
        br = (1+b*r*s)*(1+b*r*s**(2*k-1))/(4*Z)
        assert triple/(2*ab*br) == (1+a*r*s**(2*k-2))/Z/ell[a*b]/ell[b*r]


if __name__=="__main__":
    for k in [2,3,4,8]:
        for s in [F(1,7),F(4,5),F(999999,1000000)]:
            test(k,s)
    print("CE278 exact split identities, changed law and adverse full power passed")
