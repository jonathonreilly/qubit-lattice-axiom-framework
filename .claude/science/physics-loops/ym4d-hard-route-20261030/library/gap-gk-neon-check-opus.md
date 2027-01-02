# Check of gap-gk-neon.md (FINISH row 1812), checker row 1819

Checker: Claude Opus 5.5 (row 1819, gap-gk-neon-check-opus).
Object: library/gap-gk-neon.md, author Gemini 4 Neon xhigh (row 1812).
Clone head at start: 08b9c1537 (branch claude/ym4d-hard-route).

## Plan

1. Read the target file in full.
2. Read the context: ladders/SU2.md (rung G-k), gap-sk-dual-neon.md and its check,
   rows 1801/1804/1808 and their checks.
3. Read the cited files at the cited anchors.
4. Check items (1)-(9) line by line. Recompute REG-RARE rationals with exact code
   in a scratch directory outside the clone.
5. Write verdicts. End with one RESULT line.

## Log

- Step 1 (done). Read gap-gk-neon.md in full (391 lines). Read ladders/SU2.md,
  gap-purity-crux-card.md, the RESULT lines of checks 1806, 1807, 1811, 1816.
- Step 2 (done). Read the cited anchors: Theorem V statement (gap-vmf-lip.md L59-75,
  "every unit e"), Lemma D1 (gap-shape-exercise-astra.md L266-280), Proposition CEIL
  (gap-blockcrit-opus.md L266-269 and its ARGUED note), Theorem V (U-tor) of
  gap-tu-retry.md L86-100 (Villain, beta >= 2^14, gauge-invariant gap -> 0), check 1786
  Item 1 (chimney and collar off every W_c), row 1787 Thm 1(4) (m(r) < 2r/(2r+3)),
  check 1806 width table (4D fine cutoff 0.05795 at beta 2, 0.74561 at beta 8).
- Step 3 (done). Hand check of Theorems 1-4, Lemmas D1-S1, V-S1, Prop 7.
  Then scripts, in a scratch folder outside the clone.

- Step 4 (done). Scripts in a new scratch folder `row1819-check` under the session
  temp area, outside the clone. Each run: `python3 -I <script>`, standard library.
  Logs next to each script.
  - `gamma2.py` (exact, Fraction quaternions, normal coordinates U exp(X) on every
    link, truncated degree-2 polynomials; fine torus (Z/4)^4 and (Z/4)^5): Theorem 5 (2).
  - `reg_rare.py`, `reg_rare_b8.py` (exact, outward-rounded brackets for e^x, sqrt,
    I_0, I_1, I_2; pi in (333/106, 355/113)): Theorem 6. Two methods per number.
  - `soft_consts.py` (exact): constants of (5.4), the Bessel ratio, Theorem 3 numbers.
  - `bloch_guide.py` (floats, GUIDE only, decides nothing): Bloch blocks of the
    Theorem 2 Hessian at d = 4, L_c = 2.

## Item 1. INT-GAUGE (Theorem 1)

Checked line by line.
- Product Haar on G_int = SU(2)^(Lambda_int): Poincare constant 3 and LSI constant 2
  per factor (unit S^3, Ric = 2g). Tensorization is standard. PROVED.
- Gradient bound. D_(h_x) acts on the 2d links at x. Bi-invariance gives equal norms
  for left and right derivatives. Cauchy-Schwarz gives the factor 2d. Each link has at
  most 2 endpoints in Lambda_int. So the factor is 4d and (3.1) has 4d/3. PROVED.
- (3.2). mu_V is G_int-invariant: Haar is invariant, Wilson is invariant, and each W_c
  has its endpoints in L_c Z^d. So E[F | G_int-invariant sets] = F_bar (Haar average).
  The law of total variance holds. The gradient of F_bar is an average of transported
  gradients (U_e -> U_e e^(tX) moves (h.U)_e by e^(t Ad X)). So
  Var F <= (4d/3 + 1/gamma_int) E sum |grad F|^2. Upper bound gamma <= gamma_int is
  the infimum over a smaller class. PROVED.
