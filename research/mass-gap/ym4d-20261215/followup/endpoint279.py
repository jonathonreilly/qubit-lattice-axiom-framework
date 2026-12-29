"""EP279. Exact bivariate identity and decimal path controls. Standard library."""
from decimal import Decimal as D, getcontext
from itertools import product
from math import prod

C = (
    (0, 0, 0, 0, 1, 2, 0),
    (1, 8, 27, 46, 42, 20, 1),
    (6, 46, 149, 250, 223, 96, 11),
    (18, 134, 419, 688, 617, 280, 47),
    (32, 234, 718, 1170, 1065, 512, 101),
    (36, 260, 786, 1270, 1158, 566, 116),
    (24, 172, 512, 812, 724, 344, 68),
    (8, 56, 160, 240, 200, 88, 16),
)


def identity(x, u, coeffs):
    z = 1 + x*x
    d = 1 - x
    h = x + d*u*u
    m = z*z - (1-x*x)**2 * u*u
    w = x*x*u*u
    sm = (1+x**3)*m - 3*(1+x)*d*d*w
    tm = z*sm*m + (1-x*x)*(m-4*w)*d*((1+x+x*x)*m - d*d*w)
    # 2*z*m^2*h^2 times the unnormalized gap multiplied by E00 E11.
    left = 2*z*(z*m - 2*d*d*x*x*u*h)*(x*h*m + d*d*u*u*w)
    left += -2*z*sm*m*h*h + d*u*u*h*tm
    P = sum(c * x**i * d**(7-i) * u**r * (1-u)**(6-r)
            for i, row in enumerate(coeffs) for r, c in enumerate(row))
    right = 2*z*x**3*(1-u)*d*(z - (1-x*x)*u)*P
    return left == right


def certify(coeffs):
    # Cleared polynomials have bidegree at most (15, 8).
    return all(identity(x, u, coeffs) for x in range(16) for u in range(9))


def cases(t, b, lengths):
    j = 2 * sum(lengths)
    x = t**(j//2)
    z = 1 + x*x
    v = ((1-b).sqrt(), b.sqrt())

    def R(a, i, h):
        return t**a * (i == h) + (1 - t**a)*v[i]*v[h]

    diagonal = [R(j,i,i) for i in (0,1)]
    p = [r / z for r in diagonal]
    q = p[1]
    alpha = b * (1-b) / (p[0]*q)
    f = [y.sqrt() for y in p]
    mu = [[D(0), D(0)] for _ in range(2)]
    for path in product(range(2), repeat=len(lengths)+1):
        probability = p[path[0]]
        for a, i, h in zip(lengths, path, path[1:]):
            probability *= R(a,i,h) * R(j-a,i,h) / diagonal[i]
        mu[path[0]][path[-1]] += probability

    r = prod(1 - alpha + alpha * (t**a + t**(j-a)) / z for a in lengths)
    lo, hi = x / (x + (1-x)*alpha), 1 - alpha + alpha * 2*x/z
    assert lo <= r + D("1e-100") and r <= hi + D("1e-100")
    def test(lam):
        return sum(R(j//2,i,h)**3 / (lam*(i == h)+(1-lam)*f[i]*f[h])
                   for i, h in product(range(2), repeat=2)) / z
    endpoint = sum(R(j//2,i,h)**3 * f[i]*f[h] / mu[i][h]
                   for i, h in product(range(2), repeat=2)) / z
    assert abs(endpoint - test(r)) < D("1e-100")
    assert max(test(lo), test(hi), endpoint) <= 1 + D("1e-100")
    return test(x)


def main():
    assert min(min(row) for row in C) >= 0 and certify(C)
    faulty = [list(row) for row in C]
    faulty[3][4] += 1
    assert not certify(faulty)
    getcontext().prec = 160
    for t, b, lengths in product(map(D, (".13", ".80", ".92", ".9997")),
                                 map(D, (".5", ".021", "1e-22")),
                                 ((2, 2), (2, 3, 4), (2, 3, 2, 4))):
        cases(t, b, lengths)
    assert cases(D(".9"), D("1e-8"), (2, 2, 2)) > D("1.02")
    print("EP279 identity exact. Perturbation, path and loose-bound controls passed.")


if __name__ == "__main__":
    main()
