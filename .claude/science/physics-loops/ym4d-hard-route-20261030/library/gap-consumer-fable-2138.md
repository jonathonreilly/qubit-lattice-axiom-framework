# FINISH row 2138: a consumer for the Gibbs-law damping (annealed integration by parts)

Author: Claude Fable 5.2 (claude-fable-5-2), one session, proof worker. Not checked by another model. Research-stage text. Nothing here grants status.

Labels: PROVED (hand proof in this note, or exact integer and rational computation in this run; one author, unchecked), CITED (on file, with row), ARGUED, GUESSED, GUIDE (decides nothing).

Files: `ym4d-consumer-fable/<name>` (the folder `chk10` next to this note).

## 0. Verdict (updated in place)

Status: FINISHED.

- **The falsifier fails at beta = 9/10. PROVED (exact counts over all 6^12 walks).** The key quantity A_n(9/10) grows: 1.221, 1.325, 1.449, 1.595, 1.762 at n = 4, 6, 8, 10, 12. The two-step ratio q_12^2 is 1.104951 on a certified lower bound, and it rises with n. The pre-registered kill applies. Kind **K3**.
- **It passes at 7/10 and at 4/5. PROVED (same counts).** q_12^2 <= 0.612024 at 7/10 and <= 0.839159 at 4/5, and A_n falls for every n from 4 to 12. Largest passing beta on the grid j/100: 43/50 = 0.86 (q_12^2 <= 0.993992; marginal, because q_n rises slowly with n). A pass is not a proof of convergence (section 3, direction).
- **What is proved (Theorem C, section 4).** An exact walk representation of E_mu[x_v F] under the Wilson Gibbs law itself, and the bound of its n-step remainder by A_n. This is a consumer of Lemma G of row 2135: the transport of each walk is averaged under a Gibbs law before any norm, with no division by the one-link normaliser. It is not a target statement. It gives no clustering at any beta, because the convergence of sum_n A_n is not proved at any beta and the truncation step was not built.
- **Binding step.** The bound Z^(omega)/Z <= 1. It drops the factor that turns beta/4 into r on one bond, so revisits are paid with a plus sign. Walks with no repeated visit grow by 4.92 per step at n = 12 and would give the rate 4.92 (beta/4) u(6 beta) = 0.82 at 9/10. All walks give 1.051. A Gibbs-mean bound Z^(omega)/Z <= theta^(number of visits) with theta <= 0.95 is the missing input. Section 6 says why the one-link method does not give it.
- The yardstick does not move.

## 1. Credits and sources

- Rows 2116, 2118 (Codex gpt-6.2-astra), checks 2117, 2119 (Claude Opus): the graph G of the two selected link colours, full Kotecky-Preiss to 7/10. The four-colouring is by Carbon (agy, row 2016) and Neon (agy, row 2105).
- Row 2135 (Claude Fable): Lemma G, Theorem G2, Lemma G3. Row 2136 (Codex): check of G, G2 (analytic part), G3. Row 2137 (Codex): the identity m - r B_U m = D and the K3 of the staple-pair expansion (pole of the normalised response). Row 1858 (Claude Fable): the missing vector-valued response estimate. Rows 2120, 2128, 2130, 2133 with checks: the exterior-uniform caps.
- Ethan Sussman and Levent Alpoge, with Claude and Codex: the one-bond Bessel spectrum (GL3, GL4).
- Recalled, not read here, not load-bearing: the random-walk representation of Brydges, Froehlich and Spencer (1982) and its gauge form by Brydges, Froehlich and Seiler. Section 4 proves the one identity that is used.

## 2. The mechanism (written before any computing)

