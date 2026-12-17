"""MC55. Non-collinear free marks, complex cross measures, bad orientation."""
from math import sqrt, pi, exp
import cmath
from scipy.integrate import quad


def integrate(function):
    def part(which):
        return quad(lambda x: which(function(x)), -40, 0, epsabs=2e-12,
                    epsrel=1e-11, limit=300)[0] + quad(
                        lambda x: which(function(x)), 0, 40,
                        epsabs=2e-12, epsrel=1e-11, limit=300)[0]
    return part(lambda v: v.real) + 1j * part(lambda v: v.imag)


marks = [(1.4, -0.21, 1), (1.1, 0.43, 0.9j), (1.9, 0.17, -1-0.9j)]


def spectra(m, p):
    energy = sqrt(p*p + m*m)
    if energy == 0:
        return 0., 0j, 0., 0.
    axial = left = right = 0j
    for t, x, c in marks:
        d, v = (t-x)/sqrt(2), (t+x)/sqrt(2)
        axial += c*cmath.exp(-t*energy+1j*x*p)
        left += c*cmath.exp(-v*energy-1j*d*p)
        right += c*cmath.exp(-d*energy+1j*v*p)
    return (abs(axial)**2/(2*energy), left.conjugate()*right/(2*energy),
            2*energy*p, energy*energy+p*p)


def test(m):
    def axial(p):
        n, _, z, _ = spectra(m, p)
        return n * cmath.exp(-0.37j*z)

    def diagonal(p):
        _, omega, _, w = spectra(m, p)
        return omega*exp(-0.37*w)

    x = integrate(axial)
    y = integrate(diagonal)
    assert abs(x-y) < 1e-9
    # Reversing the two diagonal marks conjugates the cross integral.
    assert abs(x-y.conjugate()) > 1e-4
    err = []
    for p in (-1.5, -0.15, 0.3, 1.1):
        n, _, z, _ = spectra(m, p)
        energy = sqrt(m*m+p*p)
        derivative = 2*energy + 2*p*p/energy

        def kernel(q):
            _, omega, _, w = spectra(m, q)
            return omega / (w-1j*z)

        err.append(abs(n/derivative-integrate(kernel).real/pi))
    assert max(err) < 1e-9
    print(f"plane mass {m:.2f} Fourier {x:.8f} Laplace {y:.8f}",
          f"reversal error {abs(x-y.conjugate()):.7f}, densities within 1e-9")


for mass in (0., 0.27, 1.1):
    test(mass)

# Allow arbitrarily small energy and imaginary-axis h. Test both geometries.
for scale in (1e-8, 0.4, 1., 3e5):
    for v in (-1., -0.9, 0., 0.75, 1.):
        for a, b in ((1-1j*v, 1+1j*v), (-1j*sqrt(2)*v, sqrt(2))):
            h, k = scale*a, scale*b
            for eps in (1e-6, 0.1, 2.):
                r = (scale**2*(1-v*v))/(1+eps*(h+k))**2
                w = (k/(1+eps*k))**2
                assert r.real >= -1e-12*abs(r)
                assert w.real >= -1e-12*abs(w)
# Dropping the cone fails the square-resolvent contraction for small epsilon.
assert (((1+2j)/(1+1e-3*(1+2j)))**2).real < 0
print("resolvent sign grids passed, superluminal mutation rejected")
