# Check of gap-floor-fl2b-astra62.md (row 1770): FINISH row 1791

Checker: Claude Opus 5.5 (this lane, row 1791). Author of the checked note:
gpt-6.2-astra max (row 1770). Clone revision at start: 3690caf34.

## Plan

1. Read the checked note in full, and its context: ladders/FLOOR.md,
   gap-floor-fl1-astra62.md (5), (8a)-(8b), gap-floor-fl2-astra62.md (6)-(12),
   check 1769.
2. Rederive the exact coefficients (2) and (8) from rows 1754/1766.
3. Check the rational series after (9) and the Cauchy-Schwarz bound for (3).
4. Recompute the mesh enclosures at a = y and a = 2y with own exact code
   (fractions or sympy, python3 -I, scripts outside the clone).
5. Check the units of row 1754's guess -11 log 2/(12 pi^2) and the exclusion.
6. Check the centred error and bulk limit (12)-(17), the U(1) sign from (4),
   the threshold 2^(2^41), and the RESULT and Ladder update.
7. Write the verdict per item and the RESULT line.

## Steps

Step 1 (done). I read the checked note in full (509 lines), FLOOR.md, row 1754
(1)-(10) with (8a)-(8b), row 1766 (4)-(11) and check 1769 in full. The local
logs, verifier and generators that the note cites are in a temporary directory
outside the repository. I did not use them. Every computation below is my own
code, in a new scratch directory outside the clone.

Step 2 (done). Exact checks, script `exact_endpoints.py` (python3 -I,
fractions and sympy). (4) follows from the bounds on T and the moments
E W = 8, E W^2 = 72. (3) is (4) at alpha = 1. The exact limits 1/16 and
15/256 hold. The node counts 7 887 672 and 3 416 952 and the total weight N^4
hold for N = 104, 84. The scalar node counts 367 290 = C(56,4) and
163 185 = C(46,4) fit 53 and 43 folded indices, so the scalar mesh also uses
N = 104 and N = 84 (the note does not state this N). From the integer tables
T_0..T_5 and Q, with S = 2^40, I recomputed all six endpoint intervals
exactly. The boxed SU(2) intervals and the charged intervals follow. One
display is too narrow as justified: with the stated finite circle error
2^-31, the alpha = 1 matrix U(1) interval is [-0.0614525131, -0.0614525122],
which is not inside the printed [-0.061452513, -0.061452512]. The finer
bound 4*32r/768 = 2.40e-10, which the note derives, does give the printed
interval. The SU(2) box is not affected. For alpha = 2 the note gives no
separate finite charged error. The printed charged half-width 0.005806 implies
2.80e-5 beside the strip 5778e-6. This matches the alpha = 1 budget.

Step 3 (done). Strip and scalar-mesh arithmetic, script `scalar_table.py`
(exact). The scalar table gives mean T in [L,H]/(U N^4) of width about 3e-14.
With the strip errors this gives J_U(1)(1) in [-0.0614525126692969,
-0.0614525126692968] and J_U(1)(2) in [-0.0608569241371592,
-0.0608569241371590]. Both lie inside the printed intervals. The strip
numbers hold: 8M/(tau^n - 1) for the circle is below 2^-64 and 2^-54. The
left side of (11) is 0.952 * 2^59. With it the charged strip at alpha = 1 is
3.71806e-5 < 37181e-9. The bare 2^59 would give 3.905e-5 and would not
suffice. The note says "using the left side of (11)", so this holds, but the
margin is 0.002%. The alpha = 2 strip is 5.77766e-3 < 5778e-6.

Step 4 (done). Own float evaluation of (2), script `circle.py`. A direct
mesh mean of T in (1) at N = 40, 64, 104 gives -J_U(1)(1) =
0.0614525126692969 and -J_U(1)(2) = 0.0608569241371591 at all three N.
These agree with the rational intervals to double precision. Float only.

Step 5 (done). Own 49-link check of the pointwise identity behind (2),
script `nodes.py`. I built the tree-slice K from my own group Hessian (see
step 6). At 20 random loop momenta, 49 - alpha * (sum of the four pinned C_ee)
equals 45 + T(p) to 7e-15, for alpha = 1 and 2. In exact rationals at k = 0
and k = (pi,pi,pi,pi), it is 45 and 237/5 (alpha = 1), 45 and 47 (alpha = 2).
So the circle node values -15/256 and -79/1280 in the table hold. This is a
second data path for (1)-(2): a matrix inverse against the alias formula.

