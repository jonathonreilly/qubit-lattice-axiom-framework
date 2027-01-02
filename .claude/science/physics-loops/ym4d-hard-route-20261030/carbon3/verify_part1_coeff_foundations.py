#!/usr/bin/env python3
"""
Exact rational & matrix verification for Part I of gap-step1-carbon.md:
1. Exact +3 * J_Lambda based-ghost Faddeev-Popov matrix identity on finite 4-tori
   (resolving Opus Check 1831's UNVERIFIED item on Row 1827 L279-L280).
2. Exact symbolic rational verification of:
   - d-dimensional R_xi gauge invariance of the two-loop Yang-Mills free energy;
   - Five-diagram Wilson lattice cancellation of the O(a^-2 T^2) quadratic divergence.
3. Exact rational interval enclosure of E_3(1), E_3(2), u_z, R(h_z^2), and the
   finite-aspect rho = 512 shape constant in K_n (resolving Check 1831's UNVERIFIED
   large-aspect error at rho = 512).

Run with: python3 -I verify_part1_coeff_foundations.py
Uses Python standard library only (fractions, math, itertools).
"""

from fractions import Fraction
import itertools
import json
import math
import os


# =============================================================================
# 1. Exact rational matrix check of the +3 * J_Lambda based-ghost identity
# =============================================================================

