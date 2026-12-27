"""Exact finite check of EM225 summation identities only. Run with Python 3."""
from fractions import Fraction as Q

t = [Q(1), Q(3, 4), Q(1, 3), Q(1, 8)]
total = [Q(0)] * 3
cross = [Q(0)] * 3
for j, lam in enumerate(t):
    if lam < Q(1, 2):
        continue
    for i, target in enumerate(t):
        y = target / lam
        f, J = Q(1, i+j+1), Q(i-j, i+j+2)
        b, bstar = f/y, f*y
        K, k = y*J, -J/y
        vals = (b*b-bstar*bstar, k*k-K*K, (b+bstar-2*f)*J)
        check = ((1-y**4)*b*b, (1-y**4)*k*k, -y*(1-y)**2*b*k)
        assert vals == check
        for h in range(3):
            total[h] += vals[h]
            if target < Q(1, 2):
                cross[h] += check[h]
assert total == cross and min(cross) > 0
print("EM225 finite identities passed")
