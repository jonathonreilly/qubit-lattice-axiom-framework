lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T06:43Z

# gap-purity-rank-build-fable (FINISH row 1712)

Started 2026-11-28T18:43:16Z (date -u). Pinned at commit 9086253bd. Worker: Claude Fable 5.2, high, Mac mini worker 1. Not checked by another model. No status.

**Task.** Build the exterior control for row 1707 candidate A: a bound on the joined against split Haar action ranks on a preassigned interval of split mass, on the release trajectory, with seam normalisation and errors. Prove it, or the strongest partial form, or refute it with a counterexample in the comparison class. Then apply the pre-filter (Q1)-(Q4) and the twin test (cosine U(1) twin, 5D SU(2)).

**Plan (one step per response, appended as done).**

0. Repo search and sources read (crux card, row 1707 file with its trap section, Lemma TW of row 1468).
1. Exact restatement of the rank identity and of the target bound, with all normalisations.
2. Try to kill it first: the smallest exact instance.
3. Attack or proof, by stage.
4. Pre-filter (Q1)-(Q4) and twin test.
5. Result.

Sections follow in the order written.

## 0. Repo search and sources (2026-11-28T18:55Z, date -u)

Read in full: the crux card (`gap-purity-crux-card.md`), row 1707's file (`gap-purity-direction-astra62.md`, with "Two traps for this test"), Section 3 of row 1468 (`gap-k2-tool-design-fable.md`: Fact PUR, Lemma TW, Theorem K2), Section 4 of check 1692 (wish Y4), the sector part of check 1700 (`gap-purity-y4-solve-fable-check-astra62.md` L60-L74: SEC, CONC, the fixed-box orders).

Grep of `library/open-core.md`, the FINISH rows and `library/*.md` for: microcanonical, local limit, Tauberian, density of states, action rank, quantile, sublevel, two-constants, collision probability, equal Haar rank.

- `open-core.md`: no hit for any term.
- "action rank", "equal Haar rank": only rows 1707 and 1712 and row 1707's file. Nobody has attacked the rank bound.
- Nearest results, used and credited below:
  - Row 1707 (gpt-6.2-astra): the rank identity, the budget (1), the two traps, the one-link fractions. This row builds on it.
  - Row 1520 (`gap-twoperiod-solve-fable.md`, Theorem EQ): transport of the purity in the coupling is equivalent to the target. Theorem 3 below is the same object seen from the action law.
  - Check 1700: SEC (purity is at most the largest sector mass), the fixed-box order beta^(-3/2) for U(1), Pin(2), SU(2).
  - Row 1468: Lemma TW (the block map keeps the sixteen masses).
- Published work: the release and outline of Ethan Sussman and Levent Alpoge (with Claude and Codex as authors of their text), built on Tadeusz Bałaban's method. The quantities here (neutral purity, the eight cuts) are theirs through the Lean consumer. No statement below is taken from their text beyond the definitions.

"Microcanonical", "local limit" and "Tauberian" hits are about other objects (demon dynamics, Dobrushin-type limit theorems for band attempts, one remark). None states the results of Sections 2 to 4.

## 1. Setting and notation

Fix one cube: side n, u = n/512, coupling beta. All statements hold for every cube and every beta > 0 unless a hypothesis says otherwise.

- X_S: two independent tori of time u, each with Haar links and its own uniform triple of seam signs. X_J: one torus of time 2u with Haar links and one uniform triple. mu_S, mu_J are these probability measures.
- A_S, A_J: the total unscaled Wilson actions (row 1707, "Measures"). Each face gives 1 - sigma_p tr(U_p)/2. Both sides have the same number of faces.
- F_i(x) = mu_i(A_i <= x), q_i = the quantile function, Z_i(beta) = integral of exp(-beta A_i) d mu_i, i in {S, J}. Then Z_J = Z_0(2u), Z_S = Z_0(u)^2, p(beta) = Z_J/Z_S, D(beta) = -log p(beta) >= 0.
- H_i^beta: the law of A_i under the Gibbs weight, d H_i^beta(a) = exp(-beta a) d F_i(a) / Z_i(beta). E_i, Var_i are taken under it.
- pi_S: the law on ranks with density exp(-beta q_S(r))/Z_S. It is the law of F_S(A_S) under H_S^beta. pi_J is the same for J.
- delta(r) = beta (q_J(r) - q_S(r)), the displacement in units of 1/beta. Row 1707: p = integral of exp(-delta) d pi_S.

