"""Finite controls for round 71. Run with assertions and one numeric thread."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import cosh, exp, fsum, pi, sin, sinh, sqrt, asinh
import os
import resource
import sys


def monitor():
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) >= 10
    for var in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        assert os.environ[var] == "1"
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    assert peak < 2_000_000_000
    return peak


def budget():
    # Logarithms omitted. Track powers of lambda in the squared costs too.
    half, third, quarter = F(1, 2), F(1, 3), F(1, 4)
    outer = []
    for R in (half, F(5, 8), F(3, 4)):
        for r in (half, R):
            U = min(R, F(5, 8))
            b = max(R/2-1, 2*R-2)
            square = [-1, -2*r, r-2, U-2, R-2, -1-r]
            suffix = [-3*quarter/2, quarter/2-1, -2*r+2*quarter, -1]
            near = [-5*r/4+3*quarter/2, quarter-r, b, 3*quarter/2-1,
                    -2*r+2*quarter]
            tail = [1-2*U, -third, -quarter, U-1]
            outer.append(max(F(max(square))/2, r-1+max(suffix+near+tail)))
            assert max(r/2, r+R/2-1)-1 <= -half  # VI71 strip
    assert max(outer) == -half
    assert F(3, 4)-1 > -half  # remove the strip restriction
    print("UF71 exterior power", max(outer), "unrestricted absolute derivative", -quarter)
    end = F(17, 18)
    for m in (F(79, 100), end):
        R, u, eta = F(3, 4), half, F(1, 200)
        b = m*(half+eta)-1
        plane = [b+3*m/2+R-2, 2*b+m+R-1, b+m/2,
                 b+(m+R)/2-half, 2*m-2, 2*b+2*m+R-2,
                 b+2*m-2, 2*m+b-F(3, 2)]
        assert max(plane) < 0
        H, S, d, L, p = 3*m-2, 2*third, F(1, 6), half, F(3, 5)
        costs = dict(near=d-1, delete=-third-L, contact=S-1-L,
                     curl=u-2*m, suffix=-3*p/2, sweep=-2*m+p,
                     third=-2*m+u+3*L/4+m*eta, short=-2*m+d/2+L,
                     phase=-2*m+u+S-L+max(0, 2*S-1),
                     hit_face=-2*m+3*S/2, hit_color=u-2*m+5*S/4-1,
                     path=S-2, reset=-1)
        restored = {k: H+v for k, v in costs.items()}
        assert max(restored.values()) <= 0
        print("PS71 mesh", m, "plane max", max(plane),
              "bulk max", max(restored.values()))
    tight = [k for k, v in restored.items() if v == 0]
    assert tight == ["near", "delete", "contact"]
    assert H-2*m+2*p > 0  # using only the number of possible centers
    assert H+m*(half+eta)-1 > 0  # every triple at full box cost
    print("tight", *tight, "wrong sweep", H-2*m+2*p,
          "wrong triple", H+m*(half+eta)-1)
    for scale, expect in ((end/2, (F(19, 144), F(13, 72))),
                          (F(2, 5), (F(5, 16), F(13, 40)))):
        loss = scale-F(7, 2)*(scale-F(3, 8)), scale-3*(scale-F(3, 8))
        assert loss == expect
        print("RE71 block savings", scale, *loss)


def seam(r, offset):
    # Count common sides of a one-site neighborhood intersected with t>=0.
    def size(x, time):
        lo, hi = max(0, x-1) if time else x-1, x+1
        j = 1
        shift = offset if time else (64*r)//3
        while (lo+shift)//j != (hi+shift)//j:
            j *= 2
        return j

    def box(radius):
        histogram = Counter(size(x, False) for x in range(-radius, radius+1))
        triples = Counter()
        for a, b, c in product(histogram, repeat=3):
            triples[max(a, b, c)] += histogram[a]*histogram[b]*histogram[c]
        out = Counter()
        for t in range(radius+1):
            for j, count in triples.items():
                out[max(j, size(t, True))] += count/(1+t)**1.5
        return out

    counts = box(r)
    counts.subtract(box(r//2))
    return max(j*v/r**3 for j, v in counts.items())


def boundary():
    for r in (16, 64, 256, 1024):
        good = seam(r, (64*r)//3)
        bad = seam(r, 2*r-1)  # large child seam one step off the plane
        assert good < 300 and bad >= r
        print(f"BR71 r={r} weighted max {good:.5f} misplaced {bad:.5f}")
    assert bad > 10*good


def mul(a, b):
    w, x, y, z = a
    t, u, v, h = b
    return (w*t-x*u-y*v-z*h, w*u+x*t+y*h-z*v,
            w*v-x*h+y*t+z*u, w*h+x*v-y*u+z*t)


def inv(a):
    return a[0], -a[1], -a[2], -a[3]


def minus(a, b):
    return tuple(x-y for x, y in zip(a, b))


def norm(a):
    return sqrt(sum(x*x for x in a))


def unit(a):
    return tuple(x/norm(a) for x in a)


def ad(a, v):
    return mul(mul(a, v), inv(a))


def transport():
    # Perturb a negative traversal directly, keeping the inner path fixed.
    A, U, B, P = map(unit, [(2, 3, -4, 1), (1, 2, 3, 4),
                            (2, 0, 5, 3), (1, 0, -4, 3)])
    e = (0, 1, 0, 0)
    generator = ad(inv(P), e)
    prefix = mul(A, inv(U))
    for mismatch in (0.0, .01, .001):
        endpoint = mul(mul(P, B), unit((1, 0, mismatch, 0)))
        suffix = mul(B, inv(endpoint))

        def read(t):
            moved = mul(unit((1, *(t*x for x in generator[1:]))), U)
            return ad(mul(mul(A, inv(moved)), suffix), e)

        y = read(0)
        dt = 1e-6
        actual = tuple(x/(2*dt) for x in minus(read(dt), read(-dt)))

        def predicted(path):
            v = ad(path, generator)
            return minus(mul(y, v), mul(v, y))

        error = norm(minus(actual, predicted(prefix)))
        wrong = norm(minus(actual, predicted(A)))
        assert error < 2e-8 and wrong > .1
        assert norm(actual) <= 4*mismatch + 2e-8
        print(f"BR71 inverse step {mismatch:g} response {norm(actual):.7f}"
              f" wrong-prefix error {wrong:.6f}")


def crossing():
    # Finite positive return with independent Q8 links, two paths share link 0.
    states = [tuple(sign*int(i == j) for i in range(4))
              for j in range(4) for sign in (-1, 1)]
    beta = 3
    weights = [exp(beta*g[0]) for g in states]
    z = fsum(weights)
    alpha = fsum(w*g[0] for w, g in zip(weights, states))/z
    # Average f over an independent uniform starting triple. Cross terms
    # vanish in that average. Use the shared rotation on the left and
    # the other two on the right (the kernel is central). Conjugating
    # the relative rotations by the starting products preserves their law.
    def delta(a, b):
        return 2-2*mul(a, b)[0]

    one = fsum(weights[i]*weights[j]*weights[k] *
               (delta(states[i], states[j])+delta(states[i], states[k]))/4
               for i, j, k in product(range(8), repeat=3))/z**3
    assert abs(one-(1-alpha**2)) < 1e-12
    paths = ({0, 1}, {0, 2})
    overlap = sum(len(P & Q) for P in paths for Q in paths)/4
    assert overlap == sum(a*a for a in (1, .5, .5)) == 1.5
    assert sum(len(P) for P in paths)/4 != overlap
    for t in range(1, 21):
        assert 1-alpha**(2*t) <= t*one+1e-12
    print(f"GX71 mean overlap {overlap:g} one-step Q8 increment {one:.8f}")


def gaussian():
    # Schur elimination of a massive Dirichlet time chain for each nonzero
    # momentum, compared with prediction from three periodic covariance rows.
    for d in (4, 8, 16, 32):
        for q in (F(1, 9), F(1, 2), F(5, 3)):
            pivot = 2+q
            diag = [1/pivot]
            for _ in range(2*d-2):
                diag.append(1/(pivot-diag[-1]))
            drop = float(diag[2*d-2]-diag[d-2])
            w = 2*asinh(sqrt(q)/2)

            def cov(t):
                return cosh((2*d-t)*w)/(2*sinh(w)*sinh(2*d*w))

            cond = cov(0)-2*cov(d)**2/(cov(0)+cov(2*d))
            gain = (cov(d-1)-cov(d)*(cov(1)+cov(2*d-1))/(cov(0)+cov(2*d)))
            assert abs(gain**2/cond/drop-1) < 1e-10
            assert abs(sinh(w)/sinh(2*d*w)/drop-1) < 1e-10
        n = 6*d
        modes = [(sin(pi*j/n)**2, 1 if j in (0, n//2) else 2)
                 for j in range(n//2+1)]

        def values():
            for (x, a), (y, b), (z, c) in product(modes, repeat=3):
                if x+y+z:
                    w = 2*asinh(sqrt(x+y+z))
                    yield a*b*c*sinh(w)/sinh(2*d*w)

        scaled = 4*d**4*fsum(values())/n**3
        assert .07 < scaled < .25
        print(f"Gaussian transverse control d={d} d^4 j/beta={scaled:.8f}")
        monitor()


if __name__ == "__main__":
    monitor()
    budget()
    boundary()
    transport()
    crossing()
    gaussian()
    print("finite controls passed")
    print("peak bytes", monitor(), file=sys.stderr)
