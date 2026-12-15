"""Finite crossing and phase controls. No test of Wilson scaling."""
from fractions import Fraction as F
from math import exp
from itertools import product
import sympy as sp


# Unit-circle modes in the orthogonal reading cannot cancel an extra
# positive-real mode. Compare exact arithmetic with grouped multiplicities.
r = 2
N = 2*r*r+1
unit = [sp.Integer(1), -sp.Integer(1), sp.I, -sp.I]
def samples(bases):
    return sp.Matrix([[z**s for z in bases] for s in range(1, N+1)])


roots = unit + [sp.Rational(1, 2), sp.Rational(1, 3), sp.Integer(2), sp.Integer(3)]
assert samples(roots).rank() == len(roots)
assert samples(unit + [sp.Rational(1, 2), sp.Rational(1, 2)]).rank() == 5
# Spatial coefficients can vanish on short grids, though not all r^2 shifts.
v = samples(unit)*sp.ones(4, 1)
assert list(v[:4]) == [0, 0, 0, 4]
for weights in product(range(3), repeat=4):
    w = sp.Matrix(weights)
    assert (samples(unit)*w == sp.zeros(N, 1)) == (sum(weights) == 0)
print("Two-axis rank and spatial cancellation checks passed.")


# Symmetric binary case. Antipodal thermal weight disappears and the mark
# retains an order-one component at the intermediate spatial grid.
for b in [8, 16, 64]:
    root = 2*N*b
    L = root**2
    def mark(t):
        return (exp(-t/root)+exp(-(L-t)/root))/(1+exp(-root))
    assert mark(1) > 0.99
    assert mark(L//(2*N)) < 0.001
    assert abs(mark(root//(2*N))-exp(-1/(2*N))) < 1e-12
    assert mark(root//(2*N))-mark(root//2) > 0.3
print("Binary chain hides the obstruction at macroscopic separations.")


# Thermal degeneracy with isotropic volume dependence. At each fixed L,
# let the relative per-site factor be exp(-log(2)/L^4).
for L in [4, 8, 32]:
    sides = [L]*4
    for axis in range(4):
        spectator = 1
        for j, side in enumerate(sides):
            if j != axis:
                spectator *= side
        assert F(spectator*sides[axis], L**4) == 1
    assert F(1, 2)/(1+F(1, 2)) == F(1, 3)

# Two masses from three levels, unequal weights, twofold degeneracy.
rho = sp.diag(2, 1, 1)/4
P = sp.Matrix([[0, 0, 0], [0, 1, 1], [0, 1, 1]])/2
Q = sp.eye(3)-P
assert P*rho == rho*P
for length in range(1, 6):
    for labels in product((0, 1), repeat=length):
        A = sp.eye(3)
        for t in labels:
            A *= (P, Q)[t]
        wanted = 0 if min(labels) != max(labels) else [sp.Rational(1, 4), sp.Rational(3, 4)][labels[0]]
        assert (rho*A).trace() == wanted
print("Two-phase volume control and thermal subset weights passed.")
