"""Check 2511: numerical GUIDE only (no proof role).

Own implementation, written by the checker; it does not import or copy
ym4d-openai-dec-2510/check.py. Exact Fractions where cheap, floats elsewhere.
Run with nice and one BLAS thread.
"""
import itertools
import math
import random
from fractions import Fraction as Fr

import numpy as np

rng = random.Random(2511)
out = []


def say(s):
    out.append(s)
    print(s)


# (a) Q8 square convolution with 2x2 Gaussian-integer matrices (exact).
# Elements are (a, b, c, d) for the quaternion a + b i + c j + d k, as SU(2) matrices
# [[a + b i, c + d i], [-c + d i, a - b i]]; the 2-dim character is the trace 2a.
def qm(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1*a2 - b1*b2 - c1*c2 - d1*d2,
            a1*b2 + b1*a2 + c1*d2 - d1*c2,
            a1*c2 - b1*d2 + c1*a2 + d1*b2,
            a1*d2 + b1*c2 - c1*b2 + d1*a2)


def qconj(p):
    a, b, c, d = p
    return (a, -b, -c, -d)


units = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
Q8 = [u for u in units] + [tuple(-x for x in u) for u in units]


def tr(p):
    return 2 * p[0]


lam = Fr(1, 8)


def dens(read, true):
    # one-link likelihood 1 + (dim * lam) chi(read true^{-1}) with dim = 2
    return 1 + 2 * lam * tr(qm(read, qconj(true)))


reads = [rng.choice(Q8) for _ in range(4)]
hol_read = qm(qm(qm(reads[0], reads[1]), reads[2]), reads[3])
ok = True
fvals = {}
for U in Q8:
    tot = Fr(0)
    for g in itertools.product(Q8, repeat=4):
        trues = [qm(qm(g[0], (1, 0, 0, 0)), qconj(g[1])),
                 qm(qm(g[1], (1, 0, 0, 0)), qconj(g[2])),
                 qm(qm(g[2], (1, 0, 0, 0)), qconj(g[3])),
                 qm(qm(g[3], U), qconj(g[0]))]
        w = Fr(1)
        for r, t in zip(reads, trues):
            w *= dens(r, t)
        tot += w
    f = tot / 8**4
    fvals[U] = f
    pred = 1 + lam**4 * tr(U) * tr(hol_read)
    # chi is real and class-invariant, so the order of the product does not matter for the prediction
    ok = ok and (f == pred)
say(f"(a) Q8 square: gauge-averaged four-link density equals 1 + lam^4 chi(U) chi(V) for all U: {ok}")
# mixture: U_X = U_Y with probability 1/3, else independent Haar; B = E_v Cov(f(U_X), f(U_Y))
Bsum = Fr(0)
for v in Q8:
    hv = qm(qm(qm(reads[0], reads[1]), reads[2]), v)
    vals = [1 + lam**4 * tr(U) * tr(hv) for U in Q8]
    mean = sum(vals) / 8
    var = sum((x - mean)**2 for x in vals) / 8
    Bsum += var / 3
B = Bsum / 8
say(f"(a) Q8 mixture variance B = {B} (1/50331648 = {Fr(1, 50331648)}): {B == Fr(1, 50331648)}")


# (b) Random tests of (6), (10), (11) on a toy row model: row = k binary edge variables,
# symmetric positive transfer T on 2^k states, ring of 4 time slices (X at 0, Y at 2, M = slices 1, 3).
def sqrtm_psd(A):
    w, V = np.linalg.eigh(A)
    w = np.clip(w, 0, None)
    return (V * np.sqrt(w)) @ V.T


