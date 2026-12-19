"""PE97a. Exhaustive small circles, exact rational identities and analytic controls."""
from fractions import Fraction as F
from itertools import product
from math import exp, fsum, log, log1p, pi, prod, sqrt


def require(ok):
    if not ok:
        raise ArithmeticError("PE97a check failed")


def mat(r, v, n):
    # Positive eigenvector (sqrt(v),sqrt(1-v)), eigenvalues 1 and r.
    a = r**n
    c = sqrt(v*(1-v))*(1-a)
    return ((v+(1-v)*a, c), (c, (1-v)+v*a))


def at(r, v, b):
    # Counting measure cancels in log ratios.
    a = mat(r, v, b)
    z = 1+r**b
    w = 1+r**(2*b)
    short = [a[i][i]/z for i in range(2)]
    q = [[u*u/w for u in row] for row in a]
    long = [sum(row) for row in q]
    js = dm = mi = read = 0.
    for x, y in product(range(2), repeat=2):
        m = q[x][y]
        if m:
            js -= m*log(a[x][y]/sqrt(a[x][x]*a[y][y]))
            dm += m*log(long[x]/short[x])
            mi += m*log(m/(long[x]*long[y]))
            read += m*log(z*long[x]/a[x][y])
    j = js+dm
    excess = r**(2*b)/w
    delta = log(z/w)
    shannon = log(w)-2*b*excess*log(r)
    kl = delta+b*excess*log(r)
    require(kl-3e-14 <= j <= delta+3e-14)
    require(abs(kl+(shannon-mi)/2-j)<3e-14 and abs(read-j)<3e-14)
    if r**b <= 1/3:
        require(j+3e-14 >= r**b/12)
    return j, js, dm


def lists():
    n = 0
    for r in (.5, .8, .98, .9999):
        for v in (0.5, .36, 1e-7, 1e-13):
            for base in (4, 8, 12):
                k = 0
                a = -log(min(min(row) for row in mat(r, v, 1)))
                # T=mat(...,1), Haar measure 1/2, hence ||T||=1/2.
                while (2**k-1)*base < exp(2*a)*(2*a+log(16)):
                    k += 1
                s = drop = 0.
                for i in range(k):
                    b = (2**i)*base
                    j = at(r, v, b)[0]
                    m = at(r, v, 3*b//2)[0]
                    s += j+m
                    drop += (2*m+at(r, v, 2*b)[0])/2**i
                g = log1p(r**base)
                require(s/2-2e-12 <= g <= 8*s+2e-12)
                require(g-log1p(r**(2*base)) <= drop+at(r, v, base)[0]+2e-12)
                n += 1
    j, h, d = at(.5, 1e-13, 4)
    require(h < j*1e-7 and d>0.04)
    j, h, d = at(.5, .5, 4)
    require(d<1e-13 and h>0.04)
    print("Two-state spectra and both period lists:", n, "cases")
    print("Removing either summand fails on a positive two-state transfer")


def rings():
    # Direct loop sum for each argument of the logarithms in (4).
    # The matrix below has eigenvalues 1 and 1/2 before the Haar factor.
    t = ((F(34,50), F(12,50)), (F(12,50), F(41,50)))
    for l in (4, 8):
        u = F(1, 2**l)
        power = ((F(9+16*u,25), F(12-12*u,25)),
                 (F(12-12*u,25), F(16+9*u,25)))
        for x, z in product(range(2), repeat=2):
            total = raw = wrong = F(0)
            for path in product(range(2), repeat=l):
                w = prod(t[path[i-1]][path[i]] for i in range(l))
                total += w
                first = t[x][path[1]]/t[path[0]][path[1]]
                last = t[path[-1]][z]/t[path[-1]][path[0]]
                raw += w*first*last
                wrong += w*first
            require(total == 1+u)
            require(raw/total == 2*power[x][z]/(1+u))
            if x != z:
                require(wrong != raw)
    print("Exact change of two incident steps: 8 identities, 4 one-step failures")


def control():
    # M repeated excited levels, M represented by its log.  Ceiling negligible.
    def softplus(x):
        return max(x, 0.) + log1p(exp(-abs(x)))
    b = 4096.
    ell = 2*b+sqrt(b)
    def g(t):
        return softplus(ell-t)
    def j(t):
        return g(t)-g(2*t)-t*exp(-softplus(2*t-ell))
    require(j(b)+g(2*b) < g(b)/50)
    require(j(1.5*b) > g(b)/3)
    # Harmonic stopping sum with independent geometric trials, no simulation.
    for p in (.125, .4, .9):
        a = var = m2 = 0.
        for i in range(1, 400):
            a += (1-p)**i/i
            m2 += p*(1-p)**i*fsum(1/j for j in range(1,i+1))**2
            var += (1-p)**i/(i*i)
        require(abs(a+log(p))<1e-13 and abs(m2-a*a-var)<1e-13)
        require(var < pi*pi/6)
    print("Unshifted cost upper / heat = %.6f" % ((j(b)+g(2*b))/g(b)))
    print("Interlaced contribution / heat = %.6f" % (j(1.5*b)/g(b)))
    print("Harmonic mean and variance: 3 deterministic series checks")


if __name__ == "__main__":
    rings()
    lists()
    control()
