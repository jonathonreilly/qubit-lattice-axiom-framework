# Check of library/gap-middle-agy.md (agy Carbon middle session, row 1918)

Checker: Claude Opus 5.5, laptop subagent, row 1919, 2026-11-30. Source: lane HEAD
bd62cb235 (origin/claude/ym4d-hard-route). Author of the checked file: Google Gemini
(Carbon) in an owner-started agy session. This is a cross-provider check. It is not
an audit.

Labels: PROVED (complete proof, re-derived by me or exact computation by my own
script), CITED (file and line), ARGUED (reasoned, short of a proof), GUESSED.
Verdicts per item: HOLDS, HOLDS WITH CORRECTION, FAILS, NOT CHECKABLE AS WRITTEN.
Floats are guides only. Owner rule (end of library/ladders/README.md): comparison
models are guides; no recalled or numerical constraint is relied on here.

## Plan

1. Read the note in full. Read the agy-middle/ scripts, JSON and the Lean master theorem.
2. Priority 1: Theorem 3.1 against library/gap-weak-design-fable.md (CURV-L),
   rows 1901, 1902, 1906 and audit A10. Recompute the decisive inequalities exactly.
3. Priority 2: Theorem 3.2 against audit A17, row 1851 L99,
   library/gap-bgsd-reconcile-opus.md.
4. Priority 3: Theorem 2.3 against lean/gapchain/ (Stage0, Stage2, PurIo).
5. Priority 4: Theorem 2.2, Lemma 2.1, Theorems 1.1-1.2.
6. Run the verify_*.py scripts with python3 -I -B from a scratch copy, nice, one thread.
7. Verdict line.

Status: DONE.

## Reading log

- Read in full: library/gap-middle-agy.md (318 lines); library/gap-weak-design-fable.md
  (row 1895, 178 lines); library/gap-bgsd-reconcile-opus.md (row 1851, 101 lines).
- Read the relevant parts: library/gap-weak-curv-fable.md L40-L70 and RESULT (row 1901);
  library/gap-weak-tool-astra62.md L33, L220-L248 (row 1860, budget (6));
  library/gap-constraint-audit-opus.md A10 (L165-L189), A17 (L249-L260);
  library/gap-crux-agy-check-opus.md F4, F5 (check 1909); library/gap-crux-agy.md
  Theorem 3.3 (L268-L320); library/gap-irx-dobrushin-astra62-check-opus.md items 1, 5
  (check 1916); library/gap-cont-ct4-fable.md L45-L47 (row 1751); FINISH rows 1851,
  1895, 1901, 1902, 1906, 1907, 1909, 1912, 1916, 1918.
- Lean read: Stage0.lean L144-L256 (betaAt, HasMassGap, latticeU, ExpClusters, Inputs,
  massGap_of_expClusters); Stage2.lean L240-L434 (linkTest, linkTest_mem, oddMoment_eq,
  oddGrid_ratio, cutoff_ratio); PurIo.lean L380-L470
  (su2_fixed_observable_cutoffs_at_fixed_offset); Stage3.lean L185-L226 (joinTwist,
  character, sectorWeight); Stage4.lean L111; Purity.lean L51.
- agy-middle/MiddleBandAgy.lean read in full for its definitions (Parts A-D and the
  master structure, L456-L478).

## Script runs (step 6)

