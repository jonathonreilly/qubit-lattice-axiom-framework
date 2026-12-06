# FINISH row 2135: an annealed (Gibbs-law) estimate for the transported kernel at beta = 1

Author: Claude Fable 5.2 (claude-fable-5-2), one session, proof worker. Not checked by another model. Research-stage text. Nothing here grants status.

Labels: PROVED (hand proof in this note or exact integer and rational computation in this run; one author, unchecked), CITED (on file, with row), ARGUED, GUESSED, GUIDE (floats; decides nothing).

Files: `ym4d-annealed-fable/<name>` (the folder `chk9` next to this note). Decisive arithmetic: integers in C (64-bit unsigned, no floats), then `python3 -I` with `fractions`.

## 0. Verdict (updated in place)

Status: FINISHED.

- **The falsifier fails at beta = 1. PROVED (exact counts).** The key quantity Theta_k(1) is 3.689, 3.725, 3.555, 3.343, 3.150, 2.994, 2.876 at k = 4 to 10 (adjacent first arc; certified lower bounds, all >= 1). It falls by about 4 percent per step and the fall slows. The pre-registered kill applies.
- **It passes at 7/10 and at 4/5, and up to 9/10. PROVED.** Theta_10(7/10) <= 0.0611, Theta_10(4/5) <= 0.2636, Theta_10(9/10) <= 0.9405. At 91/100 no k <= 10 passes (1.0584 at k = 10).
- **What is proved (Theorem G2).** For 0 < beta <= 9/10, under the Wilson Gibbs law itself, on every even torus with periods >= 26, the 10-step transported kernel of rows 2116/2128 contracts in mean: E_mu sum_g ||T_fg||_HS r(beta)^10 < 1 for every arc f. No density input and no Haar law is used. This is row 2128's Lemma T with the true law, on a shorter range of beta. It is not a target statement: it gives no rooted activity bound and no clustering.
- **Binding steps.** (B1) The one-link conditional mean gives a perimeter-type factor u(6 beta) = 0.7627 per freshly used link at beta = 1. Pairs of walks that overlap in part carry most of the weight, and this factor is too weak for them at k <= 10. (B2) No consumer: the step from a Gibbs-mean kernel bound to a rooted activity bound or to clustering is not built. Section 6 says exactly where it stops.
- Kill kind: **K3** (one proof style: one-link conditional damping of the relaxed transported kernel). Largest passing beta of the falsifier: 9/10 on the grid j/100. The yardstick does not move.


## 1. Credits and sources

- Rows 2116, 2118 (Codex gpt-6.2-astra), checks 2117, 2119 (Claude Opus): the graph G of the two selected link colours, the form chi_k(g_v A_p g_w^(-1) B_p), full Kotecky-Preiss to 7/10. The four-colouring is by Carbon (agy, row 2016) and Neon (agy, row 2105).
- Row 2120 (Codex): rate 5 of the relaxed signed walk series. Row 2128 (Claude Fable), check 2129 (Codex): Lemma L (rate 5 is volume-uniform), Lemma T (Haar-mean contraction of the k-step kernel at beta = 1, k = 9, 10, 11). Row 2130 (Codex), check 2132 (Claude Opus): the constant-flux exterior, 1 <= Z(U) <= Z_0. Row 2133 (Claude Fable), check 2134 (Codex): polygon rate >= 4.4522 in the flat exterior. Row 2127 (Claude Fable): Lemma N and Remark N2. Row 2131 (Codex gpt-6-luna): reading note on random environments.
- Ethan Sussman and Levent Alpoge, with Claude and Codex: the one-bond Bessel spectrum and the abstract Kotecky-Preiss theorem (GL3, GL4).
- Skeleton sections 0a and 0b (`library/gap-crux-skeleton-combined.md`) were read. S2 binds: a quantity that sees only normalised wall-response data cannot give the cubic exit.

## 2. The mechanism (written before any computing)

