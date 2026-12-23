"""Independent finite Hodge and exponent controls for LC and FT175i."""
from fractions import Fraction as Q
from itertools import combinations

import numpy as np


def difference(f, i):
    return np.roll(f, -1, i) - f


def adjoint(f, i):
    return np.roll(f, 1, i) - f


def d(f, degree):
    out = {}
    for group in combinations(range(4), degree+1):
        out[group] = sum((-1)**r*difference(f[group[:r]+group[r+1:]], i)
                         for r, i in enumerate(group))
    return out


def star(f, degree):
    out = {}
    for group in combinations(range(4), degree-1):
        out[group] = sum((-1)**sum(j < i for j in group)
                         * adjoint(f[tuple(sorted(group+(i,)))], i)
                         for i in range(4) if i not in group)
    return out


def check(n, sides, m):
    shape = (n,)*4
    face = {a: np.zeros(shape) for a in combinations(range(4), 2)}
    rectangle = face[(0, 2)]
    b, h = sides
    rectangle[:b, 0, :h, 0] = 1
    current = star(face, 2)
    assert sum(np.count_nonzero(v) for v in current.values()) == 2*(b+h)
    assert not np.any(star(current, 1)[()])
    tau = 1/32
    q = face
    g = {a: np.zeros(shape) for a in face}
    for _ in range(m):
        for a in g:
            g[a] += tau*q[a]
        q = {a: v + tau*sum(difference(v, i)+adjoint(v, i) for i in range(4))
             for a, v in q.items()}
    exact = d(star(g, 2), 1)
    coexact = star(d(g, 2), 3)
    residual = max(np.max(abs(face[a]-q[a]-exact[a]-coexact[a])) for a in face)
    assert residual < 1e-12 and max(np.max(abs(v)) for v in coexact.values()) > 0.05
    # Transform only the surface itself. Supply the two analytic boundary symbols.
    sin2 = 4*np.sin(np.pi*np.fft.fftfreq(n))**2
    lam = sum(sin2.reshape((1,)*i+(n,)+(1,)*(3-i)) for i in range(4))
    green = tau*sum((1-tau*lam)**l for l in range(m))
    cost = np.mean(abs(np.fft.fftn(rectangle))**2*green
                   * (sin2[:, None, None, None]+sin2[None, None, :, None]))
    direct = np.sum(rectangle*exact[(0, 2)])
    assert 0 < direct and abs(cost-direct) < 1e-11
    return residual, abs(cost-direct)


if __name__ == "__main__":
    results = [check(n, sides, m) for n in (7, 10)
               for sides in ((1, 1), (2, 5), (5, 4)) for m in (4, 9)]
    print("cases", len(results), "max Hodge and spectral errors", *map(max, zip(*results)))
    # Worst powers as A descends to 14 and lambda rises to 1/2.
    a, h, m = Q(14), Q(61, 20), Q(28, 5)
    assert 2*h > m and 3*h/4-m < -3 and -a+4*h-m < -3
    assert 8+h+m/2-a < 0 < 8+2*h+m/2-a
    assert 4+2+6-a == -2 and 6-a/2 == -1
    assert -a/4+Q(3, 8) < -Q(31, 10) and Q(31, 10)*Q(98, 100) > 3
    assert Q(1, 2)+2+Q(3, 10)-a/2+3 < 0
    assert 1+4+Q(3, 10)-a/2 < 0
    q = Q(28, 29)
    assert 2-Q(1, 12) < 2*q < 2-Q(1, 16)
    assert Q(51, 100)+Q(5, 6)-q < Q(38, 100)
    assert q-Q(89, 100) > Q(7, 100)
    print("route derivative margin", a-8-h-m/2, "outer margin", 2*q-2+Q(1, 12))
