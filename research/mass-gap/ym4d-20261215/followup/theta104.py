"""Finite algebra for TL104. No simulation and no empirical inputs."""
from fractions import Fraction as F
from math import asinh, exp, log, cosh, sinh, tanh, isclose
from itertools import product


def equal(x, y):
    assert isclose(x, y, rel_tol=1e-10, abs_tol=1e-11), (x, y)


# Unprojected free-endpoint modes, including the right kernel, by elimination.
for k, t, r in product((1, 2, 5, 17), (0, .01, .37, 1, 3.6), (0, .27, 1)):
    w = 2*asinh(t/2)
    h = 1+t*t/2
    p, q = 1., 0.
    for j in range(1, k):
        p, q = 2*h*p-q, p
    det = h*p-q
    equal(det, cosh(k*w))
    equal(p/det, tanh(k*w)/sinh(w) if t else k)
    equal((det+r*sinh(w)*p)/det, 1+r*tanh(k*w))
    for u, v in ((0, 1), (2, -3), (1, 1)):
        a = (u-v)**2/2+t*t*(u*u+v*v)/4
        equal(a+r*sinh(w)*(v*v-u*u)/2,
              (1-r)*a+r*exp(w)*(v-exp(-w)*u)**2/2)
print("Free and tilted determinants, variances and (7) agree including zero modes.")

# Two disjoint supported test functions on a finite group; Haar is uniform.
n = 5
states = range(n)
A = [[(1+i*j/9+(3 if i == j else 0))/8 for j in states] for i in states]
h, g = [1., 2., 0., 0., 0.], [0., 0., 1., 3., 1.]
k = 2


def law(h):
    c = sum(h[i]*A[i][j]*h[j] for i,j in product(states, repeat=2))
    joint = [[h[i]*A[i][j]*h[j]/c for j in states] for i in states]
    mu = list(map(sum, joint))
    cond = [[z/p if p else 0 for z in row] for row,p in zip(joint,mu)]
    return mu, cond


def path_test(h, g):
    mx, _ = law(h)
    my, K = law(g)
    z = sum(h[x]*A[x][j]*A[j][l]*g[l] for x,j,l in product(states,repeat=3))
    for y in states:
        if not my[y]:
            continue
        out, ent, score = {}, 0., 0.
        for x,j,l in product(states, repeat=3):
            p = mx[x]*K[y][j]*K[j][l]
            if not p:
                continue
            # Deterministic right translations conditional on both starts.
            b = (j+2*x+3*y) % n
            assert (x,b,l) not in out
            out[x,b,l] = p
            ent -= p*log(p)
            score += p*log(h[x]*A[x][b]*A[b][l]*g[l])
        equal(sum(out.values()), 1)
        equal(ent, -sum(p*log(p) for p in out.values()))
        assert score+ent <= log(z)+1e-12
    return z


equal(path_test(h,g), path_test(g,h))
print("Both triangular transports preserve conditional entropy on Z/5, with equal target integrals.")

# Unequal nodal sizes for a positive symmetric kernel, and a hidden line.
for p, r, j in product((.01,.25,.97), (.5,.97,.999999), (1,2,9)):
    a, b = p**.5, (1-p)**.5
    off = (1-r**j)*a*b
    assert off <= (1-r**j)*min(a/b,b/a)+1e-13
for s in (4, 8, 16):
    V = s**3
    a = 1/s
    for m in (1, 1/s, exp(-V**.5)):
        for wait in (0, V):
            equal(exp(-a*m*(2*wait+s))/exp(-a*m*(2*wait)), exp(-m))
print("Unequal nodal ratios and all-wait centered returns agree.")
