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

## 4. The converse: purity plus bulk regularity gives the rank bound (2026-11-28T18:57Z, date -u)

Theorem 2 says that the rank bound contains the purity. This section proves the other direction as an implication. Its hypotheses are regularity statements for the total action in the bulk. None of them reads the group or the dimension.

Fix beta. Put m = E_S^beta[A_S], g_i = beta b_i^beta (the density of A_i + E/beta, Lemma 2.1), and chi_i(tau) = E_i^beta[exp(i tau (A_i - m))]. Fix numbers sigma > 0, t_0 >= 1, lambda >= 2, and put T = t_0/sigma, Y = lambda T.

- **(H1) flat purity on a real window.** | p(beta + s)/p(beta) - 1 | <= eps < 1 for all real s with |s| <= Y.
- **(H2) split variance.** Var of A_S under H_S^(beta + s) is at most sigma^2 for all real |s| <= Y. Then log E_S^beta[exp(-s (A_S - m))] <= sigma^2 s^2/2 there (Taylor: the function vanishes with its first derivative at s = 0).
- **(H3) high frequencies.** For i = S and i = J: the integral over |tau| > T of |chi_i(tau)| (1 + tau^2/beta^2)^(-1/2) d tau is at most eta/sigma.
- **(H4) split density from below.** g_S(x) >= kappa/sigma for x in an interval [x_-, x_+].

Put omega_0 = 1 - (4/pi) arctan(1/lambda) and M = (2 + eps) exp(lambda^2 t_0^2/2). For c >= 0 put

    theta(c) = (1/(pi kappa)) [ t_0 eps^omega_0 M^(1 - omega_0) + 2 eta + t_0^2 c/(2 sigma beta) ].

**Theorem 4 (converse). PROVED as an implication from (H1) to (H4); the two-constants theorem is CITED (Nevanlinna; the maximum principle for subharmonic functions bounded above).** For every x in [x_-, x_+] and every c >= 0,

    F_J(x + c/beta) >= p(beta) exp(c) (1 - theta(c)) F_S(x).                                    (4.1)

So if theta(c) < 1 and c >= D(beta) + log(1/(1 - theta(c))), then delta(r) <= c for every rank r with q_S(r) in [x_-, x_+].

Proof.

Step 1. Put phi(t) = E_J^beta[exp(-t (A_J - m))] - E_S^beta[exp(-t (A_S - m))]. It is entire, because the actions are bounded. For real |s| <= Y, (3.3) gives phi(s) = (p(beta + s)/p(beta) - 1) E_S^beta[exp(-s (A_S - m))], so |phi(s)| <= eps exp(sigma^2 s^2/2) by (H1), (H2). For t = s + i tau with |t| <= Y, |phi(t)| <= E_J^beta[exp(-s (A_J - m))] + E_S^beta[exp(-s (A_S - m))] = (1 + p(beta + s)/p(beta)) E_S^beta[exp(-s (A_S - m))] <= (2 + eps) exp(sigma^2 s^2/2).

Step 2. The function v(t) = log |phi(t)| - (sigma^2/2) Re(t^2) is subharmonic, and Re(t^2) = s^2 - tau^2. By Step 1, v <= log eps on the real segment [-Y, Y], and v <= log(2 + eps) + sigma^2 tau^2/2 <= log M on the disc |t| <= Y (sigma Y = lambda t_0). In the upper half disc the harmonic measure of the diameter is omega(t) = 1 - (2/pi) arg((Y + t)/(Y - t)): it is harmonic, equal to 1 on the diameter and to 0 on the arc. The two-constants theorem gives v <= omega log eps + (1 - omega) log M there. At t = i tau with 0 < tau <= T the argument is 2 arctan(tau/Y) <= 2 arctan(1/lambda), so omega >= omega_0. Since log eps <= log M, v(i tau) <= omega_0 log eps + (1 - omega_0) log M. The lower half disc is the mirror case. So for real |tau| <= T,

    | chi_J(tau) - chi_S(tau) | = | phi(-i tau) | <= exp(-sigma^2 tau^2/2) eps^omega_0 M^(1 - omega_0) <= eps^omega_0 M^(1 - omega_0).

