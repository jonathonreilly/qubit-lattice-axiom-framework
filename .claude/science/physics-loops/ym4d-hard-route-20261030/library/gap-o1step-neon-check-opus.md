# Check of gap-o1step-neon.md (row 1783): FINISH row 1786

Checker: Claude Opus 5.5 (this row). Author of the checked note: Gemini 4 Neon xhigh.
Status: DONE (see the end of the file).

## Plan

1. Read library/gap-o1step-neon.md in full.
2. Read the context: direction row 1781 section 6, check 1785, rows 1753/1757/1763
   (Theorem WELL, lean/well/WellCert.lean), rows 1754/1766/1769, ladders/SU2.md,
   row 1779 staple class C_x.
3. Item 1 CHIMNEY-WELL: geometry (disjointness from W_c), criticality, own exact
   Hessian replay (python3 -I, fractions, scripts outside the clone), gauge
   quotient, non-global, barrier, staple realisability, V = I, scope, novelty,
   U(1) twin, 5D.
4. Items 2-5: LB-RHO, SMALL-ALPHA (find Lemma D1, Theorem V), BAD-SPIKE / CS,
   L4-TREE (G(pi) = 24660/25823, bound (7.1), U(1) range, 5D sign).
5. Item 6: section 7.3 repairs.
6. Item 7: RESULT scope; C_x; ladder SU2 rung S1.
7. RESULT line.

## Log

- Step 1 done. Pin: clone HEAD 27985a201 (branch claude/ym4d-hard-route). Read in full:
  gap-o1step-neon.md (354 lines). Read row 1781 section 6 (lines 149-240), check 1785
  lines 225-270, row 1753 in full.
- Item 1, exact replay done. Own code (python3 -I, fractions; scratch folder
  chimney-check-1786 under the tmp tree, not in the clone): own quaternion product, own
  interaction fields by linearity, own Hessian by multilinear expansion in U_l = U*_l exp(x_l),
  own Bareiss. Results: 24 unit quaternions; max |f_AB|^2 = 3.2429 < 325/100, max |f_M|^2 =
  0.00068 < 1/1000; 0 of 36 tangent derivatives nonzero; diagonal blocks -c_l I; all 36
  leading minors of -H positive, every Bareiss division exact; smallest LDL pivot 0.098933
  (index 33); F(U*) = 12.44983, F(U**) = 12.47170, difference 0.021867 > 218/10000. Float
  cross-check on a different data path (finite differences through the true exp map, numpy):
  largest Hessian eigenvalue -0.00997, entrywise match to the exact Hessian within 1e-7.
  Float check of hand Step 1 at f = 0: 17 zero modes, largest nonzero eigenvalue -1.74, no
  positive eigenvalue. U(1) twin: exact margin E(1/2) - (5 + 2 sqrt 2) > 0.1769 > 17/100.
  Finding: the frozen bottom fine square H_0 H_1 H_2 H_3 = (1)(1)(1)(-1) = -1. The chimney
  sits on a fine plaquette at exact centre frustration.
- Step 2 done. Read: row 1754 FL2 eq. (1)-(7) (lines 93-172); row 1766 eq. (3), (10), (11)
  (lines 70-84, 186-212); check 1769 item 4 and RESULT; Lemma D1 (gap-shape-exercise-astra.md
  lines 266-300) and its check (gap-shape-check-opus.md item 1, HOLDS); Theorem V
  (gap-vmf-lip.md lines 59-78) and its check (gap-vmf-lip-check-opus.md lines 9-33, and
  section 2, Corollary V1, HOLDS); gap-blockcrit-opus.md lines 25-36; row 1779 lines 53-112
  (C_x); ladders/SU2.md. Not read: lean/well/WellCert.lean beyond the name `staple_cap`
  quoted in check 1785 (no Lean was run here).
- Steps 3-6 done (verdicts below). Scripts, all in /private/tmp/claude-501/chimney-check-1786/
  (sha256 prefix): replay.py 1d783564e2585da8 (exact certificate), fd.py 0cded9435f717b3c
  (float Hessian, other data path), step1.py c83819aef6ebf598 (float, hand Step 1), u1.py
  980d4607d2e952b5 (exact U(1) margin), l4tree.py a2e0b4dc683a95a8 (sympy G(pi), float scan).

