"""Finite diagnostics for MC225. Run with Python 3, standard library only."""
from fractions import Fraction as F
from itertools import product
from math import exp, isclose, log

lam, kappa = F(4, 5), F(4, 3)
assert (2 * lam - 1) * (2 * kappa - 1) == 1
assert F(49, 50)**2 * F(2, 3) > lam**2
pairs = [(sum(F(1, p) for p in ps), sum(F(1, 5-p) for p in ps))
         for ps in product(range(1, 5), repeat=4)]
assert min(a*b for a, b in pairs) == F(8, 3)
assert 2*F(1, 2)*2*F(1, 3) < 1  # too few spatial squares

def channel(xs, zs, raw, vals, cutoff):
    norm = sum(map(sum, raw))
    p = [[v/norm for v in row] for row in raw]
    q = [sum(row) for row in p]
    r = list(map(sum, zip(*p)))
    mu = sum(x*y for x, y in zip(q, vals))
    sd = sum(x*(y-mu)**2 for x, y in zip(q, vals))**.5
    f = [(v-mu)/sd for v in vals]
    g = [sum(f[i]*row[j] for i, row in enumerate(p))/w
         for j, w in enumerate(r)]
    cells = list(product(range(len(xs)), range(len(zs))))
    D = sum(p[i][j]*(f[i]-g[j])**2 for i, j in cells)
    R = {(i, j): xs[i]**2+zs[j]**2 for i, j in cells}
    M = sum(p[i][j]*exp(cutoff*R[i, j]) for i, j in cells)
    J = {(i, j): cutoff*R[i, j] <= log(2*M) for i, j in cells}
    I = L = sw = 0.
    for (i, j), (a, b) in product(cells, repeat=2):
        d = (xs[i]-xs[a])*(zs[j]-zs[b])
        v = p[i][j]*p[a][b]
        u = p[i][b]*p[a][j]
        assert isclose(v, u*exp(d), rel_tol=1e-10, abs_tol=1e-250)
        if J[a, b]:
            I += v*(f[i]-g[b])*(g[j]-f[a])
            L += v*exp(d)
        sw += u*(f[i]-g[b])**2*(g[j]-f[a])**2
    assert isclose(sw, D**2, rel_tol=1e-10, abs_tol=1e-24)
    assert I >= .5-.75*D-1e-10 and I <= D*L**.5+1e-9
    if cutoff == lam:
        assert D*M**kappa >= 1/6
        assert L <= M*(2*M)**(kappa/lam)*(1+1e-10)
    return D, M

for a in (-2., -.2, .3, 1.5):
    xs, zs = [-1., a, 2.], [-1.5, .5, 1., 2.]
    raw = [[(i+1)*(j+2)*exp(x*z) for j, z in enumerate(zs)]
           for i, x in enumerate(xs)]
    channel(xs, zs, raw, [1., -2., .5], lam)

def signs(a, b, h, theta):
    u = exp(-(h+(a+b)**2)/2)
    return channel([-a, b], [-a, b], [[1., u], [u, exp(-h)]],
                   [0., 1.], theta)

for t in (1., 2., 3., 4.):
    D, M = signs(t, 5*t/3, 128*t*t/45, lam)
    assert 1/6 <= D*M**kappa < 10
assert D*M < .01  # perturbation to inverse first power fails
D0, M0 = signs(1., 10., 100., F(1, 2))
assert M0 < 4 and D0 < 1e-4
print("MC225 finite diagnostics passed. Last D*M, boundary D and M",
      D*M, D0, M0)
