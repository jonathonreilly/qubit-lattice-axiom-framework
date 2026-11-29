# Check of the two purity direction reviews (FINISH row 1785)

Checker: Claude Opus 5.5 (row 1785, gap-purity-directions-check-opus).
Sources: library/gap-purity-direction2-astra62.md (row 1779, gpt-6.2-astra max),
library/gap-purity-direction-neon.md (row 1781, Gemini 4 Neon),
library/gap-purity-crux-card.md, FINISH.md, and the checks on file.
Clone revision at start: a47141ec2 (branch claude/ym4d-hard-route).

## Plan

1. Read the crux card and both direction files in full.
2. Part A: check each PROVED item of row 1779. Recheck rational constants with
   exact code (scripts outside the clone).
3. Part B: check H1 and HOL-E of row 1781, the C^2 counterexamples of row 1766
   and check 1769, the inequality (11/(12 pi^2)) log 4 > 1/8, and the (X3)
   claim about row 1751 and check 1752.
4. Part C: for each listed large-N obstruction, find the check line and quote
   it. Check how each first lemma handles the second well of row 1753 / 1763.
5. Write the verdict line.

## Log

Step 1 (done). I read the crux card, row 1779 (147 lines) and row 1781 (252 lines) in full.
I read the RESULT texts of FINISH rows 1691, 1740, 1746, 1751-1753, 1757, 1763-1766,
1768, 1769, 1771, 1774, 1776, 1780 and 1782. I read the relevant parts of the check files
1752, 1757, 1759, 1769, 1771, 1776, 1780, 1782, of row 1766 (lines 39-70, 180-250,
272-350), of row 1753 (sections 2, 6) and of lean/well/WellCert.lean (lines 960-995).
Both direction pins (af2dbf212, 5a9719692) are at 2026-11-29T00:50Z. Checks 1780
(01:05Z) and 1782 (01:10Z, of row 1768) came after both pins.

Step 2 (done). Exact script `check.py` in a new scratch directory outside the clone
(/private/tmp/claude-501/row1785-check/), run with `python3 -I`, `fractions` only (sympy is
not installed on this machine). 31 exact checks passed; log `run.log` there. Float lines in
the script are guides only and enter no ruling.

## Part A. Row 1779 (Astra), the PROVED items

**A1. Noise removal (2). HOLDS. PROVED (checker).** A conjugation-invariant law on SU(2)
has a mean E[H] that commutes with every group element. So E[H] = lambda I, and the real
part gives lambda = E c(H) = 3/4. E[H^-1] = E[H*] = (3/4) I too. The real part of the
product W1 H1 W2 H2 (W3 H3)^-1 (W4 H4)^-1 is linear in each of the four noise slots. The
script checks this multilinearity exactly at 20 random rational quaternion points. The four
edges are distinct, so the noises are independent of each other and of U. J_i is a
function of U only. Successive integration gives E[c(V)|U] = (3/4)^4 c(W). This is (2).
The same lines hold on the circle, with E e^(i phi) = E cos phi = 3/4.

**A2. Existence and uniqueness of a_G. HOLDS. PROVED (checker).** f(a) = E_a c is smooth,
f(0) = 0 (Haar mean of c), f'(a) = Var_a c > 0, and f(a) -> 1 as a -> infinity. So f is a
strictly increasing bijection of [0, infinity) onto [0, 1), and f(a) < 0 for a < 0. The
value 3/4 is taken once. Guide only (floats, f = I_2/I_1): a_G is about 5.672.

**A3. Inclusion-exclusion (5). HOLDS. PROVED (checker).** The coefficients are the Moebius
inverse of f on the subset lattice; f(empty) = 0; the singleton coefficient is
f({a}) = log(1 - s_a b_a). The script checks f(S) = sum over T in S of g(T) exactly for a
random set function on 5 labels. The new mass is Z_0(t) E_t[prod(1 - s B)], because each
expectation divides the cut-summed integral by the cut-summed mass. So
D_W = D_ref - 2 f_u + f_2u. There are (2m)^3 (2v) cells of each class on the larger box at
period u (one 12 square per mesh-2r site). The singleton part of f_2u - 2 f_u is then
exactly H_0(2v) + H_1(2v) in the convention of (3) (space and time doubled). The script
also checks the geometry: 2m mesh-2r units = n and 2v units = u = n/512. All factors
1 - s_i B_i are at least 1/2, so the logarithms exist.