def run_toy(k, eta, seed):
    r = np.random.default_rng(seed)
    n = 2**k
    A = r.uniform(0.1, 1.0, size=(n, n))
    T = (A + A.T) / 2
    T2 = T @ T
    norm = math.sqrt(np.trace(T2 @ T2))
    R = T2 / norm                      # PSD since T is symmetric
    Rh = sqrtm_psd(R)
    states = list(itertools.product([0, 1], repeat=k))
    etas = [r.uniform(-eta, eta) for _ in range(k)]
    c, C = 1 - 2 * eta, 1 + 2 * eta

    def lik(e, v, xe):                 # likelihood w.r.t. uniform output measure on {0,1}
        return 1 + 2 * etas[e] * (2 * v - 1) * (2 * xe - 1)

    def G(S, u):
        return np.array([math.prod(lik(e, ue, s[e]) for e, ue in zip(S, u)) for s in states])

    def Ffun(S):
        J = 0.0
        H = 0.0
        KLm = 0.0
        sig = {}
        for u in itertools.product([0, 1], repeat=len(S)):
            g = G(S, u)
            Sg = Rh @ np.diag(g) @ Rh
            hs = math.sqrt(np.sum(Sg * Sg))
            m = float(np.trace(R @ Sg))
            sig[u] = (hs, m, g)
            J += hs / 2**len(S)
        for u, (hs, m, g) in sig.items():
            H += (m / 2**len(S)) * math.log(hs * hs / (m * m))
        F = 2 * math.log(J)
        for u, (hs, m, g) in sig.items():
            om = hs / J
            KLm += (m / 2**len(S)) * math.log(m / om)
        return F, H, KLm, J, sig

    def info(S):                        # exact I(X; W_S), X exact row at time 0, W reports of Y at time 2
        P2 = R * R                      # joint density of (X, Y) w.r.t. counting measure
        I = 0.0
        px = P2.sum(axis=1)
        for u in itertools.product([0, 1], repeat=len(S)):
            g = G(S, u) / 2**len(S)     # P(u | y)
            pxu = P2 @ g
            pu = pxu.sum()
            for x in range(n):
                if pxu[x] > 0:
                    I += pxu[x] * math.log(pxu[x] / (px[x] * pu))
        return I

    trR = float(np.trace(R))
    edges = list(range(k))
    res = {"mono": True, "ceiling": True, "Hle": True, "Ile": True, "incr": True, "var6": True,
           "cq": True, "Fempty": True}
    Fs = {}
    for size in range(k + 1):
        for S in itertools.combinations(edges, size):
            F, H, KLm, J, sig = Ffun(S)
            Fs[S] = (F, sig)
            if size == 0 and abs(F) > 1e-12:
                res["Fempty"] = False
            if F > 2 * math.log(trR) + 1e-9:
                res["ceiling"] = False
            if abs(H - (F - 2 * KLm)) > 1e-9 or H > F + 1e-9:
                res["Hle"] = False
            if info(S) > H + 1e-9:
                res["Ile"] = False
    for S, (F, sig) in Fs.items():
        for e in edges:
            if e in S:
                continue
            S2 = tuple(sorted(S + (e,)))
            F2 = Fs[S2][0]
            if F2 < F - 1e-12:
                res["mono"] = False
            # omega_S-weighted B_e and the (6) variance form
            J = sum(hs for hs, m, g in sig.values()) / 2**len(S)
            EB = 0.0
            for u, (hs, m, g) in sig.items():
                om = hs / (J * 2**len(S))
                # tilted paired law on (x, y): R(x,y)^2 g(x) g(y), normalized
                Pt = (R * R) * np.outer(g, g)
                Pt = Pt / Pt.sum()
                Be = 0.0
                Bv = 0.0
                for v in (0, 1):
                    fv = np.array([lik(e, v, s[e]) for s in states])
                    q = float((Pt.sum(axis=0) * fv).sum())
                    Q = float(fv @ Pt @ fv)
                    if not (c - 1e-12 <= q <= C + 1e-12 and c - 1e-12 <= math.sqrt(Q) <= C + 1e-12):
                        res["cq"] = False
                    Be += 0.5 * (Q - q * q)
                    # (6): Var of E[f_v(Y) | M] under the tilted ring law, M = (slice 1, slice 3)
                    tot = 0.0
                    m1m = 0.0
                    m2m = 0.0
                    for m1 in range(n):
                        for m3 in range(n):
                            wy = T[m1, :] * T[:, m3] * g        # Y between m1 and m3
                            wx = T[m3, :] * T[:, m1] * g        # X between m3 and m1
                            wM = wy.sum() * wx.sum()
                            ey = float((wy * fv).sum() / wy.sum())
                            tot += wM
                            m1m += wM * ey
                            m2m += wM * ey * ey
                    Bv += 0.5 * (m2m / tot - (m1m / tot)**2)
                if abs(Be - Bv) > 1e-9:
                    res["var6"] = False
                EB += om * Be
            d = F2 - F
            if not (EB / C**2 - 1e-12 <= d <= EB / c + 1e-12):
                res["incr"] = False
    return res


