"""Exact finite diagnostics for CE37, independent of continuum assumptions."""
from fractions import Fraction as R
from itertools import product, permutations
from math import prod

signs = tuple(product((-1, 1), repeat=3))
def w(s, mask):
    return prod(s[i] for i in range(3) if mask & (1 << i))

def corr(s, t, k, r=R(1, 2)):
    # independent static labels, one moving symmetric sign
    return sum(w(a, s)*w(a, t)*x*y*(1+x*y*r**k)
               for a in signs for x in (-1, 1) for y in (-1, 1))/32

for s,t in product(range(8), repeat=2):
    assert sum(w(a,s)*w(a,t) for a in signs) == 8*(s==t)
    for k in (0,1,2,3,4,42):
        assert corr(s,t,k) == (s==t)*R(1,2)**k
    assert corr(s,t,2)-2*corr(s,t,3)+corr(s,t,4) == R(s==t,16)
print("static signs and moving sign, eight orthogonal filtered squares 1/16")

# The neutral label predicts |W|, so factorization without ergodicity fails.
sq = (R(1,4), R(1))
cov = (sq[1]-sq[0])/2
assert cov == R(3,8) and 2*len(signs)==16
print("two neutral labels, static dimension 16, Cov(label,W_1^2)",cov)

# Symbolic finite-law support check. 0 and two subunit magnitudes allow
# collisions. Close under permutations, sign flips and endpoint replacement.
def close(x):
    return {tuple(s*y for s,y in zip(a,v)) for p in permutations(x)
            for v in product(*[(1,u) for u in p]) for a in signs}

sizes = {len(close(p)) for p in product((0,R(1,3),R(1,2),1),repeat=3)}
assert sorted(sizes)[:2]==[8,20]
assert close((1,1,1)) == set(signs)
print("first possible support sizes under the three closure rules",sorted(sizes)[:2])

# Finite positive character tests do not replace recurrence at all spins.
# For an atomic one-axis law inside (-1,1) exhibit negative higher character.
def chi(spin, x):
    a,b = R(1),2*x
    for _ in range(2*spin):
        a,b=b,2*x*b-a
    return a
for x in (R(0),R(1,2),R(19,20),R(999,1000)):
    k=next(i for i in range(1,100) if chi(i,x)<0)
    assert all(chi(i,x)>=0 for i in range(k))
    print("first negative integer spin at", x, "is", k)

for power in (10,20,22,24):
    m = 2**power
    n = 2*m*m*power
    beta = m**3
    L = n//m
    d = R(513,beta*n)
    # This scale example has beta/n growing, but CW36 requires >=10000.
    if beta < 10000*n:
        continue
    bound = [7*m*L**p*d for p in (1,3,4)]
    assert bound[1] == 7*513*R(4*power**2,m)
    print("m =",m,"Bernoulli upper bound for 7 minus charged trace at p=1,3,4:",
          *(format(float(x),".6g") for x in bound))
assert power==24 and beta>=10000*n and bound[1]<1 and bound[2]>1
