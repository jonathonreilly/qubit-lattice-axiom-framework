# Check of row 1797 (gap-su2-cell2-astra62.md), FINISH row 1802

Checker: Claude Opus 5.5 (one reader). Author of the checked note:
gpt-6.2-astra max, hand arguments. This check is not an independent
derivation of the note's claims; exact re-runs use my own scripts.

## Plan

1. Read the checked note in full. Read context: ladders/SU2.md rung S1,
   row 1779 first lemma, row 1784 and its check (row 1790), Neon row 1783
   section 3 with check 1786, the Lean files ChimneyCert.lean and
   WellCert.lean.
2. Item (a): the chessboard (reflection-positivity) step (1)-(3), for both
   tilt signs, both periods, both sizes. Check that each reflection is a
   legitimate reflection of the actual law.
3. Item (b): exclusions (13), (13a-b).
4. Item (c): widened mark (6) against the Lean printed configurations;
   one-cell bounds (9)-(12); placement estimates.
5. Item (d): comparison fields, rejection threshold (14), U(1), 3D-circle,
   5D statements, RESULT scope.
6. Re-run integer and rational checks with exact code outside the clone.
7. Verdicts and RESULT line.

## Steps

- Step 1 (done). Pulled the branch; head recorded below. Read the checked
  note (303 lines) in full. Read in full: ladders/SU2.md, row 1779 section
  "The first lemma for attack 1", row 1784 (290 lines), check 1790
  (234 lines). Read Neon row 1783 sections 3.1-3.4 (CHIMNEY-WELL and its
  twins). Read the Lean definitions that print the configurations:
  ChimneyCert.lean (interaction, strength, fieldTable, staple_cap,
  bottomEdge/topEdge, bottom_holonomy) and WellCert.lean (interaction,
  staple_cap, central_holonomy). Next: rule on items (a)-(d).
- Step 2 (done). Branch head at check time: 89257358d. Read the slope
  statement `su2_fixed_observable_cutoffs_at_fixed_offset` in
  lean/gapchain/GapChain/PurIo.lean L392-L405 (beta_K / (K log L) tends to
  11/(3 pi^2) on a subsequence of every infinite set). I did not open the
  release files or the Sussman-Alpoge outline lines.
- Step 3 (done). Exact checks, python3 -I with fractions. Scripts are in
  /private/tmp/claude-501/check1802/ (arith.py, lean_and_fields.py,
  curl.py), outside the clone. All 89 + 13 checks PASS. Results are in the
  section "Exact checks" below. Next: write the rulings.

## Exact checks (guide; the hand arguments are the proof)

- Chimney geometry, brute force on the lattice for d = 3, 4, 5: nine
  internal faces; each vertical has k = 2d - 4 outer faces; the 8k outer
  faces are distinct; each contains exactly one free chimney link. B_d =
  8k - 15 is 1, 17, 33 for d = 3, 4, 5. With a temporal bottom plane, each
  vertical has exactly one time face among its outer faces.
- (8): subtracted powers 3 B_d/4 x 4/11 are 51/11 (4D) and 9 = 99/11 (5D);
  d minus these is -7/11 and -4.
- Slope window: with 3.14159 < pi < 3.14160, 4/11 < 11/(3 pi^2) < 3/8.
- Bottom-only exponents: d - (51/32) k_f (3/8) is 53/128 (4D, k_f = 6) and
  7/32 (5D, k_f = 8). Cap: -9/16 + 1/32 = -17/32 < -1/2; 1 + 19/32 = 51/32.
- One-cell numbers: q_- = 175/512, q_+ = 337/512; marked weight
  [687, 849]/1024; other weight [1711, 1873]/2048; odds multiplier
  [1374/1873, 1698/1711]; lambda = (512/1711, 512/687); the [0,1] case gives
  16/3. C_x remainder 7(2d-3)/8 - 4 is 3/8 (4D) and 17/8 (5D); the chimney
  remainder k - 15/8 - 2 is 1/8 (4D) and 17/8 (5D).
