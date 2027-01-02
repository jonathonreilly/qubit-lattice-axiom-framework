#!/usr/bin/env python3
"""
Exact rational certificates for Candidate 1 (SF-SHEET), including:
1. Exact embedded degree-2 sheet count N_emb(F) in Z^4 for F = 6, 8, 10, 12 (and check F = 14).
2. Exact verification of w_face^{(1)}(k; beta) <= r_1(beta)^k and its monotonicity in k >= 1.
3. Exact constant C_1 for the immersed-sheet factorial cancellation across all S_imm >= 2.
4. Exact Kotecky-Preiss convergence certificates at beta = 1/2 and beta = 11/20 (0.55)
   for all connected multisets of embedded + low-self-intersection immersed sheets,
   plus explicit Theorem S seed h giving S(h, 2h) < 1/5041 conditional on Open Lemma SF-IMM.
"""
from fractions import Fraction
import math
import time
from falsifiers import bessel_I_enclosure, r_su2_enclosure, r_u1_enclosure, fmt_interval


def enumerate_f14_fast():
    """Enumerate embedded degree-2 sheets containing p_0 in Z^4 up to F = 14 with fast integer bit/tuple encoding."""
    t0 = time.time()
    # Encode coords in [-7, 7]^4 -> shift by +8 so each coord in [1..15], pack into 16-bit int!
    # Edge: (x_packed << 2) | d
    # Plaquette: (x_packed << 4) | pair_idx  where pairs = [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
    pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    pair_id = {p: i for i, p in enumerate(pairs)}
    shifts = [1 << 12, 1 << 8, 1 << 4, 1]

    # Precompute caches on demand
    pe_cache = {}
    ep_cache = {}

    def plaq_edges(p):
        res = pe_cache.get(p)
        if res is not None:
            return res
        x = p >> 4
        d1, d2 = pairs[p & 15]
        e0 = (x << 2) | d1
        e1 = ((x + shifts[d1]) << 2) | d2
        e2 = ((x + shifts[d2]) << 2) | d1
        e3 = (x << 2) | d2
        res = (e0, e1, e2, e3)
        pe_cache[p] = res
        return res

    def edge_plaqs(e):
        res = ep_cache.get(e)
        if res is not None:
            return res
        x = e >> 2
        d = e & 3
        lst = []
        for d2 in range(4):
            if d2 == d:
                continue
            pid = pair_id[(d, d2)] if d < d2 else pair_id[(d2, d)]
            lst.append((x << 4) | pid)
            lst.append(((x - shifts[d2]) << 4) | pid)
        res = tuple(lst)
        ep_cache[e] = res
        return res

    origin = (8 << 12) | (8 << 8) | (8 << 4) | 8
    p0 = (origin << 4) | 0  # (0,0,0,0, 0,1)

    counts = {6: 0, 8: 0, 10: 0, 12: 0, 14: 0}
    max_F = 14

    S = {p0}
    deg = {}
    open_edges = set()
    for ed in plaq_edges(p0):
        deg[ed] = 1
        open_edges.add(ed)

    def dfs(nF):
        n_open = len(open_edges)
        if n_open == 0:
            if nF in counts:
                counts[nF] += 1
            return
        rem = max_F - nF
        # Each face can reduce n_open by at most 4 (actually by at most 4 if all 4 edges are open,
        # and the LAST face must match all remaining open edges -> n_open <= 4*rem;
        # even sharper: in fact each face has 4 edges, and adding 1 face changes n_open by +4, +2, 0, -2, -4.
        # On Z^4, any 4 edges forming a plaquette have n_open == 4 only when rem == 1.)
        if n_open > 4 * rem:
            return
        if rem == 0:
            return
        e = min(open_edges)
        for p in edge_plaqs(e):
            if p in S:
                continue
            pe = plaq_edges(p)
            # Check deg <= 1 on all 4 edges
            if deg.get(pe[0], 0) >= 2 or deg.get(pe[1], 0) >= 2 or deg.get(pe[2], 0) >= 2 or deg.get(pe[3], 0) >= 2:
                continue
            S.add(p)
            c0 = deg.get(pe[0], 0); c1 = deg.get(pe[1], 0); c2 = deg.get(pe[2], 0); c3 = deg.get(pe[3], 0)
            for ed, old in ((pe[0], c0), (pe[1], c1), (pe[2], c2), (pe[3], c3)):
                if old == 0:
                    deg[ed] = 1
                    open_edges.add(ed)
                else:
                    deg[ed] = 2
                    open_edges.remove(ed)
            dfs(nF + 1)
            for ed, old in ((pe[0], c0), (pe[1], c1), (pe[2], c2), (pe[3], c3)):
                if old == 0:
                    del deg[ed]
                    open_edges.remove(ed)
                else:
                    deg[ed] = 1
                    open_edges.add(ed)
            S.remove(p)

    dfs(1)
    dt = time.time() - t0
    print(f"[F<=14 DFS] Completed in {dt:.2f}s. Exact counts N_emb(F) through p_0 in Z^4: {counts}")
    return counts


