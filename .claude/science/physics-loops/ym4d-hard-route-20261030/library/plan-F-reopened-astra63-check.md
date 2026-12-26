# Check of FINISH row 2513: INPUT = library/plan-F-reopened-astra63.md (row 2512)

Checker: Claude Opus 5.5 (claude-opus-5-5), max reasoning effort, running as a
subagent of the lead session. I did not write INPUT, BRIEF-2512 or any of the
background files. Provenance note: the lead session that launched me is also a
Claude session; INPUT was written by gpt-6.3-astra (OpenAI), so the provider
differs from the author's.

Brief carried out: committee-Y/BRIEF-2513.txt (read in full, 25 lines).

Status: DONE 2026-12-20. Sections 0-11; the RESULT line is the last line.

## 0. Sources read (paths relative to LANE unless absolute)

LANE = ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030

Read in full: BRIEF-2513.txt (25 lines); INPUT library/plan-F-reopened-astra63.md (588 lines);
committee-Y/BRIEF-2512.txt (44 lines); ym4d-plan-2498/F.txt (18 lines); Pc = library/next-plan-astra63-check.md
(595 lines). BUILD (Bld) SHA-256 0632697f3404976c0d5ceb8c90bfcf9053f34d29fe43932c33266d7ef00d846d (matches Pc line 9).
Bld read at 8988-9050 ((540)-(543)). Further reads are listed where used.

Line references "I:n" are to INPUT. Equation numbers (n) are INPUT's own.

## 1. What INPUT asserts (my inventory, before reading any verdict on INPUT)

There is no verdict on INPUT in the record yet; this is row 2513 itself. The asserted advances, with INPUT lines:

| # | Claim | INPUT lines | INPUT label |
|---|---|---|---|
| Q | Question selection: keep Clay and F; F's success could be a channel property in a gapless theory | I:7, I:431, I:586 | ARGUED |
| 1 | (2) 0 <= K^2 <= K <= J*J <= 1; (3) KS = UJS | I:46-76 | PROVED |
| 2 | (4) rank-r affinity bound D(a) <= 2 log r - 6 log(1-e) | I:78-107 | PROVED |
| 3 | (6) fixed-signal pointwise estimate in the closed-walk metric (5), no cardinality factor | I:110-185 | PROVED |
| 4 | (7) Haar pairing rule for SU(2) entries; marked-edge trace series | I:136-162 | PROVED |
| 5 | Center-flip averaging costs C n^3 e^{-cn} | I:189 | PROVED |
| 6 | (10) slow/fast split by the auxiliary operator (9); (11)-(14) uniform remainder | I:192-255 | PROVED |
| 7 | (15)-(17) paired variance sum sandwiched; (16) D(a) <= 2 E F_{E_p} | I:258-314 | PROVED |
| 8 | (18)-(19) target follows from subexponential weighted count T_N(k_L,R_L) | I:317-339 | PROVED cond. on (1) |
| 9 | (20)-(21) |D(a) - D^rem(a)| -> 0; (22) is an equivalent residual | I:341-369 | PROVED cond. on (1); (22) open |
| 10 | Free transverse field (23): D(a) -> 0 at fixed L,t; thermal density pi^2/24 > 0 | I:374-423 | PROVED |
| 11 | Failure of a direct curl comparison for nonabelian trace differentials | I:425 | PROVED |
| 12 | Balanced two-stiffness comparison at fixed aspect, cost >= c' | I:429 | CHECKED (cites Pc) |
| 13 | (24)-(26) geometric packing test: target follows from subexponential N_sep(k_L) | I:434-509 | PROVED (cond. on (1) for (26)) |
| 14 | Free field: N_sep(k) = 1 eventually | I:512-526 | PROVED |
| 15 | 32 Lean theorems for finite constants | I:534-582 | CHECKED (Lean) |
| R | RESULT: target OPEN; first unproved step (22) | I:588 | |