- Twins. S^1: lambda_1 = 1, LSI constant 1 (CITED, standard), same counting: 4d.
  5D: 20/3. PROVED.
- Scope. The theorem is a correct averaging lemma. It gives no bound on gamma_int. The
  ladder phrase "gap >= 3/(4d)" is the orbit constant, not a bound on gamma(mu_V).
- Verdict (1): HOLDS.

## Item 2. BLOCH-GAP (Theorem 2)

Checked every step by hand.
- Quadratic form. At U = I, c(e^B) = 1 - |B|^2/2 + O(B^4) and B = dA + O(A^2). So the
  Hessian of -Psi at (V, U) = (I, I) is beta d*d + s W*W. g_int lies in its kernel and
  H keeps g_int-perp. PROVED.
- Step 1. Hodge split, W(d Lambda) = d' phi, harmonic extension minimizes energy.
  Multilinear extension: each coarse link gets total weight L_c * L_c^(d-1), times
  L_c^(-2): (3.6) ||d Lambda||^2 <= L_c^(d-2) ||d' phi||^2. ||W(h)||^2 = L_c^(2-d)|Lambda||h|^2. PROVED.
- Step 2. High aliases have one coordinate at distance >= pi/L_c from 2 pi Z. (3.7) and
  ||W(A_high)||^2 <= L_c ||A_high||^2 hold. PROVED.
- Step 3. I re-derived W-hat = L_c^(-d/2) S_mu A-hat, R = w(t)/w(t/L_c), the identity
  conj(e^(iq)-1) S = -R (1 - e^(-iq/L_c)), and the shift by L_c^2 times the
  divergence identity. L_c = 2: 4 - R = w(t/2), R_min = 2, omega_* = 2. L_c = 4:
  R = 16(1-u)(1-2u)^2, 16 - R = 16u(5 - 8u + 4u^2) <= 20 w(t/4), R_min = 4 + 2 sqrt 2,
  29/50 < 2 - sqrt 2 < 3/5. The Cauchy-Schwarz step uses sum_mu w_mu^3 <= w_fine^3 and
  w_fine(q/L_c) <= d omega_*. Young's step is correct. (3.8) PROVED.
- Step 4. ||x + v||^2 >= ||x||^2/2 - ||v||^2; then the five coefficients. L_c = 2:
  kappa = d/2^d <= 1/2, t = min(s, beta/2), coefficients t 2^-d, t 2^-d, 2t 2^-d and
  >= beta >= 2t. L_c = 4, d >= 4: kappa <= 40d/4^d <= 5/8, t = min(s, 29 beta/400),
  coefficients >= 3t 4^-d, 4t 4^-d, 8t 4^-d and >= 29 beta/100. (3.4), (3.5) PROVED.
- GUIDE (floats, my own Bloch code, d = 4, L_c = 2, beta = 1, penalty on g_int, 20
  sampled coarse momenta): lambda_min about 0.0471, 0.1902, 0.5666, 0.6917 at
  s = 0.2, 1, 10, 100, all at q = 0. These agree with the note's GUIDE line and lie
  above (3.4). I did no float check at L_c = 4.
- The question: nonlinear law or linearization? Only the linearization. The theorem
  is a bound on the Hessian at one critical point, U = I with V = I. It bounds the
  Gaussian law of that Hessian. It says nothing about mu_(V=I) at beta in [2, 8]. That
  law is far from U = I: Theorem 6 of the same note shows D_e >= 3/5 on a positive
  fraction of links with probability exponentially close to 1, and Theorem 5 shows
  non-convexity. A slow mode of the nonlinear law (for example along a non-convex
  valley) is not excluded. The O(4) spin-wave reading is correct only for the
  Gaussian law: gauge-like spin waves have energy and link norm of the same order q^2.