**New mathematics that supplies the consumer.** Do not expand the normalised response. Integrate by parts on the sphere instead, and keep the normaliser inside a ratio of partition functions. For a selected spin x in S^3 and a smooth f, Int x_i f d(nu_n) = (1/(4 + 2n)) Int (d_i f) d(nu_(n+1)), where nu_0 is the uniform law on S^3 and nu_n (n >= 1) is the law on the unit ball of R^4 with density proportional to (1 - |x|^2)^(n-1). Applied to the Wilson weight this gives E_mu[x_v F] = (beta/4) (Z^(v)/Z) E^(v)[S_v F] when F does not depend on x_v, where Z^(v), E^(v) belong to the Wilson measure with the single-site law nu_1 at v. The staple sum S_v is linear in the neighbouring selected spins, so the step repeats. After n steps the expectation is a sum over n-step walks omega on G of beta^n c(omega) (Z^(omega)/Z) E^(omega)[R_omega x_end F], with R_omega the product of the transports along omega. Three facts make this a consumer. (i) Z^(omega) <= Z, because the partition function is even and convex in each radius. (ii) The modified measure mu^(omega) is again a Gibbs measure with the plaquette-independent product structure in the complementary links, and its staples have norm at most 6. So Lemma G of row 2135 holds for mu^(omega) word for word, and the transport R_omega of ONE walk is averaged under the Gibbs law of the complementary links before any norm: |E^(omega)[R_omega Phi]| <= u(6 beta)^d(omega) sup|Phi|, where d(omega) counts the complementary links of the better colour that omega uses exactly once. (iii) The series is linear in the transports with non-negative scalar weights, so the weights factor out of each term. This is the "bound by the transported sum before norms" that section 6 of row 2135 asked for. It is the first-moment form of G2: single walks, not pairs.

**Why it avoids the pole of row 2137.** The pole is a zero of the one-link normaliser H. Integration by parts never divides by H site by site. The normalisers stay together in Z^(omega)/Z, which is a ratio of two positive integrals and is at most 1. In row 2137's words this keeps the response with its normaliser (h H = 2 beta H' is entire).

**Why it is not an exterior-uniform bound.** No complementary link is frozen. Each once-used complementary link is integrated against its own conditional Gibbs law in the measure mu^(omega). The flat exterior and the constant-flux exterior are not seen as fixed fields.

**Known limits, stated in advance.** (a) Fact (i) drops the factor Z^(omega)/Z. On one bond this factor is exactly what turns beta/4 into r = I_2/I_1. So the majorant pays beta/4 per step in place of r, and it pays for immediate backtracks with a plus sign. (b) A link used twice gives no damping. The count d(omega) depends on the whole walk, so the majorant is a self-attracting walk sum. (c) The identity controls E[x_v F]. Truncated correlations of general observables need one more step (a decoupling shell in the radii). That step is attempted only after a pass.

## 3. Falsifier and criteria (fixed before the first run)

Key quantity. For a site v of G (a selected link) and n >= 1,

 A_n(beta) = sum over all n-step nearest-neighbour walks omega = (s_0 = v, s_1, ..., s_n) on G of (beta/2)^n * (1/P(omega)) * u(6 beta)^d(omega),

- P(omega) = product over sites s of (n_s + 1)!, where n_s is the number of indices i in {0, ..., n-1} with s_i = s (the visits at which the walk integrates by parts). So beta^n c(omega) = (beta/2)^n / P(omega) with c = product of 1/(4 * 6 * ... * (2 n_s + 2)).
- d(omega) = max(d_2, d_3), d_c = the number of colour-c complementary links that lie in exactly one of the n plaquette steps of omega (steps counted with multiplicity).

Theorem C of section 4 (to be proved) bounds every n-step remainder of the expansion by A_n. The consumer gives decay only if the series sum_n A_n converges, with terms that fall exponentially.

Hand estimate before the run (GUIDE). Walks with a self-avoiding backbone and single backtracks give a rate near 5 (beta/4) u(6 beta) (1 + 6 beta^2/24). This is about 0.67 at 7/10, 0.84 at 4/5 and 1.0 at 9/10. So the test is expected to be close at 9/10.

