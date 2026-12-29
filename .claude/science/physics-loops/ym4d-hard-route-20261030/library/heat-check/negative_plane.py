"""Check the incidence count and differentiate the actual Wilson words.

Run with Python 3 and NumPy. The sampled Hessians are a diagnostic only.
No algebraic bound on the displaced face is used to differentiate it.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product

import numpy as np


def check(period, n, rng):
    def shift(x, i, s=1):
        y = list(x)
        y[i] = (y[i] + s) % period
        return tuple(y)

    def square(x, i, j):
        # Positive stored edges and orientation in the perimeter.
        return [(x, i, 1), (shift(x, i), j, 1),
                (shift(x, j), i, -1), (x, j, -1)]

    base = (0, 0, 0, 0)
    center = square(base, 0, 1)
    normals = list(product((2, 3), (-1, 1)))
    outer = [(shift(x, 1-i, s), i, sign)
             for (x, i, sign), s in zip(center, (-1, 1, 1, -1))]
    copies = [e for k, s in normals for e in square(shift(base, k, s), 0, 1)]
    varied = {(x, i): key for key, ring in zip("poq", (center, outer, copies))
              for x, i, _ in ring}
    counts = Counter()
    touching = []
    for x in product(range(period), repeat=4):
        for i, j in combinations(range(4), 2):
            word = square(x, i, j)
            key = "".join(sorted(varied.get((y, k), "") for y, k, _ in word))
            if key:
                counts[key] += 1
                touching.append(word)
    assert counts == Counter(pppp=1, qqqq=4, op=4, pq=16, o=20, q=64)
    rates = dict(p=Fraction(1), o=Fraction(1, 6), q=Fraction(1, 9))
    speed = sum(rates[key]**2 for key in varied.values())
    assert speed == Fraction(349, 81)

    eye = np.eye(n, dtype=complex)
    zero = np.zeros_like(eye)

    def unitary(size):
        z = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
        q, _ = np.linalg.qr(z)
        q[:, 0] /= np.linalg.det(q)
        return q

    edges = sorted({(x, i) for word in touching for x, i, _ in word})
    links = {e: unitary(n) for e in edges}
    for x, i, _ in center:
        links[x, i] = eye
    last = -eye.copy()
    last[2:, 2:] = unitary(n-2)
    links[center[-1][:2]] = last.conj().T
    for k, s in normals:
        for x, i, sign in center:
            start = x if sign == 1 else shift(x, i)
            links[start if s == 1 else shift(start, k, -1), k] = eye

    def derivative(direction):
        a, b, c = direction
        v = zero.copy()
        v[:2, :2] = [[1j*a, b+1j*c], [-b+1j*c, -1j*a]]
        jets = {edge: (u, zero, zero) for edge, u in links.items()}

        def insert(edge, w):
            x, i, sign = edge
            u = links[x, i]
            if sign == 1:
                jets[x, i] = (u, w @ u, w @ w @ u)
            else:
                jets[x, i] = (u, -u @ w, u @ w @ w)

        for e in center:
            insert(e, v)
        for e in copies:
            insert(e, v/9)
        for (x, i, sign), e, s in zip(center, outer, (-1, 1, 1, -1)):
            start = x if sign == 1 else shift(x, i)
            j = 1-i
            d = links[start, j] if s == 1 else links[shift(start, j, -1), j].conj().T
            insert(e, d.conj().T @ v @ d / 6)

        result = 0.0
        for word in touching:
            u, first, second = eye, zero, zero
            for x, i, sign in word:
                m, dm, ddm = jets[x, i]
                if sign == -1:
                    m, dm, ddm = (z.conj().T for z in (m, dm, ddm))
                second = second @ m + 2 * first @ dm + u @ ddm
                first = first @ m + u @ dm
                u = u @ m
            result -= np.trace(second).real / 2
        return result / float(speed)

    basis = np.eye(3)
    h = np.diag([derivative(v) for v in basis])
    for i, j in combinations(range(3), 2):
        h[i, j] = h[j, i] = (derivative(basis[i]+basis[j]) - h[i, i] - h[j, j])/2
    upper = np.linalg.eigvalsh(h)[-1]
    assert upper <= -2/349 + 1e-10
    if period < 6:
        print(f"period {period} SU({n}) random maximum {upper:.10f} no sheet test")
        return
    # A planar flux sheet. Every single incidence and every shared side
    # saturates its upper bound. The return sheet lies outside the patch.
    for x, i in edges:
        sheet = i == 1 and x[1] == 0 and x[0] in (0, period-1, period-2)
        links[x, i] = last.conj().T if sheet else eye
    saturated = np.array([derivative(v) for v in basis])
    np.testing.assert_allclose(saturated, -2/349, atol=1e-12, rtol=0)
    print(f"period {period} SU({n}) random maximum {upper:.10f} sheet {saturated[0]:.10f}")


if __name__ == "__main__":
    generator = np.random.default_rng(2576)
    for length, rank in product((5, 6, 8), (4, 5, 6)):
        check(length, rank, generator)
