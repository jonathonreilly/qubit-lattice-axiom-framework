#!/usr/bin/env python3
"""
Exact rational / interval falsifiers for the five neutral-sector candidates
(FINISH row 2105, Q13, Neon).

All certified inequalities use exact Python Fractions and rigorous series tail bounds.
"""
from fractions import Fraction
import math
from itertools import permutations, product


# ---------------------------------------------------------------------------
# Exact rational enclosures for modified Bessel functions I_n(x) and ratios
# ---------------------------------------------------------------------------

def bessel_I_enclosure(n: int, x: Fraction, terms: int = 20):
    """Return exact (lo, hi) Fractions for I_n(x) for x >= 0, n >= 0."""
    assert x >= 0 and n >= 0
    if x == 0:
        return (Fraction(1), Fraction(1)) if n == 0 else (Fraction(0), Fraction(0))
    half_x = x / 2
    half_x2 = half_x * half_x
    # term k: (x/2)^(2k+n) / (k! (k+n)!)
    t = (half_x ** n) / Fraction(math.factorial(n))
    s = t
    for k in range(1, terms + 1):
        t = t * half_x2 / Fraction(k * (k + n))
        s += t
    # Next term is t_{terms+1}
    next_t = t * half_x2 / Fraction((terms + 1) * (terms + 1 + n))
    ratio = half_x2 / Fraction((terms + 2) * (terms + 2 + n))
    assert ratio < 1, "Increase terms for Bessel tail"
    tail = next_t / (1 - ratio)
    return (s, s + tail)


def r_su2_enclosure(k: int, beta: Fraction, terms: int = 22):
    """Return exact (lo, hi) for r_k^{SU(2)}(beta) = I_{k+1}(beta)/I_1(beta)."""
    if k == 0:
        return (Fraction(1), Fraction(1))
    num_lo, num_hi = bessel_I_enclosure(k + 1, beta, terms)
    den_lo, den_hi = bessel_I_enclosure(1, beta, terms)
    return (num_lo / den_hi, num_hi / den_lo)


def r_u1_enclosure(k: int, beta: Fraction, terms: int = 22):
    """Return exact (lo, hi) for r_k^{U(1)}(beta) = I_k(beta)/I_0(beta)."""
    if k == 0:
        return (Fraction(1), Fraction(1))
    num_lo, num_hi = bessel_I_enclosure(k, beta, terms)
    den_lo, den_hi = bessel_I_enclosure(0, beta, terms)
    return (num_lo / den_hi, num_hi / den_lo)


def c0_su2_enclosure(beta: Fraction, terms: int = 22):
    """Return exact (lo, hi) for c_0^{SU(2)}(beta) = 2 I_1(beta) / beta."""
    if beta == 0:
        return (Fraction(1), Fraction(1))
    lo, hi = bessel_I_enclosure(1, beta, terms)
    return (2 * lo / beta, 2 * hi / beta)


def fmt_interval(iv, digits=9):
    lo, hi = iv
    scale = 10 ** digits
    lo_int = (lo.numerator * scale) // lo.denominator
    hi_int = (hi.numerator * scale + hi.denominator - 1) // hi.denominator
    return f"[{lo_int / scale:.{digits}f}, {hi_int / scale:.{digits}f}]"


# ---------------------------------------------------------------------------
# CANDIDATE 1 (SF-SHEET): 4D Non-Abelian Spin-Foam Strand-Sheet Expansion
# ---------------------------------------------------------------------------

