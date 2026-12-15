"""Finite checks of dyadic8.md. No claim of continuum verification."""
import numpy as np

rng = np.random.default_rng(806)
L = 301
energy = np.array([0., .025, .043, .055, .090, .12])
dim = len(energy)
P = np.diag([1.] + [0.]*(dim-1))


def R(x):
    assert x >= 0
    return np.diag(np.exp(-x*energy))


def norm(A, p):
    return np.linalg.norm(np.linalg.svd(A, compute_uv=False), ord=p)


def bound(A, w, p):
    phase = A.conj().T
    z = L/p-w
    B = R(z/2)@A@R(z/2)
    if p == 1:
        assert np.linalg.eigvalsh(B).min() > -1.e-9
        assert np.isclose(norm(B, 1), np.trace(B))
        return norm(B, 1)
    c = 2
    caps = []
    for D in [A, phase]:
        glued = D@R(c)@D.conj().T
        endpoint = R(z-c/2)@D@R(c/2)
        caps.append(norm(endpoint, p)**p)
        assert np.isclose(caps[-1], norm(R(z-c/2)@glued@R(z-c/2), p/2)**(p/2))
        assert caps[-1] <= bound(glued, 2*w+c, p//2)+1.e-9
    assert norm(B, p)**p <= max(caps)+1.e-9
    return max(caps)


for _ in range(12):
    A = (rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim)))/3
    for p in (2,4,8,16):
        bound(A, 3, p)
print("48 dyadic compressions with complex marks and fractional exterior powers passed")

# Three-slot products with a nontrivial charge sector.
neutral = np.diag([1.,1.,0.,1.,0.,1.])
M0 = np.trace(neutral@R(L))
assert 1 < M0 < 2
widths = [3,5,2]
gaps = [80,100,111]
p = 8
ells = [g-L/p+(widths[i]+widths[(i+1)%3])/2 for i,g in enumerate(gaps)]
assert sum(ells)/L+3/p == 1
for _ in range(32):
    marks = []
    direct, padded, kept = np.eye(dim), np.eye(dim), np.eye(dim)
    for w, g, ell in zip(widths, gaps, ells):
        A = rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
        I = np.eye(dim)
        A = neutral@A@neutral+(I-neutral)@A@(I-neutral)
        B = R((L/p-w)/2)@A@R((L/p-w)/2)
        marks.append(B)
        direct = direct@A@R(g)@neutral
        padded = padded@B@R(ell)@neutral
        kept = kept@B@P
        assert np.isclose(norm((neutral-P)@R(ell),L/ell), (M0-1)**(ell/L))
    assert np.isclose(np.trace(direct), np.trace(padded))
    loss = abs(np.trace(direct)-np.trace(kept))
    assert loss <= 3*M0*(M0-1)**(min(ells)/L)*np.prod([norm(B,p) for B in marks])
print("32 three-slot comparisons with charged spectators passed")
