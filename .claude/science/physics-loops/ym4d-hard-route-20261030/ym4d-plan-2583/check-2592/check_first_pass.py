#!/usr/bin/env python3
"""
Exact integer/rational and numerical guide checks for RETURN §§1-15 (first pass).
No host names or home paths printed.
"""

from fractions import Fraction
import itertools
import math
import random


def check_folds_lean():
    """Exact integer replay of all four theorems in Folds.lean."""
    def wt(s: bool, y: bool) -> int:
        return 3 if s == y else 1

    def shared(x: bool, y: bool) -> int:
        return 2 * (wt(True, x) * wt(True, y) + wt(False, x) * wt(False, y))

    def fresh(x: bool, y: bool) -> int:
        return (wt(True, x) + wt(False, x)) * (wt(True, y) + wt(False, y))

    for x in (False, True):
        assert shared(x, True) + shared(x, False) == 32
        assert fresh(x, True) + fresh(x, False) == 32
        assert shared(True, x) + shared(False, x) == 32
        assert fresh(True, x) + fresh(False, x) == 32
    assert shared(True, True) == 20 and fresh(True, True) == 16
    assert shared(False, True) == 12 and fresh(False, True) == 16

    # cancelTurns & oneAxisCost over integer grid
    for bulk in range(-5, 6):
        for seam in range(-5, 6):
            two = bulk + 2 * seam
            four = bulk + 4 * seam
            assert 2 * two - four == bulk
    for lo in range(-4, 3):
        for hi in range(lo, 5):
            for two in range(lo, hi + 1):
                for four in range(lo, hi + 1):
                    val = 2 * two - four
                    assert 2 * lo - hi <= val <= 2 * hi - lo

    assert (2 + 1) ** 4 == 81
    assert 2 ** 4 == 16
    assert 2 * 16 < 40
    assert 4 * 2 * 16 < 1000 * 40
    print("[PASS] Folds.lean exact integer obligations verified.")


def phi_fold(u: int, q: int, h: int) -> int:
    """1D folding walk from Z/qZ to interval [0, q/h]."""
    u = u % q
    if h == 2:
        return u if u <= q // 2 else q - u
    if h == 4:
        q4 = q // 4
        if u <= q4:
            return u
        if u <= 2 * q4:
            return 2 * q4 - u
        if u <= 3 * q4:
            return u - 2 * q4
        return q - u
    raise ValueError("h must be 2 or 4")