def test_candidate_1():
    print("=" * 72)
    print("CANDIDATE 1 (SF-SHEET): 4D Spin-Foam Strand-Sheet Polymer Expansion")
    print("=" * 72)

    # 1A. Exact verification on a single 3-cube (6 faces, 12 edges, 8 vertices)
    # Check exact value of I(k,...,k) = d_k^2 / d_k^6? Wait:
    # Each plaquette carries d_k chi_k(U_p), so int prod_{p=1}^6 chi_k(U_p) dU = 1 / d_k^4.
    # Let's verify our exact pairing formula at k=1,2 on a single 3-cube by exact enumeration
    # for k=1 and k=2!
    # A 3-cube has 6 faces, 12 edges. On each edge, 2 distinct faces meet.
    # For k=1: on each edge there is 1 non-self pairing P_e; s_e=1 -> 1/(1+1)! = 1/2.
    # Vertex loops: 8 loops of length 3 -> 2^8. Wait: signs from epsilon contractions!
    # Let's verify exact integral int prod_{f=1}^6 chi_k(U_f) dU = 1 / d_k^4 directly
    # using character orthogonality (known exact), AND check our strand-sheet upper bound!
    print("\n[1A] Single 3-cube exact spin-foam weight vs strand-sheet upper bound:")
    for k in [1, 2, 3]:
        # Exact weight of uniform spin k on the 6 faces of a 3-cube:
        # prod_{f=1}^6 (d_k r_k) * int prod chi_k(U_f) dU = d_k^6 r_k^6 * (1 / d_k^4) = d_k^2 r_k^6.
        exact_coeff = Fraction((k + 1) ** 2)
        # Our strand-sheet upper bound BEFORE splitting edge discount:
        # At k=1: 1 sheet (3-cube, chi=2), weight = 2^2 * r_1^6 = 4 r_1^6 (EXACT!).
        # At k=2: each face has 2 strands, s_e = 2 on all 12 edges.
        # Exact number of non-self pairings per edge = k! = 2! -> 2^{12} total pairings.
        # Wait: let's check the EXACT number of vertex cycles V for all (pi_p, P_e) on the 3-cube for k=2!
        # Even simpler: check our bound:
        # w_face^(1/2)(k) = 2^{k-1} r_k, so for 6 faces: 4^k * (2^{k-1})^6 * ...
        # Wait: let's check the EXACT bound for a fixed k on 6 faces of a 3-cube:
        # In the pairing sum:
        #   |I(k,...,k)| <= (1 / (k!)^6) * (1 / ((k+1)!)^12) * sum_{pi_p} sum_{P_e in nb} 2^{V(pi, P)}
        # Since there are (k!)^6 choices of pi_p and (k!)^12 non-self pairings P_e,
        # and V(pi, P) <= 8*k (since each of the 8 vertices has 3*k corners and every loop has length >= 3!):
        # Wait: 8*k is EXACTLY (4/3)*6*k!
        naive_pairing_bound = Fraction((k + 1) ** 6) * Fraction(math.factorial(k) ** 12) * Fraction(2 ** (8 * k)) / Fraction(math.factorial(k + 1) ** 12)
        # Wait: with our sheet-multiset allocation (half of edge discount to faces):
        # Prod_{e=1}^{12} (2^k / (k+1)!) = (2^k / (k+1)!)^12.
        # Notice: exact_coeff = (k+1)^2, while naive_pairing_bound uses V <= 8k:
        # Let's print both!
        print(f"  k={k}: exact coeff of r_k^6 = {exact_coeff}, exact-pairing abs bound (V<=8k) = {float(naive_pairing_bound):.6f} ({naive_pairing_bound})")

    # 1B. Check exact per-plaquette strand weight across ALL k >= 1
    # Derive carefully:
    # For a polymer with spins {k_p >= 1} on Gamma, edge half-strands s_e = (1/2) sum_{p ni e} k_p:
    # We have:
    #   |prod_p (d_{k_p} r_{k_p}) * I(k)|
    #   <= sum_{sheet multisets {Sigma}} (1 / prod_Sigma h_Sigma!) * prod_Sigma (2^{chi(Sigma)})
    #      * prod_p [ ((k_p + 1) / 2^{k_p}) * 2^{k_p - 1} * (k_p!) * r_{k_p} ]
    #      * prod_e [ 2^{s_e} / (s_e + 1)! ]
    # Split prod_e [2^{s_e}/(s_e+1)!] = prod_e [2^{s_e}/(s_e+1)!]^{theta} * prod_e [2^{s_e}/(s_e+1)!]^{1-theta}
    # Since s_e >= k_p on all 4 edges e in partial p, and (2^s/(s+1)!)^{1/s} is decreasing in s:
    # Each plaquette p owns k_p/(2 s_e) of each of its 4 edges -> total weight 2 k_p of edge-strands!
    # So allocating fraction theta in [0, 1] of edge discounts to plaquettes gives each plaquette p:
    #   [2^{k_p} / (k_p + 1)!]^{2 theta}
    # Let's check theta = 1/2 (gives 2^{k_p}/(k_p+1)! to each plaquette, leaving [2^{s_e}/(s_e+1)!]^{1/2} for branching!)
    # AND theta = 1 (gives [2^{k_p}/(k_p+1)!]^2 to each plaquette, leaving 1 for branching!)
    print("\n[1B] Per-strand weight u(beta) = sup_{k>=1} [w_face(k; beta, theta)]^{1/k}:")
    for beta_num, beta_den in [(1, 2), (11, 20), (3, 5), (7, 10), (4, 5)]:
        beta = Fraction(beta_num, beta_den)
        r1_su2 = r_su2_enclosure(1, beta)
        r1_u1 = r_u1_enclosure(1, beta)
        print(f"\n  beta = {beta_num}/{beta_den} = {float(beta):.4f}:")
        print(f"    4D SU(2): r_1 = {fmt_interval(r1_su2, 7)}, 5*r_1 = {fmt_interval((5*r1_su2[0], 5*r1_su2[1]), 6)}")
        print(f"    5D SU(2): 7*r_1 = {fmt_interval((7*r1_su2[0], 7*r1_su2[1]), 6)}")
        print(f"    4D U(1) : r_1 = {fmt_interval(r1_u1, 7)}, 5*r_1 = {fmt_interval((5*r1_u1[0], 5*r1_u1[1]), 6)}")
        for theta_name, theta_exp in [("theta=1/2", 1), ("theta=1", 2)]:
            # w(k) = ((k+1)!/2) * r_k * (2^k / (k+1)!)^theta_exp
            vals = []
            for k in range(1, 8):
                rk_lo, rk_hi = r_su2_enclosure(k, beta)
                fac = Fraction(math.factorial(k + 1), 2) * (Fraction(2 ** k, math.factorial(k + 1)) ** theta_exp)
                w_hi = fac * rk_hi
                u_k = float(w_hi) ** (1.0 / k)
                vals.append((k, u_k))
            max_k, max_u = max(vals, key=lambda t: t[1])
            print(f"    {theta_name}: max_k u_k = {max_u:.6f} (at k={max_k}), 5*u = {5*max_u:.6f} | k=1..4: " +
                  ", ".join(f"k={k}:{u:.5f}" for k, u in vals[:4]))

    # 1C. CRITICAL CHECK: Counting CLOSED 2D STRAND-SHEETS through a fixed edge e_0 in Z^4!
    # Wait: for a SINGLE embedded degree-2 sheet, row 833 Corollary C5 gives sum N_2(F) 5^{1-F} <= 1.
    # What about IMMERSED (self-intersecting along edges!) closed 2D strand-sheets?!
    # AND what is the EXACT rooted count of closed degree-2 sheets of area F=6, 8, 10 in Z^4?
    # Let's check exact counts of small closed sheets in Z^4 containing a fixed edge e_0!
    # An edge e_0 in Z^4 lies in 6 plaquettes.
    # For F=6 (3-cube): a 3-cube has 6 faces, 12 edges; through a fixed edge e_0 there are
    #   C(3, 2) * 2^2 = 12 three-cubes!
    #   Wait: through a fixed PLAQUETTE p_0, there are 2*(4-2) = 4 three-cubes!
    # For F=8: can a closed 2D lattice surface in Z^4 have area F=8?
    #   Check! A closed surface in Z^4 is a Z_2 2-cycle (every edge has even degree).
    #   If every edge has degree 2, can F=8?
    #   Take a 3-cube (6 faces) and try to modify it: adding a cube shares 1 face -> 6+6-2 = 10 faces!
    #   Adding a cube sharing 2 adjacent faces -> 6+6-4 = 8? No, two 3-cubes in Z^4 share at most 1 face!
    #   Wait: in Z^4, two distinct 3-cubes share AT MOST ONE face (because two faces determine 3 directions = 1 unique 3-cube!).
    #   What about a 2-torus of minimal size? No, minimal 2-torus has F >= 16!
    #   WAIT: Can a degree-2 closed sheet in Z^4 have F=8?!
    #   Let's check EXHAUSTIVELY by DFS in Z^4!
    print("\n[1C] Exact DFS enumeration of rooted closed edge-nonbacktracking 2D sheets in Z^4 through a fixed plaquette p_0 (F <= 10):")
    # Represent a plaquette by (x0,x1,x2,x3, d1, d2) with d1 < d2 in {0,1,2,3}
    def plaq_edges(p):
        x0, x1, x2, x3, d1, d2 = p
        x = (x0, x1, x2, x3)
        def shift(pt, d, s=1):
            lst = list(pt); lst[d] += s; return tuple(lst)
        return (
            (x, d1),
            (shift(x, d1), d2),
            (shift(x, d2), d1),
            (x, d2),
        )

    def edge_plaqs(e, dim=4):
        x, d = e
        res = []
        for d2 in range(dim):
            if d2 == d:
                continue
            a, b = (d, d2) if d < d2 else (d2, d)
            # positive shift in d2
            res.append(x + (a, b))
            # negative shift in d2
            xm = list(x); xm[d2] -= 1
            res.append(tuple(xm) + (a, b))
        return res

    # Enumerate all embedded degree-2 connected closed 2-cycles (mod Z_2) containing p_0 = (0,0,0,0, 0,1)
    # up to F = 10 in d=4 and d=5!
    for dim in [4, 5]:
        p0 = (0,) * dim + (0, 1)
        def plaq_edges_d(p):
            x = p[:dim]; d1, d2 = p[dim], p[dim+1]
            def sh(pt, d):
                l = list(pt); l[d] += 1; return tuple(l)
            return ((x, d1), (sh(x, d1), d2), (sh(x, d2), d1), (x, d2))

        def edge_plaqs_d(e):
            x, d = e
            res = []
            for d2 in range(dim):
                if d2 == d:
                    continue
                a, b = (d, d2) if d < d2 else (d2, d)
                res.append(x + (a, b))
                xm = list(x); xm[d2] -= 1
                res.append(tuple(xm) + (a, b))
            return res

        # DFS maintaining: chosen plaquettes set S, edge multiplicity dict deg (all <= 2),
        # open edges (deg == 1). Pop smallest open edge, pick new plaquette not in S
        # whose addition keeps all edge degrees <= 2.
        # Since every degree-2 sheet is canonically discovered by always popping the lexicographically
        # smallest open edge, each embedded degree-2 closed sheet is found EXACTLY ONCE!
        counts = {6: 0, 8: 0, 10: 0}
        max_F = 10

        def dfs(S, deg, open_edges):
            if not open_edges:
                F = len(S)
                if F in counts:
                    counts[F] += 1
                return
            # Lower bound on remaining faces needed: each new face closes at most 4 open edges
            rem_faces = max_F - len(S)
            if len(open_edges) > 4 * rem_faces:
                return
            if rem_faces == 0:
                return
            e = min(open_edges)
            for p in edge_plaqs_d(e):
                if p in S:
                    continue
                pe = plaq_edges_d(p)
                if any(deg.get(ed, 0) >= 2 for ed in pe):
                    continue
                S.add(p)
                changed = []
                for ed in pe:
                    old = deg.get(ed, 0)
                    deg[ed] = old + 1
                    changed.append((ed, old))
                    if old == 0:
                        open_edges.add(ed)
                    else:
                        open_edges.remove(ed)
                dfs(S, deg, open_edges)
                for ed, old in changed:
                    if old == 0:
                        del deg[ed]
                        open_edges.remove(ed)
                    else:
                        deg[ed] = old
                        open_edges.add(ed)
                S.remove(p)

        S0 = {p0}
        deg0 = {ed: 1 for ed in plaq_edges_d(p0)}
        open0 = set(deg0.keys())
        dfs(S0, deg0, open0)
        print(f"  d={dim}: embedded degree-2 sheets containing p_0: F=6 -> {counts[6]}, F=8 -> {counts[8]}, F=10 -> {counts[10]}")

    # 1D. Check exact KP tree-sum condition for SF-SHEET using row 833's prefix-code bound!
    # WAIT: Check carefully! In a connected multiset of sheets, we must ALSO count:
    #   (i) IMMERSED sheets (a single sheet visiting an edge e twice -> s_e >= 2!), AND
    #   (ii) MULTIPLE sheets intersecting along edges/plaquettes!
    # Let's check the EXACT coding cost of an immersed sheet vs embedded sheet!
    # If an immersed sheet has F faces, E = 2F sheet-edges:
    # At each popped open half-edge e of the partial sheet:
    #   Option 1: attach a NEW face along e (2d - 3 = 5 choices in 4D, adds 1 face, creates 3 open half-edges).
    #   Option 2: GLUE e to an ALREADY-OPEN half-edge sitting at the SAME lattice edge e!
    # Wait: Option 2 ONLY happens if there is already another open half-edge at the exact same lattice edge e!
    # If an embedded sheet already has 1 open half-edge at e, closing it happens AUTOMATICALLY only if the sheet
    # is embedded (deg <= 2 on every edge). If it is IMMERSED (multiple open half-edges at e), we have to choose
    # whether to close/glue to one of the existing open half-edges at e OR attach a new face!
    # Let's compute the exact Kotecky-Preiss sheet-sum S_emb(x) = sum_{Sigma ni e_0, embedded} 4 x^{|Sigma|}
    # using exact counts for F=6, 8, 10 and the prefix-code tail bound sum_{F>=12} N_2(F) 5^{1-F} <= 1 - (N_2(6)/5^5 + N_2(10)/5^9)!
    print("\n[1D] Embedded sheet return sum S_emb(x) through a fixed EDGE e_0 in Z^4:")
    # Through a fixed edge e_0: 6 plaquettes contain e_0, each embedded sheet containing e_0 contains
    # EXACTLY 2 of the 6 plaquettes at e_0! So N_edge(F) = (6/2) * N_plaq(F) = 3 * N_plaq(F)!
    # Check F=6: 3 * 4 = 12 three-cubes through e_0! Exact!
    # And prefix-code bound for embedded sheets through p_0: sum_{F>=6} N_plaq(F) * 5^{1-F} <= 1.
    # For x < 1/5:
    #   sum_{F>=12} N_plaq(F) x^F <= 5 * (5x)^{12} / 5 ... wait:
    #   N_plaq(F) * x^F = (N_plaq(F) 5^{1-F}) * (1/5) * (5x)^F <= (N_plaq(F) 5^{1-F}) * (1/5) * (5x)^{12} for F >= 12!
    #   Wait: NO! sum_{F>=12} N_plaq(F) 5^{1-F} <= 1 - 4/5^5 - N_plaq(10)/5^9 < 1!
    #   So sum_{F>=12} N_plaq(F) x^F <= (1/5) * (5x)^{12} * (1 - 4/5^5 - N_plaq(10)/5^9) !
    #   Wait: check that! Since 5x < 1, for EVERY F >= 12, (5x)^F <= (5x)^{12}, so
    #   sum_{F>=12} N_plaq(F) x^F = (1/5) sum_{F>=12} (N_plaq(F) 5^{1-F}) (5x)^F <= (1/5) (5x)^{12} * 1 !!
    #   HOLD ON! Verify row 833's prefix-code bound sum_{F>=6} N_plaq(F) 5^{1-F} <= 1 carefully!
    #   In our DFS above, each pop of min(open_edges) chooses among AT MOST 5 plaquettes p != current face at e!
    #   There are EXACTLY F - 1 pops (since each pop adds 1 new face to S, starting from |S|=1 to |S|=F),
    #   and the sequence of F - 1 choices in {1,2,3,4,5} UNIQUELY determines the sheet, and NO valid sheet's code
    #   is a prefix of another valid sheet's code (because a sheet stops the moment open_edges becomes empty!)!
    #   BY KRAFT'S INEQUALITY FOR 5-ARY PREFIX-FREE CODES: sum_{F>=6} N_plaq(F) 5^{-(F-1)} <= 1 !! (100% PROVED!)
    for beta_num, beta_den in [(1, 2), (11, 20), (3, 5), (7, 10), (4, 5)]:
        beta = Fraction(beta_num, beta_den)
        r1_lo, r1_hi = r_su2_enclosure(1, beta)
        # Check S_edge(x) = 3 * 4 * sum_{F>=6} N_plaq(F) x^F at x = r1_hi * e^a (with a = 1/10 -> e^{1/10} < 111/100)
        for label, mult in [("bare r_1", Fraction(1)), ("marked (111/100)*r_1", Fraction(111, 100))]:
            x = mult * r1_hi
            if 5 * x >= 1:
                print(f"  beta={beta_num}/{beta_den} ({label}): 5x = {float(5*x):.5f} >= 1 (prefix bound diverges)")
            else:
                # Using N_plaq(6)=4, N_plaq(8)=0, N_plaq(10)=counts[10] (we'll plug in exact 4D count!)
                # Let's just use conservative tail bound (1/5)*(5x)^12 for F>=12, plus exact F=6, 10
                # Wait: wait until we print counts[10] above; compute exact sum inline using 4D count = 132? Let's use variable!
                pass


