"""Finite algebra and quadrature controls for round 84. No continuum inference."""
from fractions import Fraction as Q
from itertools import product
from math import comb, cos, exp, fsum, pi, prod, sin
from os import PRIO_PROCESS, environ, getpriority
from resource import RUSAGE_SELF, getrusage
from sys import platform


def memory_check():
    rss = getrusage(RUSAGE_SELF).ru_maxrss
    assert rss * (1 if platform == "darwin" else 1024) < 1_500_000_000


def parity():
    """Two observations per hidden sign. Test the first component on all orbits."""
    signs = (-1, 1)
    words = list(product(signs, repeat=4))
    eyes = list(product(signs, repeat=2))
    tests = [b for b in product((0, 1), repeat=4) if sum(b) < 3]
    moments = {(y, w, b): Q(0) for y, w in eyes for b in tests}
    first = leak = force = variance = Q(0)
    for e in words:
        x = [(v*Q(1, 3), v*Q(1, 5)) for v in e]
        # Differentiate only x[0][0] at this point, keeping the other seven fixed.
        mass, score = {}, {}
        for u in words:
            mass[u] = prod(1+v*t for v, pair in zip(u, x) for t in pair)/16
            score[u] = u[0]/(1+u[0]*x[0][0])
        g = sum(mass.values())
        mean = sum(mass[u]*score[u] for u in words)/g
        varying = sum(mass[u]*(score[u]-mean)**2 for u in words)/g
        for changed in (False, True):
            density, derivative = {}, {}
            for y in signs:
                post = {u: mass[u]*(1+y*Q(2, 3)*(u[0] if changed else prod(u)))/2
                        for u in words}
                density[y] = sum(post.values())/g
                avg = sum(post[u]*score[u] for u in words)/sum(post.values())
                derivative[y] = avg-mean
                if not changed:
                    variance += (density[y]*varying -
                                 sum(post[u]*(score[u]-avg)**2 for u in words)/g)
            assert sum(density.values()) == 1
            for y, w in eyes:
                r = derivative[y]-derivative[w]
                moment = density[y]*density[w]*r
                if changed:
                    if (y, w) == (1, -1):
                        leak += moment
                    continue
                force += moment*r
                for b in tests:
                    moments[y, w, b] += moment*prod(v**k for v, k in zip(e, b))
                if (y, w) == (1, -1):
                    first += moment*prod(e[1:])
    assert all(v == 0 for v in moments.values())
    assert first and leak and force == 2*variance > 0
    print(f"PC84 zero moments {len(moments)}, first cubic {first/16}")
    print(f"force = twice variance drop {force/16}, leaked constant {leak/16}")


def rotor(n):
    """TL84. Integrate microscopic kernels using their raw label probabilities."""
    result = []
    for labelled in (False, True):
        total = square = cross = norm = 0.0
        for i in range(n):
            t = 2*pi*i/n
            def micro(h):
                return [(v, (1+v*h/0.75)/2*(1+0.75*v*cos(t))) for v in (-1, 1)]
            incoming, outgoing = micro(1/3), micro(-1/5)
            f, g = sum(w for _, w in incoming), sum(w for _, w in outgoing)
            m, b = -sin(t)/(3*f), sin(t)/(5*g)
            mass = f*(g if labelled else f)
            norm += mass
            square += mass*(b-m)**2
            cross += mass*(b-m)*(b-(b if labelled else m))
            def second(v):
                return -0.75*v*cos(t)/(1+0.75*v*cos(t))
            for c, wc in incoming:
                for a, wa in outgoing:
                    total += mass*(wc/f)*(wa/g)*(second(a)-second(c))
        assert abs(total-cross) < 2e-13*norm
        assert square/norm > 0.1
        if labelled:
            assert abs(total-square) > 0.1*norm
        result += [total/norm, square/norm]
    return result


def jackson(n):
    """AP84. Apply the iterated convolution to an even two-angle ratio."""
    angle = [2*pi*i/n for i in range(n)]
    k = 4
    weight = [(sin(k*t/2)/sin(t/2))**4 if i else k**4 for i, t in enumerate(angle)]
    kernel = [v/fsum(weight) for v in weight]
    def smooth(rows):
        return [[fsum(kernel[(i-j) % n]*x for j, x in enumerate(row)) for i in range(n)]
                for row in rows]
    def subtract(a, b):
        return [[x-y for x, y in zip(r, s)] for r, s in zip(a, b)]
    original = [[1/(1-0.15*cos(x)-0.25*cos(y)) for y in angle] for x in angle]
    errors = []
    residual = original
    for _ in range(3):
        convolved = list(zip(*smooth(zip(*smooth(residual)))))
        residual = subtract(residual, convolved)
        errors.append(max(abs(x) for row in residual for x in row))
    approx = subtract(original, residual)
    for row in approx + list(zip(*approx)):
        assert abs(fsum(x*cos((2*k-1)*t) for x, t in zip(row, angle))) < 1e-11
    assert errors[2] < errors[1] < errors[0]
    return errors


def area(n, steps):
    """DP84. Independently compute the entropy drop and integrated squared score."""
    def entropy(a):
        return fsum(a**(2*j)*(comb(2*j, j)/4**j)**2/(2*j*(2*j-1)) for j in range(1, 70))
    def fisher(a):
        nodes = [cos(2*pi*i/n) for i in range(n)]
        return fsum(a*a*((1-x*x)*y*y+x*x*(1-y*y))/(1+a*x*y)
                    for x in nodes for y in nodes)/(n*n)
    amp, end = 0.6, 0.375
    drop = entropy(amp)-entropy(amp*exp(-2*end))
    integ = end/(3*steps)*fsum((1 if i in (0, steps) else 4 if i % 2 else 2)
                                * fisher(amp*exp(-2*end*i/steps)) for i in range(steps+1))
    assert abs(drop-integ) < 1e-10 and abs(drop-integ/2) > 0.01
    # A circle frequency shifted down by a degree-two multiplier.
    # A cutoff ignoring the degree of the multiplier loses a nonzero term.
    assert 3**2 > 2*1**2 and 3**2 <= 2*(1**2+2**2)
    value = fsum(cos(3*2*pi*i/n)*cos(2*2*pi*i/n)*cos(2*pi*i/n)
                 for i in range(n))/n
    assert abs(value-0.25) < 1e-12
    return [drop, integ, value]


if __name__ == "__main__":
    priority = getpriority(PRIO_PROCESS, 0)
    assert priority > 0
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS"):
        assert environ[key] == "1"
    print(f"Nice level {priority}")
    memory_check()
    parity()
    answers = [rotor(n)+jackson(n)+area(n//2, 2*n) for n in (64, 128)]
    assert max(abs(x-y) for x, y in zip(*answers)) < 1e-10
    print("TL84 unlabelled difference, square, labelled difference, square")
    print(" ".join(f"{v+0.0:.10f}" if abs(v) > 1e-12 else "0.0000000000"
                   for v in answers[-1][:4]))
    print("AP84 sup errors at iterations 1 to 3")
    print(" ".join(f"{v:.10f}" for v in answers[-1][4:7]))
    print("DP84 entropy drop, score integral, frequency transfer")
    print(" ".join(f"{v:.10f}" for v in answers[-1][7:]))
    memory_check()
    print("Both grids and negative controls passed")