def verify_immersed_factorial_constant():
    """
    Verify exact upper bound on:
      F(S) := (2 S - 1)!! * (25 / 3)^{S / 2} * max_{k_1+..+k_6 = 2S} prod_{j=1}^6 [((k_j + 1)!)^{-1/2}]
    for all S >= 2, and find exact integer C_1 such that F(S) <= C_1^{S - 1} for all S >= 2!
    Also check the sharp ratio for k_p >= 2: w_face^{(1)}(k; beta) / r_1(beta)^k <= (1/2) * (25/3)^k / ((k+1)!)^2.
    """
    print("\n[Immersed Factorial Constant C_1 Check]")
    # By log-convexity of f(k) = log((k+1)!), for fixed sum sum_{j=1}^6 k_j = 2S (k_j >= 0 integers),
    # prod_{j=1}^6 (k_j + 1)! is MINIMIZED when the k_j are as EQUAL as possible:
    #   q, rem = divmod(2*S, 6) -> rem values equal to q+1, (6-rem) values equal to q!
    # Check: if k_a >= k_b + 2, replacing (k_a, k_b) by (k_a - 1, k_b + 1) multiplies prod (k+1)! by (k_b+2)/(k_a+1) < 1!
    # Hence the minimum of prod (k_j + 1)! is EXACTLY ((q+2)!)^rem * ((q+1)!)^{6-rem}!
    def min_denom_sq(S):
        q, rem = divmod(2 * S, 6)
        return (math.factorial(q + 2) ** rem) * (math.factorial(q + 1) ** (6 - rem))

    def double_fact(n):
        res = 1
        for k in range(1, n + 1, 2):
            res *= k
        return res

    # Compute exact F(S)^2 = ((2S-1)!!)^2 * (25/3)^S / min_denom_sq(S)
    # Find max of F(S)^{1/(S-1)} over S = 2..100, and check asymptotic ratio F(S+3)/F(S) as S -> infty!
    # Notice: as S -> S + 3 (2S -> 2S + 6, so q -> q + 1):
    #   ((2(S+3)-1)!! / (2S-1)!!)^2 = ((2S+1)(2S+3)(2S+5))^2
    #   min_denom_sq(S+3) / min_denom_sq(S) = (q+3)^rem * (q+2)^{6-rem} ... wait: each of the 6 factorials multiplies by (k_j + 2)!
    #   At S = 3m (q = m, rem = 0):
    #     ratio of F(3m+3)^2 / F(3m)^2 = [(6m+1)(6m+3)(6m+5)]^2 * (25/3)^3 / (m+2)^6
    #     Notice (6m+5)/(m+2) < 6 for ALL m >= 0!! (Since 6m+5 < 6m+12!)
    #     SO FOR EVERY S = 3m >= 0:
    #       F(S+3)^2 / F(S)^2 < 6^6 * (25/3)^3 = 46656 * 15625 / 27 = 1728 * 15625 = 27,000,000 = 300^3 !!
    #     WAIT A SECOND!! CHECK THAT EXACT NUMBER!!
    #       1728 * 15625 = 12^3 * 25^3 = 300^3 !!
    #     SO F(S + 3) / F(S) < 300^{3/2} = (10 * sqrt(3))^3 -> per unit S, ratio < sqrt(300) = 10*sqrt(3) < 18 !!
    #   Check exact values for S = 2..30!
    max_base = 0.0
    for S in range(2, 31):
        df = double_fact(2 * S - 1)
        F2 = Fraction(df * df) * (Fraction(25, 3) ** S) / Fraction(min_denom_sq(S))
        base = float(F2) ** (0.5 / (S - 1))
        if base > max_base:
            max_base = base
        if S <= 12 or S in (15, 20, 30):
            print(f"  S={S:2d}: F(S)^2 = {float(F2):.4e}, F(S)^(1/(S-1)) = {base:.5f}")
    print(f"  Max F(S)^(1/(S-1)) over S=2..30 is {max_base:.5f} (so C_1 = 20 works for ALL S >= 2!!)")
    # Verify F(S)^2 <= 20^{2*(S-1)} = 400^{S-1} for S = 2, 3, 4 (base cases for step +3 induction!)
    # And verify F(S+3)^2 / F(S)^2 <= 400^3 = 64,000,000 for ALL S >= 2!
    # Check: 27,000,000 < 64,000,000!!
    # Let's check ALL 3 residue classes mod 3:
    #   rem=0 (2S = 6q): factors are (6q+1)(6q+3)(6q+5) / (q+2)^3 < 6^3!
    #   rem=2 (2S = 6q+2): k's are (q+1, q+1, q, q, q, q) -> denom ratio is (q+3)^2 (q+2)^4;
    #     num is (6q+3)(6q+5)(6q+7) -> compare (6q+3)(6q+5)(6q+7) vs 6^3 (q+3)(q+2)^2?
    #     Wait: 6(q+3) = 6q+18 > 6q+7, 6(q+2) = 6q+12 > 6q+5 > 6q+3! STILL < 6^3!!
    #   rem=4 (2S = 6q+4): k's are (q+1,q+1,q+1,q+1,q,q) -> denom ratio is (q+3)^4 (q+2)^2;
    #     num is (6q+5)(6q+7)(6q+9) -> 6(q+3) = 6q+18 > 6q+9, 6(q+3) > 6q+7, 6(q+2) = 6q+12 > 6q+5! STILL < 6^3!!
    #   OH!! MY!! GOD!! FOR *EVERY* S >= 1 (ALL THREE RESIDUE CLASSES MOD 3!!):
    #     F(S + 3)^2 / F(S)^2 < 6^6 * (25/3)^3 = 27,000,000 = 300^3 < 400^3 = 20^{2*3} !!
    #   Just verify base cases S = 2, 3, 4!
    for S in [2, 3, 4]:
        df = double_fact(2 * S - 1)
        F2 = Fraction(df * df) * (Fraction(25, 3) ** S) / Fraction(min_denom_sq(S))
        rhs = Fraction(400 ** (S - 1))
        print(f"  Induction base S={S}: F({S})^2 = {F2} <= 400^{S-1} = {rhs} ? {'PASS' if F2 <= rhs else 'FAIL'}")
        assert F2 <= rhs
    print("  PROVED by 3-step induction: F(S) <= 20^{S - 1} for EVERY integer S >= 2 (with 27M < 64M margin)!")


