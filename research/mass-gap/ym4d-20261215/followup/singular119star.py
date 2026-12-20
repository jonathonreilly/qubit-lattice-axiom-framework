"""Exact enumeration of the exterior fields in the seven-link control."""
from fractions import Fraction as F
from itertools import product


def add(a,b):
    return tuple(i+j for i,j in zip(a,b))


def site(i, sign):
    return tuple(sign*int(i==j) for j in range(3))


def fields(defect):
    origin = (0,0,0)
    sites = [site(i,s) for i,s in product(range(3),(-1,1))]
    # Quaternion coordinates as coefficients of 1 and sqrt(2).
    fixed = {}
    for a,b in product(sites,repeat=2):
        c=add(a,b)
        if c == origin:
            continue
        if a == b:
            fixed[c] = [(F(x), F(0)) for x in a]
        else:
            fixed[c] = [(F(0), F(x,2)) for x in c]
    if defect:
        c = (1,1,0)
        fixed[c] = [(-a,-b) for a,b in fixed[c]]
    for x in sites:
        adjacent = [add(x,y) for y in sites]
        if any(z in sites for z in adjacent):
            return False
        pins = [fixed[z] for z in adjacent if z != origin]
        if len(pins) != 5:
            return False
        for j in range(3):
            total = tuple(sum(p[j][i] for p in pins) for i in range(2))
            if total != (x[j],2*x[j]):
                return False
    return True


if __name__ == "__main__":
    assert fields(False) and not fields(True)
    for alpha, valid in ((F(1,9),True),(F(1,2),False)):
        assert (8*alpha*(1-alpha) >= (F(1,2)+3*alpha)**2) == valid
    print("Seven-link fields, sphere coefficients and planted sign reversal pass")
