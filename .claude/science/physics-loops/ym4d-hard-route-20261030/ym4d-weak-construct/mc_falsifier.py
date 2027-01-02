#!/usr/bin/env python3
"""GUIDE / falsifier for row 2192. Monte Carlo of Wilson SU(2), weight exp(-beta sum_p (1 - tr U_p / 2)),
on an N^4 torus.  Tests (F1)-(F3), (F5) of the note.  Never a proof step.
Usage: mc_falsifier.py beta N nsweeps ntherm seed
"""
import sys, os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
import numpy as np

beta = float(sys.argv[1]); N = int(sys.argv[2]); nsw = int(sys.argv[3]); nth = int(sys.argv[4]); seed = int(sys.argv[5])
rng = np.random.default_rng(seed)
D = 4

# quaternion (w, x, y, z) <-> w + i (x s1 + y s2 + z s3); arrays [..., 4]
def qmul(a, b):
    aw, ax, ay, az = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    bw, bx, by, bz = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    # product of SU(2) matrices a b with U = w + i v.sigma : vec(ab) = aw bv + bw av - av x bv
    return np.stack([aw*bw - ax*bx - ay*by - az*bz,
                     aw*bx + bw*ax - (ay*bz - az*by),
                     aw*by + bw*ay - (az*bx - ax*bz),
                     aw*bz + bw*az - (ax*by - ay*bx)], axis=-1)
def qinv(a):
    r = a.copy(); r[..., 1:] *= -1; return r
def sh(A, mu, s=1):
    # field at x + s e_mu
    return np.roll(A, -s, axis=mu)

U = np.zeros((D, N, N, N, N, 4)); U[..., 0] = 1.0   # cold start

def staple_sum(mu):
    W = np.zeros((N, N, N, N, 4))
    for nu in range(D):
        if nu == mu: continue
        # S_{+nu} = U_nu(x+mu) U_mu(x+nu)^-1 U_nu(x)^-1
        W += qmul(qmul(sh(U[nu], mu), qinv(sh(U[mu], nu))), qinv(U[nu]))
        # S_{-nu} = U_nu(x+mu-nu)^-1 U_mu(x-nu)^-1 U_nu(x-nu)
        W += qmul(qmul(qinv(sh(sh(U[nu], mu), nu, -1)), qinv(sh(U[mu], nu, -1))), sh(U[nu], nu, -1))
    return W

par = np.indices((N, N, N, N)).sum(axis=0) % 2

def kp_a0(k):
    # Kennedy-Pendleton: density ~ sqrt(1 - a0^2) exp(k a0)
    a0 = np.empty_like(k); todo = np.ones(k.shape, bool)
    while todo.any():
        n = int(todo.sum()); kk = k[todo]
        r1 = 1.0 - rng.random(n); r2 = rng.random(n); r3 = 1.0 - rng.random(n); r4 = rng.random(n)
        x = -(np.log(r1) + np.cos(2*np.pi*r2)**2 * np.log(r3)) / kk
        acc = r4*r4 <= 1.0 - 0.5*x
        idx = np.flatnonzero(todo)
        a0.flat[idx[acc]] = 1.0 - x[acc]
        todo.flat[idx[acc]] = False
    return a0

def sweep():
    for mu in range(D):
        for pr in (0, 1):
            W = staple_sum(mu)           # U_l W enters as (beta/2) tr(U_l W)
            m = (par == pr)
            Wm = W[m]; k = np.sqrt((Wm**2).sum(-1))
            a0 = kp_a0(beta * k)
            n = len(a0)
            ct = 2*rng.random(n) - 1; ph = 2*np.pi*rng.random(n); st = np.sqrt(1 - ct*ct); rr = np.sqrt(np.maximum(0, 1 - a0*a0))
            g = np.stack([a0, rr*st*np.cos(ph), rr*st*np.sin(ph), rr*ct], axis=-1)
            # U_l * (W/k) = g  ->  U_l = g * (W/k)^-1
            Uh = qinv(Wm / k[:, None])
            new = qmul(g, Uh)
            U[mu][m] = new

