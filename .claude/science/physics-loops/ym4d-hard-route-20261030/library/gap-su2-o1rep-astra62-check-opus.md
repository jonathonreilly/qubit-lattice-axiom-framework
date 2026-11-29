# Check of row 1810 (gap-su2-o1rep-astra62.md) — FINISH row 1813

Checker: Claude Opus 5.5 (this file). Author of the checked note: gpt-6.2-astra max (row 1810).
This check is one reader. It is not an audit.

## Plan

1. Read the checked note in full.
2. Read the context: ladders/SU2.md rung S2; row 1781 section 6 (class B, Lemma O1-STEP);
   row 1783 (kill tests, section 7.3 repairs) and check 1786; row 1801 (Theorem SHEET) and
   check 1806; check 1785 Part B; row 1799 and check 1803 on readouts.
3. Rule items (a)-(g), line by line.
4. Recompute equation (5) and the twisted-mass / 2-adic claims with exact code outside the clone.
5. Write the RESULT line.

## Progress log

- Steps 1-2 done. Pin: clone HEAD 002b7f664 (branch claude/ym4d-hard-route). Read in full:
  gap-su2-o1rep-astra62.md (187 lines). Read: ladders/SU2.md; row 1781 section 6 (lines
  149-242); row 1783 sections 1, 4-8 (lines 27-53, 154-354); check 1786 (log, items 2-7);
  row 1801 sections 2-6 (lines 37-260); check 1785 Part B (lines 108-206); row 1799 star
  block (lines 120-172); check 1803 steps 4-7.
- Steps 3-4 done. Own scripts, python3 -I, in /private/tmp/claude-501/o1rep-check-1813/ (not in
  the clone; sha256 prefix): eq5_exact.py 50c7d81de20dd6d1 (fractions: every printed number of
  (5), plus an independent exact enclosure of the 12-fold convolution density at -1 from the
  Bessel series), eq23_exact.py 7f131e1bbc2b4ff5 (fractions: constants of (2)-(3), the norm
  of the (4) perturbation), eq4_geom.py 57c4757454afc9ff (lattice geometry of the (4) test,
  d = 4, 5), conv_float.py 0b7560e00b8f8463 (floats, guide only: monotonicity of the
  convolutions, circle minimum). All exact checks PASS. Verdicts below.

## Item (a). The repaired class B_rep

Verdict: HOLDS AFTER CORRECTION. All four repairs of row 1783 section 7.3 are made as
definitions. Repair 4 does not reach its purpose, and the note says so.

- Repair 1 (classical head apart from the O(1) remainder). Made. The head is -4y H_j with
  H_(j+1)(V) = min over U of H_j(U) + alpha_0 sum_c [1 - c(V_c^-1 W_c(U))]. The factor 4y
  matches the kernel exponent s = 4 alpha_0 y, so this is the Laplace limit of the exact
  marginal. A y-scaled classical remainder y sum C_X and an O(1) quantum remainder sum R_X
  are separate. Correction: H_j is not shown regular or analytic on the tube. The note says
  this ("Regularity of any branch ... is a separate condition"). The note does not re-run
  LB-RHO against the new head. Whether the forcing rho_0 > (138/13) e^(4 kappa_0) goes away
  is UNVERIFIED.
- Repair 2 (global real bound). Made. The norm takes max{sup over G^X, sup over the regular
  tube} for both C and R. The class also asks b(Phi) <= 160 for the full log weight. This
  removes the BAD-SPIKE family (its real sup is of order A/eps^2).
- Repair 3 (alpha_0 > 3/20). Made: alpha_0 = 256, so s = 1024 y is in [512, 2048]. As
  check 1786 said, this is necessary, not sufficient.