**A4. One-cell bounds. HOLDS. PROVED (checker, exact).** E[P|U] = (1 - (81/256) c(W))/2
lies in [175/512, 337/512]. J_0 J_1 = 0, so the one-cell factor is 1 - s_i J_i P. On
C_x = 1 the conditional weight is at most 1 - (1/2)(175/512) = 1698/2048. On C_x = 0 it
is at least 1 - (1/4)(337/512) = 1711/2048. The odds of C_x = 1 change by the ratio of
the two class averages of the weight, so by at most 1698/1711 < 1. Circle: same numbers.

**A5. Calibration 1/4 <= a_p <= 6. HOLDS. PROVED (checker).** Lower bound: f(a) <= a, since
f(0) = 0 and f' = Var <= E c^2 <= 1. With f(a_p) >= 1/4 this gives a_p >= 1/4. Upper
bound: under Haar the density of x = c(H) is proportional to sqrt(1 - x^2). Put
y = a(1 - x). Then the tilted density of y on [0, 2a] is proportional to
y^(1/2) e^(-y) sqrt(2 - y/a). This is the Gamma(3/2, 1) density times a decreasing weight.
By the association inequality (two independent draws), a decreasing weight does not raise
the mean. So a(1 - f(a)) <= 3/2. With f(a_p) <= 3/4 this gives a_p/4 <= 3/2. Guide
(floats): 6(1 - f(6)) is about 1.42 < 3/2.

**A6. Bounds (6). HOLDS. PROVED (checker, exact constants).** H_i = -2V times the integral of
s_i/(1 - s_i b) between b_i(m,v) and b_i(m,2v). For b in [0,1] the integrand lies in
[s_i, s_i/(1 - s_i)], with s/(1 - s) = 1/3 and 1. This gives (6). The two "suffice" and two
"reject" tests follow from (6) in one line each. The later error claim 16 V eps/3 also
holds: 2V (s/(1 - s)) (2 eps) summed over i gives 4V eps (1/3 + 1).

**A7. Boundary reduction to the radius-6s box. HOLDS. PROVED (checker).** The square is
[0,2s]^2 in the 12 plane. The outer staples reach one mesh-r step (s bare links) out. Each
flow box adds s more. So the cell function depends on fine links within sup distance 3s
(directions 1, 2) and 2s (other directions) of the centre (s,s,0,0). The radius-6s box
contains this. At v >= 8 the short period is 2vs >= 16s bare links, which leaves room for
the box, its boundary layer and a seam slice. With the seam outside, each twisted law has
the same local Wilson specification in the box. The cut mixture of conditional means is
then the same g_{i,K}(xi). Only the boundary marginal changes, which gives
2 delta_i = integral of g d(pi_{m,v} - pi_{m,2v}). The grouping error bound is correct.

Side checks (not asked). The quaternion identity behind (7) holds exactly at 50 random
rational points, and the hand derivation is correct. The WELL staple cap is CITED from
`lean/well/WellCert.lean` theorem `staple_cap`: squared norm < (33/100)^2 on the eight
boundary links, inside k_d/8 = 5/8 for d = 4. I read the statement; I did not rerun Lean.

Factual claims of row 1779 about the record. Row 1691 REPRODUCED the consumer: HOLDS
(FINISH row 1691). [15/256, 1/16] for the U(1) dyadic bare decrement: HOLDS (row 1766 (10),
check 1769 item 4). "Row 1771 leaves 0 < a < 67/50 and the hard kernel undecided": HOLDS.
"Check 1780 and row 1768 have no result at this pin": HOLDS at pin af2dbf212 (00:50:55Z);
both have results now (01:05Z, 01:10Z). WELL Lean axioms: HOLDS (row 1763). The LOOPEQ and
CONT numbers (69/250, 23/250, 193/2000): UNVERIFIED here (not in this brief).

Part A verdict: all seven items HOLD.

## Part B. Row 1781 (Neon)

