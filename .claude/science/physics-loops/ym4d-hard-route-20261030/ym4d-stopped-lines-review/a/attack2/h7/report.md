# H7 — check of the two foundation notes (ML1_PROOF, B_PROOF) and of Lemma 4 of TWO_CUTOFFS

Short names (all below work/outside/): ML1 = canli-two-periods_ML1_PROOF/ML1_PROOF.md. B = canli-continuum-transfer_B_PROOF/B_PROOF.md.
RED = canli-reduction/REDUCTION.md. TWO = canli-two/TWO_CUTOFFS.md. "l. n" = line n of the note, "p. n" = page n of the manuscript.
"Correct" always means: correct relative to the manuscript's own text. Theorem 7.1 is taken as given, as the task says.
R_c = R/a_{m-1} = output sites per side. "Label" = one local term of the density with its recorded support.

## 0. Verdict

| Note | Verdict |
|---|---|
| ML1 | **Correct as far as checked. No false step found.** Small corrections in 2.3. Three points rest on prose, not on a displayed formula (2.4). |
| B, section 2, Theorem B1, (4.1), P1, 5.4, and RED Theorem 2 | **Correct as far as checked. No false step found.** The constants have room. |
| TWO, Lemma 4 (parity) | **Correct after one small repair** (fifth derivative, 4.3). So "every D < 2" stands; there is no reason to fall back to "every D < 1". |

I found no error that changes a statement. I did not find a place where one step depends on the period through a prescribed datum, and no
non-local operation missing from the table of ML1 Prop. 3.1.

## 1. What I read and what I did not

- Read in full: the four notes; manuscript pp. 14-218 (this contains all of Part I), 259-270, 337-346, 352-353, 376-383, 389.
- Looked at the page picture, not only the extracted text: pp. 44, 45, 136, 187, 195. (On p. 195 the extraction loses a square root; the note quotes it correctly.)
- Searched pp. 36-197 for every use of "period, torus, wrapping, winding, harmonic, volume, per-site" (scan.py) and checked the hits for ML1 (a), (b).
- Not read: Part II before p. 259, and pp. 271-336, 347-351, 354-375, 384-388. B needs from there only quoted facts (3.1).
- Read for one point only: the outside referee's section on Lemma 4 (canli-two-ref, lines 51-66). It names the same fifth-derivative gap that I had found on my own.

## 2. ML1

### 2.1 Section by section