Copies of agy-middle/*.py and *.json went to middle-agy-check-opus/run/. Each script ran
with `OMP_NUM_THREADS=1 nice -n 10 python3 -I -B` in that copy. All four exit 0. The
regenerated sec1, sec2, sec3 JSON files and the regenerated MiddleBandAgy.lean and
lean_certificate_manifest.json are byte-identical to the committed ones. A rerun is the
same data path as the original. It is not an independent check. I deleted the run/
copy afterwards (the brief allows only this file and my scripts).

| Script | What it computes | Load-bearing? |
|---|---|---|
| verify_sec1_disconnect.py | Chebyshev/Bessel series for eq. (1.1) at 8 benchmark (beta, a); sign of d^2/dc^2 log w_eff at c = 0 | No. Theorem 1.2 Part 2 only. The note's section 4 says it also checks "cutoffs covered (<= 4 for beta_max = 11/5)" and "b1/b0 = 263950/666001". Neither is in the script. Its docstring item 1 and the "(0, 2]^2 small-coupling proof" are also absent. |
| verify_sec2_irx_and_bridge.py | XOR preimage counts; log(625/457) > 0.31306; eps_seam formulas (2.4), (2.6) at 8 benchmarks | Arithmetic of Theorem 2.2 Part 2 only. It evaluates the printed formulas. It does not test the formulas. |
| verify_sec3_midband_obstructions.py | 14/7 link disjointness; Riemann bounds on Psi_1 at four (s, beta_max); restricted tree solve at R = 1, 2; I_1(6 beta)/I_0(6 beta) bounds | Yes for Theorem 3.1 Part 2 numbers. For Theorem 3.2 it tests only the restricted ansatz and the unpinned Bessel ratio (both discussed below). |
| emit_and_verify_lean.py | Regenerates the Lean file and a Python twin of each Boolean check | Bookkeeping. |

## The Lean master theorem

`MiddleBandAgy.middle_band_master_certificate : MiddleBandMasterCertificate`
(L456-L474). The structure has eight fields. Each says that a closed Boolean
computation on natural numbers equals `true`:

1. `xorPreimageUniformOK`: each target in {0,1}^3 has 8 XOR preimages.
2. `coboundaryEquivalenceOK`: the Z_2 relocation of Lemma 2.1(2) on small tori.
3. `transcendentalConstantsOK`: log(625/457) > 31306/100000 > 313/1000, and
   57735027/10^8 > 1/sqrt 3.
4. `allIrxBenchmarksOK`: the formulas (2.3)-(2.6) at the eight table rows, with rational
   upper bounds on exp. Regime D tests the bracket with 6 beta in place of
   3 beta (1 + e^(-kappa/2)) (safe side).
5. `cell14DisjointOK`: the 14 links on the 9^4 torus touch 84 distinct plaquettes.
6. `cell7DisjointOffPathOK`: the 7 links on the 6^4 torus touch 42 distinct plaquettes and
   are not the two direction-1 path links.
7. `localRegRareIntervalsOK`: a 64-bin upper Riemann bound on the cap integral and a
   128-bin lower bound on the integral over [u_s, 3 u_s], then
   64 N^14 < 63 (N + D')^14, at (s, beta) = (1/64, 5000), (1/40, 2000), (1/16, 500),
   (1/4, 30).
8. `averagedBlockBgSdOK`: literal identities such as 4 = 2(3 - 1) and
   2 * 50 = 4 (12 * 2 + 1).

What the note relies on it for: the numbers in Theorem 2.2 Part 2, Theorem 3.1 Part 2 and
the arithmetic of Theorem 3.2. The Lean file states no analytic theorem. It does not
state Lemma 2.1(1), the seam bound (2.7), the vMF cap lemma (3.2), the independence step
(3.3), the tree minimisation (3.5), the Jensen step (3.6), or Theorem 2.3. Field 8 checks
only integer identities. The receipt (agy-middle/RECEIPT-MiddleBandAgy.md) says the same.
So "zero-axiom Lean" covers the arithmetic only. HOLDS as a statement about arithmetic.

## Priority 1. Theorem 3.1 (LOCAL-REG-RARE-AND-CURVL-FLOOR)

### 1a. The analysis, (3.1)-(3.3)

- (3.2). Given the exterior, U_e has density proportional to exp(beta <u, F>) on S^3,
  with F the signed staple sum and |F| <= 6 (6 plaquettes per link in 4D, twist signs do
  not change norms). The event "chord of sigma_p U_p at most s" is the chord cap of
  radius s about q_0 = sigma_p S_p^(-1) (right multiplication is an isometry). The
  rearrangement step (cap about q_0 has no more vMF mass than the cap of equal Haar
  size about the mean direction) is correct: on A\B the weight is below e^(r c_s), on
  B\A above, and the two sets have equal Haar measure. The derivative
  (log f)'(r) = (1 - f)(E_B - E_{B^c}) <u, n> > 0 is correct. The change of variable
  u = 1 - cos theta, sin^2 theta d theta = sqrt(u(2-u)) du is correct. PROVED (my
  re-derivation). So Part 1(a), (b) HOLD.
- (3.3). The 14 direction-0 links at x_0 = y_0 with odd transverse sum: two parallel
  links at the same x_0 share a plaquette iff their bases differ by one transverse unit
  vector, which flips the parity. 14 odd, 13 even sites in {-1,0,1}^3. Each link lies
  in C_y and has an incident plaquette of C_y. Given all other links, the 14 links are
  independent vMF variables. PROVED. (3.3) HOLDS.
- (3.4), dyadic cell. Of the 7 even-sum bases y != 0, the 4 with y_1 = 1 give links that
  leave D_z = 2z + {0,1}^4, so they have no plaquette inside D_z. With "plaquettes of
  D_z" read as plaquettes inside the cell, the exponent is 3, not 7. With "plaquettes
  meeting the cell" it is 7. HOLDS WITH CORRECTION (state the reading). Not
  load-bearing: CURV-L uses the ternary cell.

### 1b. The numbers: independent exact recomputation

My script `middle-agy-check-opus/psi_cap_independent.py` uses a different route from
agy (no bins). It writes both integrals as incomplete gamma series in closed form,
bounds sqrt(1 - u/2) between (1 - w)(1 + w/2) and 1 - w/2 (w = u/2; both inequalities
proved by squaring), and brackets each alternating series exactly with Fractions. The
factors sqrt 2 and u_s^(3/2) cancel exactly. Results (exact upper bounds on Psi_1, shown
as decimals):

| s | beta_max | my Psi_1 <= | my 1 - Psi_1^14 >= | agy's printed bound |
|---|---|---|---|---|
| 1/64 | 5000 | 0.93775 | 0.593349 | 0.528749 |
| 1/40 | 2000 | 0.94245 | 0.563898 | 0.498860 |
| 1/16 | 500 | 0.99159 | 0.111485 | 0.084989 |
| 1/4 | 30 | 0.98964 | 0.135644 | 0.105011 |

My bounds are tighter and agree in direction. With Part 1(a) monotonicity, all four
intervals of the table HOLD. PROVED (two implementations: agy's bins plus Lean, my
gamma series).

### 1c. Does it kill CURV-L as designed? No.

Three points.

1. **Wrong budget quantity (correction).** Row 1860's budget (6) is a sum per root,
   `B = sum over connected plaquette sets X containing the root of 4^|X| P(all of X
   marked)` (CITED: library/gap-weak-tool-astra62.md L232-L238; reused for plaquettes
   in library/gap-weak-curv-fable.md L59). It is not the probability that a cell is
   irregular. A cell probability above 1/64 does not by itself make B > 1/64, since a
   cell has many roots. The condition xi_3 <= 1/1856 is a SUFFICIENT condition on a
   Chernoff bound. A mark probability above 1/1856 does not contradict B <= 1/64. The
   correct necessary condition is the k = 1 term: B <= 1/64 forces P(root marked) <=
   1/256. The note's two kill criteria ("1 - Psi^14 > 1/64", "1 - Psi > 1/1856") are
   therefore not the right tests. With the right test, (3.2) gives P(root marked) >=
   1 - Psi_1, and my script `psi_thresholds.py` certifies 1 - Psi_1 > 1/256 at
   beta = 5000 (s = 1/64) and beta = 500 (s = 1/16). So the two claimed intervals
   survive the corrected criterion. PROVED (exact).
2. **Law (scope correction).** The bound holds for the bare Wilson law given the
   exterior fine links. CURV-L prices marks in the fibre law given the coarse field V,
   and only for regular V (chords at most s). For the ternary block every fine link
   enters the constraint, so (3.3) does not hold pointwise in V. Averaged over V
   (exact marginality) it gives E_V[P(mark | V)] >= 1 - Psi_1. That shows the budget
   fails for some V. It does not show that it fails for regular V. ARGUED gap; not
   closed by the note.
3. **Range (the main finding).** CURV-L does not claim to operate there. Its own
   bare Gaussian price is y >= 25/s^2 (CITED: library/gap-weak-curv-fable.md L59 and
   RESULT L216; y_0 = beta per library/gap-weak-tool-astra62.md L33): 6400 at
   s = 1/16, 40000 at s = 1/40, 102400 at s = 1/64. The interacting float guide of row
   1901 puts it above 2 x 10^5. The design file itself says "A weak step does not reach
   beta of order 1 to 10" (library/gap-weak-design-fable.md L151). My exact bisection
   (`psi_thresholds.py`, each endpoint an exact check) gives the largest certified
   beta:

   | s | cell test 1 - Psi^14 > 1/64 | root test 1 - Psi > 1/256 | CURV-L price 25/s^2 |
   |---|---|---|---|
   | 1/64 | 10935 (2.670/s^2) | 9125 (2.228/s^2) | 102400 |
   | 1/40 | 4271 (2.669/s^2) | 3564 (2.228/s^2) | 40000 |
   | 1/16 | 683 (2.668/s^2) | 570 (2.227/s^2) | 6400 |

   The obstruction stops near 2.2/s^2 to 2.7/s^2 (this is what this bound can certify;
   the true cut-off is not computed). CURV-L starts at 25/s^2, a factor of about 9 to 11
   higher. There is no overlap at any s. So Theorem 3.1 kills only a WEAKER version: a
   CURV-L-type step with the same marks, run at bare beta below about 2.2/s^2 (for
   example, pushed into the middle band at beta 1 to 10^3). That version was never
   proposed.

What Theorem 3.1 does give, and it is new on file: the LOCAL statement that audit A10
asked for. For every beta in [0, 683] at s = 1/16 (so for all of [2, 10] and far
beyond), the probability that one fixed ternary cell is not regular, given ANY exterior,
is above 1/64; at beta = 10 it is above 1 - 10^(-21). This replaces the recalled
"3/(4 beta)" argument of row 1895 section 8 for the statement "the regular set is rare
locally at beta <= 10". It moves A10's grade from ARGUED to PROVED for the local form, at
bare entry and for the V-integrated law.

**Verdict Theorem 3.1: HOLDS WITH CORRECTION.** (3.1)-(3.3) and the four intervals are
PROVED (re-derived; numbers recomputed independently and tighter). Corrections: the kill
test must be the per-root term 1 - Psi_1 > 1/256 (the intervals survive it); the result
is for the V-integrated bare law; (3.4) exponent 3 or a stated reading. The claim
"killing CURV-L across [0, 5000] at s = 1/64 / [0, 500] at s = 1/16" FAILS as a claim
about CURV-L as designed: CURV-L's own operating range starts at 25/s^2, about ten times
above every certified point. Nothing in rows 1901, 1902, 1906 is refuted.

## Priority 2. Theorem 3.2 (AVERAGED-BLOCK-BG-SD-OBSTRUCTION)

### Part 1 (non-polynomial polar block)

The example W_c = 0 (four paths +I, four paths -I) is right, and W_hat jumps across
{W_c = 0}. The phrase "non-empty interior in codimension 4" contradicts itself (the zero
set of a quaternion-valued map is codimension 4 generically and has no interior). That
W_hat is not a trace polynomial is true. "Finite-word polynomial SD equations do not
close" is ARGUED: a truncation can carry W_hat-moments as extra unknowns. HOLDS WITH
CORRECTION (wording), ARGUED. Not decisive for row 1851.

### Part 2 (tree overshoot 4/(3 + cos q))

agy minimises the fine curl energy only over a_2(x_1). I solved the full constrained
problem exactly, with ALL 128 fine link variables free (script
`middle-agy-check-opus/tree_fullfield_guide.py`, Fractions, KKT by exact row reduction;
coarse period 1 in directions 0, 2, 3 loses nothing because the problem is convex and
invariant under coarse translations there). Result: ratio 2 at R = 1 (q = pi) and 4/3 at
R = 2 (q = pi/2), equal to (3.5). I also re-derived the restricted minimiser
d_hat = i sin q/(6 + 2 cos q) and E_fine = 8 beta sin^2(q/2)/(3 + cos q) by hand. The
impedance subtraction 1/beta'_obs = w/D - 4/s is the series-spring formula, so it
extracts the constrained tree coupling exactly at tree level. PROVED at R = 1, 2 (exact
script), hand formula for all q (restricted ansatz; the full-field agreement at R = 1, 2
is the evidence that the ansatz is not lossy). HOLDS. It concerns the UNCALIBRATED block
only. Row 1851 L99 asks for a calibrated block, so Part 2 is motivation, not a refutation.

### Part 3 (calibrated U(1) decrement)

- Jensen direction: f(theta) = -(1/N_c) log Z(theta)/Z(0) satisfies f <= -(1/N_c) E_0[Delta S]
  after the Haar-preserving shift. f'(0) = 0 and the first-order terms vanish. So
  D/16 = f''(0) <= the second derivative of the expected cost. Correct (my check of
  D = 16 f''(0) from row 1835's b_R formula, CITED via row 1851 item 1).
- Counting: 8 cell-boundary (2,1) plaquettes per coarse cell, each shifted by
  lambda theta/4. With the normalisations of row 1851 item 4 (pin s cos, plaquette
  beta cos), the expected cost has theta^2-coefficient s(1 - lambda)^2/16 +
  beta mu_p lambda^2/2. The printed middle expression "8 (beta mu_p/2) lambda^2/16"
  equals beta mu_p lambda^2/4, a factor 2 too small. The printed final value
  (1/16) 8 beta mu_p s/(s + 8 beta mu_p) is the correct minimum. Typo only.
- **Gap.** E_0 is the expectation under the PINNED measure e^S k_s(I | U) dU at
  theta = 0, not the Wilson law. The note bounds mu_p = E[cos theta_p] by conditioning
  one link on its exterior, which gives a vMF law with |F| <= 6 only for the Wilson
  law. Under the pin, every fine link enters some W_c (each fine link lies in exactly
  one averaged path), so the one-link conditional law carries the pin factor and the
  bound I_1(6 beta)/I_0(6 beta) is not justified. The script computes exactly this
  unpinned ratio.
- **Repair (PROVED here, by hand).** Rotate the plaquette's direction-2 link by e^(i phi)
  and its path partner by e^(-i phi). The path product, hence W_c, W_hat_c and the pin,
  do not change. The partner is not in the plaquette. Given everything else in this
  one-parameter orbit, phi has a vMF law with concentration at most 12 beta (two links,
  six plaquettes each). So mu_p <= I_1(12 beta)/I_0(12 beta) < 24 beta/(24 beta + 1),
  using the note's own integration-by-parts inequality I_1/I_0 < 2z/(2z + 1) (I
  re-derived it: I_1 = (z/pi) int sin^2 e^(z cos), sin^2 < 2(1 - cos)). Corrected (3.6):
  Delta y_cal,U(1)(s; pi) >= (beta/4)(1 - I_1(12 beta)/I_0(12 beta)) > beta/(4(24 beta + 1)) > 0
  for every s > 0. Corrected constants: > 1/98 at beta = 2, > 1/97 at beta = 4,
  > 2/193 at beta = 8 (the note: 1/50, 1/49, 2/97). The sign survives.
- **Logic (FAILS).** "No sound SD + RP + Gram truncation can contain 0 in its 4D compact
  U(1) interval" does not follow. A sound enclosure contains the true value. It can also
  contain 0 if its lower end is at or below 0. Row 1851's width bound 0.064 applies to
  SU(2), and even a U(1) interval of width 0.064 can contain both 0 and a true value of
  1/97.

What survives: for the calibrated polar averaged block at R = 1, the TRUE one-step U(1)
decrement is strictly positive, bounded below by about 1/96 uniformly as beta grows
(corrected constant). So the U(1) clause of row 1851 L99 ("its U(1) interval contains 0")
asks for a loose U(1) enclosure. It tests looseness, not physics. That agrees with audit
A17 (the U(1) masslessness at beta = 4, 8 is a numerical belief, demoted) and gives it a
proved reason for this observable. It does not decide the SU(2) side of the criterion
(an SD + RP enclosure of width < 0.064 inside [0.032, y/2]), which the note does not
touch.

**Verdict Theorem 3.2: HOLDS WITH CORRECTION** for Parts 1-3 as mathematics (Part 3 with
12 beta in place of 6 beta). The conclusion "refuting calibrated cell-averaged
BG-SD-FLOW" (RESULT line) FAILS: the engine is not refuted. What is shown is that the
U(1) twin clause of the deciding criterion cannot discriminate for this observable. Under
the owner rule twins are guides, so BG-SD-FLOW for a calibrated averaged block stays
UNDECIDED, decided by its SU(2) enclosure alone.

## Priority 3. Theorem 2.3 (trajectory ExpClusters bridge)

### What the consumer needs (CITED, Lean)

- `ExpClusters L K nu m` (Stage0.lean L228-L232): for every Z in PositiveSpan,
  frequently in j, there is C (depending on Z and j) with
  latticeU (nu j) Z ((2n+1) a_j) <= C exp(-m (2n+1) a_j) for all n.
- `Inputs` (L234-L242): StrictMono K, beta_j > 0, nu j an infinite-volume limit at
  beta_j = betaAt L M (K j) g_0, and convergence of moments.
- `Stage2.massGap_of_expClusters` (Stage2.lean L588; Stage0.lean L252 carries `sorry`
  for its Stage-0 copy) gives HasMassGap (centredOf S) m. Its key tool
  `oddGrid_ratio` (Stage2.lean L393) removes C by log-convexity; its docstring already
  says "removes the prefactor even when it varies with the cutoff".
- `oddMoment_eq` (L330) identifies latticeU with the centred reflection moment of
  `linkTest` (L255). `linkTest_mem` (L258) proves only that linkTest is bounded,
  measurable, in the upper algebra, and supported in a bounded set Q.

So at each good j the consumer needs exponential decay in t at one rate m > 0 in
PHYSICAL units, the same m for all j, with any constant.

### What Theorem 2.3 gives

A conditional reduction: if, for infinitely many j, (1) the coarse marginal at a FIXED
physical spacing a_bar = L^(-k_*) lies in a 4D Dobrushin ball (single link or star) with
j-independent constants, and (2) the fibre law given V clusters at a j-independent rate
mu_fib in coarse units, uniformly over ALL coarse V (2.10), with coarse sensitivity
(2.11), then ExpClusters holds with m = min(kappa, mu_fib)/(2 a_bar).

Checks of the steps:
- Step 1, the identity Cov = (1/|I|) sum_t sum_i <(I - Gamma_i) P^t F, (I - Gamma_i) G>:
  correct (telescoping with I - P = (1/|I|) sum (I - Gamma_i)^2). The Lipschitz
  propagation and Neumann sum are the standard Dobrushin covariance argument. ARGUED
  (standard; constants not re-derived).
- Step 2, total covariance and kernel convolution: correct in form. Correction:
  K_4(kappa) = 4((e^kappa + 1)/(e^kappa - 1))^4 equals 4 sum_x e^(-kappa |x|_1), which is
  SMALLER than 4 sum_x e^(-kappa |x|_inf). The right constant is
  4 sum_(k>=0) ((2k+1)^4 - (2k-1)^4) e^(-kappa k) (with (-1)^4 read as 0 at k = 0),
  also finite. Harmless, because C is free in ExpClusters.
- Step 3 needs S(Z, j) = sum_e l_e(B_j) < infinity (chord Lipschitz constants of
  linkTest). The Lean API gives boundedness and bounded support only. A bounded
  measurable function can have infinite Lipschitz constant. Repair: state (2.10),
  (2.11), (2.13) with single-link oscillations instead of Lipschitz constants (the
  Dobrushin bound works with oscillations, and each is <= 2 sup|B_j|, finite at fixed
  j). NOT CHECKABLE AS WRITTEN until restated; the repair looks routine (ARGUED).
- "Prefactor annihilation" is a correct reading of the definition of ExpClusters and of
  oddGrid_ratio. It is not new.
- "Overturning Row 1751 L47's Theta_0^K prefactor objection" FAILS. Row 1751 L47
  (library/gap-cont-ct4-fable.md) is about a RATE lost per step ("any loss per step above
  the scaling factor gives a rate that is zero in physical units"), not a prefactor.
  Theorem 2.3 assumes the rate away (mu_fib independent of j).

Is it a usable route? Not as it stands (ARGUED). Hypothesis (1) says the theory, blocked
to a fixed physical spacing, sits in a high-temperature Dobrushin ball (beta_IR < 0.36)
for infinitely many cutoffs. That is confinement at scale a_bar, the crux itself.
Hypothesis (2) asks for fibre clustering uniform over every coarse background V. The
note's own Theorem 3.3 Part 2 says worst-background uniform Poincare bounds fail for
stiff pins (second wells, WellCert, ChimneyCert); clustering is weaker than Poincare, so
this is a tension, not a contradiction. The note's section 5.2 lists both as open.

**Verdict Theorem 2.3: HOLDS WITH CORRECTION** as a conditional reduction (K_4 constant;
oscillations in place of Lipschitz constants). Its two hypotheses carry the whole
problem. The claims "prefactor-free bridge proved" (true but already in the Lean design)
and "overturning row 1751" (FAILS) are overclaims. It supplies a correct target shape
for the consumer: rate uniform in physical units, prefactors free.

## Priority 4

### Lemma 2.1 (64-pair identity)

Part 1: sectorWeight beta s 0 0 = (1/8) sum_e twistedPartition (joinTwist e 0)
(Stage3.lean L224, character e 0 = 1), and 8 XOR preimages per target. With the
identifications cited from Purity.lean L51 and Stage4.lean L111 (I read the statements,
not the proofs of electricProj zeroFlux = neutralProj), (2.1) follows. Part 2: the sign
bookkeeping is right (spatial plaquettes get sigma^2 = 1, temporal (i,3) plaquettes get
sigma(x_3) sigma(x_3 + 1)); Lean field 2 checks it on small tori. HOLDS (PROVED given
CITED Lean statements and the assumed Z_2 covariance of the kernel).

### Theorem 2.2 (IR-X in purity form)

Structure. Peel the constants and the remainder in sup norm; interpolate the seam terms
(2.9); compare join and split near each seam by a weighted Dobrushin comparison, using
that the slab of radius u'/2 - r_0 about a seam sees the same local specification in
both geometries (H1). Summing the 64 pair bounds gives (2.8). The logic is sound.

- Regime D. theta_kappa: the spatial-link neighbour count is wrong (true: 12 at
  Delta delta = 0, 4 at 1/2, 2 at 1; printed: 8, 8, 2), but the printed sum is larger,
  so theta_kappa is a valid upper bound. The influence beta kappa_vMF(omega_0) per
  neighbour is CITED (Theorem V, Lemma V-Var; kappa_vMF equals the slope a_11 that check
  1909 F4 derived). The maximum-principle step for m_u is correct. Correction to (2.4):
  a seam-crossing polymer has all link midpoints at delta < r_0 - 1/2, which gives
  (8 r_0 - 7) n'^3 links per seam (9 at r_0 = 2) and exponent
  e^(-kappa(u'/2 - 2 r_0 + 3/2)); the printed polymer term has 4 r_0 = 8 and
  e^(-kappa(u'/2 - 2 r_0 + 1)). The ratio is (8 r_0 - 7) e^(-kappa/2)/(4 r_0) <= 9/8.
  All eight certified eps_seam are below 0.05 against 1/4, so every benchmark survives.
  Regime D to 2/9: PROVED given CITED (it is the same Dobrushin ball as check 1909's
  fallback, now with a seam output).
- Regime S (to 0.36092). It rests on library/gap-crux-agy.md Theorem 3.3(A) (8-link star,
  Lemma GF with a gauge choice per exterior link). Check 1909 checked Lemma 3.3a and
  refuted Part B; it did not check Part A. I checked the algebra of the two-component
  Lyapunov system (Z_oct = (1 + x)/D, Z_{-c} = (1 + 2x)/D, column ratio
  6x(1 + x)/D < 1 iff 12x^2 + 10x < 1) and the count of 12 stars with one non-fixed
  adjacent link each. I did not re-derive the block coupling step or the new tilted
  boundary sum. ARGUED here.
- Hypotheses. (H1) requires the short polymers to agree EXACTLY across the periods u',
  2u' and across sectors. Check 1916 item 5 (library/gap-irx-dobrushin-astra62-check-opus.md
  L198-L215) found the same condition in row 1912's IR-X and noted that no blocked family
  is known to satisfy it. (H3) asks for sup_V |W_rem| <= small over the whole torus,
  which is extensive for any genuinely non-local remainder unless it is zero, and for
  delta_fib <= 63/1000, which is the fibre's own purity defect (the note's Theorem 3.3(a)
  shows that for a -> 0 it equals the fine purity log-ratio).
- Priority. "First complete, explicit-constant proof of (IR-X) in the repository" is
  not right: row 1912 (ended 01:35Z, check 1916 HOLDS WITH CORRECTIONS at 01:58Z)
  already proves IR-X for period-compatible families, with a strong ball to 0.44. The
  agy session ran 00:58Z-01:55Z, so it may not have seen it.

**Verdict Theorem 2.2: HOLDS WITH CORRECTION** as a conditional, period-compatible IR-X
lemma in purity form, Regime D (to 2/9) PROVED given CITED with the (2.4) constant fix;
Regime S (to 0.36092) ARGUED (rests on unchecked crux-agy 3.3(A)). "Without transfer
matrices or Lemma SYM" is true. It is a purity-form companion to row 1912, not a first
proof, and it moves the open part into (H1) period compatibility, delta_rem and
delta_fib.

### Theorem 1.1 (fixed-beta disconnect)

PurIo.lean L392-L414 gives, for any infinite A, extracted K(j) in A with
betaAt/(K(j) log L) -> 11/(3 pi^2) > 0. So A_{<= beta_max} cannot be infinite, and
Parts 2-3 follow by finite modification of frequently-statements. The bound
betaAt >= y > 2^2800 is internal to the proof (L425-L426, `runDomain`), not exported;
the y > 2^2800 value is CITED (row 1464, check 1467). The summary's count
"floor((beta_max - beta_0)/Delta beta) + 1 cutoffs" is not proved anywhere (no Delta beta
is defined) and the script does not compute it. HOLDS (elementary); the summary count is
unsupported.

### Theorem 1.2 (blocked action is not Wilson)

Part 1. Step 1a: the convolution of each pinned coarse link with the adjoint
representation gives the factor I_3(a)/I_1(a), and the fine adjoint Polyakov correlator
is an HS norm of a non-zero operator, so it is positive. Step 1b: given the exterior,
the two collinear fine links of the pinned path are independent vMF variables, so the
spin-(k-1)/2 Peter-Weyl coefficients of e^(Phi') decay like C^k/(k!)^3, while an affine
slice (a vMF density) decays like 1/(k-1)!. (A dimension factor k is dropped in the vMF
coefficient; it does not change the conclusion.) PROVED (my reading of each step).
Part 2: series (1.1) not re-derived; the script evaluates it at 8 points. HOLDS for
Part 1; Part 2 is checked by script only. The result is expected and does not move
any endpoint.

### Theorem 3.3 (not in the brief's priorities)

Part 1(a), (3.7): I re-derived e^(-2a) <= z(a)^(-1) e^((a/2) Re tr W_hat) <= e^a and
the bound 24 a u' n'^3. HOLDS. Parts 1(b) and 2 were not checked.

## Summary table

| Item | Verdict | Label |
|---|---|---|
| Lean master theorem | HOLDS (arithmetic only; no analytic theorem is stated) | PROVED (kernel, per receipt) |
| Thm 3.1 analysis (3.1)-(3.3), four intervals | HOLDS (numbers recomputed independently, tighter) | PROVED |
| Thm 3.1 "kills CURV-L" | FAILS as designed (CURV-L starts at 25/s^2; obstruction ends near 2.2-2.7/s^2); HOLDS WITH CORRECTION for the weaker version and as A10's local statement (per-root test 1/256; V-integrated law) | PROVED (local A10) / ARGUED (regular V) |
| Thm 3.2 Part 2 tree ratio | HOLDS (exact full-field solve at R = 1, 2) | PROVED |
| Thm 3.2 Part 3 | HOLDS WITH CORRECTION (12 beta, not 6 beta: > 1/98, 1/97, 2/193); "no sound truncation contains 0" FAILS; "refutes BG-SD-FLOW" FAILS | PROVED (corrected bound) |
| Thm 2.3 | HOLDS WITH CORRECTION as a conditional reduction; not a usable route alone; "overturns row 1751" FAILS | ARGUED (standard steps) |
| Lemma 2.1 | HOLDS | PROVED given CITED |
| Thm 2.2 | HOLDS WITH CORRECTION (conditional, period-compatible; D PROVED given CITED, S ARGUED; not first on file) | PROVED (D) / ARGUED (S) |
| Thm 1.1 | HOLDS | PROVED |
| Thm 1.2 | HOLDS (Part 1); Part 2 script only | PROVED / script |

## Scripts written for this check (all in middle-agy-check-opus/)

- `psi_cap_independent.py`: exact upper bounds on Psi_1 by incomplete-gamma series.
- `psi_thresholds.py`: exact bisection of the certified beta for the cell test and the
  per-root test.
- `tree_fullfield_guide.py`: exact (Fractions) full-field constrained tree energy for
  the cell-averaged block at R = 1, 2. Despite the file name it is exact, not a float guide.

No Lean was run. Nothing was committed or pushed.

VERDICT: HOLDS WITH CORRECTIONS - surviving: Theorem 3.1's cap bound and intervals (recomputed independently) as a proof of audit A10's local statement, but not as a kill of CURV-L as designed (obstruction ends near 2.2/s^2-2.7/s^2, CURV-L starts at 25/s^2); Theorem 3.2's tree ratio and a positive U(1) decrement with 12 beta in place of 6 beta, which shows the U(1) clause of row 1851 cannot discriminate but does not refute BG-SD-FLOW; Theorem 2.3 as a conditional reduction whose hypotheses are the crux; Theorem 2.2 as a conditional period-compatible IR-X lemma (single link to 2/9 proved given cited lemmas, star to 0.36092 argued, after row 1912); Theorems 1.1, 1.2 Part 1 and Lemma 2.1.
