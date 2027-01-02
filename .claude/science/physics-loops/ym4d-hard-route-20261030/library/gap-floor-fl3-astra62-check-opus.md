# Check of row 1793 (gap-floor-fl3-astra62.md), FINISH row 1795

Checker: Claude Opus 5.5 (this file). Author of the note under check:
gpt-6.2-astra max, hand arguments only. This is one check by one model.
It is not an audit.

## Plan

1. Read the note in full. Read FLOOR.md and SU2.md.
2. Read rows 1766, 1770 and checks 1769, 1791. Read row 1783 section 7.3
   and check 1786.
3. Check each item line by line: S3 return, finite volume, U(1),
   the no-threshold theorem, (7) and 5D, (8), (9), (11), citations.
4. Exact computation as a guide where it helps (scratch only).
5. Verdicts, scope (what is excluded, what is open), RESULT line.

## Log

Step 1 (done). Clone pulled (rebase, no error). The note under check
(242 lines), FLOOR.md and SU2.md are read in full. The note was added by
commit 915345341; the clone head is 77c402f74.

Step 2 (done). Read in full: row 1766 check 1769; row 1770 sections
"The straight path and the circle coefficient" (the readout definition);
row 1783 sections 5, 5.1, 7.1-7.3; check 1786 items 3, 5, 6; row 1754
lines 252-286 ((9) and its hard-product corollary); row 1145 section 1
(Bessel ratio bound). Check 1791 is present as an untracked file in the
clone. It has no RESULT line (its step 7 is "running"). So it gives no
verdict on row 1770 yet.

Step 3 (done). Account sources. I fetched YM4_sketch_500.tex and the two
complete-account files at revision 31a47c543775 into a new empty directory
under the temporary area, outside the clone. I read GL3 (2197-2231), QC1-QC3
(7963-7987), RF10 (20348-20363), RF23 (20760-20779), CA-I 4136-4207
(searched for the threshold sentences) and CA-II 27042-27069, 27108-27118.

Step 4 (done). Exact and float guides. Scripts are in the session scratch
area, outside the clone. `exact.py` (python3 -I, fractions and sympy) ran 41
checks; all passed. They cover: c = 63/961 < 1/15 and S = 3/32 at
tau = 1/256; the exact value of (3), 544887/213861376 (about 0.00255) in 4D
and 544887/112190464 (about 0.00486) in 5D; the stated bounds 135/50176 and
27/5120; the exact value of (6), 8311689/855445504 (about 0.0097) < 1/32;
the character series behind (2) for |rho_n| <= tau^n (truncated at n = 400);
(1+u)/(1-u) = (1-8 tau)^(-1); the circle versions of (2); the walk sum
sum_v v_1^2 G_0v = 2c/(1-2dc)^2 in d = 4, 5 (sympy, and a direct walk count
for n <= 5 steps); e^6 > (8/3)^6 > 256; the (9) table (all eight endpoints
and the four differences); eta = 1/3 and 2/3; and the tree reduction (10)
(the two mismatch coefficients and the remaining cost eta, symbolically).
`guide.py` is a float guide only. (a) On a log grid s in [1e-4, 1e6]:
I_{k+1}/I_k <= exp(-1/(1+s)) for k = 1, 2, 3, 6, and I_1/I_0 <=
exp(-1/(1+2s)); the second is tight as s grows. (b) On a 4D torus with
L = 4 and coarse side 4, no fine plaquette holds two interior links of
final straight paths (2048 interior links). (c) On 4- and 5-cycles with a
10-point circle and random weak edge factors, |Cov| <= the right side of (5)
in every case with 2c < 1 (the cases with 2c >= 1 are outside the
hypothesis). None of this is a proof step.

## Item A. The return being tested (S3)

Verdict: HOLDS.

