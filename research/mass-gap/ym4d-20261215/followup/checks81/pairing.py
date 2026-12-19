"""IN81. Four SU(2) loop traces with a positive rank-two kernel."""

from itertools import product
from math import cos, exp, fsum, log, pi, sin
import sys

from controls import resources

# A pin is a four-link plaquette. If x is the half trace, the heat
# generator on functions of x is four times the sphere generator.
# K(x,y) = 1 + c*x*y has nonzero eigenvalues 1, c/4.
C = 0.81


def displays(t, n=9):
    # A quadratic monomial appears at a vertex of degree two. Each kernel
    # product has degree at most two in each of the four arguments.
    angles = [pi*i/(n+1) for i in range(1, n+1)]
    x = [cos(a) for a in angles]
    weights = [2*sin(a)**2/(n+1) for a in angles]
    e, f = exp(-12*t), exp(-32*t)
    m = [e*r for r in x]
    v = [0.25+f*(r*r-0.25) for r in x]
    z2, z4 = 1+(C/4)**2, 1+(C/4)**4

    def row(i, j, k, l):
        # Constant, single edges, adjacent and disjoint pairs, triples, cycle.
        a, b, c, d = m[i], m[j], m[k], m[l]
        h, r, s, w = v[i], v[j], v[k], v[l]
        u = (1+C*(a+c)*(b+d)+C*C*((h+s)*b*d+(r+w)*a*c+2*a*b*c*d)
             +C**3*(a*b*s*w+b*c*w*h+c*d*h*r+d*a*r*s)+C**4*h*r*s*w)
        p = (1+2*C*a*b+C*C*h*r)*(1+2*C*c*d+C*C*s*w)
        return u/z4, p/(z2*z2)

    def edge(i, j, k, l):
        a, b, c, d = m[i], m[j], m[k], m[l]
        h, r, s, w = v[i], v[j], v[k], v[l]
        dh = 2*f*x[i]
        du = (C*e*(b+d)+C*C*(dh*b*d+(r+w)*e*c+2*e*b*c*d)
              +C**3*(e*b*s*w+b*c*w*dh+c*d*dh*r+d*e*r*s)+C**4*dh*r*s*w)
        dp = (2*C*e*b+C*C*dh*r)*(1+2*C*c*d+C*C*s*w)
        return du/z4, dp/(z2*z2)

    for i, j, k, l in product(range(n), repeat=4):
        u, p = row(i, j, k, l)
        du, dp = edge(i, j, k, l)
        # Four rows agree in the integral by simultaneous symmetry.
        force = 16*(1-x[i]**2)*(du/u-dp/p)**2
        yield weights[i]*weights[j]*weights[k]*weights[l], u, p, force


def logmoment(data, q, reverse):
    m, slope, force = [], [], []
    for w, a, b, v in data:
        if reverse:
            a, b = b, a
        term = w*b*(a/b)**q
        m.append(term)
        slope.append(term*log(a/b))
        force.append(term*v)
    total = fsum(m)
    return log(total), fsum(slope)/total, fsum(force)/total


def run():
    initial = list(displays(0))
    for i in [1, 2]:
        assert abs(fsum(row[0]*row[i] for row in initial)-1) < 1e-13
    delta = log((1+(C/4)**2)/(1+(C/4)**4))
    cost = log((1+(C/4)**2)**2/(1+(C/4)**4))
    assert abs(fsum(w*u*log(u/p) for w, u, p, _ in initial)-cost) < 1e-9
    for sign in (-1, 1):
        assert fsum(w*u*exp(sign*(log(u/p)-cost)/2)
                    for w, u, p, _ in initial) <= exp(delta)
    checks = 0
    e_time = e_order = 0
    for t in (0.06, 0.12, 0.24):
        dt = 0.000002
        dq = 0.00001
        lo, mid, hi = [list(displays(u)) for u in (t-dt, t, t+dt)]
        for q, reverse in product([1.2, 2, 2.8], [False, True]):
            g, dg, v = logmoment(mid, q, reverse)
            gt = (logmoment(hi, q, reverse)[0]-logmoment(lo, q, reverse)[0])/(2*dt)
            gq = (logmoment(mid, q+dq, reverse)[0]-logmoment(mid, q-dq, reverse)[0])/(2*dq)
            assert g > 0 and (q-1)*dg >= g and gt < 0
            e_time = max(e_time, abs(gt+q*(q-1)*v))
            e_order = max(e_order, abs(gq-dg))
            checks += 1
    print("IN81 four-plaquette power comparisons", checks)
    print("absolute time and order errors %.3e %.3e" % (e_time, e_order))
    assert e_time < 1e-7 and e_order < 1e-9


if __name__ == "__main__":
    resources()
    run()
    print("peak resident bytes", resources(), file=sys.stderr)
