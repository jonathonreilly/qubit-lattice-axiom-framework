"""AF219. Test width shifts, triangular tails and a failing fixed-lag control."""
from fractions import Fraction as F
from itertools import product


def check():
    t = (F(1, 4), F(6, 7), F(3, 8))
    u = (F(-3), F(1), F(4))
    v = (F(1), F(-5), F(2))

    def pair(a, b, n):
        return sum(x*y*z**n for x, y, z in zip(a, b, t))

    for p, q in product((0, 1), repeat=2):
        for n in range(2, 32):
            k = n-p
            shifted = n-p+q
            assert pair(u, v, k)**2 <= pair(u, u, n-p)*pair(v, v, shifted-q)
            assert pair(v, v, shifted-q) == pair(v, v, k)
    print("All four width pairs, correct shared power")

    for p in (0, 1):
        length = 32
        start = 8
        row = [pair(u, u, n-p) for n in range(1, length)]
        square = sum(pair(u, u, j-i-p) for i in range(length)
                     for j in range(i+1, length))
        assert square == sum((length-n)*x for n, x in enumerate(row, 1))
        tri = sum((1-F(n, length))*x for n, x in enumerate(row, 1) if n >= start)
        assert sum(row[start-1:length//2]) <= 2*tri
    print("Positive triangular tails dominate through half length")

    for m in [16, 64, 256]:
        lam = 1-F(1, m)
        mass = 1-lam
        assert mass/(1-lam) == 1 and mass*lam**m/(1-lam) > F(1, 4)
        assert all(mass*lam**k <= F(1, m) for k in range(8))
    print("Shrinking atom passes fixed lags but retains inverse moment one")


if __name__ == "__main__":
    check()