- Lean data (parsed from the files as data): ChimneyCert `fieldTable`
  gives max |f|^2 = 3.2429 on the eight verticals (links 0-7), below
  325/100 < (15/8)^2 = 225/64, and below 1/1000 on the middle links. All 12
  printed unit links have norm exactly 1. `bottomEdge` = (1,1,1,-1) gives
  H_bot = -1; `topEdge` = 1 gives H_top = 1. WellCert `fieldTable` gives
  max |f| = 0.3203 on the eight boundary links (0-7), below 33/100 < 5/8
  (4D threshold of C_x) and < 7/8 (5D).
- Comparison fields, exact arithmetic in Q(sqrt3): field E has outer staple
  sum exactly 0 on both link directions of the 12 square in 4D and 5D. Field
  B has outer real projection 7/2 (4D) and 9/2 (5D), above (2d-3)/2. C_x
  passes for E in 2 of 6 (4D) and 4 of 24 (5D) spatial permutations, equal
  to 1/C(d-1,2). Mean spatial loss of E after the average: 1 (4D), 5/6 (5D).
  1/65 - 1/4097 > 1/100; V >= 2^39 at v = 12 in 4D and 5D; V' a_*/100 >
  h/8; a_*/4 > 2^-6 h; A(2v) < 4 2^d / V < h/8 at x = 1/V; the mixture loss
  stays in [1/4, 3/4] for p <= 1/9. h is in (168/625, 168/457), inside
  (1/4, 1/2). Flux: every n/s at v = 12 is a multiple of 24, and
  (pi/6) a b is in 2 pi Z for all side pairs.
- Gaussian slope input: for open cubes (d, b) = (3,2), (3,3), (3,4), (4,2)
  the curl restricted to non-tree edges has full column rank
  (d-1) b^d - d b^(d-1) + 1, and the trace of the projection onto im D is
  the same on every orientation (exact rationals).

## Rulings

### (a) Chessboard step (1)-(3) and (14a). HOLDS.

**(2), the cut step. PROVED (checker).** I checked each step.
- The transfer form is legitimate for the actual law. Integrate the time
  links into the electric convolutions C_k. The gauge projection is the
  identity on invariant functions. The coupling of each time-like face
  belongs to one spatial link of one layer, so inhomogeneous couplings are
  allowed. M_k and C_k commute with the gauge action.
- C_k is positive with finite trace. Its kernel exp(-b(1 - c)) has
  nonnegative character coefficients for SU(2) and U(1).
- The electric cut is the centre-sign unitary R at one slice. It maps
  invariant functions to invariant functions. It commutes with M_0, since
  each spatial plaquette has zero or two links on the sheet. Its operator
  norm is one. Hoelder uses only that norm, so R need not commute with C.
- The identity ||M C^(1/2)||_(2n)^(2n) = Tr(MCM)^n = ||C^(1/2) M||_(2n)^(2n)
  is correct (cyclicity of Tr(AB)^n = Tr(BA)^n). Each factor
  Tr(M_(k+e) C_k M_(k+e))^n is the untwisted periodic partition function with
  slice k+e and layer k repeated. Each Z_R is an integral of a positive
  weight, so its logarithm exists.
- The time seam is treated in the original time direction first. All later
  axes see untwisted tori, so R = I there. This is the right order.
- The averaging claim is correct. In each axis the source coordinate is
  uniform with weight 1/n (two terms of weight 1/(2n) for a slice, two for
  a layer). The axes are independent. So, for each orientation alpha, the
  reference alpha face of a final term is uniform over all alpha faces. The
  weighted fraction of terms tilted in alpha is |S_alpha|/n_Lambda.

**(1). PROVED (checker).** With one orientation, the bound is
log Z_R(u) <= N p_alpha(u) + (n_Lambda - N) p_alpha(0) for each cut. Summing
the 2^(d-1) cuts and dividing by the neutral mass, which contains the
untwisted mass, gives (1). The flow boxes play no part: (1)-(4) concern
bare fine faces only. A face on a seam uses its signed transport, and a
local set can be moved off the seam by a centre gauge change. So the
reflection (trace Hoelder) is applied to the actual neutral Wilson law,
with its time seam and electric cuts. This is the step that check 1790 C6
found missing. It is now written, and it is correct.

