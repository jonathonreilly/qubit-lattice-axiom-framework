# Check of gap-strong-edge-astra62.md (row 1843): FINISH row 1853

Checker: Claude Opus 5.5 (this file). Author of the checked note: gpt-6.2-astra max.
This is one check by a different provider. It is not an audit.

## Plan

1. Read the checked note in full. Read the cited parts of the Carbon note
   (Step 5), its check (1848), the row 836 note and the band ledger.
2. Ruling (a): name the criterion. Compare it with the row 836 theorem and with
   Carbon's block criterion.
3. Ruling (b): recompute every number at beta = 88/201 with exact rational or
   interval arithmetic. Scripts go in a scratch directory outside the clone.
4. Ruling (c): test the inequality just above 88/201.
5. Rulings (d), (e): gap 1/150, -log rho, box sizes; seed and purity for
   a >= 36000.
6. Rulings (f), (g): group and dimension reading; RESULT versus body.
7. End with one RESULT line.

## Log

- Clone at `62a0236de` after the pull. Checked note: `library/gap-strong-edge-astra62.md`, 330 lines, read in full.
- Read in full: row 836 note Sections 1 to 6.1 (`library/gap-blockcrit-opus.md` lines 1-262). Read the RESULT
  line of check 1848 and the Step 5 statement of the Carbon note (lines 199-210, 316-328).
- Scratch scripts: `/private/tmp/claude-501/check1853/` (outside the clone). Plain `python3 -I`, standard
  library only (no numpy or sympy on this machine), so all exact work uses `fractions` and integers.
- Run 1 (`strip_finite.py 512`, 20 s). It builds the 4D torus with periods (512, 6, 6, 6) from its
  plaquettes. It does not use the note's eleven-link section graph or its Fourier formula. It builds the
  strip B(Q), the 46 events at section 0, and the note's tree for each event. It asserts the tree is
  admissible and that D L <= 9 L holds exactly on the free links. It solves (I - xD) z = v by Jacobi in
  floats, rounds z to dyadic rationals, computes the residual exactly in integers and bounds the error by
  67 max|r/L| L. Results: block links 6656 = 13 r; events per section by direction (10, 12, 12, 12); every
  exterior link meets exactly one strip plaquette; all adjacency multiplicities are 1.
  Certified costs: p = 0.3359232567, k = 0.3428075643, o = 0.3280646801 (error below 1e-12; the two pin
  choices give equal p and equal k). Row ratios, exact upper bounds: normal 0.99991119, short 0.99993686,
  axial 0.10458. All are below q = 0.999945. Margins to q: 3.4e-5 (normal), 8.1e-6 (short).
  These agree with the note's integer replay intervals for (p, k, o) to all printed digits.
- Run 2 (`strip_finite.py 513`). Odd circle. Same certified costs and row ratios to all printed digits.
- Run 3 (`hand_exact.py`). Exact fractions and integer square roots at scale 1e40. Every hand number of
  Section 3 recomputed. Details in ruling (b).
- Run 4 (`edge_guide.py`, floats, GUIDE) and run 5 (`edge_exact.py`, exact intervals). Details in ruling (c).
- Read check 841 sections 1, 5, 6 and 7(d) for the corrections the note cites.

## Rulings

Labels on the note's steps: PROVED (hand proof in the note, now checked here), CITED (from a file),
ARGUED (short of proof), GUESSED. UNVERIFIED means this check did not test it.

### (a) The criterion: HOLDS

1. The engine is the row 836 machinery. Lemma F (admissible forest, boundary gauge) and Lemma GF with
   Remark GF'(1) (spectral radius below 1) give per-event coefficients K = x (I - xD)^(-1) d_j on the free
   links. Check 841 section 1 corrects GF to the seminorm inequality; the note uses the corrected form.
   Theorem R (a) and the telescoping of R (d) give the comparison (8). Lemma M* gives the folding.
   The DOB chain gives (1). All of these are CITED and were checked before (rows 790, 841).