Step 6 (done). Lift (6) and stencil (9), script `lift_check2.py`. My own
lift solves min ||dA||^2 + alpha ||b - QA||^2 by least squares on a periodic
fine supercell. Its minimum-norm solution equals Re (6) to 1.4e-15 at
q = pi/4, alpha = 1, and has no component off direction 2. At 60 digits,
(6) minus the stencil (9) is O(q^3) for all base points with z_1 in 0..2,
all parities of z_2, z_3, z_4, and alpha = 1, 2, 1/3. So (9) and the rule
"125/192 + (1/alpha - 1)/2" hold.

Step 7 (running). Independent float value of J, scripts `bgfield.py` and
`bgfast.py`. Method: background field at finite q. I take the coarse wave
b_c = e cos(q x_1) on direction-2 links, q = 2 pi / L_1, its lift from step 6,
and the full SU(2) loss (Wilson plaquettes and the straight pin, as 2 x 2
matrix products). I form the Hessian on the increasing-coordinate tree slice
in right exponential charts, directly from the group products. I do not use
the formulas (7), the stencils or the Taylor expansion in q of the note. I
take K', K'' by central differences in e (delta = 1e-4). Per Bloch sector of
an L_1-cell supercell, d^2/de^2 (1/2) log det K = (1/2)[tr(C K'') - tr(C K' C K')].
Then D_1(q) = (2/L_1) x (sector mean) and J(q) = D_1(q)/(4w). The neutral
block gives the U(1) twin. The charged block is used in the complex basis
X^1 + i X^2. A full three-colour run gives the same numbers to 10 digits.
Checks: the constant wave gives D_1(0) = 1.4e-3, 2.0e-4, 2.9e-5 on 8^4,
10^4, 12^4 coarse tori. This is the exponential approach to zero that the
note's shift identity predicts. Then I extrapolate R(q) = J(q) w /
(h(1 - h/alpha)) to w = 0 by polynomial fits. R and J have the same limit,
and the division removes the pole of h_alpha near w = -0.8.

Step 8 (done). Threshold constants, script `threshold.py` (exact where
possible, log2 floats for sizes). At alpha = 1 and 2: B_loc < 2^190,
2M/m < 2^33, k/m < 2^43, D_s < 2^17, N_R < 2^136, bR < 129, b^-1 < 2^24,
log2 I is about 1.68e6 < 2^21, log2 H_T is about 311 < 398, e^{3+bR} is
about 2^189 < 2^264. The tail in (14) is about 2^-133, below m/(2M^2),
which is about 2^-37. The exponents add to 2^38 + 997 <= 2^38 + 1024, so
s_o <= s_*. Then 6(2^38 + 1024) + 53 < 2^41 and alpha^2/(16 d_-) < 5 for
d_- = 15/256. The threshold 2^(2^41) follows from (17)-(18) and these
bounds.

Step 7 results (done). Runs on supercells L_1 = 4, 6, 8, 12, 16, 24, 32
(q = 2 pi / L_1), with direction-1 torus length 16 to 32 cells and 10 or 12
Bloch points per transverse direction (`batch.log`, `batch2.log`). Going from
10 to 12 points changes D_1 by 2e-5 to 4e-5. Fits of R(q) in w, of degree 1 to 3
on the smallest-w points (`extrap.py`):

| Quantity | My float fits | Exact or claimed |
|---|---|---|
| neutral, alpha = 1 | -0.061479 .. -0.061439 | -0.0614525 (exact, (2)) |
| neutral, alpha = 2 | -0.060878 .. -0.060863 | -0.0608569 (exact, (2)) |
| SU(2), alpha = 1 | -0.35455 .. -0.35434 | [-0.3545983, -0.3544679] |
| SU(2), alpha = 2 | -0.33197 .. -0.33153 | [-0.3373590, -0.3257469], centre -0.331553 |