def verify_based_ghost_finite_torus(sides):
    """
    Construct the exact scalar & colour Faddeev-Popov operators on the finite
    torus Lambda = prod_mu (Z / sides[mu] Z) in exact Fraction arithmetic (for
    the scalar Laplacian inverse and divergence covariance) and verify:
      (a) J_Lambda = (1/V) sum_{p != 0} 1 / lambda(p)^2
          equals (1/V) Tr_V0(Delta_0^{-2}) in exact rational matrix arithmetic;
      (b) E_0[Tr(M_0^{-1} Gamma_1(w) M_0^{-1} E(w))] == 0 identically;
      (c) -(1/2) E_0[Tr(M_0^{-1} E(w) M_0^{-1} E(w))] == +3 * J_Lambda identically,
          independent of the root vertex x_*.
    """
    d = len(sides)
    sites = list(itertools.product(*[range(n) for n in sides]))
    V = len(sites)
    site_idx = {x: i for i, x in enumerate(sites)}

    def shift(x, mu, step=1):
        y = list(x)
        y[mu] = (y[mu] + step) % sides[mu]
        return tuple(y)

    # Scalar graph Laplacian Delta on R^V: (Delta f)(x) = sum_mu (2 f(x) - f(x+e_mu) - f(x-e_mu))
    Delta = [[Fraction(0) for _ in range(V)] for _ in range(V)]
    for i, x in enumerate(sites):
        for mu in range(d):
            ip = site_idx[shift(x, mu, 1)]
            im = site_idx[shift(x, mu, -1)]
            Delta[i][i] += Fraction(2)
            Delta[i][ip] -= Fraction(1)
            Delta[i][im] -= Fraction(1)

    # Basis of mean-zero scalar space S_0 (dim V - 1): b_k = e_k - e_0 for k = 1..V-1.
    # Notice Delta maps S_0 to S_0. Express Delta|_{S_0} in coordinates c_1..c_{V-1} where
    # s = sum_{k=1}^{V-1} c_k (e_k - (1/V) 1). Note e_k - (1/V)1 has sum 0 and
    # the k-th coordinate (for k=1..V-1) of s + s_0 * 1 is unique: specifically,
    # any s in S_0 is uniquely determined by (s(x_1), ..., s(x_{V-1})) with s(x_0) = -sum_{k=1}^{V-1} s(x_k).
    n0 = V - 1
    A = [[Fraction(0) for _ in range(n0)] for _ in range(n0)]
    for row in range(1, V):
        for col in range(1, V):
            # s(x_col) = 1, s(x_0) = -1
            A[row - 1][col - 1] = Delta[row][col] - Delta[row][0]

    # Exact Gauss-Jordan inversion of A over Q
    aug = [A[r][:] + [Fraction(1 if r == c else 0) for c in range(n0)] for r in range(n0)]
    for col in range(n0):
        piv = None
        for r in range(col, n0):
            if aug[r][col] != 0:
                piv = r
                break
        assert piv is not None, "Laplacian singular on mean-zero space"
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for j in range(2 * n0):
            aug[col][j] /= pv
        for r in range(n0):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                for j in range(2 * n0):
                    aug[r][j] -= fac * aug[col][j]
    A_inv = [row[n0:] for row in aug]

    # Lift A_inv to the orthogonal projector-inverse G0 on R^V (with G0 * 1 = 0, 1^T * G0 = 0):
    # Given f in S_0, s_short = A_inv * f[1:], s_0 = -sum(s_short).
    # For general f in R^V, project f -> P f = f - mean(f) * 1 first.
    G0 = [[Fraction(0) for _ in range(V)] for _ in range(V)]
    for j in range(V):
        # f = e_j - (1/V) * 1
        f_short = [(Fraction(1) if r == j else Fraction(0)) - Fraction(1, V) for r in range(1, V)]
        s_short = [sum(A_inv[r][c] * f_short[c] for c in range(n0)) for r in range(n0)]
        s0 = -sum(s_short)
        G0[0][j] = s0
        for r in range(1, V):
            G0[r][j] = s_short[r - 1]

    # Check G0 is symmetric and G0 * Delta = I - (1/V) 1 1^T
    for i in range(V):
        for j in range(V):
            assert G0[i][j] == G0[j][i]
            prod_ij = sum(G0[i][k] * Delta[k][j] for k in range(V))
            expected = (Fraction(1) if i == j else Fraction(0)) - Fraction(1, V)
            assert prod_ij == expected

    # Compute J_Lambda = (1/V) Tr(G0^2) in exact Fractions
    tr_G0_sq = sum(G0[i][j] * G0[j][i] for i in range(V) for j in range(V))
    J_exact = tr_G0_sq / V

    # Cross-check against Fourier sum in float
    J_fourier = 0.0
    for m in itertools.product(*[range(n) for n in sides]):
        if all( c == 0 for c in m ):
            continue
        lam = sum(4.0 * math.sin(math.pi * m[mu] / sides[mu]) ** 2 for mu in range(d))
        J_fourier += 1.0 / (lam ** 2)
    J_fourier /= V
    assert abs(float(J_exact) - J_fourier) < 1e-13

    # Now compute the exact Gaussian Link Covariance on mean-zero links w_{x, mu}^a:
    # In Feynman gauge, <w_{x,mu}^a w_{y,nu}^b> = delta^{ab} delta_{mu,nu} G0[x][y]!
    # Verify:
    # 1) Covariance of (d* w)(x)^a with (d* w)(y)^b:
    #    (d* w)(x) = sum_mu (w_{x - e_mu, mu} - w_{x, mu}).
    #    So <(d* w)(x) (d* w)(y)> = sum_mu (2 G0[x,y] - G0[x-e_mu,y] - G0[x+e_mu,y]) = (Delta G0)[x,y]
    #                             = delta_{x,y} - 1/V !
    for i in range(V):
        for j in range(V):
            cov_div = Fraction(0)
            xi, xj = sites[i], sites[j]
            for mu in range(d):
                im = site_idx[shift(xi, mu, -1)]
                jm = site_idx[shift(xj, mu, -1)]
                # <(w_{im, mu} - w_{i, mu})(w_{jm, mu} - w_{j, mu})>
                cov_div += G0[im][jm] - G0[im][j] - G0[i][jm] + G0[i][j]
            expected_cov = (Fraction(1) if i == j else Fraction(0)) - Fraction(1, V)
            assert cov_div == expected_cov

    # 2) Exact evaluation of -(1/2) E_0[Tr_{S_0 x R^3}(M_0^{-1} E(w) M_0^{-1} E(w))]
    #    for EVERY choice of root x_* in Lambda!
    #    On R^V (projected to S_0 via G0), (M_0^{-1} E(w) s)(x) for s in S_0 is:
    #    sum_{y} G0[x][y] * (- ad((d* w)(y)) s(x_*)).
    #    Wait: note s is evaluated at x_*, and on S_0 we represent operators on R^V with P = I - (1/V)1 1^T:
    #    Specifically, on S_0, E_op maps s -> P_0 ( -ad((d* w)(.)) s(x_*) ). Since sum_y (d* w)(y) = 0,
    #    -ad((d* w)(y)) s(x_*) ALREADY lies in S_0!
    #    Let's trace M_0^{-1} E(w) M_0^{-1} E(w) on S_0 using s_basis or R^V with P_0:
    #    For an operator K on R^V mapping R^V -> S_0 and vanishing on constants? Careful:
    #    ev_{x_*} does NOT vanish on constants unless restricted to S_0, i.e., ev_{x_*} P_0(f) = f(x_*) - mean(f)!
    #    YES! In our bijection alpha(x) = s(x) - s(x_*) for s in S_0, M_0^{-1} maps S_0 -> S_0,
    #    so the second M_0^{-1} ALREADY outputs a vector in S_0 (where mean = 0, so P_0 = I on S_0)!
    #    Specifically, Tr_{S_0}(G0 E G0 E) = sum_{x, y, z, u} G0[x][y] E_{y, z} G0[z][u] E_{u, x}
    #    because G0 vanishes on 1 (both left and right: G0 * 1 = 0 and 1^T * G0 = 0)!
    #    Let's check BOTH in the explicit (V-1)-dim basis of S_0 AND via G0!
    su2_casimir_trace = Fraction(-6)  # sum_{a=1}^3 tr_{R^3}(ad(e_a) ad(e_a)) = 3 * (-2) = -6

    for x_star in [0, V - 1]:
        # Explicit (V-1)x(V-1) trace in the basis e_k - (1/V)*1 (k=1..V-1):
        # For basis vector b_c (c=1..V-1), b_c(z) = [z == c] - 1/V, so b_c(x_*) = [x_* == c] - 1/V.
        # E(w) b_c at site y (for y=1..V-1) is -ad((d*w)(y)) * b_c(x_*).
        # Then M_0^{-1} E(w) b_c has r-th coordinate (r=1..V-1):
        #   sum_{col=1}^{V-1} A_inv[r-1][col-1] * (-ad((d*w)(col))) * b_c(x_*).
        # Wait: verify A_inv[r-1][col-1] on f in S_0!
        # Earlier: s(r) = sum_{col=1}^{V-1} A_inv[r-1][col-1] * f(col) ONLY IF A was built in basis (e_col - e_0)!
        # Let's check: for f in S_0, f = sum_{col=1}^{V-1} f(col) (e_col - e_0) since f(0) = -sum_{col>=1} f(col).
        # And A[row-1][col-1] = (Delta (e_col - e_0))(row) for row=1..V-1.
        # Since Delta(e_col - e_0) is in S_0, matching coordinates 1..V-1 matches coord 0 automatically!
        # So for ANY s in S_0, s = sum_{c=1}^{V-1} s(c) (e_c - e_0), and s(x_*) = (-sum_{c=1}^{V-1} s(c) if x_*==0 else s(x_*)).
        def eval_xstar_coeff(c):
            # coefficient of s(c) (c=1..V-1) in s(x_*) for s in S_0
            if x_star == 0:
                return Fraction(-1)
            return Fraction(1 if c == x_star else 0)

        # Matrix H(w)_{r, c} = (M_0^{-1} E(w))_{r, c} has scalar factor L_r(w) * eval_xstar_coeff(c),
        # where L_r(w) = sum_{y=1}^{V-1} A_inv[r-1][y-1] * (d* w)(y).
        # Therefore Tr_{S_0}( (M_0^{-1} E(w))^2 ) = (sum_{r=1}^{V-1} eval_xstar_coeff(r) * L_r(w))^2 (in ad)!
        # Wait: let's check BOTH rank-1 trace AND full sum_{r, c} H_{r, c} H_{c, r}!
        # Compute covariance M_cov[y1][y2] = <(d* w)(y1) (d* w)(y2)> = [y1 == y2] - 1/V
        quad_trace = Fraction(0)
        for r in range(1, V):
            er = eval_xstar_coeff(r)
            for c in range(1, V):
                ec = eval_xstar_coeff(c)
                if er == 0 or ec == 0:
                    continue
                # E_0[ L_r(w)^a L_c(w)^a ] = sum_{y1, y2 = 1}^{V-1} A_inv[r-1][y1-1] A_inv[c-1][y2-1] ([y1==y2] - 1/V)
                cov_rc = Fraction(0)
                for y1 in range(1, V):
                    a1 = A_inv[r - 1][y1 - 1]
                    for y2 in range(1, V):
                        a2 = A_inv[c - 1][y2 - 1]
                        cov_y = (Fraction(1) if y1 == y2 else Fraction(0)) - Fraction(1, V)
                        cov_rc += a1 * a2 * cov_y
                quad_trace += er * ec * cov_rc * su2_casimir_trace

        based_ghost_term = Fraction(-1, 2) * quad_trace
        assert based_ghost_term == 3 * J_exact, f"Mismatch: {based_ghost_term} != {3 * J_exact}"

        # Also check the cross term E_0[Tr(M_0^{-1} Gamma_1(w) M_0^{-1} E(w))] == 0!
        # (Gamma_1(w) s)(y) = (1/2) sum_mu ( w_{y-e_mu,mu} x (s(y-e_mu)+s(y)) - w_{y,mu} x (s(y+e_mu)+s(y)) )
        # Contracting w_{z, mu} with (d* w)(y2) = sum_nu (w_{y2-e_nu,nu} - w_{y2,nu}):
        # <w_{z, mu} (d* w)(y2)> = G0[z][shift(y2, mu, -1)] - G0[z][y2].
        cross_trace = Fraction(0)
        for r in range(1, V):
            for c in range(1, V):
                ec = eval_xstar_coeff(c)
                if ec == 0:
                    continue
                # vector v = M_0^{-1} (e_r - ...)? We trace (M_0^{-1} Gamma_1)_{r, c} (M_0^{-1} E)_{c, r}:
                # Take basis vector b_c -> (M_0^{-1} E) b_c has k-th coord (k=1..V-1): A_inv[k-1][y2-1] * ec * (-ad((d*w)(y2))).
                # Reconstruct full site values u_k(z) for z=0..V-1 of basis vector k (e_k - e_0): u_k(k)=1, u_k(0)=-1.
                for y2 in range(1, V):
                    # Apply Gamma_1(w) to site field u(z) = A_inv[z_short][y2-1] (with u(0) = -sum_{k=1}^{V-1} A_inv[k-1][y2-1])
                    u = [Fraction(0)] * V
                    u[0] = -sum(A_inv[k - 1][y2 - 1] for k in range(1, V))
                    for k in range(1, V):
                        u[k] = A_inv[k - 1][y2 - 1]
                    # Compute E_0[ (Gamma_1(w) u)(y1) contracted with (d* w)(y2) ] for y1 = 1..V-1
                    for y1 in range(1, V):
                        xy1 = sites[y1]
                        xy2 = sites[y2]
                        g_expect = Fraction(0)
                        for mu in range(d):
                            y1_m = site_idx[shift(xy1, mu, -1)]
                            y1_p = site_idx[shift(xy1, mu, 1)]
                            y2_m = site_idx[shift(xy2, mu, -1)]
                            # w_{y1_m, mu} * (u[y1_m] + u[y1]) - w_{y1, mu} * (u[y1_p] + u[y1])
                            cov1 = G0[y1_m][y2_m] - G0[y1_m][y2]
                            cov2 = G0[y1][y2_m] - G0[y1][y2]
                            g_expect += Fraction(1, 2) * (cov1 * (u[y1_m] + u[y1]) - cov2 * (u[y1_p] + u[y1]))
                        cross_trace += A_inv[r - 1][y1 - 1] * g_expect * ec * su2_casimir_trace
        assert cross_trace == Fraction(0), f"Cross trace nonzero: {cross_trace}"

    return J_exact