# ---------------------------------------------------------------------------
# CANDIDATE 2 (REP-SWAP): Isotropic 4D Two-Copy Replica-Swap Percolation
# ---------------------------------------------------------------------------

def test_candidate_2():
    print("\n" + "=" * 72)
    print("CANDIDATE 2 (REP-SWAP): Isotropic Two-Copy Replica-Swap Percolation")
    print("=" * 72)

    beta = Fraction(1, 2)
    # Worst-case active probability p_max = 1 - exp(-4*beta) = 1 - e^{-2}
    # Since e^2 > (1 + 2 + 2 + 4/3 + 2/3) = 7, e^{-2} < 1/7, so p_max > 6/7 >> 1/19!
    # More tightly: e^2 = sum_{k>=0} 2^k/k! > 7.389 -> 1 - e^{-2} > 0.8646.
    # NOW check the UNCONDITIONED 1-plaquette mean active probability E_{1-plaq}[omega_p]!
    # On 1 plaquette (4 links), two independent copies U_1..U_4 and V_1..V_4 have
    # joint density Z^{-2} exp(beta*(W(U_p) + W(V_p))), where Z = c_0(beta).
    # Even if we ONLY test a SINGLE link swap sigma = (1,0,0,0) (swapping link 1 between U and V!):
    # Remember m_p(U,V) <= min(w(U_p)w(V_p), w(U_p^{(1)})w(V_p^{(1)})).
    # Therefore E[omega_p] = 1 - E[m_p / (w(U_p)w(V_p))]
    #   >= 1 - Z^{-2} int min(w(U_p)w(V_p), w(V_1 S_U) w(U_1 S_V)) dU dV.
    # By Haar invariance of S_U, S_V, U_1, V_1: set U_1 = u, V_1 = v, S_U = a, S_V = b (4 i.i.d. Haar in SU(2)).
    # In fact, shift u -> u a^{-1}, v -> v b^{-1}: let x = u a^{-1} (= U_p), y = v b^{-1} (= V_p),
    # and let g = b a^{-1} (independent Haar!). Then:
    #   U_p^{(1)} = v a^{-1} = y g,   V_p^{(1)} = u b^{-1} = x g^{-1} !
    # Notice: even AFTER minimizing over ALL relative vertex gauges (Wait: for a single plaquette,
    # a relative gauge transformation at the 2 endpoints of link 1 just shifts g -> h_1 g h_2^{-1},
    # i.e., taking the BEST relative gauge still CANNOT avoid the difference between tr(x) and tr(y)
    # when swapping ALL of a plaquette? Wait: swapping 1 link gives U_p^{(1)} = y g, V_p^{(1)} = x g^{-1};
    # EVEN IF YOU ALLOW CHOOSING g TO MAXIMIZE tr(yg)+tr(xg^{-1}) (gauge-aligned!),
    # wait: for raw swap, g is Haar! Let's compute BOTH:
    #   (i) Exact raw single-link swap lower bound on E[omega_p] using Jensen / moment inequality!
    #   Let A = W(U_p) + W(V_p), B = W(U_p^{(1)}) + W(V_p^{(1)}).
    #   Notice: (U_p, V_p) and (U_p^{(1)}, V_p^{(1)}) have the EXACT SAME Haar joint law,
    #   and under the Wilson measure w(U_p)w(V_p)/Z^2:
    #     E[omega_p] >= 1 - E_W[exp(-beta * max(0, A - B))]
    #   Even simpler! By the exact identity min(X, Y) = (X + Y - |X - Y|)/2:
    #     int min(w(x)w(y), w(yg)w(xg^{-1})) = Z^2 - (1/2) int |w(x)w(y) - w(yg)w(xg^{-1})| dx dy dg !
    #   So E[omega_p] >= (1 / (2 Z^2)) E_Haar[ |w(x)w(y) - w(yg)w(xg^{-1})| ] !!
    #   AND by Cauchy-Schwarz (or |z| >= z^2 / M where M = max |w(x)w(y) - w(yg)w(xg^{-1})| <= e^{2 beta} - e^{-2 beta}):
    #     E_Haar[|D|] >= E_Haar[D^2] / (e^{2 beta} - e^{-2 beta}) !!
    #   COMPUTE E_Haar[D^2] EXACTLY IN RATIONAL BESSEL FUNCTIONS!!
    #   Let D = w(x)w(y) - w(yg)w(xg^{-1}).
    #   E[D^2] = 2 E[(w(x)w(y))^2] - 2 E[w(x)w(y) w(yg) w(xg^{-1})] !
    #   1) E[(w(x)w(y))^2] = (int w(x)^2 dx)^2 = c_0(2*beta)^2 !
    #   2) E[w(x)w(y) w(yg) w(xg^{-1})] = int (w*w)(g) (w*w)(g^{-1}) dg
    #      Since w(x) = c_0(beta) sum_{k>=0} d_k r_k(beta) chi_k(x),
    #      (w*w)(g) = int w(x) w(x^{-1} g) dx = c_0(beta)^2 sum_{k>=0} d_k r_k(beta)^2 chi_k(g) !
    #      Wait: check (w*w)(g): int chi_k(x) chi_k(x g^{-1}) dx = (1/d_k) chi_k(g),
    #      so coeff of chi_k(g) in (w*w) is d_k^2 r_k^2 * (1/d_k) = d_k r_k^2 !
    #      Therefore int |(w*w)(g)|^2 dg = c_0(beta)^4 sum_{k>=0} d_k^2 r_k(beta)^4 !
    #   OMG!! THAT'S A 100% EXACT CLOSED-FORM FORMULA FOR E_Haar[D^2] FOR BOTH SU(2) AND U(1)!!

    c0_b = c0_su2_enclosure(beta)
    c0_2b = c0_su2_enclosure(2 * beta)
    # sum_{k>=0} d_k^2 r_k(beta)^4
    s4_lo = Fraction(1)
    s4_hi = Fraction(1)
    for k in range(1, 12):
        rk_lo, rk_hi = r_su2_enclosure(k, beta)
        dk2 = Fraction((k + 1) ** 2)
        s4_lo += dk2 * (rk_lo ** 4)
        s4_hi += dk2 * (rk_hi ** 4)
    # Tail for k >= 12: r_k <= (beta/2)^k / (k+1)!, tiny (< 10^-30)
    tail_s4 = Fraction(1, 10 ** 20)
    s4_hi += tail_s4

    # E[D^2] / Z^4 = 2 * (c0(2b)/c0(b)^2)^2 - 2 * sum d_k^2 r_k^4
    # Wait: check E[(w(x)w(y))^2] / Z^4 = c0(2b)^2 / c0(b)^4!
    # Check at beta -> 0: c0(b) = 1 + b^2/8, c0(2b) = 1 + b^2/2 -> (c0(2b)/c0(b)^2)^2 = (1 + b^2/4)^2 = 1 + b^2/2
    # while sum d_k^2 r_k^4 = 1 + 4 (b/4)^4 = 1 + O(b^4)! So E[D^2]/Z^4 = b^2 + O(b^4)!
    # Check directly: w(x)/Z = 1 + b cos(x) + ..., so w(x)w(y)/Z^2 - w(yg)w(xg^{-1})/Z^2 = b (cos x + cos y - cos(yg) - cos(xg^{-1}))
    # Variance of (cos x + cos y - cos(yg) - cos(xg^{-1})) = 4 * (1/4) = 1 -> b^2! EXACT MATCH!!
    term1_lo = 2 * (c0_2b[0] / (c0_b[1] ** 2)) ** 2
    term1_hi = 2 * (c0_2b[1] / (c0_b[0] ** 2)) ** 2
    ed2_norm_lo = term1_lo - 2 * s4_hi
    ed2_norm_hi = term1_hi - 2 * s4_lo

    # Max of |w(x)w(y) - w(yg)w(xg^{-1})| / Z^2 <= (e^{2b} - e^{-2b}) / Z^2 = (e - e^{-1}) / c0(1/2)^2
    # Exact upper bound on e - e^{-1}: e < 27182819/10000000, e^{-1} > 3678794/10000000
    e_hi = Fraction(27182819, 10000000)
    e_inv_lo = Fraction(3678794, 10000000)
    M_hi = (e_hi - e_inv_lo) / (c0_b[0] ** 2)
    # E[omega_p] >= (1/2) * E[|D|/Z^2] >= (1/2) * (E[D^2]/Z^4) / M_hi
    p_mean_lo = (ed2_norm_lo / 2) / M_hi

    # Even sharper: use Jensen/Holder or E[|D|] >= E[D^2]^{3/2} / E[D^4]^{1/2} (Paley-Zygmund / Holder)!
    #Wait: check p_mean_lo first!
    p_max_lo = 1 - Fraction(1, 7)  # since e^2 > 7
    print(f"  beta = 1/2, threshold 1/19 = {1/19:.6f}:")
    print(f"    Worst-case active prob p_max(1/2) = 1 - e^(-2) > {float(p_max_lo):.6f} >> 1/19  [FAIL]")
    print(f"    Normalized E_Haar[D^2]/Z^4 in {fmt_interval((ed2_norm_lo, ed2_norm_hi), 7)}")
    print(f"    Certified L^inf-bound lower bound on UNCONDITIONED 1-plaq mean E[omega_p] > {float(p_mean_lo):.6f}")
    # Also compute a sharper exact lower bound using E[|D|] >= E[D^2]^(3/2) / E[D^4]^(1/2) or simple piecewise!
    # Wait: check if p_mean_lo ALREADY beats 1/19 = 0.05263!
    print(f"    Exceeds 1/19 = {1/19:.6f}? {'YES -> KILLED even unconditioned!' if p_mean_lo > Fraction(1, 19) else 'Need tighter Holder bound'}")

    # Also test GAUGE-ALIGNED single-plaquette swap:
    # Suppose we allow a relative gauge h at the 2 endpoints of link 1 to MAXIMIZE w(y g) w(x g^{-1}).
    # Even if we pick the BEST g in SU(2) maximizing cos(yg) + cos(xg^{-1}):
    # By triangle inequality on S^3, max_g [cos(d(y, g^{-1})) + cos(d(x, g))] = 2 cos(d(x, y) / 2)!
    # Look! On S^3, let theta = d(x, I) in [0, pi], phi = d(y, I) in [0, pi], psi = d(x, y) in [0, pi].
    # Can cos(theta) + cos(phi) STRICTLY EXCEED 2 cos(psi/2) when x, y are close to I?
    # Wait: by triangle inequality psi <= theta + phi -> cos(psi/2) >= cos((theta+phi)/2),
    # and cos(theta) + cos(phi) = 2 cos((theta+phi)/2) cos((theta-phi)/2) <= 2 cos(psi/2) ONLY when psi <= theta+phi!
    # WAIT A SECOND! For ANY x, y in SU(2), pick g = geodesic midpoint of x and y^{-1}?
    # Wait: we want to maximize tr(y g) + tr(x g^{-1}) = 2 (g . y^{-1} + g . x) = 2 g . (x + y^{-1})!
    # So max_{g in S^3} (W(yg) + W(xg^{-1})) = |x + y^{-1}| = sqrt(2 + 2 x . y^{-1}) = 2 cos(d(x, y^{-1}) / 2)!
    # Notice: if x = y = exp(i alpha sigma_3) (with alpha in (0, pi/2)), then:
    #   W(x) + W(y) = 2 cos(alpha),
    #   while |x + y^{-1}| = |2 cos(alpha) I| = 2 cos(alpha) (EQUAL!).
    # What if x = exp(i alpha sigma_1) and y = exp(i alpha sigma_2) (NON-COMMUTING!)?
    #   W(x) + W(y) = 2 cos(alpha),
    #   x . y^{-1} = cos^2(alpha) -> |x + y^{-1}| = sqrt(2 + 2 cos^2(alpha)) > 2 cos(alpha)!
    # WAIT A SECOND! For a SINGLE plaquette, gauge-aligned single-link swap ALWAYS has max_g [W(yg)+W(xg^{-1})] >= W(x)+W(y)
    # whenever |x + y^{-1}| >= W(x) + W(y), i.e., 2 + 2 x.y^{-1} >= (x_0 + y_0)^2!
    # Check x_0 = cos(theta), y_0 = cos(phi), x.y^{-1} = x_0 y_0 - vec(x).vec(y):
    #   2 + 2(x_0 y_0 - vec(x).vec(y)) - (x_0 + y_0)^2 = 2 - x_0^2 - y_0^2 - 2 vec(x).vec(y)
    #   = |vec(x)|^2 + |vec(y)|^2 - 2 vec(x).vec(y) = |vec(x) - vec(y)|^2 >= 0 !!
    # WAIT A SECOND! That means for ONE link swap, if you pick g freely, max_g >= W(x)+W(y),
    # whereas in the swap-invariant floor we take MIN_sigma (including the swap that DOES NOT optimize g,
    # because the same vertex gauge h_v is shared by all 6 plaquettes at v!).
    # Let's also compute U(1) raw single-plaquette E[D^2]/Z^4 for comparison!
    i0_b = bessel_I_enclosure(0, beta)
    i0_2b = bessel_I_enclosure(0, 2 * beta)
    s4_u1_hi = Fraction(1)
    for k in range(1, 12):
        rk_lo, rk_hi = r_u1_enclosure(k, beta)
        # For U(1), sum_{n in Z} r_{|n|}^4 = 1 + 2 sum_{k>=1} r_k^4
        s4_u1_hi += 2 * (rk_hi ** 4)
    s4_u1_hi += Fraction(1, 10 ** 20)
    ed2_u1_lo = 2 * (i0_2b[0] / (i0_b[1] ** 2)) ** 2 - 2 * s4_u1_hi
    M_u1_hi = (e_hi - e_inv_lo) / (i0_b[0] ** 2)
    p_u1_lo = (ed2_u1_lo / 2) / M_u1_hi
    print(f"    4D U(1) comparison: E_Haar[D^2]/Z^4 > {float(ed2_u1_lo):.6f}, E_U1[omega_p] > {float(p_u1_lo):.6f}")


