"""Arithmetic diagnostics for QB42. The numbers are not Wilson data."""
from fractions import Fraction as Q
from math import exp, expm1, log


def public_disagreement(x, y):
    cuts = sorted(set([Q(-1), Q(1), x, y]))
    return sum((b-a)/2 for a, b in zip(cuts, cuts[1:])
               if (x > (a+b)/2) != (y > (a+b)/2))


def log_control(z):
    # If Z - 1 = e^-z, return log(1/(Z - 1)).
    # Avoid subtracting rounded exponentials from one.
    return -log(exp(-z))


if __name__ == '__main__':
    for i in range(-9, 10):
        for j in range(-9, 10):
            x, y = Q(i, 9), Q(j, 9)
            assert public_disagreement(x, y) == abs(x-y)/2
    print("exact public threshold pairs", 19**2)
    for k in (16, 32, 64, 128):
        # T = 2^(4k), a = 2^-k. Use gamma=1/4 solely to test exact padding.
        h, m, T = 2**k, 2**(4*k), 2**(4*k)
        r = h * 2**(k//4)
        s = 2*r + m
        assert s > 4*r
        steps = 0
        while 2*s-2*r <= T*h//128:
            m *= 2
            s = 2*s-2*r
            assert s == 2*r + m
            steps += 1
        assert T*h//256 < s <= T*h//128
        print("log2 T and doublings", 4*k, steps)
    c = 1.
    for K in range(1, 100001):
        if K in (10, 100, 1000, 10000, 100000):
            assert c*log(K) < 2
            print("K, c_K and c_K log K", K, "%.8f" % c, "%.8f" % (c*log(K)))
        c *= -expm1(-1/c)
    for b in (4, 16, 64):
        # b = log log T. A=b^2. x*T is the energy in T units.
        A = b*b
        for xT in (1., 1/b, 1/A**2):
            z = xT*A/2
            scaled = z if z > 700 else log_control(z)
            print("b, x*T, b min(x*T,1), normalized long deficit",
                  b, "%.8g" % xT, "%.8g" % (b*min(xT, 1)), "%.8g" % (scaled*b/A))
