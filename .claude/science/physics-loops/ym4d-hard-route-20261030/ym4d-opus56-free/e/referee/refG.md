# refG: hostile referee report on `record/ym4d-method-transfer-astra63/transfer.md`, lines 34126-35563 (Experiments CCLXXXVI-CCXCVII)

STATUS: finished. Verdict in one line: the end results (2008), (2012), (2013), (2016), (2017) hold after one correction. Display (1965) (line 34315) is false as printed,
its proof breaks at line 34318, and with the printed indexing the pointwise bound R <= U_1 in (1991) is false too. A correct averaged version (1.2 below, with proof)
serves every later use with the same constants. Everything else in the range holds. The formal verdict (a)-(f) is at the end.

## Part 1. Notes on the check

### 1.1 Conventions

* Line 25169 ff.: x(W) = tr W / 2, k_s = e^{s x}/Phi(s), Phi(s) = 2 I_1(s)/s, k_s = sum_n d_n r_n(s) chi_n, r_n = I_{n+1}/I_1, d_n = n+1.
  Weight per plaquette exp(beta x) = exp((beta/2) Tr U). This is the convention of BRIEF.txt and the one for which the project quotes 0.816009490.
  So beta = 17/20 and 0.816009490 are in the same units. (The record states the older number for a different kind of theorem, a full Kotecky-Preiss expansion on even tori with periods >= 26,
  `record/committee-Y/opus/brief-crux-y.txt` line 216. What is claimed here is a transfer gap and a small fold, not a convergent expansion. I did not review the older proof.)
* Q(A,U) (line 25160 ff.) is the gauge averaged temporal kernel at s = beta; nu_b is the full spatial Wilson measure at b = beta.

### 1.2 The false step: (1965), lines 34313-34320

Statement of the text. Plaquette (v;ij) gets the site z = v - e_i - e_j (mod 3). Then Z <= prod_z Z_unif(z)^{1/27}.

**Counterexample A (Z_2).** Weight 1 + t s_p on the six faces of one unit cube, weight 1 on the other 75 plaquettes (nonnegative, central, even,
nonnegative character coefficients). Exactly Z = 1 + t^6. The six faces go to six different sites z, each with one active orientation, and
Z_unif = (1+t^9)^3 for each of them. The right side is (1+t^9)^{2/3}. At t = 1/2: 1.015625 against 1.001302. At t = 1: 2 against 1.587.

**Counterexample B (SU(2)).** Weight 1 + a chi_1, 0 < a <= 1/2, on the same six faces: Z = 1 + a^6/16 against (1+(a/2)^9)^{2/3}. Violated for all a in (0,1/2].

**Counterexample C (the very weights used in (1973), (1974)).** k_{2b} at 2b = 1.7 on the six faces, 1 elsewhere:
Z = sum_n d_n^2 r_n(1.7)^6 = 1.012357, right side Y_1^{6/27} = (sum_n r_n(1.7)^9)^{2/3} = 1.000114.

`refG_1965.py`, `refG_cubeC.py`, `refG_chess.c`, `refG_chess2.c`: exact transfer matrix evaluation of the full 3^3 Z_2 model with arbitrary local weights. In 24 + 120 weight sets the printed inequality fails 1 + 68 times
(for example log Z = 0.23281 against 0.08396 for one cube at t = 0.8), the corrected one below 0 times (smallest ratio of the logs 1.028).

**Where the proof breaks.** Line 34318: "This operation copies **whole reindexed layers**." It does not. Fix an axis and write h_i for the horizontal
weights of layer i and b_ij for the bond weights between layers i and j. Reflection about layer i has the two halves {h_j, b_ij} and {h_k, b_ik}; the bond
b_jk is the positive kernel in the middle. In the author's indexing the bond b_ij carries the label k (it is opposite to k), not j. So a
copy moves the horizontal label j together with the bond label k. The base point does go to 2i - z, as the text says, but the half that is copied contains two different reindexed labels.
Exact law of the author's own random process at absorption (one axis, `refG_mix.py`, rational arithmetic, and by hand below): P(horizontal label a, bond label b) = 1/6 for a != b and 0 for a = b.
The pairing asserted in (1965) is therefore the one that never occurs.