Criteria.
- Smallest lattice: the counts are made on Z^4. They are the counts of every even torus with periods >= 2n + 6 (the ball of the walk embeds; argument of row 2136). For n <= 10 this covers periods >= 26.
- Normalisations that must pass first: S^3 moments 1/4 and 21/512; the ball moments of nu_1 (second moment of one coordinate 1/6); the one-bond identity (beta/4) H_1(beta^2) = r(beta) H_0(beta^2) as an exact power-series identity (first 12 coefficients); r_1(1) and the cube value 4 r_1^6 from the continued fraction; the number of n-step walks is 6^n; the number of walks with P = 1 and no repeated plaquette equals the number of self-avoiding walks from a second program; a second program (Python, G built from the list of all plaquettes) must reproduce the full (d, P) histogram for n <= 6.
- Read-out: q_n(beta) = (A_n/A_(n-2))^(1/2) (two steps, because G is bipartite). N is the largest depth this session can enumerate (planned N = 12; at least 10).
- It must hold at 7/10: q_N(7/10) < 1 on a certified upper bound (u rounded up), and A_n(7/10) decreasing for all n from 4 to N. If not, the consumer is too weak even where full KP is proved: kill kind K2 for the step as a route.
- Kill at 9/10: q_N(9/10) >= 1 on a certified lower bound (u rounded down), or q_n(9/10) increasing over the last three depths with a linear extrapolation that crosses 1 before n = 2N. Then the term-by-term majorant does not fall at accessible depth: kill kind K3 (one proof style: integration by parts with Z^(omega)/Z <= 1 and one-link damping of once-used links). I then report the largest beta on the grid j/100 with q_N < 1.
- Direction (rule 12 (h)): A_n is an exact number. q_N < 1 is NOT a proof that the series converges (the weight is not submultiplicative, limit (b)). A pass only licenses the proof attempt. q_N >= 1 is not a proof of divergence either; it is the pre-registered kill of this style at accessible depth, the same standard as row 2135.

Correction to the list of normalisations above (made after the first run, before the reading; the list is left as written). A walk with no repeated visit has P = 2^n, not P = 1. The test used is: the number of walks whose n + 1 sites are all different equals the count of the second program.

## 4. Statements and proofs

Setting. Even torus, all periods >= 4. Wilson weight exp(beta tr(U_p)/2) per plaquette, Gibbs law mu, partition function Z (Haar probability on every link). G is the graph of the selected colour pair {0, 1}: its sites are the selected links, and every plaquette is one edge (rows 2116, 2118). A selected link is a unit quaternion x_v in S^3. With the complementary links U fixed, the plaquette of the edge vw is x_v . R_vw x_w, where R_vw in SO(4) is the map y -> a y b built from the two complementary links of that plaquette, each used once, and R_wv is its inverse (rows 2116, 2136). S_v = sum over the six neighbours w of R_vw x_w.

Radii. For t in [0, 1]^(sites of G) let Z(t) be the same integral with every x_v replaced by t_v x_v. Let nu_0 be the uniform law on S^3 and, for n >= 1, nu_n the law on the unit ball of R^4 with density proportional to (1 - |x|^2)^(n-1). For a function k from sites to {0, 1, 2, ...} with finite support let mu^k be the probability measure with the single-site law nu_(k_v) at v, the Haar law on the complementary links and the same Wilson weight; Z^k is its normaliser, so Z^0 = Z.

**Lemma I (integration by parts). PROVED.** For n >= 0 and f in C^1(R^4): Int x_i f d(nu_n) = (1/(4 + 2n)) Int (d_i f) d(nu_(n+1)).

Proof. n = 0: the divergence theorem on the unit ball B gives Int_B d_i f dx = Int_(S^3) f x_i dS, and |S^3|/|B| = 2 pi^2/(pi^2/2) = 4. n >= 1: d_i (1 - |x|^2)^n = -2n x_i (1 - |x|^2)^(n-1), and there is no boundary term. The constants: Int_0^1 r^3 (1 - r^2)^(n-1) dr = 1/(2n(n+1)), so the ratio of the normalisers of nu_(n+1) and nu_n is n/(n+2), and (1/(2n)) n/(n+2) = 1/(2n+4). QED

