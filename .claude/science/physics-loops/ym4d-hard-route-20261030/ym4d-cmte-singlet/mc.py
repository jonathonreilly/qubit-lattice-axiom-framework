"""Row 2209, guide only (floating point, Monte Carlo): independent data path for
the sewing formula of the isolated two-cell complex, plus transfer spectrum.
(1) Metropolis on the actual 20 links / 11 plaquettes of C1 u C2 (unit quaternions),
    measuring <P_a> (end face x=0) and <P_f> (wall x=1).
(2) the same two means from the spin-sum (sewing) formula in floats.
(3) eigenvalues of the symmetrized cell transfer T(n,n') = a_n^2 K(n,n') a_n'^2.
Run: OPENBLAS_NUM_THREADS=1 nice python3 -I mc.py
"""
import numpy as np
from scipy.special import iv

rng = np.random.default_rng(2209)


def qmul(p, q):
    a0, a1, a2, a3 = p[..., 0], p[..., 1], p[..., 2], p[..., 3]
    b0, b1, b2, b3 = q[..., 0], q[..., 1], q[..., 2], q[..., 3]
    return np.stack([a0*b0 - a1*b1 - a2*b2 - a3*b3,
                     a0*b1 + a1*b0 + a2*b3 - a3*b2,
                     a0*b2 - a1*b3 + a2*b0 + a3*b1,
                     a0*b3 + a1*b2 - a2*b1 + a3*b0], axis=-1)


def qinv(p):
    return p * np.array([1, -1, -1, -1])


# complex: vertices (x,y,z), x in 0..2, y,z in 0..1
links = {}
def lid(v, mu):
    return links.setdefault((v, mu), len(links))
E = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
def add(v, mu):
    return tuple(v[i] + E[mu][i] for i in range(3))
plaqs = []  # (corner, mu, nu, tag)
for x in range(3):
    plaqs.append(((x, 0, 0), 1, 2, 'wall%d' % x))
for x in range(2):
    for z in range(2):
        plaqs.append(((x, 0, z), 0, 1, 'tube'))
    for y in range(2):
        plaqs.append(((x, y, 0), 0, 2, 'tube'))
P = []
for (v, mu, nu, tag) in plaqs:
    P.append((lid(v, mu), lid(add(v, mu), nu), lid(add(v, nu), mu), lid(v, nu), tag))
NL = len(links)
assert NL == 20 and len(P) == 11
link_plaqs = [[i for i, p in enumerate(P) if l in p[:4]] for l in range(NL)]


def plaq_re(U, i):
    l1, l2, l3, l4, _ = P[i]
    h = qmul(qmul(U[:, l1], U[:, l2]), qmul(qinv(U[:, l3]), qinv(U[:, l4])))
    return h[:, 0]


def mc(s, C=4000, sweeps=3000, burn=500, eps=0.6):
    U = np.zeros((C, NL, 4)); U[..., 0] = 1.0
    ia = [i for i, p in enumerate(P) if p[4] == 'wall0'][0]
    i_f = [i for i, p in enumerate(P) if p[4] == 'wall1'][0]
    acc = []
    for sw in range(sweeps):
        for l in range(NL):
            old = U[:, l].copy()
            S0 = sum(plaq_re(U, i) for i in link_plaqs[l])
            r = rng.normal(size=(C, 4)) * np.array([1, eps, eps, eps]); r[:, 0] = 1
            r /= np.linalg.norm(r, axis=1, keepdims=True)
            U[:, l] = qmul(r, old)
            S1 = sum(plaq_re(U, i) for i in link_plaqs[l])
            rej = rng.random(C) >= np.exp(np.minimum(0, s * (S1 - S0)))
            U[rej, l] = old[rej]
        if sw >= burn and sw % 5 == 0:
            acc.append((plaq_re(U, ia).mean(), plaq_re(U, i_f).mean()))
    acc = np.array(acc)
    # batches of the time series of chain-averages
    nb = 20
    bm = acc[: len(acc) // nb * nb].reshape(nb, -1, 2).mean(axis=1)
    return bm.mean(axis=0), bm.std(axis=0, ddof=1) / np.sqrt(nb)


def formula(s, NM=20):
    a = np.array([iv(n + 1, s) / iv(1, s) for n in range(2 * NM + 3)])
    d = np.arange(1, 2 * NM + 4)
    def Kmat(coef):
        K = np.zeros((NM + 1, NM + 1))
        for n in range(NM + 1):
            for m in range(NM + 1):
                K[n, m] = sum(coef[w] for w in range(abs(n - m), n + m + 1, 2))
        return K
    plain = d * a
    ins = np.array([(plain[n + 1] + (plain[n - 1] if n > 0 else 0)) / 2 for n in range(len(a) - 1)])
    K, Kf = Kmat(plain), Kmat(ins)
    a4 = a[:NM + 1] ** 4
    ea, eins = plain[:NM + 1], ins[:NM + 1]
    Z = (ea * a4) @ K @ (a4 * ea)
    Za = (eins * a4) @ K @ (a4 * ea)
    Zf = (ea * a4) @ Kf @ (a4 * ea)
    T = (a[:NM + 1, None] ** 2) * K * (a[None, :NM + 1] ** 2)
    ev = np.sort(np.linalg.eigvalsh(T))[::-1]
    return Za / Z, Zf / Z, ev[:4]


for s in [0.8, 2.0]:
    pa, pf, ev = formula(s)
    m, e = mc(s)
    t = iv(2, s) / iv(1, s)
    print("s=%.2f formula <P_a>=%.5f <P_f>=%.5f | MC <P_a>=%.5f+-%.5f <P_f>=%.5f+-%.5f | t=%.5f"
          % (s, pa, pf, m[0], e[0], m[1], e[1], t))
    print("       transfer eigenvalues %s ; lambda1/lambda0=%.6e ; t^4=%.6e" % (ev, ev[1] / ev[0], t ** 4))
