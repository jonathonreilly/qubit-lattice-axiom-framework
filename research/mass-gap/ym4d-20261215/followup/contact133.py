"""Finite diagnostics for CF133. Python standard library, no Wilson simulation."""
from cmath import exp as cexp
from fractions import Fraction as Q
from math import asinh, cos, exp, fsum, isclose, pi, sin, sinh, sqrt


def coefficient(n):
    if n == 0:
        return 0.0
    x = n*pi/24
    return (cos(14*x)-cos(22*x))*(sin(x)/x)**2


def tent(q):
    z = abs((q+pi) % (2*pi) - pi)*12/pi
    return 12*(max(0, 1-abs(z-7)) - max(0, 1-abs(z-11)))


def simpson(n):
    assert n % 2 == 0
    return [(2*pi*j/n, (4 if j % 2 else 2)/(3*n)) for j in range(n)]


def verify_filter():
    # Pairwise difference quotient on both tents, conservative lower 1/48.
    count = 0
    for t in range(33):
        lam = Q(t, 32)
        for j in range(11):
            x = -Q(j, 20)
            for k in range(11):
                y = -Q(50+k, 60)
                a, b = 1-2*lam*x+lam**2, 1-2*lam*y+lam**2
                response = (x-lam)/a-(y-lam)/b
                assert response == (1-lam**2)*(x-y)/(a*b)
                assert (1-lam)/48 <= response <= 2*(1-lam)
                count += 1
    grid = simpson(24*256)
    for n in range(9):
        exact = coefficient(n)
        observed = fsum(w*tent(q)*cos(n*q) for q, w in grid)
        assert abs(observed-exact) < 1e-10
    assert coefficient(0) == 0.0
    for t in range(100):
        lam = t/100
        direct = fsum(w*tent(q)*(cos(q)-lam)/(1-2*lam*cos(q)+lam**2)
                      for q, w in grid)
        series = fsum(coefficient(n)*lam**(n-1) for n in range(1, 3001))
        assert abs(direct-series) < 2e-11
        assert (1-lam)*(sqrt(3)-1)/32 <= series <= 2*(1-lam)
    print("paired rational tests", count, "Fourier modes", 9, "kernel tests", 100)


def verify_orientation():
    # Two varying axes of the scalar control at fixed other momenta.
    # Compare the time and space Fourier integrals for one complex mark.
    w, b, L = 2, 1, 4
    mark = [(0, 0, 1+2j), (1, 2, -1+1j), (2, 1, 2-1j)]
    ks = (-4, -2, -1, 1, 2, 4)
    rho = 2-sqrt(3)
    spec = {n: coefficient(n) for n in range(1, 160)}
    checked = 0
    for mass in (0.08, 0.36):
        def energy(p):
            return 2*asinh(sqrt(mass**2+4*sin(p/2)**2)/2)

        time = dict.fromkeys(ks, 0j)
        space = time.copy()
        wrong = time.copy()
        for p, weight in simpson(768):
            e = energy(p)
            a = exp(-L*e)
            H = fsum(c*a**(n-1) for n, c in spec.items())
            plus = sum(z*cexp(-e*t+1j*p*x) for t, x, z in mark)
            minus = sum(z*cexp(-e*(w-t)+1j*p*x) for t, x, z in mark)
            factor = weight*H*exp(-2*b*e)/(2*sinh(e))
            for k in ks:
                time[k] += factor*cexp(1j*p*k*L)*(abs(plus)**2+abs(minus)**2)
                wrong[k] += 2*factor*cexp(1j*p*k*L)*abs(plus)**2
        for q, weight in simpson(24*L*128):
            g = tent(L*q)
            if abs(g) < 1e-10:
                continue
            e = energy(q)
            assert exp(-L*e) <= rho
            for k in ks:
                sign = 1 if k > 0 else -1
                pair = sum(z.conjugate()*zz*cexp(1j*q*(t+tt-w) -
                           e*(w+sign*(xx-x)))
                           for t, x, z in mark for tt, xx, zz in mark)
                space[k] += weight*g*pair*exp(-e*(2*b+(abs(k)-1)*L))/(2*sinh(e))
        for k in ks:
            assert abs(time[k]-space[k]) < 2e-10, (mass, k, time[k], space[k])
            assert abs(time[k].conjugate()-time[-k]) < 1e-11
            checked += 1
        assert abs(time[1]-wrong[1]) > 1e-4
        assert abs(space[1]-space[-1]) > 1e-4
    print("axis changes", checked, "wrong orientations detected", 4)


def verify_controls():
    # Continuum radial 3-momentum weight r^2 exp(-tE)/(4 pi^2 E).
    tested = 0
    for t in (1, 2, 4, 8, 16):
        for mass in (0, 1):
            def radial(r):
                if not r:
                    return 0.0
                e = sqrt(r*r+mass*mass)
                return r*r*exp(-t*e)/(4*pi*pi*e)
            length = 48/t
            integral = fsum(weight*length*radial(q*length/(2*pi))
                            for q, weight in simpson(4096))
            if mass == 0:
                assert isclose(integral, 1/(4*pi*pi*t*t), rel_tol=1e-8)
            else:
                assert 0 < integral < exp(-t)*(t+1)/(4*pi*pi*t*t)
            tested += 1
    print("massive and massless comparisons", tested)


if __name__ == "__main__":
    assert __debug__
    verify_filter()
    verify_orientation()
    verify_controls()