**The error is not confined to the lemma.** In (1973) the active faces are A = {p : eps^{dp} = +1}. I looked for sign patterns that really occur:
* pattern B (`refG_patB.txt`, 11 active faces, link signs in `refG_signpat4.out`): one unit cube has all six faces active, but no site z of the printed indexing has three active orientations.
  The other five faces can be integrated out one by one through a private link (`refG_peel.out`), so int prod_A k_{1.7} = sum d_n^2 r_n^6 = 1.012357 exactly (Monte Carlo 1.0120(13)).
  The printed right side has at most 11 sites with j = 1, 2 and Y_1, Y_2 <= 1.008, so it is at most 1.008^{11/27} = 1.0033. So (1965) fails, without any numerical input, for a pattern that occurs in (1973).
* pattern A (`refG_patA.txt`, 51 active faces, link signs in `refG_signpat4.out`): nine unit cubes with all six faces active, no printed triple with three active faces. Monte Carlo: log int prod_A k_{1.7} = 0.1106(27).
  With log Z_* = 0.0067(19) this gives log[ R(eps) Phi(b)^162 / Phi(2b)^{51} ] = 0.097(5). The majorant U_1 of (1991), built on the printed triples, has log 1.008 = 0.0080 at the same place (the caps B = 1.40747, h = 1.09307 add 0.0005).
  So **0 <= R(eps) <= U_1(eps) in (1991) is false with the printed triples** (by about 9 per cent at this eps). With the average over octants the bound at this eps is 0.42, fine.
* (1975) itself, being an average over eps, is a correct inequality with the stated constants, but it does not follow from the printed (1965).
None of the Lean files touches this. `OddBoard.geometry` only checks dimensions, and (1965) and the first relation of (1991) are hand steps.

Side remark: "making all three equal within any next two steps" (line 34320) should be three steps if horizontals and bonds are to be equal at the same time. Harmless.

