#!/usr/bin/env python3
"""
Exact verification of Part I (Lemma 2.1 & Theorem 2.2 / X3-QP):
Checks on finite 4D SU(2) lattices (with exact rational unit quaternions via Cayley / Pythagorean triples)
that:
1. Every plaquette holonomy on Q_e(Lambda_tilde; T) is strictly T-periodic in time;
2. The fundamental-slab untwisted action under the cyclic shift t -> (t+1) mod T matches Stage0.twistedPartition
   identically for all 8 electric twists e in {0, 1}^3;
3. For BOTH even (L_c = 2) and odd (L_c = 3) block factors with n = L_c * n' (n' >= 2) and T = L_c * T' (T >= 2),
   straight coarse paths W_c(U_hat) satisfy exact coarse quasi-periodicity sigma_{e, n'} for all 8 twists.
"""
from fractions import Fraction

# Exact rational unit quaternions (Pythagorean 4-tuples)
QUATS = [
    (Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
    (Fraction(3, 5), Fraction(4, 5), Fraction(0), Fraction(0)),
    (Fraction(1, 3), Fraction(2, 3), Fraction(2, 3), Fraction(0)),
    (Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)),
    (Fraction(1, 9), Fraction(-4, 9), Fraction(4, 9), Fraction(-7, 9)),  # 1+16+16+49=82? Wait: 2^2+3^2+6^2+0=49!
]
QUATS[-1] = (Fraction(2, 7), Fraction(-3, 7), Fraction(6, 7), Fraction(0))

for q in QUATS:
    assert sum(c*c for c in q) == 1

def qmul(a, b):
    return (
        a[0]*b[0] - a[1]*b[1] - a[2]*b[2] - a[3]*b[3],
        a[0]*b[1] + a[1]*b[0] + a[2]*b[3] - a[3]*b[2],
        a[0]*b[2] - a[1]*b[3] + a[2]*b[0] + a[3]*b[1],
        a[0]*b[3] + a[1]*b[2] - a[2]*b[1] + a[3]*b[0],
    )

def qconj(a):
    return (a[0], -a[1], -a[2], -a[3])

def qneg(a):
    return (-a[0], -a[1], -a[2], -a[3])

def sigma_sign(e_bits, n, x, mu):
    if mu < 3 and e_bits[mu] and (x[mu] % n == 0):
        return -1
    return 1

def step_site(x, mu, sides_sp, is_torus=False, T=None):
    y = list(x)
    if mu < 3:
        y[mu] = (y[mu] + 1) % sides_sp
    else:
        y[3] = (y[3] + 1) % T if is_torus else (y[3] + 1)
    return tuple(y)