- SU2 S3 asks for a two-sided decrement with a moderate threshold on the
  actions reached from Wilson, and for preservation of that class. S3 names
  no block map and no coordinate. The lane's current coordinate is row
  1770's readout (FLOOR FL2b). The note tests S3 for one block family and
  one coordinate, and says so (line 23: "A coordinate defined by another
  observable is a different return").
- The test uses only the lower half y' >= y - D of the two-sided decrement.
  So it is a weaker hypothesis than S3, and the obstruction is stronger.
- The split F = C + 4yH + 4yR^cl + R^q does not enter the proof. The proof
  reads the full exact marginal. So no choice of head, range or remainder
  bound changes the result. This is correct.
- Necessary parts that the note uses, and that S3 for this map does
  require: the class holds bare Wilson at arbitrarily large y_0 (the
  continuum start), and it holds each exact image while the readout is at
  or above y_a (preservation). PROVED as stated.

## Item B. The finite-volume test, (1)-(5) and (3)

Verdict: HOLDS. I re-derived each step.

- Composition (CITED, row 1754). Each final link is its straight product
  times a central rotation. The conjugation W g W^-1 keeps a class-function
  law, so P_(j+1) = P_j * P_j * p_(s_(j+1)) and the normalized multipliers
  multiply. With rho_n(p_s) = I_(n+1)(s)/I_1(s) (my own Weyl-integral
  derivation; it is GL3 normalized) and row 1145's ratio bound, rho_n(P_k)
  <= tau^n with tau = e^(-z) as in (1).
- (2) (CITED, row 1754 lines 252-261). Row 1754 proves ||p-1|| <= 4tau/(1-4tau)
  and |d_T log p| <= 24 tau for tau <= 1/16. Exact series check passes.
- Gauge representation. F is invariant under coarse gauge changes (fine
  gauge at the coarse sites). Average over that orbit, then use centrality.
  This gives d mu_omega(g) as in the note, with the omega law weighted by
  Z_omega(1). PROVED (re-derived).
- Score mean zero. Global left multiplication g_x -> h g_x conjugates each
  bond argument. Central factors and Haar measure stay fixed. The score
  turns into the score along h^-1 T h. The Haar mean of h^-1 T h is zero in
  su(2). So mu_omega f_e = 0 for each omega. Then the covariance of the
  conditional scores drops out, and (4) follows for e != e'. PROVED.
- (5). This is a Dobrushin estimate. Each step holds: the one-factor ratio
  (1+u)/(1-u) = (1-8 tau)^(-1); the normalized ratio R = (1-8 tau)^(-2); the
  total variation is at most R - 1 = c (1 - 1/R would also do and is
  smaller); delta_v(P_x h) <= delta_v h + c A_vx delta_x h; the mean of the
  site updates contracts in the l1 sense when 2dc < 1. One step is not
  written: P_x is a mu-self-adjoint projection, so
  mu[(F - P_x F) h] = mu[Cov_x(F, h)]. With it the telescoped sum is
  (1/N) sum_n (dh)^t M^n df = (1/4)(dh)^t (I - cA)^(-1) df. PROVED.
- Endpoint sum and (3). Each score oscillates by at most 2S at its two
  endpoints. For parallel links at 0 and v the four endpoint pairs give
  S^2 [2G_0v + G_0,v+e2 + G_0,v-e2]. (1 - cos q v_1)/(4w) <= v~_1^2/8 since
  |sin(n x)| <= n|sin x|. The torus walk sum is the periodization of the
  Z^d walk sum, and the shortest representative is at most each lift. The
  sum gives S^2 c/(1-2dc)^2. Exact arithmetic passes in 4D and 5D. PROVED.
- Scope of (3). It holds for every fine gauge-invariant law and every
  deterministic choice of central pins with tau <= 1/256, on coarse tori
  with all periods >= 4 (periods >= 3 already give a simple graph). It uses
  no norm of the action. The pins must be central (class functions) and
  must not depend on the fine field. A field-dependent pin normalizer
  breaks the convolution form. The note says "Fix all scalar pin strengths
  before integrating that tower", which covers this.
- Consistency (ARGUED, mine). The result matches known physics: a straight
  Wilson line of length L has a perimeter self-energy of order L g^2, so
  the straight decimated link decorrelates once 2^k is of order beta. This
  is the known defect of straight-path decimation. Row 1754's pointwise
  bound 576 e^(-2z) could not be summed; (3) closes that gap with spatial
  decay.

## Item C. The circle (U(1)) comparison, (6)

Verdict: HOLDS, including the correction to row 1783 section 5.1.

- R_0 = I_1/I_0 satisfies R_0' = 1 - R_0/s - R_0^2 (from I_0' = I_1,
  I_1' = I_0 - I_1/s). The root is exp(-arsinh(1/(2s))). It increases and
  is about s near zero, while R_0 is about s/2. The first-contact argument
  is the same as row 1145's for k >= 1. arsinh x >= log(1+x) >= x/(1+x).
  So R_0 <= exp(-1/(1+2s)). Higher ratios use row 1145. PROVED. The float
  guide shows the bound is sharp as s grows.
- Correction to row 1783 section 5.1. HOLDS. On the circle the global
  rotation theta_x -> theta_x + phi leaves every bond angle
  theta_x + theta_B - theta_y fixed. It cannot average the sine to zero.
  So (5.4) does not hold "verbatim" for U(1), and its second term is not
  shown to vanish. Check 1786 item 3 left this route UNVERIFIED. The note
  is right.
- Replacement route. H = H_bar - Cov(conditional scores), so H <= H_bar
  (real symmetric, so also on complex waves). Flat shift: a constant shift
  of all fine direction-2 angles fixes every fine plaquette and shifts each
  length-2^k transport by a constant; Haar invariance gives b_0^* H b_0 = 0.
  Longitudinal zero: Z_omega(V + grad phi) = Z_omega(V) by the shift
  theta_x -> theta_x + phi_x; e^(i q x_2) on direction-2 links is a pure
  gradient; so b_L^* H_bar b_L = 0. The diagonals of the two waves are
  equal. |cos(q v_1) - cos(q v_2)| <= w(v~_1^2 + v~_2^2)/2. The shifted
  terms in axis 2 give the extra 2 sum G by (v_2 +- 1)^2 on the cover. The
  bracket in (6) follows. PROVED (re-derived).
- Lower side. All Fourier coefficients of e^(s cos t) and of the pins are
  nonnegative, so the marginal has nonnegative Fourier coefficients, its
  maximum is at V = 1, and H >= 0 there. With b_0^* H b_0 = 0 this gives
  Y >= 0. PROVED.

## Item D. Theorem "no finite repeat threshold"

Verdict: HOLDS. The exact quantifiers are as follows.

- Family of steps: the repeated dyadic straight-path exact marginal. At
  each step each new link is the ordered product of two links, with a
  central class-function pin of strength s_j in [0, infinity] (soft or
  hard). Each s_j is a number fixed before that integration. It may depend
  on earlier bulk readouts, but not on the field.
- Readout: row 1770's Y(q) = [D(q) - D(0)]/(4w), the Cartan Hessian of the
  full minus-log marginal at V = 1, on direction-2 links in one colour,
  with momentum along axis 1, then the bulk limit and q -> 0. The
  parameter of the class must equal this limit.
- "Uniformly bounded steps": one constant D, independent of y and of the
  input, with y' >= y - D for every class member with y >= y_a.
- "Arbitrarily large bare inputs": the class holds untwisted bare Wilson
  at a sequence y_0 -> infinity and every exact image whose readout is
  >= y_a.
- Order of choices: D, y_a; then y_0, k_*; then all compatible tori. This
  order is correct and the proof uses no other choice.
- The proof is valid. y_j >= y_0 - jD > max(y_a, 1) for j <= k_* forces all
  k_* steps and gives y_(k_*) > 1, against |Y_(k_*)| < 1/256 on every torus.
- Pin rule. (7) uses the first pin. If a_1 is not O(poly(y_0)), or the
  first pin is hard, the interior route of the note (line 139) still gives
  the depth. I checked that route. The 2^k - 2 interior links of distinct
  final paths share no plaquette (by hand, and by the float enumeration at
  L = 4). Their conditional laws are independent translates of p_sigma with
  sigma <= 6 beta_0 = 24 y_0, since the six staples sum to a quaternion of
  norm <= 6. Moving the noises to one side by conjugation gives the same
  convolution form with edge-dependent densities and centres. So
  z >= (2^k - 2)/(1 + 24 y_0) for every pin rule. The theorem therefore
  holds for every pin rule, not only for a_1 = y_0 or 2 y_0. The note says
  this ("no assumption on the initial stiffness").
- Remark (ARGUED, mine). The same argument also excludes drops
  D(y) = eps*y for every eps < 1/2. With the pin-free depth
  k_* <= log2(y_0) + 10, y_(k_*) >= (1 - eps)^(k_*) y_0, which grows like a
  positive power of y_0. The note does not claim this.
- Remark (ARGUED, mine). The proof carries over to a repeated straight map
  with any fixed side L >= 2 (P_(j+1) = P_j^(*L) * p_s, and the interior
  route). So a repeated L_c = 4 straight map with this readout is excluded
  too. The isolated single order-one L_c = 4 step (S2) is a different
  question and stays open, as the note says.
- The circle and 5D versions hold with 1/32 and 1/128, by Items B and C.
  The circle interior term 1/(1 + 16(d-1) y_0) follows from the R_0 bound
  with sigma <= 24 y_0 in 4D.

## Item E. Depth bound (7) and its 5D counterpart

Verdict: HOLDS.

- z >= 2^(k-1)/(1 + 4a_1) from the first term of (1). At k_* this is >= 6.
  e^6 > (8/3)^6 = 262144/729 > 256 (exact). z_(k+1) = 2 z_k + 1/(1+s_(k+1))
  >= z_k, so (3) holds at every depth k >= k_*. Later pins are free.
- 4D: |Y| <= 544887/213861376 < 135/50176 < 1/256 on every compatible
  torus and every allowed nonzero axial momentum. 5D: (7) does not depend
  on d; (3) with degree 10 gives < 27/5120 < 1/128. PROVED.
- The 5D tree value 2y at L = 2 (slope L) agrees with row 1783 section 7.2
  (4y at L = 4), checked in check 1786 item 5.

## Item F. (8) on finite runs

Verdict: HOLDS.

- If y_a <= y_0 - (k_*-1)D, then inputs y_0, ..., y_(k_*-1) are all
  >= y_a, so all k_* steps are forced, and y_(k_*) >= y_0 - k_* D > 1/256
  contradicts (3). So y_a > y_0 - (k_*-1)D. PROVED.
- Example. 6(1 + 4a_1) <= 6 + 48 y_0 < 64 y_0, so k_* <= 2^41 + 7 and
  y_a > 2^(2^41) - (2^41 + 6) for D = 1. Correct.
- (8) depends on the pin rule through k_*(a_1). The pin-free depth of Item
  D may replace it.
- Circle: 8 a_1 in (7) and 1/32 in (8). Correct by Item C.

## Item G. Step two, (9) and (10)

Verdict: HOLDS AFTER CORRECTION (label only).

- Tree reduction (10). Q_2 Q_2^* = 2I. The minimizer and the remaining cost
  eta ||r||^2 with eta = (2/alpha_1 + 1/lambda_2)^(-1) are correct (sympy).
  r = h_eta^(4)(w) b / eta, so ||r|| <= w/eta. PROVED.
- Group pin. The minimized two-rotation loss is central and even, with
  quadratic part eta s(exp X) (the three inverse stiffnesses add). Its
  quartic part differs from eta s. Correct.
- Order-one comparison. The Schur factorization, the equal saddles through
  order two in b, the quartic vertex bound C_f (dim G/eta) ||r||^2 (from
  C^(-1) >= eta Q_4^* Q_4, so Q_4 C Q_4^* <= 1/eta), and the term l with
  l'(0) = 0 together give O(w^2) before division by 4w. Each step is
  plausible and I found no error. But the fixed-volume Laplace expansion
  with derivatives in the background is given in condensed form. I
  checked it in outline only. Correction: label the order-one part of the
  reduction ARGUED (or "PROVED in outline"), and keep PROVED for (10).
- The order-one shift t of the second pin enters only through l and
  through d h/d eta = h^2/eta^2 = O(w^2). So it does not change the limit.
  Correct.
- (9). The first decrements are row 1770 (4) at alpha = 1, 2 (exact match;
  check 1791 step 2 also confirms (3)-(4)). The total is row 1783 (7.3),
  [255/4096, 1/16] for every stiffness (check 1786 item 5 HOLDS). The
  differences 11/20480, 9/4352, 13/12288, 17/6400 are exact. The first and
  second intervals are disjoint. PROVED, for the ordered coefficients.
- Scope. These are ordered (beta -> infinity at fixed torus first)
  coefficients. They are not finite-coupling steps. The note says so. The
  isolated second SU(2) increment needs J^SU(2)_(4,4)(eta), which nobody
  has computed. The note leaves it open. The 4D sentence "lambda_2 =
  alpha_2 by the bare estimate of row 1770" uses row 1770's finite-coupling
  error, which check 1791 has not yet ruled on. (9) does not need it.

## Item H. Telescoping bound (11)

Verdict: HOLDS. The sum of the k drops is y_0 - y_k > y_0 - 1/256 by (3),
so the largest drop is at least (y_0 - 1/256)/k. With k = k_* = O(log y_0)
this is of order y_0/log y_0. It needs the bulk readouts to exist; the note
says so. Mass preservation: the integral of a normalized pin over V is one,
so the partition function is unchanged for each fixed pin sequence. The
twisted-sector statement is UNVERIFIED (not re-derived).

## Item I. Citations of the account

Verdict: HOLDS. Read at revision 31a47c543775 in the primary text.

- GL3 (2197-2231): c_l = (2e^(-beta)/beta) I_(2l+1)(beta). The normalized
  multipliers are I_(n+1)/I_1. The bound exp(-1/(1+s)) is row 1145's, not
  GL3's. The note's wording ("the SU(2) character multiplier") is right.
- QC3 (7963-7987): the block map exponentiates the L^-4 mean of log Z_x
  over the starting sites x in the block. Z_x closes the straight segment
  with contour transports U(y,x), U(x',y'). It is not the implicit mean
  QC1. Matches the note.
- RF10 (20348-20363): c_0 = (11 N^2/(12 pi^2)) log L, with the momentum
  measure (2 pi)^-4 dq, bounded partial sums and geometric convergence; "it
  requires the actual lattice trace calculation". Matches.
- RF23 (20760-20779): a telescoping identity and two-sided drift on a
  formed prefix; "each next step is formed under the separate analytic
  formation and closure hypotheses". Matches. Note: RF23's upper bound
  x_i - x_j <= B_sharp (j - i) is a bounded drop per step for the account's
  own map (QC3) and coordinate. This does not conflict with FL3, which
  concerns a different map and readout. The note says "Those are results
  about their own fields and coefficient".
- CA-I 4136-4207: Balaban's one-step small-field theorem, cited by
  statement on the one-power hereditary class; gamma is at most the CMP 109
  Theorem 3 threshold, "which depends on all the constants chosen before
  it", and at most the CMP 116 (2.31) threshold. Matches. (Also checked by
  check 1769.)