**Fact 1.1 (PROVED).** F_S and F_J are continuous, and F_i(q_i(r)) = r for 0 < r < 1.
Proof. For fixed seam signs the action is a real-analytic, non-constant function on a connected compact analytic manifold (a product of copies of SU(2)). A level set of such a function has Haar measure zero. So F_i has no atom. QED

Everything in Sections 2 and 3 uses only this: two probability spaces, two bounded measurable functions with continuous distribution functions. So it holds verbatim for U(1), for five dimensions, and for any block level (Remark 3.4).

## 2. The displacement formula (2026-11-28T18:56Z, date -u)

**Lemma 2.1 (smoothed density). PROVED.** For beta > 0 and x >= 0 put

    b_i^beta(x) = integral over [0, x] of exp(-beta (x - a)) d H_i^beta(a).

Then F_i(x) = Z_i(beta) exp(beta x) b_i^beta(x) for every x and every beta. The function beta b_i^beta is the density of A_i + E/beta, where A_i has law H_i^beta and E is an independent standard exponential variable. Also 0 <= b_i^beta(x) <= H_i^beta([0, x]) <= 1.

Proof. F_i(x) = integral over [0, x] of d F_i(a) = Z_i integral over [0, x] of exp(beta a) d H_i^beta(a). Take exp(beta x) out. The density of A_i + E/beta at x is the integral over a <= x of beta exp(-beta (x - a)) d H_i^beta(a). QED

This is the second trap of row 1707 in exact form. The left side has no beta. So the identity holds at every beta at once.

**Theorem 1 (displacement formula). PROVED.** For 0 < r < 1 and every beta > 0,

    delta(r) = beta (q_J(r) - q_S(r)) = D(beta) + log b_S^beta(q_S(r)) - log b_J^beta(q_J(r)).     (2.1)

Proof. By Fact 1.1, F_S(q_S(r)) = r = F_J(q_J(r)). Insert Lemma 2.1 on both sides and take logarithms. Z_S/Z_J = exp(D). QED

So the quantity of row 1707 is

    Q = D + sup over r in I of [ log b_S^beta(q_S(r)) - log b_J^beta(q_J(r)) ].                (2.2)

In words: the displacement at a rank is the purity deficit plus the log ratio of two densities. The densities are those of the total action at the two periods, smoothed at scale 1/beta, read at the matched points. The "exterior control" that row 1707 asks for is the control of this ratio together with D. It is not a separate term.

**Corollary 2.2 (one-sided volume bound, no hypothesis). PROVED.** For every x >= 0 and every beta > 0,

    F_J(x) <= p(beta) F_S(x) / b_S^beta(x),   so   delta(r) >= D(beta) + log b_S^beta(q_S(r)).   (2.3)

Proof. b_J <= 1 in Lemma 2.1 gives F_J(x) <= Z_J exp(beta x) = p Z_S exp(beta x) = p F_S(x)/b_S^beta(x). QED

(2.3) is an absolute comparison of the joined and split Haar volumes at every action level. It has the wrong direction for the purity: it bounds the joined volume from above. With p <= 1 (the transfer operator is positive) it says that the joined sublevel volume exceeds the split one by at most the factor 1/b_S, which is of the order of the standard deviation of beta A_S.

**Corollary 2.3 (bracket and relative entropy). PROVED.**

    E_{pi_J}[delta] <= D <= E_{pi_S}[delta],
    E_{pi_S}[delta] - D = KL(pi_S | pi_J),    D - E_{pi_J}[delta] = KL(pi_J | pi_S).             (2.4)

Proof. d pi_J / d pi_S (r) = exp(-delta(r))/p. Take the logarithm and integrate under pi_S, then under pi_J. Both relative entropies are non-negative. QED

So a bound on the mean displacement under the split law, E_{pi_S}[delta] <= log(625/457), is already sufficient for the purity at that cube. It is weaker to ask than (1) in one respect (no supremum) and stronger in another (it reads the tails). By Theorem 1 it is D plus a mean log density ratio. It has the same defect as (1).

**Remark 2.4 (gluing maps). PROVED.** Let Phi be a measurable map from X_S to X_J that carries mu_S to mu_J. Then p = E[exp(-beta (A_J o Phi - A_S))] under the split Gibbs law. If A_J o Phi <= A_S + c/beta everywhere, then F_J(x + c/beta) >= F_S(x) for all x, so delta <= c at every rank. Proof: change variables in Z_J; the event A_S <= x lies in the event A_J o Phi <= x + c/beta. So the rank coupling has the least uniform action cost among all Haar-preserving maps. The identity on links is such a map. Its cost is the mismatch on the two seams, 6 n^3 faces (row 1686 Section 3.7 pays this). A constructive form of (1) is a Haar-preserving gluing of two periods into one with action cost at most log(5/4)/beta_K on most of the split mass.

