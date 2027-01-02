#!/usr/bin/env python3
"""Referee 5, check A.  Linear algebra behind (2353), (2359), (2387), (2389), (2390).

1. SU(n) twist-eating pair P,Q with PQ = z^{-1} QP; joint characters of (Ad P, Ad Q) on su(n).
2. On a 4D grid with the flat link field (P, Q on the wraps of two directions):
     spec D_A^t D_A = union over theta of spec Delta_theta        (2387)
     det(C_A^t C_A + D_A D_A^t) = U_*^4 , U_* = det D_A^t D_A       (Lemma 1125, W = 1)
3. Independent derivation of the constant of (2389) in a maximal tree gauge:
     pdet(E^t C^t C E) / det(M^t M) = U_*^2 ,
   M = derivative of the constant conjugations on the 3v+1 free links.
4. Same for the untwisted field, constant of (2353)/(2359):
     v^{-1/2} pdet(D^tD)^{1/2} = volume of the gauge columns with the root omitted,
     det(M0^t M0) / pdet(H0) = v^3 / (det' Delta_0)^2   per colour.
"""
import itertools
import numpy as np


def su_basis(n):
    """orthonormal real basis of su(n) for <X,Y> = -Re tr XY"""
    B = []
    for i in range(n):
        for j in range(i + 1, n):
            m = np.zeros((n, n), complex); m[i, j] = 1; m[j, i] = -1; B.append(m / np.sqrt(2))
            m = np.zeros((n, n), complex); m[i, j] = 1j; m[j, i] = 1j; B.append(m / np.sqrt(2))
    for k in range(1, n):
        m = np.zeros((n, n), complex)
        for i in range(k):
            m[i, i] = 1j
        m[k, k] = -1j * k
        B.append(m / np.sqrt(k * (k + 1)))
    return B


def Ad(U, B):
    d = len(B); R = np.zeros((d, d))
    for j, b in enumerate(B):
        X = U @ b @ U.conj().T
        for i, a in enumerate(B):
            R[i, j] = -np.trace(a @ X).real
    return R


def twist_pair(n):
    z = np.exp(2j * np.pi / n)
    Q = np.zeros((n, n), complex)
    for i in range(n):
        Q[(i + 1) % n, i] = 1
    for sgn in (1, -1):
        P = np.diag([z ** (sgn * k) for k in range(n)])
        r = P @ Q @ np.linalg.inv(Q @ P)
        assert np.allclose(r, r[0, 0] * np.eye(n))
        if np.isclose(r[0, 0], z ** (-1)):
            break
    assert np.isclose(r[0, 0], z ** (-1))
    P = P / np.linalg.det(P) ** (1 / n); Q = Q / np.linalg.det(Q) ** (1 / n)
    return P, Q, z


class Grid:
    def __init__(s, l):
        s.l = l; s.v = int(np.prod(l))
        s.sites = list(itertools.product(*[range(a) for a in l]))
        s.idx = {x: i for i, x in enumerate(s.sites)}

    def step(s, x, mu):
        y = list(x); wrap = False; y[mu] += 1
        if y[mu] == s.l[mu]:
            y[mu] = 0; wrap = True
        return tuple(y), wrap


def build(g, R):
    """R[mu] = adjoint matrix carried by a wrap in direction mu.  Left increments:
       (D w)(x,mu) = w(x) - Ad(A) w(x+mu); curl by parallel transport to the base corner."""
    d = R[0].shape[0]; v = g.v; I = np.eye(d)
    D = np.zeros((4 * v * d, v * d))
    L = lambda x, mu: (g.idx[x] * 4 + mu) * d
    for x in g.sites:
        for mu in range(4):
            y, w = g.step(x, mu); A = R[mu] if w else I
            i = L(x, mu); D[i:i+d, g.idx[x]*d:(g.idx[x]+1)*d] += I
            D[i:i+d, g.idx[y]*d:(g.idx[y]+1)*d] -= A
    pairs = [(a, b) for a in range(4) for b in range(a + 1, 4)]
    C = np.zeros((6 * v * d, 4 * v * d))
    for x in g.sites:
        for k, (a, b) in enumerate(pairs):
            r = (g.idx[x] * 6 + k) * d
            xa, wa = g.step(x, a); xb, wb = g.step(x, b)
            Aa = R[a] if wa else I; Ab = R[b] if wb else I
            j = L(x, a); C[r:r+d, j:j+d] += I
            j = L(xa, b); C[r:r+d, j:j+d] += Aa
            j = L(x, b); C[r:r+d, j:j+d] -= I
            j = L(xb, a); C[r:r+d, j:j+d] -= Ab
    return D, C


def delta_spec(l, th):
    q = [(2 * np.pi * np.arange(a) + t) / a for a, t in zip(l, th)]
    e = [2 - 2 * np.cos(x) for x in q]
    s = e[0][:, None, None, None] + e[1][None, :, None, None] + e[2][None, None, :, None] + e[3][None, None, None, :]
    return np.sort(s.ravel())


def tree(g):
    """maximal tree without wraps"""
    T = set()
    for x in g.sites:
        if any(x):
            mu = max(i for i in range(4) if x[i]); y = list(x); y[mu] -= 1
            T.add((tuple(y), mu))
    assert len(T) == g.v - 1
    return T


