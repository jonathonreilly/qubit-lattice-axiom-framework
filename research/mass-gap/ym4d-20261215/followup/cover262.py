"""SC262. Exact finite geometry, sign and power checks. No physical inference."""
from fractions import Fraction as Q
from itertools import product


def ring(length, shift):
    return sum(2**sum(int(x[i] == x[(i+j) % length])
                      for j in (1, shift) for i in range(length))
               for x in product((0, 1), repeat=length))


def packing(s, R):
    w = R//4
    occupied = set()
    n = 0
    for x in range(s):
        pair = {(x+z+j) % s for z in (0, R) for j in range(w)}
        if not (pair & occupied):
            n += 1
            occupied.update((y+j) % s for y in pair for j in (-1, 0, 1))
    assert 4*(2*w+1)*n >= s and 2*w*n <= s


def sectors():
    # Parity projection for four geometric occupations.
    q = [Q(1, 4), Q(1, 2), Q(1, 8), Q(2, 3)]
    a, b = [((1-q[i])/(1+q[i])) for i in range(2)], q[2:]
    a, b = a[0]*a[1], (1-b[0])*(1-b[1])/((1+b[0])*(1+b[1]))
    weights = {}
    for w in product((0, 1), repeat=4):
        if sum(w) % 2 == 0:
            x = 1
            for p, k in zip(q, w):
                x *= p**k
            weights[w] = x
    d = sum((-1)**sum(w[:2])*p for w, p in weights.items()) / sum(weights.values())
    assert d == (a+b)/(1+a*b) and d != a
    # Rational cosines of powers of (3+4i)/5.
    u, v = Q(1), Q(3, 5)
    for j in range(1, 25):
        assert 1-v <= j*j*Q(2, 5)
        if j == 2:
            assert 1-v > j*Q(2, 5)
        u, v = v, 2*Q(3, 5)*v-u


if __name__ == "__main__":
    # One-step spin toy on a quotient of a cyclic square cover.
    for q in (5, 7, 11):
        for a in range(1, q):
            assert ring(q, a) == ring(q, pow(a, -1, q))
    assert ring(7, 1) != ring(7, 2)
    for s in range(16, 85, 2):
        for R in range(8, s//2+1):
            packing(s, R)
    sectors()
    print("SC262 cyclic covers, common powers, interval packing and parity passed")
