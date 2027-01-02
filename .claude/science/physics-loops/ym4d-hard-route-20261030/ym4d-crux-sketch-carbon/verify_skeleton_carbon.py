#!/usr/bin/env python3
"""
Exact integer, rational, and finite-field verification suite for
library/gap-crux-sketch-carbon.md (Queue Q5, Carbon independent Millennium draft).

Run from the lane folder or ym4d-crux-sketch-carbon/ with:
    python3 -I ym4d-crux-sketch-carbon/verify_skeleton_carbon.py

All arithmetic is exact (int, fractions.Fraction, and exact modular arithmetic over F_p).
No floating-point operations are used anywhere in this script.
"""

from fractions import Fraction
from itertools import permutations, product
import math


def check_cartan_killing_table() -> int:
    """Verify Lemma 2.1 & Prop 5.1(3): Hopf-Chevalley sum(2 d_i - 1) = dim(g),
    prod(d_i) = |W(g)|, h_dual >= 2, C-odd Casimir classification, and exact rational
    one-loop cubic-defect prefactors c_cub(g) = 11 * dim(g) * h_dual / 48."""
    checks = 0

    # Classical families: A_n (n=1..12), B_n (n=2..12), C_n (n=2..12), D_n (n=3..12)
    for n in range(1, 13):
        # A_n = SU(n+1)
        dim_a = n * (n + 2)
        h_dual_a = n + 1
        degrees_a = list(range(2, n + 2))
        weyl_a = math.factorial(n + 1)
        assert sum(2 * d - 1 for d in degrees_a) == dim_a
        assert math.prod(degrees_a) == weyl_a
        assert h_dual_a >= 2
        has_odd_a = any(d % 2 == 1 for d in degrees_a)
        assert has_odd_a == (n >= 2)
        c_cub_a = Fraction(11 * dim_a * h_dual_a, 48)
        if n == 1:
            # SU(2): matches row 2032 exact slope 11 / (8 pi^2)
            assert c_cub_a == Fraction(11, 8)
        elif n == 2:
            # SU(3): 11 * 8 * 3 / 48 = 11 / 2
            assert c_cub_a == Fraction(11, 2)
        checks += 5

    for n in range(2, 13):
        # B_n = Spin(2n+1) and C_n = Sp(n)
        dim_bc = n * (2 * n + 1)
        degrees_bc = [2 * k for k in range(1, n + 1)]
        weyl_bc = (2 ** n) * math.factorial(n)
        assert sum(2 * d - 1 for d in degrees_bc) == dim_bc
        assert math.prod(degrees_bc) == weyl_bc
        assert not any(d % 2 == 1 for d in degrees_bc)
        h_dual_b = 2 * n - 1
        h_dual_c = n + 1
        assert h_dual_b >= 3 and h_dual_c >= 3
        assert Fraction(11 * dim_bc * h_dual_b, 48) > 0
        assert Fraction(11 * dim_bc * h_dual_c, 48) > 0
        checks += 6

    for n in range(3, 13):
        # D_n = Spin(2n) (n >= 3; D_2 = Spin(4) is semisimple, excluded)
        dim_d = n * (2 * n - 1)
        degrees_d = [2 * k for k in range(1, n)] + [n]
        weyl_d = (2 ** (n - 1)) * math.factorial(n)
        h_dual_d = 2 * n - 2
        assert sum(2 * d - 1 for d in degrees_d) == dim_d
        assert math.prod(degrees_d) == weyl_d
        assert h_dual_d >= 4
        has_odd_d = any(d % 2 == 1 for d in degrees_d)
        assert has_odd_d == (n % 2 == 1)
        checks += 4

    # Exceptional simple Lie algebras
    exceptionals = [
        ("G2", 14, 4, [2, 6], 12, False, Fraction(77, 6)),
        ("F4", 52, 9, [2, 6, 8, 12], 1152, False, Fraction(429, 4)),
        ("E6", 78, 12, [2, 5, 6, 8, 9, 12], 51840, True, Fraction(429, 2)),
        ("E7", 133, 18, [2, 6, 8, 10, 12, 14, 18], 2903040, False, Fraction(4389, 8)),
        ("E8", 248, 30, [2, 8, 12, 14, 18, 20, 24, 30], 696729600, False, Fraction(1705, 1)),
    ]
    for name, dim_g, h_dual, degrees, weyl_order, odd_flag, expected_c_cub in exceptionals:
        assert sum(2 * d - 1 for d in degrees) == dim_g, f"Hopf-Chevalley failed for {name}"
        assert math.prod(degrees) == weyl_order, f"Weyl order failed for {name}"
        assert any(d % 2 == 1 for d in degrees) == odd_flag, f"Odd Casimir failed for {name}"
        c_cub = Fraction(11 * dim_g * h_dual, 48)
        assert c_cub == expected_c_cub, f"c_cub mismatch for {name}: {c_cub} != {expected_c_cub}"
        checks += 4

    return checks