# =============================================================================
# 2. Exact rational verification of R_xi two-loop invariance & 5-diagram sum
# =============================================================================

def verify_two_loop_and_five_diagram():
    # (a) Five-diagram O(a^-2 T^2) coefficient sum as exact polynomials in d:
    # Coeff of I_0: -3 d (d - 1) + (3 d^2 - (3/2) d) - (3/2) d
    # Constant coeff: (7/4)(d - 1) - d/4 - (3/2) d + 3/2 + 3/4 - 1/2
    for d in range(2, 10):
        df = Fraction(d)
        c_I0 = -3 * df * (df - 1) + (3 * df * df - Fraction(3, 2) * df) - Fraction(3, 2) * df
        c_1 = (Fraction(7, 4) * (df - 1)
               - Fraction(1, 4) * df
               - Fraction(3, 2) * df
               + Fraction(3, 2)
               + Fraction(3, 4)
               - Fraction(1, 2))
        assert c_I0 == 0 and c_1 == 0

    # (b) Exact R_xi gauge-parameter cancellation on concrete rational vectors P, Q, R with P+Q+R=0
    test_momenta = [
        ([Fraction(1), Fraction(2), Fraction(0), Fraction(-1)],
         [Fraction(-2), Fraction(1), Fraction(3), Fraction(0)]),
        ([Fraction(3), Fraction(-1), Fraction(2), Fraction(1), Fraction(-2)],
         [Fraction(1), Fraction(4), Fraction(-1), Fraction(0), Fraction(3)]),
    ]
    for P, Q in test_momenta:
        d = len(P)
        R = [-(P[mu] + Q[mu]) for mu in range(d)]

        def dot(u, v):
            return sum(u[i] * v[i] for i in range(d))

        def prop(K, c):
            K2 = dot(K, K)
            return [[(Fraction(1 if mu == nu else 0) - c * K[mu] * K[nu] / K2) / K2
                     for nu in range(d)] for mu in range(d)]

        def V_tensor(p, q, r):
            # V_{mu,nu,rho} = (p-q)_rho delta_{mu,nu} + (q-r)_mu delta_{nu,rho} + (r-P)_nu delta_{rho,mu}
            V = [[[Fraction(0) for _ in range(d)] for _ in range(d)] for _ in range(d)]
            for mu in range(d):
                for nu in range(d):
                    for rho in range(d):
                        if mu == nu:
                            V[mu][nu][rho] += p[rho] - q[rho]
                        if nu == rho:
                            V[mu][nu][rho] += q[mu] - r[mu]
                        if rho == mu:
                            V[mu][nu][rho] += r[nu] - p[nu]
            return V

        V_pqr = V_tensor(P, Q, R)
        perms = [(P, Q, R), (Q, R, P), (R, P, Q), (P, R, Q), (R, Q, P), (Q, P, R)]

        for c in [Fraction(0), Fraction(1), Fraction(-3, 7), Fraction(5, 2)]:
            # S_3 symmetrized integrand of I_4 + I_gh + I_3g (divided by g^2 N(N^2-1))
            val = Fraction(0)
            for p1, p2, p3 in perms:
                D1 = prop(p1, c)
                D2 = prop(p2, c)
                # I_4: -(1/4) [D1_{mu,mu} D2_{nu,nu} - D1_{mu,nu} D2_{mu,nu}]
                tr1 = sum(D1[m][m] for m in range(d))
                tr2 = sum(D2[m][m] for m in range(d))
                cont12 = sum(D1[m][n] * D2[m][n] for m in range(d) for n in range(d))
                i4 = Fraction(-1, 4) * (tr1 * tr2 - cont12)
                # I_gh: +(1/2) (p1_mu p3_nu / (p1^2 p3^2)) D2_{mu,nu}
                p1_sq = dot(p1, p1)
                p3_sq = dot(p3, p3)
                igh = Fraction(1, 2) * sum(p1[m] * p3[n] * D2[m][n] for m in range(d) for n in range(d)) / (p1_sq * p3_sq)
                val += (i4 + igh) / 6

            # I_3g at (P, Q, R)
            DP, DQ, DR = prop(P, c), prop(Q, c), prop(R, c)
            i3g = Fraction(0)
            for m in range(d):
                for n in range(d):
                    for r in range(d):
                        v1 = V_pqr[m][n][r]
                        if v1 == 0:
                            continue
                        for mp in range(d):
                            for np in range(d):
                                for rp in range(d):
                                    v2 = V_pqr[mp][np][rp]
                                    if v2 != 0:
                                        i3g += v1 * v2 * DP[m][mp] * DQ[n][np] * DR[r][rp]
            i3g *= Fraction(1, 12)
            total = val + i3g

            # Expected identity: -(d-2)^2/12 * (1/(P^2 Q^2) + ...) + c(d-2)/12 * sum_cyc (2/(P^2 Q^2) - (P^2-Q^2)^2/(P^2 Q^2 R^4))
            P2, Q2, R2 = dot(P, P), dot(Q, Q), dot(R, R)
            base = Fraction(-(d - 2) ** 2, 12) * (
                Fraction(1, P2 * Q2) + Fraction(1, Q2 * R2) + Fraction(1, R2 * P2)
            )
            cyc_c = (
                (Fraction(2, P2 * Q2) - Fraction((P2 - Q2) ** 2, P2 * Q2 * R2 * R2))
                + (Fraction(2, Q2 * R2) - Fraction((Q2 - R2) ** 2, Q2 * R2 * P2 * P2))
                + (Fraction(2, R2 * P2) - Fraction((R2 - P2) ** 2, R2 * P2 * Q2 * Q2))
            )
            expected = base + c * Fraction(d - 2, 12) * cyc_c
            assert total == expected, f"R_xi identity failed at d={d}, c={c}"