2. Three parts are new. I checked each one.
   - New block: two adjacent full lines along the long axis, B(Q) = 13 r links. The block wraps the
     circle, so it does not embed in Z^4. Row 836 Lemma SYM therefore does not apply. The note does not use
     it. Lemma F and Lemma GF need only admissibility and periods >= 3. Run 1 asserts admissibility of
     every event tree (one component, 2r + 1 vertices, one outer vertex). PROVED.
   - New test: a row inequality C v <= q v with C = N^(-1) K, not the column form (BC-gen) of row 836.
     Row form gives contraction in the weighted max norm, so P^t f converges to mu f. The note converts
     the row form to a left vector through the 4 x 4 orientation matrix. This step needs equal link counts
     per orientation (true on the torus) and translation covariance of the tree choices (true by
     construction). Then row sums by orientation equal column sums by orientation, and
     w^T = 1^T (I - Cbar/theta)^(-1) satisfies w^T C <= theta w^T with 1 <= w < 4e6. PROVED.
   - New rate: time reflection about the midpoint of each link e. Translation invariance plus one
     reflection gives all of them. The averaged coefficients stay valid (convex combination for the same
     block). Every block lies in one time layer, so every response step changes time by at most 3/2.
     Pairing gives w^T C^(+-) <= theta cosh(1/100) w^T. A path from an offending block link to supp delta f
     has |s| >= d, also when it winds. This gives (9) with prefactor below 2^54 and rate 1/150. PROVED.
3. The law: SU(2) Wilson, any centre signs for (2), (8), (9). Corollary V1 (constant 1/4 on S^3) is the only
   group input. CITED, checked in row 790. The trace step (1) is untwisted only, as check 841 section 5 says.

### (b) Numerical inputs at beta = 88/201: HOLDS

There are no Bessel or character coefficients in this proof. The only group constant is the one-link
Wasserstein constant 1/4 (CITED). The numbers are walk sums on the strip graph.

1. Equation (4): z_N = 592922/1059875, z_M = 135412849/166400375, z_O = 83235713/166400375. Exact match.
2. Table of Section 3: A, B, C0 = (22097, 44273, 7392) and (32041, 40401, 8360); H0^2 = 322600513 and
   1014930041; lower integers for H0, J0 at 1e5 and the four square remainders; lower integers for
   a, d, e at 1e7; lower integers for g_lambda at 1e7 with n = 38465, 30105, 47793, 69353. All exact match.
3. The block formula G = [(I - xH)^2 - 4x^2 I]^(-1/2), the two 2 x 2 blocks T_(3,12), T_(1,4), the mode
   projections (7) and the pin formula (5): I rederived each by hand. They agree with run 1, which uses
   none of them.
4. The seven one-sided bounds of the 1e-6 table all hold. Interval values: z'_N 0.394478523,
   z'_O 0.420119902, G'_NN 1.104009064, G'_P 0.163875956, G'_X 0.144609158, G'_OO 1.109149005,
   G'_NO 0.175337678. Products: 1e6 p < 335924.06, 1e6 k < 342808.08, 1e6 o < 328065.62, so the stated
   bounds 335925, 342809, 328066 hold. 2p + o < 0.999916. (8o + 4k)/(3 v_Bs) < 998941/999000 =
   0.99994094 < 0.999942.
5. Independent data path (run 1): exact plaquette enumeration on the finite circle r = 512 and r = 513,
   the note's actual trees, a certified linear solve. p = 0.3359232567, k = 0.3428075643,
   o = 0.3280646801 (both pin choices equal). Row ratios: normal 0.99991119, short 0.99993686,
   axial 0.10458. All below q = 0.999945. This checks (2) directly on the finite circle. It does not rely
   on the tail estimate.
6. Section 2 graph facts: 13 r links; events per section (10, 12, 12, 12); one strip plaquette per event;
   D L <= 9 L on every free graph with L = 3/2 on middle rungs and free axial bonds (run 1, exact).
   The ratios 22/3, 6, 15/2, 9, 26/3 and 9x = 66/67 hold. One source costs at most 88/75 (L = 1) or
   1.76 (L = 3/2), so the axial bound 2 holds.