**New mathematics that controls the Gibbs average.** Every plaquette holds exactly one link of each of the four colours. So two links of one colour never share a plaquette. More generally, call a set L of links *plaquette-independent* if no plaquette holds two of them. Under the Wilson Gibbs law mu on any torus, conditional on all links outside L, the links of L are independent, and the law of one link l is the explicit one-link law with density proportional to exp(beta s_l x) with respect to Haar, where s_l W_l is the sum of the six staples of l (s_l in [0, 6], W_l in SU(2)) and x = tr(U_l W_l)/2. Its matrix mean is E[U_l | rest] = u(beta s_l) W_l^(-1), with u(a) = I_2(a)/I_1(a) < 1. This is the DLR equation for a product conditional law. It is exact for the Gibbs law itself. Therefore a Gibbs expectation of any function that is linear in each link of L can be taken in two steps: first the exact conditional mean, which replaces each such link by a matrix of operator norm at most u(6 beta) < 1, then any norm. The average is over the actual Gibbs law, and it is taken before the absolute value.

**Why it is not one of the ruled-out mechanisms.**
- It is not the Haar average. The outer law is mu. Unequal-mark pairs of walks do not drop out; each is only damped.
- It is not a bound uniform in the complementary links. The flat exterior and the constant-flux exterior are not seen as fixed fields: each used complementary link of L is integrated against its own conditional Gibbs law, and a one-link Gibbs law is never a point mass. The worst case is taken only over the *other* links, inside the scalar u(beta s_l) <= u(6 beta).
- It needs no density input. No bound of Z(U)/Z_W on a subdomain is used (row 2127's Lemma N needs one). The only input is the one-link conditional law, which is explicit.
- Known limit, stated in advance: the damping u(6 beta) per link is of perimeter type. It is 0.763 at beta = 1 (GUIDE value; certified below). A full proof needs area-type smallness. So the first test is whether this damping alone already gives a Gibbs-mean contraction of the transported kernel (Lemma T of row 2128 with the Gibbs law in place of the Haar law). The second step, from a Gibbs-mean contraction to a rooted activity bound or to clustering, is attempted only after a pass.

## 3. Falsifier and criteria (fixed before the first run)

Key quantity. For an arc f of G and k >= 1 let T_fg(U) be the fg block of B_U^k (sum of the transports R_p over k-step non-backtracking arc paths p from f to g; notation of row 2128, section 8.3). For an ordered pair (p, q) of such paths with the same end arc let m(l) be the number of the 2k plaquette steps of p and q whose plaquette holds the complementary link l. For c in {2, 3} (the two complementary colours of the pair {0, 1}) let d_c(p, q) be the number of colour-c links with m(l) = 1, and d = max(d_2, d_3). Put

 Theta_k(beta, f) = r(beta)^k * sum over g of sqrt( 4 * sum over (p, q) of u(6 beta)^d(p,q) ).

Claim to be proved (Lemma G2, section 4): on every torus with even periods >= 2k + 4 and for the Wilson Gibbs law mu at beta, E_mu sum_g ||T_fg||_HS r^k <= Theta_k(beta, f).

Known before the run (hand estimate, GUIDE): d <= 2k, so Theta_k >= (12/5) (5 r u)^k. At beta = 1 this floor is about 2.4 * 0.916^k, which is >= 0.99 for k <= 10. So a pass at beta = 1 needs k >= 11 at least.

Criteria.
- Smallest lattice: the counts are made on Z^4; they are the counts of every even torus with periods >= 2k + 4 (the ball of radius k + 1 embeds).
- Normalisations that must pass first: S^3 second moment 1/4 and tenth moment 21/512; r_1(1) and the cube value 4 r_1^6 from the continued fraction; sum over g of the number of paths = 5^k; the count of pairs with all m(l) even must reproduce row 2128's equal-mark totals 689 (k = 4), 21481 and 21513 (k = 6), 5299765 and 5323077 (k = 9); a second program (Python, other neighbour code) must reproduce the full d-histogram at k <= 5.
- PASS at beta: some k <= K has Theta_k(beta, f) < 1 for both classes of first arc (adjacent, parallel), by exact rational comparison with r and u replaced by certified rational upper bounds and the square roots rounded up. K is the largest k that this session can enumerate (planned K = 10; 11 if the run time allows).
- It must pass at beta = 7/10. If it does not, the step is too weak even where full KP is proved: kill kind K2 for the step as a route (the lemma itself stays true).
- Kill at beta = 1: Theta_k(1, f) >= 1 for every k <= K, on a certified LOWER bound (r, u rounded down, roots rounded down). Then the one-colour damping style fails at accessible depth at beta = 1: kill kind K3 (one proof style), and I report the largest beta on the grid j/100 that passes.
- A pass at beta = 1 would prove only the Gibbs-mean kernel bound. It is not the target. The target needs section 6.

## 4. Statements and proofs

Setting. Even torus, all periods >= 4 (larger where stated). Wilson weight exp(beta tr(U_p)/2) per plaquette, Gibbs law mu. Colours of links as in row 2116. G is the graph of the selected pair {0, 1}; the complementary colours are 2 and 3. u(a) = I_2(a)/I_1(a), r(beta) = u(beta) = r_1.

**Lemma G (one-link conditional damping). PROVED.** Let L be a plaquette-independent set of links. Let F be a function of the link variables that is linear in the matrix U_l (or in U_l^(-1)) for each l in L, separately. Then E_mu[F | links outside L] is obtained from F by the replacement U_l -> u(beta s_l) W_l^(-1) (and U_l^(-1) -> u(beta s_l) W_l) for every l in L, where s_l W_l is the staple sum of l, s_l in [0, 6], W_l in SU(2). In particular, if F is a product of traces of words in the links and their inverses, and each l in L occurs exactly once in all the words together, then

 |E_mu F| <= 2^(number of traces) * u(6 beta)^|L|.

The same holds for the conditional expectation given any set D of links with D disjoint from L, uniformly in the values of the links of D.

Proof. The action is a sum over plaquettes. No plaquette holds two links of L. So, with the other links fixed, the density of (U_l), l in L, with respect to product Haar measure is a product over l of exp(beta * (1/2) tr(U_l s_l W_l)) up to a constant: the sum of the six plaquette traces that hold l is (1/2) tr(U_l times the staple sum), and a sum of at most six elements of SU(2) is s W with 0 <= s <= 6 and W in SU(2) (a sum of unit quaternions). For one link put g = U_l W_l and x = tr(g)/2. The law of g has the class-function density exp(a x), a = beta s_l, so E[g] commutes with SU(2) and E[g] = E[x] times the identity. E[x] = (d/da) log Int exp(a x) dg = (d/da) log(2 I_1(a)/a) = I_2(a)/I_1(a). Hence E[U_l] = u(a) W_l^(-1). For the inverse, U^(-1) = tr(U) 1 - U is linear in U, and E[g^(-1)] = E[x] 1 as well. Linearity in each l and independence give the replacement rule. u is increasing (its derivative is the variance of x), so every replaced matrix has operator norm <= u(6 beta). The other matrices in the words are unitary, and |tr(M_1 ... M_n)| <= 2 times the product of the operator norms. Conditioning on D first changes nothing in the argument, because the links of D are among the fixed ones. QED

Normalisation (exact, `theta.py`): the S^3 moments 1/4 and 21/512; the continued-fraction bracket of I_2/I_1 agrees with the ratio of the S^3 moment series of x exp(a x) and exp(a x) at a = 1, 21/5, 6 to 10^-20. u(6) = 0.762726...

Remark (the Haar case). If mu is replaced by product Haar measure, the same proof gives the factor 0 in place of u: that is the centre-parity rule of rows 2118/2128 in the "used once" case. So Lemma G is the Gibbs form of that rule: the Gibbs law does not kill a once-used link, it damps it by at most u(6 beta).

**Theorem G2 (Gibbs-mean bound for the transported kernel). PROVED, given the trace identity of row 2128 section 8.3 (CITED, checked by row 2129).** With Theta_k as in section 3, on every even torus with periods >= 2k + 6 and every arc f,

 E_mu sum_g ||T_fg(U)||_HS r(beta)^k <= Theta_k(beta, f).

Proof. E_mu ||T_fg||_HS <= (E_mu ||T_fg||_HS^2)^(1/2), and ||T_fg||_HS^2 = sum over ordered pairs (p, q) of Tr(R_p^T R_q) = tr(a_p^(-1) a_q) tr(b_q b_p^(-1)) (row 2128). Each plaquette step puts its two complementary links once each into the words (one in the a-word and one in the b-word for a parallel step; both in one word for an adjacent step, row 2116). So a complementary link l occurs m(l) times in the four words. Take L = the colour-c links with m(l) = 1, for the better c. One colour is plaquette-independent. Lemma G gives |E_mu Tr(R_p^T R_q)| <= 4 u(6 beta)^d(p,q). The counts on Z^4 are those of the torus when the ball of the k-step paths embeds. QED

Two notes on section 3, which is left as written. (i) It says periods >= 2k + 4; I use 2k + 6 here as the safe embedding bound (not optimised). (ii) It says d <= 2k; in fact d <= 2k - 2, because two paths with the same end arc share their last plaquette. The floor (12/5)(5 r u)^k stays a valid lower bound.

Monotonicity (PROVED, one line). Theta_k(beta, f) is a sum of square roots of polynomials with non-negative integer coefficients in u, times r^k. r(beta) and u(6 beta) increase with beta (the derivative of I_2/I_1 is a variance). So a pass at one beta is a pass at every smaller beta.

**Lemma G3 (regeneration by conditioning). PROVED.** Let h_0, ..., h_n be arcs, and let D_i be the set of complementary links of the plaquettes of all k-step paths from h_(i-1) to h_i. Then

 E_mu prod_(i=1..n) ||T_(h_(i-1) h_i)||_HS <= prod_(i=1..n) 2 ( sum over pairs (p, q) from h_(i-1) to h_i of u(6 beta)^(d_i(p,q)) )^(1/2),

where d_i counts, for the better colour, the links with m(l) = 1 that are not in D_1, ..., D_(i-1).

Proof. The first n - 1 factors are functions of the links of D_1, ..., D_(n-1). Condition on these links. By the last sentence of Lemma G the conditional second moment of the n-th factor is at most 4 times the stated sum, uniformly in the conditioning. Use conditional Cauchy-Schwarz for the n-th factor and induct. QED

Reading of G3. Under the Gibbs law there is no independence between blocks, and plain Cauchy-Schwarz handles two factors only. G3 replaces independence: a block keeps its full damping when its links are new, and loses it exactly on links that earlier blocks used. A walk that stays in one region loses all damping. That is the Gibbs form of row 2128's Lemma L (rate 5 for the relaxed kernel), and it cannot be avoided for the relaxed kernel.

## 5. The run

Programs. `pairs.c` (C, unsigned 64-bit integers, no floats): for one first arc and one k it lists all 5^k paths, groups them by end arc, and for every ordered pair in a group counts d_2, d_3 by merging the sorted link lists. Output: per end arc the path count N, the equal-mark count Zeq, and the histogram H[d]. `theta.py` (`python3 -I`, integers and fractions): brackets of r and u from the continued fraction R_i = a/(2i + 2 + a R_(i+1)), rounded outward to 12 digits; square roots rounded outward at 10^-8. `brute.py` (`python3 -I`): a second construction of G (all plaquettes of a box, one edge each) and a direct pair count with multisets. Outputs: `theta.out`, `brute.out`, `h_<k>_<slot>.txt` (slot 0: adjacent first arc; slot 4: parallel).

Normalisations, all passed before the reading:
- S^3 moments 1/4 and 21/512; one-link mean against the moment series; r_1(1) = 0.240193723870..., cube 4 r_1^6 = 7.6812e-4.
- Sum of N over end arcs = 5^k for every file; sum of H = N^2 for every end arc.
- Equal-mark totals: 689, 689 (k = 4); 21481, 21513 (k = 6); 5299765, 5323077 (k = 9); 37293593, 37508217 (k = 10). These are row 2128's numbers, from different code. The Haar part 2 S_k r^k recomputed from Zeq is 0.986470, 0.972564 (k = 9) and 0.694392, 0.685330 (k = 10): row 2128's Lemma T values.
- `brute.py` reproduces the full per-arc (N, Zeq, H) multisets of `pairs.c` at k = 4, 5 for both classes.
- End-arc counts 419, 2672, 10189, 17456, 28094 (adjacent, k = 4, 6, 8, 9, 10) equal row 2128's.

Symmetry. Two classes of first arc (adjacent, parallel): CITED from row 2116, checked to k = 7 by row 2128. One arc of each class was run.

Result. Theta_lo and Theta_hi agree to the six digits shown.

| k | Theta_k(7/10) adj; par | Theta_k(4/5) adj; par | Theta_k(1) adj; par | Haar part at 1 (row 2128) | floor (12/5)(5 r u)^k at 1 |
|---|---|---|---|---|---|
| 4 | 0.932722; 0.926453 | 1.569701; 1.560142 | 3.688616; 3.669917 | 3.430495 | 1.689710 |
| 5 | 0.644054; 0.635604 | 1.251073; 1.236365 | 3.724949; 3.689267 | 3.103985 | 1.547792 |
| 6 | 0.411695; 0.407526 | 0.930319; 0.922142 | 3.554812; 3.530682 | 2.512759 | 1.417793 |
| 7 | 0.255442; 0.253353 | 0.675745; 0.671155 | 3.343099; 3.326840 | 1.906376 | 1.298712 |
| 8 | 0.157346; 0.156424 | 0.489353; 0.487121 | 3.149706; 3.140595 | 1.387842 | 1.189634 |
| 9 | 0.097454; 0.097047 | 0.357032; 0.355958 | 2.993686; 2.988887 | 0.986470 | 1.089716 |
| 10 | 0.061072; 0.060892 | 0.263581; 0.263078 | 2.875920; 2.873819 | 0.694392 | 0.998191 |

Grid (max over the two classes, best k <= 10): 0.5086 at 0.85; 0.9404 at 0.90; 1.0584 at 0.91; 1.6734 at 0.95; 2.8759 at 1.

Against the criteria.
- 7/10: PASS (already at k = 4).
- 4/5: PASS (from k = 6).
- 1: FAIL at every k <= 10 on certified lower bounds. KILL as pre-registered. Kind K3.
- Largest passing grid beta: 9/10 (k = 10).
- Direction (rule 12 (h)): Theta_hi is an upper bound of a Gibbs mean, so a pass is a proof of Theorem G2's conclusion at that beta. A fail proves only that this bound is not below 1; it says nothing about the true Gibbs mean at beta = 1.

Where the weight sits at beta = 1 (GUIDE, floats on the exact histogram at k = 8): the pair weight sum over d of H[d] u^d is spread over d = 3 to 14 (the largest shares at d = 4, 8, 6, 10, in that order, 11 to 17 percent each); pairs with d = 0 give 14 percent. So neither the Haar part nor the fully fresh pairs carry the bound. Partly overlapping pairs do, and for them u = 0.763 per link is not enough. The successive ratios of Theta_k(1) are 1.010, 0.954, 0.940, 0.942, 0.950, 0.961: the fall slows.

Why no larger k. The pair count grows by a factor near 20 per step (1.9e10 ordered pairs at k = 10, 3.9e11 at k = 11). k = 11 was within reach (hours) and was not run: by the ratios above it cannot pass. ARGUED, not proved: Theta_k(1) does not tend to 0, because H[0] >= Zeq and the equal-mark counts grow at rate 5 (row 2128, Lemma L).

No Lean was written. The decisive step is a count over 1.9e10 pairs; it does not fit a kernel replay under the 4 GB rule. A checker should rerun `pairs.c` and `theta.py` or recount with its own code; the per-arc histograms are on file.

## 6. The second step (from a Gibbs-mean kernel bound to the target): where it stops

This was to be attempted after a pass at beta = 1. The pass did not come. I record what I tried on paper, because it fixes the binding step B2. Nothing here is a result.

1. (ARGUED.) In the two-colour expansion Z = E_Haar[Z_sel(U)] of rows 2116/2118 the Gibbs law of the complementary links never appears. The complementary links are integrated against Haar measure, and for Haar the factor of Lemma G is 0. So in that expansion Lemma G is the parity rule already used to reach 7/10. The Gibbs law enters only in an argument that keeps part of the field as a Gibbs background.
2. (ARGUED.) Such an argument needs, for a fixed exterior U, a bound of the selected-link covariance by the *transported sum* T(U) before norms. Row 2116's bound (1) and Simon-type inequalities bound it by the sum of norms, which is the flat exterior. The exact random-walk form of the compact O(4) model has positive scalar weights z_U(omega) that depend on U (recalled: Brydges, Froehlich and Spencer; not read here, not used). The transports enter linearly, but z_U does not factor out of the Gibbs mean. This is row 1858's missing vector-valued block-response estimate. Lemma G does not supply it.
3. (PROVED, small.) Products of kernel norms under mu are controlled by G3. So the missing piece is not independence between blocks. It is item 2.
4. (ARGUED.) A full-field route exists in outline: the heat-bath sweep over the four colours is a product kernel at each colour step, mu is stationary, and Lemma G is exactly one sweep step on linear observables. A sup-norm contraction of the sweep on a space of loop networks reduces to the worst case (all traces at their maximum) and fails; an L^2(mu) contraction needs near-orthogonality of neighbouring networks, which is an area-type bound. Lemma G gives only the factor u^2 = 0.58 against a diagonal of 1/4. Not built; no claim.

## 7. What this row does and does not show

- New and PROVED: Lemma G, Theorem G2 with the table (Gibbs-mean contraction of the k-step relaxed kernel for beta <= 9/10, k = 10; for beta <= 4/5 from k = 6), Lemma G3.
- Not shown: any rooted activity bound, any clustering statement, the cubic seed, at any beta. The target is not reached at any coupling.
- The kill is for one style. It does not show that the Gibbs mean of the kernel fails to contract at beta = 1. Row 2128's Haar value (0.694 at k = 10) and the present Gibbs bound (2.876) bracket nothing: the first is for another law, the second is an upper bound.
- Rule 13 (d): Theorem G2 is a proved statement, not a reduction. It has no consumer, so it moves no endpoint.
- Possible repair (one line, for the lead's kill table; not a proposal to run): replace u(6 beta) by a factor that uses the one-link law twice (the staple sum of a fresh link is itself a sum of six terms with damped means; the tangent bound of the concave map s^2 -> u(beta s) gives 0.713 in place of 0.763 at beta = 1 for an isolated link, GUIDE). By the table this still leaves the partly overlapping pairs above 1 at k <= 10 (GUESSED). The binding step for the target is B2 in any case.

RESULT: killed at beta = 1 on even tori (kill kind K3: the one-link conditional-damping bound Theta_k(1) >= 2.87 for all k <= 10, falsifier passes up to beta = 9/10 only); proved by-product, not a target statement: Gibbs-mean contraction of the 10-step transported kernel for beta <= 9/10 on even tori with periods >= 26; no rooted activity bound or clustering at any beta; binding step: no consumer for a Gibbs-mean kernel bound (the vector-valued response estimate of row 1858).