def measure():
    out = {}
    # ---- (I1): Gram matrix of the six plaquettes through a link, direction mu = 0 only is enough by symmetry; use all mu
    G_a = 0.0; G_r = 0.0; G_s = 0.0; cbar = 0.0; cnt = 0
    I1 = 0.0
    for mu in range(D):
        vs = []
        for nu in range(D):
            if nu == mu: continue
            Sp = qmul(qmul(sh(U[nu], mu), qinv(sh(U[mu], nu))), qinv(U[nu]))
            Sm = qmul(qmul(qinv(sh(sh(U[nu], mu), nu, -1)), qinv(sh(U[mu], nu, -1))), sh(U[nu], nu, -1))
            vs.append(qmul(U[mu], Sp)); vs.append(qmul(U[mu], Sm))
        J = sum(v[..., 1:] for v in vs)
        for i, v in enumerate(vs):
            G_a += (v[..., 1:]**2).sum(-1).mean(); cbar += v[..., 0].mean()
            I1 += (v[..., 1:] * J).sum(-1).mean()
            cnt += 1
        for i in range(0, 6, 2):
            G_r += (vs[i][..., 1:] * vs[i+1][..., 1:]).sum(-1).mean()
        ns = 0; tmp = 0.0
        for i in range(6):
            for j in range(i+1, 6):
                if j == i+1 and i % 2 == 0: continue
                tmp += (vs[i][..., 1:] * vs[j][..., 1:]).sum(-1).mean(); ns += 1
        G_s += tmp / ns
    out['a'] = G_a / cnt; out['c'] = cbar / cnt; out['I1'] = I1 / cnt
    out['r'] = G_r / (3*D); out['s'] = G_s / D
    # ---- cube identity and c2, NL: plaquette plane (m1, m2), third direction rho, cube above (+rho)
    c2 = 0.0; NL = 0.0; absNL = 0.0; bian = 0.0; ncube = 0; sig3 = 0.0; np3 = 0
    for m1 in range(D):
        for m2 in range(D):
            if m2 == m1: continue
            for rho in range(D):
                if rho in (m1, m2): continue
                a = U[m1]; b = sh(U[m2], m1); c = sh(U[m1], m2); d = U[m2]
                e0 = U[rho]; e1 = sh(U[rho], m1); e2 = sh(sh(U[rho], m1), m2); e3 = sh(U[rho], m2)
                ap = sh(a, rho); bp = sh(b, rho); cp = sh(c, rho); dp = sh(d, rho)
                Up = qmul(qmul(qmul(a, b), qinv(c)), qinv(d))
                Utop = qmul(qmul(qmul(ap, bp), qinv(cp)), qinv(dp))
                sa = qmul(qmul(qmul(a, e1), qinv(ap)), qinv(e0))
                sb = qmul(qmul(qmul(b, e2), qinv(bp)), qinv(e1))
                sc = qmul(qmul(qmul(c, e2), qinv(cp)), qinv(e3))
                sd = qmul(qmul(qmul(d, e3), qinv(dp)), qinv(e0))
                La = sa
                Lb = qmul(qmul(a, sb), qinv(a))
                abc = qmul(qmul(a, b), qinv(c))
                Lc = qmul(qmul(abc, sc), qinv(abc))
                Ld = qmul(qmul(Up, sd), qinv(Up))
                Ut = qmul(qmul(e0, Utop), qinv(e0))
                rhs = qmul(qmul(qmul(qmul(qinv(La), qinv(Lb)), Lc), Ld), Up)
                bian = max(bian, np.abs(Ut - rhs).max())
                vp = Up[..., 1:]
                lin = La[..., 1:] + Lb[..., 1:] - Lc[..., 1:] - Ld[..., 1:]
                nl = (vp * lin).sum(-1) - ((vp**2).sum(-1) - (vp * Ut[..., 1:]).sum(-1))
                c2 += (vp * Ut[..., 1:]).sum(-1).mean(); NL += nl.mean(); absNL += np.abs(nl).mean(); ncube += 1
                sig3 += ((2*(1 - Up[..., 0]))**1.5).mean(); np3 += 1
    out['c2'] = c2 / ncube; out['NLcube'] = NL / ncube; out['absNLcube'] = absNL / ncube; out['bianchi_err'] = bian
    out['sig3'] = sig3 / np3
    return out

for _ in range(nth): sweep()
keys = None; acc = []
for it in range(nsw):
    sweep()
    if it % 2 == 0:
        m = measure()
        if keys is None: keys = sorted(m.keys())
        acc.append([m[k] for k in keys])
A = np.array(acc); n = len(A)
# blocked errors
nb = 20; bl = n // nb
means = A.mean(0); errs = np.array([A[:nb*bl, j].reshape(nb, bl).mean(1).std(ddof=1)/np.sqrt(nb) for j in range(A.shape[1])])
print(f"beta={beta} N={N} sweeps={nsw} therm={nth} seed={seed} nmeas={n}")
R = dict(zip(keys, means)); E = dict(zip(keys, errs))
for k in keys:
    scale = 1.0 if k in ('c', 'bianchi_err') else (beta**1.5 if k == 'sig3' else beta)
    tag = "" if scale == 1.0 else (" (x beta^1.5)" if k == 'sig3' else " (x beta)")
    val = A[:, keys.index(k)].max() if k == 'bianchi_err' else R[k]*scale
    print(f"  {k:12s} = {val:.6g} +- {E[k]*scale:.2g}{tag}")
print("checks:")
print(f"  (F1) beta*I1/(3 c) = {beta*R['I1']/(3*R['c']):.5f} +- {beta*E['I1']/(3*R['c']):.5f}   (should be 1)")
print(f"  I1 decomposition: a + r + 4 s = {beta*(R['a']+R['r']+4*R['s']):.5f}  vs beta*I1 = {beta*R['I1']:.5f}")
print(f"  Bianchi sum: 16 s = {16*beta*R['s']:.5f}  vs 4a - 4c2 + 4NL = {beta*(4*R['a']-4*R['c2']+4*R['NLcube']):.5f}")
print(f"  closure: 8a + 4r - 4c2 + 4NL = {beta*(8*R['a']+4*R['r']-4*R['c2']+4*R['NLcube']):.5f}  vs 12 c = {12*R['c']:.5f}")
print(f"  beta*(r - c2) = {beta*(R['r']-R['c2']):.5f} +- {beta*np.hypot(E['r'],E['c2']):.5f}")
print(f"  beta*E[q] = {beta*(1-R['c']):.5f}")