The neutral rows show that my extrapolation error is a few 1e-5. The charged
part is about five times larger, so my SU(2) error at alpha = 1 is about
1.5e-4. These are float numbers and they prove nothing. They agree with
both enclosures. They also put the sign beyond doubt: J is near -0.354 and
near -0.332. They come from a different derivation and data path, so they
check formula (8), the stencils and the integer runs together, at the 1e-4
level.

## Item 1. Exact coefficients (2) and (8), and their derivation

Verdict: HOLDS.

- (1)-(2). Row 1766 gives the sum of g_p plus the sum of v_c equal to 49 N_c
  (checked in check 1769). Then 96 N_c gbar = 45 N_c + Tr(h/alpha) is exact
  algebra, and -J_U(1) = gbar/8 gives (2). The alias steps hold:
  Q grad = grad_c r, the multiplier |1 + e^{i k_i}|^2 = 2(1 + eps_i c_i),
  the fine inverse 1/(8 - 2 sum eps_j c_j), the factor 1/16, and the
  compressed inverse on d-perp. My own 49-link matrix inverse matches T(p)
  pointwise (step 5). My finite-q background-field run (step 7) gives the
  neutral limit -0.061457 (alpha = 1) and -0.060863 (alpha = 2) against the
  exact -0.0614525 and -0.0608569. That is a third route, through log det at
  the saddle. PROVED (re-derived; float confirmation by two other routes).
- (6) and (9). HOLD (step 6, high-precision and against my own lift).
- (8). The derivation is a hand argument: the saddle stays in the Cartan
  circle, the Haar density is constant in centred right charts, the tree
  slice determinant, and the Taylor coefficient in q of the polarised
  second derivative. I found no error. I did not re-derive the vertex
  formulas (7) or the 773-tuple stencil specification line by line. Those
  are UNVERIFIED as text. The value of (8) is tested in item 4 by a method
  that uses neither (7) nor the stencils. Label: PROVED by hand
  (consistent with my independent numbers).

## Item 2. The rational series after (9)

Verdict: HOLDS, as a definition with a valid tail bound.

- ||C_m|| <= 1/lambda and ||C - C_m|| <= c rho^{m+1} hold on the real torus.
  Telescoping the six charged traces with their lengths and prefactors
  gives (49/4)(1 + 4 + 2 + 6 + 3 + 4)(cA)^4 = 245 (cA)^4 <= 588 (cA)^4. The
  circle tail is 4 alpha c rho^{m+1}/768 = alpha c rho^{m+1}/192. A = 23 is
  the largest slot sum the note lists, so it bounds every vertex. PROVED.
- The rate is rho = 1 - lambda/M, about 1 - 8.9e-7 at alpha = 1. The series is
  a second exact definition, not a practical route.
- J_0 = 661607/21934848 (alpha = 1) and -24587/921984 (alpha = 2) need the
  note's stencils. I did not rebuild them. UNVERIFIED.

## Item 3. The Cauchy-Schwarz bound giving (3)

Verdict: HOLDS. Each alias denominator is at least W/4, so s_i <= 8/W and
T >= 3W/(W + 8 alpha). Weighted Cauchy-Schwarz gives s_i >= 4/(16 - 4c_i^2)
>= 1/4, so T <= 3/(1 + alpha/4). With E W = 8 and E W^2 = 72,
E[W/(W + 8 alpha)] >= 64/(72 + 64 alpha). This gives (4), and (4) at
alpha = 1 gives (3): 263/4352 and 79/1280. All exact (step 2). PROVED.

## Item 4. Scalar mesh, endpoint sums and the two SU(2) enclosures

Verdict: the arithmetic HOLDS AFTER CORRECTION (one printed U(1) interval);
the integer totals are UNVERIFIED; my independent float values agree.

- Scalar mesh (lines 87-100). The method is valid: the tan(p/4) fold, the
  weight and its integral at least 1/16, T in [0,3], outward rounding, and
  the sorted-node weights. The note does not state N; the node counts fit
  N = 104 and 84. From L and H the J_U(1) intervals follow (step 3). I did
  not recompute L and H in integer interval arithmetic. My float mesh mean
  agrees to about 1e-16 (step 4). Label: ARGUED (as the note says).
