"""Finite diagnostics for PO52. Quantities in nats. Standard library only."""
from collections import defaultdict
from itertools import product
from math import acos, cos, exp, fsum, log, pi, sin, sqrt


def entropy(rows, columns):
    mass = defaultdict(float)
    for states, p in rows:
        mass[tuple(states[i] for i in columns)] += p
    return -fsum(p * log(p) for p in mass.values() if p)


def info(rows, left, right, given):
    return (entropy(rows, left + given) + entropy(rows, right + given)
            - entropy(rows, given) - entropy(rows, left + right + given))


def conditioning(rare):
    # Old exterior is a collider Z=W xor Y. The old target Y is rare.
    # W is uniform. Independently corrupt W in the observation U.
    old = []
    new = []
    for w, y, flip in product(range(2), repeat=3):
        z, u = w ^ y, w ^ flip
        p = .5 * (rare if y else 1 - rare) * (.29 if flip else .71)
        old.append(((w, y, u, z), p))
        for yy in (0, 1):
            new.append(((w, yy, u, z), p * (rare if yy else 1 - rare)))
    def residual(rows):
        return (info(rows, [0], [1], [2]) - info(rows, [3], [1], [2])
                - info(rows, [0], [1], [2, 3]))
    assert abs(residual(new)) < 2e-13 and residual(old) < -1e-9
    print("old/new chain residual", rare, residual(old), residual(new))


def radial(k, n=600):
    # Midpoint quadrature for the actual radial kernel. Omit the left
    # half interval in the Gaussian test, include both in the Schur test.
    step = pi / n
    mode = acos(k / (1 + sqrt(1 + k*k)))
    angles = [(i+.5)*step for i in range(n)]
    logs = [2 * log(sin(x)) + k * cos(x) for x in angles]
    cols = [0.] * n
    rows = []
    mutant = False
    for i, x in enumerate(angles):
        row = 0.
        for j, y in enumerate(angles):
            if not (mode <= y <= x or x <= y <= mode):
                continue
            v = exp(.5 * (logs[i] - logs[j]))
            assert v <= 1 + 1e-12
            row += step*v
            cols[j] += step*v
            if mode <= y <= x:
                # sin(x)/sin(y) <= x/y. A factor-of-four smaller
                # Gaussian length gives a false envelope.
                gauss = exp(-k*((x-y)/pi)**2)
                assert v <= (x/y)*gauss + 1e-12
                mutant |= v > (x/y)*gauss**16 + 1e-9
        rows.append(row)
    print("k, sqrt(1+k)*maximum row and column, too-narrow-envelope failure",
          k, sqrt(1+k)*max(rows), sqrt(1+k)*max(cols), mutant)
    return mutant


def controls():
    for energy in (1., 1e-6):
        a = 1/128
        x = exp(-a*energy)
        variance = 2*x/(1-x)
        # Y=W+G' with independent unit Gaussian G'. W given U has
        # variance (1/variance + 2)^(-1).
        ratio = log(1+1/(1/variance+2))/log(1+variance)
        guarantee = (1-x)/(1+3*x)
        assert 1 >= ratio >= guarantee > 0
        print("energy, Gaussian ratio and guaranteed fraction",
              energy, ratio, guarantee)


if __name__ == "__main__":
    for mass in (.31, 1e-7):
        conditioning(mass)
    assert any([radial(k) for k in (0., 1., 10., 100., 1000.)])
    controls()

# PO52 addendum. Paired polar chord, tangent, and Gram restoration.
from math import sqrt, exp, pi, cos
def gain(t):
    return 0.75 / (sqrt(1+t*t)+t)

q = .75*(1-6/sqrt(37))
d = gain(5)+4*gain(6)-2*q*q
assert d > .322 and 13/2 - 2 == 4.5
for t in (0., 0.5, 1., 2., 4., 5., 6., 50.):
    assert gain(t)+1e-14 >= gain(6)-q*(t-6)
    for j in range(101):
        v = j/100
        chord = (1-v)*sqrt(1+t*t) + v*max(1,t)
        avg = .5*(sqrt(1+t*t-2*t*sqrt(v))+sqrt(1+t*t+2*t*sqrt(v)))
        assert avg+1e-13 >= chord
print("uniform private rate before thresholds",format(d,".12f"))
for beta in (0.3,1.,2.):
    # Cyclic subgroup supplies finite reflected kernels, Haar row sum.
    kernel = [exp(beta*cos(2*pi*i/13)) for i in range(13)]
    avg = sum(kernel)/13
    assert min(sum((kernel[i]-avg)*cos(2*pi*i*k/13) for i in range(13))
               for k in range(13)) > -1e-10
    wrong = avg+0.01
    assert sum(x-wrong for x in kernel) < 0
print("finite centered kernel passes, excessive deletion constant fails")