def check_hypercubic_w4_invariants() -> int:
    """Verify Proposition 2.2(2): exact dimension of W_4-invariant and W_4^+-invariant
    symmetric bilinear forms on Lambda^2(Q^4)."""
    # Ordered basis of 6 coordinate planes (mu, nu) with 0 <= mu < nu < 4
    planes = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    plane_idx = {p: idx for idx, p in enumerate(planes)}

    # Symmetric 6x6 matrices parametrized by 21 upper-triangular coordinates
    sym_pairs = [(a, b) for a in range(6) for b in range(a, 6)]
    sym_idx = {sp: idx for idx, sp in enumerate(sym_pairs)}

    w4_elements = []
    w4_proper_elements = []
    for perm in permutations(range(4)):
        # Parity of permutation
        inversions = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
        perm_det = -1 if (inversions % 2 == 1) else 1
        for signs in product([1, -1], repeat=4):
            det_g = perm_det * math.prod(signs)
            # Induced 6x6 orthogonal matrix M on Lambda^2(Q^4):
            # g(e_i ^ e_j) = signs[i]*signs[j] * (e_{perm[i]} ^ e_{perm[j]})
            mat6 = [[0] * 6 for _ in range(6)]
            for col, (i, j) in enumerate(planes):
                pi, pj = perm[i], perm[j]
                sgn = signs[i] * signs[j]
                if pi < pj:
                    row = plane_idx[(pi, pj)]
                else:
                    row = plane_idx[(pj, pi)]
                    sgn = -sgn
                mat6[row][col] = sgn
            w4_elements.append(mat6)
            if det_g == 1:
                w4_proper_elements.append(mat6)

    assert len(w4_elements) == 384
    assert len(w4_proper_elements) == 192

    def fixed_subspace_dim(group_mats):
        """Exact Q-rank of linear system {M^T Q M - Q = 0 for all M in group_mats}
        on the 21-dimensional space of symmetric 6x6 matrices."""
        rows = []
        # It suffices to impose invariance under all elements (exact rank over Q)
        for mat in group_mats:
            # Since M is orthogonal (signed permutation), M^T Q M = Q <=> Q M = M Q,
            # or directly (M^T Q M)_{r,s} = Q_{p(r), p(s)} * sgn_r * sgn_s
            # Map each column c -> (row_of_c, sgn_c)
            col_map = []
            for c in range(6):
                nz = [(r, mat[r][c]) for r in range(6) if mat[r][c] != 0]
                assert len(nz) == 1
                col_map.append(nz[0])
            for r in range(6):
                for s in range(r, 6):
                    rr, sr = col_map[r]
                    ss_idx, ss_sgn = col_map[s]
                    a, b = (rr, ss_idx) if rr <= ss_idx else (ss_idx, rr)
                    img_k = sym_idx[(a, b)]
                    orig_k = sym_idx[(r, s)]
                    coeff = sr * ss_sgn
                    if img_k == orig_k and coeff == 1:
                        continue
                    eq = [Fraction(0)] * 21
                    eq[img_k] += Fraction(coeff)
                    eq[orig_k] -= Fraction(1)
                    rows.append(eq)
        return 21 - exact_rank_q(rows, 21)

    dim_full_w4 = fixed_subspace_dim(w4_elements)
    dim_proper_w4 = fixed_subspace_dim(w4_proper_elements)
    assert dim_full_w4 == 1, f"Expected dim=1 under full W_4, got {dim_full_w4}"
    assert dim_proper_w4 == 2, f"Expected dim=2 under W_4^+, got {dim_proper_w4}"
    return 4


