"""ZR46 algebraic checks. No estimates of the four-dimensional Wilson heat."""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb, exp, expm1, fsum, log, pi

axes = list(combinations(range(3), 2))
cube = list(product(range(2), repeat=3))
for mask in range(1 << len(cube)):
    bad = [v for j, v in enumerate(cube) if (mask >> j) & 1]
    cover = [set() for _ in range(3)]
    for i, j in axes:
        x, y = set(), set()
        for v in bad:
            if v[i] not in x and v[j] not in y:
                x.add(v[i])
                y.add(v[j])
        assert all(v[i] in x or v[j] in y for v in bad)
        cover[i].update(x)
        cover[j].update(y)
    assert all(sum(v[i] in cover[i] for i in range(3)) >= 2 for v in bad)
    assert len(bad) <= 2 * sum(len(cover[i])*len(cover[j]) for i, j in axes)
# Every x-y projection edge meets x=0 but the fraction is 1/m, not 1/m^2.
m = 12
sheet = [(0, y, z) for y, z in product(range(m), repeat=2)]
assert len(sheet) > m**3 / m**2
assert sum(1+v*v for v in (-1, 1)) == 4
print('256 bad sets covered; one-pair sheet loses factor', m)

# Independent check of the binomial parity estimate via covariance matrices.
k = 8
v = [(-1)**i*comb(k, i) for i in range(k+1)]
c = sum(a*a for a in v)
for step in range(1, 300):
    t = step/200
    for parity in (-1, 1):
        y = fsum(a*b*(1 if i == j else parity*exp(-t*(abs(i-j)-1/64)))
                 for i, a in enumerate(v) for j, b in enumerate(v))
        assert y >= c*(-expm1(-t))/4
        if parity == -1:
            assert y >= c-1.e-8
print('598 parity forms passed; contact coefficient', c)

# Convex upper bound on a dyadic tower of nonconstant spatial samples.
samples = [Fr((i*i + 7*i) % 19 - 9, 9) for i in range(8**3)]
for side in (8, 4, 2):
    t = Fr(1, side)
    small = [sum(samples[i:i+8])/8 for i in range(0, len(samples), 8)]
    pos = lambda a: max(Fr(0), a)
    excess = lambda data, z: sum(pos(abs(u)-z) for u in data)/len(data)
    assert excess(small, t) <= excess(samples, t)
    assert excess(samples, t) <= (excess(samples, 2*t) +
                                   t*sum(abs(u)>t for u in samples)/len(samples))
    samples = small
print('dyadic conditional excess passed')

# Exact reversible PSD control J with equal marginal pi. Swap y,y' on two
# independent draws. Evaluate the density conditional on the first pair.
bits = (0, 1)
mu = [Fr(1, 3), Fr(2, 3)]
stick = Fr(15, 16)
J = {(x, y): mu[x]*((x==y)*stick+(1-stick)*mu[y])
     for x, y in product(bits, repeat=2)}
U = {(x, y): mu[x]*mu[y] for x, y in J}
for x, y in J:
    cond = sum(J[u, v]*(J[x, v]*J[u, y]/(J[x, y]*J[u, v]))
               for u, v in J)
    assert J[x, y]*cond == U[x, y]
margin = Fr(1, 2)
excess = sum(pos(U[e]-J[e]/margin) for e in J)
sup = max(sum(U[e]-J[e]/margin for e in sub)
          for d in range(5) for sub in combinations(J, d))
assert excess == sup
print('replica conditional excess at margin 1/2', excess)

L = 2**16
slow = L**-2
# A synchronized fair two-state process at one physical unit per stride.
pf = -expm1(-slow)/2
single = k*pf*(1-pf)**(k-1)
assert 0.49*k < L*L*single < 0.51*k
for j in range(k):
    jump = sum(a*(1 if i<=j else -1) for i, a in enumerate(v))
    assert abs(jump) == 2*comb(k-1, j) > 1
print(f'synchronized jump minimum {2**(1-k):.8f}; scaled probability {L*L*single:.8f}')
for mass in (0., slow):
    assert exp(-mass*L/2) > .9999
# Ratio evaluated in soft-mode coordinates to avoid underflow.
def ratio(wait):
    rel = exp(8*log(L)-(1-slow)*wait)
    return (exp(-slow)+rel*exp(-1))/(1+rel)
assert abs(ratio(0)-exp(-1)) < 1.e-14
assert all(ratio(w) > 1-1.e-9 for w in (16*log(L), L, L**3))
# Omitting zero momentum, all max-norm shell modes have thermal exponent
# at least pi*j at L/2. The shell count is the exact difference of cubes.
bound = fsum(((2*j+1)**3-(2*j-1)**3)*-log(-expm1(-pi*j))
             for j in range(1, 80))
assert 1 < bound < 2
assert (L//(12*log(L)))**3 > L
print(f'Bose 79-shell long upper sum {bound:.6f}; waited ratios {ratio(0):.8f} {ratio(L):.8f}')