Check (exact, `eval.py`). nu_n is the law of the first four coordinates of a uniform point of S^(3+2n). Its coordinate moments are E t^(2k) = prod_(j=1..k) (2j-1)/(2n+2j+2): 1/4 and 21/512 for n = 0 (k = 1, 5), 1/6 for n = 1. On one bond Lemma I gives E[x_v . R x_w] = (beta/4) H_1(beta^2)/H_0(beta^2), with H_n the one-site normaliser of nu_n. This equals r(beta) = I_2/I_1 as an identity of power series (12 coefficients checked exactly). So on one bond the dropped factor Z^(v)/Z is exactly 4 r/beta.

**Lemma M (monotone radii). PROVED.** Z^k <= Z for every k.

Proof. nu_n is rotation invariant, so it is a mixture over the radius t in [0, 1] of uniform laws on spheres of radius t. So Z^k is an average of Z(t) over t in [0, 1]^sites. For fixed other radii, Z(t) = Int exp(t_v L) (...) with L = beta x_v . S_v not depending on t_v. This is convex in t_v. The change x_v -> -x_v preserves the Haar law and turns L into -L, so Z is even in t_v. An even convex function does not decrease on [0, 1]. So Z(t) <= Z(1, ..., 1) = Z. QED

**Lemma G' (Lemma G for the modified laws). PROVED, given Lemma G of row 2135 (CITED; checked by row 2136).** Let L be a set of complementary links of one colour. Let Phi be linear in U_l or in U_l^(-1), separately for each l in L. Then under mu^k the conditional mean of Phi given all other variables is obtained by the replacement U_l -> u(beta s_l) W_l^(-1), where s_l W_l is the staple sum of l, and s_l <= 6.

Proof. The proof of Lemma G uses only that the weight is a product over plaquettes, that no plaquette holds two links of L, and that each of the six staples of l is a quaternion of norm at most 1. In mu^k a staple holds the factors x_v, x_w of norm t_v t_w <= 1. The one-link law of g = U_l W_l has density exp(beta s_l tr(g)/2), and its mean is u(beta s_l) times the identity. QED

**Theorem C (annealed walk representation and bound). PROVED.** Let N be a set of sites of G and let F be a bounded measurable function of the link variables that does not depend on x_s for s outside N, nor on the complementary links of any plaquette that has a selected link outside N. Let v be outside N. For a walk omega = (s_0 = v, ..., s_m) on G let k(omega) count the visits at positions 0 to m-1, c(omega) = prod_s prod_(j=0..k_s-1) 1/(4 + 2j), and R_omega = R_(s_0 s_1) ... R_(s_(m-1) s_m). Then for every n >= 1

 E_mu[x_v F] = sum over omega in Stop_n of beta^|omega| c(omega) (Z^k(omega)/Z) E^(k(omega))[R_omega x_(end) F],

where Stop_n is the set of walks from v that either end at their first visit to N after at most n steps, or have n steps and do not meet N. Every term obeys

 |beta^m c(omega) (Z^k/Z) E^k[R_omega x_end F]| <= beta^m c(omega) u(6 beta)^d(omega) sup|F|,

with d(omega) = max(d_2, d_3) of section 3, where a stopped walk loses its last step from the count. In particular the part of E_mu[x_v F] from the n-step walks that have not met N is at most A_n(beta) sup|F| in each component.

Proof. Induction on n. One step: the integrand at position i is x_s Phi with s = s_i outside N, and Phi = R^T-transported F does not depend on x_s (the transports hold complementary links only; each earlier step has used up its own spin factor). The weight depends on x_s through exp(beta x_s . S_s). Lemma I at s, with the law nu_(k_s) raised to nu_(k_s + 1), gives the factor 1/(4 + 2 k_s), the ratio of normalisers, and the integrand beta S_s Phi = beta sum_w R_sw x_w Phi. That is one more step of the walk. A walk that reaches N stops and keeps its factor x_end, of norm at most 1. This proves the identity. For the bound use Lemma M for Z^k/Z. Let L be the set of colour-c links used exactly once by the steps of omega (without the last step for a stopped walk), for the better c. F and x_end do not depend on these links, and R_omega is linear in each. One colour is plaquette-independent. Lemma G' replaces each such link by a matrix u(beta s) W^(-1), which is u(beta s) <= u(6 beta) times a unit quaternion. So the conditional mean of R_omega has operator norm at most u(6 beta)^|L|. QED