- Repair 4 (fine marks). Made as definition: a cell is marked by a fine plaquette with
  c <= -1 + delta_p or a kernel bond with c(V^-1 W) <= -1 + delta_b, delta_b = 1/6; terms
  read the one-cell neighbourhood. The bond width catches the planar wells of row 1804
  (c(V^-1 W) = -0.8432 < -5/6; check 1807 line 49, CITED and HOLDS). Correction: check 1786
  asked for delta_0 above the chimney persistence window. Neither width does that, and no
  width can: row 1804's length-four chimney has all fine traces positive (min c = 4e-8,
  check 1807) and W_c = V_c = 1. So the regular side still holds a second well. The note
  states this. Repair 4 is a bookkeeping repair, not a one-well repair.
- Two definitional gaps (corrections). (i) The incoming gas: the note says "Use this format
  for an incoming gas" and gives log weight A + log sum prod K_Gamma with a sup-norm bound.
  It does not say on which marks an incoming K_Gamma(U) is supported. Marks are defined by a
  pair (fine field, outgoing field). After one step the previous fine field is integrated,
  so the support condition of row 1781 (K_Gamma = 0 unless Gamma is in the bad set of U) is
  not expressible in U. Read literally, the incoming class is row 1781's form without the
  pointwise support condition. Item (c) does not depend on this (its inputs have an empty
  gas). (ii) "Y_Phi(0+) = y ... with Y as in (6)": (6) is the readout of T_s Phi. For an
  input it must mean the same Hessian readout applied to -Phi itself.
- Symmetric bare Wilson is in B_rep: j = 0, C = R = 0, empty gas, b <= 96 (4D) and 128
  (5D) at 4y <= 8 (checked: a link lies in 2(d - 1) faces, each changes by at most 2 x 4y).

## Item (b). Equations (1)-(3)

Verdict: HOLDS AFTER CORRECTION. The proofs hold. Theorem SHEET is not used; the
citation is not load-bearing.

- (1) HOLDS (PROVED, checker re-derived). Change V_c to D V_c and left multiply the first
  fine link of path c by D. Then W_c goes to D W_c, the bond factor is unchanged, Haar is
  kept, and other paths share no link. So |T_s F(DV) - T_s F(V)| <= b(F). The bound 2s is
  the ratio of the bond factors. Since 2s >= 1024 > 160, the min is b(F). So b <= 160
  returns under every step, also with an incoming gas.
- Free-link bound HOLDS. Checked exactly (eq23_exact.py): a_SU2(2^-12) >= 4h^(3/2)/(3 pi)
  > 2^-20 and a_U1(2^-12) >= sqrt(2h)/pi > 2^-20; sh <= 1/2 at s <= 2048, so
  e^s/z(s) < 2^21; cap(delta) <= sqrt(delta/2) for both groups (the quaternion cap is below
  the circle cap since sin t cos t >= 0); face: e^160 2^21 2^-600 < 2^-259 < p_* = 2^-256;
  bond: e^(160 - 5s/6) with 5 x 512/6 - 160 = 266.7 > 256 and z(s) >= 1 by Jensen. Only
  b(Phi) <= 160 is used, so the bound holds on every exterior.
- Exclusion HOLDS. L = 2(d - 1) + 1 = 7 (4D), 9 (5D). N = binom(d,2) 4^d + d = 1540 (4D),
  10245 (5D). v = p_*/(1 - 9 p_*) <= 2^-255, N v < 1/2, v < 2^-252 so v^(1/9) < 2^-28.
  Successive exclusion gives P(G_T | V) >= 2^-|T| > 0, so Z_empty(V) > 0.
- (3) HOLDS. With T = S^c, Z_S/Z_empty = P(S all bad | V, G_T)/P(G_S | V, G_T) is an
  identity. The greedy pivot list has at least |S|/9 members, each pivot absent from later
  chosen witnesses, so the tower argument gives v^(|S|/9) per witness choice; N^|S| choices.
  The denominator is at least (1 - Nv)^|S|. Per-cell factor e^(1/10) N v^(1/9)/(1 - Nv)
  < 2^-12.
- (2) HOLDS. Corner graph degree Delta = 3^d - 1 = 80, 242. y_Delta = 1/216.1, 1/656.5,
  both > 2^-12 (exact). Lemma COUNT (row 1801 section 3) gives 1/79 and 1/241. The circle
  uses the same constants.
