"""Finite oriented Z/3 with unequal binary pins. A check, not Wilson theory."""
from functools import lru_cache
from itertools import product

import numpy as np


def agree(x, y):
    assert np.allclose(x, y, rtol=3e-12, atol=0), (x, y)


def different(x, y):
    assert not np.allclose(x, y, rtol=1e-6, atol=0)


pins = range(2)
links = range(3)
v = [1., 1.12]  # eighth vertex weights
g = np.eye(3) * 4 + 1
long = list(product(links, pins, links))
reverse = [long.index((-b % 3, p, -a % 3)) for a, p, b in long]


def h(s, t, a):
    """Half edge weight. Reversing just the edge changes the weight."""
    return (1 + .13 * (s+t)) * (1 + .77 * ((a+s-t) % 3 == 0))


@lru_cache(None)
def axial(s, l, t, k):
    face = np.empty((3,)*4)
    for a, b, c, d in product(links, repeat=4):
        face[a, b, c, d] = (
            (v[s]*v[l]*v[t]*v[k])**2
            * h(s, l, a)*h(l, t, b)*h(k, t, c)*h(s, k, d)
            * (g[(a+b) % 3] @ g[(d+c) % 3]))
    return face


@lru_cache(None)
def diamond(s, l, t, k):
    # Four independent incoming links at a common central vertex.
    face = np.zeros((3,)*4)
    for p in pins:
        for i, j, r, w in product(links, repeat=4):
            weight = (v[p]**4 * v[s]*v[l]*v[t]*v[k]
                      * h(s, p, i)*h(l, p, j)*h(t, p, r)*h(k, p, w))**2
            labels = [(i-j) % 3, (j-r) % 3, (w-r) % 3, (i-w) % 3]
            face += weight * np.einsum('a,b,c,d->abcd', *g[labels])
    return face


@lru_cache(None)
def doubled(s, l, t, k):
    # Sum open axial faces with four midpoint pins and one center pin.
    result = np.zeros((3, 2, 3)*4)
    for a, b, c, d, o in product(pins, repeat=5):
        result[:, a, :, :, b, :, :, c, :, :, d, :] += np.einsum(
            'ijkz,lmrj,rnqu,kupy->ilmnpqzy', axial(s, a, o, d),
            axial(a, l, b, o), axial(o, b, t, c), axial(d, o, c, k),
            optimize=True)
    return result.reshape((18,)*4)


def triangle(frame, s, l, t):
    # Leg orientations s to l and l to t. Hypotenuse from s to t.
    base = v[s]*v[l]**2*v[t]
    if frame is axial:
        y = np.empty((3, 3, 3))
        for a, b in product(links, repeat=2):
            y[a, b] = base*h(s, l, a)*h(l, t, b)*g[(a+b) % 3]
    else:
        y = np.zeros((3, 3, 18))
        for j, (a, p, b) in enumerate(long):
            weight = base*v[p]**4*h(s, p, a)*h(p, t, b)
            for i in links:
                y[:, :, j] += (weight*h(l, p, i)**2
                               * np.outer(g[(a-i) % 3], g[(b+i) % 3]))
    return y


def cap(frame, s, l, t):
    return np.einsum('abca->bc', frame(s, l, t, l))


def check(frame, turned, rev):
    # Frame tests use direct disjoint sums for the open tensors.
    wrong = 0
    for s, l, t in product(pins, repeat=3):
        c = cap(frame, s, l, t)
        assert np.linalg.eigvalsh(c)[0] >= -1e-9
        small = triangle(frame, l, s, l)
        legs = np.arange(3)
        side = small[-legs % 3, legs].sum(axis=0)
        agree(side[rev], side)
        agree(side @ side, np.trace(cap(frame, s, l, s)))
        tile = turned(l, l, l, l)
        # The turned tile integrates its center, so sum t on the other side.
        if not t:
            fourth = sum(np.trace(np.linalg.matrix_power(cap(frame, s, l, u), 4))
                         for u in pins)
            agree(fourth, np.einsum('abcd,a,b,c,d', tile, *([side]*4)))
            different(fourth, np.einsum('abcd,a,b,c,d', tile, *([small[legs, legs].sum(0)]*4)))
        assert np.trace(c @ c)**3 <= np.trace(c)**2*np.trace(c @ c @ c @ c)*(1+1e-12)

        x = cap(turned, s, l, t)
        y = np.sum(x*x)
        joined = np.zeros_like(x)
        bound = 0.
        for p in pins:
            lower = cap(frame, s, p, l)
            upper = triangle(frame, t, p, l)
            # Its hypotenuse t to l reverses against the outgoing turned side.
            h0 = upper[:, :, rev]
            joined += np.einsum('zux,uv,zvy->xy', h0, lower, h0)
            d = np.einsum('zux,zvx->uv', h0, h0)
            gram = np.einsum('zux,zuy->xy', h0, h0)
            agree(d, cap(frame, t, p, l))
            agree(np.sum(gram**2), np.sum(frame(t, p, l, p)**2))
            bound += ((np.trace(np.linalg.matrix_power(d, 4))**.25
                       * np.trace(np.linalg.matrix_power(lower, 4))**.75)**(1/3)
                      * (np.linalg.norm(gram)*y**.25
                         * np.trace(np.linalg.matrix_power(x, 4))**.25)**(2/3))
        agree(joined, x)
        assert y < bound
        if not np.allclose(joined[np.ix_(rev, rev)], x, rtol=1e-6, atol=0):
            wrong += 1
    print(frame.__name__, 'to', turned.__name__, 'reversal-sensitive cases', wrong)
    assert wrong > 0


if __name__ == '__main__':
    assert __debug__
    # One-site scalar model at negative bulk log checks the actual TM inequality.
    # The smaller square has weight w, the larger one w**2.
    w = .5
    x = w ** 2
    y = x ** 2
    rhs = w**4 * (y * x**4)**.5
    assert y**3 == rhs * w**2
    assert y**3 > rhs * w**4
    check(axial, diamond, [0, 2, 1])
    check(diamond, doubled, reverse)
