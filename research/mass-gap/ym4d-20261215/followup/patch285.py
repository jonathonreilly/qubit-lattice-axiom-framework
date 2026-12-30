"""PP285. Finite checks only. Python 3.10+ and numpy. No Wilson data."""
from itertools import combinations, product
import numpy as np


def projections(n=3):
    sites = list(product(range(n), repeat=4))
    faces = list(combinations(range(4), 2))
    links = {(v, a): j for j, (v, a) in enumerate(product(sites, range(4)))}
    rows = {(v, a, b): j for j, (v, (a, b)) in enumerate(product(sites, faces))}
    curl = np.zeros((len(rows), len(links)))
    free = np.ones(len(rows), dtype=bool)

    def step(v, a):
        return tuple((w + (a == i)) % n for i, w in enumerate(v))

    for (v, a, b), j in rows.items():
        curl[j, links[v, a]] = curl[j, links[step(v, a), b]] = 1
        curl[j, links[v, b]] = curl[j, links[step(v, b), a]] = -1
        free[j] = max(v[a], v[b]) < n - 1
    periodic = curl @ np.linalg.pinv(curl, rcond=1e-10)
    cut = free[:, None] * curl
    box = cut @ np.linalg.pinv(cut, rcond=1e-10)
    assert np.linalg.matrix_rank(periodic - box, tol=1e-8) <= 2 * sum(~free)
    k = np.array(sites) * (2 * np.pi / n)
    a = 4 * np.sin(k / 2) ** 2
    symbol = np.zeros(len(sites))
    symbol[1:] = (a[1:, 1] + a[1:, 2]) / a[1:].sum(axis=1)
    variance = symbol.mean()
    adjacent = (symbol * np.cos(k[:, 0])).mean()
    assert 0 < adjacent < variance < .5
    for v in sites:
        j = rows[v, 1, 2]
        assert abs(periodic[j, j] - variance) < 1e-10
        for u in (0, 3):
            assert abs(periodic[j, rows[step(v, u), 1, 2]] - adjacent) < 1e-10
    print("periodic variance and neighboring covariance", variance, adjacent)


def decode(s=2, m=4):
    # Left and right exterior faces have separate leaves. Use all y, truth 0
    # by translation, allowing a wrong-class minimizer on every tie.
    es = [(i*m+t, i*m+(t+1)%m, int(t == m-1)) for i in range(s)
          for t in range(m)]
    es += [(i*m+t, (i+1)*m+t, 0) for i in range(s-1) for t in range(m)]
    code = [{sum((((g >> a) ^ (g >> b) ^ (z * w)) & 1) << j
                 for j, (a, b, w) in enumerate(es))
             for g in range(1 << (s*m-1))} for z in range(2)]
    assert len(code[0]) == len(code[1]) == 1 << (s*m-1)
    assert min(w.bit_count() for w in code[1]) == s
    # Minimal odd supports are simple crossing paths on this cylinder.
    paths = [w for w in code[1] if not any(p != w and (p & w) == p for p in code[1])]
    for a in range(1 << len(es)):
        # Compare the increase in cut rank by direct projection sizes.
        b = ((1 << len(es))-1) ^ a
        def projections(part, mask):
            return {w & mask for w in part}
        extra = sum(bool(projections(code[0], mask).isdisjoint(projections(code[1], mask)))
                    for mask in (a, b)) - 1
        def rank(part):
            return len(projections(part, a))*len(projections(part, b)) // len(part)
        assert rank(code[0] | code[1]) == rank(code[0])*2**extra
    bad = 0
    for y in range(1 << len(es)):
        d0, d1 = [min((y ^ w).bit_count() for w in part) for part in code]
        if d1 <= d0:
            bad += 1
            assert all(any((w & p) == p and 2 * (y & p).bit_count() >= p.bit_count()
                           for p in paths) for w in code[1] if (y ^ w).bit_count() == d1)
    # Compare the positive contraction for the clean observation against
    # the fixed-path injection bound. Take the product for two strips.
    lam = 8.0
    ratio = sum(np.exp(-lam*w.bit_count()) for w in code[1]) / sum(
        np.exp(-lam*w.bit_count()) for w in code[0])
    r = 3*np.exp(-lam/2)
    assert ratio**2 <= (m*r**s/(1-r))**2
    print("words, observations, possible errors including ties", len(code[0])*2,
          1 << len(es), bad)


def signs():
    for m in (4, 6, 8):
        for bits in product((1, -1), repeat=m):
            matrix = np.eye(m) - 2 * np.diag(bits) @ np.roll(np.eye(m), 1, axis=1)
            det = round(np.linalg.det(matrix))
            assert det == 1 - np.prod(bits) * 2**m
            assert (det % 3 == 0) == (np.prod(bits) == 1)
    print("signed integral shifts OK")


def seam():
    # A positive, nontrivial transfer. The time seam swaps arguments, including
    # the marked term, and a reflected norm uses both ordinary sheets.
    R = np.array([[1.0, .35, .11], [.35, .9, .22], [.11, .22, .5]])
    R /= np.linalg.eigvalsh(R)[-1]
    T = np.kron(R, R)
    U = np.eye(9).reshape(3, 3, 9).transpose(1, 0, 2).reshape(9, 9)
    f = np.array([0, 1, 1])
    delta = np.subtract.outer(f, f).reshape(9)
    A = T * np.exp(-.14 * np.outer(delta, delta))
    power = np.linalg.matrix_power
    M = 6
    for i, S in enumerate((np.eye(9), U)):
        denom = np.trace(power(T, M) @ S)
        assert np.isclose(denom, np.trace(power(R, (1+i)*M))**(2-i))
        for marks in product((0, 1), repeat=M):
            product_op = np.eye(9)
            for mark in marks:
                product_op = product_op @ (A if mark else T)
            actual = np.trace(product_op @ S)
            a = sum(marks)/M
            bound = np.trace(power(A.T @ A, M//2))**a * np.trace(power(T, M))**(1-a)
            assert actual <= bound + 1e-10
    print("time reflection including the joined seam OK")


if __name__ == "__main__":
    projections()
    decode()
    signs()
    seam()
