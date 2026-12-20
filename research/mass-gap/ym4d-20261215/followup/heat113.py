"""Small algebra checks for BH113. Run with Python 3. No sampling."""
from fractions import Fraction as Q
from itertools import product
from math import acos, pi, sqrt, log

# A nonuniform Perron direction (2,1), other eigenvalue 1/2.
# Enumerate all 12-step closed paths with integer weights.
T, h = 12, 2
t, D = T - h, (T + h) // 2
M = ((9, 2), (2, 6))
W = dict.fromkeys(product(range(2), repeat=3), 0)
for path in product(range(2), repeat=T):
    weight = 1
    for i in range(T):
        weight *= M[path[i - 1]][path[i]]
    W[path[0], path[h], path[D]] += weight
total = sum(W.values())
assert Q(total, 10**T) == 1 + Q(1, 2**T)
P = ((Q(4, 5), Q(2, 5)), (Q(2, 5), Q(1, 5)))


def r(n, i, j):
    return P[i][j] + (int(i == j) - P[i][j]) / 2**n


J = {(a, y): Q(W[a, y, 0] + W[a, y, 1], total)
     for a, y in product(range(2), repeat=2)}
marg = [J[i, 0] + J[i, 1] for i in range(2)]
delta = Q(2**h - 1, 2**T + 1)
reciprocal = independent = flip = 0.
kl = mean_log = 0.
loss = Q(0)
for (a, y), j in J.items():
    assert j == r(h, a, y) * r(t, y, a) / (1 + Q(1, 2**T))
    c = float(r(t, a, y)) / sqrt(r(t, a, a) * r(t, y, y))
    reciprocal += float(j) / c
    independent += float(marg[a] * marg[y]) * c
    flip += float(j) * acos(min(1., c)) / pi
    joint = Q(W[a, y, 1], total) / j
    one = Q(W[0, y, 1] + W[1, y, 1], total) / marg[y]
    assert joint == r(t // 2, a, 1) * r(t // 2, y, 1) / r(t, a, y)
    loss += 4 * j * (joint - one)**2
    ref = r(t // 2, y, 1)**2 / r(t, y, y)
    kl += float(j) * (float(joint) * log(joint / ref)
                      + float(1 - joint) * log((1 - joint) / (1 - ref)))
    mean_log -= float(j) * log(c)
assert abs(kl - mean_log) < 1e-12 and kl <= log(1 + delta) + 1e-12
assert reciprocal <= 1 + delta + 1e-12
assert independent <= 1 / (1 + Q(1, 2**T)) + 1e-12
assert flip <= sqrt(delta / 2) + 1e-12 and 0 < loss <= 2 * delta
# Replacing the thermal marginal by the Perron law, or omitting the
# return arc of the stationary sign, changes the exact pair weight.
assert marg[0] != P[0][0]
assert J[0, 1] != Q(2, 5) * r(h, 0, 1)
print("closed weight", total, "thermal p0", marg[0], "d", delta)
print("mean reciprocal, independent overlap, Gaussian flip",
      *(format(z, ".10g") for z in (reciprocal, independent, flip)))
print("prediction loss", loss, "both wrong normalizations separated")
print("averaged divergence and expected negative log overlap", format(kl, ".10g"), format(mean_log, ".10g"))