def verify_case(L_c, n_prime, T_prime):
    n = L_c * n_prime
    T = L_c * T_prime
    assert n_prime >= 2 and T >= 2
    # Deterministic pseudo-random rational unit quaternion assignment on fundamental slab 0 <= t < T
    slab = {}
    idx = 0
    for x0 in range(n):
        for x1 in range(n):
            for x2 in range(n):
                for t in range(T):
                    for mu in range(4):
                        q = QUATS[(idx * 7 + x0 * 3 + x1 * 5 + x2 * 11 + t * 13 + mu * 17) % len(QUATS)]
                        if (idx + t + mu) % 3 == 0:
                            q = qconj(q)
                        slab[((x0, x1, x2, t), mu)] = q
                        idx += 1

    for mask in range(8):
        e_bits = ((mask >> 0) & 1, (mask >> 1) & 1, (mask >> 2) & 1)

        def get_U_hat(x, mu):
            x0, x1, x2, t_tilde = x
            q_shift, r_t = divmod(t_tilde, T)
            base = slab[((x0 % n, x1 % n, x2 % n, r_t), mu)]
            if (q_shift % 2 != 0) and sigma_sign(e_bits, n, (x0, x1, x2, r_t), mu) == -1:
                return qneg(base)
            return base

        # 1. Check T-periodicity of untwisted plaquette holonomies on cylinder
        for x0 in range(n):
            for x1 in range(n):
                for x2 in range(n):
                    for t in range(-1, T + 1):
                        pt = (x0, x1, x2, t)
                        pt_T = (x0, x1, x2, t + T)
                        for mu in range(4):
                            for nu in range(mu + 1, 4):
                                def plaq_hol(p):
                                    u1 = get_U_hat(p, mu)
                                    u2 = get_U_hat(step_site(p, mu, n), nu)
                                    u3 = qconj(get_U_hat(step_site(p, nu, n), mu))
                                    u4 = qconj(get_U_hat(p, nu))
                                    return qmul(qmul(u1, u2), qmul(u3, u4))
                                assert plaq_hol(pt) == plaq_hol(pt_T), "Plaquette not T-periodic!"

        # 2. Check Stage0.twistedPartition action equality under W(t) = U((t+1) mod T)
        # U((x0,x1,x2, x3), mu) := slab[((x0,x1,x2, (x3 - 1) % T), mu)]
        def get_U_torus(x, mu):
            return slab[((x[0], x[1], x[2], (x[3] - 1) % T), mu)]

        act_cyl = Fraction(0)
        act_tor = Fraction(0)
        for x0 in range(n):
            for x1 in range(n):
                for x2 in range(n):
                    for t in range(T):
                        pt_c = (x0, x1, x2, t)
                        pt_tor = (x0, x1, x2, t)
                        for mu in range(4):
                            for nu in range(mu + 1, 4):
                                u1 = get_U_hat(pt_c, mu)
                                u2 = get_U_hat(step_site(pt_c, mu, n), nu)
                                u3 = qconj(get_U_hat(step_site(pt_c, nu, n), mu))
                                u4 = qconj(get_U_hat(pt_c, nu))
                                hc = qmul(qmul(u1, u2), qmul(u3, u4))[0]
                                act_cyl += (1 - hc)

                                v1 = get_U_torus(pt_tor, mu)
                                v2 = get_U_torus(step_site(pt_tor, mu, n, True, T), nu)
                                v3 = qconj(get_U_torus(step_site(pt_tor, nu, n, True, T), mu))
                                v4 = qconj(get_U_torus(pt_tor, nu))
                                ht = qmul(qmul(v1, v2), qmul(v3, v4))[0]
                                sign = -1 if (nu == 3 and e_bits[mu] == 1 and pt_tor[mu] == 0 and pt_tor[3] == 0) else 1
                                act_tor += (1 - sign * ht)
        assert act_cyl == act_tor, f"Action mismatch: {act_cyl} vs {act_tor}"

        # 3. Check Theorem 2.2 (X3-QP): straight coarse paths satisfy coarse quasi-periodicity
        for z0 in range(n_prime):
            for z1 in range(n_prime):
                for z2 in range(n_prime):
                    for z3 in range(T_prime + 1):
                        for mu in range(4):
                            def coarse_W(zc):
                                prod = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))
                                cur = (L_c * zc[0], L_c * zc[1], L_c * zc[2], L_c * zc[3])
                                for _ in range(L_c):
                                    prod = qmul(prod, get_U_hat(cur, mu))
                                    cur = step_site(cur, mu, n)
                                return prod
                            w0 = coarse_W((z0, z1, z2, z3))
                            wT = coarse_W((z0, z1, z2, z3 + T_prime))
                            cs = sigma_sign(e_bits, n_prime, (z0, z1, z2, z3), mu)
                            expected = qneg(w0) if cs == -1 else w0
                            assert wT == expected, f"Coarse quasi-periodicity failed at L_c={L_c}"

verify_case(L_c=2, n_prime=2, T_prime=1)
verify_case(L_c=2, n_prime=2, T_prime=2)
verify_case(L_c=3, n_prime=2, T_prime=1)
print("PASSED: Part I (Lemma 2.1 & Theorem 2.2 / X3-QP) verified in exact Fraction arithmetic for L_c=2 (even) and L_c=3 (odd), all 8 electric twists.")