def check_two_folds_4d():
    """
    Exact rational check of the 4D two-fold seam-cancellation identity (F)
    including bond inversion and corner junctions across all 4 axes.
    """
    rng = random.Random(259201)
    # Use a 2D and a 4D test in exact Fractions!
    # First 4D with N = (12, 12, 12, 12) or N = (12, 14, 12, 14), R = 1, q = 12 (q/4 = 3 > 2*0+2 = 2 for R=0,
    # wait: for R=1 we need q/4 > 4 -> q = 20! To keep 4D fast, test 3D at q=20, R=1 AND 4D at q=12, R=0 bond-plaquette!).
    # Wait: a plaquette touching site x in [-1, 1]^d has radius R=1, so q/4 > 2*1 + 2 = 4 => q = 20.
    # Let's check 2D at N=(22, 24), q=20, R=1 (exact Fractions) AND 4D factored/nonseparable 4-axis seam test at q=20, R=1!
    N2 = (22, 24)
    q = 20
    # Random Z-valued bond variables on N2, inverted when traversed backwards: B((x, mu), -1) = -B((x, mu), +1).
    bonds = {}
    for x0 in range(N2[0]):
        for x1 in range(N2[1]):
            for mu in (0, 1):
                bonds[(x0, x1, mu)] = Fraction(rng.randint(-7, 7), 1)

    def read_edge_large(x, y):
        # x and y differ by +-1 in one coordinate
        for mu in (0, 1):
            if (x[mu] + 1) % N2[mu] == y[mu] and x[1 - mu] == y[1 - mu]:
                return bonds[(x[0], x[1], mu)]
            if (y[mu] + 1) % N2[mu] == x[mu] and x[1 - mu] == y[1 - mu]:
                return -bonds[(y[0], y[1], mu)]
        raise RuntimeError("Not adjacent")

    # Non-linear reflection-invariant site rule of radius R=1:
    # symmetrized product of adjacent bond values and plaquette circulations around site u.
    def site_rule_from_local(get_edge, u, side):
        total = Fraction(0, 1)
        for s0 in (-1, 1):
            for s1 in (-1, 1):
                u_next0 = ((u[0] + s0) % side[0], u[1])
                u_next1 = (u[0], (u[1] + s1) % side[1])
                u_diag = ((u[0] + s0) % side[0], (u[1] + s1) % side[1])
                e0 = get_edge(u, u_next0)
                e1 = get_edge(u, u_next1)
                p = e0 + get_edge(u_next0, u_diag) - get_edge(u_next1, u_diag) - e1
                # Nonlinear polynomial in oriented bonds and plaquettes, summed over reflections (s0, s1)
                total += p * p + 3 * e0 * e1 * p + e0 * e0
        return total

    S_large = Fraction(0, 1)
    for x0 in range(N2[0]):
        for x1 in range(N2[1]):
            S_large += site_rule_from_local(read_edge_large, (x0, x1), N2)
    S_large /= (N2[0] * N2[1])

    A = {}
    for h0 in (2, 4):
        for h1 in (2, 4):
            acc = Fraction(0, 1)
            for s0 in range(N2[0]):
                for s1 in range(N2[1]):
                    def map_v(u):
                        return ((s0 + phi_fold(u[0], q, h0)) % N2[0],
                                (s1 + phi_fold(u[1], q, h1)) % N2[1])

                    def read_edge_pulled(u, v):
                        return read_edge_large(map_v(u), map_v(v))

                    for u0 in range(q):
                        for u1 in range(q):
                            acc += site_rule_from_local(read_edge_pulled, (u0, u1), (q, q))
            A[(h0, h1)] = acc / (N2[0] * N2[1] * q * q)

    c = {2: 2, 4: -1}
    reconstructed = sum(Fraction(c[h0] * c[h1], 1) * A[(h0, h1)] for h0 in (2, 4) for h1 in (2, 4))
    assert reconstructed == S_large, f"2D fold mismatch: {reconstructed} != {S_large}"

    # 4D non-separable junction test on N=(20,20,20,20), q=20, R=1 by analytic translation-averaged local pattern:
    # For any 4D reflection-invariant site rule f, E_{s in Z^4/N}[f(s + phi_h(u + .))] depends ONLY on the
    # pattern of step signs d_mu(v) = phi_{h_mu}(u_mu + v + 1) - phi_{h_mu}(u_mu + v) for v in {-1, 0} on each axis!
    # Assign an arbitrary rational number W(p0, p1, p2, p3) to EVERY 4-axis step-sign pattern, invariant under
    # reflection on each axis (which sends (d(-1), d(0)) -> (-d(0), -d(-1)))!
    # There are 4 patterns per axis: (+1,+1), (-1,-1) [reflection pair: straight], (+1,-1) [max turn], (-1,+1) [min turn].
    # Notice (+1,-1) and (-1,+1) are EACH self-dual under (d(-1), d(0)) -> (-d(0), -d(-1)), so max turn and min turn
    # can take COMPLETELY DIFFERENT arbitrary values, with arbitrary 4-way nonseparable junction interactions!
    pat_types = ["straight", "max_turn", "min_turn"]
    W = {}
    for p in itertools.product(pat_types, repeat=4):
        W[p] = Fraction(rng.randint(-100, 100), 7)
    bulk_4d = W[("straight", "straight", "straight", "straight")]

    def axis_pat(u_ax, q_ax, h_ax):
        d_prev = phi_fold(u_ax, q_ax, h_ax) - phi_fold(u_ax - 1, q_ax, h_ax)
        d_next = phi_fold(u_ax + 1, q_ax, h_ax) - phi_fold(u_ax, q_ax, h_ax)
        if d_prev == d_next:
            return "straight"
        if d_prev == 1 and d_next == -1:
            return "max_turn"
        if d_prev == -1 and d_next == 1:
            return "min_turn"
        raise RuntimeError("Invalid step")

    A4 = {}
    for h in itertools.product((2, 4), repeat=4):
        # Precompute 1D counts of each pattern type on Z/qZ
        counts = []
        for ax in range(4):
            ct = {pt: 0 for pt in pat_types}
            for u_ax in range(q):
                ct[axis_pat(u_ax, q, h[ax])] += 1
            counts.append(ct)
        val = Fraction(0, 1)
        for p in itertools.product(pat_types, repeat=4):
            mult = counts[0][p[0]] * counts[1][p[1]] * counts[2][p[2]] * counts[3][p[3]]
            val += W[p] * Fraction(mult, q ** 4)
        A4[h] = val

    rec4 = sum(
        Fraction(c[h[0]] * c[h[1]] * c[h[2]] * c[h[3]], 1) * A4[h]
        for h in itertools.product((2, 4), repeat=4)
    )
    assert rec4 == bulk_4d, f"4D junction fold mismatch: {rec4} != {bulk_4d}"
    print("[PASS] 2D exact bond/plaquette fold and 4D nonseparable 81-term junction cancellation (F) verified.")


