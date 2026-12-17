"""TC46 finite algebraic tests on exact comparison inputs, never Wilson data."""
from fractions import Fraction as Q
from itertools import product


def closure():
    # Half-period kernel on a visible bit and one charged bit.
    # The two Fourier blocks are positive definite and do not commute.
    a, b = ((5, 2), (2, 5)), ((2, 1), (1, 1))
    def k(x, y):
        i, j = x // 2, y // 2
        return Q(a[i][j] + (-1) ** (x ^ y) * b[i][j], 14)
    def proj(x, y):
        return Q(a[x // 2][y // 2], 14)
    pairs = list(product(range(4), repeat=2))
    w = [sum(k(x, y) * k(x, y ^ f) for x, y in pairs) for f in (0, 1)]
    mass = sum(w) / 2
    assert mass == 1 + Q(3, 7) ** 2
    wrong = 0
    swap = 0
    for x, y in pairs:
        weighted = sum(k(x, y ^ a1)*k(x, y ^ a1 ^ f)
                       for a1, f in product(range(2), repeat=2))/(4*mass)
        assert weighted == proj(x, y)**2 / mass
        uniform = sum(k(x, y ^ a1)*k(x, y ^ a1 ^ f) / w[f]
                      for a1, f in product(range(2), repeat=2))/4
        wrong += abs(uniform - weighted)
        for u, v in pairs:
            d, e = proj(x, y)*proj(u, v), proj(x, v)*proj(u, y)
            swap += d*d*(2*d*e)/(d*d + e*e)
    assert wrong > 0
    assert swap == 1 + Q(3, 7) ** 4
    print("Neutral collision", swap / mass**2, "wrong mixture TV", wrong/2)


def periods():
    early = late = 0
    for v in (16, 32, 66, 128, 258):
        for k in range(4, v//2 + 1):
            for n in (v, v+2, 2*v, 8*v+2, v**2):
                multiplier = 1 + (1-Q(v, n))/(Q(v, k)-1)
                assert multiplier == (1-Q(k, n))/(1-Q(k, v))
                assert 1 <= multiplier <= 2
                if k > v//4:
                    continue
                for b in sorted({k, k+1, 2*k, n, n+1, n**2}):
                    scale = 1
                    while 2*scale*v <= n and 2*scale*k <= b:
                        scale *= 2
                    p = Q(b, scale*k)
                    assert p*scale == Q(b, k) and p >= 1
                    if p <= 2:
                        assert 2*b <= scale*v
                        assert 8*Q(n,scale*v)**3/128**2 <= Q(n*k, v*b)**3
                        early += 1
                    else:
                        assert n < 2*scale*v
                        late += 1
    print("Aspect secants and powers, early and late", early, late)


def strips():
    count = 0
    for j in (512, 530, 1024, 2050, 4098):
        for s in (j, 8*j+2, 1024*j):
            periods = (s, j, s)
            for i, detour in enumerate((1, 2, 1)):
                x, y, z = periods[i], periods[detour], periods[3-i-detour]
                assert z == s
                for w in (4, j//64):
                    d = j//(2*w)
                    a = w.bit_length()
                    assert Q(x, w*d) <= 3*Q(s, j)
                    assert Q(x, w*d)*Q(j,s) <= 3  # exponent price / rho
                    for strip in range(d):
                        heights = {2*w*strip + i*w//a for i in range(a)}
                        assert len(heights) == a
                        assert max(heights)+w-1 < 2*w*(strip+1) <= y
                    count += 1
    # Keeping the short side in the wrong place loses a diverging s/j.
    assert (1024*j+2)//j == 1024
    print("Long-axis averages and short-side strips", count)


if __name__ == "__main__":
    closure()
    periods()
    strips()