Pins (checked 2026-12-20): INPUT SHA-256 616f44548b730dfebb595d26ad72ef2c6e2309cdae170d4d16dcb1168389e73a, equal to the
author's own record (ym4d-plan-F-2512/verify.log); landed in lane commit 6b25a3a9a; clone tip 4b842c7e0. PLAN 2b9a5d50...,
Pc bbe0b2f8..., W 0e269943... (all equal to the author's sources.log). Author Lean files Checks/Packing/Rotations/Radiation.lean
hash as in verify.log; I read them for coverage only and did not replay them. force62.md at 45d75281d hashes to
056aa12c...a62 (as in Pc:247). On the Mac mini, release files Comparators/Matching/Solution.lean (a449f018...) and
YangMills/WilsonLattice.lean (4837b8c5...) match the author's sources.log; lines 8-12 and 20-57 say what I:530 says
(existence of a matched Wilson construction; Wilson energy 1 - ReTr/(n+1); law with probability Haar prior; mesh 1/denominator).
Further reads: Bld 8408-8427, 8727-8754, 8884-8894, 18212-18224, 34500-34520, 45677-45684, 52497-52507; W:1-40, 505-612;
Wc = library/plan-F-astra63-check.md (301 lines, row 2505, in full); Rc:15-25, 89-109; S:338-387, 486-539; Sc:72-95, 150-185.

## 2. Verdict per asserted advance (my own derivations)

Labels: PROVED (here) means I re-derived the step in writing; CHECKED-Lean means my own Lean file (section 9);
CITED means taken from the named file at the named scope. I formed every verdict below from the primary files.
There is no earlier verdict on INPUT; FINISH row 2512 (read after the verdicts were formed) gives only INPUT's own RESULT.

| # | Claim, INPUT lines | Assumptions used | Verdict |
|---|---|---|---|
| 1 | (2) 0 <= K^2 <= K <= J*J <= 1 and (3) KS = UJS, I:46-76 | positive self-adjoint transfer T (I:52) | HOLDS |
| 2 | (4) D(a) <= 2 log r - 6 log(1-e), I:78-107 | (1) only for the remark after (4) | HOLDS; one false displayed step in the proof (I:107), repaired below with the same constants |
| 3 | (6) pointwise fixed-signal estimate, all b, all masks, absolute C, I:112-134 and 3.2 at I:164-185 | q/p below an absolute threshold; 1/2 <= r <= 3/2 | HOLDS |
| 4 | (7) SU(2) Haar pairing rule; marked-edge trace series of 3.1, I:136-162 | none | HOLDS (pairing CHECKED-Lean for all index patterns, m <= 3; series re-derived) |
| 5 | Center-flip average costs <= 2 C n^3 e^{-cn} in D(a), no sector deleted, I:189 | walks of length < n contractible | HOLDS |
| 6 | (10) slow/fast split; (11); (12); (14) uniform remainder, I:192-255 | finite lattice; (6) | HOLDS (finite-lattice statements; (1) not used) |
| 7 | (15), (16) D(a) <= 2 E F_{E_p}, (17) sandwich of the paired variance sum, I:258-314 | mask mixture k_a = p r + (1-p) | HOLDS |
| 8 | (18), (19): subexponential T_N(k_L,R_L) implies the target, I:317-339 | (1) = Bld (542) (CITED, conditional) | HOLDS as an implication, conditional on (1); its input is OPEN |
| 9 | (20), (21) abs(D(a) - D^rem(a)) -> 0; (22) residual, I:341-369 | (1) | (21) HOLDS conditional on (1); (22) OPEN and equivalent to the target (no reduction) |
| 10 | Free transverse field (23): D(a) -> 0 at fixed L,t; thermal transfer density pi^2/24, I:374-423 | Gaussian model (23), outside the SU(2) class | HOLDS (scope test only) |
| 11 | No bound of the nonabelian trace differential by ordinary curl, I:425 | none | HOLDS (CHECKED-Lean scalar identity) |
| 12 | Balanced two-stiffness comparison, I:427-429 | CITED Pc:370-429 | HOLDS at the cited scope (fixed aspect; density not determined); INPUT's added log 2 remark HOLDS and is correctly said to bound nothing for the actual comparison |
| 13 | (24)-(29): subexponential N_sep(k_L) implies the target, I:434-509 | (1) for (26) | (25), (27)-(29) HOLD; (26) HOLDS conditional on (1); its input is OPEN |
| 14 | Free field: N_sep(k) = 1 eventually, I:512-526 | model (23) | HOLDS (scope test only) |
| 15 | 32 author Lean theorems, I:534-582 | - | not replayed (replay is not an independent check); my own 16 kernel theorems cover the decisive finite facts, section 9 |
| Q | Question selection, I:7, I:431, I:586 | owner frame, BRIEF-2512 line 11 | critique HOLDS at scope-test level; incomplete; whether F keeps its place is OPEN (section 6) |
| R | RESULT, I:588 | - | accurate: every PROVED item holds (with the (4) text repair), every conditional item is labelled, the first unproved step is named correctly |

### 2.1 Notes on the decisive steps

**(2), (3).** PROVED here. The kernel of K relative to mu is the pointwise square of the positive kernel
sum_i c_i psi_i(x) psi_i(y), so K >= 0 (Schur product), and K <= 1 (Markov), so K^2 <= K. For lag r the quadratic
form is sum_{ij} a_ij lambda_i^r lambda_j^{B-r} with a_ij = <g, psi_i psi_j>^2-type weights >= 0, symmetric in i,j.
AM-GM on the two orders gives lambda_i^{B/2} lambda_j^{B/2} <= (lambda_i^r lambda_j^{B-r} + lambda_j^r lambda_i^{B-r})/2,
so K = K_{B/2} <= K_r for every lag, hence K <= J*J; all lag forms are >= 0, so J*J >= I/B. U(Jg) = Kg is then a
well-defined contraction. (11) follows by testing against Jg.

**(4): a false displayed step, conclusion intact.** I:107 says "Hoelder first in x, then in z, gives
int h <= (int sqrt h)^{2/3} (int ||h(.,z)||_2 dnu)^{2/3}". This is false. Counterexample: mu one point, nu two points
of masses 1/m and (m-1)/m, h = 1 at the first point, 0 at the second. Then int h = int sqrt h = int ||h(.,z)||_2 dnu = 1/m,
and the claim reads (1/m) <= (1/m)^{4/3}, false for m >= 2 (CHECKED-Lean: holderStepFails). Hoelder in x gives
int h(.,z) <= a(z)^{2/3} b(z)^{2/3} with a = int sqrt h(.,z) dmu, b = ||h(.,z)||_2; the exponents 2/3 + 2/3 are not
conjugate, so the z-step needs Hoelder with p = 3/2, q = 3:
int int h <= (int int sqrt h)^{2/3} (int int h^2)^{1/3}.
Repair: h <= |P m_0| pointwise, so int int h^2 <= ||P m_0||_HS^2 <= r ||m_0||_op^2 <= r, since m_0 is a compression
of the Markov operator KS (norm <= 1) and P has rank <= r. Hence int sqrt m >= int sqrt h >= (1-e)^{3/2} r^{-1/2},
A >= (int sqrt m)^4 >= (1-e)^6 r^{-2}, which is (4) with the same constants (exponent bookkeeping CHECKED-Lean:
affinityExponents). INPUT's other steps of 2.2 hold: the loss of mass <= 2 delta, trace norm <= H^2/delta by the
two truncated vector kernels, sum_{i>r} s_i^2 <= gamma H^2/delta, int h >= 1 - e by L^1 <= L^2, and the four-wiring
affinity = sum of fourth powers of singular values of sqrt m >= (int sqrt m)^4. Classification: proof error in text
only. (4) is used in 2.2 and in one of two routes of 7.1; neither conclusion changes.

**(6), (8) and the series of 3.1.** PROVED here. My route: D_xi S_E b = Cov_{Z_E(y,.)}(b, F), F = D_xi log Z_E, E F = 0.
F is output-gauge invariant, so its variance is the variance under the product law prod r(z_e y_e^{-1}); that law has
a dimension-free Poincare constant (one sphere: Var <= (3/2)(1/3)(2) E|grad|^2 = E|grad|^2 from 1/2 <= r <= 3/2 and the
first eigenvalue 3 of the unit 3-sphere; then tensorization). The pointwise gradient bound (8) follows from the
series: coefficient norm (Cq/p)^j at degree j (U_l coefficients <= 3^l by U_{l+1} = 2xU_l - U_{l-1}, a one-line
induction 2*3^l + 3^{l-1} <= 3^{l+1}; CHECKED-Lean numerically for l <= 24 and U_3, U_4 exactly; l(l+2) >= 3l;
(l+1) 3^l <= 6^l), product rule j^2, Cauchy-Schwarz with weights 2^{-(j-4)}, at most C(j+1)^3 edges per walk,
geometric tail <= C alpha^{l-4} for q/p small; walks above h: |D_xi t_w|^2 <= l sum_{i in w} |xi_i|^2 and an edge
occurs at most 2l 6^{l-1} times, giving C(6 alpha)^h |xi|^2. Duality for the positive matrix G gives (6). The
constant is absolute; beta, d, L, t, n, B and the mask do not enter. The vertex-deletion induction of 3.1
(I:157-159) is the standard ratio form of the polymer expansion (at most 6^{2m} connected m-edge sets through a vertex,
ratios within 1/2 of one, geometric sum <= 1/2); I checked it at that level, not against the scalar text P:370-377.
"Size in the Wilson law" (I:187) uses the one-face estimate CITED from Pc:277-283; (6) itself does not use it.

**(7).** PROVED here by a route different from INPUT's Gaussian one: for g = (z, w; -conj w, conj z) uniform,
phase invariance kills monomials unless #g11 = #g22 and #g12 = #g21, and (|z|^2, |w|^2) is uniform on the simplex,
so E = (-1)^{#g21} a! c!/(m+1)! with a + c = m. CHECKED-Lean: the matching sum of (7) times (m+1)! equals this for
all 4^{2m} index patterns, m = 1, 2, 3 (pairing1-3, with non-vacuity checks in pairingSamples). INPUT's Gaussian proof
is also correct (E|X|^{2m} = 2^m (m+1)! in R^4; second moments 2 eps_ac eps_bd). (2m-1)!! <= 2^m (m+1)! for all m:
CHECKED-Lean (oddFacBound, by induction). Isolated square (I:309-314): (l+1)^4 c^4 (l+1)^{-3} chi_l(U) chi_l(V)/(l+1)
= c^4 chi_l(U) chi_l(V), consistent with the displayed multipliers (e^{-j(j+2)a}/p)^4 per row.

**Center flips.** PROVED here: a walk shorter than n crosses a seam an even number of times; plaquettes have even
intersection parity, so the flip preserves the Wilson law and commutes with T; the log-likelihood change is
<= C n^3 e^{-cn} from the j >= n tail; four square roots double the log, giving 2 C n^3 e^{-cn} in D(a). The averaged
likelihood has zero matrix elements between unlike center characters; no sector leaves the trace.

**(10)-(14).** PROVED here. Each row meets one summand of J, so E(J S^+ b) <= B^{-2} * B * C (q/p)^8 ||b||^2, by (6),
convexity of the form under the flip average, and stationarity. The image of J S^+ lies in H_+ (fresh row gauge,
time average, flip average), so the spectral theorem gives ||(I - P_1 - P_R) J S^+|| <= C (q/p)^4 R^{-1/2}.
(14): flip term from the previous note; tensor tail ||(I - P_k)V||^2 <= 2 ||v||^2 ||v_{>k}||^2, int ||v||^2 dmu = H,
sum_{i>k} c_i <= (sum sqrt c_i)^2/k <= M(B/4)^2/k (decreasing order; M(B) >= 1); fast part rank <= k^2, so
HS <= k * op; and ||P_k U_0 (P_1 + P_R)||_HS^2 = ||P_k c||^2 + T_N <= 1 + T_N because the two ranges are orthogonal.
All are finite-lattice inequalities. (1) is not used.

**(15)-(17).** PROVED here. <c, W_E> = 1 and ||c|| = 1 give J^pair >= 1; contraction gives J^pair <= H. I(X;Z_E) <= F_E
by log-Jensen under the column m_E(., z), whose squared L^2(mu) norm is <= ||W_E(z)||^2. (16) by the coinwise mixture
k_a = p r + (1 - p) and the chain rule (revealing the mask). (17): the ratio J_{E+e}/J_E = E_omega int sqrt(Q_u(v,v)) dv,
Q_u(v,v) >= q_u(v)^2 from the positive tilted two-row form (2), both in [1/2, 3/2], and (x-1)/x <= log x <= x - 1;
multilinear differentiation in the inclusion probabilities sums the increments exactly (F_empty = 0).

**(18), (19), (21).** PROVED here, conditional on (1). With u = (C_Q + 1)V_L, k_L = e^{16u}, R_L = e^{48u}:
tensor term sqrt 2 e^{(3/2)C_Q V - 8u}, fast term C e^{16u - 24u} = C e^{-8u}; both <= C'' e^{-(13/2)C_Q V - 8V}.
Relative error in (21): 4 sqrt(2 eps_N) e^{2 C_Q V} <= C e^{-(5/4)C_Q V - 4V}. CHECKED-Lean (limitsAlgebra).
The step from L^1 distance eta of densities to affinity difference 4 sqrt eta (square roots within sqrt eta in L^2,
tensor squares within 2 sqrt eta, wiring exchange isometric) holds. A(a) >= A(0) = e^{-D(0)} >= e^{-2 C_Q (n/d)^3}
uses monotonicity and (1). (22) is then equivalent to the target, as INPUT says.

**(24)-(29), 8.3.** PROVED here. (27): chain rule for relative entropy with the same earlier outputs, chi-squared and
mean-value bound for densities in [1/2, 3/2], L^1 <= 2 sqrt(KL). (28) by averaging (27) over any pairing of times.
(29) by the contraction identity. Packing: if the sum exceeds sqrt r + 1/k then E dist(F, M)^2 > k^{-4} for every
r-dimensional M, so mass >= 3/(4k^4) lies outside any r balls of radius 1/(2k^2); grid cells of side 1/(2k^3) with
strips 1/(32k^9) remove mass <= 1/(8k^4); groups of mass in [kappa, 2 kappa), kappa = 1/(8 r k^4) >= 1/(8k^6) for
r <= k^2; r + 1 groups fit; separation 2g in F becomes g in rho by (28). All constants CHECKED-Lean
(packingBookkeeping). 8.3: rho <= (C/sqrt B)(sum_s ||d(A_s - A'_s)||^2)^{1/2}; whitened Lipschitz constant
C/sqrt(beta B); two separated events force variance >= kappa^2 g^2 = 1/(65536 k^30) (CHECKED-Lean). So N_sep(k) = 1
eventually at fixed k on (23).

**7.1 free comparator.** PROVED here. Pullback of (5) <= C d*d on transverse zero-mean variations (step sorting:
<= l^2 curls per walk, <= 6^l patterns, l^4 ||d xi||^2; identity term <= C(6 alpha)^h n^2 ||d xi||^2); dual bound;
precision >= beta (+) d*d; Gaussian Poincare gives Var(J S_E b) <= C (q/p)^8 ||b||^2/(beta B). Oscillator: with
E = e^omega, completing the square needs cosh - 1/(cosh + sinh) = sinh, i.e. (E^2 + 1) - 2 = E^2 - 1, and
2(cosh - 1) = (E - 1)^2/E (CHECKED-Lean: oscillatorAlgebra); Mehler eigenvalues e^{-j omega} give
M(s) = prod (1 - e^{-s omega_k})^{-2}. Thermal density: per log-series term 4 pi * 2/(m (2 pi m)^3) = 1/(pi^2 m^4);
single period 2 zeta(4)/pi^2 = pi^2/45; doubled-period cost (2 - 1/8) pi^2/45 = pi^2/24 (rational identities
CHECKED-Lean: thermalCoefficients; numeric guide in section 9). Scope, as INPUT states at I:418: this is the
transfer-trace cost of (23); INPUT does not identify it with the zero-noise affinity of the embedded rows (the map
A -> exp(iA) is not injective). The comparator is outside the SU(2) class: a scope test only.

**Curl failure (I:425).** PROVED here with my own quaternion encoding: the scalar part of (XA - AX)B with X = i,
A = c + s j, B = c + s k equals -2 s^2 as a polynomial identity (CHECKED-Lean: curlVariation; table check
quaternionTable). At s = 1 it is -2; at s = sin(theta) it is -2 sin^2(theta). The variation is a vertex gradient,
so it has zero ordinary curl. This is the failure of one method step (a curl comparison), not of a route.

## 3. Checks the brief names for F

| Check | Finding | Source |
|---|---|---|
| One fixed finite noise time | a is fixed once: q = e^{-3a} with q/p below an absolute threshold depending only on alpha (I:122-126). It does not move with the mesh, the volume or t. k_L, R_L are auxiliary cutoffs, fixed during refinement (I:319-323). | PROVED here |
| Fixed signal, not a signal tending to zero | (6), (10), (14), (17), (25) are at fixed q/p. The only vanishing-signal result in view is Pc's high-noise bound at q_B^8 = beta^{2+1/1024} B^{-3} (I:29); INPUT uses it as context only. | PROVED here; CITED Pc |
| Normalization of the positive part | D(a) = -log A(a) = int_a^inf d/dtau log A >= 0. I re-derived A(0) = M(2B)/M(B)^2 from the positive symmetric kernel T^{B/2} (four-wiring integral = Tr T^{2B}/(Tr T^B)^2), monotonicity of A in tau (A = E_{x,x'} BC(p_x, p_x')^2 and the Bhattacharyya coefficient grows under any channel), and D <= 2 I_{1/2} <= 2 I (Jensen A >= (E BC)^2, Sibson order 1/2 <= order 1). (B/n)^3 = (2B/n)^3/8 gives 2 Pi(t) - Pi(2t)/8. | PROVED here |
| Both upper limits, common construction | limsup_N at fixed L, t on the one matched run, then limsup_L, for every large fixed t; no re-extraction depending on the display (I:16-21). (14) is uniform in deterministic masks, so no sup-limit exchange (I:339). | PROVED here |
| Full trace | M = Tr (T/lambda_1)^s over all states; flip averaging removes cross terms only and deletes no sector (I:189). | PROVED here |
| Aspect ratios | n/d -> L, B/d -> t, (B/n)^3 -> (t/L)^3. Fixed-aspect and density statements are kept apart (I:362, I:429). | PROVED here |
| Matching | Used only through (1) (Bld (542), CITED, conditional). (6), (10), (14), (17), (25) do not use matching or beta. | CITED Bld:9023-9047 |
| Same-coupling cancellation | Only in D(0) = 2G(B) - G(2B), identical couplings on B and 2B (I:16). No other cancellation is used. | PROVED here |
| Dimension | Rows are 3-dimensional; walk counts C(j+1)^3, degree 6, (B/n)^3. Nothing proved uses space-time dimension four except through (1). | PROVED here |
| Order and uniformity of limits | N first at fixed L,t; then L; quantifier "every sufficiently large fixed t" kept in (22). Errors (18) are uniform in masks and independent of t and mesh. | PROVED here |

## 4. Reduction check (B0, O, N, C0 on the same class)

INPUT claims no strict reduction. It calls (22) an equivalent residual and (19), (26) one-way sufficient tests. I check
this against the brief's format.

- B0 (retained): the matched SU(2) Wilson family of Bld sections 67, 77-80, 256, 592 and (3459) with the Lemma 198
  witness; Pc-confirmed A(0) = e^{-D_B}, monotonicity, 0 <= D <= 2I (I re-derived these, section 3); the count (1)
  = Bld (542), CITED and not re-derived.
- O (old open input, row 2509): W:(45), limsup_L (t/L)^3 limsup_N R_{N,L,t}(a) = 0 for every large t. W:(43)-(45)
  make it equivalent to the target (W:538; Wc row 2505).
- N (new obligations, any one suffices): N1 = (22); N2 = limsup_L (t/L)^3 limsup_N log(1 + T_N(k_L,R_L)) = 0 for every
  large t; N3 = the same with log N_sep(k_L).
- C0: the target F of BRIEF-2512 lines 21-25.

| Implication | Status |
|---|---|
| B0 + O => C0 | HOLDS (O is equivalent to C0 by W:(43), CHECKED in row 2505) |
| B0 + N1 => C0 | HOLDS, conditional on (1) ((21) and monotonicity; re-derived) |
| B0 + N2 => C0 | HOLDS, conditional on (1) ((14)-(19); re-derived) |
| B0 + N3 => C0 | HOLDS, conditional on (1) ((25)-(29); re-derived) |
| O => N1 | HOLDS (both equivalent to C0) |
| O => N2, O => N3 | NOT SHOWN; INPUT says so (I:339, I:509) |
| N => O | HOLDS for N1, N2, N3 (each implies C0, which is equivalent to O) |

So N is at least as strong as O. There is no reduction, strict or otherwise. N1 is a reformulation of the target.
N2 and N3 are new sufficient conditions, possibly strictly stronger than the target (N2, N3 also bound the paired
sum V_p, second lines of (19) and (26), which can exceed D(a)). The trivial bounds T_N <= k_L^2 and N_sep <= k_L^2
give logarithms of order 32 u_L ~ L^3, so neither condition holds by counting alone (INPUT I:369 says this).

## 5. Controls

INPUT claims no step that discriminates a gap. It argues the opposite (I:7). Its proved estimates (6), (10), (14),
(17), (25) are finite-lattice statements; (6) concerns only the observation channel, so it holds for any row law.
The class-specific inputs are (1) and the identity D(0) = 2G(B) - G(2B) for the observed rows. The table says,
for each control, what is known about F and which hypothesis of INPUT's chain fails first. All rows are scope tests.

| Control | F on the control | First failing hypotheses of INPUT's SU(2) chain | Status |
|---|---|---|---|
| Maxwell (free transverse field (23)) | holds: D(a) -> 0 at fixed L,t (7.1) and N_sep = 1 (8.3); transfer doubled-period density pi^2/24 > 0, gapless | row law Gaussian, not Wilson; observation through the non-injective embedding A -> exp(iA); (1) replaced by the explicit product; A(0) = e^{-D_B} not claimed for the embedded rows | PROVED by INPUT, re-derived here |
| Weak 4D U(1) (Coulomb phase) | not tested by INPUT (I:411 says no compact U(1) theorem is used); expected to hold as for (23) (ARGUED, mine) | SU(2) pairing rule (7) and S^3 heat channel; matched family behind (1) | OPEN |
| Weak 5D SU(2) | not tested; INPUT's sufficient tests are not 4-dimensional in structure (walk counts, packing) | (1) and the matched family (Bld (2983)) have no 5D analogue; normalization would be (B/n)^4 | OPEN; the method is dimension-blind (ARGUED, mine) |
| Coexistence twins (balanced two-stiffness) | fixed-aspect cost >= c' (Pc:370-429, CHECKED by Claude Opus 5.5); density not determined; one fair bit gives at most 2 log 2 = o(L^3) | row law is not Wilson, so (1) and (10)'s operator would have to be rebuilt; balance on finite tori with the limiting weight not proved (I:429) | fixed aspect CHECKED (Pc); density OPEN |
| Spectator (decoupled extra sector) | F for the observed gauge rows is unchanged | D(0) = 2G(B) - G(2B) with the full trace fails: the rows no longer determine the transfer state space; the defect is the spectator's own doubled-period cost | ARGUED, mine |
| Thin slab | not covered | (1) needs every side >= Qd; contractibility of walks of length <= h (center flips, 3.2) fails across the thin side | OPEN |
| Matter with weak IR fixed point | not covered; gapless in the IR | pure-gauge Wilson specification of the row law and the full-trace identity fail (fermion states unobserved); no matched family for (1) | OPEN |

Conclusion of the controls: F is not a gap discriminator on any control where it can be evaluated. On (23) it holds
with no gap. In the record, W section 10 (W:580-608, CHECKED as T28 in Wc, row 2505) gives a gapped non-Wilson cell
model in which the fixed-noise normalized cost stays >= t^3[-log(1 - c(a,t))] > 0, so F fails there. At the level of
outside comparators F is therefore neither necessary nor sufficient for a gap. INPUT states the first half only.

## 6. Question selection (asserted advance Q)

What INPUT does (I:7, I:10, I:429-431, I:586): (a) it keeps the Clay statement and finds no inconsistency in it;
(b) it says that vanishing of the cost visible through one channel "could be a property of that channel even in a
gapless theory"; (c) for the gap it would ask which local excitations can be detected with controlled loss as the
regulator is removed, and whether their correlations decay in physical time at a common positive rate; (d) it keeps F
as "a meaningful test even without such a detection theorem" and works only on F.

The owner frame (BRIEF-2512 line 11) asks the author to judge the question, to say what is wrong and what to ask
instead, and to work on the better question, and on ours "only if it still earns its place".

Findings:
1. (a) is ARGUED by INPUT and needs no check beyond this: INPUT proposes no other formulation.
2. (b) HOLDS at scope-test level. On the gapless model (23) the fixed-noise cost vanishes at fixed box (7.1, 8.3;
   re-derived here), while the transfer's doubled-period density is pi^2/24 > 0. So "F implies a gap" fails on an
   outside comparator.
3. The converse is in the record and INPUT omits it. W section 10 (W:580-608, (48)), CHECKED as T28 in row 2505,
   is a row model outside the Wilson class with a simple top eigenvalue and physical gap 1 per cell
   (M(B) = (1 + e^{-B/d})^{L^3}) in which the normalized fixed-noise cost stays >= t^3[-log(1 - c(a,t))] > 0. So "a gap
   implies F" also fails on an outside comparator. Together: a proof of F would not move the gap, and a failure of
   F would not refute a gap, at least at comparator level. INPUT states only the first half.
4. (c) is stated in one sentence. It is not written as a statement on the matched class and INPUT does not work on it.
   Its only spectral content is the standard conditional fact of I:431 (exponential clustering on a dense family with
   a common rate excludes spectrum below that rate), which INPUT correctly says needs the construction and does not
   verify it. Status: OPEN, not formulated.
5. (d) is not supported by a stated consequence. INPUT says no detection or gap theorem follows (I:10, I:586).
   BRIEF-2512 line 29 says F "would not suffice for A or a mass gap"; Pc 3.10 (Pc:417-426) adds that F is not necessary
   for A (ARGUED there). What F would buy is the localization of the unresolved doubled-period cost in [0, tau_0]
   after the sides open (BRIEF-2512 line 29). On (23), F holds while the transfer cost keeps density pi^2/24, so the
   quantity that separates gapped from gapless models is not the part that F controls.

Verdict on Q: the critique (b) HOLDS; the selection is incomplete (finding 3); the alternative question is not
formulated (finding 4); whether line F keeps a place on the path to the goal is OPEN and is a plan decision.

## 7. Imported claims and unexamined dependencies

| Import | Where INPUT uses it | Scope check | Status here |
|---|---|---|---|
| (1) = second line of Bld (542), Bld:9032 | (18), (19), (21), (26) and the remark after (4) | (542) gives log M(t; L1,L2,L3) <= C_Q L1 L2 L3/d^3 for t, Lj >= Qd; INPUT uses L1 = L2 = L3 = n and s in {B/4, B/2, B} with t > 4Q (I:21). Scope matches. | CITED. Labelled PROVED in Bld; Pc:33 cites it and does not re-derive it. The one load-bearing unexamined dependency. |
| A(0) = e^{-D_B}, D(0) = 2G(B) - G(2B), monotonicity, 0 <= D <= 2I (Pc U1, U3) | I:23-29, (16), (21) | as used | re-derived here (section 3) |
| High-noise bound (Pc (A4)) | context only (I:29) | not used in a proof | not needed |
| One-face estimate Pc:277-283 | "Size in the Wilson law" (I:187) only | not used in a RESULT item | CITED (Pc, Claude Opus 5.5) |
| Heat series P:355-360, Pc:325-326 | 3.1 | k_a(g) = sum_l (l+1) e^{-l(l+2)a} U_l(Re g): Casimir l(l+2) and dimension l+1 of the spin-l/2 representation on the unit 3-sphere | re-derived here |
| Scalar vertex deletion P:370-377, Pc:329-335 | 3.1 (redone by INPUT in a formal algebra) | structure checked | checked at structural depth |
| Balanced comparison Pc:370-429; van Enter-Shlosman via P:442-455, Pc:377-410 | 7.2 only | fixed aspect only, as INPUT says | CITED (Pc), not re-derived; not used in a RESULT proof |
| force62.md:7-40 at 45d75281 | two wirings, simultaneous diffusion | hash 056aa12c...a62 matches; only the Pc-confirmed part is used | consistent |
| November release, Solution.lean:8-12, WilsonLattice.lean:20-57 | defines the class (construction statement, law, mesh) | hashes match INPUT's sources.log | consistent; not load-bearing in any proof |

Independence note. Pc (row 2499) and the earlier F check (row 2505) were written by Claude Opus 5.5, the same model as
this checker. Where INPUT's proofs use Pc, I re-derived the parts used (section 3). The balanced comparison and the
one-face estimate I did not re-derive; neither enters a RESULT item.

## 8. Classification, usable fragment, first obstruction, items for the lead

Classification (the four kinds the brief separates):
- Counterexample to the target: none. INPUT claims none; I found none.
- Proof error: one, in the text of the proof of (4) (I:107, the Hoelder step). Repaired here with the same constants.
  No conclusion of INPUT changes.
- Failure of one method: (i) a direct ordinary-curl bound on the nonabelian trace differential fails (I:425,
  re-derived), so the pullback step of the Gaussian proof does not carry over verbatim to SU(2); (ii) counting alone
  (T_N <= k_L^2, N_sep <= k_L^2) gives logarithms of order L^3, not density zero (I:369); (iii) local smallness of the
  mean diagonal of (5) gives no inverse spectral bound for (9) (I:369, ARGUED by INPUT; I agree it is not proved).
  From the record, not INPUT: W section 10 shows that the local estimates, a simple top eigenvalue and a bounded heat
  count do not imply F (T28, row 2505).
- Open step: (22), equivalent to the target. On the sufficient routes: N2 (subexponential T_N(k_L,R_L)) or
  N3 (subexponential N_sep(k_L)).

Exact usable fragment: the finite-lattice fixed-signal estimates (6) (any row law, any deterministic mask, absolute
constant), (10), (11), (14), (15)-(17), (25), (27)-(29); the rank bound (4) with the repaired proof; the implications
(19), (21), (26), conditional on Bld (542); the scope results on (23) (fixed-box loss, N_sep = 1, thermal transfer
density pi^2/24); the curl obstruction.

First remaining obstruction: (22). On the route INPUT ranks first, (26): a bound log N_sep(k_L) = o(L^3) for the
matched SU(2) Wilson law at fixed physical box, with k_L fixed during refinement. INPUT 8.3 (I:526) notes a sufficient
form: the variance of every 1-Lipschitz function of the trace lists (24) falls below 1/(65536 k^30) at each fixed box.
On (23) this came from the Gaussian precision bound. The record has no Wilson analogue: Pc's face moments do not give
it (I:526) and the direct curl comparison fails (I:425). ARGUED, mine: rho in (24) uses only closed walks of at most
about 4 log2 n lattice steps, physical length O(log d/d), so the missing estimate concerns short-distance observables of
the Wilson law at fixed physical volume, uniform in the mesh.

Spectral consequences, construction and (S): INPUT's only spectral statement is the conditional fact at I:431. INPUT
verifies neither the construction nor the short-distance clause (S); the release's matching theorem
(Solution.lean:8-12) is cited only to define the class (I:530). INPUT claims neither A nor B, so no witness
compatibility check arises.

Items for the lead (each with its test and scope):
1. Text repair of (4). Scope: the proof text at I:107 only. Action if INPUT lands: carry the corrected step of
   section 2.1. Test: the two-point example in section 2.1 (CHECKED-Lean).
2. Question selection omits the converse already in the record. Scope: line F as a step toward A and the gap; not a
   verdict on whether F is true, and not a verdict on (26) as a tool. Test for the plan decision: is there a statement
   X, written on the same matched class, with F + X => A (or F + X => a gap statement)? If there is none, a proof of F
   moves no Clay step, and a failure of F refutes no gap (section 6, findings 2-3).
3. No reduction. Scope: (19), (22), (26). N1 is the target restated; N2 and N3 are sufficient and may be strictly
   stronger. A later return that proves N2 or N3 proves F; one that only reformulates (22) has not moved the frontier
   (both W:(45) and (22) are equivalent to F).
4. One unexamined load-bearing dependency: Bld (542). Every conditional item of INPUT ((18), (19), (21), (26)) needs it.
   No check in the record re-derives it (Pc:33 cites it).

## 9. Lean and numerics

My own file, written from my derivations (no code taken from the author's files): ~/ym4d-lead/check-2513/work/Check2513.lean
(SHA-256 485162cacc196780bc2c3951d38f974ec6ca011b74c5a5671531b577e35e8217), toolchain pin leanprover/lean4:v4.36.0.
Run on the Mac mini in my own folder "(SSD)/lean-replay/check-2513/" with
nice -n 10 ~/.elan/bin/lean -j1 -M 4000 Check2513.lean, after memory_pressure showed "System-wide memory free percentage: 71%".
Core Lean only, no imports. Plain decide, omega, grind, simp and proof terms; no native_decide, no sorry.
Version line (verbatim):
Lean (version 4.36.0, arm64-apple-darwin24.6.0, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)

Run 4, exit status 0, full output (verbatim):
```
'Check2513.holderStepFails' depends on axioms: [propext, Quot.sound]
'Check2513.holderCorrected' does not depend on any axioms
'Check2513.affinityExponents' does not depend on any axioms
'Check2513.pairing1' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2513.pairing2' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2513.pairing3' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2513.pairingSamples' depends on axioms: [propext]
'Check2513.oddFacBound' depends on axioms: [propext, Quot.sound]
'Check2513.chebNorm' does not depend on any axioms
'Check2513.chebSample' does not depend on any axioms
'Check2513.limitsAlgebra' depends on axioms: [propext, Quot.sound]
'Check2513.thermalCoefficients' does not depend on any axioms
'Check2513.packingBookkeeping' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2513.quaternionTable' does not depend on any axioms
'Check2513.curlVariation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2513.oscillatorAlgebra' depends on axioms: [propext, Classical.choice, Quot.sound]
nice -n 10 ~/.elan/bin/lean -j1 -M 4000 Check2513.lean  8.95s user 0.21s system 99% cpu 9.181 total
```
16 theorems, each followed by #print axioms; only propext, Classical.choice and Quot.sound appear, or none.
Runs 1-3 failed on my own encoding errors and are kept in work/mini-run1.log to mini-run3.log: run 1 (a misapplied
Nat.pow_succ, an unknown lemma name, recursion depth in pairing2/3, a missing DecidableEq for the quaternion structure,
an ac-step in oddFacBound; the "sorryAx" in that log is Lean's error recovery for the failed theorems, not a sorry in
the source); run 3 (a doc comment placed before set_option). Run 2 passed on the file without pairingSamples.

What the theorems cover (finite facts the verdicts use):
holderStepFails, holderCorrected, affinityExponents: the false step of (4) and the exponents of its repair.
pairing1-3, pairingSamples, oddFacBound: rule (7) against Dirichlet moments of the 3-sphere, all index patterns m <= 3;
(2m-1)!! <= 2^m (m+1)!. chebNorm, chebSample: U_l coefficient norm <= 3^l for l <= 24 (the general case is the
one-line induction in section 2.1), U_3 and U_4 exactly. limitsAlgebra: exponents of (18) and (21).
thermalCoefficients: pi-power stripping 4*2 = 2^3, 2/90 = 1/45, (2 - 1/8) = 15/8, (15/8)/45 = (15/4)/90 = 1/24.
packingBookkeeping: the constants of 8.2 and 1/(65536 k^30). quaternionTable, curlVariation: the scalar part -2 s^2.
oscillatorAlgebra: the completing-the-square identities of 7.1.

Numeric guide (floating point; no proof role): work/num/thermal_guide.py (pure Python, nice; numpy absent, so no BLAS
in use), log work/num/thermal_guide.log. The normalized single-period free-field log product
2 h^3 sum_{k in Z^3 \ 0} -log(1 - e^{-2 pi h |k|}) and (15/8) times it, against pi^2/45 = 0.219325 and pi^2/24 = 0.411234:
```
h=0.200 K= 14 S=0.202523 pi^2/45=0.219325 (15/8)S=0.379731 pi^2/24=0.411234
h=0.100 K= 25 S=0.216001 pi^2/45=0.219325 (15/8)S=0.405003 pi^2/24=0.411234
h=0.050 K= 47 S=0.218737 pi^2/45=0.219325 (15/8)S=0.410132 pi^2/24=0.411234
```

## 10. Public work used, and provenance

Public work used in this check (standard results, used at textbook scope): Hoelder interpolation; the Schur product
theorem; the spectral theorem; Haar measure on SU(2) = unit 3-sphere and the uniform law of (|z|^2, |w|^2) on the
simplex (Beta moments); the character expansion of the SU(2) heat kernel (Casimir l(l+2), characters U_l, the
Chebyshev polynomials of the second kind); the Poincare inequality on the unit 3-sphere (first eigenvalue 3) and its
tensorization; the vertex-deletion form of the polymer expansion (Kotecky-Preiss type); data processing for the
Bhattacharyya coefficient; monotonicity in the order of Sibson's alpha-mutual information; Pinsker and Hellinger
bounds; the Gaussian Poincare (Brascamp-Lieb) inequality; Mehler's formula; the Stefan-Boltzmann law with
zeta(4) = pi^4/90. INPUT's public citations (OpenAI November 2026 release, force62.md, van Enter-Shlosman via P and Pc)
were checked only for hash and scope (section 7).

Provenance: checker Claude Opus 5.5 (claude-opus-5-5), max reasoning effort, as a subagent. INPUT's author is
gpt-6.3-astra (a different provider). Pc (row 2499) and the earlier F check (row 2505) are by Claude Opus 5.5, the same
model as this checker; see the independence note in section 7. No other agent was used. I edited no repository and
committed, pushed or posted nothing. Files written: this file; ~/ym4d-lead/check-2513/work/ (Check2513.lean,
lean-toolchain, mini-*.log, num/thermal_guide.py, num/thermal_guide.log); on the Mac mini, my folder
"(SSD)/lean-replay/check-2513/" (the Lean file, toolchain pin, run, status, memory and version logs).

## 11. Verdict

| Asserted advance | Verdict |
|---|---|
| Q question selection | critique HOLDS (scope test, (23)); incomplete: omits W section 10 / T28, a gapped model where F fails; alternative question not formulated; whether F keeps a place: OPEN (plan decision) |
| (2), (3) | HOLDS |
| (4) | HOLDS; proof text at I:107 has a false Hoelder step, repaired with the same constants |
| (6), (8), series of 3.1 | HOLDS |
| (7) | HOLDS |
| center flips | HOLDS |
| (10)-(14) | HOLDS |
| (15)-(17) | HOLDS |
| (18), (19) | HOLDS conditional on Bld (542); the input (subexponential T_N) is OPEN |
| (20), (21) | HOLDS conditional on Bld (542) |
| (22) | OPEN; equivalent to the target (no reduction) |
| free field 7.1, 8.3, pi^2/24 | HOLDS (scope test only) |
| curl failure | HOLDS |
| balanced comparison 7.2 | HOLDS at the cited fixed-aspect scope (Pc) |
| (24)-(29) | HOLDS; (26) conditional on Bld (542); the input (subexponential N_sep) is OPEN |
| target F | OPEN; no counterexample |

First unproved step: (22), that is, one fixed a with limsup_L (t/L)^3 limsup_N D^rem(a) = 0 for every sufficiently
large fixed t; by (21) this is F itself. On INPUT's preferred route, the first unproved estimate is
log N_sep(k_L) = o(L^3) for the matched SU(2) Wilson law at fixed physical box.

RESULT: HOLDS (re-derived here, finite facts in my own Lean file, 16 theorems, standard axioms only): (2), (3), (4) after repair of one false Hoelder step in its proof text (I:107; same constants, no conclusion changes), (6)-(8) with the trace series, (7), the center-flip average, (10)-(14), (15)-(17), (25), (27)-(29), the free-field scope results (fixed-box loss, N_sep = 1, thermal transfer density pi^2/24) and the curl obstruction; conditional on the unexamined Bld (542): (18), (19), (21), (26). FAILS: no asserted advance of INPUT; one displayed proof step (I:107) is false and is repaired; no counterexample to F is given in INPUT or found here. OPEN: the target F; (22) is equivalent to F and the sufficient conditions of (19) and (26) are at least as strong as F, so there is no reduction; question selection: its critique holds, it omits the record's gapped model where F fails (W section 10, row 2505 T28), and whether F keeps a place toward the gap is a plan decision. FIRST UNPROVED STEP: (22), one fixed noise time with limsup_L (t/L)^3 limsup_N D^rem(a) = 0 for every sufficiently large fixed t (equivalently F); on INPUT's preferred route, log N_sep(k_L) = o(L^3) for the matched SU(2) Wilson law.