- Matrix sums. From T_0..T_5 and Q the boxed SU(2) intervals follow
  exactly (step 2). The strip error at alpha = 1 passes only with the left
  side of (11) (margin 0.002%). Correction: with the stated finite circle
  error 2^-31, the printed alpha = 1 matrix U(1) interval
  [-0.061452513, -0.061452512] is not outward. It needs the sharper
  4 * 32 r/768 = 2.40e-10 that the note derives. For alpha = 2 the finite
  charged error is not listed (the printed width implies 2.80e-5).
- The 7 887 672 and 3 416 952 node integer runs: I did not replay them. The
  integer totals, the witness tests and the claims "all nodes passed" are
  UNVERIFIED by me.
- Independent value (step 7, float, guide only). At a = y the extrapolated fits give J between
  -0.35455 and -0.35434 (spread over fit degree and range). The interval
  [-0.3545983, -0.3544679] overlaps this range. My precision, about 1.5e-4,
  does not resolve the interval's width of 1.3e-4.
  At a = 2y the fits give -0.33197 to -0.33153. This
  is inside [-0.3373590, -0.3257469] and 2e-5 from its centre -0.331553.
  The method is a different derivation and data path: real-space group
  Hessian, finite q with extrapolation, least-squares lift. It shares the
  definition of J and the tree slice. It is not a proof.

## Item 5. The exclusion of row 1754's guess

Verdict: HOLDS, with a scope note.

- Units. Row 1754 sets y = beta/4 = 1/g^2 for SU(2) (beta = 4/g^2) and reads
  Y(q) in the same units. One dyadic step of one-loop running gives
  1/g^2 -> 1/g^2 - 2 b_0 log 2 with b_0 = 11/(24 pi^2). So
  d_2 = 11 log 2/(12 pi^2), about 0.06438, is in y units, the same
  normalisation as J. The bound |d_2| < 11/108 holds.
- Both enclosures lie below -0.32, so both exclude -d_2. My float values
  also do.
- Scope. This shows that row 1754's (8) with d_2 fails for this map at
  alpha = 1 and 2. It does not test the universal running. A single step
  from the Wilson action to the straight-block readout carries non-universal
  finite parts. The U(1) twin shows this: its continuum one-loop coefficient
  is zero, but J_U(1) is about -0.061. The note's sentence at line 309 would be
  clearer with "at alpha = 1 (and 2)".

## Item 6. Volume-uniform centred error and bulk limit (12)-(17)

Verdict: HOLDS AFTER CORRECTION (one unjustified count, harmless; the bulk
limit is a sketch).

- Checked and correct: the cell split into 3^4 shares; the identity that
  the added mass has no effect (the chart indicator kills it); the
  domination C_D^{-1} >= L_A by minimising over the exterior; the row sum of
  C(z) - C_D from (14) and the resolvent bound 2M^2 delta <= m; the
  determinant bound (2M)^{|S|/2}; the Gaussian majorant e^{-m|x|^2/2}
  with any subset A' selected; the factorisation of monomials over final
  components; the counting giving (24 N_R)^{-j} at h = s_*; the KP check
  3 N_R |P|/(12 N_R) <= |P|; the u-trick (coefficients of degree <= 3 do
  not depend on epsilon, so (12) follows with tail 2 s_*^{-6} eps^4); the
  identification with A, 0, B, 0 by row 1754 (8a); and (17) with the cosine
  inequality, which gives alpha^2 C_*/(32y). The KP citation matches the
  account index (outline 1273-1347).
- Correction. "Multiplicity at most seven for any input factor" is not
  justified: one plaquette can enter the words of several of the 49 links
  of a cell. The trivial bound 49 gives Q_x and S_{x,eps} at least
  min(1,alpha)/(4536 * 49) times the cell sum, about 4.5e-6 min(1,alpha).
  That is far above m = 1e-8 min(1,alpha), so (12)-(17) are unchanged.
- UNVERIFIED: the constant B_loc in (13) (sketched, not re-derived), and the
  fixed-label sum of the mark terms below s_*^{-2} (plausible, sketched).
- The bulk-limit paragraph (line 455) is a short sketch under a PROVED
  heading. Label: ARGUED. The bound |y' - y - J| <= alpha^2 C_*/(32y) needs
  that limit. On every finite torus the bound holds with J_Lambda(q).