Step 3. The characteristic function of A_i - m + E/beta is chi_i(tau)/(1 - i tau/beta). By (H3) it is integrable. So g_i is continuous and g_i(x) = (1/(2 pi)) integral of chi_i(tau) (1 - i tau/beta)^(-1) exp(-i tau (x - m)) d tau. Split the integral at |tau| = T:

    | g_J(x) - g_S(x) | <= (1/(2 pi)) [ 2 T eps^omega_0 M^(1 - omega_0) + 2 eta/sigma ] = (1/(pi sigma)) [ t_0 eps^omega_0 M^(1 - omega_0) + eta ].

Step 4. For h >= 0, in the same way, with |exp(-i tau h) - 1| <= |tau| h on |tau| <= T and <= 2 outside:

    | g_J(x + h) - g_J(x) | <= (1/(2 pi)) [ T^2 h + 2 eta/sigma ] = (1/(2 pi sigma)) [ t_0^2 h/sigma + 2 eta ].

Step 5. For x in [x_-, x_+] and h = c/beta, Steps 3 and 4 and (H4) give g_J(x + c/beta) >= g_S(x) (1 - theta(c)).

Step 6. By Lemma 2.1, F_J(x + c/beta)/F_S(x) = (Z_J/Z_S) exp(c) g_J(x + c/beta)/g_S(x) >= p exp(c) (1 - theta(c)). QED

**Size of the constants (hand arithmetic, a guide).** Take lambda = 2, t_0 = 4, kappa = 1/20. Then omega_0 = 1 - (4/pi) arctan(1/2) = 0.4097, M^(1 - omega_0) = exp(0.5903 (32 + log 2)) < exp(19.4), and t_0/(pi kappa) < 25.5. A Gaussian of standard deviation sigma has eta about 1.6e-4. So theta < 0.01 when eps <= 1e-30 and sigma beta >= 1e5. The window of (H1) is |s| <= 8/sigma.

**What (H1) to (H4) are.**

- (H1) is not "p close to 1". It says that p changes by a relative amount eps over a window of couplings of width 16/sigma. By Theorem 3, D'(beta) = E_J[A_J] - E_S[A_S]. So (H1) holds when the mean total actions of the joined and the split systems differ by at most eps sigma/16 on the window. On the band the number of faces is above 2^270 (side at least 2^70, rows 1464 and 1467), so sigma beta is expected above 1e40 and the allowed difference of beta times the mean actions is of the order of 1e9. GUESSED true; the mechanism is that the bulk terms cancel. NOT proved: the convexity of log Z_S and log Z_J together with a bound on D gives only |D'| of the order of sigma (for convex f, g with 0 <= f - g <= C near beta and g'' <= sigma^2: |f' - g'| <= 2 sigma sqrt(C)), which is the borderline.
- (H2) to (H4) are a variance bound, a decay bound for the characteristic function, and a lower bound on the density near the centre: a local limit theorem for the total action, in a weak form. GUESSED true on the band for SU(2), for the cosine U(1) twin and in five dimensions. NOT proved here. A proof would start from the one-link structure of row 1707 (given the exterior of a sparse set of links, the action is a sum of independent terms a_l X_l).

**Corollary 4.1 (the rank bound is the purity bound with the constant 4/5, up to bulk regularity). PROVED from Theorems 2 and 4.** Assume (H1) to (H4) at beta_K with [x_-, x_+] containing the central 15/16 action interval of the split law, and theta = theta(log(5/4)) < 1. Then

    D(beta_K) <= log(5/4) - log(1/(1 - theta))   implies   (1),   and   (1)   implies   D(beta_K) <= log(4/3).

So (1) is not an input to the purity bound. It is the purity bound with a slightly smaller constant, joined to regularity statements that hold or fail without regard to the gap.

## 5. Is the bound (1) true? Kill tests and the comparison class (2026-11-28T18:59Z, date -u)

(1) is: Q <= log(5/4) on the central 15/16 of split mass, on every allowed cube, at an unbounded set of cutoffs.

**5.1 Status for Wilson SU(2) on the band: OPEN. Not proved, not refuted.** By Corollary 4.1 a proof of (1) is a proof of p >= 3/4 on those cubes, and a refutation of (1) under (H1) to (H4) is a proof of D > log(5/4) - 0.01. Either one decides the purity question to within the gap between 3/4 and 4/5. I have neither.

