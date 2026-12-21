"""PN144 exact tests on a reversible two-state example and the arithmetic."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, prod

for eps in (Q(1,2), Q(1,1000000)):
    pi = (1-eps,eps)
    lam = Q(6,7)
    def p(l,i,j):
        return 1+lam**l*(Q(int(i==j))/pi[j]-1)
    v = 4
    gaps = [4,5,4,7]
    mass = 0
    for indices in product(range(2), repeat=len(gaps)):
        loop = 1
        for a,g in enumerate(gaps):
            i,j = indices[a-1],indices[a]
            assert p(g,i,j)**2 <= p(v,i,i)*p(v,j,j)
            loop *= p(g,i,j)
        bound = prod(p(v,i,i) for i in indices)
        assert loop <= bound
        mass += loop * prod(pi[i] for i in indices)
    assert mass == 1+lam**sum(gaps)
    assert sum(pi[i]*p(v,i,i) for i in (0,1)) == 1+lam**v

for q in range(2,24):
    for L in range(q*q, q*q+2*q):
        pieces = [q + int(j < L%q) for j in range(L//q)]
        assert sum(pieces) == L
    for dims in product((q,q+1),repeat=4):
        vol = prod(dims)
        assert 4*vol-sum(vol//x for x in dims)-vol+1 >= 0

for j in (4,10,100):
    assert Q(3,2)*(j+6)+Q(9,4) <= 4*(j+7)
assert Q(8,10000)*Q(18,1000)*Q(99,100)**3/2 > Q(6,1000000)
assert sum(Q(132,10)**i / factorial(i) for i in range(43)) > Q(1000000,6)
print("PN144 periodic slab, rare state, variable tiles and constants OK")

# Sharper cyclic entropy test, with gaps as short as half the target.
from math import log
for eps in (Q(1,2), Q(1,10**9)):
    pi = (1-eps,eps)
    for lam in (Q(2,3),Q(999,1000)):
        gaps = [2,3,2,4]
        s, v = sum(gaps), 4
        Z = lambda t: 1+lam**t
        q = [p(s,i,i)/Z(s) for i in range(2)]
        total = 0.
        for g in gaps:
            pairs = [(i,j,pi[i]*pi[j]*p(g,i,j)*p(s-g,i,j)/Z(s))
                     for i,j in product(range(2),repeat=2)]
            for i in range(2):
                assert sum(prob for x,y,prob in pairs if x==i) == pi[i]*q[i]
            charge = sum(float(prob)*log(p(g,i,j)/q[i]) for i,j,prob in pairs)
            assert charge <= log(Z(2*g)*Z(s-g)/Z(s))+1e-11
            total += charge
        assert 0 <= total-log(Z(s)) <= (len(gaps)+2)*log(Z(v))
assert Q(8,10000)*Q(18,1000)*Q(198,100)**3/2 > Q(55,1000000)
exponent = Q(55,1000000)*63**3
assert sum(exponent**i/factorial(i) for i in range(55)) > Q(8000000,9)
print("PN144 half-gap entropy and aspect-64 purity controls passed")