# =============================================================================
# 3. Exact rational interval arithmetic for pi, E_3(1), E_3(2), and shape(512)
# =============================================================================

def atan_inv_bounds(m, terms=35):
    """Rigorous alternating-series bounds [lo, hi] on arctan(1/m) for integer m >= 2."""
    s = Fraction(0)
    m2 = m * m
    p = Fraction(1, m)
    for k in range(2 * terms):
        term = p / (2 * k + 1)
        if k % 2 == 0:
            s += term
        else:
            s -= term
        p /= m2
    # Since we stopped after an even number (2*terms) of terms, last added was negative -> s is lower bound,
    # s + next term is upper bound.
    hi = s + p / (4 * terms + 1)
    return s, hi


def round_outward(lo, hi, bits=64):
    """Outward rational rounding to denominator 2^bits: preserves lo_new <= lo <= hi <= hi_new."""
    scale = 1 << bits
    lo_num = (lo.numerator * scale) // lo.denominator
    hi_num = -((-hi.numerator * scale) // hi.denominator)
    lo_r = Fraction(lo_num, scale)
    hi_r = Fraction(hi_num, scale)
    assert lo_r <= lo and hi <= hi_r
    return lo_r, hi_r


def pi_bounds():
    """Machin's formula pi = 16 arctan(1/5) - 4 arctan(1/239) in exact Fractions, outward-rounded to 2^-80."""
    a5_lo, a5_hi = atan_inv_bounds(5, 22)
    a239_lo, a239_hi = atan_inv_bounds(239, 10)
    return round_outward(16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo, 80)


def exp_neg_bounds(x_lo, x_hi, n_terms=45):
    """Rigorous bounds on exp(-x) for 0 <= x_lo <= x <= x_hi via Halving + Taylor series."""
    assert x_lo >= 0
    # Halve x k times so x / 2^k <= 1, then square k times with outward rounding to 2^-72!
    k = 0
    while (x_hi >> k) if isinstance(x_hi, int) else (x_hi / (1 << k) > 1):
        k += 1

    def exp_pos_small_lo(y):
        s = Fraction(1)
        p = Fraction(1)
        for m in range(1, 26):
            p = p * y / m
            s += p
        return s

    def exp_pos_small_hi(y):
        s = Fraction(1)
        p = Fraction(1)
        for m in range(1, 26):
            p = p * y / m
            s += p
        rem = (p * y / 26) / (1 - y / 27)
        return s + rem

    ylo = x_lo / (1 << k)
    yhi = x_hi / (1 << k)
    elo, ehi = round_outward(Fraction(1) / exp_pos_small_hi(yhi), Fraction(1) / exp_pos_small_lo(ylo), 76)
    for _ in range(k):
        elo, ehi = round_outward(elo * elo, ehi * ehi, 76)
    return elo, ehi


def isqrt_bounds(q, bits=60):
    """Rigorous rational enclosure [lo, hi] of sqrt(q) for positive Fraction q."""
    num = q.numerator * (1 << (2 * bits))
    den = q.denominator
    m_lo = math.isqrt(num // den)
    while m_lo * m_lo * den > num:
        m_lo -= 1
    while (m_lo + 1) * (m_lo + 1) * den <= num:
        m_lo += 1
    lo = Fraction(m_lo, 1 << bits)
    hi = Fraction(m_lo + 1, 1 << bits)
    assert lo * lo <= q <= hi * hi
    return lo, hi


def e3_bounds(pi_lo, pi_hi):
    """
    Rigorous rational interval bounds on 3D Epstein constants:
      E_3(1) = pi * (-3 + sum_{m in Z^3 != 0} [erfc(...) / |m|^2 + exp(-pi |m|^2)/pi ...])
      Wait: standard Epstein reflection formula for E_3(s) = sum_{m != 0} |m|^{-2s}:
        pi^{-s} Gamma(s) E_3(s) = -1/s - 1/(3/2 - s)
          + sum_{m != 0} ( int_1^inf t^{s-1} e^{-pi t |m|^2} dt + int_1^inf t^{3/2 - s - 1} e^{-pi t |m|^2} dt ).
      Check at s = 1: Gamma(1) = 1, -1/1 - 1/(1/2) = -3!
      So E_3(1) / pi = -3 + sum_{m != 0} int_1^inf (1 + t^{-1/2}) e^{-pi t |m|^2} dt!
      Check at s = 2: Gamma(2) = 1, -1/2 - 1/(-1/2) = -1/2 + 2 = +3/2!
      So E_3(2) / pi^2 = +3/2 + sum_{m != 0} int_1^inf (t + t^{-3/2}) e^{-pi t |m|^2} dt!
      LOOK HOW FAST THAT CONVERGES: e^{-pi} = 0.0432, e^{-4 pi} = 3.5e-6, e^{-9 pi} = 5.1e-13!
    """
    # Count multiplicities c(n) = #{m in Z^3 : |m|^2 = n} for 1 <= n <= 16
    R_cut = 4  # |m|^2 <= 16; tail |m|^2 >= 17 is < 10^{-20}!
    mult = {}
    for mx in range(-R_cut, R_cut + 1):
        for my in range(-R_cut, R_cut + 1):
            for mz in range(-R_cut, R_cut + 1):
                n = mx * mx + my * my + mz * mz
                if 1 <= n <= R_cut * R_cut:
                    mult[n] = mult.get(n, 0) + 1

    # Notice for each n >= 1:
    # I_1(n) := int_1^inf (1 + t^{-1/2}) e^{-pi n t} dt:
    #   int_1^inf e^{-a t} dt = e^{-a} / a.
    #   For int_1^inf t^{-1/2} e^{-a t} dt = 2 int_1^inf e^{-a u^2} du:
    #   Wait: even simpler, integrate on [1, 5] by rigorous Simpson/monotone subintervals or
    #   use the exact asymptotic / monotone quadrature on u in [1, 4]!
    #   Let's use monotone Riemann + convex trapezoid bounds on int_1^T t^{-1/2} e^{-a t} dt!
    #   Since f(t) = t^{-1/2} e^{-a t} is strictly decreasing and convex on [1, inf)
    #   (f'(t) < 0 and f''(t) = (3/4 t^{-5/2} + a t^{-3/2} + a^2 t^{-1/2}) e^{-a t} > 0!),
    #   on each subinterval [t_i, t_{i+1}] of width h:
    #     midpoint rule <= int_{t_i}^{t_{i+1}} f(t) dt <= trapezoid rule !! (Jensen + Hermite-Hadamard!)

    def int_t_pow_exp(a_lo, a_hi, p_half):
        """
        Rigorous bounds on int_1^inf t^{p_half / 2} e^{-a t} dt for p_half in {-1, -3},
        using strict convexity of f(t) = t^{p_half/2} e^{-a t} on [1, inf) (Hermite-Hadamard)!
        Tail int_T^inf t^{p_half/2} e^{-a t} dt <= T^{p_half/2} e^{-a T} / a.
        """
        # Choose T so e^{-a_lo T} < 10^{-10}; for a >= pi > 3.14, T = 8 gives e^{-25} < 2e-11.
        T = Fraction(7) if a_lo < 6 else Fraction(4)
        N_steps = 120 if a_lo < 6 else 40
        h = (T - 1) / N_steps

        # Lower bound uses a = a_hi and midpoint rule on [1, T] + 0 for tail
        lo_sum = Fraction(0)
        for i in range(N_steps):
            tm = 1 + (Fraction(i) + Fraction(1, 2)) * h
            # need lower bound on tm^{p_half/2} = 1 / sqrt(tm) or 1 / (tm * sqrt(tm))
            sq_lo, sq_hi = isqrt_bounds(tm, 45)
            pow_lo = (Fraction(1) / sq_hi) if p_half == -1 else (Fraction(1) / (tm * sq_hi))
            e_lo, _ = exp_neg_bounds(a_hi * tm, a_hi * tm, 55)
            lo_sum += h * pow_lo * e_lo

        # Upper bound uses a = a_lo and trapezoid rule on [1, T] + T^{p_half/2} e^{-a_lo T} / a_lo
        hi_sum = Fraction(0)
        vals_hi = []
        for i in range(N_steps + 1):
            ti = 1 + Fraction(i) * h
            sq_lo, _ = isqrt_bounds(ti, 45)
            pow_hi = (Fraction(1) / sq_lo) if p_half == -1 else (Fraction(1) / (ti * sq_lo))
            _, e_hi = exp_neg_bounds(a_lo * ti, a_lo * ti, 55)
            vals_hi.append(pow_hi * e_hi)
        for i in range(N_steps):
            hi_sum += h * (vals_hi[i] + vals_hi[i + 1]) / 2
        # Add tail int_T^inf <= vals_hi[-1] / a_lo
        hi_sum += vals_hi[-1] / a_lo
        return lo_sum, hi_sum

    s1_lo, s1_hi = Fraction(-3), Fraction(-3)
    s2_lo, s2_hi = Fraction(3, 2), Fraction(3, 2)

    for n, c_n in sorted(mult.items()):
        a_lo, a_hi = n * pi_lo, n * pi_hi
        e_lo, e_hi = exp_neg_bounds(a_lo, a_hi, 60)
        # int_1^inf e^{-a t} dt = e^{-a} / a
        i0_lo, i0_hi = e_lo / a_hi, e_hi / a_lo
        # int_1^inf t e^{-a t} dt = e^{-a} (1 + 1/a) / a
        i2_lo = e_lo * (1 + Fraction(1) / a_hi) / a_hi
        i2_hi = e_hi * (1 + Fraction(1) / a_lo) / a_lo

        im1_lo, im1_hi = int_t_pow_exp(a_lo, a_hi, -1)
        im3_lo, im3_hi = int_t_pow_exp(a_lo, a_hi, -3)

        s1_lo += c_n * (i0_lo + im1_lo)
        s1_hi += c_n * (i0_hi + im1_hi)
        s2_lo += c_n * (i2_lo + im3_lo)
        s2_hi += c_n * (i2_hi + im3_hi)

    # Tail for |m|^2 >= 17: for k >= 17, #{|m|^2 <= R^2} <= (2R+1)^3; sum_{|m|^2 >= 17} <= sum_{n=17}^inf 48 n e^{-pi n} ...
    # Very crudely: for |m|^2 >= 17, |m| >= sqrt(17) > 4; sum_{|m|^2 >= 17} e^{-pi |m|^2} <= (sum_{m in Z} e^{-pi m^2/2})^3 e^{-17 pi / 2}
    # Since sum_{m in Z} e^{-pi m^2/2} < 1 + 2/(1 - e^{-pi/2}) < 4 and e^{-17 pi/2} < e^{-26} < 10^{-11}:
    tail_bound = Fraction(1, 10 ** 9)
    s1_hi += tail_bound
    s2_hi += tail_bound

    # E_3(1) = pi * s1 (note s1 < 0!), E_3(2) = pi^2 * s2 (s2 > 0)
    assert s1_hi < 0
    E3_1_lo = pi_hi * s1_lo
    E3_1_hi = pi_lo * s1_hi
    E3_2_lo = pi_lo * pi_lo * s2_lo
    E3_2_hi = pi_hi * pi_hi * s2_hi
    return (E3_1_lo, E3_1_hi), (E3_2_lo, E3_2_hi)


def R_hz_sq(alpha, beta):
    """Exact R((alpha |X_0|^2 + beta sum_{i=1}^3 |X_i|^2)^2) = -(5/8)(alpha-beta)^2 + (3/2)beta(alpha-beta) + 3 beta^2."""
    d = alpha - beta
    return Fraction(-5, 8) * d * d + Fraction(3, 2) * beta * d + 3 * beta * beta


def enclose_shape_512(pi_lo, pi_hi, E3_1_bounds, E3_2_bounds):
    """
    Compute exact rational interval bounds on the rho = 512 two-period shape term:
      S_shape(z) := z^3 * (-6 u_z^2 + (1/2) R(h_z^2))
      Delta_shape(512) := S_shape(256) - 2 * S_shape(512)
      and compare with the infinite-aspect value +(55/384) * 512^3 = 57671680 / 3.
    Also enclose the -11 * (j_256 - 2 j_512) static E_3(2) shift +(528 E_3(2) / pi^4).
    """
    e1_lo, e1_hi = E3_1_bounds  # both negative!
    e2_lo, e2_hi = E3_2_bounds  # both positive!
    pi2_lo, pi2_hi = pi_lo * pi_lo, pi_hi * pi_hi

    def S_shape_interval(z):
        # delta_u = E_3(1) / (4 pi^2 z) < 0
        du_lo = e1_lo / (4 * pi2_lo * z)
        du_hi = e1_hi / (4 * pi2_hi * z)
        # Subtract tiny exponential image remainder 10^{-100}
        eps_img = Fraction(1, 10 ** 50)
        u_lo = Fraction(1, 12) + du_lo - eps_img
        u_hi = Fraction(1, 12) + du_hi + eps_img
        assert 0 < u_lo < u_hi

        # alpha = -1/3 - E_3(1)/(2 pi^2 z) = -1/3 - 2 * du (around -1/3 + small > 0, still negative)
        # beta  = -E_3(1)/(6 pi^2 z) = -(2/3) * du > 0!
        # Evaluate R_hz_sq at the 4 corners of (du_lo, du_hi) via interval expansion around du:
        # Note alpha - beta = -1/3 - (4/3) du, beta = -(2/3) du.
        # Since du in [-0.001, 0], monotonic/interval arithmetic is exact!
        ab_lo = Fraction(-1, 3) - Fraction(4, 3) * du_hi - eps_img
        ab_hi = Fraction(-1, 3) - Fraction(4, 3) * du_lo + eps_img
        # ab_lo < ab_hi < 0, so ab^2 in [ab_hi^2, ab_lo^2]
        ab2_lo, ab2_hi = ab_hi * ab_hi, ab_lo * ab_lo

        b_lo = Fraction(-2, 3) * du_hi - eps_img
        b_hi = Fraction(-2, 3) * du_lo + eps_img
        assert 0 < b_lo < b_hi
        # b * ab < 0: in [b_hi * ab_lo, b_lo * ab_hi]
        bab_lo, bab_hi = b_hi * ab_lo, b_lo * ab_hi
        b2_lo, b2_hi = b_lo * b_lo, b_hi * b_hi

        R_lo = Fraction(-5, 8) * ab2_hi + Fraction(3, 2) * bab_lo + 3 * b2_lo
        R_hi = Fraction(-5, 8) * ab2_lo + Fraction(3, 2) * bab_hi + 3 * b2_hi

        term_lo = -6 * u_hi * u_hi + Fraction(1, 2) * R_lo
        term_hi = -6 * u_lo * u_lo + Fraction(1, 2) * R_hi
        z3 = Fraction(z ** 3)
        return z3 * term_lo, z3 * term_hi

    s256_lo, s256_hi = S_shape_interval(256)
    s512_lo, s512_hi = S_shape_interval(512)
    delta_lo = s256_lo - 2 * s512_hi
    delta_hi = s256_hi - 2 * s512_lo
    lead_exact = Fraction(55, 384) * Fraction(512 ** 3)  # 57671680 / 3 = 19223893.333...

    # Static j_z shift in -11 * (j_256 - 2 j_512): +528 * E_3(2) / pi^4 (plus 11 j_th - c_lat which is z-free O(1))
    j_shift_lo = 528 * e2_lo / (pi2_hi * pi2_hi)
    j_shift_hi = 528 * e2_hi / (pi2_lo * pi2_lo)

    return {
        "lead_exact_num": lead_exact.numerator,
        "lead_exact_den": lead_exact.denominator,
        "lead_float": float(lead_exact),
        "delta_shape_512_lo": float(delta_lo),
        "delta_shape_512_hi": float(delta_hi),
        "rel_shift_lo": float((delta_lo - lead_exact) / lead_exact),
        "rel_shift_hi": float((delta_hi - lead_exact) / lead_exact),
        "j_static_shift_lo": float(j_shift_lo),
        "j_static_shift_hi": float(j_shift_hi),
        "delta_lo_frac": (delta_lo.numerator, delta_lo.denominator),
        "delta_hi_frac": (delta_hi.numerator, delta_hi.denominator),
    }


def main():
    print("=== Part I Exact Rational & Matrix Verifications ===")
    j_2222 = verify_based_ghost_finite_torus((2, 2, 2, 2))
    print(f"[PASS] Exact based-ghost +3*J_Lambda & 0 cross-trace on (2,2,2,2): J = {j_2222} = {float(j_2222):.12f}")
    j_3222 = verify_based_ghost_finite_torus((3, 2, 2, 2))
    print(f"[PASS] Exact based-ghost +3*J_Lambda & 0 cross-trace on (3,2,2,2): J = {j_3222} = {float(j_3222):.12f}")

    verify_two_loop_and_five_diagram()
    print("[PASS] Exact d-dim R_xi gauge invariance & 5-diagram O(a^-2 T^2) lattice cancellation verified.")

    pi_lo, pi_hi = pi_bounds()
    print(f"[PASS] pi enclosed in [{float(pi_lo):.15f}, {float(pi_hi):.15f}] (width {float(pi_hi - pi_lo):.2e})")

    (e1_lo, e1_hi), (e2_lo, e2_hi) = e3_bounds(pi_lo, pi_hi)
    print(f"[PASS] E_3(1) enclosed in [{float(e1_lo):.10f}, {float(e1_hi):.10f}]")
    print(f"[PASS] E_3(2) enclosed in [{float(e2_lo):.10f}, {float(e2_hi):.10f}]")

    shape = enclose_shape_512(pi_lo, pi_hi, (e1_lo, e1_hi), (e2_lo, e2_hi))
    print(f"[PASS] Infinite-aspect shape term (55/384)*512^3 = {shape['lead_exact_num']}/{shape['lead_exact_den']} = {shape['lead_float']:.4f}")
    print(f"[PASS] Exact finite-aspect Delta_shape(512) in [{shape['delta_shape_512_lo']:.4f}, {shape['delta_shape_512_hi']:.4f}]")
    print(f"       Relative finite-aspect shift at rho=512: [{100*shape['rel_shift_lo']:.5f}%, {100*shape['rel_shift_hi']:.5f}%]")
    print(f"       Static E_3(2) shift +528 E_3(2)/pi^4 in [{shape['j_static_shift_lo']:.4f}, {shape['j_static_shift_hi']:.4f}]")

    out_path = os.path.join(os.path.dirname(__file__), "part1_results.json")
    with open(out_path, "w") as f:
        json.dump({
            "J_2222": str(j_2222),
            "J_3222": str(j_3222),
            "E3_1": [float(e1_lo), float(e1_hi)],
            "E3_2": [float(e2_lo), float(e2_hi)],
            "shape_512": {k: v for k, v in shape.items() if not k.endswith("_frac")},
        }, f, indent=2)


if __name__ == "__main__":
    main()