agg = None
for seed in range(40):
    k = 2 + (seed % 2)
    res = run_toy(k, 0.3, 1000 + seed)
    agg = res if agg is None else {key: agg[key] and res[key] for key in agg}
say(f"(b) toy rows (40 random T, k = 2 or 3 edges): {agg}")


# (c) Seam identity (3) and two-child increment on random laws (floats).
def H(p):
    p = p[p > 0]
    return float(-(p * np.log(p)).sum())


def marg(P, keep, nv):
    axes = tuple(i for i in range(nv) if i not in keep)
    return P.sum(axis=axes)


ok3 = True
ok2 = True
for trial in range(50):
    kc = 3
    P = np.random.default_rng(trial).uniform(0, 1, size=(2,) * (2 * kc))
    P /= P.sum()
    X = list(range(kc))
    Y = list(range(kc, 2 * kc))
    nv = 2 * kc

    def I(a, b):
        return H(marg(P, a, nv).ravel()) + H(marg(P, b, nv).ravel()) - H(marg(P, sorted(a + b), nv).ravel())

    lhs = I(X, Y) - sum(I([i], [kc + i]) for i in range(kc))
    TCxy = sum(H(marg(P, [i, kc + i], nv).ravel()) for i in range(kc)) - H(P.ravel())
    TCx = sum(H(marg(P, [i], nv).ravel()) for i in range(kc)) - H(marg(P, X, nv).ravel())
    TCy = sum(H(marg(P, [kc + i], nv).ravel()) for i in range(kc)) - H(marg(P, Y, nv).ravel())
    ok3 = ok3 and abs(lhs - (TCxy - TCx - TCy)) < 1e-10
    # two children a = 0, b = 1 (third coordinate summed out)
    Q = P.sum(axis=(2, 5))              # variables X0, X1, Y0, Y1

    def Hq(keep):
        return H(marg(Q, keep, 4).ravel()) if keep else 0.0

    def Ic(a, b, cnd):
        return Hq(sorted(a + cnd)) + Hq(sorted(b + cnd)) - Hq(sorted(a + b + cnd)) - Hq(sorted(cnd))

    inc = Ic([0, 1], [2, 3], []) - Ic([0], [2], []) - Ic([1], [3], [])
    rhs = Ic([0], [3], [2]) + Ic([1], [2], [0]) + Ic([1], [3], [0, 2]) - Ic([1], [3], [])
    ok2 = ok2 and abs(inc - rhs) < 1e-10
say(f"(c) seam identity (3) with 3 children on 50 random laws: {ok3}; two-child increment formula: {ok2}")

# (d) ||A - PAP||_HS <= Tr((1-P)A) + 2 sqrt(Tr A Tr((1-P)A)) on random PSD matrices
okd = True
for trial in range(500):
    r = np.random.default_rng(10**6 + trial)
    n = int(r.integers(2, 9))
    Bm = r.normal(size=(n, n))
    A = Bm @ Bm.T
    kk = int(r.integers(1, n))
    Vq, _ = np.linalg.qr(r.normal(size=(n, n)))
    P = Vq[:, :kk] @ Vq[:, :kk].T
    lhs = np.linalg.norm(A - P @ A @ P)
    t = float(np.trace((np.eye(n) - P) @ A))
    rhs = t + 2 * math.sqrt(float(np.trace(A)) * t)
    okd = okd and lhs <= rhs + 1e-9
say(f"(d) compression inequality of INPUT:529-531 on 500 random PSD matrices: {okd}")


# (e) Russo-Margulis on a 4-element ground set, exact: E_p F(S_p) - F(empty) = sum_e int_0^p E_th[F(S+e) - F(S-e)]
def poly_int(coeffs, p):                # coeffs of theta^i, integral from 0 to p
    return sum(cf * p**(i + 1) / (i + 1) for i, cf in enumerate(coeffs))