## Item 1. Theorem CHIMNEY-WELL

Verdict: HOLDS AFTER CORRECTION. The mathematics holds. The scope words do not.

**Geometry. HOLDS (checked by hand here).** The 12 vertices are {1,2}x{1,2}x{1,2,3}x{2}.
A link on a straight coarse path W_c has at least d - 1 = 3 coordinates divisible by 4.
Every chimney vertex has all coordinates in {1,2,3}. Every vertex of a one-plaquette collar
has at most one coordinate in {0,4}. So no chimney link and no collar link lies on any W_c.
I listed the 24 plaquettes of A_i, B_i, M_i: exactly 9 contain two or more chimney links
(4 bottom, 4 top, 1 middle). The outer counts are 4 on A_i and B_i and 3 on M_i in 4D.

**Critical point. HOLDS.** The staples are defined as f_l := c_l U*_l - I_l(U*). So U* is
critical by construction. The replay confirms the total field c_l U*_l with c_l > 0 and 0
nonzero tangent derivatives.

**Hessian certificate. HOLDS (replayed with own exact code).** See the log. All 36 leading
minors of -H are positive. There is no gauge quotient to take: with f != 0 and a frozen
exterior, no gauge move at a chimney vertex is a symmetry, and -H is positive definite on all
36 tangent directions. The float path gives largest eigenvalue -0.00997 b. So the well is
strict but shallow in curvature.

**Non-global. HOLDS.** F(U**) - F(U*) = 0.021867 > 218/10000. U** is only a witness; it is
not critical (largest tangent derivative 0.048).

**Barrier proportional to beta. HOLDS (constants not computed).** At a fixed exterior the
law is proportional to exp(beta F_chim), with f in plaquette units. The Lipschitz test
function argument of row 1753 Corollary W3 applies word for word. The size of delta is not
computed here or in the note.

**Physical staples. HOLDS in d = 4 and d = 5.** Each outer staple has one far link. With the
side links set to 1, the staple is its far link. I checked that far links of different outer
plaquettes are distinct, are not side links, and are not H^bot, H^top or coarse-path links.
Shared side links (for example the direction-4 link at a middle vertex, common to A_i, B_i,
M_i, M_(i-1)) all take the same value 1, so there is no conflict. The norms are below k unit
vectors (k = 4 on A, B; k = 3 on M), and k >= 2 unit vectors fill the ball of radius k. In
d = 3 the M links have one outer staple of norm exactly b, so |f_M| = 0.026 cannot occur.
The note says this in a garbled paragraph (line 81) and then restricts to d >= 4. Correct.

**V = I and every Re V_P = +1. HOLDS, and more.** No chimney link is on a coarse path. So the
conditional law does not depend on V or on alpha_0 at all. It holds at every V.

**Correction (a): the well sits on a fine plaquette at exact centre frustration.** The
frozen bottom square is a fine plaquette with holonomy H_0 H_1 H_2 H_3 = (1)(1)(1)(-1) = -1
(replay). The hand proof needs this twist; it is the source of the S^2 of ground states. So
the chimney is outside the coarse bad set U_bad(V; delta_0), but inside the fine bad set
U_bad(U; delta_0) for every delta_0 in (0, 1]. Row 1781 defines U_bad "for any coarse or
fine configuration", and the input class B uses the fine set. Persistence (implicit
function theorem) gives a well also when the bottom trace is moved slightly above -1, on a
window of unknown size. Thus a fine-regular instance exists only for delta_0 below that
unknown window. That is OPEN.

**Correction (b): what it refutes.** PROVED: for this 12-link interior block of an L_c = 4
cell, in d >= 4, at every V (so at V = I), and for every alpha_0 in [0, infinity], the sup
over frozen exteriors of the inverse Poincare constant grows at least like exp(delta beta/2).
So no beta-uniform frozen-exterior block gap exists off the coarse bad set. This refutes the
note's L_c = 4 reading of CT4g ("off coarse U_bad(V; delta_0)"). It does not touch CT4g as
row 1753 section 9 states it (the L_c = 2 coarse-plaquette block, holonomy away from -1). It
does not refute Lemma O1-STEP, which neither assumes nor asserts CT4g. "Any boundary-supported
fat or heat kernel": ARGUED (the term is not defined; the claim holds for any kernel that
reads only links on coarse paths).