- Twins: the quadratic form is the same for U(1) (one copy) and for d = 5. PROVED.
- Verdict (2): HOLDS for the linearized (Gaussian) law at V = I. It does NOT rule out
  a slow mode of the nonlinear law. The heading "Absence of an O(4) Goldstone Slow
  Mode" and the ladder text "eliminating O(4) coarse-site Goldstone spin waves as slow
  modes" must add "of the linearized law".

## Item 3. L1-HIGGS with D1-S1 and V-S1 (Theorem 3, Lemmas 4.1, 4.2)

- D1-S1. I re-derived both Sturm-Liouville forms: A_0 and the differentiated operator
  with potential 1 + 2kx, and A_1 with potential 1 + kx, both symmetric for weight
  e^(kx) r with boundary factor e^(kx) r^3. Ground states e^(-2kx/3) and e^(-kx/3)
  give A phi/phi = 1 + 2k^2 r^2/9 >= 1 in both sectors. PROVED.
- V-S1. The proof is the proof of Theorem V (gap-vmf-lip.md L76-190) with S^1 in place
  of S^3. I checked that each step is dimension-free: Delta I_0(k|x|) = k^2 I_0, the
  flux identity, M(rh)e = e_perp + c b(r)(u - m(kr) h) (re-derived from
  V = -grad w + F w), and E(|Me|^2 | r) = |e_perp|^2 + c^2 b^2 (1 - m^2) <= 1. Exact
  tests: phi = h.e with e perpendicular to F gives equality a = I_1/(k I_0); with e
  parallel to F the bound reduces to the Amos bound m >= k/(1 + sqrt(1 + k^2)).
  a <= 1/2 from k I_0 - 2 I_1 >= 0 (series re-derived). PROVED.
- Theorem 3. At L_c = 1 each link has its own field s V_e. Each neighbour e' is in at
  most one plaquette at e for M' >= 3. Along the segment F(t), |F(t)| >= s - 2(d-1)beta.
  Theorem V (for every unit e, as stated at gap-vmf-lip.md L66-75) and a(R) < 1/R give
  influence beta/R_0 per neighbour, 6(d-1) neighbours. The seminorm recursion, the
  averaged sweep P, the spectral-radius step and Lemma D1 are correct. PROVED.
- Numbers (exact): s = 25 beta: alpha_Dob = 18/19, gamma >= 3/19. s = 30 beta: 3/4.
  5D, s = 33 beta: 3/25. U(1), s = 25 beta: 1/19. All HOLD.
- Scope. s > 8(d-1) beta is alpha > 24 in 4D, far above alpha = 3/20. L_c = 1 is the
  case with no blocking (every link is pinned). It is a benchmark only. The table
  entry "+ exponential clustering" has no proof in the body (standard consequence of
  Dobrushin uniqueness; ARGUED here).
- Verdict (3): HOLDS.

## Item 4. SOFT-EQUIV (Theorem 4)

Checked line by line.
- (5.1)-(5.3). With dU invariant under G = G_coarse x G_int, insert the G-average.
  The Wilson part is G-invariant, the kernel part depends on g at coarse sites only.
  This gives the fiber law nu_(U,V) and the marginal exp(Phi_W + log Z_Higgs). PROVED.
- Step 1. The conditional law of g_x under nu is a tilted law on S^3. The g_z-derivative
  of the coupling is linear in g_x with a unit vector. Theorem V with phi = <e', g>
  gives Var <= s^2/4; Lemma D1 and Cauchy-Schwarz give s/(2 sqrt 3). Multiplicity 2 at
  M' = 2 is carried by the adjacency matrix. (5.6) with ||C_2|| = d s/sqrt 3. PROVED.
- Step 2. M = I - (I - C_2)/|Lambda'| is entrywise nonnegative and symmetric, so the
  entrywise iteration and ||M|| <= 1 - (1 - ds/sqrt 3)/|Lambda'| hold. (5.7) gives the
  fiber constant 3(1 - ds/sqrt 3). PROVED.