## Item 7. The U(1) sign for every alpha > 0

Verdict: HOLDS. The lower bound in (4), (15 + 8/(9 + 8 alpha))/256, is
positive for every alpha > 0. Given (2), -J_U(1) > 15/256 > 0. Strict
decrease in alpha and the limits 1/16 and 15/256 also hold. PROVED.

## Item 8. The threshold 2^(2^41) for one bare step

Verdict: HOLDS, for one bare step at V = 1 and the stated readout. The
constants and the exponent sum hold (step 8). (18) is correct algebra:
with y >= alpha^2 C_*/(16 d_-), the error is at most d_-/2. For SU(2) the
input d_- comes from the ARGUED enclosure. For U(1) at alpha = 1, (3) is
proved. The error at 2^(2^41) is below 1e-9, so 0.35446 <= y - y' <= 0.35461
at a = y follows, conditional on the integer enclosure. The note states that
this is one step and gives no repeatable threshold.

## Item 9. RESULT and Ladder update

Verdict: HOLDS AFTER CORRECTION.

- The note's RESULT line claims no more than the body. Its labels are fair:
  ARGUED for the enclosures, PROVED by hand for (2)-(4), (12)-(17), with
  the bulk-limit sketch and the item 6 count as exceptions.
- FLOOR.md row FL2b rounds the upper endpoints inward. [-0.35460, -0.35447]
  does not contain [-0.3545983, -0.3544679], and [-0.33736, -0.32575] does not
  contain [-0.3373590, -0.3257469]. Outward roundings are [-0.35460, -0.35446]
  and [-0.33736, -0.32574].
- The ladder text "(8) ... have hand proofs" should add that the stencil
  specification and the integer runs are not yet checked by a second
  party. This check tests the value of (8) only in float.
- The "exclusion" should carry the scope of item 5.
- The cited logs and the verifier are in a temporary directory outside the
  repository. A replay depends on the note's specification. The note says
  this.

## Provenance

One checker, Claude Opus 5.5 (this file). The scripts are in a new scratch
directory outside the repository: `exact_endpoints.py`, `scalar_table.py`
and `threshold.py` (exact, fractions and sympy); `lift_check2.py` (mpmath,
60 digits); `circle.py`, `nodes.py`, `bgfield.py`, `bgfast.py` and
`extrap.py` (float). I ran all of them with python3 -I. I did not use the
author's files. This is not a Lean check. It is not a check by a second
provider. I did not replay the integer runs over 7.9 and 3.4 million nodes.

RESULT: (2) HOLDS, PROVED (re-derived; pointwise 49-link and background-field float checks agree); (8) HOLDS by hand (formulas (7) and the 773-tuple stencil text UNVERIFIED line by line; (6), (9) checked); rational series HOLDS as a definition with valid tail bound (J_0 values UNVERIFIED); Cauchy-Schwarz (3)-(4) HOLDS, PROVED; scalar mesh and endpoint sums HOLD AFTER CORRECTION (alpha=1 matrix U(1) interval is outward only with 4*32r/768, not 2^-31; scalar N not stated; L, H not recomputed); SU(2) enclosures: arithmetic from the integer totals HOLDS, the totals UNVERIFIED (ARGUED), own float values -0.35455..-0.35434 (a=y) and -0.33197..-0.33153 (a=2y) agree; exclusion of -11 log 2/(12 pi^2) HOLDS (same y = 1/g^2 units; scope: alpha = 1, 2, one non-universal bare step); (12)-(17) HOLD AFTER CORRECTION ("multiplicity at most seven" unjustified but harmless, 49 gives m about 4.5e-6 >> 1e-8; B_loc UNVERIFIED; bulk-limit paragraph ARGUED, not PROVED); U(1) sign for every alpha > 0 HOLDS, PROVED; threshold 2^(2^41) HOLDS for one bare step (SU(2) input d_- ARGUED); RESULT and Ladder update HOLD AFTER CORRECTION (FLOOR.md rounds upper endpoints inward, should be [-0.35460,-0.35446] and [-0.33736,-0.32574]; exclusion needs the alpha scope; integer runs and stencils still unchecked by a second party).
