"""ZE296. Deterministic finite controls. Run with Python 3, standard library only."""
from cmath import exp as cexp, sqrt as csqrt, phase
from math import pi, sin, cos, log, log1p, exp, asinh, sqrt, comb, fsum


def near(a, b, tol=1e-10):
    assert abs(a - b) < tol * max(1, abs(a), abs(b)), (a, b)


def wilson(n, staples):
    # In four dimensions pin all but one link at identity.  Six incident faces.
    xs = [cos(pi * (j + .5) / n) for j in range(n)]
    u = [(1 - x*x) * exp(.8 * staples * x) for x in xs]
    z = fsum(u)
    data = [(.5 + (x-y)/4, v*w/z**2)
            for x, v in zip(xs, u) for y, w in zip(xs, u)]
    return [comb(4, j) * fsum(p * t**j * (1-t)**(4-j) for t, p in data)
            for j in range(5)]


def reciprocal(coeffs):
    # P(z)/z^2 in U = z + 1/z.
    a, b, c, d, e = coeffs
    near(e, a)
    near(d, b)
    near(sum(coeffs), 1.)
    disc = csqrt(b*b - 4*a*(c-2*a))
    roots = []
    for s in (-1, 1):
        u = (-b+s*disc)/(2*a)
        for p in (-1, 1):
            roots.append((u+p*csqrt(u*u-4))/2)
    for r in roots:
        near(sum(x*r**j for j, x in enumerate(coeffs)), 0j)
    ws = [4*(csqrt(r)-1/csqrt(r)) for r in roots]
    assert sum(abs(w.real)/abs(w)**2 for w in ws) <= .5 + 1e-12
    for n in range(1, 7):
        assert abs(sum((r/abs(r))**n for r in roots)) <= -4*n*log(a)+1e-11
    bad = 0
    for t in (.2, 1.4, 3.8):
        v = 8*asinh(t/8)
        direct = sum(x*exp(v*j/4) for j,x in enumerate(coeffs))
        direct *= sum(x*exp(-v*j/4) for j,x in enumerate(coeffs))
        factored = wrong = 1
        for w in ws:
            factored *= 1-(t/w)**2
            wrong *= 1-(v/w)**2
        near(direct, factored)
        bad = max(bad, abs(direct-wrong))
    assert bad > 1e-5
    return ws


def angular_cost(u):
    # x = tan theta in the integrated log difference.
    n = 8000
    value = fsum(-.5*log1p(-(u*sin(2*s))**2)/sin(s)**2
                 for s in ((j+.5)*pi/(2*n) for j in range(n))) * pi/(2*n)
    near(value, pi*(1-sqrt(1-u*u)))
    assert value <= pi*u + 1e-11


def rare(span):
    # k/A = exp(span), A=1. Evaluate both opposing pressures stably.
    s = exp(span/2)
    logq = -s + log1p(-exp(-s))
    middle = log1p(-2*exp(logq))
    def scaled(x):
        t = exp(x)
        vals = [middle, logq-t/2, logq+t/2]
        b = max(vals)
        return 2*(b+log(fsum(exp(v-b) for v in vals)))/t
    n = 16000
    return fsum(scaled((j+.5)*span/n) for j in range(n))/n, exp(logq/exp(span))


def smooth_simple():
    # Spatial covariance (1+|x|_1)^-2. Count ordered pairs by difference.
    for l in (4, 8, 16):
        data = [(d, (1 if d == 0 else 2)*(l-d)) for d in range(l)]
        variance = sum(a*b*c/(1+x+y+z)**2 for x,a in data
                       for y,b in data for z,c in data)/l**6
        assert .1 < l*l*variance < 4


if __name__ == '__main__':
    p = wilson(40, 6)
    for a, b in zip(p, wilson(80, 6)):
        near(a, b)
    assert abs(p[0]-wilson(40, 1)[0]) > .001
    reciprocal(p)
    q = .01
    c = [(1-2*q)*comb(4,j)/16 for j in range(5)]
    c[0] += q
    c[4] += q
    w = reciprocal(c)
    assert max(abs(z.real) for z in w) > .01
    for u in [.1, .5, .99] + [abs(z.real)/abs(z) for z in w]:
        angular_cost(u)
    # Amplified deterministic opposite signs give the uniform-circle model.
    k = 240
    grid = [cexp(1j*pi*(2*j+1)/k) for j in range(k)]
    assert sum(pi/3 < phase(z) < 2*pi/3 for z in grid) == k//6
    near(sum(grid)/k, 0j)
    # Independent constant indices make the endpoint large even in a point law.
    assert (.25 + .5*2.**(-k))**(1/k) > .99
    near((2.**(-k))**(1/k), .5)
    smooth_simple()
    x, endpoint = rare(80.)
    assert .47 < x < .51 and endpoint > .999
    print("ZE296 finite controls pass. One-link c = %.9f, rare pressure = %.6f" %
          (p[0], x))