- CA-II 27042-27069, 27108-27118: Theorem 5.14, the cumulative one-loop law
  under hypotheses (a), (b); "The theorem does not assert: a sign, or the
  one-loop value, of an individual increment". Matches.
- The repo-search table (PR 10114/10133/10141 files, gap-lit-2.md) is not
  load-bearing. I did not check it. UNVERIFIED.

## Item J. What the obstruction excludes and what it leaves open

Excluded (PROVED, author's hand proof re-derived here): every return with a
finite threshold y_a and a uniform drop bound D for the repeated dyadic
straight-path exact marginal with central fixed-strength pins (soft or hard,
any pin rule), whose parameter is row 1770's Hessian readout at V = 1 and
whose class holds bare Wilson at arbitrarily large y_0 with all exact images
above y_a. Also its circle and 5D SU(2) versions, and in 5D any law
y' >= 2y - D. No choice of head, range or remainder norm escapes it.

Left open:
- Another block. A QC3-type map that averages logarithms over starting
  sites. The disjoint-string convolution behind (1) fails there. This is
  FL3b (row 1796).
- Another readout. A coordinate from the coefficient of a classical head,
  a Hessian at the action's own minimum, an observable that reads the
  integrated fields, or a Wilson-loop readout.
- Sector masses and partition-function data. They survive exactly. (3)
  says nothing about them or about neutral purity.
- Finite runs. A return on a finite band with y_a > y_0 - (k_*-1)D, and
  any run of fewer than k_* steps. (8) only prices these.
- The isolated single order-one L_c = 4 step (S2) for alpha_0 > 3/20.
- The sign and size of the isolated second SU(2) ordered increment.
- Field-dependent (non-central or fine-field-dependent) pins. The
  convolution form does not apply to them.

## Item K. RESULT and ladder update against the body

Verdict: HOLDS (wording tightening proposed).

- The RESULT does not claim more than the body proves. "Uniformly bounded
  steps" names D. "(9) separates the first two ordered circle decrements"
  says "ordered". The 1/256 claim at depth (7) holds on every compatible
  torus.
- Proposed wording, to make the quantifiers explicit: "No finite repeat
  threshold exists for the repeated dyadic straight-path exact marginal
  (central fixed-strength pins, any pin rule) with the row 1770 Hessian
  readout and a uniform drop bound, for a class containing bare Wilson at
  arbitrarily large coupling and its exact images."
- Ladder files. FLOOR FL3 and SU2 S3 rows are accurate. They should add
  "check 1795: HOLDS" when the lead updates them. The note's Evidence
  bullet says check 1791 is absent; at this check it is present but
  unfinished (no RESULT line). Minor.
- Labels. The order-one part of the step-two reduction should read ARGUED
  or "PROVED in outline" (Item G). All other PROVED labels hold.

## Provenance

One checker (Claude Opus 5.5). I re-derived (1)-(8), (10) and (11) by hand
and checked the arithmetic with exact scripts. The float guides prove
nothing. This is not a Lean check and not an independent-provider check.
The author ran no computation and no Lean for row 1793.

RESULT: return tested (S3 for the straight dyadic map and row 1770 readout) HOLDS; finite-volume test (3) HOLDS (re-derived; one standard self-adjointness step supplied); U(1) comparison (6) HOLDS, and the correction to row 1783 section 5.1 HOLDS; no-finite-threshold theorem HOLDS for every central fixed-strength pin rule (soft or hard), uniform D, class holding bare Wilson at arbitrarily large y_0 and its exact images, readout = row 1770 Hessian at V = 1; depth bound (7) and 5D 1/128 HOLD; (8) HOLDS; step two (9)-(10) HOLDS AFTER CORRECTION (tree reduction and intervals exact; the order-one Laplace comparison is ARGUED, checked in outline only); telescoping (11) HOLDS (twisted-sector mass claim UNVERIFIED); account citations GL3, QC3, RF10, RF23, CA-I 4136-4207, CA-II 27042-27069 and 27108-27118 HOLD; scope: excludes only this map with this readout (also its circle and 5D versions); leaves open averaged (QC3-type) blocks, other readouts, sector masses, finite bands, the isolated L_c = 4 order-one step and the second SU(2) increment; RESULT of the note HOLDS (does not overclaim; explicit-quantifier wording proposed).