**Correction (c): row 1753 (R4) is not settled.** (R4) asks for wells of the L_c = 2
coarse-plaquette block at V = 1 without centre frustration. The chimney is another block, and
it has centre frustration on a fine plaquette. "Settles (R4) in the affirmative" FAILS.

**New well or relocated? ARGUED.** It is a new block and a new certificate (9 plaquettes, no
kernel term, interior of an L_c = 4 cell). The mechanism is row 1753's (section 5.1): a
central -1 twist gives a sphere S^2 of ground states, and tuned staples select two points of
it. The twist moves from the coarse holonomy (through the kernel term a) to a frozen fine
plaquette. The certificate method (f := cU* - I(U*), rational unit squares, Bareiss) is also
row 1753's.

**Hand proof. Step 1 HOLDS (float check); Steps 2-4 ARGUED.** Float: at f = 0 the orbit has
17 zero modes and the rest are negative (largest -1.74); E'(1/2) = 0.0093 > 8/1000 and
E'(13/25) = -0.0170 < -16/1000. Steps 2-4 are implicit-function sketches with no constants.
I did not check them line by line. The theorem rests on the certificate, so conclusion (1)
is PROVED by exact computation (author and this checker, two implementations of one method;
not Lean-checked); (2) and (3) are PROVED by the W2-W3 arguments.

**U(1) twin. HOLDS.** The path argument through phi in {0, pi} is right; the abelian product
of the bottom faces is -1 at phi = 0 and of the top faces is -1 at phi = pi. Exact margin
E(1/2) - (5 + 2 sqrt 2) > 0.1769 > 17/100 (u1.py, with pi < 3.1416).

**5D. HOLDS.** Place the chimney at x_5 = 2. The caps rise to (6b, 5b). The certificate is
dimension-free once realizable. As with row 1753, this test reads the group sphere, not the
dimension.

## Item 2. Theorem LB-RHO

Verdict: HOLDS. The consequence paragraph has arithmetic errors (ARGUED part only).

- (4.1) HOLDS. The map Psi_theta is a triangular left translation, so it keeps Haar measure.
  The product telescopes to e^(theta J_3) W_(c0). Coarse paths are disjoint, so other kernels
  are unchanged. Collinear links share no plaquette, so each of the 24 plaquettes holds one
  shifted link, and averaging +theta and -theta cancels the sine term. Global conjugation by
  J_1 gives Phi'(V^theta) = Phi'(V^-theta). Jensen is not even needed: Re U_p <= 1 holds
  pointwise. The bound holds for every alpha_0 > 0 and every M' >= 4.
- (4.2) HOLDS. Six coarse plaquettes hold c0, each with trace cos(theta) > 0, so both points
  are regular and the bad part vanishes. Supports with |X| <= 3 through c0 are trees (girth 4),
  so gauge invariance removes them. The rest costs at most 2 e^(-4 kappa_0) rho_0. Exact:
  2 * 169^2 = 57122 > 56644 = 238^2, so 1 - cos(pi/8) < 1/13.
- (3) HOLDS. With y' >= y - 1/2, rho_0 > ((108/13) y - 6) e^(4 kappa_0) for all y >= y_a. So
  Lemma AN-WSTEP fails for every fixed choice of constants. This is row 1754 (7) moved from the
  C^2 norm at y -> infinity to row 1781's analytic sup norm at finite y.
- (4) HOLDS. 36 - 192/13 = 276/13; 138/13 > 21/2. A single-plaquette f(s_p) with f'(0) = 0 has
  norm 6 e^(4 kappa_0) sup|f| (six plaquettes of size four per link); HOL-E gives
  s_p(T^4) = E_sigma. f'(0) = 0 keeps Y(0+) = y.
