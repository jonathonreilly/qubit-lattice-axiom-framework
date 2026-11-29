# Check of gap-crux-carbon.md (row 1845) — FINISH row 1848

Checker: Claude Opus 5.5 (this file only). Author of the note: Gemini 4 Carbon high (author only).
Source revision: branch claude/ym4d-hard-route at 507fb414d.
Labels: PROVED (a complete proof is on file or in this check), CITED (a checked result in the lane, with row),
ARGUED (an inference short of a full proof), GUESSED (no derivation), UNVERIFIED (I did not check it).
Independence: the integer certificate and the block geometry were recomputed by my own enumeration and my own
exact solver (a different implementation and data path from Carbon's scripts and from the Lean file).
The analysis was checked by reading. That is one reader, not an independent derivation of Theorem R.

## Plan

1. Read gap-crux-carbon.md in full and the files under carbon/.
2. Read the star criterion in gap-blockcrit-opus.md (near L179), its check (row 841) and the band ledger row.
3. Step 5 first: (5a) criterion and theorem; (5b) geometry of Q_2x2 and the trees;
   (5c) recompute per-link influence bounds at beta = 2/5 with exact arithmetic,
   in a scratch directory outside the clone; run Carbon's two scripts with python3 -I;
   (5d) Lean inequality versus the needed inequality; (5e) Corollary 5.2.
4. Steps 3, 4, 6, more briefly.
5. Twin test (U(1), 5D SU(2)) and K7 test.
6. Summary versus body. RESULT line.

## Log

- Step 1 done. I read gap-crux-carbon.md in full (543 lines) and gap-blockcrit-opus.md Sections 1-6.1
  (lines 1-263) in full, plus the verdict sections 1, SEED and R(d) of gap-blockcrit-check-astra.md (row 841),
  Lemma S and Lemma W of gap-mixed-opus.md (lines 18-62), section 3 of gap-purity-crux-card.md, the K7 entry of
  ladders/README.md (line 18), CT4 lines 90-96 of gap-cont-ct4-fable.md.
- Script runs. I copied carbon/ to /private/tmp/claude-501/ck1848/carbon_copy/, because
  export_lean_and_hand_tables.py writes SquareBlockStrongEdge.lean next to itself. Runs with python3 -I:
  - verify_part3_strong_edge.py: rc 0, 164 s. It uses all 3841 admissible forests of Q_2x2 (best per event) and
    prints EXACT alpha(Q_2x2; 2/5) = 0.975641942 (PASS), alpha(101/250) = 0.999421587 (PASS),
    alpha(4041/10000) = 1.000025896 (FAIL). The Q_3x3 lines at 0.418, 0.419, 0.420 all FAIL; it does not test 0.417.
  - export_lean_and_hand_tables.py: rc 0, 120 s. It prints all 24 + 24 free-link rows of (5.1) for F_in_T and
    F_perp_T, each with 10 W_c - sum >= 10000, the six event-orbit bounds, the total 34681/1250 over 124 events,
    and alpha <= 34681/35000. It prints Q_3x3 at 417/1000: alpha <= 1248683009/1250000000.
    The regenerated SquareBlockStrongEdge.lean is byte-identical to the file in the clone.
  - verify_part1_ct4b.py, verify_part2_bgsd.py, verify_part4_irx_ball.py: rc 0, all print PASSED lines.
  - bgsd_finite_loop_sdp.py: rc 1 under python3 -I (numpy is not importable in isolated mode). Not run.
- Lean file read (406 lines). See 5d.
- Own scripts: /private/tmp/claude-501/ck1848/mine/sq_check.py and extra.py (exact Fractions; outputs
  sq_check.out). All checks below PASS unless stated.

## Step 5 (the strong edge): verdicts

### 5a. The criterion and the theorem behind it — HOLDS

- alpha(Q; beta) is the block coefficient (2.4) of gap-blockcrit-opus.md L110: the sum over the exterior events j
  of the gauge-fixed walk sums sum_c K^(F_j, j)_c, K = (I - C^F)^(-1) b^(F,j), C^F_cd = x n(c,d), b_c = x n(c,j),
  x = beta/4, divided by |B(Q)|. Carbon uses this definition without change.
- The theorem that turns alpha < 1 into the conclusions is Theorem R of row 836 (L130-154): a Dobrushin-type
  block heat-bath contraction in chord-Lipschitz seminorms. Its inputs are Lemma F (exact gauge fixing in the
  block by an admissible forest), Lemma GF (Dobrushin comparison, Lemma DC, on the gauge-fixed block law, with
  the vMF constant 1/4 of Corollary V1) and Lemma SYM. CITED: row 841 checked all of these; GF, R(d) and the seed
  HOLD AFTER CORRECTION (GF: delta_c(h_eta) <= delta_c(h), not equality; R(d): the weight substitution;
  SEED: untwisted law only, and the free-energy convention). None of these corrections changes a constant.
- The star theorem (Theorem ST, threshold (sqrt 37 - 5)/3) is the same theorem with Q = {v}, n = 2.
  Carbon changes only the block shape: Q_2x2, n = 42. Nothing in Theorem R depends on the block shape beyond
  the embedding (periods >= 4 here) and the symmetric choice of trees.
- Applicability to the SU(2) Wilson law: the weight is exp(beta eps_p Re U_p) with Re U_p = (1/2) tr U_p, so a
  staple change moves the vMF field by beta |dU| and Corollary V1 gives x = beta/4. This is the ledger's beta.
  GUIDE sanity check (float, not a proof step): max over k in (0, 30) of max(m(k)/k, m'(k)) for m = I_2/I_1 is
  0.249999, consistent with the constant 1/4.
- One point the note needs and states correctly: at beta = 2/5 the largest row sum of C^F is exactly 1 for both
  trees (link 14 in F_in_T and link 20 in F_perp_T have 10 free neighbours each). So the row-sum hypothesis of
  Lemma GF fails at the endpoint. The spectral-radius form, Remark GF'(1), is needed. Row 841 checked it: HOLDS.
  The M-matrix rows (5.1) give rho(C^F) <= 1 - S/max W < 1 by Collatz-Wielandt. PROVED.
- Symmetry (Lemma SYM). Lemma SYM needs a choice of trees that is equivariant under G_sym (64 elements).
  Carbon picks one tree per event-orbit representative and uses images for the orbit. I checked that the true
  walk sum is the same for every stabilizer image of the tree at each representative, and equivariance on 32
  image pairs. In any case the orbit average of any admissible assignment is a valid equivariant choice with the
  same total, so the Lean file's event-to-certificate map needs no equivariance check. PROVED.
- Spectral consequences. For gauge-invariant f, f(., y) is G_Q-invariant in the block links, so the invariant
  block Poincare constant c_*^inv is enough in Theorem R(c). c_*^inv comes from Lemma F, Lemma S(iii) of row 818
  (block version) and Lemma W(c) on the gauge-fixed law with Lemma D1 (c = 3, checked row 824). Carbon's weighted
  row bound sum_d C_cd W_d <= (5 beta/2)(3267/4267) W_c follows from (5.1) and max W = 4267 for F_perp_T. PROVED.

### 5b. Geometry of Q_2x2 and the trees — HOLDS

My enumeration in Z^4 (Q = {0,1}^2 x {0}^2):
- |B(Q)| = 28; plaquettes meeting B(Q): 73 = 1 (4 block links) + 20 (3 block links) + 52 (2 block links);
  |Ev(Q)| = 124. Every n(c,d) and n(c,j) is 0 or 1 (118 pairs in B x B and 268 pairs in B x Ev have n = 1).
  No event lies in more than one plaquette that meets B(Q).
- Carbon's link labels are the lexicographic order of (lower endpoint, upper endpoint). Checked on 8 labels.
- Torus embedding: the same counts and the same n-histograms on the tori (4,4,4,4), (4,5,4,6), (5,5,5,5).
  On (3,4,4,4) the event count drops to 113. So "all periods >= 4" is the correct hypothesis.
- G_sym (D_4 on (x1,x2) times signed permutations of (x3,x4)) has 64 elements and preserves B(Q) and Ev(Q).
  Event orbits: sizes 8, 32, 32, 4, 32, 16 (sum 124), with the six representatives of Table C.
- F_in_T = {0,7,8,20} and F_perp_T = {3,7,8,14} are admissible (forests; one component with one outer vertex,
  which is the root). Each spans all four vertices of Q, so G'_F = G_Q.
- n = 42 blocks per link: 24 squares per vertex, 2 endpoints, minus the 6 squares that contain the link. PROVED.

### 5c. The influence bounds and the M-matrix rows at beta = 2/5 — HOLDS

Recomputed with my own n(c,d) and exact Fractions (x0 = 1/10, S = 1000):
- Table A (F_in_T): all 24 free rows satisfy W_c - x0 sum_d n(c,d) W_d >= 1000. The least slack is 23/5.
- Table B (F_perp_T): all 24 free rows hold. The least slack is 24/5. (I expanded the orbit tables to full
  24-entry vectors and checked every row, not only the representatives.)
- Table C: at each of the six representatives exactly one free link shares a plaquette with j (links 2, 0, 0, 1, 4,
  9). The bounds (x0/S) W_c are 2159/10000, 1089/5000, 1089/5000, 329/1250, 142/625, 2347/10000. With the orbit
  sizes the total is 34681/1250, and alpha <= 34681/35000 = 0.9908857. Exact match.
- True walk sums with the same two trees (exact solve of (I - C^F) K = b): 0.214728, 0.216636, 0.216636, 0.261818,
  0.226027, 0.233445, each below its certificate bound. The true two-tree coefficient is
  alpha = 6223543170997583077/6314247474294556825 = 0.985635. With the best of all 3841 forests per event,
  Carbon's script gives 0.975642. Order: 0.9756 <= 0.9856 <= 0.9909 < 1. Consistent.
- Monotonicity in beta (Lemma 5.0 (2), third bullet): b is linear in beta and (I - C(beta))^(-1) increases
  entrywise, so alpha(beta) <= (5 beta/2)(34681/35000) on [0, 2/5]. PROVED.
- The same edge appears in the GUIDE table of row 836 (L255): unit square, crossing 0.40410. Carbon's 2/5 and
  101/250 certificates sit below it; the script's FAIL at 0.4041 agrees with it.

### 5d. Is the Lean inequality the inequality the analysis needs? — HOLDS, with one gap closed here

- The kernel-checked statement: BLinks.length = 28, EvLinks.length = 124, every certificate tree passes
  checkAdmissible, every row 1000 W_r - 101 sum_c n(r,c) W_c >= 1000 S (x = 101/1000, S = 100000), and
  101 sum_j sum_c n(c,j) W_(k(j))[c] < 28 * 1000 * S. Divided by 1000 S * 28 this is exactly (5.1) at beta = 101/250
  plus (5.2) summed over the 124 events: alpha(Q_2x2; 101/250) < 1. Symmetry of n makes (5.2) valid. This is the
  needed inequality.
- Gap: BLinks, EvLinks and the 73 plaquettes are literal lists. The kernel does not check that they are B(Q),
  Ev(Q) and all plaquettes meeting B(Q), and n is counted from the literal plaquette list. The docstring
  ("Reconstructs ... directly from Z^4 coordinates") overstates this. I parsed the literals and compared them
  with my enumeration: BLinks equals my B in the same order; EvLinks as a set equals my Ev; the plaquette list as
  a set equals my 73 plaquettes. I re-ran all 56 Lean certificates with my geometry: all valid, and the bound is
  699667299/700000000, as Carbon states. So the gap is closed by this check, outside Lean.
- By monotonicity the Lean certificate alone also gives alpha(Q_2x2; 2/5) <= (100/101)(0.99952) < 1. Tables A-C and
  the Lean file are two separate certificates for the edge 2/5. The Lean file plus the analysis supports the
  slightly larger edge beta <= 101/250 = 0.404.
- The note's statements "Lean kernel execution pending" (5.1 item 2, 5.5, 8.1, 8.2, 8.3 item 4) are stale: the
  lead's receipt (carbon/RECEIPT-SquareBlockStrongEdge.md) records a pass with standard axioms.

### 5e. Corollary 5.2 and the constants — HOLDS AFTER CORRECTION (scope only)

- Langevin gap: (3000/4267)(319/35000) = 957/149345 > 1/157. Exact. 16335/8534 = (5/2)(3267/4267). Exact.
  gamma_inv >= c_*^inv (1 - alpha) uses Theorem R(c) with kappa = n(1 - alpha), n_max = n. PROVED.
- Clustering: Theorem R(e) with r = 5/2 (link midpoints of B(Q) and Ev(Q) lie within l^infinity distance 5/2;
  I checked the extreme pair, an event at x1 = 2 and link 0 at x1 = -1/2). Rate per unit distance about
  (2/5)(-ln(34681/35000)) = 0.0037 at beta = 2/5. PROVED.
- Fold and cut set: I re-derived the cut set. A spatial square at time t is uncut for 1 <= t <= a-2; a time square
  on {t, t+1} is uncut for 1 <= t <= a-3. The cut blocks have link positions in [-5/2, 3/2] modulo a (Carbon's
  [-5/2, 5/2] is a safe superset). Distance from the test slab [j-1, j] is at least j - 7/2, so
  m_0 = max(0, ceil((2j-7)/5)). The factor 8/(1 - alpha) is unchanged because the n in Theorem R(d) cancels.
  PROVED (given the checked R(d), corrected form).
- The step from (17*)-(18*) to S < 1/1650 and to the transfer gap is the DOB/SH chain of gap-vmf-lip.md. CITED
  (rows 790, 841). Unchanged.
- Size (GUIDE, float): at beta = 2/5 with alpha = 34681/35000 the seed condition first holds at a = 32438, so the
  gap statement is m(L^3; 2/5) >= 3/(50 a) for spatial cubes with L >= 64 a = 2076032.
- Corrections of scope, not of constants:
  1. Check 841 restricts the seed corollary to the untwisted law. Theorem 5.1 (clustering and Langevin gap) holds
     in every centre-sign sector; Corollary 5.2 (seed and mass gap) holds for the untwisted law only. Step 5.1
     item 1 and the summary attach "in every centre-flux sector" to the whole move.
  2. The lattice mass gap is m(L^3; beta) >= 3/(50 a(beta)) for spatial cubes L >= 64 a(beta), a(2/5) about 3.2e4.
     It is not a statement "on all periodic four-tori with periods >= 4" (summary 8.1 item 3); that phrase is
     true for the clustering and the Langevin gap only. "Infinite-volume" means "uniform over all large cubes".

### Step 5 summary

The strong edge moves from (sqrt 37 - 5)/3 = 0.36092 to 2/5 = 0.400 for clustering and the gauge-invariant
Langevin gap (all centre signs, all periods >= 4), and for the untwisted seed and spatial-cube mass gap.
The analysis is Theorem R of row 836 (checked, row 841) applied to a new block; the new content is the finite
certificate, and that is now checked three ways (Carbon's script, the Lean kernel at 0.404, my own enumeration).

## Step 3 (Theorem S3xS3-JOINT-GAP) — FAILS as written (constant); qualitative p_2 > 0 ARGUED

- The theorem statement gives C_2 = 2 x 10^8. The proof then "corrects" to 1.4 x 10^9 in running text, with a
  "?" in a display and a "wait:" aside. The statement and the proof disagree.
- Error in (3.5): the claimed Jacobian lower bound (1/16)(sin(pi/32))^2 > 9/16384 for the compression
  theta -> theta/16 on [0, pi/2] is false. sin(t/16)/sin(t) is smallest as t -> 0, where it tends to 1/16. The
  Jacobian (1/16) sin^2(t/16)/sin^2(t) tends to 1/4096 (float values: 1/4096 at t -> 0, 1/2904 at t = 1,
  1/1665 at t = pi/2). PROVED (elementary; sin(ct) >= c sin t for c in [0,1] gives the bound 1/4096 for all t
  and all intermediate times). The constant 1821 must become 4096. With that change the written chain gives
  about 2.95 x 10^9, so C_2 = 3 x 10^9, p_2 >= 1/(3 x 10^9). ARGUED; I did not recheck every other constant.
- Arithmetic: "10926 x (120000 + 112) + 30000 + 27335 = 1,312,399,392" is off (it is 1,312,401,047) and omits the
  19 E|grad_u F|^2 term. Harmless next to the Jacobian error.
- (3.4) uses a path through t = 1/2 where the map theta -> alpha_t(theta) collapses to the equator. The bound
  still holds by a joint (t, theta) change of variables (sin and the density increase along the path, and the
  factor (2 theta - pi)^2 cancels the singular Jacobian). ARGUED by me; the note's "Tonelli on H-" is too short.
- Lemma 3.1 rests on Steps 3-5 of gap-band-tool-neon.md (row 1834, author only) for the 1D chord reduction and the
  weighted Cheeger bound >= ln 2. UNVERIFIED (that step is cited, not proved in this note, and row 1834 is unchecked).
  The ham-sandwich bisection is the standard localization argument; ARGUED.
- Lemma 3.2: the Riccati comparison m(k) > 1 - 3/(2k) and the transverse Killing-field bound are correct
  (PROVED as written). The parenthetical "k^2 m'(k) < 3/2 for all k > 0" is not proved and not used.
- U(1) twin p_2^(U(1)) = 0: cited from row 1834. ARGUED (two wells, standard); not rechecked.
- Labels in summary 8.1 item 1 swap Lemma 3.1 and Lemma 3.2.
- Verdict: p_2 > 0 is ARGUED (not PROVED: one cited step unverified); the constant 1/(1.4e9) FAILS as written and
  HOLDS AFTER CORRECTION to about 1/(3e9) if the remaining steps hold.

## Step 4 (BG-KL-SCISSORS, LINEAR-RESPONSE-SDP-COLLAPSE) — HOLDS AFTER CORRECTION (typo), parts ARGUED

- Theorem 4.1(2), the spectral identity: I re-derived it from beta'_obs = sum_q |psihat(q)|^2 D(q) and
  D(q) = D(0) + 4 w(q) Y_out(q). Parseval gives sum_m 4/(R^2 w(q_m)) = 1 and sum_m 4/(R^2 w(q_m)^2) = (R^2+2)/12
  (hand check at R = 1, 2, 3). The display in 4.1(2) is right. Summary 8.1 item 2 writes
  sum 4/(R^2 w(q_m)) = (R^2+2)/12, which is wrong (typo; it should be the w^2 sum). verify_part2_bgsd.py PASSES.
- Theorem 4.1(1), coarse gauge invariance and the twist identity: PROVED as written. The claim D_(M')(0) -> 0
  "under exponential clustering" is ARGUED (one sentence on wrapping polymers).
- Theorem 4.1(3), the width bound: it inserts the KL-WALL spike of gap-sk-dual-neon.md; CITED (check
  gap-sk-dual-neon-check-opus.md exists; I did not reread it). The pole comparisons at beta = 4 are arithmetic;
  the script PASSES. ARGUED as a refutation of the "bypass" reading of BG-SD-FLOW.
- Theorem 4.2: the tau_1 parity argument and the Schur-complement statement are elementary and correct for
  strictly positive M^(0), N^(0). PROVED. The finite-theta numbers (0.571, "70x") come from the numpy script;
  GUIDE; not run here (numpy unavailable under python3 -I).

## Step 6 (BC-POLY, IR-X-BALL) — ARGUED; beta > 0 balls UNVERIFIED in the setting of Theorem 6.3

- Lemma 6.1: both parts PROVED as written (covariance-difference identity checked; Popoviciu and Cauchy-Schwarz).
- Theorem 6.2, B_4-covariant polymer families: the Neumann bound 1^T (I - Cbar)^(-1) <= (1 - M eta)^(-1) 1^T (I - C)^(-1)
  is correct (C, Delta C symmetric), the polymer event sum <= |B| rho is correct, the tilted comparison (6.7) is
  correct with e^(mu r_W) <= (1 + alpha)/(2 alpha). ARGUED (read line by line, not rederived in full). The
  Holley-Stroock exponent 4|B| rho is conservative (2|B| rho suffices). M_max = 16364/3811 = 4.29389 used by
  verify_part4 is above the exact values 4.27201 (F_in_T) and 4.24542 (F_perp_T) that I computed; valid.
- Theorem 6.3 assumes only time-shift and spatial B_3 covariance, but its numbers use the B_4-covariant formula
  (6.5), which needs Lemma SYM. Lemma SYM fails when space and time links are not related by a symmetry. The
  remark after Theorem 6.2 (replace M_max rho by |F_0| M_max rho) is stated without proof, and the bare-Wilson part
  of the column sums is also affected once Cbar is inhomogeneous. At beta = 0 the gap closes: with C = 0 and
  row sums of Dbar at most rho/kappa = 1/3, (I - Dbar)^(-1) 1 <= 3/2 entrywise, so every column sum is at most
  n rho (3/2) = n/2. So the D_IR row (beta = 0, rho = 1/3, kappa = 1, alpha_poly <= 1/2, mu = 2/9) HOLDS (ARGUED
  by me). The rows at beta = 1/4, 0.276, 0.350, 0.400 are UNVERIFIED in the B_3 x time setting. At beta = 2/5 the
  margin is small (alpha_poly <= 0.99753), so the |F_0| factor could matter.
- Whether Carbon's first-order norm (6.4) matches the norm of D_IR in CT4d (gap-cont-ct4-fable.md L93) is
  UNVERIFIED. "Closes (IR-X)" is ARGUED for the norm (6.4) only.

## Twin and K7 tests for the strong-edge statement

- A strong-coupling clustering result is expected to hold for U(1) and for 5D SU(2) at small beta. It does. The
  same Theorem R machinery with the S^1 vMF constant (or with 5D event counts) gives a positive strong-coupling
  threshold there too. The statement is void at weak coupling for all three. It does not read the group or the
  dimension. ARGUED (standard).
- K7: the test applies at order-one bare coupling. The strong edge sits at beta_F <= 0.4, beta_A = 0, far from the
  K7 line near (1.5, 0.9). The same method would give clustering for the mixed action at small couplings too.
  It does not read the weight through numbers at order one.
- Plainly: Step 5 is a supporting input (it moves the strong endpoint of the band ledger). It is not a
  group-reading step, and it is not a purity input on the calibrated trajectory (crux card section 3, item 1).
- Carbon's twin table (7.2): the Z_2 entry compares the SU(2) beta 0.417 with the 4D Z_2 self-dual coupling
  (1/2) ln(1 + sqrt 2); the two use different normalizations and no Z_2 criterion is computed. GUESSED. The 5D entry
  is ARGUED. The U(1) and K7 entries are correct but say only "strong coupling".

## Does the RESULT and summary claim more than the body proves?

Yes, in these places:
1. Mass gap "on all periodic four-tori with periods >= 4" and "in every centre-flux sector" (5.1, 8.1 item 3):
   the gap is for spatial cubes L >= 64 a(beta), a(2/5) about 3.2e4, and the seed is untwisted only (check 841).
2. "Lean kernel execution pending" in several places is stale; the Lean docstring overstates what the kernel
   checks (the geometry lists are literals; checked here outside Lean).
3. "Closed CT4b" with p_2 >= 1/(1.4e9): the constant fails as written (Jacobian error); about 1/(3e9) after
   correction, and one cited step (row 1834) is unchecked.
4. The Parseval sum in 8.1 item 2 is misstated (typo).
5. "Closed CT4d (IR-X)" and "effective-action balls up to beta = 0.400": the beta = 0 ball holds; the beta > 0
   balls rest on Lemma SYM, which the B_3 x time setting of Theorem 6.3 does not supply. UNVERIFIED.
6. Q_3x3 at 417/1000 (Proposition 5.3(b)): only Carbon's export script prints it; verify_part3 tests 0.418 and
   up only; no Lean file. UNVERIFIED by me (not recomputed).
7. "Every claim is tagged PROVED (Lean kernel) / PROVED (hand) ..." (header): several PROVED tags rest on unchecked
   row-1834 steps or on one-sentence arguments; see the labels above.

RESULT: Strong edge 2/5 = 0.400 HOLDS (checked: definition, Theorem R of row 836 as corrected by check 841 with Remark GF'(1) needed since C^F row sums equal 1 at 2/5, geometry 28/73/124 and all periods >= 4, all 48 free-link rows of Tables A-B and Table C total 34681/1250 recomputed exactly by my own enumeration, true two-tree alpha 0.98563, Lean literal lists matched to my enumeration and all 56 Lean certificates re-verified, so 101/250 is also supported); Corollary 5.2 HOLDS AFTER CORRECTION of scope only (Langevin gap 957/149345 and clustering in all centre sectors; seed and mass gap untwisted only and on spatial cubes L >= 64a with a(2/5) about 3.2e4, not on all tori); Step 3 FAILS as written (Jacobian bound 1/1821 should be 1/4096, so C_2 about 3e9 not 1.4e9; p_2 > 0 ARGUED, rests on unchecked row-1834 steps); Step 4 HOLDS AFTER CORRECTION of a summary typo (Theorem 4.2 PROVED, 4.1(3) ARGUED); Step 6 ARGUED, the beta = 0 D_IR ball HOLDS, the beta > 0 balls UNVERIFIED because Theorem 6.3's B_3 x time setting lacks Lemma SYM; twin and K7 tests: a strong-coupling supporting input, true for U(1) and 5D too, not group-reading; the summary overclaims in items 1-7 above.
