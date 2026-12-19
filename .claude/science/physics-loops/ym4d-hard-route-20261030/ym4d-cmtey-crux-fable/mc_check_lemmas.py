#!/usr/bin/env python3
"""Monte Carlo cross-check (GUIDE ONLY) of Lemma 3.1/3.2 and Lemma 3.6 of cmtey-crux-fable.md.

Two-dimensional SU(2) Wilson model on a 3 x 3 torus, weight exp(beta * sum_p u_p), many independent Metropolis chains
(vectorised).  SU(2) elements are unit quaternions q = (q0, q1, q2, q3), u = (1/2) tr = q0 of the plaquette product.

Check 1 (Lemma 3.1/3.2): for random constants a_l, c_l, compare the sample mean of u_p(tau U) with
          kappa_p * (sample mean of u_p), kappa_p from the link-end inner products.
Check 2 (Lemma 3.6): move one link by g = exp(theta * n.sigma i) with the axis n taken from the staple sum of that
          link (a field-dependent axis); compare the mean of sum_{p contains l} u_p after the move with
          cos(theta) * (mean before the move).
"""
import numpy as np

rng = np.random.default_rng(1234567)
L = 3
BETA = 2.0
NCH = 40000
NTHERM = 300
NMEAS = 40
NSKIP = 5


def qmul(p, q):
    p0, p1, p2, p3 = p[..., 0], p[..., 1], p[..., 2], p[..., 3]
    q0, q1, q2, q3 = q[..., 0], q[..., 1], q[..., 2], q[..., 3]
    return np.stack([p0 * q0 - p1 * q1 - p2 * q2 - p3 * q3,
                     p0 * q1 + p1 * q0 + p2 * q3 - p3 * q2,
                     p0 * q2 - p1 * q3 + p2 * q0 + p3 * q1,
                     p0 * q3 + p1 * q2 - p2 * q1 + p3 * q0], axis=-1)


def qinv(p):
    return p * np.array([1.0, -1.0, -1.0, -1.0])


def haar(shape):
    v = rng.standard_normal(shape + (4,))
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def lid(x, y, a):
    return ((x % L) * L + (y % L)) * 2 + a


def plaq(U, x, y):
    # U_p = U_(x,1) U_(x+1,2) U_(x+2,1)^-1 U_(x,2)^-1  with directions 0 and 1
    return qmul(qmul(U[:, lid(x, y, 0)], U[:, lid(x + 1, y, 1)]),
                qmul(qinv(U[:, lid(x, y + 1, 0)]), qinv(U[:, lid(x, y, 1)])))


def action_local(U, x, y, a):
    # sum of u_p over the two plaquettes containing link (x, y, a)
    if a == 0:
        return plaq(U, x, y)[:, 0] + plaq(U, x, y - 1)[:, 0]
    return plaq(U, x, y)[:, 0] + plaq(U, x - 1, y)[:, 0]


def sweep(U, eps=0.9):
    for x in range(L):
        for y in range(L):
            for a in range(2):
                l = lid(x, y, a)
                old = action_local(U, x, y, a)
                r = rng.standard_normal((NCH, 4)) * eps
                r[:, 0] = 1.0
                r /= np.linalg.norm(r, axis=1, keepdims=True)
                keep = U[:, l].copy()
                U[:, l] = qmul(keep, r)
                new = action_local(U, x, y, a)
                rej = rng.random(NCH) >= np.exp(np.minimum(0.0, BETA * (new - old)))
                U[rej, l] = keep[rej]