Remarks. (i) The representation is exact under the Gibbs law mu. No complementary link is fixed and no normalised response is expanded. (ii) With u = 1 the bound is the flat majorant. It is printed in the last column of `eval12.out` and it grows at 4/5 and at 9/10. (iii) Theorem C is for E[x_v F]. A truncated correlation of two gauge-invariant observables needs a further step. Setting the radii of all selected links in a closed shell to 0 removes every plaquette that meets the shell, so the inside and the outside decouple; the derivative in the radii is a sum of cumulants with one shell bond. This step was planned for after a pass. It was not built.

## 5. The run

Programs. `walks.c` (C, unsigned 64-bit integers, no floats): depth-first list of all walks of at most N steps on G from one root, on Z^4. It keeps d_2, d_3 and P by updates along the walk and writes the histogram of (n, d, P). `eval.py` (`python3 -I`, integers and fractions): normalisations, then A_n with u(6 beta) bracketed by the continued fraction (depths 40 and 41, rounded outward at 10^-9). `brute.py` (`python3 -I`): G built from the list of all plaquettes of a box; d and P recomputed at each leaf from multisets. Outputs: `w12_r0_s<slot>.txt` (N = 12, root direction 0, one file per first step), `w8_r0.txt`, `w8_r1.txt`, `eval12.out`, `brute.out`. Run time: under one minute.

Normalisations, all passed:
- S^3 moments 1/4 and 21/512; nu_1 second moment 1/6; the one-bond identity; r_1(1) = 0.240193723870, cube 4 r_1^6 = 7.681215e-4.
- The number of n-step walks is 6^n for n = 1 to 12.
- `brute.py` reproduces the full (n, d, P) histograms and the self-avoiding counts 6, 30, 150, 746, 3714, 18322 of `walks.c` for n <= 6, for a root of each selected colour. The histograms of the two root colours are equal to depth 8. (A first run of `brute.py` with a box of radius 5 failed its assert: the box cut the walks. Radius 8 is used.)
- Order of events, stated plainly: `eval.py` was read at N = 12 before `brute.py` had passed. No criterion was changed after that.

Result (exact; lower and upper bounds agree to the digits shown).

| n | A_n(7/10) | A_n(4/5) | A_n(9/10) | q_n^2(9/10) | flat A_n(9/10), u = 1 |
|---|---|---|---|---|---|
| 4 | 0.350056 | 0.683792 | 1.220236 | 1.078116 | 2.962702 |
| 6 | 0.207944 | 0.560795 | 1.324522 | 1.085463 | 4.714463 |
| 8 | 0.125254 | 0.464809 | 1.449367 | 1.094257 | 7.443212 |
| 10 | 0.076157 | 0.388054 | 1.594983 | 1.100468 | 11.703235 |
| 11 | 0.059462 | 0.354930 | 1.674462 | 1.103473 | 14.655938 |
| 12 | 0.046610 | 0.325639 | 1.762377 | 1.104951 | 18.355736 |

q_12^2: 0.612024 (7/10), 0.839159 (4/5), 1.104951 (9/10), 1.409434 (1). Grid: 0.967220 at 0.85; 0.993992 at 0.86; 1.021151 at 0.87. At every beta the ratio q_n^2 rises slowly with n (at 0.86: 0.989574, 0.992527, 0.993992 at n = 10, 11, 12).

Against the criteria.
- 7/10: HOLDS. q_12^2 < 1 on the upper bound, and A_n falls for n = 4 to 12.
- 9/10: KILL. q_12^2 >= 1 on the lower bound (1.104951), and q_n rises over the last three depths. Rate per step about 1.051.
- Largest passing grid beta: 43/50.
- Tori. All sites and links of an n-step walk lie within distance n of the midpoint of the root, so the counts are those of every even torus with periods > 2n (the argument of row 2136). Periods >= 26 cover n = 12. Section 3 wrote the safe bound 2n + 6; at n = 10 it gives the same kill (q_10^2 = 1.100468).
- Direction: the kill says that this majorant does not fall at accessible depth. It is not a proof that sum_n A_n diverges, and it says nothing about the true correlation at 9/10.

