"""Forest stopping, replicated gauges and Wilson reading diagnostics. Python 3."""
from itertools import product
from fractions import Fraction as F
from math import cos, exp, expm1, log, pi, sin, sqrt


# Two squares sharing one edge. Count presampled successes even after stopping.
edges = [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (4, 5), (5, 3)]
cycles = [{0, 1, 2, 3}, {2, 4, 5, 6}, {0, 1, 3, 4, 5, 6}]


def stopping(q):
    forest = cost = F(0)
    for bits in product(range(2), repeat=len(edges)):
        sets = [{i} for i in range(6)]
        paid = 0
        for (a, b), bit in zip(edges, bits):
            if sets[a] == sets[b]:
                paid += 1
            elif bit:
                joined = sets[a] | sets[b]
                for i in joined:
                    sets[i] = joined
        prob = q**sum(bits) * (1-q)**bits.count(0)
        cost += paid*prob
        chosen = {i for i, bit in enumerate(bits) if bit}
        if not any(c <= chosen for c in cycles):
            forest += prob
    assert forest == 1 - 2*q**4 - q**6 + 2*q**7
    assert cost <= sum(q**(len(c)-1) for c in cycles)
    # Charging only elementary squares misses the outer circuit.
    assert cost > 2*q**3
    return forest, cost


for q in [F(1, 64), F(1, 8), F(1, 5)]:
    print("q, forest probability, expected paid edges", q, *stopping(q))

# Exact discrete sign comparison. Gauge-averaged binary channel on one square.
# Use all 16 possible outputs, and independent hidden vertex signs.
def sign_law(flux, strength):
    field = (flux, 1, 1, 1)
    out = {}
    signs = tuple(product((-1, 1), repeat=4))
    for d in signs:
        a = F(0)
        for g in signs:
            b = F(1, 16)
            for i, u in enumerate(field):
                b *= (1+strength*d[i]*u*g[i]*g[(i+1) % 4])/2
            a += b
        out[d] = a
    assert sum(out.values()) == 1
    return out


v = F(1, 3)
p, r = sign_law(1, v), sign_law(-1, v)
assert sum((p[x]-F(1, 16))**2*16 for x in p) == v**8
assert p != r
assert sum(p[x]*x[0] for x in p) == 0  # unmasked reading would have mean v
print("sign square chi-square", v**8)

# Four SU(2) directions. Check the radial Jacobian against direct Haar x,
# with x' the identity. The radial coordinates have the indicated angles.
N = 8192
da = pi/(2*N)
for k in [0, 1, 50, 500]:
    z1 = z2 = c1 = c2 = 0.0
    for i in range(N):
        a = (i+0.5)*da
        h = exp(k*(cos(2*a)-1))
        raw = 2*da*sin(2*a)**2*h
        transformed = da*8*cos(a)**2*sin(a)**2*h
        z1 += raw
        z2 += transformed
        c1 += sqrt(max(0, (1+cos(2*a))/2))*raw
        c2 += cos(a)*transformed
    assert abs(z1-z2) <= 1e-11*z1
    assert abs(c1-c2) <= 1e-11*z1
    print("concentration, mean polar cosine", k, format(c1/z1, ".9f"))

# Asymptotic diagnostic (not simulations). Constants suppressed in (6) only.
for m in (10**5, 10**8, 10**12, 10**18):
    s = log(m)/m
    q = -expm1(-s)
    upper = 6*m**3*s*(5*q)**3/(1-5*q)
    radial = m**3*s**2/log(m)**2
    assert abs(radial/m-1) < 1e-12
    print("m, directional upper, radial scale", m, f"{upper:.7g}", f"{radial:.7g}")

k, s = 11, 1e-7
ratio = (-expm1(-k*s)/(-expm1(-s)))**3
assert 0.999 < ratio/k**3 < 1.001
print("shared / fresh bound (single square)", format(ratio, ".7g"))


# Variable posterior defects. The likelihood induced by a normalized test
# must still pay for its own KL even when a different tilt sees tiny defects.
p = (F(1, 4), F(3, 4))
tilt = (F(1, 100), F(99, 100))
Q = ((F(97, 100), F(3, 100)), (F(99, 100), F(1, 100)))
f = (4, 0)
label = [sum(p[i]*Q[i][j] for i in range(2)) for j in range(2)]
ref = [sum(tilt[i]*Q[i][j] for i in range(2)) for j in range(2)]
def phi(x):
    return x*log(x)-x+1 if x else 1
base = sum(p[i]*phi(f[i]) for i in range(2))
a = [sum(p[i]*f[i]*Q[i][j] for i in range(2))/label[j] for j in range(2)]
ent = [sum(p[i]*Q[i][j]*phi(f[i]) for i in range(2))
       - label[j]*phi(a[j]) for j in range(2)]
cap = max(sum(u*log(u/v) for u,v in zip(row, other))
          for row in Q for other in Q)
eps = float(ref[1])+sqrt(cap/2)
assert abs(sum(ent)+sum(label[j]*phi(a[j]) for j in range(2))-base) < 1e-12
assert ent[0] >= (1-eps)*base-cap
assert ent[0] < base  # simply dropping the exceptional component fails
print("integrated good entropy, full entropy", f"{ent[0]:.8f}", f"{base:.8f}")

from math import exp
nu = [a[j]*label[j] for j in range(2)]
g = [min(1,ref[j]/nu[j]) for j in range(2)]
c0 = exp(-cap)/(1+min(1,sqrt(cap/2)))
assert all(sum(u*v for u,v in zip(g,row)) >= c0 for row in Q)
assert all(u*v <= w for u,v,w in zip(g,nu,ref))
weighted = sum(u*v for u,v in zip(g,ent))
assert weighted >= c0*base-cap
print("weighted lower coefficient, weighted entropy", f"{c0:.8f}", f"{weighted:.8f}")
