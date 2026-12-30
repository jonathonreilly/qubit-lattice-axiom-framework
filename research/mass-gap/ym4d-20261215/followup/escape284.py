"""ES284. Finite controls for translated orthogonal mixtures, no Wilson data."""
from math import cos, exp, pi, sin, sqrt, tanh


def check_block(j):
    n = 2*j**8
    assert j**6 <= n - 1
    w = 1/n
    for p in (0., .03, .3, 3., 5.):
        a = sqrt(j**-2 + p*p)
        b = sqrt(1 + p*p)
        for t in (1, 3, 8):
            var = w/a+(1-w)/b
            lag = w*exp(-t*a)/a+(1-w)*exp(-t*b)/b
            assert lag/var <= exp(-t)+(j/n)*exp(-t/j)+1e-14
            # All rows together undo the mixing. The common signed sum
            # recovers the slow covariance when offsets are aligned.
            off = w*(exp(-t*a)/a-exp(-t*b)/b)
            assert abs(lag+(n-1)*off-exp(-t*a)/a) < 1e-13
            if j > 1 and p == 0:
                assert lag/var < .99*exp(-t*a)
                numerator = w*exp(-2*t*a)/a+(1-w)*exp(-2*t*b)/b
                assert numerator * var > lag*lag


def spatial(m, j):
    # A one-dimensional lattice Fourier section of the off-diagonal.
    # The constant mode cancels only after the oscillatory shift.
    n = 4096
    data = []
    for l in range(n):
        k = 2*pi*l/n
        z = 4*m*m*sin(k/2)**2
        a, b = sqrt(j**-2+z), sqrt(1+z)
        data.append((k, 1/a-1/b))
        for x in (a, b):
            assert tanh(x/(2*m))/(2*x) >= 1/(10*m)
    def lag(r):
        return sum(cos(k*r)*w for k, w in data)/n
    assert lag(0) > .01
    assert abs(lag(1200)) < 1e-10


if __name__ == "__main__":
    for j in (1, 2, 4, 8, 16):
        check_block(j)
    for m in (2, 4, 8):
        spatial(m, 2)
    print("Moment, alignment, Fourier suppression and missing-species controls passed.")