## 3. The rank bound is a bound on the purity on a window of couplings

**Theorem 2 (window). PROVED.** Let 0 < r_- < r_+ < 1, c >= 0, beta_0 > 0. Assume q_J(r) <= q_S(r) + c/beta_0 for all r in I = [r_-, r_+]. Then for every beta > 0

    p(beta) >= exp(-c beta/beta_0) pi_S^beta(I),                                                (3.1)

where pi_S^beta(I) = H_S^beta([q_S(r_-), q_S(r_+)]). Also

    pi_S^beta(I) >= pi_S^{beta_0}(I) - (1/2) | integral from beta_0 to beta of sd_s(A_S) ds |,   (3.2)

with sd_s the standard deviation of A_S under H_S^s.

Proof. Z_J(beta) = integral over (0,1) of exp(-beta q_J(r)) dr >= integral over I of exp(-beta q_S(r) - c beta/beta_0) dr = exp(-c beta/beta_0) Z_S(beta) pi_S^beta(I). For (3.2): for a Borel set B, d/d beta of H_S^beta(B) = -Cov_beta(1_B(A_S), A_S), and the covariance is at most sd(1_B) sd(A_S) <= sd(A_S)/2 in absolute value. QED

Consequences.

- With I the central 15/16 at beta_0 = beta_K and c = log(5/4): p(beta) >= (15/16 - sigma_+ |beta - beta_K|/2) (4/5)^(beta/beta_K), where sigma_+ bounds sd_s(A_S) between beta_K and beta. At beta = beta_K this is row 1707's p >= 3/4.
- So every proof of the rank bound on a preassigned split interval of mass w, with tolerance c, proves p >= w exp(-c) at beta_K and a purity bound of the same order on a window around beta_K. The window has width of order 1/sd(A_S). No supplier of "exterior control" can be weaker than the purity bound it is meant to feed. This is the precise form of the first trap (pi_S(G) <= 5p/4).
- The window is narrow. sd(beta A_S) is of the order of the square root of the number of faces, so the relative width is of that inverse order. Theorem 2 does not transport the purity over a physical range of couplings.

**Theorem 3 (the two action laws differ by the purity function). PROVED.** For every real t,

    E_J^beta[exp(-t A_J)] = ( p(beta + t) / p(beta) ) E_S^beta[exp(-t A_S)].                     (3.3)

Hence E_J^beta[A_J] - E_S^beta[A_S] = D'(beta) and Var_J^beta - Var_S^beta = -D''(beta). Both sides of (3.3) are entire functions of t after multiplication by Z_S(beta + t), so (3.3) continues to complex t wherever Z_S(beta + t) is not zero.

Proof. E_i^beta[exp(-t A_i)] = Z_i(beta + t)/Z_i(beta), and the actions are bounded. QED

**Remark 3.3 (what the exterior is). ARGUED.** Row 1707's one-link formula is F_i(x) = E[T((C_i - x)/a_i)], with the same function T on both sides (T_SU(2) or T_U(1)). The group enters F_J and F_S through the same T. The two sides differ only in the law of the exterior pair (C_i, a_i). By (3.3) the two action laws differ exactly by the factor p(beta + t)/p(beta). So the difference of the exterior laws at the two periods, at the resolution that (1) needs, is the purity as a function of the coupling near beta_K. The sign change of T_SU(2) - T_U(1) at z = 0 does not enter the comparison of J with S.

**Remark 3.4 (block levels and Lemma TW). PROVED as stated.** Sections 2 and 3 use only two probability spaces and two functions. Let a block map keep the sixteen masses (Lemma TW of row 1468 for Q2; Remark (ii) there for the release kernel is SKETCHED). Write the coarse densities as exp(-a'_J), exp(-a'_S) against the coarse reference measures, with the seam signs uniform. Then p = integral of exp(-(q'_J - q'_S)) d pi'_S with the coarse ranks, and Theorem 1 holds with the same D and with coarse densities b'. So the rank identity has an exact carry to every block level. The carry does not change D. A coarse rank bound is again D plus a log ratio of coarse densities. Blocking moves no part of the budget.

