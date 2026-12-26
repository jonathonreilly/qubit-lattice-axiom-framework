"""Finite controls for MX213x. Python 3, NumPy and SciPy. No Wilson extrapolation."""
from fractions import Fraction
from itertools import permutations
from math import e, exp, log, pi, prod, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import ive, roots_chebyu, roots_hermitenorm, kv

I = np.eye(2, dtype=complex)
basis = np.array([I, [[0, 1j], [1j, 0]], [[0, 1], [-1, 0]], [[1j, 0], [0, -1j]]])


def tr(a):
    return np.trace(a) / 2


def su2(x):
    return np.einsum("i,ijk->jk", x / np.linalg.norm(x), basis)


def hs(a):
    return sqrt(tr(a.conj().T @ a).real)


def average_adjoint(b, center, inverse):
    # The 6 axes integrate all degree <= 2 angular polynomials.
    x, wt = roots_chebyu(96)
    wt *= np.exp(b * (x - 1))
    wt /= wt.sum()
    out = np.zeros((4, 4), complex)
    for i in range(1, 4):
        for sign in (-1, 1):
            group = center @ (x[:, None, None] * I
                              + sign * np.sqrt(1 - x*x)[:, None, None] * basis[i])
            if inverse:
                group = group.conj().transpose(0, 2, 1)
            acted = (group[:, None] @ basis
                     @ group.conj().transpose(0, 2, 1)[:, None])
            out += np.einsum("r,aij,rbij->ab", wt, basis.conj(), acted) / 12
    return out


def vector(a):
    return np.einsum("aij,ij->a", basis.conj(), a) / 2


def matrix(v):
    return np.einsum("a,aij->ij", v, basis)