- Step 3. (5.8): no fine link has two coarse endpoints for L_c >= 2. The covariance
  term: telescoping phi - E phi = sum_t (I - P) P^t phi, only x in {z0, z1} survive,
  Neumann sum (I - C_2)^(-1), ||(I - C_2)^(-1)|| = 1/(1 - ds/sqrt 3). The count
  (s^2/12) * 2 * L_c * 2d gives d L_c s^2/(3(1 - ds/sqrt 3)^2), and C_1 follows. PROVED.
- Step 4. Conditional variance = E Var_(G_int) + Var_nu(phi) <= C_2 E[...|[U]], and
  Var(F~) <= gamma_gauge^(-1) E sum |grad F~|^2 <= C_1/gamma_gauge E sum |grad F|^2.
  (5.5) PROVED. The upper bound gamma <= gamma_gauge is trivial.
- Part (2): the mixed Hessian of log Z_Higgs is Cov_nu(H_c1, H_c2) for c1 != c2, and the
  decay bound (2 s^2/sqrt 3)(ds/sqrt 3)^dist/(1 - ds/sqrt 3) follows from Step 3. PROVED.
- Constants (exact, sqrt 3 bracket): C_1(4,2,1/3) <= 91.4617 < 91.5, C_1(4,4,1/3)
  <= 180.924 < 181.0, C_2(4,1/3) <= 16.918 < 17.0. HOLD. Slip: I_2(1/3)/I_1(1/3) =
  0.0829502 > 0.08295, so the printed "< 0.08295" is false by about 2e-7. The fourth
  power 4.7345e-5 < 4.74e-5 still holds.
- Is it an equivalence? Yes, of uniform positivity: gamma(mu_V) >= gamma_0 > 0
  uniformly in M' if and only if gamma_gauge(mu_V) is, with M'-, beta- and V-free
  C_1, C_2, for 0 <= s < sqrt 3/d.
- With which bare gap? gamma_gauge(mu_V) is the Langevin Poincare constant on
  G-invariant functions of the SAME law mu_V, that is, of the marginal
  exp(Phi_W + log Z_Higgs(U, V; s)). That law depends on V. It is not the bare
  Wilson law. Three gaps stay between it and "the bare order-one 4D SU(2) mass gap":
  (a) log Z_Higgs is extensive; its oscillation grows with the volume, so a
  Holley-Stroock comparison with bare Wilson fails, and no other comparison is given;
  (b) its proved locality rate ds/sqrt 3 is 0.770 at s = 1/3, slow; the size
  "< 5 x 10^-5 per coarse plaquette" is the leading character term only (no cluster
  expansion is proved); (c) a uniform Langevin Poincare gap is not the transfer-matrix
  mass gap; the two are not known to be equivalent. So "proving G-k here is equivalent
  to proving the bare order-one 4D SU(2) mass gap" is ARGUED, not PROVED.
- Window. alpha in (3/20, sqrt 3/(4 beta)) is non-empty only for beta < 5 sqrt 3/3
  = 2.887. So the soft window touches only beta in [2, 2.886] of the target window.
- Twins: (5.5) holds verbatim for U(1) (s/sqrt 2 in place of s/(2 sqrt 3); I
  re-derived C_1^U(1), C_2^U(1)) and for d = 5. The group and dimension enter only
  through gamma_gauge, the open object. The Coulomb-phase failure for U(1) is CITED
  only for Villain at s = 0 and beta >= 2^14 (gap-tu-retry.md L92); for Wilson U(1) at
  beta in [2, 8] and s > 0 it is ARGUED. The 5D failure is ARGUED.
- Verdict (4): HOLDS AFTER CORRECTION. (5.5) and part (2) PROVED. The equivalence is
  with gamma_gauge of the Wilson-plus-log Z_Higgs marginal; the identification with
  the bare Wilson gap, and with the mass gap, is ARGUED. Fix the 0.08295 decimal.