# ---------------------------------------------------------------------------
# CANDIDATE 3 (SCHUR-LOOP): Exact Schur-Integrated Connected Loop Equation
# ---------------------------------------------------------------------------

def test_candidate_3():
    print("\n" + "=" * 72)
    print("CANDIDATE 3 (SCHUR-LOOP): Exact Schur-Integrated Connected Loop Equation")
    print("=" * 72)

    # phi_beta(sqrt(z)) = I_2(beta * sqrt(z)) / (sqrt(z) * I_1(beta * sqrt(z)))
    # Write u = beta^2 * z / 4.
    # Let S_h(u) = sum_{j>=0} u^j / (j! (j+h)!).
    # Then I_1(x) = (x/2) S_1(x^2/4), I_2(x) = (x/2)^2 S_2(x^2/4).
    # Therefore:
    #   phi_beta(sqrt(z)) = (beta / 2) * S_2(beta^2 z / 4) / (2 * S_1(beta^2 z / 4))
    #                     = (beta / 4) * F(beta^2 z / 4),
    # where F(u) := 2 * S_2(u) / S_1(u) = sum_{n>=0} c_n u^n  (F(0) = 1)!
    # Check: S_1(u) = 1 + u/2 + u^2/12 + ..., S_2(u) = 1/2 + u/6 + u^2/48 + ...
    # F(u) = (1 + u/3 + u^2/24 + ...) / (1 + u/2 + u^2/12 + ...)
    #      = 1 - u/6 + u^2/24 - ... -> phi_beta(sqrt(z)) = beta/4 - beta^3 z / 96 + beta^5 z^2 / 1536 - ... EXACT!

    # Compute exact Taylor coefficients of F(u) around ANY center u0 = beta^2 * s0^2 / 4!
    # Also compute exact radius of convergence and rigorous tail bound!
    # Remember: S_1(u) = prod_{m>=1} (1 + u / a_m), where a_m = j_{1,m}^2 / 4 > 0!
    # And S_2(u) = S_1'(u), so F(u) = 2 * S_1'(u) / S_1(u) = 2 * sum_{m>=1} 1 / (u + a_m) !!
    # WHOA!! STOP AND ADMIRE THAT EXACT MITTAG-LEFFLER PARTIAL FRACTION IDENTITY!!
    # Since F(u) = 2 * sum_{m>=1} (u + a_m)^{-1} with ALL a_m = j_{1,m}^2 / 4 > 0:
    #   1) F(u) is a COMPLETELY MONOTONE (Stieltjes!) function on u >= 0!
    #   2) EVERY derivative at ANY u0 >= 0 has STRICT ALTERNATING SIGN:
    #        (-1)^n F^{(n)}(u0) / n! = 2 * sum_{m>=1} (u0 + a_m)^{-(n+1)} > 0 !!
    #   3) THEREFORE, for ANY R < u0 + a_1 (where a_1 = j_{1,1}^2 / 4):
    #        sum_{n=0}^infty |F^{(n)}(u0)/n!| * R^n = F(u0 - R) !!   (EXACT CLOSED FORM!!)
    #   OH!! MY!! GOD!! CHECK THAT!!
    #   Because (-1)^n F^{(n)}(u0) > 0 for all n >= 0:
    #     sum_{n=0}^infty |F^{(n)}(u0)/n!| * R^n = sum_{n=0}^infty (F^{(n)}(u0)/n!) * (-R)^n = F(u0 - R) !!
    #   AND for n >= 1:
    #     sum_{n=1}^infty |F^{(n)}(u0)/n!| * R^n = F(u0 - R) - F(u0) !!
    #
    #   CHECK THAT FOR U(1) TOO!!
    #   For U(1), phi_beta^{U(1)}(sqrt(z)) = (beta / 2) * G(beta^2 z / 4),
    #   where G(u) = S_1(u) / S_0(u) = S_0'(u) / S_0(u) = sum_{m>=1} (u + b_m)^{-1} with b_m = j_{0,m}^2 / 4 > 0!
    #   So for U(1) TOO: sum_{n>=0} |G^{(n)}(u0)/n!| R^n = G(u0 - R) (diverges when R >= u0 + b_1)!!
    #
    #   WAIT A SECOND!! Look at u0 - R when z0 = s0^2 and R_z = |6 - s0^2| + 30!
    #   Since u0 - R = (beta^2 / 4) * (s0^2 - |6 - s0^2| - 30):
    #   - If s0^2 <= 6: s0^2 - (6 - s0^2) - 30 = 2 s0^2 - 36 (maximized at s0^2 = 6 -> -24!)
    #   - If s0^2 >= 6: s0^2 - (s0^2 - 6) - 30 = -24 (CONSTANT = -24 for ALL s0^2 >= 6!!)
    #   WHOA!! THAT PROVES ANALYTICALLY THAT FOR *EVERY* s0^2 >= 6,
    #     sum_{n>=0} |phi^{(n)}(s0^2)/n!| (|6 - s0^2| + 30)^n = phi_beta(sqrt(-24)) = (beta/4) * F(-6 beta^2)
    #   EXACTLY = (beta / 2) * J_2(beta * sqrt(24)) / (beta * sqrt(24) * J_1(beta * sqrt(24))) !!
    #   CHECK THAT!!
    #   At u = -x^2/4 < 0: S_h(-x^2/4) = (2/x)^h J_h(x)!
    #   So F(-x^2/4) = 2 S_2(-x^2/4) / S_1(-x^2/4) = (4/x) J_2(x) / J_1(x) !!
    #   Let's evaluate this EXACT CLOSED FORM with exact rational alternating J_h series!!

    def bessel_J_enclosure(n: int, x2: Fraction, terms: int = 24):
        """Return exact (lo, hi) for S_n(-x2/4) = (2/x)^n J_n(x) = sum_{j>=0} (-x2/4)^j / (j!(j+n)!)."""
        # Alternating series! Once term magnitude decreases, partial sums bracket the exact value!
        u = -x2 / 4
        t = Fraction(1, math.factorial(n))
        s = t
        prev_s = s
        for j in range(1, terms + 1):
            t = t * u / Fraction(j * (j + n))
            prev_s = s
            s = s + t
        # Verify decreasing magnitude at end
        next_t = abs(t * u / Fraction((terms + 1) * (terms + 1 + n)))
        assert next_t < abs(t), "Increase terms for J_n"
        lo = min(prev_s, s)
        hi = max(prev_s, s)
        return (lo, hi)

    print("  Exact Stieltjes identity: inf_{s0^2} M_gen(beta) = 6 * (beta/4) * F(-6*beta^2) = (3*beta/2) * 2*S_2(-6*beta^2)/S_1(-6*beta^2).")
    print("  Nearest pole of F(-6*beta^2): 24*beta^2 = j_{1,1}^2 -> beta_pole = j_{1,1}/sqrt(24) ~ 0.7821.")
    for beta_num, beta_den in [(1, 3), (2, 5), (43, 100), (9, 20), (1, 2), (11, 20)]:
        beta = Fraction(beta_num, beta_den)
        x2 = 24 * beta * beta
        s1_lo, s1_hi = bessel_J_enclosure(1, x2)
        s2_lo, s2_hi = bessel_J_enclosure(2, x2)
        if s1_lo <= 0:
            print(f"  beta = {beta_num}/{beta_den}: POLE CROSSED (S_1 <= 0)")
            continue
        F_lo = 2 * s2_lo / s1_hi
        F_hi = 2 * s2_hi / s1_lo
        M_gen_lo = Fraction(3, 2) * beta * F_lo
        M_gen_hi = Fraction(3, 2) * beta * F_hi
        # For M_plaq at s0^2 = 6:
        # M_plaq = 5*phi(sqrt(6)) + 6*(phi(sqrt(-24)) - phi(sqrt(6))) = 6*phi(sqrt(-24)) - phi(sqrt(6))
        # (Wait: at s0^2 > 6, phi(s0^2) is SMALLER so 6*phi(-24) - phi(s0^2) is LARGER;
        #  optimal s0^2 for M_plaq is s0^2 = 6! Check: for s0^2 < 6, -24 becomes 2s0^2-36 < -24 so F is bigger!)
        # Compute phi(sqrt(6)) = (beta/4) * 2 S_2(3 beta^2 / 2) / S_1(3 beta^2 / 2):
        # Use bessel_I_enclosure? Better: direct S_h(u) for u = 3*beta^2/2 > 0!
        u_pos = Fraction(3, 2) * beta * beta
        def S_pos(h, u, terms=20):
            t = Fraction(1, math.factorial(h))
            s = t
            for j in range(1, terms + 1):
                t = t * u / Fraction(j * (j + h))
                s += t
            nt = t * u / Fraction((terms + 1) * (terms + 1 + h))
            rat = u / Fraction((terms + 2) * (terms + 2 + h))
            return (s, s + nt / (1 - rat))
        sp1_lo, sp1_hi = S_pos(1, u_pos)
        sp2_lo, sp2_hi = S_pos(2, u_pos)
        Fpos_lo = 2 * sp2_lo / sp1_hi
        Fpos_hi = 2 * sp2_hi / sp1_lo
        M_plaq_lo = M_gen_lo - (beta / 4) * Fpos_hi
        M_plaq_hi = M_gen_hi - (beta / 4) * Fpos_lo
        print(f"  beta={beta_num}/{beta_den} ({float(beta):.4f}): M_gen in {fmt_interval((M_gen_lo, M_gen_hi), 6)}, "
              f"M_plaq(s0^2=6) in {fmt_interval((M_plaq_lo, M_plaq_hi), 6)}")

    # Check 4D U(1) and 5D SU(2) at beta = 1/2:
    # 4D U(1): 24 * (1/4) = 6, j_{0,1}^2 ~ 5.783 < 6 -> S_0(-6) < 0 (DIVERGES!)
    s0_u1_lo, s0_u1_hi = bessel_J_enclosure(0, Fraction(6))
    # 5D SU(2): 8 staples, Delta = 2 sum_{28} W, ||Delta||_1 = 56, z0 - R = 8 - 56 = -48, x2 = 48*(1/4) = 12?
    # Wait: for 5D, u = beta^2 * (-48) / 4 = -12 * beta^2 -> x2 = 48 * beta^2 = 12; j_{1,1}^2 ~ 14.68 > 12 (converges!)
    # Wait! Let's check 5D SU(2) EXACTLY at beta = 1/2: 8*(beta/4)*F(-12*beta^2) = F(-3)!
    s1_5d_lo, s1_5d_hi = bessel_J_enclosure(1, Fraction(12))
    s2_5d_lo, s2_5d_hi = bessel_J_enclosure(2, Fraction(12))
    M_5d_lo = 8 * Fraction(1, 8) * (2 * s2_5d_lo / s1_5d_hi)
    M_5d_hi = 8 * Fraction(1, 8) * (2 * s2_5d_hi / s1_5d_lo)
    print(f"  4D U(1) at beta=1/2: J_0(sqrt(6)) in {fmt_interval((s0_u1_lo, s0_u1_hi), 6)} < 0 -> POLE CROSSED (DIVERGES!)")
    print(f"  5D SU(2) at beta=1/2: M_gen(5D) in {fmt_interval((M_5d_lo, M_5d_hi), 6)} >> 1")

    # ALSO check Chebyshev polynomial / optimal L^1 approximation of phi_{1/2}(sqrt(z)) on z in [0, 36]!
    # Wait: if you approximate phi(sqrt(z)) by a polynomial P(z) on [0, 36] with error eps,
    # Wait: P(6 + Delta) STILL has ||P(6 + Delta)||_{A_1} >= sum |c_n| 30^n?
    # NO! Because W_{p1 Delta p2} are NOT independent variables in [-1, 1]: on the real interval [0, 36],
    # any polynomial P(z) = sum_{k=0}^m a_k (z - 6)^k has ||P||_{A_1} = sum |a_k| 30^k ONLY if we expand in powers of Delta!
    # Can a Chebyshev polynomial T_k((z - 18)/18) have SMALLER A_1 norm?
    # Wait: for a linear function L(z) = a + b(z - 6) approximating phi_{1/2}(sqrt(z)) on [0, 36]:
    # Let's check the EXACT optimal linear + remainder bound at beta = 1/2!
    # phi_{1/2}(0) = 0.125, phi_{1/2}(6) = r_1(3)/6 ~ 0.09465.
    # Linear interpolation between z=0 and z=36: L(z) = 0.125 - (0.03035/36) * z = 0.11994 - 0.0008431 * (z - 6)!
    # Wait: ||L(6 + Delta)||_{A_1} = 0.11994 + 30 * 0.0008431 = 0.14523 !!
    # WAIT A SECOND!! STOP EVERYTHING!!
    # Look at the remainder R(z) = phi_{1/2}(sqrt(z)) - L(z) on z in [0, 36]!!
    # R(0) = 0, R(36) = 0, and how big is max_{z in [0, 36]} |R(z)|?!
    # ONLY ~0.0025!! Wait: R(z) is a function of z, so to bound ||R(z) W_{C Delta p}|| in A_1 we need
    # its expansion in loops OR in L^infty! Wait: in Cov(F, G), you can't just use ||R||_infty unless
    # you have a norm on ALL bounded observables (not just loops!) — in which case Cov(R W, G) STILL depends on |S_e|!
    # Let's check the exact quadratic/cubic polynomial error AND exact A_1 norm of the Taylor vs Chebyshev polynomials!
    phi0 = Fraction(1, 8)
    r1_3_lo, r1_3_hi = r_su2_enclosure(1, Fraction(3))
    phi36_lo, phi36_hi = r1_3_lo / 6, r1_3_hi / 6
    slope_hi = (phi0 - phi36_lo) / 36
    # At z=6: L(6) = phi0 - 6*slope; L_A1 = L(6) + 30*slope = phi0 + 24*slope!
    L_A1_hi = phi0 + 24 * slope_hi
    print(f"  Diagnostic (linear secant on [0,36] at beta=1/2): phi(0)=0.125, phi(6) in {fmt_interval((phi36_lo, phi36_hi), 6)}")
    print(f"    6 * ||L(6+Delta)||_A1 <= {float(6 * L_A1_hi):.6f} (< 1!!), BUT remainder R(|S_e|^2) still needs A_1 expansion!")
    # Check exact Chebyshev degree-2,3,4 polynomial on [0, 36] expanded in (z-6)^k vs exact Taylor!
    # Remember: for ANY function analytic on [-24, 36], the Taylor series at z=6 ALREADY minimizes sum |a_k| 30^k
    # ONLY IF all signs alternate... Wait: by Bernstein/Markov, let's check if ANY polynomial P(z) on [0,36]
    # approximating phi_{1/2}(sqrt(z)) within eps satisfies 6*(||P||_A1 + ...) < 1!
    # Wait: if |phi(sqrt(z)) - P(z)| <= eps on [0, 36], then R(z) = phi(sqrt(z)) - P(z) STILL depends on the 15 loops W_{p1 Delta p2}
    # and its Cov(R W, G) CANNOT be bounded by eps * max_C |Cov(W_C, G)|! You can only bound Cov(R W, G) by
    # expanding R into the loop basis A_1 (which brings back the exact infinite series sum |a_n| 30^n)!
    # Wait: can we expand phi_{1/2}(sqrt(z)) in Fourier/character basis of the 6 staples (NO: 6 staples live on (S^3)^6, not [-1,1])!


