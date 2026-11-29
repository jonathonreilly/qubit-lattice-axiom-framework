# Check of gap-su2-cell-astra62.md (row 1790)

Checker: Claude Opus 5.5 (FINISH row 1790, gap-su2-cell-astra62-check-opus).
Target: library/gap-su2-cell-astra62.md (row 1784, gpt-6.2-astra max, author only).
Context read: library/ladders/SU2.md (rung S1); library/gap-purity-direction2-astra62.md
section "The first lemma for attack 1"; library/gap-purity-directions-check-opus.md Part A;
library/gap-purity-crux-card.md.

Labels: PROVED, CITED, ARGUED, GUESSED, UNVERIFIED.
Verdicts: HOLDS, HOLDS AFTER CORRECTION, FAILS.

## Plan

1. Read the crux card, the SU2 ladder, lemma (4) of row 1779 and check 1785 Part A.
2. Read the target note in full, line by line.
3. Rule on each labelled claim: (8), (18), (14a)-(14b) with the discard rule,
   the period-difference no-go, the colour-variation remark, partial S4 bound (23).
4. Check constants order, the U(1) twin test, and RESULT against body.
5. Exact computation as a guide where it helps (scripts outside the clone).
6. Write the RESULT line.

## Steps

- Step 1 (done). Pulled branch head 736b6ad62. Read the crux card in full, the SU2 ladder,
  row 1779 sections "Ranked attacks" to the end (lemma (4), (5), (6), (7), twins), and
  check 1785 Part A (A1-A7 all HOLD).
- Step 2 (done). Read the target note (290 lines) in full. Next: check the cited sources
  for (11), (17) and the release calibration, then the exact arithmetic.
- Step 3 (done). Sources read: row 1155 (9) at L130 and the tilted estimate at L420 of
  `gap-solve7-astra62.md`; check 1156 L170-180 (both HOLD there); the statement of
  `su2_fixed_observable_cutoffs_at_fixed_offset` in `lean/gapchain/GapChain/PurIo.lean`
  L389-L404 (beta_K / (K log L) -> 11/(3 pi^2) on a subsequence of every infinite set);
  `prior/sa-ym4-lean-trajectory-opus.md` items 1.3 and "What is fixed exactly" (bumps at
  distance 3). I did not open the release files themselves.
- Step 4 (done). Exact arithmetic (python3 -I, fractions; script
  /private/tmp/claude-501/check1790/arith.py, outside the clone). Results below.
- Step 5 (done). Rulings below.

## Exact checks (guide; the hand arguments are the proof)

- Colour example: all four half-traces are 1/2; CD = -1/2 +- (sqrt3/2) k; c-bar = -1/8;
  X = +-3 sqrt3/8; c(ABCD) = c-bar - X exactly, for both signs. Computed in Q(sqrt3).
- 1 - 337/1024 = 687/1024; Q = 81/256; M_g = 337/256.
- Factor in (10): 1/8 (4D), 17/40 (5D); negative (-11/8) in 3D, as the note says.
- Greedy counts in (17): k_f(1 + 3k_f) = 114 (4D), 200 (5D).
- (22): V = 2^39 at v = 8, 256V = 2^47. Discard costs: 3/4 and 4/3 of V M_g D_*.
- (23): 337/687 < 1/2; remainder allowance 350/687 of h/8.
- (15): boundary cell counts N_0, N_1, N_2 agree with brute-force enumeration for d = 4, 5
  and n = 2, 3; 3(N_1 - N_0) - N_2 equals 24 n^3 (4D) and 30 n^4 + 40 n^2 - 6 (5D) for
  n = 1..7 (both sides are polynomials of degree at most 5, so the identity holds).
- Total-variation bound behind (16) (floats, guide only): the maximum of
  (1-a)(b'-1)/(b'-a) under b'/a = e^D sits at a = e^(-D/2) and equals tanh(D/4).
- (8) at q = 4, g = 3, k_f = 6: omega_K = e^(-48 beta_K) (2 s)^(-12) e^(-45 s^2).

## Rulings, claim by claim

**C1. Support bound (8). HOLDS. PROVED (checker).** The conditional density of the q
pivots is at least e^(-2 beta k_f q): at most k_f q plaquettes meet them, each loss lies
in [0, 2], and the normalizer is at most one. F_0 is a product of left and right
translations, so it is an orientation-preserving isometry of degree one. Degree is a
homotopy invariant. So the signed integral of F_t^*(a dH) equals the integral of a dH.
With a >= 0, the signed Jacobian is at most |det DF_t| <= ||DF_t||^(gq). This gives the
lower bound on the integral of a(F_t) dH in the correct direction. The Lipschitz constant
5 k_f of the flow field in the sup-chord metric is correct (3 k_f from the staples,
2 k_f from the change of tangent projection, staple sum norm at most k_f). Gronwall and
the path triangle inequality over s links give ||DF_t|| <= sqrt(q) s e^(5 k_f t). The
bracket [omega_K, 2 - omega_K] for the mean loss follows from law >= omega Haar and the
Haar mean loss one.