**Pressure input. PROVED at the level written (checker); CITED for the 4D
SU(2) slope.** I checked these points: the tree filling bound
c b^(-d-4) I <= D*D <= C I; the chart error rho b^(d/2+2) =
b^(-d/2-3); the tail exp(-c beta rho^2/b^4) against the Gaussian mass
exp(-C b^d log beta); the lower-bound costs, where the dominant term is
(1/b) log beta = O(1/log(2+beta)); the Schur-complement pinning cost; and
G_b'(0) = g/d + O(1/b) by the curl rank and cube symmetry (exact small-cube
check above). The second derivative is bounded since 0 <= H <= I. The error
1/log(2+beta) = epsilon_K^4 and |u|/b are o(epsilon_K^2). The choice
C t^2 < t/4 and two exponential Markov tails give (3) with prefactor
2 x 2^(d-1) = 2^d. I found no gap. The sketch is still a hand argument by
one author, checked by one reader.

**(3) and (14a). PROVED (checker), given the pressure input above.** (14a)
holds for every nonempty subset of one orientation on the 12s-cube boundary,
for u of both signs (weights 1 - u in [3/4, 5/4]), on all four tori. The
four tori have fixed aspect ratios, and the shortest side is a fixed
multiple of L^K, so the constants are uniform. Each orientation has
N_2/C(d,2) faces on the cube boundary, so the discard rule and (14b) follow
by check 1790 C7. The centres g/d are 3/4, 1/4, 3/5.

**(4). PROVED (checker).** The one-link order step is correct:
I_(j+1)/I_j is the mean of x under exp(bx)(1-x^2)^(j-1/2), so it increases
in b. The normalized convolutions are simultaneously diagonal, so lowering
the coupling lowers them in operator order. Ordered positive transfers give
ordered traces of powers by min-max. z_(beta/4) <= 4^g z_beta follows from
1 - cos(theta/4) <= (1 - cos theta)/4 (half angle twice, valid on [0, pi])
and sin theta <= 4 sin(theta/4). The final average of |J| is
sum_alpha |S_alpha|/n_Lambda by linearity.

### (b) Exclusions (13), (13a), (13b). HOLDS.

These exclude two approximation schemes. They do not decide the
calibration. The note says this.

- **(13). PROVED (checker).** The s collinear links of one side share no
  plaquette. Conditioned on all other links and the cut, they are
  independent sphere tilts with |h| <= k_f beta_K. The divergence identity
  g m = b E(1 - z^2) on S^g is correct, and gives
  ||E U_e|| <= 1 - g/(g + 2b) <= exp[-1/(2(1 + k_f beta_K))]. The term count
  (2k_f)^n prod (4s + 4j) is correct: each differentiation picks one
  occurrence and adds 2k_f terms with at most five occurrences. At most 6n
  selected links are touched. The untouched ones occur once each, so
  conditional independence replaces them by their means. With n <= s/12,
  (C s^3)^n, c_d <= min(1/24, 1/(16 D_d)) and beta_K = O(log s), the bound
  holds with c' = 1/8. The consequence is that E P_J(t_s) tends to zero, so
  a calibrated square needs mean remainder at least 1/4 - o(1).
- **(13a). PROVED (checker) for the identity; the norm bound is PROVED at
  the level written.** I derived the identity again. Write
  e^(-t d*d) j = j - int d* e^(-u Delta_2) d j du in each box, use
  i_B d_B* = d* i_B and sum_e j_e = d* Sigma. The result differs from (13a)
  by a term of the form d_2* X, which pairs to zero with d_1 A. So the two
  kernels give the same read. The image argument (Dirichlet in face axes,
  Neumann in the other axes) and the pointwise bound
  C s (1+u)^(-(d+1)/2) (1 + s/sqrt(1+u))^(-N) give C s^(2-d) after time
  integration, and ||K_s||^2 <= C s^(4-d).
- **(13b). PROVED (checker).** For compact U(1), the character expansion
  with phases phi_p and the even-pairing cut sum give
  Z(phi) <= Z(0). The second derivative at zero gives
  beta^2 E X^2 <= beta sum K^2 E cos theta. This holds in the neutral
  mixture. For SU(2), gauge averaging at the base vertex kills the cross
  terms between distinct base points, and E a_p <= C/beta_K follows from
  (4) by Jensen. The mean loss of the probe is O(s^(4-d)/beta_K), which
  tends to zero.

### (c) Widened mark (6), bounds (7)-(12). HOLDS, with one scope remark.