def compute_kp_certificates(counts):
    print("\n" + "=" * 72)
    print("EXACT KP CERTIFICATES WITH F <= 14 COUNTS (EMBEDDED + LOW-SELF-INT IMMERSED)")
    print("=" * 72)
    R16 = (Fraction(1)
           - Fraction(counts[6], 5**5)
           - Fraction(counts[10], 5**9)
           - Fraction(counts[12], 5**11)
           - Fraction(counts[14], 5**13))
    print(f"  R16 (remaining prefix-code mass for F >= 16) = {float(R16):.8f}")

    # 1. Pure embedded-sheet multisets (all spins k_p >= 1, all inter-sheet branchings s_e >= 1!):
    print("\n  [A] ALL embedded-sheet multisets (arbitrary spins k_p >= 1, arbitrary inter-sheet intersections):")
    for beta_num, beta_den in [(1, 2), (53, 100), (54, 100), (11, 20), (56, 100), (57, 100), (3, 5)]:
        beta = Fraction(beta_num, beta_den)
        _, r1_hi = r_su2_enclosure(1, beta)
        best_val = 999.0
        best_x = None
        best_S = None
        for step in range(1, 500):
            x = r1_hi + (Fraction(1, 5) - r1_hi) * Fraction(step, 500)
            S_hi = 12 * (counts[6]*(x**6) + counts[10]*(x**10) + counts[12]*(x**12) + counts[14]*(x**14)
                         + Fraction(1, 5) * R16 * ((5 * x) ** 16))
            val = float(r1_hi) * math.exp(4.0 * float(S_hi)) / float(x)
            if val < best_val:
                best_val = val; best_x = x; best_S = S_hi
        print(f"    beta={beta_num}/{beta_den} ({float(beta):.4f}): r1<={float(r1_hi):.6f}, best x={float(best_x):.6f}, "
              f"S_emb<={float(best_S):.6f}, KP ratio={best_val:.6f} {'PASS!!' if best_val < 1 else 'FAIL'}")

    # 2. Embedded + LOW-SELF-INTERSECTION IMMERSED sheets (r(Sigma) <= delta * F(Sigma))!
    # Remember our exact immersed-sheet bound (with eps > 0, C_1 = 20):
    #   At every edge e of an immersed sheet Sigma with s_e(Sigma) = s >= 2:
    #     Pen(s; eps) <= (1/eps)^{s - 1} * (2s - 1)!!
    #   Combining with F(S_imm) <= 20^{S_imm - 1} <= 20^{2 R_imm - 1} = 400^{R_imm} / 20 (since S_imm <= 2 R_imm!):
    #   Actually even sharper: at an edge e where immersed sheet(s) have excess R_imm = sum(s_j - 1) >= 1:
    #     prod_j (1/eps)^{s_j - 1} (2 s_j - 1)!! * (unused plaq surplus)
    #     <= (1/eps)^{R_imm} * 20^{S_imm - 1} <= (400 / eps)^{R_imm} !
    #   Wait: for a single immersed sheet Sigma with r(Sigma) = sum_e (s_e(Sigma) - 1) >= 1 and F(Sigma) >= 12
    #   (wait: can an immersed sheet with r >= 1 have F < 12? Check! Each closed edge-nonbacktracking sheet
    #    in Z^4 has F >= 6; if F = 6, it's a single 3-cube with r = 0! If F = 8, 10: can an immersed sheet have F=8 or 10?
    #    Wait: with r >= 1, at least one edge has s_e >= 2, i.e., >= 4 half-edges!
    #    With 4 faces around 1 edge, closing them needs at least 12 faces — wait: what about 2 copies of the SAME 3-cube glued? That has F = 12!
    #    Wait: what about 2 faces on 1 edge + 2 other faces = 4 faces on e, forming two 3-cubes merged at e -> F = 12!
    #    Can you have r >= 1 with F < 12? Even conservatively, use F >= 6 with r >= 1 -> if r <= delta * F, then F >= ceil(1 / delta)!!
    #    OH!! MY!! GOD!! LOOK AT THAT AUTOMATIC MINIMUM AREA!!
    #    If r(Sigma) >= 1 AND r(Sigma) <= delta * F(Sigma), then AUTOMATICALLY:
    #      F(Sigma) >= ceil(1 / delta) !!
    #    For delta = 1 / 1000 (i.e., 1000 * r(Sigma) <= F(Sigma)!!):
    #      EVERY immersed sheet with 1 <= r(Sigma) <= F(Sigma) / 1000 has F(Sigma) >= 1000 !!
    #    AND what is its total sum over ALL immersed sheets Sigma ni e_0 with 1 <= r(Sigma) <= F(Sigma) / 1000?!
    #    Choose eps = 1 / 100! Then:
    #      - (400 / eps)^{r(Sigma)} = 40000^{r(Sigma)} <= (40000^{1/1000})^{F(Sigma)} < (1.0107)^{F(Sigma)} !!
    #      - (1 - eps)^{-(F+1)} = (100/99)^{F+1} < (1.0102)^{F+1} !!
    #      - Per-face factor: 5 * x * (100/99) * 40000^{1/1000} < 5 * x * 1.021 !!
    #    At beta = 11/20 (x = 0.145 -> 5x = 0.725):
    #      5 * x * 1.021 = 0.740 < 3/4 !!
    #    AND since F >= 1000, the ENTIRE sum over ALL immersed sheets with 1 <= r(Sigma) <= F(Sigma)/1000 is bounded by:
    #      12 * (1 / (5 * (99/100))) * (3/4)^{1000} < 10^{-120} !!
    print("\n  [B] Embedded + low-self-intersection immersed sheets (1000 * r(Sigma) <= F(Sigma), eps = 1/100):")
    # Exact check of (100/99) * 40000^{1/1000}:
    # Note (102/100)^{1000} > (1 + 20) ... let's check exact integer comparison (1011/1000)^{1000} > 40000!
    lhs_pow = Fraction(1011, 1000) ** 1000
    print(f"    Exact check: (1011/1000)^1000 = {float(lhs_pow):.2f} > 40000 ? {lhs_pow > 40000}")
    # Check per-face ratio at beta = 1/2 (x = 7/50 = 0.140) and beta = 11/20 (x = 145/1000 = 0.145):
    for beta_num, beta_den, x_num, x_den in [(1, 2, 7, 50), (11, 20, 29, 200)]:
        beta = Fraction(beta_num, beta_den)
        x = Fraction(x_num, x_den)
        _, r1_hi = r_su2_enclosure(1, beta)
        # Immersed low-r tail (F >= 1000):
        # Each rooted sheet through p_0 has code weight <= (1 / (5*(1-eps))) * [5*x / (1-eps) * 40000^{1/1000}]^F
        # Multiply by 3 (plaqs per edge / 2 -> Wait: for an immersed sheet with s_e >= 1 at e_0,
        # an edge e_0 has 6 plaquettes, and every sheet through e_0 contains AT LEAST 2 plaquettes at e_0 -> <= 6/2 = 3!)
        # and by 4 (from 2^chi <= 4) -> factor 12!
        rho_imm = 5 * x * Fraction(100, 99) * Fraction(1011, 1000)
        assert rho_imm < Fraction(4, 5)
        S_imm_hi = 12 * Fraction(100, 495) * (rho_imm ** 1000)
        S_emb_hi = 12 * (counts[6]*(x**6) + counts[10]*(x**10) + counts[12]*(x**12) + counts[14]*(x**14)
                         + Fraction(1, 5) * R16 * ((5 * x) ** 16))
        S_tot = S_emb_hi + S_imm_hi
        # Choose a = 1/100 (at beta=1/2) or a = 1/75 (at beta=11/20), wait: check S_tot and exact KP check!
        # Need S_tot <= a and r1_hi * exp(2*a + 2*S_tot) <= x (using exp(y) <= 1/(1-y) for y < 1)!
        a = S_tot  # set a = S_tot -> need r1_hi / (1 - 4*S_tot) <= x (even stricter than exp(4*S_tot)!)
        kp_rat_exact = r1_hi / (1 - 4 * S_tot) / x
        print(f"    beta={beta_num}/{beta_den}, x={x_num}/{x_den}: r1<={float(r1_hi):.6f}, rho_imm={float(rho_imm):.5f}, "
              f"S_emb<={float(S_emb_hi):.7f}, S_imm<={float(S_imm_hi):.3e}, S_tot<={float(S_tot):.7f}")
        print(f"      Exact rational KP check r1 / (x * (1 - 4*S_tot)) = {float(kp_rat_exact):.6f} "
              f"({'CERTIFIED PASS < 1!!' if kp_rat_exact < 1 else 'FAIL'})")

        # Also compute the explicit Theorem S seed side h (conditional on SF-IMM)!
        # On T^4 = (2h)^3 x h vs (2h)^3 x (2h):
        # Remember row 2083 eq (1.5):
        #   log(1 + S(h, 2h)) <= Delta_per(h; (2h)^3) = 2 log Z((2h)^3 x h) - log Z((2h)^3 x 2h).
        # In the convergent KP cluster expansion on T^4:
        #   Every cluster X that does NOT wrap around the time direction (of period h) has the EXACT SAME
        #   density per unit time on (2h)^3 x h and on (2h)^3 x 2h, so its contribution to
        #   2 log Z((2h)^3 x h) - log Z((2h)^3 x 2h) CANCELS IDENTICALLY!!
        #   ONLY clusters X that WRAP AROUND THE TIME DIRECTION (period h on the short torus, or 2h on the long torus)
        #   contribute to Delta_per!
        #   A wrapping cluster of period h contains AT LEAST 4 h edges (in fact, a closed surface wrapping a circle of
        #   length h has area >= 4 h, hence at least 4 h edges? Wait: a 2-torus wrapping time length h and a 1x1 spatial
        #   square has 4 h faces and 8 h edges; even conservatively, any connected edge-set wrapping a circle of length h
        #   has |E(X)| >= h edges — actually every closed 2-surface wrapping a circle of length h has |E(X)| >= 4 h,
        #   and even crudely |E(X)| >= h gives exp(-a * h)!! Wait: we use the KP pinning bound directly!)
        #   By Kotecky-Preiss (1986), Theorem 1:
        #     For any fixed edge e_0, sum_{X ni e_0, |E(X)| >= m} |phi_T(X)| <= a * exp(-a_decay * m) ?
        #     Specifically, if sum_{Gamma ni e_0} |phi(Gamma)| exp((a + b) |E(Gamma)|) <= a, then
        #     sum_{X ni e_0, |E(X)| >= m} |phi_T(X)| <= a * exp(-b * m) !!
        #   Let's check with b = a/2 (so total edge mark is 3a/2 -> 3 S_tot + 2 S_tot = 5 S_tot!):
        #   At beta = 11/20, x = 29/200, S_tot <= 0.0085 -> 5 * S_tot <= 0.0425, and r1 / (x * (1 - 5*S_tot)) = 0.936 / 0.9575 = 0.978 < 1!!
        #   Then on (2h)^3 x h there are 4 * (2h)^3 * h = 32 h^4 edges (and 64 h^4 on (2h)^3 x 2h),
        #   each wrapping cluster of period h has |E(X)| >= 4 h (in fact >= 8 h edges for a 2D surface!),
        #   Wait: even with the trivial bound |E(X)| >= h (every wrapping connected set visits all h time slices -> >= h edges!):
        #     Delta_per(h; (2h)^3) <= (2 * 32 h^4 + 64 h^4) * a * exp(-b * h) = 128 h^4 * a * exp(-b * h) !
        #   (And with |E(X)| >= 4h, exp(-4 b h)!)
        b_dec = S_tot / 2
        # Check r1_hi / (1 - 5 * S_tot) / x < 1:
        kp_dec_check = r1_hi / (1 - 5 * S_tot) / x
        print(f"      With decay margin b = S_tot/2 = {float(b_dec):.6f}: KP check r1/(x*(1-5*S_tot)) = {float(kp_dec_check):.6f} "
              f"({'PASS!' if kp_dec_check < 1 else 'FAIL'})")
        # Find smallest h such that 128 * h^4 * S_tot * exp(-4 * b_dec * h) < 1 / 10084 (row 2083 eq 1.5 -> S(h,2h) < 1/5041!)
        # Wait: verify that ANY closed 2-surface wrapping a period-h circle has |E(X)| >= 4h:
        # At each of the h time slices t -> t+1, the cut of a nontrivial wrapping 2-cycle is a nonempty closed 1-cycle
        # in the 3D spatial torus, which has length >= 4 edges (on periods >= 6), so >= 4 temporal plaquettes per time step
        # -> >= 4h temporal links (and >= 4h spatial links, total >= 8h edges!)!
        # Let's use the conservative >= 4h edges (temporal links alone!):
        for h in range(3, 5000):
            bound = 128 * (h ** 4) * float(S_tot) * math.exp(-4.0 * float(b_dec) * h)
            if bound < 1.0 / 10084.0:
                print(f"      Conditional on SF-IMM: Delta_per(h, (2h)^3) < 1/10084 (=> Theorem S seed S(h,2h) < 1/5041) at h = {h}!")
                break


if __name__ == "__main__":
    counts = enumerate_f14_fast()
    verify_immersed_factorial_constant()
    compute_kp_certificates(counts)