The reflection construction HOLDS. In the linear potential A_mu depends only on the
transverse coordinates. Point inversion about the path midpoint maps the oriented field
to itself and the path to its reverse. The flow commutes with this symmetry. So the
flowed path product P obeys P = P^(-1), hence P = +-1, and P = 1 by continuity (A_mu = 0
on the path at time zero). The zero-staple example (cos Theta = -1/[2(d-2)]) and the flat
example are correct. Open sets of transports then carry mass at least omega_K times their
Haar mass, by (8) with q the number of mesh edges of the cell.

**C1'. "(8) loses its lower margin at late cutoffs". HOLDS. PROVED (checker).** The reason
is explicit in (8). The Boltzmann factor e^(-48 beta_K) tends to zero. The Jacobian
factor e^(-45 s^2) (4D SU(2), q = 4) has s = r L^K, so it is double-exponentially small
in K. The Gronwall growth over flow time s^2/8 in fine units dominates. A Haar lower
bound of this kind cannot survive a flow whose time grows with s^2. The colour corollary
(both signs of J_1 X with conditional mean at least c_* omega_K) therefore also has a
vanishing margin. The note states this.

**C2. Necessary condition (9) and spatial bound (10). HOLD. PROVED (checker).** (9): the
absolute log ratio is at most -log(1 - max_t b_1/2), and b_1 <= (1+Q) Pr(C_x = 1)/2.
(10): on the marked event |sum_outer c(U_p)| = |<U_e, S_e>| <= k/8. The two time staples
give at most 4. Nonnegativity of 1 +- c and equal spatial means give the factor.

**C3. Input (11). HOLDS as CITED, with the twin extension checked.** Row 1155 (9) and
its tilted twin estimate (L420) give the method; check 1156 upheld both. The constant
c_d = 1/(4d) is the halving value 1/2, divided by d (Hoelder over directions) and by 2
(mixed marks in the twisted case). The one-link cost 2^g is correct: 1 - cos(theta/2) <=
(1 - cos theta)/2 on [0, pi] (equivalent to cos^2(theta/4) >= 1/2), and
sin^(g-1)(theta) d theta <= 2^g sin^(g-1)(theta/2) d(theta/2). Together these give
z_(b/2) <= 2^g z_b for g = 1, 3.

**C4. Bin bounds (12), (13) and the Lipschitz rejection (14). HOLD. PROVED (checker).**
(12) and (13) are exponential Markov on (11). Delta has total mass zero, so
|Delta(B_0)| = |Delta(B_0^c)|. (14) follows from |f(T) - f(1)| <= L_K mean(a_p) and Jensen
on (11) with S = F, at two periods. The threshold 2|delta_1| >= (687/512) 2^(-j) h / V
is correct (b_1 <= 337/512, so 1 - b_1/2 >= 687/1024).

**C5. Time-reflection partition. HOLDS. PROVED (checker).** Reflection about the time slice
of the cell centre maps the 12s cube, the flow boxes, the outer staple set and the
spatial square to themselves. For Z_2 cuts the inverse cut is the same cut, and the seam
can be moved by a centre gauge change. Each group has mass 1/2 at each period and
carries exactly delta_i. This is a statement about one chosen partition only.

**C6. Calibration (14a). FAILS as PROVED. The statement is ARGUED, not proved.** The
claim is for N boundary faces S of one orientation on the fine cube of side 12s. The
written proof ("twin pressure bound") is a bulk argument. It tiles the whole torus by
free cubes of side b, and all its errors are per site of the torus. The omitted volume
fraction is O(b/n_min), with n_min the torus side. A tilt on S alone is a
codimension-one defect. The free-cube decoupling of a slab around S costs about
N log(beta) in the log moment, which is far above the gain N epsilon_K^2 =
N [log(2+beta)]^(-1/2). The cut sum has the same problem. For a localized tilt the
transfer is not homogeneous, so "Z_c(u) <= Z_0(u)" needs a Hoelder step. The missing step
is a chessboard estimate. Hoelder in each of the d directions, first in time to remove
the twist as in row 1155 L420, would reduce E exp(u beta sum_S a_p) to the bulk
one-orientation pressure at rate N, with the factor 2^(d-1) for the cuts. The note does
not write this step. I did not verify it (UNVERIFIED). The bulk sketch itself is
consistent in its exponents, and I checked these points: b = ceil(log^2(2+beta)), chart
rho = b^(-d-5), relative action error b^(-d/2-3), tail exp(-c beta b^(-2d-14)) against
exp(-C b^d log beta), per-site error O(1/log beta) = o(epsilon_K^2), and the Gaussian
slope g/d by the curl-rank count. That sketch is ARGUED, not line-by-line PROVED. Its
constants c, c' depend only on d and g. They are fixed before K, and the threshold
cutoff is existential.