**Coverage. PROVED (checker), against the Lean data.** The printed chimney
has H_bot = -1 and H_top = 1. Its eight vertical staples have
|f|^2 < 3.2429 < 325/100 < 225/64. In the Lean file `staple` is
strength x U minus the internal polarization, so it is the outer staple sum
of (5), in plaquette units, with the two internal side faces omitted. All
three inequalities in (5) are strict, so an open neighbourhood passes. The
U(1) chimney of Neon section 3.4 has f = 0 and the same H, so it passes. In
5D the six outer staples can realize the same vectors (row 1753 Corollary
W1). WELL has boundary staples of norm below 0.3203 < 5/8, so it passes
C_x.

Scope remark: (6) reads WELL only through C_x on the flowed mesh-r field.
It reads the chimney on the bare field (D_a) and on the flowed meshes in M
(D_u). It does not read a WELL copy on the bare field or on mesh r/2. The
note states coverage "at its measured resolution" in the ladder table, and
"in any of the inspected input fields" in the body, so this is a scope
statement, not an error. The RESULT phrase "covers both wells" should carry
that qualifier.

**(7) and (8). PROVED (checker).** On (5), the projection of each staple
sum on its direct link is the sum of the outer face traces, so the loss is
at least k - 15/8 per vertical. The 8k faces are distinct (brute force
above), so the total is at least B_d = 17 (4D) or 33 (5D). Markov with (4)
on |S| = 8k and a union bound over at most 2^d d! (8s+1)^d placements give
(7). With beta_K >= (4/11) log s eventually, (8) gives s^(-7/11) in 4D and
s^(-4) in 5D. The constant 4^(8gk) is 4^96 in 4D SU(2), 4^32 on the circle
and 4^144 in 5D. It does not depend on K. These are bounds at the bare
coupling on literal fine chimneys. The note correctly warns that they say
nothing about a chimney in a flowed mesh-r field.

**Bottom-only mark. PROVED (checker).** The unit u with a.u = -9/16 and
n.u >= -9/16 exists. The cap and normalizer bounds and the exponents
53/128 and 7/32 are correct.

**(9)-(11). PROVED (checker).** All constants agree with my exact
recomputation. The one-cell odds bounds use only F in [q_-, q_+]. The
transfer of row 1784 (23) uses b_0 + b_1 = E F <= 337/512. In (11) the
moved mass eta lies in [0, q_+ Pi_K] at each period, and the two changes of
each log have the same sign, so the bound 2 V lambda_i q_+ Pi_K is correct.

**(12). PROVED (checker).** On C_x the remainder is 3/8 (4D) or 17/8 (5D)
after the two time staples are removed. On a chimney with spatial bottom,
the bottom or the top face gives at least 3/2 for each sign. With temporal
bottom, exactly one time face is among the outer faces of each vertical
(brute force), and the remainder is 1/8 (4D) or 17/8 (5D) for each sign.
Translation and spatial-axis symmetry of the neutral law give the common
means mu_(u,t).

**Reach.** The flow boxes of all D_u stay within radius 5s, inside the
12s cube, so the common-kernel reduction and the discard rule from (3)
apply to the new read.

### (d) Comparison fields and threshold (14). (14) HOLDS; the comparison HOLDS AFTER CORRECTION (scope).