**5.2 Fixed box. CITED (check 1700), with Theorem 2.** At fixed n and u, p is of order beta^(-3/2)/log beta for SU(2) and beta^(-3/2) for U(1) and Pin(2). So p < 3/4 for all large beta, and (1) is false there for every one of these groups. (1) can hold only on a joint trajectory of side and coupling.

Worked example (a guide; hand computation). Take F_S(x) = x^k and F_J(x) = x^(k + j) near zero, the shape of a fixed box, where the joined sublevel volume carries j more powers of the action level (j = 3/2 in check 1700, up to the logarithm). Then Z_S is about Gamma(k + 1) beta^(-k), D is about j log(beta/k) for large k, and the matched points are y = x^(k/(k + j)). At the typical level x = k/beta this gives delta = beta (y - x), about j log(beta/k). So delta is about D, as (2.1) says: the two smoothed densities agree at matched points, and the whole displacement is the deficit D.

**5.3 Very strong coupling. PROVED (trivial).** delta(r) <= beta max(A_J). So (1) holds for every group and every dimension when beta times the number of faces is at most log(5/4)/2. The bound reads nothing there.

**5.4 The toy of row 1707 (purity passes, (1) fails). CITED, and placed.** Its action law has atoms. So (H3) and (H4) fail, and Theorem 4 does not apply. The toy shows that the regularity hypotheses cannot be dropped. It does not separate (1) from the purity for a law with a smooth bulk.

**5.5 The cosine U(1) twin on the band, three half-turn cuts. ARGUED; one inequality is missing.** The transfer operator commutes with the continuous electric twists, so it splits into integer flux sectors e in Z^3. The eight cuts keep all even fluxes. SEC of check 1700 gives p <= max_e P_e = P_0 = 1 / (sum over even e of Z_e(u)/Z_0(u)), because Z_e <= Z_0. By Theorem 2, (1) gives P_0 >= 3/4, so (1) for the twin needs

    sum over even e, e not 0, of Z_e(u)/Z_0(u) <= 1/3.                                            (5.1)

For free photons the flux e costs e^2 u/(2 beta n) = e^2/(1024 beta) at the release aspect, so each ratio is close to 1 at large beta, at every side. Then (5.1) fails and (1) is false for the twin. What is not proved: a lower bound Z_e(u)/Z_0(u) >= 1/17 for the six fluxes e = +-2 e_i, for the cosine action, uniform in the side. The easy direction is the opposite one (SKETCHED: spread the twist alpha evenly over the n u faces of each plane, use the symmetry theta to -theta and Jensen; this gives Z^alpha/Z^0 >= exp(-256 beta alpha^2)). The missing bound is an upper bound on the twist ratio, a stiffness statement. For a model in which the flux part factors exactly (free photons with integer flux) the failure of (1) is PROVED by the sector bound and the Gaussian sum.

Note. This failure of the twin is a failure of the purity. It is not a failure of a line of this file. Every proved line here holds for the twin (Section 6).

**5.6 Weak 5D SU(2), four cuts. No proved difference.** All statements of Sections 2 to 4 hold verbatim. Whether (1) holds is the purity question for that model, which is conditional on its phase.

**5.7 Neutral spectator. PROVED (row 1707), read through Theorem 2.** With the two-state spectator p <= 5/9, so (1) is false. The rank bound reads the full trace, so it sees the spectator. This is the one test that (1) passes as a statement. It passes because (1) contains the purity.

**5.8 What weaker statements survive, unconditionally. PROVED.**

- (2.3): F_J(x) <= p F_S(x)/b_S^beta(x) for all x and beta. The joined volume is at most the split volume times 1/b_S.
- (2.4): E_{pi_J}[delta] <= D <= E_{pi_S}[delta].
- (3.1): any rank bound on a split interval gives a purity bound on a window of couplings.
- The identity gluing (Remark 2.4) with Jensen: D <= beta sum over the 6 n^3 seam faces of E_S[sigma_p tr(U_p)/2] <= 6 beta n^3. Proof of the value: map the links by the identity and keep the seam signs of the first torus. A joined seam face holds exactly one link, or exactly three links, of the other torus. The Gibbs law of each torus is invariant under site gauge transformations, so the mean of the trace of a joined seam face is zero. This is row 1686 Section 3.7 without gauge alignment (there: p >= exp(-c n^3) after alignment, ARGUED). It is useless on the band.