7. Tail: 16x/(1 - 9x) = 352/3 <= 176; 8x = 176/201 < 8/9; 2 * 8^6 = 524288 < 9^6 = 531441; walks of
   length <= 239 from section u or u+1 stay at least 12 sections from the free-bond sections when
   r >= 512. The excess is below 4 * 176 * 2^(-40) < 1e-8. PROVED.
8. Section 4 constants: theta = 1 - y^2/2 with y = 1/100; (1 - y^2/2) cosh y <= 1 - 5y^4/24 (all higher
   coefficients 1/(2n)! - 1/(2 (2n-2)!) are negative); 1 - q/theta > 5e-6; sum v < 20; max n / min n = 2;
   4 * 2 * 4e6 * 5e8 = 1.6e16 < 2^54 = 1.80e16. Distance floor(a/2) - 3/2 >= (a - 4)/2. Rate
   eta/2 = 1/300. All hold.

### (c) Is 88/201 the edge of the method? HOLDS (it is the edge to about 1e-5)

1. Exact intervals (run 5), same block, same trees, v_N = 1, any v_Bs > 0. p, k, o are affine in v_Bs.
   At beta = 0.43785 the normal ratio reaches 1 at v_Bs <= 1.33024, and there the short ratio is at least
   1.00138. So the test fails for every v_Bs. The finite-circle costs exceed the infinite ones minus
   less than 1e-8, so it fails there too.
2. GUIDE (run 4): the best ratio, minimized over v_Bs, is 0.9999157 at 88/201 (v_Bs about 1.33203),
   reaches q near 0.437815 and reaches 1 near 0.4378211.
3. So 88/201 = 0.43781095 lies within 1.1e-5 of the crossing of this block and tree family. The edge is
   a lower bound on the supremum of what this route controls. Other trees or blocks may go further. The
   note does not claim otherwise.

### (d) Transfer gap 1/150 and -log rho: HOLDS, with one remark

1. Gap 1/150 on spatial boxes with n1 >= 512 and n2, n3 >= 6: the tilt by H = 1 + g/(2 sup|g|), offending
   blocks only in the time-t layer, distance t - 1/2, mu H <= 3/2, factor 3 * 2^54. The T -> infinity limit,
   positivity of the transfer and density of (f - <f>) h give every excited ratio <= e^(-1/150) in the
   gauge-invariant space, all flux sectors. PROVED, with the transfer trace and positivity CITED.
2. rho on cubes 3 <= n < 512: CITED, `gap-transfer.md` Lemma A3 and 5.2 (line 191 gives
   lambda_1 <= lambda_0 (1 - e^(-24 beta N^3))). I read the cited line only. The bound is monotone in n and
   beta, so rho holds. Remark: 1 - rho is about exp(-1.4e9). The statement is true but gives no usable
   rate on those small cubes. The note's line 26 calls it "explicit"; that is accurate but should say this.

### (e) Seed and purity for a >= 36000: HOLDS, untwisted only

1. For n = 512a: 12 * 2^56 * b * 2^27 a^4 < 2^86 a^4 <= 2^87 a^4. The envelope decreases for a > 1200.
   At a0: a0 < 2^16, (a0 - 4)/300 = 119.99 > 119.7 = 171 * 0.7, e^0.7 > 2.002. So Phi < 2^(-20).
   S <= Phi/(1 - Phi) < 1/(2^20 - 1) < 1/5041. The cube (2a)^3 also needs n1 = 2a >= 512; true.
2. Scope: S(a; (2a)^3) is the full excited sum of the untwisted gauge-invariant transfer, all electric-flux
   sectors. It pays Theorem S (1/5041) and Theorem SH (1/1650). Purity: P_0 is the zero-flux,
   centre-averaged projection on untwisted (512a)^3; -log P_0 <= 2 X_0(a) <= 2 Phi < 2^(-19) <
   log(625/457) = 0.31307. No twisted sector is claimed, and none is proved: the trace step uses the
   untwisted partition function (check 841 section 5 says the same for the star seed).
3. Budget: zero calibrated passing cutoffs. The note says so.

### (f) Does it read the group or the dimension? No. HOLDS as a strong-coupling input