**C7. Four-box calibration (14b) and the discard rule. HOLD AFTER CORRECTION: conditional
on (14a).** Given (14a): each orientation mean tends to g/d in probability. Jensen on
(11) gives E e^(c_d Y_F) <= 2^(g + (d-1)/|F|), which gives uniform integrability. So
E[(d/2g) Y_F] -> 1/2 on all four laws. The normalization d/(2g) makes the limit 1/2 by
construction, and the limit does not depend on r. So the interval [1/4, 3/4] for this
quantity calibrates no physical length, as the note admits. The discard rule is
controlled given (14a). Each period puts mass at most D_* =
C(d,2) 2^d exp[-c |F| epsilon_K^2 / C(d,2)] on the discarded set. This is an absolute
bound for each true law, so the signed integral and every within-group error are both at
most M_g D_* or 2 M_g D_*. With |F| = 24 n_b^3 (4D), n_b = 12s, and epsilon_K^2 =
[log(2+beta_K)]^(-1/2), V D_* -> 0 at fixed v, r. The costs 3 V M_g D_* / 4 in A_min and
4 V M_g D_* / 3 in A_max are correct. Without (14a), only (13) is available. (13) cannot
discard near-typical boundaries: at mean (g/d + epsilon)/beta it gives
2^g e^(-c_d(g/d+epsilon)) > 1 per face.

**C8. "The period difference cannot give detection through regular functions of patch
averages". PROVED in part; the rest is conditional. It is a no-go for one proof method,
not for (4).** Exact scope:
- (a) PROVED (from (11) and (14)): f_K is any function of the full trace vector,
  Lipschitz in the averaged distance d_F with L_K = o(beta_K). Then the signed integral
  tends to zero, so no such f_K approximates g_1 with vanishing two-period L^1 error on a
  detecting sequence. A function of one face's trace with unit slope has L_K = |F|, which
  is much larger than beta_K. So (a) covers only functions of averages over a positive
  fraction of F. Functions of scaled means (slope of order beta_K) are outside (a).
- (b) Conditional on (14a), applied to each patch: uniformly bounded families with a
  common modulus of continuity in the scaled orientation means Y. These are P_K patch
  means with P_K exp(-c N_min epsilon_K^2) -> 0. They also have signed integral -> 0.
- Outside the scope: dependence on single faces, on positions of atypical faces, on
  correlations at the fine scale, and on fibre (colour) data. Also outside: approximants
  whose error does not vanish, and the conditional expectation of g_1 given the averages,
  because that expectation differs between the two laws. The note lists these survivors
  correctly. So the claim is a correct rejection of one first calculation. It does not
  show that (4) fails.

**C9. Colour-variation remark. HOLDS. PROVED pieces checked.** For U(1) the exact face
cosines fix the boundary field a.s. up to gauge and conjugation. I checked this: a sign
flip on a proper subset of a 3-cube forces a nonconstant character to equal one, which is
a null event. Face adjacency propagates one sign. S^3 is simply connected. For SU(2) the
generic fibre dimension (15) is exact (see the counts above). The rectangle example is
correct: all face traces are independent of J, and the long loop has c = +-1. The note
says correctly that the count gives no lower bound on the variation of this g_i. Twin
test: this difference between the groups comes from the trace map, which is an operation.
It does not come from the law. Under crux card section 3 it does not count as reading the
group.

**C10. (16), the flat-representative bound, (17) and the saturation. HOLD. PROVED
(checker).** For (16), the outside-factor oscillation 4 beta_K b and the total-variation
bound tanh(D/4) are correct (two-point extremal; see above). For (17), each retained
pivot has a conditional density e^(h.U) with |h| <= k_f beta_K. The cited angle density
bound C sqrt(1+|h|) (row 1155 L302) gives probability at most C w <= 1/2 per retained
pivot. The greedy count is correct. Saturation: if beta_K Lambda_B <= A, then every
middle-half face angle is at most 4A/beta_K, inside one bin of width w/sqrt(1+k_f beta_K)
at large K. The circle finite-resolution bound I checked at sketch level only. The sum of
the exception and nonexceptional errors is O(1/(1+s)).