**B1. Proposition H1. HOLDS AFTER CORRECTION.** The algebra is right (checked exactly with
quaternions, J1 J2 = -J3): X^2 + Y^2 - 2XY = -4 eps^2 I + 4 eps J3, and the second
derivative along the product geodesic is 4 beta eps^2 cos(theta/2) - 4 beta eps sin(theta/2).
The minimum over eps is -beta sin^2(theta/2)/cos(theta/2), at eps = tan(theta/2)/2. The
final step sin^2(phi)/cos(phi) >= phi^2 (phi = theta/2, |phi| < pi/2) is not proved in the
row. A short proof (checker): h(phi) = sin(phi) tan(phi) - phi^2 has h(0) = 0 and
h' = sin + sin/cos^2 - 2 phi >= 2 tan - 2 phi >= 0 (AM-GM). So the bound -beta theta^2/4
HOLDS. Corrections: (a) the bound is a second derivative along a vector of squared length
2(1 + eps^2), not an eigenvalue; the Rayleigh quotient is about -beta theta^2/8 at small
theta. (b) "cancels Ric_SU(2)" and "Bakry-Emery convexity fails even inside the small-field
region" are not proved. In this metric SU(2) is the unit 3-sphere, Ric = 2 per factor. One
plaquette term gives about -beta theta^2/8, which beats 2 only for beta theta^2 > 16; a
link lies in six plaquettes, and no sum over them is done. These two sentences are ARGUED.
Twin (checker): for U(1), V = -beta cos(x - y - theta/2) has second derivative
beta cos(theta/2)(X - Y)^2 >= 0 for |theta| < pi. So the sign does read the commutator.

**B2. Proposition HOL-E, item (1). HOLDS. PROVED (checker).** Invariance under left and
right SU(2) multiplication is correct. ||U_p|| < e^sigma and ||U_p^-1|| < e^sigma give
eigenvalues e^(+-i(x+iy)) with |y| < sigma. The modulus identities
|s| = cosh y - cos x and |s - 2| = cosh y + cos x hold (exact check). The converse uses
diag(e^(iw/4), e^(-iw/4)) = e^H V with ||H|| = |y|/4, and T is closed under inverses. So
s_p(T^4) = E_sigma. D(0, delta_sigma) is inside E_sigma, and Re(1 - s) > 2 - cosh 1 > 1/4
(cosh 1 < 7/4 from 2 < e < 3). This is a statement about one plaquette's four links.

**B3. HOL-E (2), the Cauchy bound. HOLDS. PROVED (checker).** |gamma| <= rho_plaq/delta^2
with delta = 2 sinh^2(sigma/2), and rho_plaq = rho_log/(4y) gives
rho_log/(16 y sinh^4(sigma/2)). The pole condition |-1/m^2| < delta iff
m > 1/(sqrt2 sinh(sigma/2)) is correct. This is row 1766 line 338 with the radius taken
from the tube (check 1769 item 6 already holds that bound).

**B4. Does HOL-E exclude the C^2 counterexamples of row 1766? HOLDS AFTER CORRECTION.**
Yes for the printed single-plaquette families. Family (1), r_m, has its pole at -1/m^2;
family (17), f_M - s = eta M s^3/(1 + M s), and the absolute-tube family have their poles
at -1/M. For large m or M the poles lie in D(0, delta_sigma), on the regular side
(Re(1 - s) > 1/4), so these shapes leave the class. For the remaining small m or M the
Cauchy bound caps the ordered shift (5|gamma|/8 for SU(2), check 1769 item 6), so the
"unbounded in both directions" mechanism is gone. Corrections: (a) HOL-E bounds functions
of one plaquette variable s_p only. The class (6.4) has general polymers R_X on link sets.
Row 1766 line 338 and check 1769 item 6 say that cubic vertices and couplings between
plaquettes need their own bounds; HOL-E does not give them. (b) A bounded shift is not a
sign: a signed coefficient still needs rho_log/(16 y sinh^4(sigma/2)) small against the
Wilson coefficient, and at sigma <= 1 the constant 1/(16 sinh^4(1/2)) is about 8.7.
(c) Check 1769 item 7 limits the row 1766 obstruction to the route "ordered coefficient plus
uniform remainder"; Neon's ladder table line "Proved impossible on a real C^2 band" omits
that limit. (d) The O(1/y) rate is for the ordered (local Gaussian) coefficient only.

