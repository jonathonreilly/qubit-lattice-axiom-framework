"""WV256. Python 3 floating-point controls. No estimate of Wilson scaling."""
from math import exp, log, log1p, pi, sqrt, fsum


def check_entropy(xs):
    v = fsum(xs)
    assert 0 < v < 1
    u = fsum(x*x for x in xs)
    law = [z/(1+u) for z in [1]+[x*x for x in xs]]
    h = -fsum(p*log(p) for p in law if p)
    assert h-log1p(u) <= 2*u/(1+u)*log(v/u)+1e-13
    assert h-log1p(u) <= log(v/u)+1e-13
    return h


assert check_entropy([.495, .495]) > log(2)
for k in range(1, 100):
    check_entropy([.99/k]*k)
    check_entropy([.75]+[.23/k]*k)
    xs = [.39, .22, .09]
    z = lambda p: 1+fsum(x**p for x in xs)
    ps = [z(2**(i+1))/z(2**i)**2 for i in range(k)]
    a = -fsum(log(p)/2**(i+1) for i, p in enumerate(ps))
    assert a-1e-14 <= log(z(1)) <= a-log(ps[0])/2**k+1e-14

# Isotropic diagonal two-phase partition. The derivative factor four matters.
for n in (64, 127, 512, 2048):
    for c in (.04, .3, 1, 4):
        field = c/n**4
        pressure = lambda vol: log1p(exp(-field*vol))/vol
        entropy = check_entropy([exp(-c/2)])
        p0 = pressure(n**4)
        p1 = pressure((n+1)**4)
        d = 1/n
        assert (n+1)**4*p1-n**4*p0 >= 4*d*(n**4*p0-entropy-64*sqrt(d))
        assert abs(n**5*(p0-p1)-4*entropy) <= 24*d
        if n == 2048 and c == 1:
            assert n**5*(p0-p1) > 3.9*entropy
        for i in range(4):
            area = n**(3-i)*(n+1)**i
            delta = pressure(n*area)-pressure((n+1)*area)
            ell = int(sqrt(n))
            secant = (n-ell)/(ell*(n+1))*(pressure((n-ell)*n**3)-pressure(n*area))
            assert 0 <= delta <= secant+1e-15*p0

z = exp(-1/8)
for p in (.5, .01, 1e-8):
    kappa = z+(1-z)*p
    mass = p*kappa
    assert kappa <= z+(1-z)*mass/kappa**2+1e-14
    if p < .001:
        assert kappa > 100*sqrt(mass)
x = exp(-4*pi/sqrt(3))
assert ((1+x)/(1-x))**3-1 < log(2)
assert (1+exp(-pi/2))**6 > 2
print("WV256 finite entropy, heat, pressure and rare-event controls passed")