No lower bound on the joined volume F_J of useful size survives. Every such bound is a purity bound (Theorem 2).

## 6. Pre-filter (Q1) to (Q4), wish (Y4) and the twin test (2026-11-28T19:00Z, date -u)

Applied to candidate A as sharpened by Sections 2 to 4.

- **(Q1) Which two laws?** The Haar laws of A_J and A_S, which carry no coupling. In Gibbs terms: the Wilson law at one coupling on the joined torus against the split pair. That comparison is the definition of the purity. There is no second law at another scale or coupling. The card says: one law at one point, stop. Candidate A is the target law compared with itself at two periods; it has no partner law.
- **(Q2) Where is the effective coupling of order one in the key step?** Nowhere. Every step is on the bare lattice at beta_K. The small parameter of Theorem 4 is 1/(sigma beta), the inverse square root of the number of faces. It is a bulk parameter. The card says: key step at the bare scale, stop.
- **(Q3) The line where the commutator or the finite centre fixes a sign.** There is none. Twin test, line by line: Fact 1.1 (the cosine action is analytic and not constant), Lemma 2.1, Theorem 1, Corollaries 2.2 and 2.3, Remark 2.4, Theorems 2, 3 and 4 hold verbatim for the cosine U(1) twin with three half-turn cuts and the same normalisation, for 5D SU(2) with four cuts, and for gapped 3D compact U(1). The one-link fractions T_SU(2) and T_U(1) of row 1707 enter both sides of the comparison through the same function (Remark 3.3). So no proved line reads the group or the dimension. The required pattern of signs (different for the first two controls, equal for the third) is absent.
- **(Q4) Loss per scale, number of scales, budget.** One scale, no step. Theorem 4 costs log(1/(1 - theta)) <= 0.01 against the difference log(625/457) - log(5/4) = 0.0898. The bound holds the whole neutral sum. It does not aim at ExpClusters.

**Wish (Y4), check 1692 Section 4.** Item 1 (box and law): met; the box, the law and the interval are fixed before the cutoffs. Item 2 (signed estimate with gain and loss): not met; no gain is proved, and (2.2) shows that the only gain available is a bound on D itself. Item 3 (the inequality that spends the gain): the identity p = integral of exp(-delta) d pi_S spends it, and Section 3 shows it earns nothing: a rank bound with tolerance c on mass w is at least as strong as p >= w exp(-c). Item 4 (group, dimension, strong coupling, spectator): fails as in (Q3); strong coupling 5.3; spectator 5.7.

**Equivalent is not progress.** Corollary 4.1 is the test: (1) implies D <= log(4/3), and D <= log(5/4) - 0.01 with bulk regularity implies (1). I cannot show that (1) is not equivalent to the target in the sense of the rule. I show the opposite, up to (H1) to (H4).

**Verdict on the pre-filter: candidate A stops at (Q1), (Q2) and (Q3).**

## 7. What the build would have to be (2026-11-28T19:00Z, date -u)

The reopen trigger of row 1707 asks for "a bound on the joined against split Haar volumes on a preassigned interval of split mass, with seam normalisation and errors". Sections 2 to 4 say what such a bound is.

1. It is a lower bound on F_J(x + c/beta_K)/F_S(x) on an action window. By Lemma 2.1 this ratio is p exp(c) g_J(x + c/beta)/g_S(x). The seam normalisation is p. The errors are the density ratio.
2. So the supplier has to prove a lower bound on p on a window of couplings (Theorem 2). There is no form of the trigger that a supplier can meet without proving the purity bound first. ARGUED from Theorems 1 and 2; the theorems are PROVED.
3. The remaining part, the density ratio, is a local limit comparison (Theorem 4). It is true or false without regard to the gap. A proof of it would not move the crux, and the consumer does not need it: the Lean consumer reads p >= 457/625 directly.
4. A constructive form exists (Remark 2.4): a Haar-preserving map from two periods to one with action cost at most log(5/4)/beta_K on most of the split mass. The rank coupling shows that such a coupling of the two action laws exists when the purity and the regularity hold, but it gives no local map. The identity gluing costs the whole seam. An explicit gluing with bounded cost would be new mathematics. I found no first estimate for one: every attempt must cancel the independent ultraviolet fluctuations of the two copies on 6 n^3 faces (row 1686 Section 3.7), and by Theorem 2 success is the purity.