**B5. HOL-E (3), (11/(12 pi^2)) log 4 > 1/8. The inequality HOLDS; its U(1) comparison
HOLDS AFTER CORRECTION.** Exact check: 2(1/3 + 1/81 + 1/1215) = 842/1215 < log 2,
pi < 22/7, 44 * 842/1215 > 3 (22/7)^2, and 37048*49 = 1815352 > 1764180 = 1452*1215. So
22 log 4 > 3 pi^2, which is the claim (value about 0.1288). Corrections to the comparison:
(a) Row 1766 (12) and its U(1) twin value -(1 - L^-4)/16 are proved for the account's QC3
hard fibre at **odd** L > 1 (row 1766 line 239), for the local Gaussian coefficient. Bound
(10), [15/256, 1/16], is the dyadic L = 2 straight block with a pin. Neither covers
L_c = 4 with Neon's soft straight kernel. "Valid for every L_c >= 2" FAILS as a citation.
(b) On the hard fibre -(1 - L^-4)/16 is a value, not a ceiling. (c) The SU(2) side is the
universal one-loop log term. The sign of the bare SU(2) straight-block coefficient is open
(row 1766 RESULT; row 1754's value GUESSED), and its finite part at L_c = 4 is not on file.
So "clearance above U(1)" is ARGUED. The arithmetic 255/4096 < 1/16 < 3/32 is right.

**B6. (X3) preserves X(u) identically. HOLDS AFTER CORRECTION.** Check 1752 line 14 rules:
"Exact transport HOLDS · PROVED for the partition-function definition of X". Its lines 16-20
add: lambda_0 must be read on the coarse side as the limit of the coarse free energy; the
same prescription must be used at every period; "Iteration requires divisibility at each
step"; and (P1) "supplies no one-step coarse transfer". Neon's kernel at L_c = 4 has unit
mass (z(s) = 2 I_1(s)/s is the normalized-Haar integral), so one step is exact. New point
(PROVED, checker, given that the admissible L is odd; CITED from Stage0.lean lines 350-352,
where the hypothesis is named `hodd`; the release definition itself was not read): on the
release cubes n = l L^K, the 2-adic valuation of n is v2(l), and that of u = n/512 is
v2(l) - 9. So k exact L_c = 4 steps on the period u need v2(l) >= 2k + 9. Neon counts its
Group W and Group O steps from the K-independent floor y_F, so k is fixed, and l can be
chosen before K with this valuation. This is then a constraint, not a failure. The size of
k depends on y_F, y_a and the proved decrement (check 1752 rejects a step count from the
floor alone), and l must be at least 2^(2k+9). Any L_c = 4 step whose count grows with K
cannot be exact on these cubes. Neon does not state this constraint.

Factual claims of row 1781 about the record.
- "Absent from worktree: gap-largen-fgtyp-neon.md, gap-largen-ps8w-neon.md": FAILS. Both
  files exist at its pin 5a9719692 (`git cat-file -e`).
- Row 1753 section 6 for U(1) wells "even at zero frustration H_V = +1": FAILS as a
  citation; section 6 proves two wells at flux pi only. The statement itself is true at
  equal weights a = b (checker: the winding-one state with eight steps pi/4 is a strict,
  non-global local maximum in its winding sector). For a != b it is UNVERIFIED.
- "Theorem WELL, Lean-checked row 1763, whose depth scales linearly with beta": HOLDS AFTER
  CORRECTION. Row 1763: "Open-set persistence and depth scaling are outside the
  certificate (hand proof of check 1757)."
- Row 1774 N2 "a >= 32 typical": superseded. Check 1780 (after the pin): "no typical-V
  refutation in the contractible class for any a".
- "Wilson SU(2) has no bulk transition to remove": numerical evidence only (row 1740 RESULT:
  "they stay numerical evidence, not proof"). Should be CITED as numerics.
- The C^2 obstruction and the U(1) value [15/256, 1/16]: HOLD with the B4(c) limit.
- Terminal arithmetic 512^3 35^4 e^-35 < 1/7 < h/2: HOLDS (exact, with e between
  2.718281828 and 2.718281829).

Part B verdict: H1 HOLDS AFTER CORRECTION; HOL-E (1), (2) HOLD; the exclusion of the
row 1766 families HOLDS AFTER CORRECTION; the inequality of (3) HOLDS and its U(1)
comparison HOLDS AFTER CORRECTION; the (X3) statement HOLDS AFTER CORRECTION.

## Part C. Large-N obstructions at SU(2), and the second well

Rulings per the checks on file. Quotes are from the check files at the clone head a47141ec2.

| Rows | Obstruction | Void or absent at SU(2)? | Check line |
|---|---|---|---|
| 1740 | first-order bulk transition for N >= 6 | ABSENT ONLY AS NUMERICS. No check row; the lead's RESULT and the Luna file are the record. | prior/gap-largen-lc-lit-luna.md line 47: "a rapid crossover at SU(2–3)"; line 47 also: "This is not a rigorous proof of the transition or of its order at infinite N." FINISH 1740: "they stay numerical evidence, not proof." |
| 1764/1771 | Z_N centre-winding Poincare collapse | VOID. | Check 1771 line 97: "So the obstruction is void for U(1), U(N) and SU(2) for the right reason." The theorems "need N >= 2 pi/eps >= 26". |
| 1746/1753 | RING-N multi-well rings (even N >= 2n, n >= 3) | VOID for the unstapled ring: SU(2) has one well (Theorem RING). | Check 1759 line 66: "Write D=pi/n, n>=3" (so N >= 6); FINISH 1746: "Group order of wells: U(1) two, SU(2) one, large N many." Check 1757 RESULT: "RING and the U(1) barrier HOLD." |
| 1753 (with 1757, 1763) | second well at tuned staples | NOT VOID. It is an SU(2) result, and Lemma EMB lifts it to every even N. | Check 1757 line 239: "A hand proof at different tuned staples establishes a persistent strict nonglobal maximum. Its linearly scaled escape depth rules out a positive beta-uniform gap for this frozen planar block in 3D, 4D and 5D." Check 1759 line 224: "Different tuned staples give a hand proof at every even rank." |
| 1765/1776 | non-unique planar solutions of (P)+(C) | ABSENT at finite N: the obstruction is to planar equations, and it is proved in 2D only. | Check 1776 line 50: "At finite N the Schwinger-Dyson equations are the infinitesimal DLR condition and they fix the Gibbs state." RESULT: "It refutes the 2D transcription of (PS'), not (PS') on Z^4." |
| 1774/1780 | centre-neutral and PSU(N) rescues fail | VOID as obstructions; but the restricted-class route also fails structurally at N = 2. | Check 1780 line 99: "N1, N1-all, N2: void (they need N >= 2pi/eps >= 629)" and "So for SU(2) the row proves only structural facts about restricted classes; nothing about the SU(2) law." Line 100: "the restricted-class route fails structurally at N = 2 too (B-PSU-NO; B-1FORM (2a))." |
| 1768/1782 | determinant-winding small quotient in a 4D Wilson law | VOID, and dimension-blind. | Check 1782 line 86: "Every result of the row is void for SU(2). It shows nothing against an SU(2) gap." Line 103: "It is void for SU(2) and dimension-blind, so it does not bear on the target." |

How each review uses this.
- Row 1779 (Astra): HOLDS. It calls 1740 "evidence about the Wilson action" with no
  theorem, states "Principal-angle winding is void for SU(2)", keeps WELL as a rank-two
  obstruction ("WELL defeats the beta-uniform frozen-exterior test along a=beta at rank
  two"), and says 1780 and 1768 had no result at its pin (true).
- Row 1781 (Neon): HOLDS AFTER CORRECTION. (i) The 1740 item is numerical, not an
  established absence. (ii) Its list correctly keeps WELL as an SU(2) fact (item 5), but its
  reason 2 counts "four obstructions absent or void" without adding the 1780 line on the
  structural failure of the restricted-class route at N = 2 (the check came after the pin).
  (iii) 1768 is not in its list; check 1782 makes it void too.

**Is the second well handled by each first lemma?**

Astra, class C_x = 1. HOLDS for the certified instance, by classification only. The WELL
geometry is the 12 square of mesh 2r with eight mesh-r boundary links, each with k_4 = 5
outer staples; it matches Astra's cell. The printed staples have norm < 33/100 (Lean
`staple_cap`), inside the threshold 5/8. Check 1757 W2 gives an open set of nearby
exteriors and holonomies; near the printed point it stays inside C_x = 1 by that margin.
Holonomy -1 maximizes P_x. So the certified well and its neighbourhood lie in the marked
class B_1. Limits: (a) the lemma (4) is GUESSED and open, so nothing is proved about this
class; (b) C_x reads the staples of the flowed physical links, while WELL is a statement
about a frozen-exterior block law; the link between the two is ARGUED in row 1779 ("Other
interactions in a blocked action can also exert a force"); (c) wells with larger staples
are outside C_x, as row 1779 says ("Other slow configurations may exist").

Neon, bad set Re U_p < -1 + delta_0. HOLDS AFTER CORRECTION. The certified WELL has coarse
holonomy exactly -1 (Lean `central_holonomy`), so it is in the bad set for every
delta_0 > 0. Corrections: (a) persistence (check 1757 W2) is on an open set of unknown size
in the holonomy. Whether second wells exist at tuned staples with Re H_V >= -1 + delta_0 is
OPEN. The needed statement is CT4g, which row 1753 section 9 states as a target, not a
theorem. So the regular side off the bad set is not shown to be one-well. (b) The bad set
reads only the plaquette trace, not the staples; Theorem RING gives one well only at zero
staples. (c) The bad-polymer activity bound sup |K_Gamma| <= 1/8 is part of the open Lemma
O1-STEP. Neon's first lemma thus places the certified well in its bad class, but it does
not handle the neighbourhood of that well or other staple-driven wells.

Part C verdict: every listed large-N obstruction is void or absent at SU(2) per the checks,
with two limits: 1740 is numerical evidence only, and the 1753 second well is an SU(2)
obstruction (not void). Both first lemmas place the certified WELL instance in their marked
class; neither lemma controls it, and Neon's regular side is not shown to be one-well.

## Labels used here

PROVED (checker): A1-A7, the H1 completion and twin, HOL-E (1)-(2), the exact arithmetic,
the 2-adic count. CITED: check lines, row RESULTs, Lean statement names (not rerun).
ARGUED: the roles of H1 and of (6.2), and the Astra flowed-staple link to WELL.
UNVERIFIED: the LOOPEQ and CONT constants of row 1779; the U(1) H_V = +1 wells for a != b;
the release definition of an admissible L (only the hypothesis name `hodd` was read).

RESULT: Part A (row 1779) HOLDS: noise removal (2), unique a_G, inclusion-exclusion (5), the one-cell bounds 175/512-337/512, 1698/2048, 1711/2048, 1698/1711, calibration 1/4 <= a_p <= 6, bounds (6) and the radius-6s boundary reduction all hold (exact checks pass). Part B (row 1781) HOLDS AFTER CORRECTION: H1's second derivative and bound -beta theta^2/4 hold (the last inequality needed a proof, supplied), but "eigenvalue" needs normalization and "cancels Ricci" is ARGUED; HOL-E's ellipse image and Cauchy bound hold, and they exclude row 1766's single-plaquette families but not general polymers; (11/(12 pi^2)) log 4 > 1/8 holds, but the U(1) comparison misquotes row 1766 (12) (odd L only) and (10) (L = 2 only); (X3) holds in check 1752's partition-function form, with no coarse transfer, and with odd L it needs v2(l) >= 2k + 9 for k exact L_c = 4 steps; two citations (files absent, H_V = +1 in row 1753 section 6) fail. Part C HOLDS AFTER CORRECTION: the obstructions of 1764/1771, RING-N of 1746, 1765/1776, 1774/1780 and 1768/1782 are void or absent at SU(2) per the checks, 1740 only as numerics; the 1753 second well is a real SU(2) obstruction; both first lemmas place the certified WELL instance in their marked class (Astra's C_x by the staple cap 33/100 < 5/8; Neon's bad set by holonomy -1), but neither controls it, and Neon's regular side off Re U_p < -1 + delta_0 is not shown to be one-well.