## Item 5. INTERIOR-WALL (Theorem 5)

- (1) Kernel-free slices and the star at (1,1,1,1) mod L_c: re-derived. PROVED.
- (2) Exact replay (gamma2.py, own code). At U* on (Z/4)^4: c(U_p+) = c(U_p-) = 0,
  |grad F|^2 = 10, |Hess F|_HS^2 = 48, Ric = 20, Hess(-Psi)(grad F, grad F) = -36 beta
  (4 plaquettes at c = -1 with n = 2, 20 at c = -1 with n = 1, 12 at c = 0). So
  Gamma_2(F)(U*) = 68 - 36 beta. Rectangle: divergence zero, ratio (12 - 48 beta)/6 =
  2 - 8 beta. 5D on (Z/4)^5: 68 - 52 beta and 2 - 10 beta. U(1) (J_3 entries only,
  Ric = 0): -36 beta. No link of any touched plaquette lies on a coarse path for
  L_c = 2 or 4, in 4D and 5D. All HOLD.
  Caveat at s = infinity: the law lives on {W_c = V_c}. U* as written (all other links
  I) lies there only when V = I. Change only coarse-path links to meet the constraint;
  no touched plaquette contains one, so the value does not change. Minor.
- (3) First part. The proof says "any admissible fixing forest leaves at least 7 free
  links at v" for the prescribed v = (1,1,1,1). That is false: a forest can contain all
  8 links at v. Proposition CEIL only gives SOME vertex of Q with F-degree <= 1. That
  vertex may carry kernel links. The method of gap-blockcrit-opus.md is defined for
  bare Wilson; the note does not define it for the kernel law. If kernel couplings
  enter the influence matrix as nonnegative extra entries and plaquette entries stay
  x (Theorem V is field-uniform), then CEIL carries over for every finite s by
  monotonicity of the spectral radius. So the claim holds after this repair for finite
  s; at s = infinity the method is not specified (UNVERIFIED). The threshold
  arithmetic (2/3)(sqrt 10 - 2) = 0.7749 < 4/5 HOLDS.
  Second part (post-4-cube, L_c = 2, s = infinity): the graph count is right
  (K_(2,2,2) minus one vertex, lambda = 1 + sqrt 5, sqrt 5 - 1 < 5/4 since
  5 < 81/16). But it again assumes one fixed link at u, and "integrating out the Type
  (3,4) stars only adds further interactions" is not shown for influence bounds. ARGUED.
- (4) CITED from rows 1783, 1786 (check 1786 Item 1: chimney and collar off every W_c).
  HOLDS as a cited fact. It is at L_c = 4 only; the executive summary lists the
  sup-over-exterior failure for L_c in {2, 4}.
- The question: do these concern the method only? Yes, all four. (2) refutes the
  pointwise criterion CD(rho, infinity) on G-invariant functions; it does not bound
  gamma(mu_V) from above (a gap can exist with negative Gamma_2 somewhere). The Bochner
  ratio refutes a pointwise curvature bound on one tangent vector. (3) shows the
  worst-case influence matrix has spectral radius >= 1; the criterion gives no bound.
  (4) shows that a sup over frozen exteriors is small; typical exteriors are not
  examined. None of them is an obstruction to G-k itself.
- Verdict (5): HOLDS AFTER CORRECTION. Gamma_2 = 68 - 36 beta and the Bochner value
  PROVED (exact replay). The vertex-block Dobrushin step at the prescribed vertex is
  wrong as written; the s-uniform claim holds for finite s only after the monotonicity
  repair. The post-4-cube bound is ARGUED. All four are method failures.

## Item 6. REG-RARE (Theorem 6)

