"""CA133. Deterministic checks of the formulas and controls. No Wilson data."""
from math import ceil, cos, e, exp, fsum, log, log1p, pi, sin, sqrt

angle = pi / 3


def cap(j, a=angle):
    if j == 1:
        return (a - sin(2*a)/2) / pi
    return (sin((j-1)*a)/(j-1) - sin((j+1)*a)/(j+1)) / (pi*j)


for j in range(2, 1501):
    assert sqrt(3)/(3*pi*j*j) <= abs(cap(j)) <= 2/(pi*(j*j-1))
    for sign in (-1, 1):
        assert abs(cap(j, angle+sign*sqrt(3)/(12*j))) >= sqrt(3)/(6*pi*j*j)
    if j % 2:
        assert abs(cap(j, pi/2)) < 1.e-14
for j in range(2, 19):
    # Composite Simpson against actual Haar radial density.
    h = angle/400
    direct = 2*h/(3*pi*j) * fsum(
        (1 if i in (0, 400) else 2+2*(i % 2))*sin(i*h)*sin(j*i*h)
        for i in range(401))
    assert abs(direct-cap(j)) < 2.e-10
for b in (1., 5., 100., 1.e4):
    for ell in (1., 10., 1.e4, 1.e9):
        k = ceil(8*e*(b + ell/log(2+ell/b)))
        assert k*log(k/(e*b)) >= 2*b+ell+1

# A geometric run includes zero failures at the first success.
def geometric(x):
    weight, harmonic = x, 0.
    avg = second = series = 0.
    for j in range(1, 5001):
        avg += weight*harmonic
        second += weight*harmonic**2
        harmonic += 1/j
        weight *= 1-x
        series += (1-x)**j/j**2
    assert abs(avg+log(x)) < 1.e-12
    assert abs(second-avg**2-series) < 1.e-11
    return avg


for p, q in [(.03, .68), (.4, .4), (.8, .7)]:
    assert abs(p*(geometric(q)-geometric(p)-1)+q -
               (p*log(p/q)-p+q)) < 1.e-12
    same = p*(1-q)+q*(1-p)
    assert abs(same-(p-q)**2-p*(1-p)-q*(1-q)) < 1.e-14

# Check (1),(2),(3),(5) on one active holonomy of the comparison transfer.
# A Haar product of the first three edges rotates the cap for the fourth.
def grid(n):
    return [(pi*i/n, 2*sin(pi*i/n)**2/n) for i in range(1, n)]


def spectrum(kappa, top, n):
    data = [(a, w*exp(kappa*(cos(a)-1))) for a, w in grid(n)]
    z = fsum(w for a, w in data)
    return [fsum(w*sin(j*a)/(j*sin(a)) for a, w in data)/z
            for j in range(1, top+1)]


def comparison(kappa, p, top=16, n=40):
    gam = spectrum(kappa, top, 96)
    assert all(x > y > 0 for x, y in zip(gam, gam[1:]))
    data = grid(n)
    wt = [w for a, w in data]
    chi = [[sin(j*a)/sin(a) for j in range(1, 2*top)]
           for a, w in data]
    def kernel(r, x, y):
        return fsum(v**r*a*b for v, a, b in zip(gam, x, y))
    def diagonal(r):
        return [kernel(r, x, x) for x in chi]
    def heat(r):
        return fsum(v**r for v in gam)
    d2, d3 = diagonal(2*p), diagonal(3*p)
    fx = [d/heat(2*p) for d in d2]
    qx = [d/heat(3*p) for d in d3]
    small = .02
    def check(f, h, mass):
        assert min(f+h) > 0
        assert abs(fsum(w*v for w, v in zip(wt, f))-1) < 1.e-12
        assert abs(fsum(w*v for w, v in zip(wt, h))-1) < 1.e-12
        div = fsum(w*x*log(x/y) for w, x, y in zip(wt, f, h))
        def coeff(z):
            return [fsum(w*x*u for w, x, u in zip(wt, z, col))
                    for col in zip(*chi)]
        a, b = coeff(f), coeff(h)
        contrast = fsum(((x-y)*cap(j))**2
                        for j, (x, y) in enumerate(zip(a, b), 1))
        assert 2*contrast <= div+1.e-13
        def conv(z, radius):
            scaled = [u*cap(j, radius) for j, u in enumerate(z, 1)]
            return [fsum(x*u for x, u in zip(row, scaled)) for row in chi]
        af, ah = conv(a, angle), conv(b, angle)
        assert abs(fsum(w*(x-y)**2 for w, x, y in zip(wt, af, ah))
                   - contrast) < 1.e-14
        assert abs(fsum(w*(x-y) for w, x, y in zip(wt, af, ah))) < 1.e-14
        sf, sh = conv(a, small), conv(b, small)
        smoothed = fsum(w*(x*log(x/y)-x+y)
                         for w, x, y in zip(wt, sf, sh))/cap(1, small)
        assert .75*div-1.e-10 <= smoothed <= div+1.e-10
        return mass*div, mass*contrast, mass*smoothed
    rows = [check(qx, fx, 1.)]
    for i, x in enumerate(chi):
        ky = [kernel(p, x, y) for y in chi]
        qy = [v*kernel(2*p, x, y)/d3[i] for y, v in zip(chi, ky)]
        fy = [v*v/d2[i] for v in ky]
        rows += [check(qy, other, wt[i]*qx[i]) for other in (fy, qx)]
    d, total, tr = map(fsum, zip(*rows))
    g = log(heat(2*p))
    # V/4 disjoint squares. Every other forecast pair agrees.
    assert g <= d <= 3*g and 0 < total < d/2
    assert 6*total/36 <= g/4 and 3*tr/36 <= g/4 <= 12*tr/36
    print("comparison kappa", kappa, "g/V, J, J_r^D", g/4, total/36, tr/36)


for coupling in (3., 6., 10.):
    comparison(coupling, 4)
for m in (8, 16, 32, 64):
    rates = [-m*log(spectrum(k, 2, 900)[1]) for k in (m, m*m)]
    print("m", m, "physical edges", *rates)
assert abs(rates[0]-1.5) < .02 and rates[1] < .025
print("CA133 checks passed")
