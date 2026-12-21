"""PL131. Finite controls for the survival law, posterior draws and angular cutoff."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import comb, cos, exp, fsum, isclose, log, log1p, pi, sin, sqrt


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def survivor():
    # Symmetric positive comparison transfer from a doubly stochastic factor.
    b = [[F(x, 10) for x in row] for row in (
        (7, 1, 1, 1), (1, 6, 1, 2), (1, 2, 5, 2), (1, 1, 3, 5))]
    r = multiply(b, list(zip(*b)))
    assert all(sum(row) == 1 for row in r)
    t = multiply(r, r)
    z = sum(row[i] for i, row in enumerate(multiply(t, t)))
    joint = {(x, y): t[x][y]**2/z for x in range(4) for y in range(4)}
    mu = [sum(joint[x, y] for y in range(4)) for x in range(4)]
    assert sum(mu) == 1
    affinity = fsum(sqrt(p*mu[x]*mu[y]) for (x, y), p in joint.items())
    assert z**(-1.5) <= affinity <= z**(-0.5)
    # P path mass, unnormalised harmonic mass, product of retention factors.
    path = {(x, 0): (mu[x], mu[x], F(1)) for x in range(4)}
    chain = F(1)
    wrong = F(1)
    for depth in (1, 2):
        old = sum(v[1] for v in path.values())
        lost = wrong_lost = F(0)
        nxt = {}
        for (x, prefix), (prob, keep, prod) in path.items():
            ys = [y for y in range(4) if y >> (3-depth) == prefix]
            for bit in (0, 1):
                word = 2*prefix + bit
                sub = [y for y in ys if y >> (2-depth) == word]
                f = sum(joint[x, y] for y in sub)/sum(joint[x, y] for y in ys)
                h = sum(mu[y] for y in sub)/sum(mu[y] for y in ys)
                m = (f+h)/2
                d = (f-h)/(f+h)
                keep_here = 2*f*h/(f+h)
                nxt[x, word] = prob*m, keep*keep_here, prod*(1-d*d)
                lost += keep*m*d*d
                wrong_lost += prob*m*d*d
                # Four independent source labels, and the reused-label error.
                p = f/(f+h)
                accepted = sum(comb(4, j)*p**j*(1-p)**(4-j) *
                               (1-F(2*j-4, 4)**2) for j in range(5))
                assert accepted*m == F(3, 4)*keep_here
                assert 1 - (+1)**2 != accepted
        chain *= 1-lost/old
        wrong *= 1-wrong_lost
        path = nxt
        assert sum(v[0] for v in path.values()) == 1
        assert chain == sum(v[1] for v in path.values())
    assert chain != wrong
    assert chain == sum(prob*prod for prob, _, prod in path.values())
    for (x, y), (prob, keep, _) in path.items():
        assert keep*prob == joint[x, y]*mu[x]*mu[y]
    assert affinity**2 <= chain <= affinity
    assert log(z)/2 <= -log(chain) <= 3*log(z)
    assert not isclose(sum(t[x][y]**2 for x in range(4) for y in range(4)), 1)


def angle(n):
    # S^3 axial Haar weights. The first n second-kind Chebyshev modes
    # are orthonormal for this quadrature.
    return [(cos(pi*j/(n+1)), 2*sin(pi*j/(n+1))**2/(n+1))
            for j in range(1, n+1)]


def mass(b):
    term = total = 1.0
    for k in range(1, 55):
        term *= b*b/(4*k*(k+1))
        total += term
    return total


def basis(x, k):
    ans = [1.0, 2*x]
    while len(ans) <= k:
        ans.append(2*x*ans[-1]-ans[-2])
    return ans[:k+1]


def angular():
    b = 3.0
    norm = mass(b)
    # Two opposite staples have constant geometric mean 1/norm.
    grid = angle(80)
    assert abs(fsum(w*exp(b*x) for x, w in grid)-norm) < 1e-13
    assert abs(fsum(w*exp(b*x) for x, w in grid)-1) > 0.1
    coefs = [fsum(w*exp(b*x)*basis(x, j)[j]/norm for x, w in grid)
             for j in range(25)]

    def forecast(x, k):
        return fsum(c*v for c, v in zip(coefs, basis(x, k)))

    values = angle(113)
    assert max(abs(forecast(x, 24)*norm/exp(b*x)-1)
               for x, _ in values) < 1e-10
    assert max(abs(forecast(x, 0)*norm/exp(b*x)-1)
               for x, _ in values) > 1
    a = fsum(w*sqrt(forecast(x, 24)*forecast(-x, 24)) for x, w in values)
    h = fsum(2*w/(1/forecast(x, 24)+1/forecast(-x, 24))
             for x, w in values)
    assert abs(a-1/norm) < 1e-12 and a*a < h < a
    # Mean rejection work under the proposal. Using the same sign twice
    # would remove the conditional variance from the label test.
    envelope = exp(b)/norm
    work = 0.0
    for x, w in values:
        f, g = exp(b*x)/norm, exp(-b*x)/norm
        hits = (f/envelope + g/envelope)/2
        work += w*(f+g)/2 / hits
        assert isclose(f/(2*envelope*hits), f/(f+g))
    assert isclose(work, envelope)


def rescue():
    n = 256
    for p in (0.5, 0.25, 0.06, 1e-5, 1e-7):
        t = 4*p*(1-p)
        mixed = fsum(comb(n, j)*p**j*(1-p)**(n-j)
                     for j in range(n//8, 7*n//8+1))
        success = mixed + (1-mixed)*t/2
        if abs(2*p-1) <= 0.5:
            assert success >= 1-2*exp(-n/32)
        else:
            assert success >= t**4
        if t <= 2**-16:
            assert mixed < t**4 and success <= t


def spectra():
    for s_phys in (256, 4096, 65536):
        period = 3*log(s_phys)
        heat = lambda energy: log1p(exp(-period*energy))
        # At E=1 the heat tends to one from below. Use x=S^-3
        # directly and extended precision to resolve this strict inequality.
        with localcontext() as ctx:
            ctx.prec = 80
            x = Decimal(1)/s_phys**3
            exact_form = (Decimal(1)+x).ln()/x
            assert 1-x/2 < exact_form < 1
        fast = s_phys**3*heat(1)
        assert isclose(fast, float(exact_form), rel_tol=1e-13)
        for e in (0, s_phys**-2, s_phys**-9):
            assert fast+heat(e) < 2 and exp(-e) > 0.99
        count = int((s_phys/log(s_phys))**3)
        assert count*heat(1/log(s_phys)) > 10*s_phys


if __name__ == "__main__":
    survivor()
    angular()
    rescue()
    spectra()
    print("PL131 survivor, label, angular and comparison controls passed")
