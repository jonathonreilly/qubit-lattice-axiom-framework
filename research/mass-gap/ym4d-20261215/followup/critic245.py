"""Finite controls for CC245. Standard library, no simulation or Wilson data."""

from cmath import exp as cexp
from fractions import Fraction as F
from math import asinh, exp, expm1, pi, sin, sinh, sqrt


def close(a, b, tol=2e-10):
    assert abs(a - b) <= tol * max(1.0, abs(a), abs(b)), (a, b)


def loss():
    c = F(15, 17)
    u = 2 * c * c - 1
    for z in (F(0), F(1, 3), F(99, 100)):
        def den(v):
            return 1 - 2*z*v + z*z
        def kernel(v):
            return 2*(v - z)/den(v)
        actual = kernel(c) - kernel(u)
        bare = 2*(c-u)/(den(c)*den(u))
        assert actual == (1-z*z)*bare > 0
        if z:
            assert actual != bare  # missing numerator


def reproduce():
    # Nonseparable coefficients. Exact Fourier orthogonality on the grid
    # applies since the selected support and cutoff fit without aliasing.
    N = 9
    terms = {(0, 2, 1, 0): 3, (2, 0, 1, 3): -2j, (3, 3, 1, 2): 4}
    args = [0.87, cexp(.2j), cexp(-.6j), cexp(.15j)]
    expected = sum(c * product(u**l for u, l in zip(args, y))
                   for y, c in terms.items())
    def via_grid(cut):
        values = []
        for u in args:
            b = {j: u**j * (1.0 if 0 <= j < 4 else 0.5)
                 for j in range(-1, 5)}
            if cut and u == args[0]:
                b.pop(3)
            kernel = [sum(v * cexp(-2j*pi*j*k/N) for j, v in b.items())
                      for k in range(N)]
            close(sum(abs(v)**2 for v in kernel)/N,
                  sum(abs(v)**2 for v in b.values()))
            close(sum(abs(v*(1-cexp(2j*pi*k/N)))**2
                      for k, v in enumerate(kernel))/N,
                  sum(abs(b.get(i, 0)-b.get(i-1, 0))**2 for i in range(-1, 6)))
            values.append([sum(cexp(2j*pi*j*k/N)*v
                               for k, v in enumerate(kernel))/N for j in range(4)])
        return sum(c * product(t[j] for t, j in zip(values, y))
                   for y, c in terms.items())
    close(via_grid(False), expected)
    assert abs(via_grid(True)-expected) > 0.1


def product(seq):
    a = 1
    for x in seq:
        a *= x
    return a


def witnesses():
    for n in (8, 19, 37):
        p = 2*pi/n
        tilt = sum(exp(-j/n)*cexp(1j*p*j) for j in range(n))
        flat = sum(cexp(1j*p*j) for j in range(n))
        close(tilt, (1-exp(-1))/(1-cexp(-1/n+1j*p)))
        close(flat, 0)
        assert abs(tilt) > n*(1-exp(-1))/(1+2*pi)
        b = [1]*n + [-1]*n
        assert sum(b)**2 == 0 and sum(b[:n])**2 > 0
        for mu in (0, 1):
            g = 1/n
            mass2 = (mu*g)**2 + 12*sin(.5/n)**2
            w = 2*asinh(sqrt(mass2)/2)
            z = exp(-w)
            def cov(k):
                return g*g*exp(-w*abs(k))/(2*sinh(w))
            for k in (0, 1, 3):
                close((2+mass2)*cov(k)-cov(k-1)-cov(k+1), g*g*(k == 0))
            # Compare every reflected lag with the one-spectral-point formula.
            direct = sum(x*y*cov(1+i+j) for i, x in enumerate(b)
                         for j, y in enumerate(b))
            spec = cov(1)*(expm1(-n*w)**2/(1-z))**2
            close(direct, spec)
            assert abs(direct-spec/z) > 1e-7  # ignoring the one-step reflection


def drop(g, mu, r):
    def diag(q):
        return 1+g*g/((mu*g)**2 + 16*sin(q/2)**2)
    return 1-diag(2*r)/diag(r)


def controls():
    for mu in (0, 1):
        # Continuum limits obtained from sin(h)/h -> 1.
        target = 1-(1+1/(mu*mu+16))/(1+1/(mu*mu+4))
        errors = [abs(drop(1/n, mu, 1/n)-target) for n in (8, 32, 128)]
        assert errors[0] > errors[1] > errors[2] > 0 and target > 0
    for n in (8, 32, 128):
        assert drop(n**-2, 1, 1/n) < 1/(n*n)
        assert drop(n**-2, 1, n**-2) > 0.1
        # Two equally likely slopes saturate the interval variance.
        lo, hi = F(1, n), F(3, n)
        face_var = ((lo/6)**2 + (hi/6)**2)/2 - ((lo+hi)/12)**2
        assert face_var == (hi-lo)**2/144
        assert face_var != (hi-lo)**2/4


if __name__ == "__main__":
    loss()
    reproduce()
    witnesses()
    controls()
    print("CC245 finite identities and planted defects passed")