- Consequence paragraph (ARGUED): three corrections. (i) The text first writes
  gamma = -+3/(8y), then corrects itself mid-sentence to -+3/(16y) = -+3/8 at y = 1/2; the
  second is right (f''(0) = +-3/2). (ii) The target margin (11/(12 pi^2)) log 4 - 3/32 is
  0.0350, not 0.0608. So 0.233 is about 6.7 times the margin, not 3.8 (or 3.7 in section 1).
  The conclusion only gets stronger. (iii) "Admissible |gamma| scales as sigma_0^(-4) by
  HOL-E" misreads HOL-E: (6.1) is an upper bound on gamma, not an admissibility statement.
  sup|f_+-| < 1.54 is a float. Row 1766 (3) with n = 3 does give the shift (5/4) gamma g_bar.
- U(1) twin HOLDS (angle translation). 5D: 32 y' - (128/13) y HOLDS; "y' = 4y + O(1)" is the
  tree value of Proposition L4-TREE (5D), ARGUED beyond tree level.

## Item 3. Theorem SMALL-ALPHA

Verdict: HOLDS AFTER CORRECTION (one citation).

- Citations. Lemma D1: found at gap-shape-exercise-astra.md lines 266-339; check
  gap-shape-check-opus.md item 1 HOLDS (spectral gap at least 3 for every tilted law on S^3,
  sharp at h = 0). The note quotes it correctly. Theorem V: lines 59-78 of gap-vmf-lip.md are
  the covariance bound |Cov(phi, h.e)| <= a(|F|) <= 1/4. The shift bound the note uses,
  |E_(mu_h) phi - E_(mu_h') phi| <= |h - h'|/4, is Corollary V1 (lines 209-220), checked in
  gap-vmf-lip-check-opus.md section 2, HOLDS. Correction: cite Corollary V1. The math holds.
- (5.3) HOLDS. It is row 1754 (1)-(2) with s = kappa_H: D(q) - D(0) =
  kappa_H^2 sum_z (1 - cos q z_1) Cov(xi_0, xi_z).
- Step 1 HOLDS. G_g fixes non-coarse vertices, so it keeps Phi and Haar and conjugates each
  W_c at its two coarse ends. Global left multiplication keeps every bond term and rotates
  T by Ad(h); the Haar mean of h^-1 T h is 0. So E_(mu_U)[xi_c] = 0 and (5.4) follows.
- Step 2 HOLDS. P_y is an orthogonal projection, which gives (5.5). Case 1: the
  differentiation formula, |grad <kappa W v, g_x>| <= kappa, D1 and Cauchy-Schwarz give
  c = kappa/3. Case 2: Corollary V1 with |Delta h_x| = kappa |g_y - g'_y| gives c = kappa/4.
  The Euler-step matrix (1 - eps) I + eps c A has nonnegative entries, so the componentwise
  iteration is valid. Small gap, filled here: passing s_y(S_eps^n f) to s_y(f_t) needs lower
  semicontinuity (H^1 weak limits for a_y; uniform convergence on C for delta_y, since each
  P_x maps C to C). Both hold.
- Step 3 HOLDS. Translation invariance gives 2 G_(0,z) + G_(0,z+e2) + G_(0,z-e2). The shift
  by e_2 does not change z_1, giving the factor 4/3. (1 - cos q z_1)/(4w) <= z_1~^2/8. Torus
  walks lift to Z^4 walks. -d^2/dq^2 [1 - c(6 + 2 cos q)]^(-1) at 0 = 2c/(1 - 8c)^2 (I
  re-derived it). c = kappa/3 gives kappa^3/(3 - 8 kappa)^2; c = kappa/4 gives
  kappa^3/(12 (1 - 2 kappa)^2). Arithmetic: (3/10)^3/(3/5)^2 = 3/40 < 1/10;
  (2/5)^3/(12 (1/5)^2) = 2/15 < 1/6. Both bounds increase in kappa, so all smaller alpha_0
  are covered.
- Consistency (ARGUED): row 1754's tree value y' = y holds as beta -> infinity at fixed alpha,
  that is kappa_H -> infinity. At fixed kappa_H < 1/2 the coarse-site gauges are disordered
  and the response is O(kappa_H^3). No conflict.
- Scope: it refutes O1-STEP only for alpha_0 in (0, 3/20]. O1-STEP chooses alpha_0, so this
  is a necessary condition alpha_0 > 3/20, not a refutation of O1-STEP.
- U(1) twin: arithmetic 1/192 < 1/6 checked; the TV and oscillation route is UNVERIFIED (not
  re-derived). 5D: 10 neighbours, kappa^3/(12 (1 - 5 kappa/2)^2); at kappa = 1/3 it is
  1/9 < 1/6. HOLDS.

## Item 4. Theorem BAD-SPIKE and Lemma CS

Verdict: HOLDS AFTER CORRECTION. Parts (1) and (3) and Lemma CS hold; part (2) holds for
subsequential limits; part (4) is ARGUED, not PROVED; part (5) is ARGUED and one step is in
doubt.

- (1) HOLDS. On the regular tube Re(2 - s_p) > delta_0, so |w^2 + eps^2| >= delta_0^2; |s_p| <
  1 + cosh 1 < 11/4; 6 * 121 * 8/(16 * 363) = 1 exactly, so the norm is at most rho_0. The
  spike is O(|x|^4) at I, so Y = y. This is a real loophole: the norm never sees configurations
  with Re U_p <= -1 + delta_0, and there the spike is up to 4A/eps^2.
- (2) HOLDS for weak subsequential limits. U^frust has every fine plaquette -1 and every W_c =
  +1 (checked: a_mu(x + e_nu) = a_mu(x) and a_nu(x + e_mu) = a_nu(x) + 1 for mu < nu). The
  algebra for h_eps and both lower bounds check. Corrections: the limit measure on the flat
  variety is not shown to be unique (the variety has reducible strata where the normal Hessian
  degenerates), and "fine gauge transformations act freely" is false at reducible
  connections. Both are ARGUED. The conclusion along a subsequence is enough for the use.
- (3) HOLDS for the number. I_4 < 1/6 + 5/64 = 47/192; each step re-derived. (The true value
  is about 0.155, so 4 I_4 is about 0.62.) The FSS placement is CITED (theorem number
  UNVERIFIED); FSS is for the ungauged O(4) model, and (6.2) is a gauged model over flat
  backgrounds with free torus holonomies, so its use there is ARGUED.
- (4) ARGUED, not PROVED. It assumes uniform membership in epsilon. The Montel step is a
  sketch. The lower bound on Z_0(I) treats only W = I; flat W with nontrivial torus
  holonomy need a seam estimate that is not given. The upper bound via N_c/4 edge-disjoint
  (1,2) plaquettes and concavity (four angles summing to at least pi/3) does hold.
- (5) ARGUED, as labelled. "D_(Phi'_0)(0) = 0 by flat holonomy" is not shown: a uniform
  rotation of all direction-2 links is a flat coarse field with nontrivial torus holonomy, and
  in an ordered phase its cost is a twist free energy that need not vanish. So the Proca kill
  for alpha_0 > 3/20 is OPEN.
- Lemma CS: HOLDS as stated (under its hypothesis that O1-STEP holds). Checked: only N_c
  direction-2 links move, so the remainder term is 2 rho_0; Cauchy on |t| <= sigma_0/8 gives
  C_2; the integral of Var(Q) over [mu_a, mu_b] equals E_(mu_b) Q - E_(mu_a) Q in
  [0, 6144 A N_c] (|P(Lambda)| = 1536 N_c). Scope correction: the bound grows like
  (mu_b - mu_a)^(1/2), and the full range is [0, eps^(-2)]. So it controls f' from Wilson
  (lambda = 0) to the spike (lambda = 1) only up to order 1/eps. It excludes local jumps, not
  a change over the whole path. It refutes nothing by itself.
- Twins: U(1) and 5D readings ARGUED (A_5D = 6A/8 and 10 * 4^5 = 10240 check).

## Item 5. Proposition L4-TREE

Verdict: HOLDS (one unstated step supplied).

- Formula (7.1): fine aliases k = (q/4 + pi m_1/2, pi m_2/2, ...); Q multiplier 4 delta(m_2,0);
  16/4^4 = 1/16; the k_2 = 0 modes are transverse. Matches row 1754 (5) at L_c = 2.
- G(pi) = 24660/25823: HOLDS. Recomputed two ways: the closed form
  (1/16)(4 + 4*16/14 + 6*24/34 + 4*32/62 + 40/98), and an independent sympy sum of all 64
  terms. 4 - 25823/24660 = 72817/24660 > 2.95.
- Bound (7.1): HOLDS. T_000 = cos^2(q/4) cos^2(q/8)/w; the u >= 2 part 103/96 and the u = 0
  part 17/96 check. A float scan on (0, pi] gives G - 1/w in [0.705, 0.712], inside 5/4.
  Unstated step: "0 <= w - h" needs G >= 1/w. Supplied here: 1/w - T_000 <= 3/16, while the
  aliases alone give at least 3/64 + (1/4)(4/6 + 6/8 + 4/10 + 1/12) > 0.52.
- U(1) range (7.3): HOLDS, given row 1766 (11) (checked in row 1769 item 4). 1024 - 255 = 769
  free links per coarse site, 765/1536 = 255/512, rank 768 N_c - 3, trial-wave bound
  (alpha^-1 + 7/4) w^2 all check. [255/4096, 1/16] holds and is below 3/32. This also repairs
  the L_c = 4 citation that check 1785 found wrong in row 1781.
- 5D sign reversal: HOLDS at tree level. 16/4^5 = 1/64, so T_000 -> 1/(4w), h/w -> 4 and
  Y_tree = 4y. The 4D tree value is y (no change); the 4D decrement is a one-loop effect.

## Item 6. Section 7.3 repairs (ARGUED)

- Repair 1 (split classical head and O(1) remainder): sound; it matches row 1754 line 174.
- Repair 2 (real sup bound on R_X over all of SU(2)^X, or Peierls coercivity): sound. With
  a global bound, A <= rho_0 eps^2/4 and the spike family is gone.
- Repair 3 (alpha_0 > 3/20): right as a necessary condition. It is not sufficient; above 3/20
  SMALL-ALPHA is only silent.
- Repair 4 (track fine bad plaquettes): right direction, wrong reason. The chimney sits on a
  fine bad plaquette (correction (a) of item 1). Row 1781's input class already uses the fine
  set. What the chimney shows is that the coarse set of the output class, and any coarse
  reading of CT4g, miss fine frustration inside a cell. Corrected: track fine bad plaquettes
  and their one-cell neighbourhood, with delta_0 above the chimney's persistence window.
- None is wrong. None is shown to be enough.

## Item 7. RESULT against the body; C_x; ladder SU2

- Overclaim 1 (main). Section 1 ("fails multiple independent tests") and the RESULT ("Lemma
  O1-STEP does not survive as written") claim more than the body proves. O1-STEP is an
  existence claim. The body PROVES failure only for alpha_0 in (0, 3/20] (SMALL-ALPHA).
  CHIMNEY-WELL refutes a strategy input, not the lemma. LB-RHO only forces
  rho_0 > (138/13) e^(4 kappa_0). For alpha_0 > 3/20 the kill rests on BAD-SPIKE (5), which is
  ARGUED, with a doubtful step. So O1-STEP is OPEN for alpha_0 > 3/20. AN-WSTEP is refuted
  (PROVED).
- Overclaim 2. "Outside the bad-plaquette set", "U_bad empty", "touching zero coarse paths"
  are true at the coarse level only. The frozen exterior holds a fine plaquette at -1. The
  RESULT omits this.
- Overclaim 3. "Refuting CT4g" holds only for the note's coarse L_c = 4 transcription.
  "Settles (R4)" FAILS.
- Overclaim 4. BAD-SPIKE is listed PROVED; parts (2, uniqueness) and (4) are ARGUED.
- C_x (row 1779, first lemma for attack 1). C_x is defined on WELL's geometry: a mesh-2r
  spatial square, its eight mesh-r boundary links, k_d = 2d - 3 outer staples on each, and
  C_x = 1 if all eight sums have norm at most k_d/8. The chimney is not of that geometry: it
  is an interior 1x1x2 chimney with no boundary links of any marked square. So C_x does not
  classify it. In that sense CHIMNEY-WELL is a second SU(2) well outside the class C_x marks.
  Whether some mesh-2r square near the chimney has C_x = 1 depends on exterior links the
  certificate leaves free (UNVERIFIED, undetermined by the data). This matches row 1779's own
  caveat ("Other slow configurations may exist") and check 1785 item (c).
- Ladder SU2 rung S1. Not refuted: S1 is a GUESSED statement about the signed response of the
  C_x-marked quantities under box doubling, and it says nothing about wells. Its coverage
  note "(class C_x containing WELL)" stays true. But the second-well obstruction now has an
  instance C_x does not see. A route through S1 must absorb chimney-type configurations in the
  unmarked class B_0 or in S4's remainder. Rung S2 needs its text changed: "outside the
  bad-plaquette set" should read "outside the coarse bad set; on a fine plaquette at -1", and
  "KILLED AS STATED" should read "refuted for alpha_0 <= 3/20 (PROVED); open for
  alpha_0 > 3/20 (obstruction ARGUED); AN-WSTEP refuted (PROVED)".

## Labels used here

PROVED (checker): the certificate replay (own exact code, plus a float path on other data);
the geometry and realizability in d = 4, 5; LB-RHO (4.1)-(4.3); SMALL-ALPHA Steps 1-3; BAD-SPIKE
(1), (3) number; Lemma CS; G(pi) and (7.1); the G >= 1/w step; the U(1) chimney margin.
CITED: row 1754 (1)-(2); row 1766 (3), (11) with check 1769; Lemma D1; Corollary V1; FSS.
ARGUED: hand proof Steps 2-4; "new or relocated"; the LB-RHO consequence paragraph; BAD-SPIKE
(2) uniqueness, (4), (5); repairs. UNVERIFIED: the U(1) twin route of SMALL-ALPHA; the FSS
theorem number; C_x of squares near the chimney; WellCert.lean (not run). Nothing here is
Lean-checked. My replay is a second implementation of the same method as the author's, so it
is not an independent derivation; the float eigenvalue path is a different data path.

Status: DONE.

RESULT: 1 CHIMNEY-WELL HOLDS AFTER CORRECTION (own exact replay passes: 36/36 positive minors, exact Bareiss, smallest pivot 0.0989, gap 0.02187 > 218/10000, staples |f_AB|^2 < 3.25 and |f_M|^2 < 0.001, realizable in d = 4, 5 with W_c = V_c = I; disjoint from every W_c; critical by construction; strict, non-global, barrier proportional to beta; V- and alpha_0-independent; but the frozen bottom fine plaquette is exactly -1, so the well is outside the coarse bad set only and inside the fine one, it refutes only a coarse-set L_c = 4 reading of CT4g and beta-uniform frozen-exterior block gaps at V = I, not O1-STEP and not row 1753's CT4g, "settles (R4)" FAILS, and it is row 1753's S^2-selection mechanism with the twist moved to a fine plaquette; U(1) twin and 5D HOLD); 2 LB-RHO HOLDS (AN-WSTEP refuted for all constants; rho_0 > (138/13) e^(4 kappa_0) forced at y = 2; the ARGUED consequence paragraph has the margin 0.0350 not 0.0608); 3 SMALL-ALPHA HOLDS AFTER CORRECTION (Lemma D1 cited correctly; the shift bound is Corollary V1 of gap-vmf-lip.md lines 209-220, not Theorem V lines 59-78; refutes O1-STEP only for alpha_0 <= 3/20); 4 BAD-SPIKE HOLDS AFTER CORRECTION (membership and 4 I_4 < 47/48 PROVED, limit only subsequential, part (4) ARGUED not PROVED, part (5) ARGUED with D(0) = 0 unshown) and Lemma CS HOLDS (local Holder bound only); 5 L4-TREE HOLDS (G(pi) = 24660/25823 recomputed two ways, bound (7.1) holds with G - 1/w in [0.705, 0.712], G >= 1/w supplied, U(1) range [255/4096, 1/16] holds, 5D tree Y = 4y); 6 repairs ARGUED, none wrong, repair 4 needs its reason corrected (fine frustration); 7 RESULT OVERCLAIMS (O1-STEP is refuted only for alpha_0 <= 3/20 and stays OPEN above; the fine -1 plaquette is omitted; CHIMNEY-WELL lies outside the geometry C_x reads, so C_x does not classify it; SU2 rung S1 is not refuted but loses coverage of this well; rung S2 text needs correction).