def links():
    center = su2(np.array([2., 3., -1., 4.]))
    for b in (0, 0.2, 1, 6, 30, 60):
        beta = max(1, b / 6)
        lam = ive(3, b) / ive(1, b) if b else 0
        assert 0 <= lam <= 1 - 1 / (6 * e * beta)
        for inverse in (False, True):
            g = center.conj().T if inverse else center
            predicted = np.stack([vector(g @ a @ g.conj().T) for a in basis], axis=1)
            predicted[:, 1:] *= lam
            direct = average_adjoint(b, center, inverse)
            assert np.max(abs(direct - predicted)) < 2e-13
    direct = average_adjoint(6, center, True)
    assert np.linalg.norm(direct - average_adjoint(6, center, False)) > 0.1
    # Four nested connectors with deterministic, noncommuting rotations.
    a = [su2(np.array([j+1., 2-j, j+2, 1.])) - (j+1)*I/13 for j in range(5)]
    connectors = []
    beta = 2
    d = 19
    for j in range(4):
        turn = su2(np.array([1., j+2, 4-j, j-2]))
        left = average_adjoint(6*beta, turn, True)
        right = average_adjoint(5*beta, center, j % 2 == 1)
        connectors.append(np.linalg.matrix_power(left @ right, d//2) @ left)
    x = a[-1]
    for left, channel in reversed(list(zip(a[:-1], connectors))):
        x = left @ matrix(channel @ vector(x))
    err = abs(tr(x) - prod(map(tr, a)))
    cost = prod(np.linalg.norm(y, 2) for y in a)
    assert err <= cost * 4 * exp(-d/(6*e*beta))
    assert err > 1e-12  # replacing every conditional law by Haar exactly is false
    assert hs(a[0]) > abs(tr(a[0]))
    print("Conditional joined-word error", f"{err:.9g}")


def interpolation():
    for n in [1, 2, 3, 4, 8, 16, 32, 64]:
        length = 2*n + 5
        ts = [length + i*(length//n) for i in range(n)]
        weights = [prod(Fraction(b, b-a) for b in ts if b != a) for a in ts]
        assert sum(map(abs, weights)) <= 32**n
        for k in range(n):
            assert sum(w*x**k for x, w in zip(ts, weights)) == int(k == 0)
        # Exact derivative remainder multiplier after the cone bound.
        assert prod(Fraction(4*x, 2048*length) for x in ts) <= Fraction(1, 256**n)
    for j in range(8):
        previous = prod(Fraction(1, 256**(2**k)) for k in range(j))
        assert previous * 32**(2**j) == Fraction(256, 8**(2**j))
    # Violating the cone can kill the sole sample but leave the full norm.
    ell = 13
    p = pi/(2*ell)
    assert 32*abs(np.cos(p*ell)) + 1/256 < 1
    print("Interpolation and telescoping verified in rational arithmetic")


def scale():
    A, D, M = 7, 4, 16384
    t = np.arange(1, M+1)
    for mass in (0., 9.):
        c = np.exp(-mass*t/M)/t**2
        assert c[-1] >= M**(-D)
        m = 1 + int(np.argmax(A*np.log(t) + np.log(c)))
        assert m >= M**(1-D/A)
        assert np.max(c[:m]/c[m-1]*(t[:m]/m)**A) <= 1 + 1e-12
        assert np.min(np.log(c[m-1:]/c[m-1])
                      + 2*A*log(3)*(t[m-1:]-m)/m) >= -1e-12
        print("Scale selected", m, "mass", mass)
    assert -M < -D*log(M)  # fixed lattice mass violates the floor


def packet():
    for eps in (0.1, 0.03, 0.01, 0.003):
        # Ball packet of mass one. Two signs at times 1, 2.
        def square(sign):
            return 8*pi**2/eps**3 * quad(
                lambda s: exp(-4*eps*s)*(1+sign*exp(-eps*s))**4, 0, 1)[0]
        assert square(-1) <= 8*pi**2*eps/5
        assert square(1) > eps**(-3)
    print("Neutral packet square", f"{square(-1):.9g}", "charged", f"{square(1):.9g}")


def moments(q, n, chord=False):
    # Direct Wick permutations via matrix traces, independent of charge balance.
    shift = np.roll(np.eye(q), 1, axis=0)
    if chord:
        shift[0, 2] += 1
    nt = 2*n + 1
    phases = np.exp(2j*pi*np.arange(nt)/nt)[:, None, None]
    matrices = phases*shift + phases.conj()*shift.T
    traces = [np.trace(np.linalg.matrix_power(matrices, k), axis1=1, axis2=2)
              for k in range(n+1)]
    # All time insertions have distinct times. The diagonal never contracts.
    values = np.zeros(nt, complex)
    for permutation in permutations(range(n)):
        if any(i == j for i, j in enumerate(permutation)):
            continue
        weight = prod(kv(1., abs(i-j))/abs(i-j)
                      for i, j in enumerate(permutation))
        remaining = set(range(n))
        factor = np.ones(nt, complex)
        while remaining:
            a = next(iter(remaining))
            k = 0
            while a in remaining:
                remaining.remove(a)
                k += 1
                a = permutation[a]
            factor *= traces[k]
        values += weight*factor
    return np.fft.fft(values)/nt


def cycle():
    x, w = roots_hermitenorm(200)
    w /= sqrt(2*pi)
    for q in range(3, 8):
        for n in range(1, q):
            v = moments(q, n)
            assert max(abs(v[1:])) < 1e-10 * max(1., abs(v[0]))
        v = moments(q, q)
        assert v[q].real > 0 and abs(v[-q] - v[q]) < 1e-9
        assert max(abs(v[1:q])) < 1e-9
        y = np.cos(q*x)
        var = w @ (y*y) - (w @ y)**2
        assert abs(var - (1-exp(-q*q))**2/2) < 1e-12
        print("First cycle", q, "variance of cosine", f"{var:.10g}")
    assert abs(moments(6, 3, chord=True)[3]) > 0.01


if __name__ == "__main__":
    links()
    interpolation()
    scale()
    packet()
    cycle()