**C11. Dissipation bound (18) and its reach. HOLDS. PROVED (checker).** The unflowed
square: |1-U|^2 <= s^2 sum_f |1-U_f|^2 by the lasso product and Cauchy-Schwarz, which
gives C s^4/beta. The flow: the integral of sum |dU/dt|^2 is at most S. Cauchy-Schwarz
over s links and time s^2/8 gives the squared change (s^3/8) S per side. With E S <=
C s^d/beta and (a+...+e)^2 <= 5(...), this gives (18). Reach: by (9)-(10), detection
fails for every j when s = o(beta_K^(1/(d+3))). This means fine mesh sides o(K^(1/7)),
so r_K -> 0 faster than K^(1/7) L^(-K), and the whole cube shrinks with it. At fixed r
the bound exceeds two. So (18) does not reach the fixed physical sizes of (4). The note
says this.

**C12. (19)-(21). HOLD (light check).** Connected cumulant clusters lie within k fine
steps of the cube, so they do not wrap the period when n_b + 2k + 2 < T. The cut-weight
average preserves the common coefficients because the weights sum to one. In (21) the
relative Taylor remainder and the mixture argument are correct, and so is the Chebyshev
term. Per endpoint the angle set has length at most 4 arcsin(sqrt eta), which is at most
pi sqrt(2 eta) for eta <= 1/2 (guide values above). The degree needed is of order
beta_K N_P with N_P ~ L^(dK), as the note says.

**C13. Two upper tests (22). HOLDS (arithmetic). Wilson verdict open, as stated.**

**C14. Partial S4 bound (23). HOLDS. PROVED (checker).** J_0 J_1 = 0 gives the exact
two-label coefficient k(x,y). x + y <= (b_0 + b_1)/2 <= 337/1024 holds on the segment,
because the constraint is linear. Then y/(1-x-y) <= 337/687, the coordinates are
monotone, and the integrals are the two absolute log differences of (3) at the larger
box. So |R_same| <= (337/687) A(2v). Given A(2v) <= h/8, this is (337/687) h/8 < h/16,
leaving (350/687) h/8 for the coefficients on two or more sites. Twin test: the step
holds verbatim for U(1), so it reads no group structure. The note does not claim that it
does.

## Cross-cutting tests

- **Constants before the cutoffs.** HOLDS. r (= 3 in the release convention, CITED via the
  prior reading; release text UNVERIFIED by me), v, j, w, c_d, C_d, c, c' and the bin and
  threshold rules are fixed before K. omega_K, epsilon_K and D_* are fixed functions of K.
  The cutoff from which (14a) holds is existential, and (14a) itself is not proved (C6).
- **Twin test (crux card section 3).** No step is called group-reading. Every estimate
  (8), (9)-(14), (16)-(23) holds verbatim for the 4D U(1) twin, with g = 1. The two places
  where the groups differ are the colour term X, which is identically zero for U(1)
  (an operation), and the trace fibres (C9, an operation). The centres g/d in (14a) differ
  only by the dimension of G (equipartition). So the note gives no input toward gate item 2.
  It does not claim any.
- **RESULT against body.** The first and last sentences HOLD. The sentence "the scaled
  fine boundary energy admits a four-box calibration" claims more than the body proves: it
  rests on (14a) (C6). The no-go sentence is PROVED only in scope (a) of C8. The patch
  version rests on (14a). The headings "PROVED for a different Wilson observable" and
  "PROVED twin pressure bound" should read ARGUED until the chessboard step is written and
  checked.

RESULT: (8) HOLDS, and the loss of its lower margin HOLDS (omega_K = e^(-48 beta_K)(2s)^(-12)e^(-45 s^2) -> 0, mainly by the Gronwall factor over flow time s^2/8); (9), (10), (11) as cited, (12)-(14), the time-reflection partition, (15), (16), (17) HOLD; (18) HOLDS, and it reaches only meshes with s = o(beta_K^(1/(d+3))), not fixed r; (14a) FAILS as PROVED (the written proof is a bulk torus pressure bound; the transfer to N faces on the 12s-cube boundary needs a chessboard step that is not written and is UNVERIFIED, so the label is ARGUED); (14b) and the discard rule HOLD AFTER CORRECTION, conditional on (14a), and given (14a) the discarded mass is absolutely controlled (V M_g D_* -> 0), while the [1/4,3/4] interval is a normalization that calibrates no length; the no-go for detection HOLDS AFTER CORRECTION: PROVED for d_F-Lipschitz trace functions with L_K = o(beta_K) and vanishing error, conditional on (14a) for regular functions of scaled patch means, and a no-go for that proof method only, not for (4); the colour-variation remark HOLDS, and it reads the trace operation, not the law; (19)-(22) HOLD; the partial S4 bound (23) HOLDS (same-site part below h/16 given A(2v) <= h/8); constants are fixed before K: HOLDS; no step passes the U(1) twin test as group-reading, and none is claimed; the RESULT of row 1784 HOLDS AFTER CORRECTION: its calibration sentence and the patch-average part of its no-go must be stated as conditional on (14a).
