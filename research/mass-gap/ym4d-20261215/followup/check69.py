"""Finite controls for round 69. Exact arithmetic except for Fourier quadrature."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product
import os
import resource
import sys


def resident():
    scale = 1 if sys.platform == "darwin" else 1024
    size = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * scale
    assert size < 2_000_000_000
    return size


def shift(z, i, n):
    return z[:i] + (z[i] + n,) + z[i + 1:]


def clean(a):
    return {k: x for k, x in a.items() if x}


def apply(a, up):
    """Sparse oriented cubical incidence, or its counting transpose."""
    out = defaultdict(int)
    for (z, axes), x in a.items():
        for i in range(4):
            if (i in axes) == up:
                continue
            sign = (-1) ** sum(j < i for j in axes)
            dest = tuple(sorted(set(axes) ^ {i}))
            out[z, dest] -= sign * x
            out[shift(z, i, -1 if up else 1), dest] += sign * x
    return clean(out)


def images(axes, a, wrong=False):
    electric = 0 in axes
    h = defaultdict(int)
    for t, x, y, z in product(range(-2, 3), range(-1, 2),
                              range(-1, 2), range(-1, 2)):
        v = (3 - abs(t)) * (1 + 3*x*x + 5*y*y + 7*z*z)
        h[(t + a, x, y, z), axes] += v
        offset = int(electric and not wrong)
        sign = 1 if electric or wrong else -1
        h[(t - a - offset, x, y, z), axes] += sign * v
    return clean(h)


def check_half_space():
    good = negative = bottom = 0
    for axes in combinations(range(4), 2):
        for a in range(int(0 not in axes), 5):
            face = images(axes, a)
            edge, cube = apply(face, False), apply(face, True)
            assert not any(z[0] == 0 and 0 not in b for z, b in edge)
            suspect = apply(images(axes, a, True), False)
            negative += any(z[0] == 0 and 0 not in b for z, b in suspect)
            active = {k: v for k, v in edge.items() if k[0][0] >= 0}
            above = {k: v for k, v in cube.items() if k[0][0] >= 0}
            got = defaultdict(int, apply(active, True))
            for k, v in apply(above, False).items():
                got[k] += v
            # The comparison uses the scalar nearest-neighbor stencil
            # and the bottom incidence, without either exterior operator.
            want = defaultdict(int)
            for (z, b), v in face.items():
                want[z, b] += 8 * v
                for i in range(4):
                    for n in (-1, 1):
                        want[shift(z, i, n), b] -= v
            want = {k: v for k, v in want.items()
                    if k[0][0] > 0 or (k[0][0] == 0 and 0 in k[1])}
            for (z, b), v in above.items():
                if z[0] == 0 and b[0] == 0:
                    want[z, b[1:]] = -v
                    bottom += 1
            assert clean(want) == clean(got)
            good += 1
            resident()
    assert good == 27 and negative > 0 and bottom > 0
    print(f"half-space identities {good}, bottom entries {bottom}, "
          f"wrong images with active bottom links {negative}")


def multiply(q, r):
    a, b, c, d = q
    w, x, y, z = r
    return (a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
            a*y-b*z+c*w+d*x, a*z+b*y-c*x+d*w)


def sub(q, r):
    return tuple(a-b for a, b in zip(q, r, strict=True))


def colors():
    basis = [tuple(int(i == j) for i in range(4)) for j in range(1, 4)]
    zero = (0, 0, 0, 0)
    count = 0
    for u, v in product(basis, repeat=2):
        # Exact linear coefficient of (1+tu)v(1-tu).
        comm = sub(multiply(u, v), multiply(v, u))
        assert (comm == zero) == (u == v)
        assert sum(x*x for x in comm) == 4 * (u != v)
        count += comm != zero
    assert sub(multiply(basis[0], basis[0]), zero)[0] == -1
    print(f"aligned commutators 3 zeros, misaligned nonzeros {count}")


def powers():
    # lambda=L^3, D=L, R=L^2. Logarithms are suppressed.
    for k in range(2, 15):
        L = 2**k
        lam = L**3
        for r in [2**j for j in range(2*k+1)]:
            if r <= L:
                error = Fraction(r*r, lam**2)
            else:
                error = max(Fraction(1, r*lam), Fraction(r, lam**2),
                            Fraction(1, lam*L))
            assert error <= Fraction(1, L**4)
        assert Fraction(L**5, lam**4) > Fraction(1, L**8)
        resident()
    print("13 dyadic parameter sets, core and exterior powers pass")
    print("termwise replacement exceeds squared target on all 13")


def tree_and_mask():
    count = bad = 0
    for bits in (3, 4, 5):
        side = 2**bits
        for p in product(range(side), repeat=3):
            for order in [(0, 1, 2), (1, 0, 2)]:
                pos = [0, 0, 0]
                for k in reversed(range(bits)):
                    for i in order:
                        if p[i] & (1 << k):
                            if i == 0:
                                if order[0] == 0:
                                    assert pos[1] % 2 == 0
                                    count += 1 << k
                                elif pos[1] % 2:
                                    bad += 1 << k
                            pos[i] += 1 << k
                assert tuple(pos) == p
        resident()
    assert bad > 0
    print(f"first-axis tree steps {count}, forbidden 0, reversed order hits {bad}")


def temporal():
    # Solve the cyclic tridiagonal system by elimination, then difference.
    total = 0
    for period in (16, 28):
        for q in map(Fraction, ("1/2", "3/4", "9/10")):
            a = [[(q+1/q if i == j else
                   Fraction(-int((i-j) % period in (1, period-1))))
                  for j in range(period)] + [Fraction(int(i == 0))]
                 for i in range(period)]
            for i, row in enumerate(a):
                pivot = row[i]
                row[:] = [x / pivot for x in row]
                for j, other in enumerate(a):
                    if j != i and other[i]:
                        factor = other[i]
                        other[:] = [x-factor*y for x, y in zip(other, row, strict=True)]
            for n in range(1, period//2+1):
                got = a[n-1][-1] - a[n+1][-1]
                assert got == (q**n-q**(period-n))/(1-q**period)
                assert (got > 0) == (2*n < period)
                total += 1
    print(f"cyclic mixed kernel identities {total}, including midpoint zeros")


def matmul(*matrices):
    result = matrices[0]
    for matrix in matrices[1:]:
        cols = list(zip(*matrix, strict=True))
        result = [[sum(x*y for x, y in zip(row, col, strict=True))
                   for col in cols] for row in result]
    return result


def trace(*matrices):
    return sum(row[i] for i, row in enumerate(matmul(*matrices)))


def reflection():
    t = [[6, 2, 1], [2, 5, 2], [1, 2, 4]]
    b = [1, -1, 0]
    mark = [[int(i == j)*v for j in range(3)] for i, v in enumerate(b)]
    for period in (48, 64, 96):
        p = [[[int(i == j) for j in range(3)] for i in range(3)]]
        for _ in range(period):
            p.append(matmul(p[-1], t))
        z = trace(p[-1])
        # Sum over the middle state for B(next)-B(previous).
        k = [[p[2][i][j]*(b[j]-b[i]) for j in range(3)] for i in range(3)]
        h = period//2
        cor = {n: -trace(k, p[n-2], k, p[period-n-2]) for n in range(2, h+1)}
        assert all(x > 0 for x in cor.values())
        for n in range(3, h):
            assert cor[n]**2 <= cor[n-1]*cor[n+1] and cor[n] >= cor[n+1]
        for n in (4, 8):
            mix = trace(k, p[n-1], mark, p[period-n-1])
            assert 0 < mix**2 <= z*cor[2*n]
        for n in range(16, h+1):
            assert cor[n]**8 * cor[8]**(n-16) >= cor[16]**(n-8)
    print("three periods of one positive transfer, reflection and secant pass")


def poisson():
    # Fourier quadrature after integrating over the two angles for
    # displacement (1/2,0,0) and transverse multiplier p_2^2.
    from math import cos, fsum, pi, sin, exp

    def integrand(x, a):
        t = x/(2*a)
        if t < 0.02:
            angular = 1/3-t*t/30+t**4/840-t**6/45360
        else:
            angular = (sin(t)-t*cos(t))/t**3
        return x**4 * exp(-x) * angular

    for a in (4, 8, 16, 32):
        step = 1/512
        integral = step * fsum(integrand(i*step, a) for i in range(64*512))
        got = integral / (2*pi**2*a**5)
        expect = 4*a/(pi**2*(a*a+0.25)**3)
        assert got > 0 and abs(got/expect-1) < 1e-10
    print("four transverse Poisson comparisons, relative errors below 1e-10")


def twists():
    def inv(q):
        return (q[0], -q[1], -q[2], -q[3])

    def chain(step, count):
        out = [(1, 0, 0, 0)]
        for _ in range(count):
            out.append(multiply(out[-1], step))
        return out

    def sq(q):
        return sum(x*x for x in q)

    def face(a, b):
        return multiply(multiply(a, b), multiply(inv(a), inv(b)))

    cases = 0
    for side, k in product((8, 16), (4, 8)):
        # Rational unit quaternion step close to an angle 1/(4sk).
        n = 8*side*k
        c, t = Fraction(n*n-1, n*n+1), Fraction(2*n, n*n+1)
        pos, cross = (c, t, 0, 0), (c, 0, t, 0)
        second = chain(pos, k)[::-1]
        energies = []
        readings = []
        for step in (pos, inv(pos), cross):
            first = chain(step, k)
            kinetic = sum(sq(sub(path[i], path[i-1]))/2
                          for path in (first, second) for i in range(1, k+1))
            spatial = [1-face(a, b)[0] for a, b in zip(first, second, strict=True)]
            assert kinetic == 2*k*(1-c)
            energies.append(side**3*(kinetic+sum(spatial)))
            readings.append(first[1][1])
            d = k//2
            if step == cross:
                chord = sub(face(first[d], second[d]), (1, 0, 0, 0))
                assert sq(chord) == 4*second[d][1]**4 > 0
            elif step == inv(pos):
                # Ordered winding product at the two midpoint signs.
                minus = multiply(first[d], second[d])
                plus = multiply(second[d], second[d])
                assert chain(minus, side)[-1][0] != chain(plus, side)[-1][0]
            cases += 1
        assert energies[0] == energies[1] < energies[2]
        assert readings == [t, -t, 0]
    print(f"flat twist arcs {cases}, two equal minima, transverse barrier positive")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    assert os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[name] == "1"
    check_half_space()
    colors()
    powers()
    tree_and_mask()
    temporal()
    reflection()
    poisson()
    twists()
    print(f"nice {os.getpriority(os.PRIO_PROCESS, 0)} peak bytes {resident()}",
          file=sys.stderr)