The mechanism is a Dobrushin-type contraction with gauge-fixed blocks. It holds for any compact group and
any dimension at small enough beta. The value 88/201 uses two model data: the one-link constant 1/4 on S^3
and the 4D strip graph. The twin table is consistent with this. U(1): the one-link constant is at least 1/2
(Var cos = 1/2 checked), so the test fails at 88/201 ((44/201)(6 - 1/8) = 1.286 > 1); the note says the same
strip works up to 22/201 (ARGUED; arithmetic checked, U(1) comparison not rederived). 5D: the type matrix
has characteristic polynomial (2 - l)(l^2 - 9l - 4), top root (9 + sqrt 97)/2; the Rayleigh bound
(9.4 - 1/8) * 22/201 = 1.015 > 1 holds, so the 5D strip test fails at 88/201; a smaller 5D edge exists by the
same argument but is not computed. K7: the coarse cost |beta_F| + 8|beta_A|/3 follows from the covariance bound
(I checked the derivation and 39/10); its phase reading is CITED from the ladder. So this result is true for
U(1) and 5D too, at their own strong-coupling ranges. It says nothing that separates SU(2) in 4D from its twins.

### (g) Does the RESULT claim more than the body proves? Mostly no

1. Every RESULT item has a proof in the body. The numbers in the RESULT match the body.
2. "PROVED by hand" rests on CITED inputs: Corollary V1 (row 790), Lemmas F, GF and Remark GF'(1) of row 836
   as corrected by check 841, the transfer trace identity and positivity, and Lemma A3 for cubes n < 512.
   The body labels these CITED. The RESULT should say "given the cited inputs".
3. The -log rho clause is true but near vacuous below n = 512; see (d) 2.
4. The opening "Repo search" section (prior-work claims on five refs) is UNVERIFIED. I did not repeat the search.
5. The note's "Independent arithmetic check" is an author replay. It is not an independent check. This check
   (one Opus model, different provider, a different graph construction and solver) is the first one.
6. No Lean verification exists for this note. Run 1 and run 3 are exact certificates in scratch scripts
   outside the repo. Under the repo rule, a written proof landing needs compute or Lean evidence in the repo.

RESULT: 88/201 HOLDS as the new bare 4D SU(2) Wilson strong edge (untwisted; above Carbon's 2/5): (a) criterion is row 836 Lemmas F/GF (Remark GF'(1), as corrected by 841) with R(a,d) telescoping and Lemma M* folding, plus three new steps I checked (periodic two-row strip block, row test compressed by orientation to a left vector, time-reflection tilt giving rate 1/150) - HOLDS; (b) all Section 3 numbers recomputed exactly (z, A,B,C0, H0^2, square remainders, a,d,e,g lower integers, seven G'/z' bounds, p<0.335925, k<0.342809, o<0.328066) and independently certified on the finite circle r=512 and 513 from a plaquette enumeration (p=0.3359232567, k=0.3428075643, o=0.3280646801; row ratios 0.99991119, 0.99993686, 0.10458 < q=0.999945) - HOLDS; (c) with these trees the test fails for every v_Bs at 0.43785 (exact intervals), guide crossing 0.437821, so 88/201 is the method's edge to about 1e-5 - HOLDS; (d) gap >= 1/150 on boxes n1>=512, n2,n3>=6 HOLDS; -log rho on cubes 3<=n<512 HOLDS but is CITED (Lemma A3) and near vacuous (1-rho about exp(-1.4e9)); (e) S(a;(2a)^3) < 1/(2^20-1) < 1/5041 (full excited sum, all flux sectors) and -log P_0 < 2^-19 on (512a)^3 (neutral sector) for a>=36000 HOLD, untwisted only; (f) strong-coupling input that does not read the group or dimension, true for U(1) and 5D too at their own smaller ranges (88/201 itself uses the S^3 constant 1/4 and the 4D strip graph); (g) RESULT matches the body except that "PROVED by hand" rests on CITED inputs (Corollary V1, row 836/841 lemmas, transfer trace and positivity, Lemma A3), the repo search is UNVERIFIED, no Lean or in-repo compute exists, and zero calibrated cutoffs are paid.