**(14). PROVED (checker).** b_0 + b_1 = (1 - Q mu_partial)/2 for every
widening, and s_0 = 1/4 is the smaller weight. So
A(2v) >= (V' Q/4) |mu_(partial,2v) - mu_(partial,4v)|.

**The comparison. PROVED (checker) as a non-implication.**
- The fields are legitimate fields. Flux quantization holds on all four
  grids (exact check). Each face has beta_K a_p = g/d +
  O(sqrt(beta_K)/s^2 + beta_K/s^4), so every patch lies in the retained
  band of (3) with probability one.
- The midpoint inversion argument of row 1784 (check 1790 C1) applies in
  each edge box. So every flowed mesh-u link equals its initial transport,
  and mesh-r plaquettes have angle Theta exactly. Parallel squares have
  equal holonomy, so no chimney passes on any inspected field.
- Field B: C_x = 0 and no chimney, so b_(1,B) = 0. Field E: the outer sums
  on the 12 square are exactly zero and W = I, so b_(1,E) >= a_* =
  q_-/C(d-1,2) after the permutation average. The value b_(1,E) is the same
  on all four tori.
- With the two-state transfer, x = 1/8 gives detection and A(2v) > h/8.
  x = 1/V gives detection, A(2v) <= A(v)/2 and A(2v) <= h/8. The plaquette
  interval holds in both cases. All numbers agree with my exact check.

Scope remark. The comparison laws are atomic mixtures of a few
deterministic fields, with prescribed (not Wilson) weights. They satisfy
(3), (7), the plaquette interval and the identities (9)-(12). They do not
satisfy other proved properties of the Wilson law, for example the
positive density of row 1784 (8), the bin bound row 1784 (17), and the
null ties used in the time-reflection partition. So the proved statement
is: (3), (7), the plaquette interval and the one-cell identities together
do not imply either verdict of the absolute upper test. It is not proved
that all known Wilson facts about energies and plaquettes leave (4)
undecided. The body says this correctly ("They reject a deduction from the
listed fine-energy, calibration and one-cell data"). The ladder phrase
"energy and plaquette data cannot decide them" is acceptable only with the
words "the listed".

### U(1), 3D circle and 5D statements. HOLDS.

- 4D U(1): g = 1, k_f = 6, centre 1/4, the circle chimney with f = 0
  passes (5), the bottom-only exponent is the same, and (13b) is proved in
  the U(1) law itself. PROVED (checker).
- 5D SU(2): k = 6, B_5 = 33, Pi_K = O(s^(-4)), k_f = 8, C_x remainder
  17/8, (13a) gains s^(-1). The permutation count 1/C(4,2) = 1/6 holds
  (4 of 24). PROVED (checker).
- 3D compact circle: k = 2, B_3 = 1, exponent 3/4. Pi_K is of order
  s^3 exp(-3 beta_K/4), and with beta_K <= (3/8) log s this grows. The claim
  that the collar cannot pay the placement count is correct. ARGUED in the
  note; arithmetic checked.
- "No group-selective gain for the thermal sign" is ARGUED. I agree: every
  estimate here holds verbatim for U(1), so none reads the group.

### RESULT of the checked note against its body. HOLDS AFTER CORRECTION.

- "The boundary chessboard step holds": HOLDS (item a).
- "the wider mark covers both wells": HOLDS with the qualifier "at the
  inspected resolutions" (WELL on flowed mesh r; the chimney on the bare
  field and on the meshes in M).
- "O(s^(-7/11)) in 4D and O(s^(-4)) in 5D at fixed physical size": HOLDS,
  with a K-independent constant of order V 4^(8gk).
- "calibration and both dyadic upper tests remain open": HOLDS.
- The closing paragraph says that no separate reader has checked the hand
  arguments. This check is that one reader. It is not an independent
  derivation of the pressure input.

RESULT: (a) HOLDS: the trace-Hoelder chessboard step (1)-(2) is applied to the actual neutral Wilson law (time seam treated first with the centre unitary R of norm one, electric cuts summed, flow boxes not involved), and (3) gives (14a) on the 12s-cube faces for both tilt signs, both periods and both sizes, given the bulk pressure comparison, which I checked at the level written with no gap found; (4) HOLDS; (b) HOLDS: (13), (13a), (13b) exclude the flow-time Taylor truncation and the linear Lie-algebra probe as calibrations, not the calibration itself; (c) HOLDS: the printed chimney (H_bot = -1, H_top = 1, vertical |f|^2 < 3.2429 < 225/64) and WELL (boundary |f| < 0.3203 < 5/8) pass (6), with the scope that WELL is read only on flowed mesh r; (7)-(12) and the s^(-7/11) (4D) and s^(-4) (5D) placement bounds HOLD; (d) HOLDS AFTER CORRECTION (scope): the comparison fields are legitimate fields with prescribed two-state weights, not Wilson laws, and they prove only that (3), (7), the plaquette interval and the one-cell identities cannot decide the absolute upper test (they violate other proved Wilson facts such as row 1784 (8) and (17)); (14) HOLDS; U(1), 3D-circle and 5D statements HOLD; the RESULT of row 1797 HOLDS AFTER CORRECTION: "covers both wells" needs the qualifier "at the inspected resolutions"; all 102 exact checks PASS.