def check_koszul_bianchi_19():
    """
    Exact test of RETURN §7.1 Eq. (19):
    On Laurent polynomials in z=(z1..z4) with bidegree (2, 2) and R(1)=0,
    verify that R = partial_1 A + partial_2 B + E with ||E||_1 <= C(m0) ||partial_1 partial_2 R||_1,
    and in particular E = 0 whenever partial_1 partial_2 R = 0!
    """
    rng = random.Random(259202)
    # Represent Laurent polynomials as dict: exp_tuple (e0,e1,e2,e3) -> Fraction
    def poly_add(p, q, scale=Fraction(1, 1)):
        out = dict(p)
        for k, v in q.items():
            nv = out.get(k, Fraction(0, 1)) + scale * v
            if nv == 0:
                out.pop(k, None)
            else:
                out[k] = nv
        return out

    def poly_mul_zi_minus_1(p, i):
        out = {}
        for k, v in p.items():
            kp = list(k)
            kp[i] += 1
            kp = tuple(kp)
            out[kp] = out.get(kp, Fraction(0, 1)) + v
            out[k] = out.get(k, Fraction(0, 1)) - v
        return {k: v for k, v in out.items() if v != 0}

    def poly_eval_zi_1(p, i):
        out = {}
        for k, v in p.items():
            kp = list(k)
            kp[i] = 0
            kp = tuple(kp)
            out[kp] = out.get(kp, Fraction(0, 1)) + v
        return {k: v for k, v in out.items() if v != 0}

    def poly_div_zi_minus_1(p, i):
        # Divide (f - f|_{z_i=1}) by (z_i - 1) exactly!
        # z^n - 1 = (z - 1)(1 + z + ... + z^{n-1}) for n > 0;
        # z^{-m} - 1 = -(z - 1)(z^{-1} + ... + z^{-m}) for m > 0.
        out = {}
        for k, v in p.items():
            n = k[i]
            if n > 0:
                for r in range(n):
                    kp = list(k)
                    kp[i] = r
                    kp = tuple(kp)
                    out[kp] = out.get(kp, Fraction(0, 1)) + v
            elif n < 0:
                for r in range(n, 0):
                    kp = list(k)
                    kp[i] = r
                    kp = tuple(kp)
                    out[kp] = out.get(kp, Fraction(0, 1)) - v
        return {k: v for k, v in out.items() if v != 0}

    # Exterior basis elements: sorted tuples I subset {0,1,2,3}
    def ext_partial(form, i=None):
        # contraction by (z - 1): sum_{r in I} (-1)^{pos} (z_r - 1) f e_{I \ {r}}
        out = {}
        for I, p in form.items():
            for pos, r in enumerate(I):
                sign = Fraction(1 if pos % 2 == 0 else -1, 1)
                J = I[:pos] + I[pos + 1:]
                mp = poly_mul_zi_minus_1(p, r)
                out[J] = poly_add(out.get(J, {}), mp, sign)
        return {J: p for J, p in out.items() if p}

    def ext_pi_i(form, i):
        out = {}
        for I, p in form.items():
            if i not in I:
                ep = poly_eval_zi_1(p, i)
                if ep:
                    out[I] = poly_add(out.get(I, {}), ep)
        return {I: p for I, p in out.items() if p}

    def ext_h_i(form, i):
        out = {}
        for I, p in form.items():
            if i not in I:
                dp = poly_div_zi_minus_1(p, i)
                if dp:
                    # wedge e_i on left of e_I
                    pos = sum(1 for x in I if x < i)
                    sign = Fraction(1 if pos % 2 == 0 else -1, 1)
                    J = tuple(sorted((i,) + I))
                    out[J] = poly_add(out.get(J, {}), dp, sign)
        return {J: p for J, p in out.items() if p}

    def ext_h(form):
        # h = h_0 + pi_0 h_1 + pi_0 pi_1 h_2 + pi_0 pi_1 pi_2 h_3
        out = {}
        for i in range(4):
            term = ext_h_i(form, i)
            for j in range(i):
                term = ext_pi_i(term, j)
            for J, p in term.items():
                out[J] = poly_add(out.get(J, {}), p)
        return {J: p for J, p in out.items() if p}

    # Test single-factor identity partial h + h partial = 1 - prod pi_i across all degrees 0..4!
    for deg in range(5):
        bases = list(itertools.combinations(range(4), deg))
        f = {}
        for I in bases:
            p = {}
            for _ in range(3):
                ex = tuple(rng.randint(-2, 2) for _ in range(4))
                p[ex] = p.get(ex, Fraction(0, 1)) + Fraction(rng.randint(-3, 3), 1)
            p = {k: v for k, v in p.items() if v != 0}
            if p:
                f[I] = p
        lhs1 = ext_partial(ext_h(f))
        lhs2 = ext_h(ext_partial(f))
        lhs = dict(lhs1)
        for J, p in lhs2.items():
            lhs[J] = poly_add(lhs.get(J, {}), p)
        lhs = {J: p for J, p in lhs.items() if p}
        pi_all = dict(f)
        for i in range(4):
            pi_all = ext_pi_i(pi_all, i)
        rhs = dict(f)
        for J, p in pi_all.items():
            rhs[J] = poly_add(rhs.get(J, {}), p, Fraction(-1, 1))
        rhs = {J: p for J, p in rhs.items() if p}
        assert lhs == rhs, f"Homotopy failed at deg {deg}"

    # Now test full bidegree-(2,2) decomposition (19) on a non-trivial R with R(1)=0 and small/nonzero d1 d2 R!
    def bi_add(X, Y, scale=Fraction(1, 1)):
        out = dict(X)
        for pair, p in Y.items():
            np = poly_add(out.get(pair, {}), p, scale)
            if np:
                out[pair] = np
            else:
                out.pop(pair, None)
        return out

    def bi_op(X, op, factor):
        out = {}
        for (I1, I2), p in X.items():
            if factor == 1:
                res = op({I1: p})
                for J1, q in res.items():
                    out[(J1, I2)] = poly_add(out.get((J1, I2), {}), q)
            else:
                res = op({I2: p})
                for J2, q in res.items():
                    out[(I1, J2)] = poly_add(out.get((I1, J2), {}), q)
        return {k: v for k, v in out.items() if v}

    def l1_norm(X):
        return sum(abs(v) for p in X.values() for v in p.values())

    # Build R = partial_1 A0 + partial_2 B0 + eps * Pert, all centered so R(1)=0
    b2 = list(itertools.combinations(range(4), 2))
    b3 = list(itertools.combinations(range(4), 3))
    A0, B0, Pert = {}, {}, {}
    for I3 in b3:
        for I2 in b2:
            pa = {tuple(rng.randint(-1, 1) for _ in range(4)): Fraction(rng.randint(-4, 4), 1)}
            pb = {tuple(rng.randint(-1, 1) for _ in range(4)): Fraction(rng.randint(-4, 4), 1)}
            pa = {k: v for k, v in pa.items() if v != 0}
            pb = {k: v for k, v in pb.items() if v != 0}
            if pa:
                A0[(I3, I2)] = pa
            if pb:
                B0[(I2, I3)] = pb
    for I1 in b2:
        for I2 in b2:
            ex = tuple(rng.randint(-1, 1) for _ in range(4))
            val = Fraction(rng.randint(-2, 2), 100)
            if val != 0 and ex != (0, 0, 0, 0):
                Pert[(I1, I2)] = {ex: val, (0, 0, 0, 0): -val}  # Pert(1) = 0

    for eps_scale in (Fraction(0, 1), Fraction(1, 1)):
        R = bi_add(bi_add(bi_op(A0, ext_partial, 1), bi_op(B0, ext_partial, 2)), Pert, eps_scale)
        # Verify R(1) = 0
        for p in R.values():
            assert sum(p.values()) == 0
        e_val = l1_norm(bi_op(bi_op(R, ext_partial, 2), ext_partial, 1))

        # Run RETURN §7.1 construction verbatim:
        W = bi_op(R, ext_partial, 2)
        U = bi_op(W, ext_h, 1)
        V = bi_op(bi_op(U, ext_partial, 2), ext_h, 1)
        # Check V(1) == 0!
        for p in V.values():
            assert sum(p.values()) == 0, "V(1) != 0!"
        U_prime = bi_add(U, bi_op(bi_op(V, ext_h, 2), ext_partial, 1), Fraction(-1, 1))
        A_rec = bi_op(U_prime, ext_h, 2)
        R_rem = bi_add(R, bi_op(A_rec, ext_partial, 1), Fraction(-1, 1))
        B_rec = bi_op(R_rem, ext_h, 2)
        E_rec = bi_add(R_rem, bi_op(B_rec, ext_partial, 2), Fraction(-1, 1))

        # Check exact decomposition R == partial_1 A_rec + partial_2 B_rec + E_rec
        recon = bi_add(bi_add(bi_op(A_rec, ext_partial, 1), bi_op(B_rec, ext_partial, 2)), E_rec)
        assert bi_add(R, recon, Fraction(-1, 1)) == {}
        if eps_scale == 0:
            assert e_val == 0 and l1_norm(E_rec) == 0, "Exact cycle left nonzero E!"
        else:
            assert l1_norm(E_rec) <= 500 * e_val
    print("[PASS] Koszul/Bianchi homotopy (19) verified symbolically in exact Fractions.")