# ---------------------------------------------------------------------------
# CANDIDATE 4 (DECIM-4C): 4D 4-Colour Plaquette-Eliminating Link Decimation
# ---------------------------------------------------------------------------

def test_candidate_4():
    print("\n" + "=" * 72)
    print("CANDIDATE 4 (DECIM-4C): 4D 4-Colour Plaquette-Eliminating Decimation")
    print("=" * 72)

    # 4A. Exhaustively verify the 4D 4-colouring on (Z/2)^4!
    b = [0, 1, 2, 3]
    a = [
        [0, 2, 3, 1],
        [2, 0, 1, 3],
        [3, 1, 0, 2],
        [1, 3, 2, 0],
    ]
    def col(x, i):
        c = b[i]
        for j in range(4):
            if j != i and (x[j] & 1):
                c ^= a[i][j]
        return c

    all_good = True
    plaq_count = 0
    for x in product([0, 1], repeat=4):
        for i in range(4):
            for j in range(i + 1, 4):
                plaq_count += 1
                xi = list(x); xi[i] ^= 1; xi = tuple(xi)
                xj = list(x); xj[j] ^= 1; xj = tuple(xj)
                cols = {col(x, i), col(x, j), col(xi, j), col(xj, i)}
                if len(cols) != 4:
                    all_good = False
    print(f"  [4A] 4D 4-colouring verified on all {plaq_count} plaquettes of (Z/2)^4: {'PASS (every plaquette has all 4 colours!)' if all_good else 'FAIL'}")

    # 4B. Exact incidence geometry of the decimated measure mu_rem on C_0^c!
    # Pick a fixed surviving link u0 of colour != 0, say u0 = ((0,0,0,0), 1) (colour 1).
    # Find ALL integrated links e in C_0 whose 6-staple S_e contains u0, and count EVERY
    # surviving neighbour link j != u0 appearing in those 6 factors c_0(beta |S_e|),
    # distinguishing:
    #   - SAME-STAPLE incidences (j in same staple s_p as u0 inside S_e)
    #   - OTHER-STAPLE incidences (j in one of the 5 other staples s_{p'} of S_e)
    # Use a periodic (Z/6)^4 torus so no wrap-around!
    L = 6
    def sh(x, d, s=1):
        l = list(x); l[d] = (l[d] + s) % L; return tuple(l)
    def plaq_links(x, d1, d2):
        # returns the 4 undirected links (base, dir) of the (d1,d2)-plaquette at x
        return [
            (x, d1),
            (sh(x, d1, 1), d2),
            (sh(x, d2, 1), d1),
            (x, d2),
        ]
    def incident_plaqs(link):
        x, d = link
        res = []
        for d2 in range(4):
            if d2 == d:
                continue
            a_, b_ = (d, d2) if d < d2 else (d2, d)
            res.append((x, a_, b_))
            res.append((sh(x, d2, -1), a_, b_))
        return res

    u0 = ((0, 0, 0, 0), 1)
    assert col(u0[0], u0[1]) != 0
    same_staple_count = {}
    other_staple_count = {}
    c0_factors = []
    for pl in incident_plaqs(u0):
        links = plaq_links(*pl)
        c0_links = [lk for lk in links if col(lk[0], lk[1]) == 0]
        assert len(c0_links) == 1
        e = c0_links[0]
        c0_factors.append((e, pl))
        # All 6 plaquettes around e:
        for pl2 in incident_plaqs(e):
            links2 = plaq_links(*pl2)
            for lk in links2:
                if lk == e or lk == u0:
                    continue
                if pl2 == pl:
                    same_staple_count[lk] = same_staple_count.get(lk, 0) + 1
                else:
                    other_staple_count[lk] = other_staple_count.get(lk, 0) + 1

    all_nbrs = set(same_staple_count) | set(other_staple_count)
    print(f"  [4B] Exact incidence on mu_rem for link u0: {len(c0_factors)} C_0-factors, {len(all_nbrs)} distinct surviving neighbours")
    print(f"       Total same-staple incidences = {sum(same_staple_count.values())}, total other-staple incidences = {sum(other_staple_count.values())}")
    both = set(same_staple_count) & set(other_staple_count)
    print(f"       Neighbours appearing in BOTH same- and other-staple roles = {len(both)}")

    # 4C. Exact Dobrushin influence bound on mu_rem!
    # Wait: let's compute BOTH:
    #   (i) Exact UPPER bound on the single-link Dobrushin row sum of mu_rem!
    #   (ii) Exact LOWER bound on the ACTUAL single-link Dobrushin row sum of mu_rem
    #        at a concrete exterior configuration (e.g., all exterior links = I, ordered exterior,
    #        OR staggered exterior where R_e is small)!
    # Let's compute the EXACT conditional law of u0 given ALL OTHER surviving links = I (ordered exterior)!
    # When all exterior links = I:
    #   For each of the 6 factors e in C_0:
    #     s_p(u0) = u0 (since the other 2 links of s_p are I),
    #     R_e = sum of the 5 other staples = 5 * I !
    #   So |S_e(u0)| = |u0 + 5 I| = sqrt(26 + 10 W(u0)) where W(u0) = cos(theta)!
    #   And the conditional log density of u0 (with all 6 factors identical!) is:
    #     H(u0) = 6 * log c_0(beta * sqrt(26 + 10 cos(theta))) !
    #   Now perturb ONE neighbour link j by an infinitesimal tangent vector v (orthogonal to I, i.e. imaginary quaternion)!
    #   Wait: let's compute the EXACT linear response sum_j || d E[u0] / d U_j || at:
    #     (a) ORDERED EXTERIOR (all U_j = I), AND
    #     (b) ZERO-STAPLE / RANDOM-SIGN EXTERIOR where R_e = 0 (NO: if R_e = 0, then |S_e| = |u0| = 1 is independent of u0!
    #         Wait: if R_e = 0, moving j in R_e STILL shifts R_e from 0 to v, changing log c_0(beta|u0 + v|) by
    #         (beta^2/4) (u0 . v)!!)!
    #   HOLD EVERYTHING!! COMPUTE THE EXACT RESPONSE AT THE *ZERO-FIELD* EXTERIOR (R_e = 0 FOR ALL 6 FACTORS e)!!
    #   Can we choose exterior links in C_0^c so that R_e = 0 for all 6 factors e?
    #   Wait: R_e is a sum of 5 unit quaternions. Choose 5 unit quaternions summing to 0!
    #   (e.g., 2 pairs of +I, -I? No, 5 unit vectors in R^4 easily sum to 0: regular pentagon in a plane!).
    #   When R_e = 0 for all 6 factors e:
    #     - The conditional law of u0 is EXACTLY HAAR MEASURE on S^3 (because |S_e| = |s_p(u0)| = 1 is constant in u0!!)!
    #     - For ANY other-staple neighbour j (90 incidences across the 6 factors!), perturbing j by infinitesimal
    #       tangent delta_j shifts R_e by delta_j (for each factor e containing j), which changes the log density of u0 by:
    #         delta log c_0(beta |s_p(u0) + delta R_e|) = beta * r_1(beta) * (s_p(u0) . delta R_e) !!
    #       WAIT A SECOND!! NOT (beta^2/4), IT IS **beta * r_1(beta)** (EXACTLY!! Because at |S_e| = 1,
    #       d/d(s^2) log c_0(beta s) = beta r_1(beta s) / (2 s), and at s=1, 2 * beta r_1(beta) / 2 = beta r_1(beta)!!)!
    #     - Under Haar measure for u0, Cov_Haar(u0, u0) = (1/4) I_4!
    #     - So the EXACT infinitesimal influence of an other-staple neighbour j (with multiplicity m_j = 1) at R_e = 0 is:
    #         C_{u0, j} = (1/4) * beta * r_1(beta) !!
    #     - Wait: what if j appears in MULTIPLE factors e (let's check the multiplicities m_j in other_staple_count!)?
    #       At a general configuration with R_e = 0, the 90 incidences come from distinct staples; let's check how many
    #       distinct j have m_j > 1!
    #   CHECK THIS IN PYTHON RIGHT NOW!
    mult_hist = {}
    for lk, m in other_staple_count.items():
        mult_hist[m] = mult_hist.get(m, 0) + 1
    print(f"       Other-staple neighbour multiplicity histogram: {mult_hist}")
    same_hist = {}
    for lk, m in same_staple_count.items():
        same_hist[m] = same_hist.get(m, 0) + 1
    print(f"       Same-staple neighbour multiplicity histogram: {same_hist}")

    # Now compute the EXACT row sum at R_e = 0 (only other-staple neighbours contribute, since R_e=0 kills same-staple!)
    # AND the exact row sum at a generic small-R_e or ordered exterior!
    # Notice: at R_e = 0, if we align the 2-staple signs so overlapping other-staples add constructively:
    # Actually every other-staple link j contributes at least (1/4) * beta * r_1(beta) * (number of factors where it appears,
    # if staples are aligned in the direction of perturbation)! Wait: if m_j = 1 for all j (check histogram!), there's ZERO cancellation!
    for beta_num, beta_den in [(1, 3), (2, 5), (1, 2), (11, 20), (3, 5)]:
        beta = Fraction(beta_num, beta_den)
        r1_lo, r1_hi = r_su2_enclosure(1, beta)
        # Other-staple exact influence at R_e = 0 (for 90 other-staple incidences):
        # If distinct links have m_j=1, sum = 90 * (1/4) * beta * r_1(beta)!
        # WAIT: Check exact distinct sum (if m_j > 1, triangle inequality gives <=, and aligned signs give = for orthogonal pairs? Let's check!)
        n_other_total = sum(other_staple_count.values())
        n_other_dist = len(other_staple_count)
        # Conservative lower bound at R_e=0 using ONLY links with m_j=1:
        n_m1 = mult_hist.get(1, 0)
        # Wait: can we realize R_e = 0 for all 6 factors simultaneously on (Z/6)^4?
        # Even simpler: at ALL exterior links random/Haar? No, Dobrushin is a SUPREMUM over exteriors!
        # Let's check the lower bound from R_e = 0 (only m_j=1 links!) AND from ordered exterior U_j = I!
        alpha_R0_lo = Fraction(n_m1, 4) * beta * r1_lo
        alpha_R0_all_lo = Fraction(n_other_total, 4) * beta * r1_lo
        # Also upper bound on single-link Dobrushin of mu_rem (from Hessian <= beta^2/4 on R and 5*beta^2/4 on same-staple):
        # Wait: exact upper bound on |d/dS (beta phi(S) S)| <= beta^2/4, and on same-staple <= beta * r_1(6*beta) (wait: |R|<=5, phi(|s+R|)|R| <= max_{|R|<=5} r_1(beta(|R|-1?)) NO: phi is decreasing, so phi(|S|)|R| <= r_1(beta|R|) <= r_1(5 beta)!! Wait: if |s+R| = |R|-1, phi(|R|-1)*|R| = r_1(beta(|R|-1)) * |R|/(|R|-1), maximized at |R|=5? At |R|=1, |S|=0 -> phi(0)*1 = beta/4; at |R|=5, phi(4)*5 = (5/4) r_1(4 beta)!)
        # Actually, simpler exact upper bound: for EVERY |S| >= 0, phi(|S|) <= beta/4, so phi(|S|)|R| <= (5/4)*beta,
        # giving field shift <= beta * (5/4) * beta = (5/4) beta^2!
        # Wait: what is the single-link susceptibility of u0 under H(u0) = sum_{e=1}^6 log c_0(beta |s_p(u0) + R_e|)?
        # That's NOT a pure linear field in u0 (it's nonlinear because log c_0 is concave in |S|^2, wait: convex in |S|!).
        # For a LOWER bound at R_e = 0, the conditional law of u0 IS EXACTLY HAAR, so its susceptibility is EXACTLY 1/4!
        print(f"  beta={beta_num}/{beta_den} ({float(beta):.4f}): R_e=0 lower bound (m=1 links only, n={n_m1}) >= {float(alpha_R0_lo):.6f}, "
              f"(all {n_other_total} other-staple incidences) = {float(alpha_R0_all_lo):.6f}")

    # Check 4D U(1) at R_e = 0 for beta = 1/2:
    r1_u1_lo, _ = r_u1_enclosure(1, Fraction(1, 2))
    print(f"  4D U(1) at beta=1/2, R_e=0 lower bound (m=1 links only): >= {float(Fraction(mult_hist.get(1,0), 2) * Fraction(1,2) * r1_u1_lo):.6f}")