def polymul(a, b):
    res = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    return res


oke = True
for trial in range(20):
    N = 4
    Fv = {S: Fr(rng.randint(-20, 20), rng.randint(1, 7)) for r_ in range(N + 1) for S in itertools.combinations(range(N), r_)}
    Fv[()] = Fr(0)
    p = Fr(rng.randint(1, 9), 10)
    lhs = sum(Fv[S] * p**len(S) * (1 - p)**(N - len(S)) for S in Fv)
    rhs = Fr(0)
    for e in range(N):
        others = [x for x in range(N) if x != e]
        for r_ in range(N):
            for T_ in itertools.combinations(others, r_):
                Sp = tuple(sorted(T_ + (e,)))
                weight = [Fr(1)]
                for _ in range(r_):
                    weight = polymul(weight, [Fr(0), Fr(1)])
                for _ in range(N - 1 - r_):
                    weight = polymul(weight, [Fr(1), Fr(-1)])
                rhs += (Fv[Sp] - Fv[T_]) * poly_int(weight, p)
    oke = oke and lhs == rhs
say(f"(e) Russo-Margulis identity, exact, 20 random set functions on 4 links: {oke}")


# (f) INPUT:549 matrix R = [[5,2],[2,4]]/7 with my own channels: positive increments within the two bounds
def toy_R(R, chans, c, C):
    Rh = sqrtm_psd(R)
    trR = float(np.trace(R))
    prevF = 0.0
    flags = []
    for kk in range(1, len(chans) + 1):
        J = 0.0
        for u in itertools.product([0, 1], repeat=kk):
            g = np.array([math.prod(chans[i](x, u[i]) for i in range(kk)) for x in (0, 1)])
            Sg = Rh @ np.diag(g) @ Rh
            J += math.sqrt(np.sum(Sg * Sg)) / 2**kk
        F = 2 * math.log(J)
        flags.append((F >= prevF - 1e-12, F <= 2 * math.log(trR) + 1e-12))
        prevF = F
    return flags


Rm = np.array([[5, 2], [2, 4]]) / 7
chans = [lambda x, u, i=i: 1 + 2 * (0.1 + 0.1 * i) * (2 * x - 1) * (2 * u - 1) for i in range(3)]
say(f"(f) R = [[5,2],[2,4]]/7, three own channels: (monotone, below 2 log Tr R) per step = {toy_R(Rm, chans, 0.4, 1.6)}")


# (g) A+B discard lemma: greedy right-to-left removal of endpoints with a bad-heavy past block
def discard_count(bad, lam):
    Jn = len(bad)
    removed = set()
    j = Jn - 1
    while j >= 0:
        wit = None
        for rr in range(1, j + 1):
            if sum(bad[j - rr:j]) >= lam * rr:
                wit = rr
                break
        if wit is None or j in removed:
            j -= 1
            continue
        for t in range(j - wit + 1, j + 1):
            removed.add(t)
        j = j - wit
    offenders = [j for j in range(Jn) if any(sum(bad[j - rr:j]) >= lam * rr for rr in range(1, j + 1))]
    return len(removed), sum(bad), set(offenders) <= removed


okg = True
for trial in range(300):
    Jn = rng.randint(5, 60)
    dens_b = rng.uniform(0, 0.3)
    bad = [1 if rng.random() < dens_b else 0 for _ in range(Jn)]
    lam_ = rng.uniform(0.05, 0.95)
    nrem, nbad, covered = discard_count(bad, lam_)
    okg = okg and covered and nrem <= nbad / lam_ + 1e-9
say(f"(g) discard lemma on 300 random bad sets: removed <= #bad/lambda and all offenders removed: {okg}")

# (h) rare copied label: 2 log J against -log A
for V in (10, 20, 40):
    m = math.ceil(math.exp(V))
    eps = math.exp(-V / 2)
    J = math.sqrt(1 - eps) + math.sqrt(m * eps)
    A = (1 - eps)**2 + eps**2 / m
    say(f"(h) V = {V}: 2 log J = {2*math.log(J):.4f} (V/2 = {V/2}), -log A = {-math.log(A):.3e}")