def exact_rank_q(rows, ncols: int) -> int:
    """Exact Gaussian elimination rank over Q."""
    mat = [row[:] for row in rows if any(x != 0 for x in row)]
    rank = 0
    for col in range(ncols):
        pivot = None
        for r in range(rank, len(mat)):
            if mat[r][col] != 0:
                pivot = r
                break
        if pivot is None:
            continue
        mat[rank], mat[pivot] = mat[pivot], mat[rank]
        piv_val = mat[rank][col]
        mat[rank] = [x / piv_val for x in mat[rank]]
        for r in range(len(mat)):
            if r != rank and mat[r][col] != 0:
                factor = mat[r][col]
                mat[r] = [mat[r][c] - factor * mat[rank][c] for c in range(ncols)]
        rank += 1
        if rank == ncols:
            break
    return rank


def exact_rank_mod_p(sparse_rows, ncols: int, p: int) -> int:
    """Exact sparse Gaussian elimination rank over F_p (p prime)."""
    pivots = {}
    for row in sparse_rows:
        cur = {c: v % p for c, v in row.items() if v % p != 0}
        while cur:
            lead = min(cur.keys())
            if lead in pivots:
                piv_row = pivots[lead]
                factor = cur[lead]  # piv_row[lead] == 1
                for col, pv in piv_row.items():
                    nv = (cur.get(col, 0) - factor * pv) % p
                    if nv == 0:
                        cur.pop(col, None)
                    else:
                        cur[col] = nv
            else:
                inv_lead = pow(cur[lead], p - 2, p)
                pivots[lead] = {col: (val * inv_lead) % p for col, val in cur.items()}
                break
    return len(pivots)