def logpdet(H, null):
    w = np.linalg.eigvalsh(H); assert np.all(np.abs(w[:null]) < 1e-9), w[:null+1]
    assert w[null] > 1e-7
    return np.log(w[null:]).sum(), w


def run(n, l, order):
    """order: which grid directions carry P and Q"""
    B = su_basis(n); d = len(B); P, Q, z = twist_pair(n)
    AP, AQ = Ad(P, B), Ad(Q, B); I = np.eye(d)
    assert np.allclose(AP @ AQ, AQ @ AP)
    G = AP + 0.37123 * AQ; w, V = np.linalg.eig(G)
    Vi = np.linalg.inv(V)
    ca = np.diag(Vi @ AP @ V); cb = np.diag(Vi @ AQ @ V)
    chars = sorted({(int(round(np.angle(a) * n / 2 / np.pi)) % n,
                     int(round(np.angle(b) * n / 2 / np.pi)) % n) for a, b in zip(ca, cb)})
    want = sorted((a, b) for a in range(n) for b in range(n) if (a, b) != (0, 0))
    ok_char = chars == want
    g = Grid(l)
    R = [I, I, I, I]; R[order[0]] = AP; R[order[1]] = AQ
    D, C = build(g, R)
    assert np.abs(C @ D).max() < 1e-12
    DD = D.T @ D
    spec = np.linalg.eigvalsh(DD)
    ths = []
    for a, b in want:
        th = [0.0] * 4; th[order[0]] = 2 * np.pi * a / n; th[order[1]] = 2 * np.pi * b / n; ths.append(th)
    ref = np.sort(np.concatenate([delta_spec(l, th) for th in ths]))
    e1 = np.abs(spec - ref).max()
    logU = np.log(ref).sum()
    QA = C.T @ C + D @ D.T
    e2 = np.linalg.slogdet(QA)[1] - 4 * logU
    T = tree(g)
    free = [(x, mu) for x in g.sites for mu in range(4) if (x, mu) not in T]
    cols = np.concatenate([np.arange((g.idx[x]*4+mu)*d, (g.idx[x]*4+mu+1)*d) for x, mu in free])
    CE = C[:, cols]; H = CE.T @ CE
    M = np.zeros((len(cols), d))
    for k, (x, mu) in enumerate(free):
        y, wr = g.step(x, mu); A = R[mu] if wr else I
        M[k*d:(k+1)*d] = I - A
    lp, w = logpdet(H, d)
    assert np.abs(H @ M).max() < 1e-10
    e3 = lp - np.linalg.slogdet(M.T @ M)[1] - 2 * logU
    print(f"SU({n}) l={l} dirs={order}: characters ok={ok_char}  max|spec diff|={e1:.1e}  "
          f"log det Q - 4 log U = {e2:.1e}   log pdet H - log det M'M - 2 log U = {e3:.1e}", flush=True)


def run0(l):
    g = Grid(l); v = g.v; I1 = np.eye(1)
    D, C = build(g, [I1] * 4)
    lam = delta_spec(l, [0, 0, 0, 0]); ldet = np.log(lam[1:]).sum()
    Dr = D[:, 1:]
    a = 0.5 * np.linalg.slogdet(Dr.T @ Dr)[1] - (0.5 * ldet - 0.5 * np.log(v))
    iota = np.zeros((4 * v, 4))
    for i in range(v):
        for mu in range(4):
            iota[4*i+mu, mu] = 1
    W = np.hstack([Dr, iota]); q, _ = np.linalg.qr(W, mode='complete'); V = q[:, W.shape[1]:]
    J = np.linalg.slogdet(np.hstack([W, V]))[1]
    b = J - (1.5 * np.log(v) + 0.5 * ldet)
    T = tree(g)
    free = [(x, mu) for x in g.sites for mu in range(4) if (x, mu) not in T]
    cols = [g.idx[x]*4+mu for x, mu in free]
    CE = C[:, cols]; H = CE.T @ CE
    M = np.zeros((len(cols), 4))
    for k, (x, mu) in enumerate(free):
        y, wr = g.step(x, mu)
        if wr:
            M[k, mu] = l[mu]
    lp, w = logpdet(H, 4)
    assert np.abs(H @ M).max() < 1e-10
    c = np.linalg.slogdet(M.T @ M)[1] - lp - (3 * np.log(v) - 2 * ldet)
    print(f"untwisted l={l}: gauge column volume diff={a:.1e}  Jacobian (2353) diff={b:.1e}  "
          f"tree gauge constant of (2359) diff={c:.1e}", flush=True)


if __name__ == "__main__":
    for l in [(2, 2, 2, 2), (3, 2, 2, 4), (3, 3, 3, 2), (5, 2, 3, 2)]:
        run0(l)
    run(2, (2, 2, 2, 2), (0, 1)); run(2, (3, 2, 4, 2), (1, 2)); run(2, (2, 3, 3, 3), (1, 2)); run(2, (3, 5, 2, 2), (1, 2))
    run(3, (2, 2, 2, 2), (1, 2)); run(3, (2, 3, 2, 2), (1, 2)); run(3, (3, 2, 3, 2), (0, 2))