- Quantifiers HOLD. alpha_0, delta_p = 2^-1200, delta_b = 1/6, B = 160, kappa_bad = 1/10
  are fixed before M' and K. (2) is uniform in M', in V and in y in [1/2, 2]. The return
  is the return of b <= 160 by (1). It is conditional: the next step needs s' = 4 alpha_0 y'
  in [512, 2048], so y' in the window, which nothing proves. The note says this.
- Correction on SHEET. The proof of (2)-(3) uses Lemma COUNT and the one-link mechanism of
  Lemma CAP and Theorem E (row 1801 sections 3-4), not Theorem SHEET (which needs Theorem
  POS and a torus). The width 2^-1200 is far below SHEET's 1/20; SHEET gives no width at the
  cell level (row 1801 section 6.1 needs delta of order 10^-6 at beta = 2). The CITED
  L^1 identity ||a_P||_(L^1(mu')) = P(A_P) holds (integrate against Haar, int k dV = 1) but
  is not used in (2). The comparison "1/79 < 1/19" is cosmetic. Also: (2) bounds ratios of
  sector weights, not activities of any gas; by item (c) these ratios are not the K' of (P).

## Item (c). Equation (4)

Verdict: HOLDS. The counterexample is in the class.

- Coefficients of (P). With x, z = x + 6 e_3 not connected (distance 6, corners count),
  the only family covering {x, z} is {{x}, {z}}. So Z_xz Z_empty = Z_x Z_z. HOLDS for any
  sign and any V-dependence of the activities.
- Membership. R = 2^-32 P, P a symmetric sum of f(c_p) f(c_q), q = p + 24 e_3, on connected
  supports of 4 + 4 + 24 = 32 links. f vanishes for c > -1 + delta_p/2, so R = 0 on the
  real slice of the regular tube; the zero function is its holomorphic extension. Real sup
  norm at most 2^-32 x 32 x 2^d d! x e^3.2 < 1.6e-4 (4D), 1.6e-3 (5D) (exact). Zero near the
  flat field, so Y = y. b grows by less than 10^-5. Gauge, centre (c_p is centre
  invariant) and lattice symmetries hold. Empty gas. So the input is in B_rep.
- Sector support. P = 0 on the sectors empty, {x}, {z}: a contributing pair needs both
  faces marked, 24 fine units apart, which no single cell holds (M' >= 16, no wrap). On
  {x, z}: my lattice script (eq4_geom.py) confirms that one direction-1 link at offset
  (1, ..., 1) set to -1 in each cell makes 12 (4D) or 16 (5D) plaquettes -1, all based in
  the two cells, the pair (p, p + 24 e_3) of 12-plaquettes among them, and no flipped link
  on a coarse path. Open sets give positive mass to all four sectors.
- Logic. Three integrals are unchanged and Z_xz strictly increases, so at most one of the
  two inputs obeys (4). HOLDS for both widths, every M' >= 16, every y, any stiffness, the
  circle and 5D.
- Entire variant HOLDS. Uniform polynomial approximation of f(1 - u)/u^2 on [0, 2], times
  u^2, gives P_n -> P uniformly on a fixed torus. d/d eps of log(Z_xz Z_empty/(Z_x Z_z)) at
  eps = 0 is E_xz + E_empty - E_x - E_z of P_n, which tends to E_xz[P] > 0. Note: n and the
  amplitude depend on the torus. That is enough, since the closure claim is for every M'.
- (4a) HOLDS (PROVED, re-derived). With T nonempty, Z_empty = e^A' and w_S is the sum over
  families with union of marks S. In the difference, compatible pairs cancel. One-term
  supports through x and z have |A| >= r + 1; incompatible pairs have
  |A| + |A'| >= r + 1 (r <= (|A| - 1) + 1 + (|A'| - 1)). The b_0 variant gives r + 2 - b_0.
  It is a necessary condition only; decay in r is open, as the note says.
- Scope. (4) refutes the sector-carrying presentation (P). It does not refute a presentation
  at t = 1 alone, or a gas with connecting supports through good cells. The note says both.

## Item (d). Equation (5)

Verdict: HOLDS. Every printed number recomputed exactly; the analytic steps re-derived.

- Noise. Under k_s, V_c = W_c h_c with h_c i.i.d., density e^(s c(h))/z(s), independent of
  U. HOLDS. So the pin strength drops out.
- Tests. 12- and 34-plaquettes of the outgoing cell with even in-plane base sum: 4^d tests on
  disjoint outgoing links (checkerboard). The 12 pivots (8 horizontal, middle 2 of each
  vertical side) share no fine plaquette (perpendicular pairs share no vertex; parallel
  pairs are collinear or 4 apart). So given the rest they are independent, with tilts
  beta |staple sum| <= 2 x 2(d - 1) = B_d = 12, 16. Conjugation moves the deterministic
  factors to one side, so V_P is a translate of the 12-fold convolution. Successive
  conditioning gives (5). HOLDS.
- Monotonicity. The two-point reflection across the bisector of v, w (1 on v's side) gives
  (f*g)(v) - (f*g)(w) = integral over v's half of [F(<x,1>) - F(<Rx,1>)][G(<x,v>) - G(<x,w>)]
  >= 0. So the minimum is at -1. At -1 the integrand in the first link is increasing in
  -c(u), and a larger tilt has an increasing likelihood ratio in c(u), so the density at -1
  falls as each tilt rises. HOLDS (PROVED; float guide agrees: minimum at -1 for 80 random
  tilt draws).
- Characters. Density at -1 = sum_n (-1)^(n-1) n^2 (I_n/I_1)^12; I_3/I_1 = 1 - 4R_1/b; the
  Riccati equation R' = 1 - (2j+1)R/b - R^2 and the first-contact argument HOLD; tail ratio
  bound (25/16) C^12 HOLDS.
- Exact numbers (eq5_exact.py, all PASS). Root checks: A, B, C give u^2 + (2j+1)u/b - 1 =
  0.00111, 0.00722, 0 (b = 12; C = 3/4 is the root itself, still an upper bound since
  R_3 < u_3) and 0.00016, 0.00255, 0.00277 (b = 16). b = 12: 4A^12 = 0.9027 < 0.91,
  9(1 - A/3)^12 = 0.1370 > 0.13, T = 0.01059 < 0.012, lower density 0.2237 > 1/5. b = 16:
  4A^12 = 1.3021 < 1.303, 0.4053 > 0.4, T = 0.0701 < 0.072, lower density 0.0332 > 1/40. All
  hand chains (69/100, 35/100, 7554, 5707, 173/224, 46/100) PASS.
- Independent data path (exact enclosure of the Bessel series, not the note's bounds): the
  true density at -1 with all tilts B_d is 0.296797 (4D) and 0.109567 (5D), above 1/5 and
  1/40.
- Caps and the final step. sqrt(39)/(300 pi) > 13/2000 (exact; true cap 0.006660). N_0 r a =
  0.3328, 0.16, 0.1664 > 1/7 for 4D SU(2), 4D U(1), 5D SU(2); e^(1/7) > 8/7. 4D SU(2):
  0.3328 > 8/25 and 1 + 8/25 + (8/25)^2/2 > 4/3, so > 1/4. Circle: AM-GM bound
  rho(theta) >= rho(0) exp(-(1 - cos(theta/12)) sum t_i), rho(0) >= 1, pi^2 < 10,
  (11/4)^5 < 160, cap > 1/10, all HOLD (float guide: true minimum 0.0444 > 1/160).
- Scope (correction to the RESULT wording, see (g)). The body proves (5) at y = 1/2
  (beta = 2) only. This suffices to refute a budget uniform on [1/2, 2]. It is a bound on the
  joint (single-cell) event under the outgoing law; it is consistent with SHEET (fine
  single-plaquette roots) and with row 1801 section 6.1 (cell form needs delta ~ 10^-6).

## Item (e). Twisted partition masses and v2(l) >= 2k + 9

Verdict: HOLDS (CITED; no new proof in this row).

- "The normalized kernel preserves compatible twisted partition masses in both twins": this
  is (X3) of row 1751 (checked 1752) and the last paragraph of row 1799. Group-blind, since
  int k dV = 1 in each compatible sector. The row gives no proof and labels none. Label it
  CITED.
- v2 statement: on n = l L^K with L odd, v2(u) = v2(l) - 9, and k exact L_c = 4 steps on the
  period u need 4^k | u. So v2(l) >= 2k + 9. This is check 1785 B6 word for word in content.
  Check 1785 also requires k fixed before K; the row omits that rider. The u = n/512 sizes
  are a 4D release object; their 5D reading is UNVERIFIED and not used.
- "No neutral-purity gain follows from (2)": ARGUED, correct. (2) bounds sector ratios at a
  fixed V and says nothing about X(u).

## Item (f). The readout y' and the concern of row 1799 / check 1803

Verdict: HOLDS AFTER CORRECTION. (6) and the Jacobian test hold. The heading over (7)
claims more than its content.

- The readout is row 1781's bulk Hessian readout Y(q) = [D(q) - D(0)]/(4w), q -> 0 after the
  bulk limit. On bare Wilson it is y (checked: 4y w / 4w).
- (6) HOLDS (PROVED, re-derived). With V_c = exp(eps a_c T), the bond exponent has second
  derivative -s a_c^2 c(W_c), the same diagonal term in D(q) and D(0); the covariance of the
  first derivatives gives s^2 sum_z (1 - cos q z_1) Cov(xi_0, xi_z). It matches row 1783
  (5.3) as checked in check 1786 item 3. No bound on (6) is given. So y' is not estimated
  at all in this row.
- J paragraph: ARGUED and labelled so. The row 1770 interval matches the file. The note says
  doubling J is unjustified and the L_c = 4 order-one error is unknown. HOLDS.
- Jacobian test HOLDS (PROVED, re-derived). On one link, Delta c = -m c and
  |grad c|^2 = 1 - c^2, so Delta (1 - c)^2 = 2(1 - c)[1 + (m + 1)c] per link and
  8(1 - c)[1 + (m + 1)c] per face, quadratic part 4(m + 2)|dX|^2. The inverse flow is
  X + O(h|X|^3), so only the Jacobian moves the quadratic term: y -> y - 2h(m + 2). At
  h = 1/32: 5/16 (SU(2), 4D and 5D), 3/16 (circle). This shows the concern of row 1799 and
  check 1803 applies to the bulk Y too: any smooth gauge-covariant change of variables
  shifts it, in every group and dimension, with no physics.
- (7) HOLDS as an identity (PROVED, re-derived): E[h] = lambda_s I by conjugation
  invariance, lambda_s > 0 by pairing g, -g; each loop edge holds one independent noise
  factor, so W_(T_s mu)(r, t) = lambda_s^(2(r+t)) W_mu(4r, 4t); the perimeters 12r cancel in
  C. Correction: the heading "PROVED (physical comparison that removes this ambiguity)"
  overclaims. What is proved is (7). That Y_box is physical, and that the product-Haar
  reference "removes" the ambiguity for (6), are ARGUED. The ambiguity is avoided by a change
  of readout, not resolved for Y. Positivity of the rectangle means is assumed (the note says
  "where C > 0"). Calibration, a signed bound and any link to (6) are open, as the note says.
- Does it address the concern? Partly. It shows that (6), on the straight kernel with the
  product-Haar reference, has no flow-Jacobian term, and that the bulk Y can still be moved
  by a change of variables. It names a block-invariant readout. It proves no decrement of
  any readout. The GUESSED line is correctly labelled.

## Item (g). RESULT against the body; what stays open

Verdict: HOLDS AFTER CORRECTION.

- RESULT sentence 1, "PROVED one-block control of relative integrated weights at thin face
  width": proved, at delta_p = 2^-1200 and delta_b = 1/6, for every input with b <= 160 and
  y in [1/2, 2]. "Return" (ladder update) means that b <= 160 returns; the next use needs
  y' in the window.
- "failure of their exact bad-only product on the repaired class": proved, for at least one
  of two explicit inputs, every M' >= 16, both widths, both twins.
- "The outgoing four-cell budget fails at width 1/20": proved at y = 1/2 only, for any
  alpha_0. Add "at y = 1/2 (beta = 2)". It refutes any window-uniform budget of 1/8.
- Ladder update text: "(2) ... Theorem SHEET" reading must drop SHEET (item (b)); the
  twisted-mass sentence is CITED (item (e)); "removes this ambiguity" is ARGUED (item (f)).
- Nothing else claims more than the body. The labels "author only, hand arguments, no
  Lean, no independent review" are accurate.
- What stays open: (1) closure of B_rep in any gas whose supports cross good cells (needs
  decay of (4a) in r; open even for two marks); (2) analytic closure (holomorphy of C', R' on
  the tube; regularity of H_j); (3) any bound on (6), hence the decrement
  y - 1/2 <= y' <= y - 3/32; (4) a physically calibrated readout and its link to (6); (5) a
  cell-level width: at 1/20 every cell budget <= 1/8 fails at y = 1/2, at 2^-1200 the bound
  holds but row 1804's chimney well stays on the regular side at every width; (6) LB-RHO
  re-run on the new head (UNVERIFIED); (7) existence of the bulk limit of Y.
- Observation for the lead (not a verdict on row 1810): ladders/SU2.md, rung S2, reads
  "check 1813: refuted for alpha_0 <= 3/20 (SMALL-ALPHA)". That verdict is check 1786's,
  not this check's.

## Labels used here

PROVED (checker re-derived or exact-checked): (1), free-link bound, exclusion, (3), (2),
(4), entire variant, (4a), (5) and its table, circle twin, (6), Jacobian test, identity (7).
CITED: (X3) twisted masses (rows 1751, 1799; check 1752), v2 rule (check 1785 B6), row 1804
and check 1807 well data, row 1770 J interval. ARGUED: physical reading of (7); the J
paragraph; "no neutral-purity gain". GUESSED (note's own): Y tracks a physical coupling.
UNVERIFIED: LB-RHO on the new head; 5D reading of the release sizes; Sussman-Alpoge GL3
(not opened; the character formula was re-derived instead).

RESULT: (a) HOLDS AFTER CORRECTION: all four section 7.3 repairs made as definitions (classical head H_j, real sup norm and b <= 160, alpha_0 = 256, fine-face and kernel-bond cell marks), but H_j regularity is open, LB-RHO is not re-run on the new head (UNVERIFIED), the incoming-gas support condition is unstated, and repair 4 does not reach its one-well purpose (row 1804 chimney stays regular at every width, as the note says); (b) HOLDS AFTER CORRECTION: (1)-(3) proved and exact-checked (1/79 in 4D, 1/241 in 5D), constants fixed before M' and K, return of b <= 160 conditional on y' in the window, but the proof uses Lemma COUNT and the Lemma CAP / Theorem E mechanism at width 2^-1200, not Theorem SHEET; (c) HOLDS: (4) is forced by (P), the bump input and its entire variant are in B_rep, so exact bad-only closure fails for at least one input; (4a) holds as a necessary test; (d) HOLDS: every number of (5) recomputed exactly, independent exact enclosure gives densities 0.2968 and 0.1096 at -1, probability > 1/8 (> 1/4 in 4D SU(2)), proved at y = 1/2 only; (e) HOLDS as CITED ((X3); check 1785 B6, rider: k fixed before K); (f) HOLDS AFTER CORRECTION: readout is row 1781's bulk Hessian Y, (6) and the Jacobian shift -2h(m+2) proved, so Y itself is coordinate-dependent; (7) is a proved identity but "removes this ambiguity" is ARGUED; no bound on y' is given; (g) HOLDS AFTER CORRECTION: RESULT matches the body if "at y = 1/2" is added to the width-1/20 failure and SHEET is dropped from (2)'s support; open: connecting-support closure (decay of (4a)), analytic closure, any bound on (6) and the 3/32 decrement, physical calibration, a usable cell width.