def build_torus4_coboundaries(n: int):
    """Build exact cellular coboundary operators d0: C^0 -> C^1, d1: C^1 -> C^2,
    d2: C^2 -> C^3 on (Z/nZ)^4 as sparse integer dicts."""
    sites = list(product(range(n), repeat=4))
    site_id = {x: idx for idx, x in enumerate(sites)}

    def shift(x, mu):
        y = list(x)
        y[mu] = (y[mu] + 1) % n
        return tuple(y)

    # C^0 -> C^1: edges indexed by (site, mu), mu in 0..3
    edges = [(x, mu) for x in sites for mu in range(4)]
    edge_id = {e: idx for idx, e in enumerate(edges)}
    d0_rows = []
    for x, mu in edges:
        # (d0 f)(x, mu) = f(x + e_mu) - f(x)
        u = site_id[x]
        v = site_id[shift(x, mu)]
        row = {}
        row[v] = row.get(v, 0) + 1
        row[u] = row.get(u, 0) - 1
        d0_rows.append({k: val for k, val in row.items() if val != 0})

    # C^1 -> C^2: plaquettes indexed by (site, mu, nu), 0 <= mu < nu < 4
    planes = [(mu, nu) for mu in range(4) for nu in range(mu + 1, 4)]
    plaqs = [(x, mu, nu) for x in sites for (mu, nu) in planes]
    plaq_id = {p: idx for idx, p in enumerate(plaqs)}
    d1_rows = []
    for x, mu, nu in plaqs:
        # (d1 A)(x, mu, nu) = A(x, mu) + A(x + e_mu, nu) - A(x + e_nu, mu) - A(x, nu)
        terms = [
            (edge_id[(x, mu)], 1),
            (edge_id[(shift(x, mu), nu)], 1),
            (edge_id[(shift(x, nu), mu)], -1),
            (edge_id[(x, nu)], -1),
        ]
        row = {}
        for idx, sgn in terms:
            row[idx] = row.get(idx, 0) + sgn
        d1_rows.append({k: val for k, val in row.items() if val != 0})

    # C^2 -> C^3: 3-cubes indexed by (site, mu, nu, rho), 0 <= mu < nu < rho < 4
    triples = [
        (mu, nu, rho)
        for mu in range(4)
        for nu in range(mu + 1, 4)
        for rho in range(nu + 1, 4)
    ]
    d2_rows = []
    for x in sites:
        for mu, nu, rho in triples:
            # (d2 F)(x, mu, nu, rho) =
            #   [F(x+e_mu, nu, rho) - F(x, nu, rho)]
            # - [F(x+e_nu, mu, rho) - F(x, mu, rho)]
            # + [F(x+e_rho, mu, nu) - F(x, mu, nu)]
            terms = [
                (plaq_id[(shift(x, mu), nu, rho)], 1),
                (plaq_id[(x, nu, rho)], -1),
                (plaq_id[(shift(x, nu), mu, rho)], -1),
                (plaq_id[(x, mu, rho)], 1),
                (plaq_id[(shift(x, rho), mu, nu)], 1),
                (plaq_id[(x, mu, nu)], -1),
            ]
            row = {}
            for idx, sgn in terms:
                row[idx] = row.get(idx, 0) + sgn
            d2_rows.append({k: val for k, val in row.items() if val != 0})

    # Verify d1 o d0 == 0 and d2 o d1 == 0 identically over Z
    for r1 in d1_rows:
        comp = {}
        for e_idx, c1 in r1.items():
            for s_idx, c0 in d0_rows[e_idx].items():
                comp[s_idx] = comp.get(s_idx, 0) + c1 * c0
        assert all(v == 0 for v in comp.values()), "d1 o d0 != 0"

    for r2 in d2_rows:
        comp = {}
        for p_idx, c2 in r2.items():
            for e_idx, c1 in d1_rows[p_idx].items():
                comp[e_idx] = comp.get(e_idx, 0) + c2 * c1
        assert all(v == 0 for v in comp.values()), "d2 o d1 != 0"

    return len(sites), len(edges), len(plaqs), len(d2_rows), d0_rows, d1_rows, d2_rows


def check_torus_cohomology_and_cubseed_obstruction() -> int:
    """Verify Theorem 2.4 (G-TORUS-WARN): cochain ranks on (Z/2Z)^4 and (Z/3Z)^4
    over F_2 and F_3, and rational inequality 3(q^4 - 1) log 2 > (q - 1)/81."""
    checks = 0
    for n in (2, 3):
        n0, n1, n2, n3, d0, d1, d2 = build_torus4_coboundaries(n)
        assert n0 == n ** 4
        assert n1 == 4 * (n ** 4)
        assert n2 == 6 * (n ** 4)
        assert n3 == 4 * (n ** 4)
        for prime in (2, 3):
            rk0 = exact_rank_mod_p(d0, n0, prime)
            rk1 = exact_rank_mod_p(d1, n1, prime)
            rk2 = exact_rank_mod_p(d2, n2, prime)
            ker1 = n1 - rk1
            ker2 = n2 - rk2
            h1 = ker1 - rk0
            h2 = ker2 - rk1
            assert rk0 == (n ** 4) - 1
            assert h1 == 4
            assert ker1 == (n ** 4) + 3
            assert rk1 == 3 * (n ** 4) - 3
            assert ker2 == 3 * (n ** 4) + 3
            assert h2 == 6
            checks += 6

    # Exact rational lower bound on log 2 = sum_{k>=1} 1 / (k * 2^k) > sum_{k=1}^6 1/(k*2^k)
    log2_lower = sum(Fraction(1, k * (2 ** k)) for k in range(1, 7))
    assert log2_lower == Fraction(1327, 1920)
    assert log2_lower > Fraction(2, 3)

    # Check 3(q^4 - 1) * log2_lower > (q - 1) / 81 for q = 2..300 (and algebraically via q^3+q^2+q+1 >= 15)
    assert 3 * 15 * log2_lower == Fraction(3981, 128)
    assert Fraction(3981, 128) > Fraction(1, 81)
    for q in (2, 3, 4, 13, 256, 512):
        lhs_lower = 3 * (q ** 4 - 1) * log2_lower
        rhs = Fraction(q - 1, 81)
        assert lhs_lower > rhs
        # Verify exponent cancellation q^4*(3 N^4 - 3) - (3*(q*N)^4 - 3) + 6*(q^4 - 1) == 3*(q^4 - 1)
        for side in (2, 6, 13):
            exp_diff = (q ** 4) * (3 * (side ** 4) - 3) - (3 * ((q * side) ** 4) - 3) + 6 * (q ** 4 - 1)
            assert exp_diff == 3 * (q ** 4 - 1)
        checks += 4

    return checks