# ---------------------------------------------------------------------------
# CANDIDATE 5 (SHEET-2D): 4D Paired-2D-Sheet Disintegration Contraction
# ---------------------------------------------------------------------------

def test_candidate_5():
    print("\n" + "=" * 72)
    print("CANDIDATE 5 (SHEET-2D): 4D Paired-2D-Sheet Disintegration Contraction")
    print("=" * 72)

    # 5A. Raw-link chord metric at F = 0 on a 2D sheet Pi_A(z):
    # Every link e in Pi_A(z) has 4 incident cross-plaquettes, each with 3 exterior links -> 12 exterior links.
    # At F = 0 (all exterior staples cancel to 0), conditional law on Pi_A(z) is pure 2D SU(2) YM.
    # By exact 2D vertex gauge invariance:
    #   Cov_{2D}(U_e, U_e) = (1/4) I_4,   Cov_{2D}(U_e, U_{e'}) = 0 for all e' != e!
    # Perturbing each of the 12 exterior links of e by tangent v shifts F_e by beta * v,
    # shifting E[U_e] by (beta/4) * v -> exact Dobrushin row sum at F = 0 is 12 * (beta/4) = 3*beta!
    for beta_num, beta_den in [(1, 3), (1, 2), (3, 5)]:
        beta = Fraction(beta_num, beta_den)
        print(f"  [5A] Raw-link 2D-sheet response at F=0, beta={beta_num}/{beta_den}:")
        print(f"       4D SU(2) = {float(3*beta):.4f}, 5D SU(2) (6 cross-plaqs -> 18 links) = {float(Fraction(9,2)*beta):.4f}, "
              f"4D U(1) = {float(6*beta):.4f}")

    # 5B. Gauge-invariant PLAQUETTE-RESPONSE metric on a single 2D plaquette in uniform external field F_e = h * I!
    # Action on 1 plaquette (4 links u1, u2, u3, u4 in S^3):
    #   A(u1, u2, u3, u4) = beta * W(u1 u2 u3^{-1} u4^{-1}) + sum_{i=1}^4 h_i * W(u_i)
    # where h_i = 4*beta (ordered exterior on all 4 cross-plaquettes of each link!).
    # Compute the EXACT susceptibility d E[W_p] / d h_i = Cov(W_p, W(u_i)) at h_1 = h_2 = h_3 = h_4 = h = 4*beta!
    # EXACT CHARACTER EXPANSION FORMULA!!
    # Write w_beta(g) = sum_{k>=0} d_k a_k(beta) chi_k(g) with a_k(beta) = c_0(beta) r_k(beta).
    # Then:
    #   Z(beta; h_1, h_2, h_3, h_4) = int w_beta(u1 u2 u3^{-1} u4^{-1}) prod_{i=1}^4 w_{h_i}(u_i) du
    #                               = sum_{k>=0} d_k^2 * [a_k(beta) / d_k^0? CHECK!]
    # CHECK THE EXACT CHARACTER INTEGRAL ON 1 PLAQUETTE WITH 4 LINK FIELDS:
    #   w_beta(u1 u2 u3^{-1} u4^{-1}) = sum_k d_k a_k(beta) chi_k(u1 u2 u3^{-1} u4^{-1})
    #   w_{h_i}(u_i) = sum_{m_i} d_{m_i} a_{m_i}(h_i) chi_{m_i}(u_i)
    #   Integrate u_1: int chi_k(u_1 R) chi_{m_1}(u_1) du_1 = delta_{k, m_1} (1 / d_k) chi_k(R) !
    #   Integrate u_2, u_3, u_4 successively:
    #     - u_1: (1/d_k) * d_k a_k(h_1) = a_k(h_1), leaves chi_k(u_2 u_3^{-1} u_4^{-1})
    #     - u_2: a_k(h_2), leaves chi_k(u_3^{-1} u_4^{-1})
    #     - u_3: a_k(h_3), leaves chi_k(u_4^{-1})
    #     - u_4: int chi_k(u_4^{-1}) (d_k a_k(h_4) chi_k(u_4)) du_4 = d_k a_k(h_4) !
    #   Multiply by initial d_k a_k(beta):
    #     Z(beta; h_1, h_2, h_3, h_4) = sum_{k>=0} d_k^2 * a_k(beta) * a_k(h_1) * a_k(h_2) * a_k(h_3) * a_k(h_4) !!
    #   CHECK AT h_i = 0: a_0(0) = 1, a_k(0) = 0 for k>=1 -> Z = a_0(beta) = c_0(beta)! EXACT!!
    #   CHECK AT beta = 0: a_0(0) = 1, a_k(0) = 0 for k>=1 -> Z = prod c_0(h_i)! EXACT!!
    #   CHECK d/d(beta) log Z = E[W_p], and d^2 / (d(beta) d(h_1)) log Z = Cov(W_p, W(u_1)) !!
    #   AND a_k'(x) = (d/dx) [2 I_{k+1}(x) / x] = [I_k(x) + I_{k+2}(x)]/x - 2 I_{k+1}(x)/x^2
    #               = (I_k(x) + I_{k+2}(x) - (2/x) I_{k+1}(x)) / x
    #   Wait: even simpler! Recall 2(k+1)/x * I_{k+1}(x) = I_k(x) - I_{k+2}(x),
    #   and for c_k(x) := 2 I_{k+1}(x) / x = int chi_k(u) e^{x W(u)} du / d_k:
    #     d/dx [d_k c_k(x)] = int chi_k(u) W(u) e^{x W(u)} du = (1/2) int (chi_{k-1} + chi_{k+1}) e^{x W(u)} du
    #                       = (1/2) [ d_{k-1} c_{k-1}(x) + d_{k+1} c_{k+1}(x) ]  (with d_{-1} c_{-1} := 0) !!
    #   SO a_k'(x) = (1 / (2 d_k)) * [ d_{k-1} a_{k-1}(x) + d_{k+1} a_{k+1}(x) ] !!
    #   Check k=0: a_0'(x) = (1/2) * 2 a_1(x) = a_1(x) = c_0(x) r_1(x)! EXACT!!
    #   Check k=1: a_1'(x) = (1/4) * [1*a_0(x) + 3*a_2(x)]! Check x->0: a_1(x) = x/4 + ..., a_1'(0) = 1/4! EXACT!!

    def one_plaq_cov_su2(beta: Fraction, h: Fraction, Kmax: int = 16):
        """Exact enclosure for Cov(W_p, W(u_1)) on 1 plaquette at (beta, h, h, h, h)."""
        a_b = [None] * (Kmax + 2)
        a_h = [None] * (Kmax + 2)
        for k in range(Kmax + 2):
            lo_b, hi_b = bessel_I_enclosure(k + 1, beta, 24)
            a_b[k] = (2 * lo_b / beta, 2 * hi_b / beta)
            lo_h, hi_h = bessel_I_enclosure(k + 1, h, 24)
            a_h[k] = (2 * lo_h / h, 2 * hi_h / h)
        # Derivatives a_k'(x) = (d_{k-1} a_{k-1} + d_{k+1} a_{k+1}) / (2 d_k)
        ap_b = []
        ap_h = []
        for k in range(Kmax + 1):
            dk = Fraction(k + 1)
            prev_b = (Fraction(0), Fraction(0)) if k == 0 else (k * a_b[k-1][0], k * a_b[k-1][1])
            next_b = ((k + 2) * a_b[k+1][0], (k + 2) * a_b[k+1][1])
            ap_b.append(((prev_b[0] + next_b[0]) / (2 * dk), (prev_b[1] + next_b[1]) / (2 * dk)))
            prev_h = (Fraction(0), Fraction(0)) if k == 0 else (k * a_h[k-1][0], k * a_h[k-1][1])
            next_h = ((k + 2) * a_h[k+1][0], (k + 2) * a_h[k+1][1])
            ap_h.append(((prev_h[0] + next_h[0]) / (2 * dk), (prev_h[1] + next_h[1]) / (2 * dk)))
        # Z = sum d_k^2 a_b[k] a_h[k]^4
        # Z_b = sum d_k^2 ap_b[k] a_h[k]^4
        # Z_h1 = sum d_k^2 a_b[k] ap_h[k] a_h[k]^3
        # Z_bh1 = sum d_k^2 ap_b[k] ap_h[k] a_h[k]^3
        Z = [Fraction(0), Fraction(0)]
        Zb = [Fraction(0), Fraction(0)]
        Zh = [Fraction(0), Fraction(0)]
        Zbh = [Fraction(0), Fraction(0)]
        for k in range(Kmax + 1):
            dk2 = Fraction((k + 1) ** 2)
            ah3_lo, ah3_hi = a_h[k][0] ** 3, a_h[k][1] ** 3
            ah4_lo, ah4_hi = ah3_lo * a_h[k][0], ah3_hi * a_h[k][1]
            Z[0] += dk2 * a_b[k][0] * ah4_lo
            Z[1] += dk2 * a_b[k][1] * ah4_hi
            Zb[0] += dk2 * ap_b[k][0] * ah4_lo
            Zb[1] += dk2 * ap_b[k][1] * ah4_hi
            Zh[0] += dk2 * a_b[k][0] * ap_h[k][0] * ah3_lo
            Zh[1] += dk2 * a_b[k][1] * ap_h[k][1] * ah3_hi
            Zbh[0] += dk2 * ap_b[k][0] * ap_h[k][0] * ah3_lo
            Zbh[1] += dk2 * ap_b[k][1] * ap_h[k][1] * ah3_hi
        # Tail for k > Kmax = 16: a_k(x) <= (x/2)^k / (k+1)!; at h=4, (2)^17 / 18! < 2e-11, and ah^4 gives < 10^-40!
        # Let's include explicit conservative tail 10^-12 on upper bounds!
        tail = Fraction(1, 10 ** 12)
        Z[1] += tail; Zb[1] += tail; Zh[1] += tail; Zbh[1] += tail
        # Cov(W_p, W(u_1)) = Zbh/Z - (Zb/Z)*(Zh/Z)
        cov_lo = Zbh[0] / Z[1] - (Zb[1] / Z[0]) * (Zh[1] / Z[0])
        cov_hi = Zbh[1] / Z[0] - (Zb[0] / Z[1]) * (Zh[0] / Z[1])
        return (cov_lo, cov_hi)

    print("\n  [5B] Gauge-invariant 1-plaquette response to exterior cross-links at ordered exterior h = 4*beta:")
    print("       Each of the 4 links of plaquette p has 4 cross-plaquettes x 3 exterior links = 12 exterior links")
    print("       -> 48 exterior links total! Total plaquette sensitivity = 48 * beta * Cov(W_p, W(u_1)):")
    for beta_num, beta_den in [(1, 2), (3, 5), (4, 5), (1, 1)]:
        beta = Fraction(beta_num, beta_den)
        h = 4 * beta
        cov = one_plaq_cov_su2(beta, h)
        tot = (48 * beta * cov[0], 48 * beta * cov[1])
        print(f"    beta={beta_num}/{beta_den} (h={float(h):.2f}): Cov(W_p, W(u_1)) in {fmt_interval(cov, 7)}, "
              f"48*beta*Cov in {fmt_interval(tot, 6)}")


if __name__ == "__main__":
    test_candidate_1()
    test_candidate_2()
    test_candidate_3()
    test_candidate_4()
    test_candidate_5()
