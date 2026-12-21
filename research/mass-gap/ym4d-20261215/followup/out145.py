"""Deterministic controls for DS145. No Wilson data or external packages."""
from cmath import exp as cexp
from fractions import Fraction as Q
from math import cos, cosh, erf, exp, fsum, pi, sin, sqrt, tan, atan


def close(x, y, tolerance=1e-11):
    if abs(x - y) > tolerance:
        raise AssertionError((x, y, tolerance))


def rotate(p, c, s):
    t, x = p
    return (c*t - s*x, s*t + c*x)


def reflect(p):
    return (-p[0], p[1])


def rotation():
    c, s = Q(4, 5), Q(3, 5)
    for p in [(Q(2), Q(5)), (Q(5, 6), Q(-8, 11))]:
        left = reflect(rotate(p, c, -s))
        right = rotate(p, c, s)
        assert rotate(left, c, -s) == reflect(p)
        assert rotate(right, c, -s) == p
        assert rotate(left, c, s) != reflect(p)
    assert rotate((Q(12), Q(9)), c, -s) == (15, 0)
    for t in [10**5, 10**7]:
        h = 0.6
        for j in range(-4, 5):
            angle = j*atan(h/sqrt(t))
            discrepancy = t*tan(angle) - j*h*sqrt(t)
            close(discrepancy*sqrt(t), (j**3-j)*h**3/3, 0.001)
            close(t/cos(angle)-t, (j*h)**2/2, 0.0002)


def tilted_binary():
    # Two measured coordinates of the same hidden fair bit. Each contributes
    # half the integral in effective signal time. Integrating its Gaussian
    # density over positive time gives exp(z-|z|) conditional on the + bit.
    step = 1/512
    zs = [(i+0.5)*step for i in range(-8192, 8192)]
    def integrated(power):
        return step*fsum(exp(z-abs(z))/cosh(z)**power for z in zs)
    one_coordinate = integrated(4)/2
    close(2*one_coordinate, 1, 1e-6)
    assert abs(integrated(2)-1) > 0.1
    assert abs(one_coordinate-1) > 0.4


def wrapped():
    n = 4096
    for sigma in [0.125, 0.6, 1.75, 3.0]:
        density = []
        for j in range(n):
            x = 2*pi*j/n-pi
            value = sqrt(2*pi)/sigma * fsum(
                exp(-0.5*((x+2*pi*k)/sigma)**2) for k in range(-8, 9)
            )
            density.append(value)
        close(fsum(density)/n, 1)
        for k in [1, 2, 3]:
            real_moment = fsum(
                d*cos(k*(2*pi*j/n-pi)) for j, d in enumerate(density)
            )/n
            close(real_moment, exp(-0.5*(k*sigma)**2))
        affinity = fsum(sqrt(d) for d in density)/n
        bound = sqrt(2/pi)*sigma
        assert affinity**2 <= min(1, bound) + 1e-12
        if sigma < 0.2:
            close(affinity**2, bound)
        if sigma == 0.6:
            assert affinity > bound  # forgetting to square changes the bound


def torus():
    # The length and translation need not divide one another.
    n, shift, width = 89, 13, 8
    z = [cexp(0.07j*k)*exp(-((k-39)/9)**2) for k in range(n)]
    norm = sqrt(fsum(abs(v)**2 for v in z))
    z = [v/norm for v in z]
    def inner(x, y):
        return sum(a.conjugate()*b for a, b in zip(x, y))
    def translated(x, j=1):
        return [x[(k-shift*j) % n] for k in range(n)]
    p = [v if 35 <= k < 35+width else 0 for k, v in enumerate(z)]
    for j in [1, -1, 2, -2]:
        close(inner(p, translated(p, j)), 0)
    assert abs(inner(p, translated(p, 7))) > 0.05  # wrapping matters
    c = inner(z, translated(z))
    a = [n*sin(2*pi*(k-39)/n)/(2*pi) for k in range(n)]
    def mult(x):
        return [u*v for u, v in zip(a, x)]
    commutator = inner(z, mult(translated(z))) - inner(z, translated(mult(z)))
    direct = sum(z[k].conjugate()*z[(k-shift) % n]*
                 (a[k]-a[(k-shift) % n]) for k in range(n))
    close(commutator, direct)
    assert abs(direct) > 1
    assert abs(direct)**2 <= 4*inner(mult(z), mult(z)).real*(1-abs(c)**2)


def static_channel():
    # The off-origin inner products are entirely due to the first channel.
    for n in [23, 71]:
        c2, d2 = Q(9), Q(1, 4)
        weights = [c2/n + d2*(i == 0) for i in range(n)]
        correlations = [c2 + d2*(j == 0) for j in range(n)]
        assert sum(weights) == correlations[0]
        assert sum(correlations)/n == c2 + d2/n
        width = 4
        largest = max(sum(weights[(i+j) % n] for j in range(width))
                      for i in range(n))
        assert correlations[0]-largest == correlations[1]*(1-Q(width, n))
        assert largest > d2  # the infinite-volume bound is not exact at finite n


def controls():
    # The squared massive limiting Fourier transform in the scaled position.
    for m in [0.25, 1, 5]:
        step = 0.001
        xs = [i*step for i in range(-16000, 16001)]
        density = [exp(-2*m*x*x) for x in xs]
        normalization = fsum(density)
        close(fsum(x*x*d for x, d in zip(xs, density))/normalization, 1/(4*m))
        for h in [0.25, 0.9]:
            close(fsum(exp(-m*((x+h)**2+x*x)) for x in xs)/normalization,
                  exp(-0.5*m*h*h))
            strip = erf(h*sqrt(m/2))
            assert strip < sqrt(2*m/pi)*h
    h = 2
    def ratio(t, massless, static):
        r = sqrt(t*t + h*h*t)
        def value(w):
            return exp(-w) + massless/(w*w) + static
        return value(r)/value(t)
    close(ratio(600, 0, 0), exp(-2), 0.001)
    assert ratio(600, 1e-90, 0) > 0.99
    assert ratio(600, 0, 1e-90) > 0.99
    assert ratio(15, 1e-90, 0) < 0.2


if __name__ == "__main__":
    rotation()
    tilted_binary()
    wrapped()
    torus()
    static_channel()
    controls()
    print("DS145 rotation, binary, Fourier, torus and late-weight controls reproduced")