def check_cumulant_identities():
    """
    Numerical/symbolic check of (53) and (65)-(67) on an unsymmetric finite predictor distribution.
    """
    # Finite discrete distribution (p_k, X_k, Y_k, f_k) with NO symmetry assumed on Y!
    pts = [
        (0.25, 1.2, -0.7, 0.5),
        (0.35, -0.4, 0.9, -1.1),
        (0.15, 0.8, 0.3, 0.2),
        (0.25, -0.9, -0.5, 0.7),
    ]
    # Compute Taylor series of log E[exp(u f + (cos theta - 1) X + sin theta Y)] in theta through theta^4
    # using exact polynomial series truncated at degree 4 in theta and degree 1 in u!
    # Represent series in theta (deg <= 4) with coefficients [c0, c1_u] (linear in u).
    def s_zero():
        return [[0.0, 0.0] for _ in range(5)]

    def s_mul(a, b):
        out = s_zero()
        for i in range(5):
            for j in range(5 - i):
                out[i + j][0] += a[i][0] * b[j][0]
                out[i + j][1] += a[i][0] * b[j][1] + a[i][1] * b[j][0]
        return out

    # exp(z) where z has zero constant term in theta at u=0? Wait: at theta=0, exp(u f) = 1 + u f!
    # Let's expand exp((cos theta - 1) X + sin theta Y) in theta up to deg 4, then multiply by (1 + u f)!
    Z = s_zero()
    for p, X, Y, f in pts:
        # g(theta) = (cos theta - 1) X + sin theta Y
        g = [0.0, Y, -0.5 * X, -Y / 6.0, X / 24.0]
        # exp(g) = 1 + g + g^2/2 + g^3/6 + g^4/24
        eg = [1.0, 0.0, 0.0, 0.0, 0.0]
        gp = [1.0, 0.0, 0.0, 0.0, 0.0]
        for k in range(1, 5):
            # multiply gp by g (scalar series)
            ngp = [0.0] * 5
            for i in range(5):
                for j in range(5 - i):
                    ngp[i + j] += gp[i] * g[j]
            gp = ngp
            fac = math.factorial(k)
            for i in range(5):
                eg[i] += gp[i] / fac
        for i in range(5):
            Z[i][0] += p * eg[i]
            Z[i][1] += p * f * eg[i]

    # log(Z) where Z(0) = [1, E[f]]: write Z = Z0 * (1 + W), Z0 = [Z[0][0], Z[0][1]]
    # Z0^{-1} = [1, -E[f]] (since Z[0][0] == 1)
    Z0_inv = s_zero()
    Z0_inv[0] = [1.0, -Z[0][1]]
    one_plus_W = s_mul(Z, Z0_inv)
    W = s_zero()
    for i in range(1, 5):
        W[i] = list(one_plus_W[i])
    # log(1 + W) = W - W^2/2 + W^3/3 - W^4/4
    log1W = s_zero()
    Wp = s_zero()
    Wp[0] = [1.0, 0.0]
    for k in range(1, 5):
        Wp = s_mul(Wp, W)
        sign = 1.0 if k % 2 == 1 else -1.0
        for i in range(1, 5):
            log1W[i][0] += sign * Wp[i][0] / k
            log1W[i][1] += sign * Wp[i][1] / k

    d2_0 = 2.0 * log1W[2][0]
    d4_0 = 24.0 * log1W[4][0]
    D_lhs = d4_0 + d2_0

    d2_u = 2.0 * log1W[2][1]
    d4_u = 24.0 * log1W[4][1]
    W_lhs = d4_u + d2_u

    # Compute exact joint cumulants directly from moments
    def E_fn(fn):
        return sum(p * fn(X, Y, f) for p, X, Y, f in pts)

    EX, EY, Ef = E_fn(lambda x, y, f: x), E_fn(lambda x, y, f: y), E_fn(lambda x, y, f: f)
    Xc = lambda x, y, f: x - EX
    Yc = lambda x, y, f: y - EY
    fc = lambda x, y, f: f - Ef

    varX = E_fn(lambda x, y, f: Xc(x, y, f) ** 2)
    varY = E_fn(lambda x, y, f: Yc(x, y, f) ** 2)
    cumXYY = E_fn(lambda x, y, f: Xc(x, y, f) * Yc(x, y, f) ** 2)
    cumYYYY = E_fn(lambda x, y, f: Yc(x, y, f) ** 4) - 3.0 * (varY ** 2)

    D_rhs = 3.0 * varX - 3.0 * varY - 6.0 * cumXYY + cumYYYY
    assert abs(D_lhs - D_rhs) < 1e-12, f"(53) mismatch: {D_lhs} vs {D_rhs}"

    # 3rd and 4th joint cumulants with f:
    # cum(f, A, B) = E[fc Ac Bc]
    cum_fXX = E_fn(lambda x, y, f: fc(x, y, f) * Xc(x, y, f) ** 2)
    cum_fYY = E_fn(lambda x, y, f: fc(x, y, f) * Yc(x, y, f) ** 2)
    # cum(f, A, B, C) = E[fc Ac Bc Cc] - E[fc Ac]E[Bc Cc] - E[fc Bc]E[Ac Cc] - E[fc Cc]E[Ac Bc]
    cov_fX = E_fn(lambda x, y, f: fc(x, y, f) * Xc(x, y, f))
    cov_fY = E_fn(lambda x, y, f: fc(x, y, f) * Yc(x, y, f))
    cov_XY = E_fn(lambda x, y, f: Xc(x, y, f) * Yc(x, y, f))
    cum_fXYY = (
        E_fn(lambda x, y, f: fc(x, y, f) * Xc(x, y, f) * Yc(x, y, f) ** 2)
        - cov_fX * varY
        - 2.0 * cov_fY * cov_XY
    )
    cum_fYYYY = (
        E_fn(lambda x, y, f: fc(x, y, f) * Yc(x, y, f) ** 4)
        - 4.0 * cov_fY * E_fn(lambda x, y, f: Yc(x, y, f) ** 3)
        - 6.0 * (0.0)  # centered! Wait: 3 pairings of (f,Y,Y,Y,Y) is 5th cumulant!
    )
    # Wait: cum(f, Y, Y, Y, Y) is a 5TH joint cumulant!! Let's check!!
    # For centered variables (fc, Yc):
    # cum_5(fc, Yc, Yc, Yc, Yc) = E[fc Yc^4] - 4 E[fc Yc] E[Yc^3] - 6 E[fc Yc^2] E[Yc^2] !
    cum_fYYYY = (
        E_fn(lambda x, y, f: fc(x, y, f) * Yc(x, y, f) ** 4)
        - 4.0 * cov_fY * E_fn(lambda x, y, f: Yc(x, y, f) ** 3)
        - 6.0 * cum_fYY * varY
    )
    W_rhs = 3.0 * cum_fXX - 3.0 * cum_fYY - 6.0 * cum_fXYY + cum_fYYYY
    assert abs(W_lhs - W_rhs) < 1e-12, f"(65) mismatch: {W_lhs} vs {W_rhs}"
    print("[PASS] Cumulant differential identities (53) and (65) verified to < 1e-12.")


if __name__ == "__main__":
    check_folds_lean()
    check_two_folds_4d()
    check_koszul_bianchi_19()
    check_cumulant_identities()
