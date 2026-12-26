"""HK192. Deterministic tests of finite formulas, not a Wilson simulation."""
from math import comb, exp, factorial, fsum
import numpy as np


def bessel(n, b):
    return fsum((b/2)**(2*k+n)/(factorial(k)*factorial(k+n))
                for k in range(55))


def coefficient(n, b):
    return bessel(n+1, b)/bessel(1, b)


# On probability S^3, x1+i*x2=sqrt(u)*exp(i*phi) with uniform u and phi.
s, weights = np.polynomial.legendre.leggauss(60)
u = (s[:, None]+1)/2
weights = weights[:, None]/2
phi = np.arange(160)[None, :]*(2*np.pi/160)
radius = np.sqrt(u)


def mean(values):
    return float(np.sum(weights*values)/phi.shape[1])


def harmonic(n):
    return radius**n*np.cos(n*phi)


def attenuation():
    angle = 0.37
    worst = 0.
    for b in (0.5, 3., 12.):
        density = np.exp(b*radius*np.cos(phi-angle))
        for n in (1, 2, 3, 6):
            direct = mean(density*harmonic(n))/mean(density)
            series = coefficient(n, b)*np.cos(n*angle)
            worst = max(worst, abs(direct-series))
            assert abs(mean(harmonic(n)**2)-1/(2*(n+1))) < 2e-13
    assert worst < 2e-13
    print(f"orientation quadrature vs series, max absolute error {worst:.3g}")


def gradient(i, j):
    # Ambient polynomial gradients projected onto the spherical tangent space.
    return i*j*(radius**(i+j-2)*np.cos((i-j)*phi)-harmonic(i)*harmonic(j))


def costs(t):
    a = coefficient(2, 6)*exp(-8*t)
    b = -coefficient(3, 7)*exp(-15*t)
    p, q = 1+a*harmonic(2), 1+b*harmonic(3)
    w = p+q
    norm2 = (q*a)**2*gradient(2, 2)+(p*b)**2*gradient(3, 3)
    norm2 -= 2*p*q*a*b*gradient(2, 3)
    h = mean((p-q)**2/w)
    d = mean(p*np.log(p/q))
    h_loss = 8*mean(norm2/w**3)
    d_loss = mean(norm2/(p*q*q))
    wrong = 2*mean((a*a*gradient(2, 2)+b*b*gradient(3, 3)
                    -2*a*b*gradient(2, 3))/w)
    return np.array((h, d)), np.array((h_loss, d_loss)), wrong


def derivatives():
    t, step = .043, 2e-6
    _, loss, wrong = costs(t)
    diff = (costs(t-step)[0]-costs(t+step)[0])/(2*step)
    assert np.max(np.abs(diff-loss)) < 1e-8 and np.min(loss) > 0
    assert abs(diff[0]-wrong) > 1e-5
    print(f"two heat losses {loss[0]:.9g} and {loss[1]:.9g}, freezing denominator fails")


def information(amplitude, count):
    # Law of count links with density 1+amplitude*product(x_i[0]).
    # Odd moments vanish. Even moments of one coordinate are Catalan/4**k.
    return fsum(amplitude**(2*k)*(comb(2*k, k)/((k+1)*4**k))**count
                /(2*k*(2*k-1)) for k in range(1, 51))


def prefix():
    n, t = 5, .08
    a = coefficient(1, 6)**n
    initial = information(a, n)
    # A fixed prefix of length n-2 and two heated links.
    pair = information(a*exp(-6*t), n)
    # Heating that prefix as well changes the divergence.
    joint = information(a*exp(-3*n*t), n)
    assert 0 < joint < pair < initial
    assert joint/pair < exp(-6*(n-2)*t)
    print(f"fixed-prefix information {pair:.9g}, all links heated {joint:.9g}")


if __name__ == "__main__":
    attenuation()
    derivatives()
    prefix()
