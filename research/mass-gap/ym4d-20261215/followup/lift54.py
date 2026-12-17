"""LT54. Rational checks on a three-row example, no Wilson estimates."""
from itertools import product
from math import comb
from sympy import Matrix, Rational as R, eye, ones, symbols, integrate


def main():
    # Symmetric stochastic. Strict diagonal dominance proves positivity.
    x = Matrix([[51, 12, 1], [12, 44, 8], [1, 8, 55]]) / 64
    a = (0, 2)
    j = Matrix([[1, 0], [R(3, 5), R(2, 5)], [0, 1]])
    assert ((eye(3) - x) * j)[1, :] == Matrix([[0, 0]])
    h = (x * j).extract(a, (0, 1))
    assert j.T * (eye(3) - x) * j == eye(2) - h
    assert h[0, 1] > x[0, 2]
    print("direct and returning crossing", x[0, 2], h[0, 1])

    p = 3
    alpha = R(1, 2 * p)
    d = eye(3)
    for i in a:
        d[i, i] -= alpha
    s = alpha * h * (eye(2) - (1 - alpha) * h).inv()
    full = x * (eye(3) - d * x).inv()
    assert s == alpha * full.extract(a, a)
    assert s != full.extract(a, a)  # missing geometric normalization
    assert s * ones(2, 1) == ones(2, 1)

    # Compare path enumeration against the exact discarded resolvent terms.
    n = 6
    tail = 0
    for start in a:
        for path in product(range(3), repeat=n):
            w, prev = R(1, 3), start
            for y in path:
                w *= x[prev, y] * d[y, y]
                prev = y
            tail += w
    terms = sum((x * (d * x)**i for i in range(n)), 0 * eye(3))
    assert tail == sum(s - alpha * terms.extract(a, a)) / 3
    assert tail != sum(s - alpha * terms.extract(a, a)) / 2
    print("discounted occupation", tail)

    # Scalar recurrence independent of the resolvent computation above.
    for m in range(1, 18):
        for t in (R(-1), R(-1, 3), R(0), R(2, 5), R(15, 16), R(1)):
            cheb = [R(1), t]
            for k in range(2, m + 1):
                cheb.append(2 * t * cheb[-1] - cheb[-2])
            probs = [(abs(2 * i - m), R(comb(m, i), 2**m)) for i in range(m + 1)]
            assert sum(q * cheb[i] for i, q in probs) == t**m
            for cut in range(1, m + 1):
                stopped = sum(q * cheb[min(i, cut)] for i, q in probs)
                assert abs(stopped - t**m) <= 2 * sum(q for i, q in probs if i > cut)

    # Convolve independent geometric counts. Reusing one draw changes the law.
    law = {0: R(1)}
    horizon = 40
    for i in range(1, 7):
        nxt = {}
        for l in range(i, horizon + 1):
            nxt[l] = sum(v * R(1, p) * R(p - 1, p)**(l - k - 1)
                         for k, v in law.items() if k < l)
            base = alpha * (1 - alpha)**(l - 1)
            mass = R(comb(l - 1, i - 1)) * R(1, 2*p-1)**(i-1) * R(2*p-2, 2*p-1)**(l-i)
            assert nxt[l] == 2**i * base * mass <= 2**i * base
        if i == 2:
            assert nxt[3] > 0  # twice a shared positive integer is even
        law = nxt
    v = symbols("v")
    mixed = integrate(4 * (1 - v)**3 * (1 - alpha * v)**n, (v, 0, 1))
    assert mixed > (1 - alpha)**n
    print("full set, fixed and averaged discount", (1 - alpha)**n, mixed)


if __name__ == "__main__":
    main()