**Recommendation to the lead (ARGUED).** Close candidate A as an independent direction. Record in the registry that the rank bound (1) equals the purity bound with constant 4/5 up to the bulk hypotheses (H1) to (H4), and that the reopen trigger of row 1707 A is the target. Candidate B of row 1707 (the coding estimate (2) for ExpClusters) is not touched by this row. The three exact tools of this row may serve other rows: Lemma 2.1 (it turns any purity statement into a statement about Haar volumes at every coupling at once), Theorem 3 (the action laws at the two periods differ by the purity function), and (2.4) (the bracket of D by mean rank displacements).

Not done here: no proof of (H1) to (H4) for Wilson; no proof of the stiffness bound of 5.5 for the cosine twin; no numeric run (none was needed: every proved step is a short hand argument; no memory reading was taken); no Lean.

## 8. Labels

| Statement | Label |
|---|---|
| Fact 1.1, Lemma 2.1, Theorem 1, Corollaries 2.2, 2.3, Remark 2.4 | PROVED here by hand, unchecked |
| Theorem 2 (window), Theorem 3 (factorisation), Remark 3.4 (block carry, given the mass carry) | PROVED here by hand, unchecked |
| Theorem 4, Corollary 4.1 | PROVED as an implication from (H1) to (H4); two-constants theorem CITED |
| (H1) to (H4) on the band | GUESSED true, group-blind; not proved |
| Remark 3.3; items 2 and 4 of Section 7; the recommendation | ARGUED |
| 5.2 fixed box; 5.4 toy; 5.7 spectator | CITED (check 1700; row 1707) |
| 5.5 cosine twin fails (1) on the band | ARGUED; missing: Z_e(u)/Z_0(u) >= 1/17 for e = +-2 e_i, uniform in the side |
| 5.8 identity gluing, D <= 6 beta n^3 | PROVED here by hand, unchecked; useless on the band |
| (1) for Wilson SU(2) on the band | OPEN |

## 9. Result

RESULT: Row 1712 (Claude Fable 5.2 high, Mac mini worker 1; author only, checked by no one; hand arguments, no numeric run, no Lean). The exterior control for row 1707 candidate A is NOT built, and it cannot be built as a separate input. PROVED by hand: (i) the displacement formula beta (q_J - q_S)(r) = D + log b_S(q_S(r)) - log b_J(q_J(r)) at every coupling, where beta b_i is the density of the total action smoothed at scale 1/beta (Theorem 1), so Q = D + a supremum of log density ratios; (ii) a rank bound with tolerance c on a split interval gives p(beta) >= exp(-c beta/beta_K) pi_S^beta(I) on a window of couplings (Theorem 2), so every supplier of the trigger proves the purity first; (iii) the action laws at the two periods differ exactly by the factor p(beta + t)/p(beta) (Theorem 3), so the one-link group difference of row 1707 does not enter the comparison of joined with split; (iv) the one-sided volume bound F_J <= p F_S/b_S, the bracket E_{pi_J}[delta] <= D <= E_{pi_S}[delta], the exact carry of the rank identity to block levels through Lemma TW, and the identity-gluing bound D <= 6 beta n^3; (v) as an implication from four bulk regularity hypotheses (H1) to (H4) (flat purity on a window of width 16/sd, a variance bound, decay of the characteristic function, a density lower bound; all group-blind, GUESSED true, not proved): D <= log(5/4) - 0.01 gives the rank bound (1) (Theorem 4, by the two-constants theorem and Fourier inversion). Verdict: (1) is the purity bound with constant 4/5 in other variables, up to regularity; equivalent is not progress; candidate A stops at (Q1), (Q2), (Q3) of the pre-filter, and every proved line holds verbatim for the cosine U(1) twin and for 5D SU(2). (1) is false at fixed box for all groups (check 1700) and ARGUED false for the cosine twin on the band (missing: a uniform lower bound on the flux-2 sector weights). Open: (1) and (PUR-io) for Wilson SU(2) on the band; (H1) to (H4); the twin's stiffness bound; a Haar-preserving gluing of two periods into one with bounded action cost (no first estimate).
