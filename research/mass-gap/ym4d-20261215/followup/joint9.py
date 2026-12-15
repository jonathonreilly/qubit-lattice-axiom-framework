"""Exact finite identities used in joint9. No continuum inference."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

axes = range(4)
pairs = list(combinations(axes, 2))
for j in axes:
    magnetic = [p for p in pairs if j not in p]
    electric = [p for p in pairs if j in p]
    # Enumerate Fourier coefficients from seam choices in every orientation.
    copies = {}
    for i in axes:
        weights = {}
        for bits in product(range(2), repeat=6):
            signs = dict(zip(pairs,bits))
            if any(signs[p] for p in pairs if i not in p):
                continue
            mag = tuple(signs[p] for p in magnetic)
            for q in product(range(2),repeat=3):
                sign = (-1)**sum(a*signs[p] for a,p in zip(q,electric))
                key = mag,q
                weights[key] = weights.get(key,0)+F(sign,8)
        for (mag,q),w in weights.items():
            if i==j:
                expect = int(not any(q))
            else:
                expect = F(1,4)*int(all(not a or i in p for a,p in zip(mag,magnetic))
                                    and all(not a or i not in p for a,p in zip(q,electric)))
            assert w == expect and (4*w).denominator == 1
            copies[mag,q] = copies.get((mag,q),0)+4*w
    assert copies[(0,)*3,(0,)*3] == 7
    assert sum(copies.values()) == 4+3*4*4
# A fractional copy is not a spectrum for Newton's second identity.
assert (F(1,4)**2-F(1,4))/2 < 0
print("Four oriented character tables and fractional-copy failure passed")

def newton(powers):
    es=[F(1)]
    for j in range(1,len(powers)+1):
        es.append(sum((-1)**(l-1)*powers[l-1]*es[j-l]
                      for l in range(1,j+1))/j)
    return es[-1]

for seq in [[F(1),F(1),F(2,3),F(1,7)], [F(1),F(1,4),F(1,5),F(1,1000)]]:
    for r in (1,2,3):
        for t in (1,3,6):
            v=[x**t for x in seq]
            u=sum(v[r:])
            d=sum(prod(a) for a in combinations(v,r+1))
            assert u**r <= d*prod(range(1,r+1)) <= u*sum(v)**r
            a=F(11,13)**t
            assert newton([sum((a*x)**j for x in v) for j in range(1,r+2)])==a**(r+1)*d
            assert sum(prod(s)**2 for s in combinations(v,r+1))<=d*d
print("Weighted Newton identities and simultaneous defect inequalities passed")

# Fractional crossed coefficients, repeated and nearby bases.
for k in (1,2):
    roots = [F(1),F(1),F(999,1000),F(1,2)]
    weights = [F(1,4),F(1,4),F(1,4),F(1,4)] if k==1 else [F(1)]*4
    def value(b):
        return newton([sum(w*x**(b*j) for w,x in zip(weights,roots))
                       for j in range(1,k+2)])
    bases = [prod(xs) for xs in product(roots,repeat=k+1)]
    d=3
    coeff = [F(1)]
    for x in bases:
        coeff = [a-x**d*b for a,b in zip(coeff+[0],[0]+coeff)]
    assert sum(map(abs,coeff[1:]))<=2**len(bases)
    vals = [value(5+j*d) for j in range(len(bases)+4)]
    for j in range(len(bases),len(vals)):
        assert sum(a*vals[j-i] for i,a in enumerate(coeff))==0
print("Recurrences with fractional weights and colliding roots passed")
assert F(160,257)<1 and 16*8*F(5,4)==160
for m in range(1,12):
    for B in range(8*m,8*m+9):
        d=B//(4*m)
        for b in range(B+1,8*B+1):
            count=(b-B+d-1)//d
            assert count<=64*m+1 and 2*(b-(count+m-1)*d)>=B
print("Seed rank margin and extrapolation grid passed")