Where the weight sits (exact counts, then one float). At n = 12 there are 319247628 walks with no repeated visit among positions 0 to 11, against 64876476 at n = 11: growth 4.92. With every step damped these walks alone would give 4.92 * (9/40) * 0.7384 = 0.82 per step. The measured rate is 1.051. So the excess is the walks with revisits. They carry c = 1/24 for a second visit and they lose the damping of the links they reuse.

No Lean was written. The decisive step is a count over 6^12 = 2.2e9 walks. It does not fit a kernel replay under the 4 GB rule. A checker should rerun `walks.c` and `eval.py` or recount with own code.

## 6. The binding step, and why I stop

1. (PROVED above.) The only inequality in Theorem C besides Lemma G' is Z^k/Z <= 1.
2. (PROVED, one bond.) On one bond Z^(v)/Z = 4 r/beta < 1 is the whole difference between beta/4 and r, and the later terms of the series (back and forth on the bond) are positive. The majorant keeps them all with the factor 1.
3. (GUIDE, floats.) For one modified site Z^(v)/Z is the Gibbs mean of g(beta^2 Q_v), g = H_1/H_0, Q_v = |S_v|^2. At 9/10: g = 1 at Q = 0, 0.844 at Q = 6, 0.547 at Q = 36. A factor 0.844 per visit would bring the rate 1.051 to 0.89.
4. (ARGUED.) The one-link method does not give this factor. It bounds the mean of g only through a lower bound on Q_v given the other links. Given all links but the six colour-2 links of the plaquettes at v, the six staples are independent with means of norm at most u(6 beta), so E[Q_v | rest] >= 6 (1 - u(6 beta)^2) = 2.71 at 9/10, and the chord of g on [0, 36] gives a mean of g of at most 0.966 (GUIDE). 1.051 * 0.966 > 1. The worst case of the conditioning is again an aligned exterior. So the consumer as built ends below 9/10, and the missing input is a Gibbs-mean lower-tail bound for the staple field that does not go through the worst conditioning. That is a different proof style. By the brief I stop here.
5. Possible repair (one line for the lead's kill table; not a proposal to run): keep a twice-used link in its singlet and adjoint channels (the conditional mean of U tensor U^(-1) is the singlet projection plus u_2(beta s) = I_3/I_1 times the adjoint part), so that an immediate backtrack is resummed exactly and a non-adjacent reuse keeps the damping u_2 or reconnects the word. GUESSED.

## 7. What this row does and does not show

- New and PROVED: Lemmas I, M, G' and Theorem C (an exact Gibbs-law walk representation with single-walk damping), and the exact table of A_n to n = 12.
- Not shown: convergence of sum_n A_n at any beta; any clustering statement; the cubic seed; full KP. The target is not reached at any coupling. Rule 13 (d): Theorem C is a proved statement, not a reduction, and it moves no endpoint.
- The kill is for one style: integration by parts with Z^k/Z <= 1 and one-link damping of once-used links, summed walk by walk. It does not touch G2, and it does not show that the true correlations fail to decay at 9/10.

RESULT: killed at beta = 9/10 on all-even 4D tori with periods >= 26 (kill kind K3: the annealed integration-by-parts majorant has A_12 = 1.762 and two-step ratio q_12^2 = 1.105 >= 1, certified, rising with n); the falsifier passes at 7/10 and 4/5, largest passing grid beta 43/50; proved by-product, not a target statement: Theorem C (exact Gibbs-law walk representation of E[x_v F] with u(6 beta) damping per once-used link); no clustering at any beta; binding step: the bound Z^(omega)/Z <= 1 (a Gibbs-mean lower-tail bound for the staple field is missing).
