"""Finite checks for FB201. Run python3 -W error blocks201.py."""
from math import comb, exp
import numpy as np


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=2e-10, atol=2e-12)


def sq(m):
    return np.vdot(m, m).real


def adj(m):
    return m.conj().T


def finite_cylinder(steps, width, clustered=False):
    rng = np.random.default_rng(197+steps+width)
    size, h = 9, .25
    u, b = steps*h, width*h
    raw = rng.uniform(.1, 1., (size, size))
    R = raw @ raw.T + np.diag(np.full(size, 8.) if clustered else np.linspace(2., 20., size))
    R /= np.linalg.eigvalsh(R)[-1]
    vals, vec = np.linalg.eigh(R)
    energies = -np.log(vals)/h
    energies[abs(energies) < 1.e-13] = 0.
    Z = np.sum(vals**steps)
    mod = rng.uniform(0, 1, R.shape)*np.exp(2j*np.pi*rng.uniform(size=R.shape))
    slab = mod*np.linalg.matrix_power(R, width)
    A = vec.T @ slab @ vec
    D = adj(A) @ A
    assert np.linalg.norm(A-adj(A)) > 1.e-4
    p = vals**steps/Z
    s = steps-4*width
    half = vals**(s/2.)
    split = (vals**(s//2), vals**(s-s//2))
    mid = np.trace((half[:, None]*D) @ (half[:, None]*D)).real
    asym = np.trace((split[0][:, None]*D) @ (split[1][:, None]*D)).real
    assert mid <= asym + 1.e-12 and asym <= Z + 1.e-12
    if s % 2:
        assert asym > mid
    labels = np.floor(u*energies).astype(int)
    blocks = {i: np.flatnonzero(labels == i) for i in np.unique(labels)}
    if clustered:
        assert len(blocks) < size
    V = {i: exp(-s*h*i/u)*sq(D[np.ix_(idx, idx)]) for i, idx in blocks.items()}
    assert sum(V.values()) <= exp(1)*mid+1.e-12

    gap = energies[:, None]-energies[None, :]
    a = (gap-3.6)/3.4
    chi = np.zeros_like(a)
    keep = abs(a) < 1.
    chi[keep] = np.exp(-a[keep]**2/(1.-a[keep]**2))
    B = chi*A*np.exp(b*energies)
    C = np.exp(u*gap)*B
    X = C @ adj(B)-adj(B) @ B
    Y = adj(X)*np.sqrt(p)
    direct = abs(A)**2 * np.exp(-(u-2*b)*energies)/Z
    assert direct.sum() <= 1.+1.e-12
    edges = direct*chi**2
    assert edges.sum() > 1.e-8
    close(edges, abs(B)**2*p)
    close(np.vdot(Y, np.diag(np.sqrt(p))), 0.)
    for cut in energies:
        upper = energies >= cut
        flux = np.vdot(Y, np.diag(upper*np.sqrt(p)))
        close(flux, edges[np.ix_(upper, ~upper)].sum())
    mu = np.bincount(np.floor(energies/.1).astype(int), weights=edges.sum(axis=0))
    assert mu @ mu <= mu.sum()*np.sqrt(sq(Y))/2+1.e-12

    # A finite-dimensional bound valid for every entry multiplier of modulus <=1:
    # Schatten-4 <= Hilbert-Schmidt <= size^(1/4) Schatten-4 before filtering.
    fact = size*exp(4*b/u)
    for i, I in blocks.items():
        for j, J in blocks.items():
            for f, F in blocks.items():
                left = adj(B[np.ix_(F, J)]) @ B[np.ix_(F, I)]
                right = B[np.ix_(J, F)] @ adj(C[np.ix_(I, F)])
                assert exp(-i)*sq(left) <= fact*exp((j-i)/2)*np.sqrt(V[i]*V[j])+1.e-12
                assert exp(-i)*sq(right) <= fact*exp(2+i-f)*V[f]+1.e-12
    print("mesh, slab, blocks, accepted", steps, width, len(V), round(mu.sum(), 8))


def bits():
    # One marked row with b>0, computed first in the ordinary row basis.
    vec = np.array([[1., 1.], [1., -1.]])/np.sqrt(2.)
    h, steps, width, nu = .2, 15, 3, .7
    R = (vec*np.array([1., exp(-h*nu)])) @ vec.T
    A = vec.T @ np.diag([1., -1.]) @ np.linalg.matrix_power(R, width) @ vec
    B = np.tril(A, -1)*np.array([1., exp(width*h*nu)])
    r = exp(steps*h*nu)
    p = 1./(1.+r)
    C = r*B
    X = C @ adj(B)-adj(B) @ B
    Y = adj(X)*np.sqrt([1.-p, p])
    close(sq(Y), r)
    S = np.diag(np.sqrt([1.-p, p]))
    close(sq(np.kron(Y, S)+np.kron(S, Y)), 2*r)
    close(sq(Y+Y), 4*r)
    for n in (1, 2, 8, 64, 128):
        law = np.array([comb(n-1, k)*p**k*(1.-p)**(n-1-k) for k in range(n)])
        theta = 2*np.pi*np.arange(2*n+1)/(2*n+1)
        close(law @ law, np.mean((1-4*p*(1-p)*np.sin(theta/2)**2)**(n-1)))
        assert (1.-p)**2*(law @ law) <= (1.-p)*np.sqrt(n*r)/(2*n)+1.e-12
    print("independent and repeated slab marks and collision identity passed")


if __name__ == "__main__":
    finite_cylinder(11, 0)
    finite_cylinder(15, 2)
    finite_cylinder(16, 2)
    finite_cylinder(15, 2, True)
    finite_cylinder(16, 2, True)
    bits()