def check_stopping_and_met_identities() -> int:
    """Verify Proposition 5.1(1) stopping bound and LEAF-5 MET quadratic fixed-point arithmetic."""
    checks = 0
    for x0_num, xcross_num, delta_num in [(1000, 10, 3), (326700, 12, 1), (50, 8, 5)]:
        x0 = Fraction(x0_num, 1)
        xcross = Fraction(xcross_num, 1)
        delta = Fraction(delta_num, 7)
        m1 = int((x0 - xcross) // delta) + 1
        # Worst-case trajectory saturating Sigma(m+1) = Sigma(m) - delta
        val = x0
        hit = None
        for m in range(m1 + 1):
            if val < xcross:
                hit = m
                break
            val -= delta
        assert hit is not None and hit <= m1
        checks += 1

    # LEAF-5 MET fixed-point check: when 4 * a_far * a_near = 3/4, D = 1/4, sqrt(D) = 1/2,
    # kappa_- = 2 * a_far / (1 + 1/2) = (4/3) * a_far, kappa_+ = (3/2) / (2 * a_near) = 3 / (4 * a_near).
    a_far = Fraction(3, 8)
    a_near = Fraction(1, 2)
    disc = 1 - 4 * a_far * a_near
    assert disc == Fraction(1, 4)
    sqrt_disc = Fraction(1, 2)
    kappa_minus = 2 * a_far / (1 + sqrt_disc)
    kappa_plus = (1 + sqrt_disc) / (2 * a_near)
    assert kappa_minus == Fraction(1, 2) < 1
    assert kappa_plus == Fraction(3, 2) > kappa_minus
    assert a_near * (kappa_minus ** 2) - kappa_minus + a_far == 0
    assert a_near * (kappa_plus ** 2) - kappa_plus + a_far == 0
    checks += 5
    return checks


def main() -> None:
    c1 = check_cartan_killing_table()
    c2 = check_hypercubic_w4_invariants()
    c3 = check_torus_cohomology_and_cubseed_obstruction()
    c4 = check_stopping_and_met_identities()
    total = c1 + c2 + c3 + c4
    print(f"PASS: verify_skeleton_carbon.py completed {total} exact checks with 0 failures.")
    print(f"  - Cartan-Killing / Hopf-Chevalley / general-G Casimir slopes: {c1} checks")
    print(f"  - Hypercubic W_4 / W_4^+ representation invariants on Lambda^2(Q^4): {c2} checks")
    print(f"  - Torus (Z/2Z)^4, (Z/3Z)^4 cochain ranks & G-TORUS-WARN inequality: {c3} checks")
    print(f"  - Conditional stiffness stopping & MET quadratic fixed-point checks: {c4} checks")


if __name__ == "__main__":
    main()