- (1) The set I: some transverse coordinate odd (L_c even), so no coarse path; two
  direction-1 links in one plaquette differ by +-e_nu, which flips the parity; |I| =
  |Lambda|/2 (side L_c M' even). PROVED.
- (2)-(3). Given U_(I^c), the I-links are independent tilted laws with
  |F_e| <= 2(d-1)beta, free of V and s. D_e = 2(d-1) - (r/beta) c. r m(r) increases.
  The SD bound m(R) < 2R/(2R+3) (row 1787 Thm 1(4)) is consistent with the Amos bound;
  exact check at R = 12, 24, 48: m <= 0.87785, 0.93818, 0.96892, all below 2R/(2R+3).
  {c <= 1 - eta} is inside {D_e >= 3/5}; the density e^(rc) sqrt(1 - c^2) has monotone
  likelihood ratio in r, so the tail is >= p_d(beta). (6.4) PROVED.
- Exact recomputation (reg_rare.py, reg_rare_b8.py). Method A: Riemann lower sum on
  [a_0, 1 - eta], 400 cells, over an upper bracket of pi I_1(R)/R. Method B: one minus
  an upper Riemann sum on [1 - eta, 1] over a lower bracket (20000 cells at beta = 8).
  | quantity | claim | method A | method B |
  |---|---|---|---|
  | p_4(2) | 111287/250000 = 0.445148 | 0.477438 | 0.481524 |
  | p_4(4) | 21163/125000 = 0.169304 | 0.180725 | 0.177604 |
  | p_4(8) | 2023/100000 = 0.020230 | 0.021523 | 0.021506 |
  | p_5(2), p_5(4), p_5(8) | 0.447401, 0.170258, 0.020352 | 0.480005, 0.181772, 0.021655 | 0.484182, 0.178676, 0.021639 |
  | U(1) 4D p(2), p(4), p(8) | 0.064127, 0.013733, 0.000883 | 0.068621, 0.014697, 0.000945 | 0.125226, 0.028873, 0.001348 |
  | 6(1 - m(12)) | 146581/200000 = 0.7329050 | 0.7329052 (bracket upper 0.7329052) | - |
  All claims HOLD by both methods. The margin of 146581/200000 is about 2e-7.
  One-cell bounds (exact): (111/200)^128 = 1.86e-33 < 1e-32; (831/1000)^128 =
  5.116e-11 < 5.2e-11; (49/50)^128 = 0.0753 < 0.08. HOLD.
- Scope. The event is the GLOBAL regular set (all links regular). Its rarity is a
  method failure for global REG conditioning. It says nothing against a local use of
  Lemma REG on good regions.
- Verdict (6): HOLDS.

## Item 7. FRUST-BG (Proposition 7)

- Holonomies: (1,2) coarse plaquettes -1, all others +1 (M' even). Checked.
- (1) Central V gives global conjugation invariance. Site RP across x_mu = 2k: no
  plaquette or coarse path crosses the plane, terms inside the plane are Theta-fixed and
  can be split, V^fr is reflection-symmetric (central entries). PROVED (standard
  Osterwalder-Seiler form, CITED by type).
- (2) Subadditivity of theta (bi-invariant distance) gives sum theta_i >= pi; the
  tangent bound at pi/4 holds on [0, pi]; so sum c <= 2 sqrt 2, equality at a common
  axis. The explicit point exists: the two spokes ((1,0), e2) and ((1,1), e2) equal
  e^(pi n/4), the right coarse edge links equal n, all else I (I solved the four
  plaquette equations). The note does not say which two spokes. Corner plaquette at a
  coarse vertex is a loop based there, so G_int-invariant. PROVED.
- (3) Bianchi identity on two stacked unit cubes, subadditivity, theta(W g W^-1 g^-1)
  <= 2 theta(W), tangent bound at theta_*/8 <= pi/8. c(e^(-pi n1/4) e^(pi n2/4)) =
  (1 + cos alpha)/2 re-derived; 8(1 - cos(pi/16)) = 0.15372 > 0.1537. PROVED
  (deterministic inequality; the float Bianchi check of the note is not needed).
- Consequence: the slow mode needs long-range order of n_z. ARGUED, OPEN; labelled so.
- Verdict (7): HOLDS (parts 1-3 PROVED; consequence ARGUED, as labelled).

## Other section: 6.3 (1)

The note labels the "unpaid intermediate-curvature gap" PROVED from check 1806. Check
1806 (width table) gives the 4D fine cutoff of the specified SHEET test as 0.74561 at
beta = 8 (the note's 0.7457 is a valid upper value) and 0.05795 at beta = 2 (the
note's 0.0616 is not on file; it is true only as a weaker upper value). Check 1806 also
records that a sharper count pays width 3/50 > 0.05795. So these are reaches of one
test, not ceilings of SHEET. The paragraph is ARGUED (method reach), not PROVED.

## Item 8. U(1) and 5D readings (twin test, crux card section 3)

| Result | U(1) twin | 5D | Reads group or dimension? |
|---|---|---|---|
| INT-GAUGE | verbatim, 4d | verbatim, 20/3 | no |
| BLOCH-GAP | same form | same form | no (note says so) |
| L1-HIGGS | verbatim, s > 24 beta | s > 32 beta | no (note says so) |
| SOFT-EQUIV (5.5) | verbatim, s < 1/(4 sqrt 2) | verbatim, s < sqrt 3/5 | no; only gamma_gauge can, and its Coulomb-phase failure is ARGUED (CITED only for Villain, s = 0, beta >= 2^14) |
| INTERIOR-WALL | -36 beta (fails for every beta > 0) | 68 - 52 beta | no; the method fails for all three |
| REG-RARE | rationals hold | rationals hold | no |
| FRUST-BG | Z_2 in place of SO(3) | verbatim | only the symmetry of the order parameter; for G-k both twins give the same conclusion (gap collapse if ordered) |

Every PROVED statement passes the twin verbatim. No PROVED statement of the note reads
the group or the dimension. The note says this for most items; its line "In this
window, G-k does read both the group and the dimension" rests on the ARGUED
Coulomb-phase step and on the open gamma_gauge.
Verdict (8): HOLDS AFTER CORRECTION (the twin readings are right; the soft-window
"reads group and dimension" is ARGUED).

## Item 9. Does the RESULT claim more than the body proves?

Yes, in three places; more outside the RESULT.
1. RESULT (4): "proving soft-kernel G-k is equivalent to the bare order-one
   gauge-invariant gap". The body proves equivalence with gamma_gauge(mu_V), the
   G-invariant Poincare constant of the Wilson-plus-log Z_Higgs marginal (V-dependent).
   The identification with bare Wilson, and with the mass gap, is ARGUED (Item 4).
2. RESULT (2): "ruling out O(4) Goldstone slow modes in link metric". True only for the
   linearized Gaussian law at V = I (Item 2).
3. RESULT (5): the vertex-block Dobrushin failure "for all s" uses a false step at the
   prescribed vertex; it holds for finite s after a monotonicity repair; the
   post-4-cube bound is ARGUED (Item 5).
Outside the RESULT: the ladder update "Every local/pointwise spectral-gap method is
now PROVED blocked" (four named criteria only; all are method failures); the
executive summary lists sup-over-exterior failure for L_c in {2, 4} (proved at L_c = 4
only); the table's "+ exponential clustering" (no proof in body); 6.3 (1) labelled
PROVED (method reach only); the decimal I_2(1/3)/I_1(1/3) < 0.08295 (false by 2e-7).
The lead's SU2.md G-k row repeats "soft-kernel G-k EQUIVALENT to the bare order-one
gap"; it should read "equivalent to the G-invariant gap of the Wilson plus induced
coarse-action marginal; identification with bare Wilson ARGUED".
The RESULT's (1), (3), (6), (7), the Gamma_2 and Bochner values of (5), and the
headline OPEN verdict are what the body proves.
Verdict (9): the RESULT OVERCLAIMS in (2), (4) and (5).

## Provenance

Checker Claude Opus 5.5, one pass, own derivations and own code. Exact scripts use a
different data path from the author's (my own quaternion polynomial expansion; my own
bracket arithmetic, with a second complement method for every p value). The float
Bloch run is GUIDE only. No Lean run. Not committed, not pushed.

RESULT: (1) INT-GAUGE HOLDS: gamma_int/(1 + (4d/3) gamma_int) <= gamma(mu_V) <= gamma_int PROVED (orbit Poincare 3 and LSI 2 tensorized, factor 2d x 2 = 4d, law of total variance under G_int invariance), U(1) 4d and 5D 20/3 hold; it gives no bound on gamma_int; (2) BLOCH-GAP HOLDS for the linearized law only: (3.4) 2^-d min(s, beta/2) at L_c = 2 and (3.5) 3 4^-d min(s, 29 beta/400) at L_c = 4, d >= 4 re-derived step by step (R, K_R = 1 and 20, R_min, omega_*, kappa), own float Bloch GUIDE values 0.0471, 0.1902, 0.5666, 0.6917 agree; it is the Hessian at U = V = I and does NOT rule out a slow mode of the nonlinear law at beta in [2, 8]; (3) L1-HIGGS with D1-S1 and V-S1 HOLDS: both S^1 lemmas re-derived (V-S1 is a dimension-free transcription of Theorem V), gamma >= 3(1 - 6(d-1)beta/(s - 2(d-1)beta)) for s > 8(d-1)beta, 3/19, 3/4, 3/25, 1/19 exact; benchmark only (alpha > 24, no blocking), clustering ARGUED; (4) SOFT-EQUIV HOLDS AFTER CORRECTION: (5.5) and the Hessian decay PROVED with M'-, beta-, V-free C_1, C_2 (C_1 < 91.5, 181.0, C_2 < 17 exact), a true two-sided equivalence, but with gamma_gauge(mu_V), the G-invariant gap of the V-dependent Wilson-plus-log Z_Higgs marginal; identification with the bare Wilson gap and with the mass gap is ARGUED (extensive perturbation, no comparison, Langevin gap is not the transfer-matrix gap); window non-empty only for beta < 2.887; I_2/I_1(1/3) < 0.08295 is false by 2e-7 (fourth power bound holds); (5) INTERIOR-WALL HOLDS AFTER CORRECTION: Gamma_2 = 68 - 36 beta (5D 68 - 52 beta, U(1) -36 beta) and Bochner 2 - 8 beta (5D 2 - 10 beta) PROVED by exact replay, kernel-free in 4D and 5D; vertex-block Dobrushin step at the prescribed vertex is false as written (a forest can fix all 8 links), s-uniform claim holds for finite s by monotonicity only, s = infinity UNVERIFIED, post-4-cube bound ARGUED; chimney CITED at L_c = 4 only; all four failures concern the method only, none bounds gamma(mu_V); (6) REG-RARE HOLDS: (6.4) PROVED, p_4(2) >= 111287/250000, p_4(4) >= 21163/125000, p_4(8) >= 2023/100000, 6(1 - m(12)) >= 146581/200000, the 5D and U(1) rationals and the one-cell bounds all reproduced exactly by two methods; scope is the global regular set; (7) FRUST-BG HOLDS: RP, SO(3) symmetry, S^2 ground manifold (explicit spokes found) and the 8-face Bianchi stiffness PROVED, LRO ARGUED as labelled; (8) twin and 5D readings HOLD AFTER CORRECTION: every PROVED statement passes the U(1) twin and 5D verbatim, so none reads group or dimension; the soft-window "reads group and dimension" is ARGUED; (9) the RESULT OVERCLAIMS in (2) (linearized only), (4) (bare gap identification ARGUED) and (5) (Dobrushin s-uniformity); outside it, "every local/pointwise method PROVED blocked", 6.3 (1) as PROVED, "+ exponential clustering" and the SU2.md G-k row overclaim; headline OPEN verdict stands.
