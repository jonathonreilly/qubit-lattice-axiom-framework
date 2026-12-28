"""JS254 controls. Finite algebra and probability, no Wilson limit test."""
from itertools import combinations, product
from math import cos, sin
import numpy as np


def correction():
    # Finite torus analogue. Keep the harmonic constant separately.
    n = 18
    grid = (n, n, n)
    pairs = list(combinations(range(3), 2))
    def grad(x):
        return np.array([x-np.roll(x, -1, i) for i in range(3)])
    def div(b):
        return sum(b[i]-np.roll(b[i], 1, i) for i in range(3))
    def curl(b):
        return np.array([b[i]+np.roll(b[j], -1, i)-np.roll(b[i], -1, j)-b[j]
                         for i, j in pairs])
    def adj(h):
        c = np.zeros((3, *grid))
        for p, (i, j) in enumerate(pairs):
            c[i] += h[p]-np.roll(h[p], 1, j)
            c[j] += np.roll(h[p], 1, i)-h[p]
        return c

    sym = sum(4*np.sin(np.pi*k/n)**2 for k in np.indices(grid))
    sym[0, 0, 0] = 1
    def solve(x):
        y = np.fft.fftn(x)
        y[0, 0, 0] = 0
        return np.fft.ifftn(y/sym).real

    b = np.zeros((3, *grid))
    b[0, 0, 0, 0] = 1
    b[1, 1, 0, 0] = -1.
    b -= b.mean(axis=(1, 2, 3), keepdims=True)
    phi = solve(div(b))
    h = np.array([solve(y) for y in curl(b)])
    g = grad(phi)
    assert np.max(abs(g+adj(h)-b)) < 1.e-12
    r = np.max(np.abs(np.indices(grid)-n//2), axis=0)
    cut = np.fft.ifftshift(np.clip(2-r/3, 0., 1.))
    recover = b-adj(h*cut)
    assert np.max(abs(div(recover-b))) < 1.e-13
    assert abs(np.sum(recover**2-g**2)-np.sum((recover-g)**2)) < 1.e-12
    assert np.linalg.norm(recover-g) < .1
    assert np.linalg.norm(b+adj(h*cut)-g) > 1
    rng = np.random.default_rng(254)
    x, y = rng.normal(size=(2, 3, *grid))
    temporal = y-x+grad(rng.normal(size=grid))
    corrected = np.sum(b*temporal)-np.sum(h*cut*(curl(y)-curl(x)))
    assert abs(corrected-np.sum(recover*temporal)) < 1.e-12
    print("Hodge sign, exact charge, Gram difference and ribbon correction passed")


def suffix():
    # Use complex SU(2) matrices, independent of the chord implementation.
    def mat(q):
        a, b, c, d = q/np.linalg.norm(q)
        return np.array([[a+1j*b, c+1j*d], [-c+1j*d, a-1j*b]])
    rng = np.random.default_rng(312)
    path = [mat(q) for q in rng.normal(size=(11, 4))]
    def rot(t):
        return mat(np.array([cos(t), 0, sin(t), 0]))
    s = np.eye(2, dtype=complex)
    t, wrong = s.copy(), s.copy()
    step = rot(1.3/len(path))
    for x in path[::-1]:
        t = x@s@step@s.conj().T@t
        wrong = x@step@wrong
        s = x@s
    assert np.linalg.norm(t-s@rot(1.3)) < 1.e-12
    assert np.linalg.norm(wrong-s@rot(1.3)) > .1
    print("noncommuting suffix and untransported multiplication control passed")


def resolvent():
    a, eps = .37, 1.e-4
    spectrum = np.array([a, .81, 46.])
    u = 1/(1+a)
    op = 1/(1+spectrum)
    f = np.array([cos(eps), sin(eps), 0.])
    g = np.array([cos(eps), 0., sin(eps)])
    w = f-g
    loss = np.sum((spectrum-a)**2*op*g*g)
    assert abs(loss - (spectrum@(g*g)-1-2*a+(1+a)**2*(op@(g*g)))) < 1.e-13
    exact = op@(g*g-f*f)
    assert abs(exact + 2*w@((op-u)*g) + (op-u)@(w*w)) < 1.e-15
    assert abs(exact) <= 2*np.linalg.norm(w)*np.sqrt(loss) + w@w
    # Omitting normalization reintroduces the linear term.
    assert abs(op@(((1+eps)*g)**2-f*f)) > eps
    print("centered resolvent change and unequal norm control passed")


def stopped():
    q = .8
    def h2(a, b):
        return (np.sqrt(a)-np.sqrt(b))**2 + (np.sqrt(1-a)-np.sqrt(1-b))**2
    actual = target = 0.
    spent = wrong = first_exit = 0.
    def one(path):
        if not path:
            return .1
        if path[0]:
            return 0.  # Singular arrivals are allowed.
        return .79
    for j in range(6):
        for word in product((0, 1), repeat=j):
            p = q0 = 1.
            out = False
            for t, bit in enumerate(word):
                a = one(word[:t])
                p *= a if bit else 1-a
                q0 *= q if bit else 1-q
                if q0 > 4*p and not out:
                    out = True
                    if t == j-1:
                        first_exit += q0
            if j == 5:
                actual += (np.sqrt(p)-np.sqrt(q0))**2
                continue
            cost = h2(one(word), q)
            spent += p*cost
            wrong += np.sqrt(p*q0)*cost
            if not out:
                target += np.sqrt(p*q0)*cost
    assert abs(actual-wrong) < 1.e-12
    assert abs(actual-spent) > .01
    assert first_exit <= 4*target + 1.e-12
    assert target <= 2*spent and actual <= 12*spent
    print("stopped affinity, singular support and false unstopped identity passed")


if __name__ == "__main__":
    correction()
    suffix()
    resolvent()
    stopped()