**Corrected lemma.** Same hypotheses. For sigma in {+,-}^3 and a site x let Z_unif(x,sigma) be the integral in which every plaquette of type ij has the weight of the plaquette of type ij that has the corner x and lies in the octant sigma of x. Then

    Z  <=  prod_{sigma} prod_x  Z_unif(x,sigma)^{1/216}.                                       (1965')

Proof. One axis first. All weights strictly positive. For fixed layer i integrate the temporal links. By Schwarz in the positive kernel of the bond b_jk and then in the nonnegative
measure h_i dA_i,  log Z <= (1/2) log Z(copy {h_j,b_ij} onto the other side) + (1/2) log Z(copy {h_k,b_ik} onto the other side). (Positivity of the kernel: product of central positive
type kernels, commuting with the gauge projection. The other bonds and horizontals enter as real functions, h_i as a nonnegative density. This part of the author's text is right.)
Choose i uniformly and the half with probability 1/2. log Z is a submartingale on a finite state space whose absorbing states are "all h equal and all b equal", reached almost surely.
The law at absorption: the first step (i fixed, half j copied) gives h = (h_i,h_j,h_j), bonds (b_ij,b_ij,b_jk). From there the only moves that change anything reflect about one of the two layers with h_j;
with probability 1/2 all bonds become b_ij, with horizontals {h_i,h_i,h_j}, and with probability 1/2 all horizontals become h_j, with bonds {b_jk,b_jk,b_ij}.
In each case one kind of label is left with multiplicities 2, 1 and is absorbed with probabilities 2/3, 1/3 (the expected multiplicity of each label is conserved). So the pairs (h_i,b_ij), (h_j,b_ij), (h_j,b_jk) are
reached with probability 1/3 each. Average over the six choices of (i,j): every pair (h_a, bond adjacent to a) has probability 1/6. Hence, for one axis,
Z <= prod_a prod_{+-} Z(horizontals a, bonds the one just above / below a)^{1/6}. Apply this in the three axes one after the other; earlier uniformities are kept.
A plaquette of type ij is horizontal for the third axis and a bond for the axes i and j, so the result is exactly the corner-octant pairing with 216 equal weights. Zeros of the weights by continuity. QED.
(It is saturated to leading order for one cube: 8 octants x 1 corner / 216 = 1/27, times 27 t^6.) Tests: 144 weight sets on the full Z_2 torus, no violation. SU(2), one cube with k_{1.7}: 1.012357 <= Y_3^{1/27} Y_1^{1/9} = 1.0131(1) with the measured Y_3 = 1.4195(37), close to equality.

**Every use of (1965) survives with unchanged constants.**
* (1966), line 34324. If Z_unif <= L z^{54 j} with j active orientations, then the product of the 216 powers is L z^{54 * 8|X| / 216} = L z^{2|X|}, because each active plaquette is counted once in each octant. Same as in the text.
* (1975), line 34512. For each fixed sigma the 81 plaquettes split into 27 disjoint corner triples. The author's one-site function gives U^sigma, and R^i <= prod_sigma (U^sigma)^{1/8}. By Holder E R^i <= prod_sigma (E U^sigma)^{1/8}, and the
  bound of E U^sigma by 1.008^i P^81 (1+delta)^27 T_{z_i}(0) does not depend on which triples are used.
* (1991) and (1989). Put U_i = (1/8) sum_sigma U_i^sigma (arithmetic mean >= geometric mean >= R^i). Then 0 <= R <= U_1; U_1^2 <= (1/8) sum (U_1^sigma)^2 <= U_2; the Fourier coefficients of U_1 are nonnegative, the constant one is
  >= C_1, the ones at single square boundaries are >= C_1 alpha_{1,1}; the moments E U_1^sigma s^j have the same bound for all sigma (1 equal plaquette, 2 in the same triple, 78 others).
  So H_0 < 2.31, H_dp < 0.45 and the factor 7.9 are unchanged.
* (1967) also survives, and it is not used again in the range under review.
* On the interval (CCXCVI.1) the coefficientwise monotonicity in b holds for each U^sigma, so the averaged U has it too.

### 1.3 The other steps, with the reasons why I accept them

(1957)-(1959). Rederived. Power norms in the turned direction give b F(a;H) <= h F(a;B); F(b;H) = F(h;B) >= h e(B) by axis symmetry; subtract. The left side of (1957) is increasing on x < 1, and (1958) first excludes x >= 1. No simplicity of the top is needed. Direct test in the 2-d Ising model (same structure, exact partition functions): see part 2.

Period two (34236-34246). S(2;B) is the Hilbert-Schmidt norm of T_B/||T_B||. In the growth step the box with one side equal to 2 also occurs as a spatial box, with both layers of links distinct. The kernel is
1 + (positive operator) in Haar measure: positive type convolution on every link, compressed by the gauge projection. No reflection in a layer is used here, so neither the period 2 nor the odd side 3 is an obstacle. T_B is compact and trace class.

(1960). E Q^2 = 2M - 1 + E K^2 and lambda_0 >= <1,W1> = M, so S(2) <= E Q^2/M^2 - 1 = Var K / M^2. Right. The projected version follows by interlacing.

(1961), (1962), (1963), (1964). Right. Z_* >= 1 by iterating the constant mode in one direction at a time.

(1968)-(1978). Right. The vertex prices are the eigenvalues mult_out(l)/d_l of the partial trace of the invariant projection. I recomputed all sums over supports by brute force and T_z(0) exactly.

(1979)-(1981). This was the step I tried hardest to break.
 * (1979): on fixed labels i, j the pointwise product is a unitary change of basis followed by restriction to the diagonal blocks with factor sqrt(d_i d_j/d_k). The squared norm of the weighted sum is the sup over k. Right.
 * (1980): the products with separate variables on R are orthonormal because each conditional inner product is a gauge invariant function on the forest T, hence constant, even when the labels on T differ. Contracting the doubled variables costs prod p(I_e,J_e). Right.
 * (1981): cycles are not lost. Every edge of B u J outside the spanning forest T_0 pays the deletion price. The peeled edges form a forest that meets the vertices of B u J at most once per component (look at the first deleted edge on a cycle or on a path between two roots).
   In the arrow process a given forest with k edges is contained with probability at least (1/12)^k (1/2)^{number of rootless components} >= 24^{-k}. The l one-sided extra links get the right side with probability 2^{-l}, and r_2 <= s^2/24 < 1/24 pays for both.
   All terms are r(n) r(m) |coefficient|^2 >= 0, so no sign problem arises. No label is truncated: on R the labels are summed inside p(I,J), on all other links they are summed by Bessel (orthonormal family) against the largest weight.
   Since a, b' are both nonempty after K_E is removed, the missing constant mode causes no trouble.

(1430), used for (1982), (1983), (1995). Rederived: int g^{tensor 2s} dg = (1/(s+1)!) sum over pairings, Schwarz between the two nodes, price n! d_n r_n^2/2^n per link and 4 per unoriented circuit, i.e. det(I-xN)^{-2}. Right.

(1982)-(1988). Right. I rederived the joint law of two faces of the 3x3 torus (sum_n r_n^7 a_n(P) a_n(Q)), the cylinder kernels, the (J+K)^3 expansion with the marked plaquette, and the pentagon fillings; all constants recomputed, and compared with Monte Carlo.

(1989)-(1991). Right with the averaged U. 2R = U_1 + (2R - U_1) with |2R - U_1| <= U_1 is a correct way to use a pointwise majorant; the author says explicitly that pointwise majorization does not bound single coefficients and does not use that.

(1992)-(1997). Right. For c = dp the cases |B| = 1 (would be a chord), |B| = 2 (four paths of length two through the third point of a side, two orders, sizes (3,5)) and |B| = 3 closed (19 + 4 triangles) are complete.
(1996) already contains f_c, so it is added without the factor H_dp; the author does this correctly (`Extensions.short`).

(1998)-(2000). Right; brute force agrees.

(2001)-(2007). Right. J-sum by Schwarz edge by edge, 2^r solutions of the splitting equation, pairings (2l-1)!! against R^{l-1}, exclusion of exactly one crossing trail, two-ended estimate for long trails (||N|| <= 5, 8v^2-98v+14k <= 0 for 4 <= v <= k <= 10), replacement terms at k = 4, 6, 8, 10.
My own evaluation from the text on my own list of all 149,742 parity vectors c with at most ten links reproduces the author's sums. (The author's Lean files use the orbit lists 5 + 23 + 172; I did not use them.)

(2009)-(2011). Right. 4^{r(c)} <= (4/3)^{k-v} sum_pairings 4^{trails}; the average over the eight sign choices leaves only nonnegative terms.

(2012). Right. Monotone combination, all blocks have nonnegative mean, so subtracting only (E K_L)^2 is allowed.

(2013)-(2015). Monotonicity in beta is proved, not assumed. The monotone quantities are r_n, r_n/r_1, Phi(2b)/Phi(b)^2, P_1, a_i, delta, the tilt ratio r_2 Phi/(Phi-1), and r(n;b)/b on nonconstant blocks. The correlations themselves are never claimed to be monotone. The lower bound on nu_b chi_p is replaced by (2015) for theta >= 4/5, and M >= 1 is used below. The function of theta in the last display is increasing.

(2016), (2017). Right. Clipping of sides only lowers the exponent h of (1+y) in (1958). The time intervals [a,t] of the route cover all integers >= 2. The infinite doubling closes with alpha = 2.1.

(2018), (2019). Right (norm bound on P^d - Pi, and |Tr(I_F P^n)/Tr P^n - <psi, I_F psi>| <= 2 ||F|| S(n)).

## Part 2. Numbers

### 2.1 Tests of the end result and of intermediate inequalities (all at beta = 0.85 on the 81-link torus unless stated)

| quantity | claimed | measured (statistical error) | program |
|---|---|---|---|
| Var(Q)/M^2 (>= S(2;3^3)), two independent Wilson samples, 3,000,000 pairs, Q by unbiased annealed sampling | < 0.00813 (2012) | **0.00252(18)** | `refG_twosample.c` |
| M = E Q | > 1.0228 (1982) | 1.02553 | same |
| Var K_L | < 0.003317 (1982) | 0.002543 | `refG_mc3.c` (200,000 configurations) |
| <chi_p>, <chi_p^2>, max <chi_p chi_q> | 0.395..0.431, 1.125, 0.207 (1988) | 0.4139, 1.0876, 0.179 | same |
| <chi_W^2>, parallel triangles, triangle-pentagon, two pentagons | 1.02, 0.044, 0.243, 0.47 | 1.000, 0.015, 0.212, 0.213 | same |
| Z_* | >= 1 (line 34292) | 1.0067(19) | `refG_ti.c` (integration in the coupling) |
| H_0 | < 2.31 (1989), < 2.62 (1972) | 1.851(9) | same |
| H_dp | < 0.45 (1989) | 0.3171(15) | same |
| sum_c H_c^2 | <= 110 (1972); majorant 71.7 | 37.4(3) | same |
| l2 norm of (H_c) off 0 and the squares | <= 7.9 (1989) | 5.08 | same |
| Y_3 | < 5.2 (1974), < 2.9 (1989) | 1.4195(37) | same |
| walk bound of CCXC.1, G(1)-1 against det(I-yN)^{-2}-1, d = 2, s = 0.85 / 1.2 / 1.6 / 2.0 / 2.3 | 0.00200 / 0.01465 / 0.0767 / 0.2959 / 0.784 | 0.00196(6) / 0.01452(14) / 0.0753(4) / 0.2715(14) / 0.623(5) | `refG_twonode.c` |
| same, d = 3, s = 0.85 / 1.1 / 1.3 / 1.5 | 0.00967 / 0.04596 / 0.1314 / 0.3520 | 0.00971(15) / 0.04573(39) / 0.1296(12) / 0.344(9) | same |
| (1957), (1958) in the 2-d Ising model, exact partition functions, 2436 cases (a,b,h,K) | | no violation; largest ratio left/right 0.99998 | `refG_ising.py` |
| (1965) as printed, Z_2 torus, exact, 144 weight sets | | **violated 69 times** | `refG_chess.c`, `refG_chess2.c` |
| (1965') | | never violated | same |

Leading strong coupling terms 27 u^6 + 81 u^8 + 324 u^10 = 0.002398, in line with the measured 0.00252(18). So the end bound (2012) has a factor of about 3.2 in hand.

### 2.2 Exact and scalar quantities recomputed from the definitions

| quantity | mine | author |
|---|---|---|
| r_1..r_4 (0.85) | .20637847, .0288072, .00303353, .000256314 | caps .2064, .02881, .00304, .000257; lower .20637 |
| Phi(.85), Phi(1.7) | 1.09307258, 1.40746655 | 1.09307, 1.40747 |
| r_1..r_4 (1.7) | .38157707, .10217161, .02097140, .00348266 | .38158, .10218, .021, .0035 |
| r_1, r_2 (3.4) | .608359, .284283 | .61, .29 |
| N_4, N_6, N_8, N_10, N_12 | 81, 702, 10449, 138510, 1804734 (sum over all 2^29 dual words, and direct listing) | same |
| T_z(0) at .415, .26, .388, .234 | 1.169419, 1.008540, 1.106467, 1.004501 | < 1.188, 1.012, 1+.1256, 1+.0061 |
| (1970) sums k >= 3, k >= 6 | .140099, .033561 | .141, .034 |
| (1977) four sectors, full price | .001094, .001875, .001875, .000897; .129883 | .0011, .0019, .0019, .0009; .130 |
| short cycles in 2D / 3D | 6, 9, 36 (and 18 + 42 six-cycles) / 27, 81, 324 | same |
| Tr N^j/(2j), d = 3, j = 3..9 | 27, 81, 324, 1147.5, 5508, 26365.5, 108405 | same |
| determinant formula (1984), tails | verified; 4.0655e-6, 8.1097e-5, 3.26e-8 | 4.07e-6, 8.2e-5, 3.6e-8 |
| d_12, ..., d_20 (2011) | 78234957, 2037721860, 52705291005, 1395215107416, 36979926365934 | same |
| Y_3 first, second bound | 4.9995, 2.8524 | 5.2, 2.9 |
| H_0 bounds, sum H_c^2 bound | 2.6143, 2.3014; 109.24 | 2.62, 2.31; 110 |
| C_1, C_1 alpha_11, E U_1^2, restricted norm, half sum | 2.28757, .40233, 71.627, 7.3172, 7.8924 | 2.28, .40, 71.7, 7.32, 7.9 |
| H_dp bound | .448037 | .45 |
| norm of K_E | .000671 | .00069 |
| (1985) | .036074, .010778, .007823, .026296 | .037, .0109, .0079, .0265 |
| (1986) | .047516, .017983 | .048, .019 |
| (1982) mean, variance | .0229227, .00331611 | .0228, .003317 |
| L*_3, L*_4, L*_5, L*_7 | 39.4, 77.3, 192.8, 1521.8 | 41, 78, 195, 1600 |
| (1995), (1997) | .00021865, .00031085 | .000219, .000312 |
| p_oo/u^2, p_oe/u, p_ee | 4.00262, .088991, .0074703 | 4.01, .09, .0076 |
| square cap F, 81*.45*F | 2.444478e-5, 8.910121e-4 | 2.4444944e-5, 8.92e-4 |
| sum F_c^2 at k = 6, 8, 10 | 6.33665e-8, 5.32701e-8, 2.61985e-8 | 6.33669e-8, 5.32711e-8, 2.62006e-8 (Lean) |
| total | 1.428352e-7 | 1.44e-7 |
| B_12..B_20 | 19.9, 37.0, 88.9, 277.1, 514.6 | 21, 39, 92, 285, 530 |
| tail through 20, from 22 on | 6.13e-8, 7.0e-10 | 6.5e-8, 2e-9 |
| k = 12, sum of F_c^2 over my own list of all c | 3.13e-9 | allowed 5.6e-8 to 5.9e-8 |
| (2012) | sum .008369, S <= .0081212 | .00813 |
| route to (16,32), final cap; largest seed that works | .00488625; .0081386 | .0048862906 |
| route to (32,64), from .0085; largest seed | .0041310; .0085245 | <= .005 |
| route of CCXCVII, final cap; largest seed | 2.394128e-9; .008142 | 2.39416e-9 |
| (2015) at theta = 1, 4/5 | .395133 >= .395, .3126 >= .2826 | |

### 2.3 Lean

I copied 38 files to `work/referee/refG_lean/` and ran them one at a time with Lean 4.36.0, -j1 -M 4000 (`refG_lean/refG_run.log`): SeedShort, SeedShortB, SeedChain, SeedChainB, SeedOne, SeedTotal, OddBoard, SmallCylinderB,
NineSweep, EvenSweep, OddSweep, AmplifyPrice, BinaryBits, BinaryEnvelope, CubicWalk, PlanePriceB, LayerBoost, PriceDropB, Extensions, DualWeightB, ForestPrice, EndpointSquare, SquareOrbitB, HexOrbits, OctOrbits, DecOrbitsA-G,
OrbitSummary, SignedWalk, Crowding, UniformBandC, LatticeRate, LatticeRateTail. All 38 exit with code 0, no error, no sorryAx. Axioms: at most propext, Classical.choice, Quot.sound. No native_decide, no extra axiom, no import.
The statements say what the text uses them for. They are finite arithmetic and enumeration only. The reductions (transfer operators, reflection, forests, Bessel estimates, pairings) are hand arguments; in particular nothing in Lean covers (1965) or R <= U_1.

---

# VERDICT

## (a) Does the claim hold?

**Yes, after one correction, with all stated constants.** S(2;3^3) < 0.00813 at beta = 17/20 (2012); S(16;32^3) <= 1/200 and 2 log Z(n;(2n)^3) - log Z(2n;(2n)^3) <= 1/100 at n = 16 and 32 for every 0 <= beta <= 17/20 (2008), (2013);
the transfer gap uniform over all spatial boxes with sides >= 3 and the trace bound (2016), (2017). So the summary at lines 143-155 is right. These statements follow from the text once (1965) is replaced by (1965') and U_i in (1991) by its average over the eight octants.
As printed the proof has a gap, since (1965) and the first relation of (1991) are false. The direct Monte Carlo test of (1960) gives 0.00252(18), a factor 3.2 below the claimed bound.

## (b) First step that does not follow

**(1965), line 34315, by the sentence at line 34318 "This operation copies whole reindexed layers".** The copied half contains the horizontals of layer j and the bonds between i and j, and in the author's indexing these bonds carry the label k.
The inequality is false: six faces of one cube, 1.012357 against 1.000114 with the author's weights k_{1.7}, and also for face patterns {eps^{dp} = +1} that occur in (1973). Consequence: R(eps) <= U_1(eps) in (1991), with the printed triples, is false for an explicit eps.
**Repair:** (1965') in 1.2: average the pairing over the eight octants at a corner, exponent 1/216. Then use Holder over the octants in (1975) and U_i = (1/8) sum_sigma U_i^sigma in (1991). No constant changes. The end result survives.

## (c) All displays

| display | line | verdict | reason / remark |
|---|---|---|---|
| (1957) | 34143 | holds | power norms in the turned direction, axis symmetry |
| (1958) | 34147 | holds | monotone branch, x >= 1 excluded first |
| table, routes | 34153 | hold | recomputed, SeedShort/B, SeedChain/B, SeedOne |
| (1959) | 34170 | holds | 2g(t) - g(2t) |
| CCLXXXVI.2 | 34236 | holds | period two and side three need no reflection positivity, only a positive kernel |
| (1960) | 34247 | holds | exactly Var(K)/M^2, lambda_0 >= M |
| (1961), (1962) | 34279, 34284 | hold | |
| (1963), (1964) | 34295, 34305 | hold | Z_* >= 1 included |
| **(1965)** | **34315** | **does not follow, false** | replace by (1965') |
| (1966) | 34324 | holds with (1965') | same L T_z(c)^2 |
| (1967) | 34357 | holds with (1965') | not used later in the range |
| (1968)-(1971) | 34378-34428 | hold | |
| (1972) | 34486 | holds with (1965') | constants 2.62, 110 unchanged |
| (1973), (1974) | 34497, 34503 | hold | (1974) does not use (1965) |
| (1975) | 34512 | holds with (1965') | Holder over the octants |
| (1976)-(1978) | 34531-34586 | hold | |
| (1979) | 34653 | holds | |
| (1980) | 34660 | holds | labels on T may vary |
| (1981) | 34676 | holds | cycles pay deletion prices, probability 24^{-k} 2^{-l} |
| (1982) | 34705 | holds | tight: .00331611 against .003317 |
| (1983) | 34709 | holds, uses (1972) | |
| (1984)-(1988) | 34725-34778 | hold | |
| (1989) | 34834 | holds with the averaged U | |
| (1990) | 34842 | holds | |
| **(1991)** | **34869** | **first relation false as printed; holds with the averaged U** | explicit eps in `refG_signpat4.out` |
| (1992)-(1994) | 34920-34948 | hold | |
| (1995) | 34956 | holds, uses (1989) | |
| (1996) | 34966 | holds | disjoint and meeting case |
| (1997) | 34974 | holds, uses (1989) | |
| (1998)-(2000) | 34995-35013 | hold | brute force agrees |
| (2001) | 35049 | holds, uses (1989) for the square | own list, own evaluation |
| (2002)-(2007) | 35058-35139 | hold | prices are attached to the right classes; D < 10 is complete |
| (2008) | 35295 | holds, given (2012) | |
| (2009)-(2011) | 35304-35335 | hold | |
| (2012) | 35356 | holds, uses (1989) | .0081212 against .00813 |
| (2013) | 35418 | holds | |
| (2014), (2015) | 35436, 35444 | hold | monotonicity proved, not assumed |
| (2016), (2017) | 35489, 35494 | hold | |
| (2018), (2019) | 35569, 35577 | hold | |

## (d) What was recomputed

Part 2. All counts and coefficients agree exactly; all caps are valid. Nothing was taken from the author's code. Programs: `work/referee/refG_*.c`, `refG_*.py`, outputs `*.out`.

## (e) What I could not check

* Monte Carlo numbers are not proofs. The errors are statistical (blocks); the runs are long compared with the relaxation at this coupling.
* The proof of the older endpoint 0.816009490, and whether anything in the record depends on it.
* Novelty and priority statements, the citations to library files other than those I needed (`cmtex-slice.md`, `cmtex-codex-member-after4.md`), the author's exploratory scripts and logs, and the remark that hashes on two machines agreed.
* (2020), (2021) and the rest of CCXCVIII were read but not refereed to the same standard; they are outside the requested range. I saw nothing wrong there.
* I did not formalise (1965') in Lean. The Lean kernel and the hardware are trusted. The long orbit lists were not read by eye; they were re-run, and their totals agree with my own enumeration and evaluation.

## (f) Weakest steps now

1. The replacement of (1965). It is short, but it is my own proof and should be read by a second person. Everything from (1972) on depends on it through H_0, H_dp and the factor 7.9.
2. Margins of the printed constants, small although the true quantities are far away: (1982) .00331611 / .003317; (1989) 7.8924 / 7.9; (2001) 1.4284e-7 / 1.44e-7; (2012) .0081212 / .00813; largest admissible seed .0081386 for n = 16, .008142 for the route of (2016), .0085245 for n = 32;
   (2015) at theta = 1: .395133 / .395. A later change of a constant by about 0.2 per cent of S would break the n = 16 route as written (another route or a sharper price would be needed), not the idea.
3. Hand steps that carry the most weight and have no machine check: (1980)-(1981), the shared vertex case of (1996), (2003) with the pairing argument of CCXCIV.2, the replaced terms at k = 4, 6, 8 in (2007), and the two-node bound (1430).
   I rederived each of them and found no gap. (1430) in the form used in CCXC.1 is nearly an equality at A = 1 (table 2.1).
4. The text should state which of its "CHECKED" marks cover arithmetic only. A reader could take OddBoard ("scalar comparisons for (1961)-(1966)") as support for (1965), which it is not.
