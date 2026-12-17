"""AC43. Deterministic finite checks, without simulation or a cutoff inference."""
from fractions import Fraction as Q
from itertools import product
from math import expm1, log

# Exact site-reflected categorical channel, with a nonuniform hidden boundary.
# Conditional on the boundary, each side has the same categorical law.
prior = [Q(1, 4), Q(3, 4)]
law = [[Q(i, 10) for i in row] for row in [(1, 2, 3, 4), (4, 3, 1, 2)]]
joint = [[sum(p * f[i] * f[j] for p, f in zip(prior, law))
          for j in range(4)] for i in range(4)]
match = sum(joint[i][i] for i in range(4))
collision = sum(a*a/sum(row) for row in joint for a in row)
entropy = -sum(float(a)*log(a/sum(row)) for row in joint for a in row)
assert collision <= match and 1-collision <= entropy
print("categorical match, predicted collision, conditional nats",
      match, collision, f"{entropy:.8f}")

# Exhaust all selected offsets of three blocks on one even circle.
s, h, m, k, d = 8, 3, 7, 4, 8000
step = 2*(d-h-1)
n = 3*10*step
cases = 0
for offsets in product(range(m), repeat=3):
    for sign in [-1, 1]:
        y = sorted((i*(n//3)+j*step+sign*s*t) % n
                   for i,t in enumerate(offsets) for j in range(k))
        gaps = [b-a for a,b in zip(y, y[1:]+[n+y[0]])]
        assert min(gaps) >= step and not any(v % 2 for v in y)
        cases += 1
print("separated projected lists", cases)

# Selector law for three binary rows of length four.
# P has common hidden persistence with row-local independent bit noise.
# Q is the uniform law on all bits. Direct enumeration checks the cost of
# conditioning the entire field on the selection, including null.
acc, kl, logtest = {}, 0., 0.
for rows in product(list(product((-1, 1), repeat=4)), repeat=3):
    p = 0.
    for b in (-1, 1):
        p += .5 * .8**sum(v == b for row in rows for v in row) * (
                 .2**sum(v != b for row in rows for v in row))
    sel = None
    if rows[0] == rows[1] == rows[2]:
        for i in range(3):
            if rows[0][i] != rows[0][i+1]:
                sel = (i, rows[0][i])
                break
    acc[sel] = acc.get(sel, 0.) + p
    kl += p * log(p * 2**12)
    if sel is not None:
        i, sg = sel
        logtest += p * sum(log(1+sg*(r[i]-r[i+1])/4) for r in rows)
hs = -sum(v*log(v) for v in acc.values())
assert abs(sum(acc.values())-1) < 1e-12 and logtest <= kl+hs
assert abs(logtest - (1-acc[None])*3*log(1.5)) < 1e-12
print("adaptive log product, full KL, selector nats",
      *(f"{x:.8f}" for x in (logtest, kl, hs)))

# Exact exponents and genuine Wilson high-temperature kernel upper bounds.
a, d = Q(3, 20), Q(1, 100)
assert a + d < (1-a)/5 and a > (1-a)/8
print("growing heat power slack", (1-a)/5-a-d)
print("Wilson beta=n^-4 upper bounds on Z_2-1",
      *(f"{expm1(24/n):.8f}" for n in (128, 1024, 8192)))
