"""Exact HC262 checks. python3 half262.py. No numerical Wilson estimate."""
from fractions import Fraction as Q


def traces(l, width, anisotropic=False):
    # 2D Ising model with matching weight four, split in space.
    mask = (1 << width) - 1
    states = range(mask + 1)

    def rotate(x, k):
        return ((x << k) & mask) | (x >> (width - k))

    def agree(x, y):
        return width - (x ^ y).bit_count()

    w = [2 ** agree(x, rotate(x, 1)) for x in states]
    T = [[w[x] * w[y] * (2 if anisotropic else 4) ** agree(x, y)
          for y in states] for x in states]
    H = T
    for _ in range(l - 1):
        H = [[sum(r*s for r, s in zip(x, y)) for y in H] for x in T]
    sh = [rotate(x, width // 2) for x in states]
    a = sum(H[x][x] for x in states)
    b = sum(H[x][sh[x]] for x in states)
    c = sum(h*h for row in H for h in row)
    if l == 2:
        score = sum(Q(2 * u**3 * v, u*u + v*v)
                    for x in states for y in states
                    for u, v in [(T[x][y], T[x][sh[y]])])
        assert score == b
    return a, b, c


def run():
    a, b, c = traces(2, 6)
    d, e, f = traces(3, 4)
    assert b == e and c == f
    assert 0 < b < a and 0 < e < d
    assert Q(c, a*a) >= Q(f, d*d)*Q(b, a)**2
    assert Q(b, a) != Q(e, d)  # omitting the purity factors fails
    assert traces(2, 6, True)[1] != traces(3, 4, True)[1]
    x = Q(3, 5)
    assert (1 + x*x)/(1 + x)**2 == Q(17, 32)
    assert 1/(1 + x**8)**2 > Q(17, 18)
    assert Q(17, 18)*Q(3, 4)**2 == Q(17, 32)
    assert x**8 < Q(1, 31)
    assert (1 + (1/x)**2)/(1 + 1/x)**2 == Q(17, 32)
    assert 1/(1 + 1/x) < Q(1, 2)  # P<=p excludes the other root
    q = Q(1, 2)
    assert q*q/(1 + q*q) > Q(1, 8)
    assert (1 + Q(999, 1000)**2)/(1 + Q(999, 1000))**2 < Q(17, 32)
    print("HC262 cover, shift score, anisotropy, thresholds and controls passed")


if __name__ == "__main__":
    run()
