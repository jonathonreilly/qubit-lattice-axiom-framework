"""Test FP81 and TC81 by heat propagation in the radial sphere basis."""

from fractions import Fraction as Q
from math import cos, exp, fsum, log, pi, sin, sqrt
import sys

from controls import resources


def pins():
    # Enumerate the entire ordinary four-row law, including both bridges.
    from itertools import product
    k = [[Q(9, 12), Q(1, 12), Q(2, 12)],
         [Q(1, 12), Q(8, 12), Q(3, 12)],
         [Q(2, 12), Q(3, 12), Q(7, 12)]]
    n = range(3)
    weights = {(x, y, z, w): k[x][y]*k[y][z]*k[z][w]*k[w][x]
               for x, y, z, w in product(n, repeat=4)}
    d = [sum(a*a for a in row) for row in k]
    total = sum(weights.values())
    partial = 0.0
    double = Q(0)
    for x, z in product(n, repeat=2):
        q = sum(weights[x, y, z, w] for y, w in product(n, repeat=2))/total
        h2 = sum(k[x][y]*k[z][y] for y in n)**2/(d[x]*d[z])
        assert q/h2 == d[x]*d[z]/total
        partial += float(q)/sqrt(h2)
        double += q/h2
    assert double == sum(d)**2/total
    assert partial < sum(d)/total and partial**2 < double
    print("FP81 one moment %.10f joint moment %s" % (partial, double))


def constants():
    count = 0
    for i in range(1, 41):
        for j in range(1, 41):
            b, c = Q(i, j)**2, Q(j, i)**2
            theta = (1-c/b)/2
            exponent = theta*c-(theta-theta**2)*b
            assert exponent == -(b-c)**2/(4*b)
            assert exponent <= -(Q(i, j)-Q(j, i))**2/4
            # Verify the maximal inequality substitution with rational
            # sqrt(1 + D/u) and positive u.
            u = Q(3, 7)
            r = 1+Q(i, j)
            d = u*(r*r-1)
            lam = 1/(1+r)
            assert 2*(lam*d+u/lam)/(1-lam) == 4*u*(1+r)
            count += 1
    print("TC81 exact exponent and time-uniform parameter pairs", count)


def heat(nodes, dt):
    # Zonal eigenfunctions are sin(k theta)/sin(theta) with eigenvalue
    # -(k*k-1). Sine interpolation uses the interior roots only.
    angles = [pi*j/(nodes+1) for j in range(1, nodes+1)]
    basis = [[sin(k*t)/sin(t) for k in range(1, nodes+1)] for t in angles]
    eig = [exp(-(k*k-1)*dt) for k in range(1, nodes+1)]
    matrix = [[2*sin(angles[j])**2/(nodes+1)*fsum(
        r*s*v for r, s, v in zip(row, col, eig))
        for j, col in enumerate(basis)] for row in basis]
    assert max(abs(fsum(row)-1) for row in matrix) < 1e-13

    def advance(g):
        return [fsum(r*s for r, s in zip(row, g)) for row in matrix]

    return [cos(t) for t in angles], advance


def run(steps, nodes, lam, t0=0.0):
    # Two positive amplitudes proportional to 1+c*x and 1+d*x.
    c, d = 0.55, -0.43
    h = (1+c*d/4)/sqrt((1+c*c/4)*(1+d*d/4))
    end = 0.5
    dt = (end-t0)/steps
    grid, advance = heat(nodes, dt/2)

    def values(t, x):
        def pair(r, s):
            mass = 1+r*s/4
            l = (r+s)*exp(-3*t)
            q = r*s*exp(-8*t)
            val = mass+l*x+q*(x*x-0.25)
            return val/mass, (l+2*q*x)/val

        a, da = pair(c, c)
        b, db = pair(d, d)
        u, du = pair(c, d)
        z = log(sqrt(a*b)/(h*u))
        v = (1-x*x)*(da-db)**2/4
        j = (1-x*x)*((da+db)/2-du)**2
        return u, z, v, j

    initial = [values(t0, x) for x in grid]
    tilted = [u*exp(lam*z) for u, z, _, _ in initial]
    base = [u for u, _, _, _ in initial]
    first, second, extra = ([0.0]*nodes for _ in range(3))
    # Evolve densities carrying the path weight and ordinary additive
    # moments. No terminal value of the log ratio enters the evolution.
    for step in range(steps):
        t = t0+(step+0.5)*dt
        tilted, base, first, second, extra = map(
            advance, (tilted, base, first, second, extra))
        for i, x in enumerate(grid):
            _, _, v, j = values(t, x)
            inc = dt*(v+j)
            tilted[i] *= exp(lam*inc-lam**2*dt*j)
            second[i] += 2*inc*first[i]+inc*inc*base[i]
            first[i] += inc*base[i]
            extra[i] += dt*j*base[i]
        tilted, base, first, second, extra = map(
            advance, (tilted, base, first, second, extra))
    errors = [0.0, 0.0, 0.0]
    for i, x in enumerate(grid):
        u, z, _, _ = values(end, x)
        assert abs(base[i]-u) < 1e-10
        errors[0] = max(errors[0], abs(tilted[i]-u*exp(lam*z)))
        if not t0:
            errors[1] = max(errors[1], abs(first[i]-u*z))
            errors[2] = max(errors[2], abs(second[i]-u*z*z-2*extra[i]))
    return errors


if __name__ == "__main__":
    resources()
    pins()
    constants()
    print("Zonal heat errors at t=0.5 for weight, conditional mean, second moment")
    for lam, start in [(1, 0), (0.5, 0), (-0.5, 0), (0.5, 0.25)]:
        low = run(32, 20, lam, start)
        high = run(256, 24, lam, start)
        assert max(high) < 2e-5
        assert all(x < 1e-10 or 35*x < y for x, y in zip(high, low))
        for n, errors in [(32, low), (256, high)]:
            use = errors[:1] if start else errors
            print("lambda %g start %g steps %d" % (lam, start, n),
                  *(format(x, ".3e") for x in use))
    print("peak resident bytes", resources(), file=sys.stderr)
