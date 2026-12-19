"""RI79 checks. Split an interacting transfer into a cube and an exterior."""

from itertools import product
from math import exp, fsum, log, sqrt
import os
import resource
import sys

from future import close
from series import multiply


def apply_matrix(a, x):
    return [fsum(v*y for v, y in zip(row, x)) for row in a]


def dot(a, b):
    return fsum(v*w for v, w in zip(a, b))


def norm(v):
    return sqrt(dot(v, v))


def normalized(a):
    x = [1.]*len(a)
    for _ in range(320):
        y = apply_matrix(a, x)
        x = [v/norm(y) for v in y]
    y = apply_matrix(a, x)
    value = dot(x, y)
    assert max(abs(y[i]-value*x[i]) for i in range(len(y))) < 2e-13
    return [[v/value for v in row] for row in a], x


def powers(a):
    out = {1: a}
    for j in (2, 4, 8, 16):
        out[j] = multiply(out[j//2], out[j//2])
    return out


def tilt_variance(mass, score):
    def integrand(u):
        w = [a*exp(u*b) for a, b in zip(mass, score)]
        s = fsum(w)
        mu = dot(w, score)/s
        return (1-u)*fsum(a*(b-mu)**2 for a, b in zip(w, score))/s

    n = 256
    return fsum((1 if i in (0, n) else 2 if i % 2 == 0 else 4)*integrand(i/n)
                for i in range(n+1))/(3*n)


def check(eps):
    p, _ = normalized([[1., .2, .11], [.2, .86, .16], [.11, .16, .95]])
    m, _ = normalized([[.96, .14], [.14, 1.02]])
    states = list(product(range(3), range(2)))
    raw = [[p[x][y]*m[b][c] for y, c in states] for x, b in states]
    weights = [exp(eps*(x-1)*(2*b-1)) for x, b in states]
    t, f = normalized([[a*weights[i]*weights[k] for k, a in enumerate(row)]
                       for i, row in enumerate(raw)])
    bound = max(abs(log(t[i][k]/a)) for i, row in enumerate(raw)
                for k, a in enumerate(row))
    p, m, t = map(powers, (p, m, t))
    fx = [f[2*x:2*x+2] for x in range(3)]
    pi = [norm(v)**2 for v in fx]
    close(fsum(pi), 1)
    for j in (1, 2, 4, 8):
        # Direct marginal of the full stationary chain.
        xy = [[fsum(f[u]*t[j][u][v]*f[v] for u in (2*x, 2*x+1))
               for v in range(6)] for x in range(3)]
        mass = [a for row in xy for a in row]
        close(fsum(mass), 1)
        ratios = [[a/(pi[x]*f[v]**2) for v, a in enumerate(row)]
                  for x, row in enumerate(xy)]
        scores = [log(a) for row in ratios for a in row]
        c2 = log(dot(mass, [exp(a) for a in scores]))
        mean = dot(mass, scores)
        close(tilt_variance(mass, scores), c2-mean)
        collapsed = log(fsum((xy[x][2*y]+xy[x][2*y+1])**2/(pi[x]*pi[y])
                             for x, y in product(range(3), repeat=2)))
        if eps and j <= 4:
            assert c2-collapsed > 1e-7

        h = {l: multiply(p[l], fx) for l in (j, 2*j)}
        diagonal = []
        for x in range(3):
            senior = norm(h[2*j][x])/norm(fx[x])
            junior = norm(h[j][x])/norm(fx[x])
            assert junior**2 <= exp(4*j*bound)*senior+1e-12
            outside = norm(apply_matrix(m[j], fx[x]))/norm(fx[x])
            assert outside*junior >= exp(-j*bound)-1e-12
            ret = sum(f[u]*t[2*j][u][v]*f[v] for u, v in
                      product((2*x, 2*x+1), repeat=2))/pi[x]
            diagonal.append(ret)
            close(ret, dot(xy[x], ratios[x]))
            assert ret/p[2*j][x][x]+1e-12 >= exp(-4*j*bound)/junior**2
            assert ret/p[2*j][x][x] <= exp(4*j*bound)+1e-12
        close(log(fsum(diagonal)), c2)
        print("coupling", eps, "lag", j, "full %.9f projected %.9f" % (c2, collapsed))


if __name__ == "__main__":
    assert __debug__ and os.getpriority(os.PRIO_PROCESS, 0) > 0
    assert os.environ["OPENBLAS_NUM_THREADS"] == os.environ["OMP_NUM_THREADS"] == "1"
    for strength in (0., .06, -.13):
        check(strength)
    print("nice", os.getpriority(os.PRIO_PROCESS, 0),
          "ru_maxrss", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss, file=sys.stderr)
