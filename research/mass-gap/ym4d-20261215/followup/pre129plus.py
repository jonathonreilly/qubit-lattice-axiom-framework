"""Exact tests of the signed decomposition. Uses a nonsymmetric two-bit law."""
from fractions import Fraction as F
from itertools import product


def check_signed_grid():
    words = list(product((0, 1), repeat=2))
    base = dict(zip(product(words, repeat=2),
                    (19, 2, 3, 4, 9, 2, 4, 1, 8, 6, 1, 5, 8, 1, 2, 17)))

    def kernel(a, x):
        return 15**sum(p == q for p, q in zip(a, x))

    table = {(x, y): sum(w*kernel(a, x)*kernel(b, y)
                          for (a, b), w in base.items())
             for x, y in product(words, repeat=2)}

    def joint(x, y):
        return sum(w for (a, b), w in table.items()
                   if a[:len(x)] == x and b[:len(y)] == y)

    def xp(x, y):
        return F(joint(x+(1,), y), joint(x, y))

    def yp(x, y):
        return F(joint(x, y+(1,)), joint(x, y))

    failed_sign = 0
    centered_mean = 0
    for x, y in product(words, repeat=2):
        lr = F(joint(x, y)*joint((), ()), joint(x, ())*joint((), y))
        ratios = 1
        tau = centered = mixed_x = mixed_y = direct = 0
        for j, i in product(range(2), repeat=2):
            u, v = x[:j], y[:i]
            p, q = xp(u, v), yp(u, v)
            p0, q0 = xp(u, ()), yp((), v)
            c = F(joint(u+(1,), v+(1,)), joint(u, v))-p*q
            a = c/(p*(1-p)*q*(1-q))
            f, g, e, h = x[j]-p, y[i]-q, x[j]-p0, y[i]-q0
            r = 1+a*f*g
            ratios *= r
            assert F(1, 15) <= r <= 15
            post = xp(u, y[:i+1])
            assert post*(1-p)/(p*(1-post)) == (1+a*(1-p)*g)/(1-a*p*g)
            tau += a*(p-p0)*(q-q0)
            centered += a*e*h
            mixed_x += a*e*g
            mixed_y += a*f*h
            direct += r-1
        assert ratios == lr
        assert direct == mixed_x + mixed_y - centered + tau
        failed_sign += direct != mixed_x + mixed_y - centered - tau
        centered_mean += joint(x, ())*joint((), y)*centered
    assert centered_mean == 0 and failed_sign
    print("exact prefix ratios and logits OK, wrong drift sign rejected on", failed_sign)


if __name__ == "__main__":
    check_signed_grid()