| Section | Verdict | Reason or repair |
|---|---|---|
| 1 setup, (1.1), stipulation S | correct | (1.1) is complete, see 2.2 (c). S asks only that arbitrary local choices are made once on the cover; the text already works that way (pp. 36, 48, 75, 206, 212). |
| 2 small labels | correct | Lemma 2.1: the folding map is 1-Lipschitz and sends balls into balls. 2.2: d(2r+1) <= 3rd. 2.3: R >= 30 gives kappa < 1/20 + 1.5/30 = 1/10. 2.5, 2.6 recomputed. |
| 3 locality, Prop. 3.1 | correct | Rests on p. 146 ("Every numerical evaluation and every integration or selection decision ... uses data on X_Gamma"), p. 147 (any completion outside the support gives the same coefficient), p. 160 (mergers and indicator moves keep all supports). |
| 4 two estimates | correct | Lemma 4.1: see 2.2 (c). Lemma 4.2: see 2.2 (d). |
| 5 clauses (a), (b) | correct | (5.1), (5.2) recomputed. The regular output is linear in eps_kin with cost C_L (t')^2/delta' = C_L varpi^2 bh^(1/10); times aa_m = bh^(-1/10+nu) this is harmless. |
| 6 clause (c) | correct | With the added clause (c') of l. 226. Convergence for N -> infinity: pp. 205-210, 216. |
| 7 clause (d) | correct | v_N = 0 (p. 190); the row identity is taken on each lift "before evaluating a winding path on the torus" (p. 191). |
| 8 clause (e) | correct | Sum recomputed, see 2.2 (e). Needs hypothesis S' (l. 229). |

### 2.2 The fatal places

**(a) Does any prescribed datum depend on the period? No.**
- Kernels: "first constructed without a period" (p. 48); tori use periodisations. Arrays r3', r4': one array on the cover for all periods (pp. 75, 88-90).
- alpha and r2': "Compute first at finite period, then take the period limit" (p. 43; also pp. 76, 104-106). So the prescribed loop data are the limits.
  The loop error C_L Y e^(-c_L R_c) enters only the bound of Lemma 14.1 (pp. 179-180), not a definition.
- Schedule, thresholds, reference couplings: fixed before the period; one R_adm serves all levels (pp. 194-196). The block kernel uses the actual
  coupling beta_m; two periods are compared at equal beta_m, and unequal beta_m is what P1 handles.
- The one definition that does use the period is the wrapping test (pp. 44, 187): it decides which labels get the clover subtraction and which labels are
  counted in eps_kin. For labels of diameter below R_c/10 it gives the same answer at both periods; the others are paid by Lemma 4.2. ML1 says so in l. 231.

**(b) Is the table of operations complete? Yes, as far as I can see.** I went through sections 8-16 with the four suspects of the task:
- Global gauge fixing: none. Tree gauge block by block; "each tree-link probability measure integrates to one" (p. 134). Axial gauges only on local hulls (pp. 143, 163).
- Sum over flat connections or holonomy sectors: none. The coarse field V is fixed during a step and carries the holonomy. "This decomposition also retains
  configurations with small plaquettes and nontrivial periodic holonomy" (p. 133).
- Determinant with zero modes: none. The gap (8.37) "includes harmonic modes" and covers "torus cochains with global flat holonomy. Its constant is independent of the period" (pp. 73-74).
- Division by the number of sites: only p. 186, and by translation covariance it equals the sum at one anchor.
- Complete list of sums over all translations in one step: the constants of order r = -1 (p. 169), the tensor T (p. 180), log det A_flat (p. 136), the constants F_i(1) (p. 186),
  eps_kin (p. 187), the response sum of the atoms (p. 188). ML1 l. 30 counts four, l. 234 adds the fifth; the sixth (p. 169) is part of its F_i. T contains only short labels and no
  inherited term, and "the cover and torus coefficients agree" (p. 180). The response sum is taken "on the cover even for a winding atom" and equals exactly |C|^2/2. So only eps_kin feeds back into small labels, as claimed.

**(c) Lemma 4.1 and the scalar: right.**
- I re-derived (8.37): on a simply connected patch every non-tree link is bounded by plaquette curls and, for a crossing link, by the row of Q_r. No global object enters.
- The mesh average of an analytic periodic function minus its integral is O(e^(-nu R_c)). The symbol is the same trigonometric polynomial at every period.
- (1.1) has all factors of (11.3): e^(v|Lambda|), Z_(beta kappa)^(-|E'|) with |E'| = 4 n_c, s_g to the number 3L^4+1 of non-tree links per output cell, det^(-1/2). Tree links and tags have mass one.
  The remaining scalars in (11.4), such as -|F| log s_g, belong to local labels and return through F_i(1). Text: these terms "account for all volume corrections" (p. 148).

**(d) Lemma 4.2: the bounds are stated at a root and uniformly in the period.**
- For B_i this is displayed: sup_x sum_(o_i = x) e^(a_out d(X_i)) |B_i| <= C_J (t')^(-2) eps_step (p. 187).
- For F_i(1) ML1 (l. 207) says there is no displayed statement. For real inputs there is one: the anchored norm of (15.6), p. 185, contains the value at V = 1. The constants of p. 169 are bounded separately.
- Uniformity in the period: pp. 39, 47. The warning on p. 216 ("relies on fixed period") concerns the limit N -> infinity only; ML1 l. 153 is right about this.

**(e) The errors sum as claimed.** v_0 = sum a_(m-1)^(-4) w_m is right (v_N = 0, |Lambda_m| = L_m^4 |Lambda_(m-1)|). U_m <= 3 sum_(i>m) i theta_i, and exchanging the sums gives (8.1).
Each term is a^(-4) times polylog times exp(-R/(a polylog)), so level m = 1 dominates, the sum converges, and R^4 Lambda(R) -> 0.

### 2.3 Small corrections (none changes a result)

1. ML1 is a statement about families of labels in their norms. It is not true for the logarithm of the density at every V: test S gives a rough field for which
   log rho_2R - 2 log rho_R stays at -log 2. In the manuscript's language the ring of flags is one long forced label, which the norm makes small. B and TWO use ML1 only in the norm sense.
2. "There are four" (l. 30) should read: six sums over translations, all listed above.
3. The threshold of l. 63 must hold with the stage constant of each level; p. 196 (C_L r_(m-1) a_(m-1) <= 1/J_m) gives this.

### 2.4 Rests on prose, not on a displayed formula (not errors)

- The bound of the scalar S(z,x) on the complex ball (used for the Lipschitz constant W_m, l. 172-175 and 226). The text says that all later operations keep absolute sums on the complex ball (pp. 212-216) and
  displays the bound for E', K' and eps_kin only. S has the same source as eps_kin (complex eps_step), so I believe it.
- eps_kin replaced by a free complex number (l. 164, 209). The bounds on pp. 187-188 use only |alpha + eps_kin| <= C_L + 1 and |eps_kin|(t')^2, so this is a harmless reading.
- S' (stage constants at most K bh_m): allowed by pp. 196, 215, but it is a condition on the schedule, not a fact about the published one.

## 3. B and RED Theorem 2

### 3.1 The quoted facts F1-F7 (B l. 27-58)
All found at the cited pages with the cited content: periods (pp. 22, 196), period-dependent bare coupling (pp. 14, 196), uniqueness of the successful coupling and a disk radius independent of cutoff and period
(pp. 340-342), T >= 0 and Z = Tr T^n (pp. 265-266), (23.16) (p. 266), Lemma 23.2 (p. 262), Lemma 23.4 (p. 270), reflection space and slab operators (pp. 352, 377-380), phases (pp. 381-383, 389).

### 3.2 Section 2
- (b) p <= 2S, (f) exchange identity, (g) telescoping: recomputed. Hence D(n) <= (8+4+2+1) * 2 * sup S = **30 sup S** over sides n, 2n. Correct (used in TWO l. 22).
- (i): 2.6 * (8 + 36 + 162 + 729) = 2.6 * 935 = 2431. (ii): 2431 * 2^(-13) = 0.297 < 1. (iii): 27 * 64 = 1728; the largest P used is 432/6912 = 1/16; 1.137 * 1728 = 1965 < 2000. All right.

### 3.3 Theorem B1
Checked step by step, including (3.2) with p_s = R/(2a_m) even, the trace expansion (3.3), the limit order (first N at fixed R, then R), and the spectral step 5. Correct.

### 3.4 Formula (4.1) and P1
(4.1), (4.2) are right (block kernels have mass one, v_N = 0). P1: Delta_m <= (3/8) max d_j / r_(m+1) + T_m, then d_m <= 0.15 max d_j + U_m, hence 20/17, and Delta_m + d_m <= 2.62 U_m.
Constants from pp. 201, 217. The second trajectory stays in the bands (p. 342 plus the extra beta-bar/8), so each step is allowed.

### 3.5 Does the box test really give the gap of every infinite-volume limit? Yes.
Let M be an admitted period (divisible by 4, and so large that eps(M) <= min(r_b/2, beta-bar/8), as P1 asks) and D_N(M;h) <= 2^(-13) for all N >= K and all |h - beta-bar| <= eps(M).
1. Take any admitted R >= 2M and any N >= K. At the bare coupling beta_N(R) the box of side M runs, by P1, a successful trajectory that ends at some h with |h - beta-bar| <= eps(M).
2. By uniqueness (p. 342) beta_N(R) is the coupling beta_N(M;h). So D at side M and coupling beta_N(R) is D_N(M;h) <= 2^(-13).
3. This is hypothesis (T) of B1 for all admitted R >= 2M, with one threshold K for all R. B1 gives a gap >= log(1/(2431 eta))/M for every limit along any such periods.
   With eta = 2^(-13) this is 1.21/M, with eta = 2^(-14) it is 1.91/M; the claimed (log 2)/M = 0.69/M is safe.
- The order of limits is right: K and M are fixed first, then N -> infinity at fixed R, then R -> infinity.
- Simpler than the notes say: this argument needs neither D_infinity nor Theorem B2 (B 5.3), so it does not use the convergence of the scalars. It needs P1, uniqueness and F1-F7.
- Scope: G simply connected, and a trajectory with S, S' (for TWO also S*). RED writes "every infinite-volume theory of the construction on that trajectory"; that is the right scope.

## 4. Lemma 4 of TWO (point inversion)

### 4.1 What is replaced
- Regular family E: the density contains exp(-sum_i 1_G E_i). The family is covariant under translations and signed permutations "acting by permutations of labels" (p. 44), so with i at anchor o it contains
  the mirror label i*. Writing the sum as sum_i (E_i + E_i*)/2 is an identity. Density, gauge invariance, E(1) = 0 and the zero affine Hessian are unchanged.
- **Forced family K: it is not averaged, and it must not be.** It enters as a sum over disjoint families, which is not additive, so averaging K would change the density. It is also not needed:
  K' <= e^(-c_L varpi^2) is far below its cap (p. 189). My task text says "every regular and forced family"; the note itself (TWO l. 72-77) pairs only the regular labels, and that is right.

### 4.2 Allowed at every step? Yes
- Inversion about o is an exact symmetry of the incoming level-m family only. The block lattice need not be symmetric about o: both labels are evaluated on the same fine field, and everything
  that sees blocks, trees, tags, tests or windows sits in the error terms that are small after L is fixed (p. 163, (13.7)).
- Covariance of the family holds at the start (pp. 190-193), after each step (p. 186) and for all choices of trees, tags and ties, which are drawn or averaged symmetrically (pp. 38, 41, 70, 143, 186).
- The pair is put on the union of the two output supports. This is done only for small supports (cover number below L^(1/3)), whose output cover number is bounded before L is chosen; so the cost is one constant
  per step and does not pile up. Moving the indicators to the union is the exact operation of p. 160; the text itself merges transformed copies in this way on p. 143.

### 4.3 The power count, done again
Write the fine field near o in link-midpoint coordinates as const + lin + quad + rest. By Theorem 8.1 (p. 48: v <= J-2 differences, so J >= 5) these parts have size L^-1, L^-2, L^-3, L^-4: weights 1, 2, 3, 4. J_0 >= 5 and P >= 3 are allowed choices (pp. 194, 196).
Under inversion u_mu(y) -> -u_mu(-y), so a part of weight 1, 2, 3 gets the sign (-1)^weight; this holds exactly for group-valued links.
- Weight <= 4: all terms vanish by E(1) = 0, color invariance, the affine Hessian condition and (13.12) (pp. 165-166).
- Weight 5: lin.quad; const.const.quad; const.lin.lin; const^3.lin; const^5. These are the operators F.DF of dimension 5. All are odd, so i + i* cancels them.
- Weight >= 6 remains: L^-6 per anchor, L^4 anchors, total **L^-2**. In general a local gauge-invariant term of dimension d has sign (-1)^d under inversion, so no even term contracts only like L^-1.
- The arrays r2, r3, r4 already contract like L^-2, L^-2, L^-4 in the text (pp. 76, 204, 206). So E was the only family with L^-1.
- **Repair.** For five tested derivatives the text's second-order expansion in the noise would need seven derivatives of E, but only k >= 6 is assumed (p. 164 uses j + 2 <= 6 only for j <= 4). Expand to zeroth order for j = 5: the
  error is C_L r^C (t + 1/varpi) instead of C_L r^C (t + 1/varpi^2). It still tends to 0 at fixed L; put it in the list (s3) of TWO l. 39. Or take k >= 7, which p. 194 allows.

Result: contraction C_J/L^2 + small, so "every D < 2" stands as far as Lemma 4 is concerned. Without the lemma it would be "every D < 1".

## 5. My own tests (scripts and logs in this folder)

| Test | Model | Could fail | Result |
|---|---|---|---|
| G, test_gauss.c | Exact abelian block step with the scalar, d = 2, 3, 4, L = 3, tree gauge | ML1 (c), Lemma 4.1 | Per-cell scalar at R_c = 4, 8 differs from the large box by 2e-5, 5e-10 (d=2); 7e-4, 6e-7 (d=3); 2e-3, 8e-6 (d=4). Smallest eigenvalue 0.172, 0.057, 0.019 (p = 0 is in the mesh), the same for all even R_c. |
| G, twisted | The same with a flat holonomy (phase pi around each direction) | holonomy sectors | The scalar moves only by e^(-c R_c): in d=4 by 3e-3 at R_c = 4 and 1.5e-5 at R_c = 8. The gap stays open. |
| G, control | Block term switched off (kappa = 1e-6) | - | Decay is lost: 7e-2 at R_c = 4, 9e-4 at R_c = 10 in d=4. So the test can fail. |
| S, test_rotor.c | Exact nonlinear step for a chain of O(2) rotors: compact zero mode, winding, scalar | ML1 (b), (c) | log rho_2R - 2 log rho_R at V = 1: -3.8e-3, -7.2e-6, -5.9e-10 at R_c = 4, 8, 14, nearly the same for beta = 40 and 200. Same quality for V of winding number one. The full partition function still has -2.7, -2.3, -2.0 (beta = 200). The kinetic number agrees to 4e-8 between R_c = 28 and 40. |
| P, test_parity.py | SU(2), d = 4, random gauge-invariant local functions with E(1) = 0 and zero affine Hessian, exact rational arithmetic | parity count | Orders 0-4 vanish exactly, order 5 does not. After adding the inverted function order 5 is exactly 0 and order 6 is not. A reflection of one axis does not kill order 5 (control). 3 of 3 seeds pass. |
| D, test_doubling.py | Free massive field in 4D, positive transfer matrix in every direction | B Prop. A | Identities (f), (g) hold to rounding. D(2L) <= 2431 D(L)^2, max p <= 1728 D, max S <= 2000 D, D <= 30 sup S hold in 8 cases. |

What the tests do not show: G and S have no large-field gas of a gauge theory; that part of ML1 was checked by reading only. ML1 l. 218-220 reports a test like G; mine is separate code and adds d = 3, the twist and the eigenvalue.

## 6. Precise list: checked myself / only read

- Checked myself (recomputed): ML1 Lemmas 2.1, 2.2, 2.5, 2.6, 4.1, 4.2, (1.1), (5.1), (5.2), (6.1), (8.1); (8.37); B Prop. A, Theorem B1, (4.1), (4.2), P1; the argument in 3.5; the parity count.
- Checked against the text line by line: the 12 rows of the table in ML1 Prop. 3.1, the list of translation sums, the scalar bookkeeping, covariance of the families.
- Only read, taken as given: Theorem 7.1 and the estimates behind it (sections 10-15), Theorems 8.1, 9.1, 17.4, 19.1, Prop. 34.1, Lemma 23.2 (it uses Part II), Theorem 46.1.
- Could not settle from the text: nothing that blocks a step. The three prose points of 2.4 remain prose.
- What would overturn the verdict on ML1: a label type whose coefficient reads data outside its recorded support. I looked for one on pp. 126-160 and 180-193 and found none.