def main():
    nl = 2 * L * L
    U = haar((NCH, nl))
    for _ in range(NTHERM):
        sweep(U)
    # constants
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "moderate":
        # constants at moderate distance from the identity, so that the kappa_p are of order one
        def near(shape):
            v = 0.45 * rng.standard_normal(shape + (4,)); v[..., 0] = 1.0
            return v / np.linalg.norm(v, axis=-1, keepdims=True)
        a_c = near((nl,)); c_c = near((nl,))
    else:
        a_c = haar((nl,))
        c_c = haar((nl,))
    # link-end vectors: w(y,+a) = a_(y,a);  w(y,-a) = c_(y-a,a)^-1
    def w(x, y, end):
        a, sgn = end
        if sgn > 0:
            return a_c[lid(x, y, a)]
        return qinv(c_c[lid(x - (a == 0), y - (a == 1), a)])
    def kappa(x, y):
        t1 = np.dot(w(x, y, (0, +1)), w(x, y, (1, +1)))
        t2 = np.dot(w(x + 1, y, (0, -1)), w(x + 1, y, (1, +1)))
        t3 = np.dot(w(x + 1, y + 1, (1, -1)), w(x + 1, y + 1, (0, -1)))
        t4 = np.dot(w(x, y + 1, (0, +1)), w(x, y + 1, (1, -1)))
        return t1 * t2 * t3 * t4
    acc_u = np.zeros((L, L)); acc_ut = np.zeros((L, L)); acc_ut2 = np.zeros((L, L))
    acc_b = 0.0; acc_a = 0.0; acc_b2 = 0.0; acc_a2 = 0.0
    theta = 0.7
    for _ in range(NMEAS):
        for _ in range(NSKIP):
            sweep(U)
        Ut = qmul(qmul(a_c[None, :, :], U), c_c[None, :, :])
        for x in range(L):
            for y in range(L):
                acc_u[x, y] += plaq(U, x, y)[:, 0].mean()
                m = plaq(Ut, x, y)[:, 0]
                acc_ut[x, y] += m.mean(); acc_ut2[x, y] += m.var() / NCH
        # Lemma 3.6 on link (0,0,0): staples S_p with u_p = Re(U_l S_p); axis from Sigma = S_1 + S_2
        l = lid(0, 0, 0)
        s1 = qmul(qmul(U[:, lid(1, 0, 1)], qinv(U[:, lid(0, 1, 0)])), qinv(U[:, lid(0, 0, 1)]))
        s2 = qmul(qmul(qinv(U[:, lid(1, L - 1, 1)]), qinv(U[:, lid(0, L - 1, 0)])), U[:, lid(0, L - 1, 1)])
        sig = s1 + s2
        before = (qmul(U[:, l], sig))[:, 0]
        n = sig[:, 1:] / np.linalg.norm(sig[:, 1:], axis=1, keepdims=True)
        g = np.concatenate([np.full((NCH, 1), np.cos(theta)), np.sin(theta) * n], axis=1)
        after = (qmul(qmul(U[:, l], g), sig))[:, 0]
        acc_b += before.mean(); acc_a += after.mean(); acc_b2 += before.var() / NCH; acc_a2 += after.var() / NCH
    acc_u /= NMEAS; acc_ut /= NMEAS; err = np.sqrt(acc_ut2) / NMEAS
    print("Check 1 (Lemma 3.1/3.2): plaquette, kappa, kappa*E[u], E[u o tau], naive standard error")
    worst = 0.0
    for x in range(L):
        for y in range(L):
            k = kappa(x, y)
            d = acc_ut[x, y] - k * acc_u[x, y]
            worst = max(worst, abs(d) / (3 * err[x, y] + 1e-12))
            print(f"  ({x},{y})  kappa={k:+.5f}  kappa*E[u]={k * acc_u[x, y]:+.5f}  E[u o tau]={acc_ut[x, y]:+.5f}  se~{err[x, y]:.5f}")
    print("  largest |difference| in units of 3 naive standard errors:", round(worst, 3),
          "(naive errors ignore autocorrelation between the", NMEAS, "measurements, so they are too small)")
    b = acc_b / NMEAS; a = acc_a / NMEAS
    print(f"Check 2 (Lemma 3.6): theta={theta}: cos(theta)*E[sum u] = {np.cos(theta) * b:+.5f},  E[sum u o tau] = {a:+.5f},"
          f"  naive se ~ {np.sqrt(acc_a2) / NMEAS:.5f}")


if __name__ == "__main__":
    main()
