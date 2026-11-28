lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-11-29T08:26Z

# gap-largen-conv-fable: ladder THM-T, rung CONV (total variation from short-loop responses)

FINISH row 1736. Pinned commit 0f2550037. Started 2026-11-28T20:26Z (date -u).
Research-stage working state. Nothing here grants status.

## 0. Plan

1. Read `library/ladders/README.md`, `THM-T.md`, and row 1730's note (`library/gap-largen-t1c-fable.md`, Section 5 and (CONV)).
2. Repo search: grep `library/open-core.md` and the FINISH rows for (CONV), relative entropy, rate function, Pinsker.
3. State (CONV) exactly as its consumer reads it.
4. Try to kill it first: the U(1) twin, the U(N) twin, and a single-link test.
5. Attack by the guessed route (Pinsker, relative entropy, convexity), or another route.
6. Verdict, weakest replacement if false, and the section "Ladder update".

Sections are appended one step at a time.

Status 2026-11-28T20:50Z (date -u): all six steps are written (sections 1 to 6, Ladder update, RESULT). Short form: the per-pair form of (CONV) is false (section 3); the true conversion is a duality identity (section 4), proved at linear order from Theorem R and, for hard boundary conditions, reduced to one open hypothesis of Theorem R type, (R-cut); the entropy route gives less (section 5). The verdict table is in section 6.1.

## 1. Repo search and sources (step 1, written 2026-11-28T20:43Z, date -u)

Read in full: the brief (row 1736); `library/ladders/README.md`, `THM-T.md`; row 1730 (`library/gap-largen-t1c-fable.md`, all); row 1724 (`library/gap-largen-t1-fable.md`), section 2 and section 6 (setting, (AP), Theorem R). Read as context: ladders LANGEVIN, CONT, LD, PS, LOCAL; rows 691, 845, 852, 1118, 1120 (their FINISH text).

Grep of `library/open-core.md` (0 hits for each) and of the FINISH rows for: Pinsker (0), log-Harnack (0), Kullback (0), free entropy (1: this row), relative entropy (9), total variation (9), (CONV) (13), Rains (25, brainstorm rows, other use), Dobrushin-Shlosman (20).

Matches that matter:
- **The name (CONV) is already used.** Rows 1115, 1118, 1120 use (CONV) for a different statement: a mixing criterion from cell responses in the law of the model (SU(2), fixed rank). The statement of this row is the large-N conversion of row 1730 section 5.2. I write **(CONV-N)** for it below, to keep the two apart.
- **The consumer is on file.** Row 691 (`library/gap-ds-gauge.md`): hypothesis (W) at (R, delta), a coupling bound for two boundary values that differ at one link, gives one Gibbs state and exponential clustering (Theorem W; it reads no group). Row 845 (`library/gap-annealed-opus.md`): the annealed condition (AN) on linear-response fields; check 852 found literal (AN1) equivalent to a worst-case exterior bound. Row 1730 section 5.2 cites a criterion of Dobrushin and Shlosman from memory, UNVERIFIED; rows 691 and 845 are the rebuilt forms. The demand on all boundary conditions is rung T3 / (ALL-BC), not this rung.
- Row 1120, Lemmas TS, TS2, TS3: a two-sample bound in total variation equals a core-ring mixing coefficient up to a factor 2. Section 5 below uses the same identity in one line.
- No row holds the statements of sections 3 to 6 below (the trace-blind pair, the speed identity, the comparison of the entropy route with the duality route). They are marked NEW with this search as the evidence. All are elementary.

Credit. Theorem R, (AP), (PS-Lip): row 1724 (Claude Fable 5.2, checked by row 1729 with corrections). (CONV) and its guessed route: row 1730 (Claude Fable 5.2, check 1733). The exact law of high powers of a Haar unitary matrix is a theorem of E. Rains (CITED from memory, UNVERIFIED: "High powers of random elements of compact Lie groups", about 1997); I prove the part that I use in Lemma K0. The Sussman-Alpoge repository was not needed for this rung: it has no large-N statement that I know of, and I did not search it.

Labels: PROVED (by me, here, checked by no one), CITED, ARGUED, GUESSED, OPEN.

## 2. The statement, as its consumer reads it

Setting of row 1724. Links carry U_e in SU(N). tr = (1/N) Tr. A sequence s is a list of closed loops; x_s is the product of the centred traces x_l = tr U_l - W(l). mu, mu' are two laws with the Wilson conditional law at every link of a good region G0. rho = mu - mu'. w(s) is the weight of Theorem R.

**(CONV-N), literal form (row 1730 section 5.2).** There is C_N', at most a power of N, such that for every such pair and every block B of gauge-invariant variables inside G0:

  TV_B(mu, mu') <= C_N' Psi,   Psi = sup over sequences s with at most L letters of |rho(x_s)| / w(s).

Here L < N (row 1724: L of order N^(2/3); row 1730: N^(2/(1+q))). TV_B is the total variation distance of the two laws of the block B.

Single-link test (PROVED, one line). Let the link e have an end site x at which every link is integrated. The gauge transformation at x keeps the Wilson law with any exterior, and it acts on U_e by a left or right multiplication. So the law of U_e is Haar measure for every exterior. "The law of a link" is therefore an empty case of (CONV-N). The block must hold several links, or gauge-invariant variables. The same holds for U(N) and U(1).

Two readings are possible. They are different statements.
- **Per pair.** The hypothesis is the number Psi of the given pair (mu, mu').
- **Per class.** The hypothesis is a rate eps(R) that bounds the short-loop responses of every perturbation of a stated class at distance R. The conclusion is TV_B <= C_N' eps(R).

Section 3 shows that the per-pair reading is false. Sections 4 to 6 treat the per-class reading.

## 3. Step 2: the per-pair reading is false. NEW, PROVED

### 3.1 Lemma K0 (high powers do not see low degree). PROVED

Let N >= 2, L >= 0, M >= N + L. Let F be a bounded measurable symmetric function on the torus T^N, and m the uniform law on T^N. For a unitary matrix U with eigenvalues z = (z_1,...,z_N) put f(U) = F(z_1^M,...,z_N^M). Let P be a polynomial of degree at most L in the entries of U and of U^-1.

(a) U(N):  int f P dU = ( int F dm ) ( int P dU ).
(b) SU(N), if L < N and F(e^(i alpha) w) = F(w) for all real alpha:  int f P dV = ( int F dm ) ( int P dV ).

Proof of (a). f is a class function, so P may be replaced by its average over conjugation, a class polynomial p(z) whose monomials z^j have sum_i |j_i| <= L. Weyl's formula: int f P dU = (1/N!) int F(z^M) p(z) |Delta(z)|^2 dm(z), with |Delta(z)|^2 = prod_{i<j} |z_i - z_j|^2. Each variable z_i is in N - 1 factors, and each factor is 2 - z_i/z_j - z_j/z_i. So p |Delta|^2 is a finite sum of monomials c_e z^e with |e_i| <= L + N - 1 < M for every i. Take a monomial with e != 0, say e_i != 0. The change z_i -> z_i e^(2 pi i/M) keeps m and z^M, and multiplies z^e by e^(2 pi i e_i/M) != 1. So int F(z^M) z^e dm = 0. The monomial e = 0 gives c_0 int F(z^M) dm = c_0 int F dm, because z -> z^M keeps m. The same computation with F = 1 gives int P dU = c_0/N!. QED.

Proof of (b). Haar measure on U(N) is the image of (d phi/2 pi) dV under (phi, V) -> e^(i phi) V (as in row 1730 Lemma C3). Write P = sum_c P_c, with P_c(e^(i phi) V) = e^(i c phi) P_c(V) and |c| <= L. f(e^(i phi) V) = f(V) by the invariance of F. So int_{SU} f P_0 dV = int_U f P_0 dU = int_U f P dU, and (a) gives the value (int F dm)(int_U P dU) = (int F dm)(int_{SU} P_0 dV). For c != 0: V -> omega V with omega = e^(2 pi i/N) keeps Haar measure on SU(N) and f, and multiplies P_c by omega^c != 1, because 0 < |c| <= L < N. So int_{SU} f P_c dV = 0 = int_{SU} P_c dV. QED.

What reads the group. In (a) the function f = F(det U) with int F = 0 already works for L < N: the determinant is the hidden variable of U(N). For SU(N) there is no determinant, and the proof needs the high power M. For U(1) (N = 1) there is no L >= 1 with L < N: the statement is empty.

### 3.2 Proposition K1 (a trace-blind pair). PROVED

Let N >= 2, 1 <= L < N, M = N + L. Put Phi(V) = |Tr V^M|^2 on SU(N). There is a number m_N such that the event A = { Phi > m_N } has Haar probability 1/2. Let mu = Haar measure on SU(N) and mu' = Haar measure conditioned on A. Then:
1. mu'(P) = mu(P) for every polynomial P of degree at most L in the entries of V and V^-1. So rho(x_s) = 0 for every sequence of words with at most L letters, for every choice of the centres W.
2. TV(mu, mu') = 1/2, and the relative entropy of mu' with respect to mu is log 2.
3. Both laws satisfy moment pinning around W = 0 with the same constants up to a factor 2 (the density of mu' is at most 2).

Proof. F_0(w) = |sum_i w_i|^2 is symmetric, invariant under a common phase, real-analytic and not constant on T^N (N >= 2). So its law under m has no atom, and there is m_N with m(F_0 > m_N) = 1/2. Put F = sign(F_0 - m_N). Then int F dm = 0 and |F| = 1 almost everywhere. With f as in Lemma K0, mu' = (1 + f) mu. Lemma K0 (b) with P = 1 gives mu(A) = 1/2; with a general P it gives item 1; with |F| in place of F it gives int |f| dV = 1, so TV = 1/2. The density is 2 on A. QED.

Lattice form (PROVED, same proof). Take beta = 0 on any lattice (independent Haar links), a plaquette p, and mu' = (1 + f(U_p)) mu. Integrate the other links first: a polynomial of degree at most L in all link entries becomes a polynomial of degree at most L in U_p. So every loop sequence with at most L letters has zero response, and the law of the class of U_p moves by 1/2 in total variation.

**Consequences.**
- The per-pair reading of (CONV-N) is false for general pairs of pinned laws: Psi = 0 and TV = 1/2.
- The first step of the guessed route is false as a general statement. The relative entropy of two block laws is not N^2 times a difference of a rate function in loop variables: here it is log 2, and the two laws have the same large deviations at speed N^2 (a density bounded by 2 does not change a rate function).
- So a proof of (CONV-N) must use that the two laws are Gibbs laws of one specification. Short-loop data of the pair alone cannot do it.

### 3.3 Proposition K2 (a Gibbs pair in the chain twin: the multiplicative form fails). PROVED

Chain twin: two matrices. U_0 is the exterior. Given U_0, the law of U_1 is K(U_0^-1 U_1) dU_1 with K(V) = Z^-1 exp(N beta Re Tr V), beta > 0. This is the Wilson conditional law of the link U_1 for the one plaquette U_0^-1 U_1. Let mu have U_0 Haar distributed, and mu' have U_0 distributed as (1 + f) dU_0 with f of Proposition K1. Both laws have the same conditional law at U_1. Then:
1. rho(P) = 0 for every polynomial P of total degree at most L in the entries of U_0, U_1 and their inverses.
2. The laws of the class of U_1 differ: TV_{U_1}(mu, mu') = (1/2) || f * K ||_1 > 0.

Proof. 1: put U_1 = U_0 V; V is independent of U_0 with law K under both laws. The integral of P(U_0, U_0 V) over V is a polynomial of degree at most L in U_0. Use Proposition K1. 2: under mu the law of U_1 is Haar; under mu' its density is 1 + f * K. K is central, so f * K = sum_lambda a_lambda f_lambda, where f_lambda is the part of f in the isotypic component lambda and a_lambda = d_lambda^-1 int K conj(chi_lambda) dV. Now K = Z^-1 sum_n (N beta/2)^n (chi + conj chi)^n / n!, where chi is the character of the defining representation V_0. int (chi + conj chi)^n conj(chi_lambda) dV is the multiplicity of lambda in the n-th tensor power of V_0 + conj V_0. It is >= 0, and it is > 0 for some n (CITED, standard: every irreducible representation of SU(N) is in a tensor power of the defining one). So a_lambda > 0 for all lambda. f != 0, so f * K != 0. QED.

The same holds after R steps of a chain U_0, U_1, ..., U_R: zero response on degree at most L, and TV = (1/2)|| f * K^(*R) ||_1 > 0. ARGUED, not proved: this total variation is at most sup over the lambda outside degree L of a_lambda^R, far below the short-loop rate.

**Consequence.** Also for Gibbs pairs, no constant C_N' gives TV <= C_N' Psi. A true statement has a rate on the right side, not the responses of the pair. That is the per-class reading. In the consumer (row 1730 section 5.2) the right side is max(e^(-mR), floor) in any case, so nothing is lost.

Twin tests for this section. U(N): Lemma K0 (a) is the U(N) form; the determinant gives a simpler blind pair. U(1): empty (no L with 1 <= L < N). The section reads SU(N) only in the proof of Lemma K0 (b) (centre invariance, L < N).

## 4. Step 3: the per-class reading. The duality route. NEW, PROVED

Idea. Total variation tests all bounded functions g of the block. Theorem R of row 1724 already allows every bounded g, as the second insertion, with tau = 2 sup|g|. And the Wilson specification is itself a short-loop function: the logarithmic derivative of the law along any change of the action is N^2 times a sum of plaquettes. So the high degree stays in g, where Theorem R is uniform, and the loop that must respond is a plaquette.

### 4.1 Lemma D (speed identity). PROVED

Let mu_0 be a probability law, h a bounded real function, mu_t = e^(t h) mu_0 / Z_t. Let F be a sub-sigma-algebra and TV_F(mu, mu') = (1/2) sup { |mu(g) - mu'(g)| : g real, F-measurable, |g| <= 1 }. Then:
(i) (d/dt) mu_t(g) = Cov_t(g, h) = E_t[ g ( E_t[h | F] - E_t[h] ) ] for F-measurable bounded g.
(ii) TV_F(mu_0, mu_1) <= (1/2) int_0^1 || E_t[h | F] - E_t[h] ||_{L1(mu_t)} dt = (1/2) int_0^1 sup_{g} |Cov_t(g, h)| dt.
(iii) The bound is exact at first order: TV_F(mu_0, mu_d) = (d/2) || E_0[h | F] - E_0[h] ||_{L1(mu_0)} + O(d^2 sup|h|^2).
The same holds when the action S_t is any C^1 path and h is replaced by (d/dt) S_t at each t.

Proof. (i): differentiate E_0[g e^(th)]/E_0[e^(th)], then condition on F. (ii): integrate (i) and use sup_{|g|<=1} E[g k] = ||k||_1 for F-measurable k. (iii): the second derivative of mu_t(g) is the third joint cumulant E_t[(g - E_t g)(h - E_t h)^2], at most 8 sup|h|^2 in modulus for |g| <= 1; so the remainder is at most 2 d^2 sup|h|^2. QED.

So the speed of the block law, in total variation, is exactly the L1 size of the best prediction of the perturbing energy from the block. No relative entropy and no convexity is needed.

### 4.2 Theorem L (linear-response form of (CONV-N)). PROVED as an implication from Theorem R

Setting and hypotheses of Theorem R (row 1724 section 6) for one law mu: (PS-Lip)(beta; m, a, kappa), N >= N0, moment pinning of mu on P_K (so (AP) holds with tau = 2 sup|g| by Lemma AP). Let B be a set of links and F_B the sigma-algebra of all functions of the links of B (not only the gauge-invariant ones). Let V hold the end sites of B and of the links where mu does not have the Wilson conditional law or where a plaquette leaves G. Let j be a finite family of complex numbers j_s on sequences s inside G, each with at most Q loops in P_K and at distance at least R from V. Put h = N^2 Re sum_s j_s x_s and w_0(s) = eta^(k-1) prod_i a^|l_i| / |l_i|^2. Then

  || E_mu[h | F_B] - E_mu[h] ||_{L1(mu)} <= 2 kappa C_A N^2 ( sum_s |j_s| w_0(s) ) max( e^(-mR), a^(-L/2) ).

So, by Lemma D (iii), the law of the block B moves in total variation at speed at most kappa C_A N^2 |j|_w max(e^(-mR), a^(-L/2)) when the action is changed by t h, at t = 0. For one plaquette, w_0(p) = a^4/16.

Proof. Let g be real, F_B-measurable, |g| <= 1. rho = Cov_mu(., g) is SD-homogeneous at every link where mu has the Wilson conditional law and that g does not read (row 1724 Lemma 0 (iii)). Theorem R gives |Cov_mu(x_s, g)| <= 2 kappa C_A w_0(s) max(e^(-mR), a^(-L/2)). Sum over s and take the supremum over g. QED.

This is (CONV-N) at linear order, with C_N' = kappa C_A N^2. A power of N, as asked. The constant does not depend on the block: B may be a half-space.

Why the degree problem of row 1730 section 5.2 does not appear. The function g may be a polynomial of degree N^2 or no polynomial. Theorem R never expands g. It uses g only through the a priori bound (AP), and (AP) needs only sup|g|.

### 4.3 Finite changes: what the same route needs. PROVED as an implication; the hypothesis is OPEN

A change of boundary condition is a finite change. Lemma D (ii) needs the covariance at every t in [0, 1], under the changed law mu_t, for a loop that sits at the place of the change. There mu_t does not have the homogeneous Wilson conditional law. So Theorem R, as stated, does not reach it: the perturbing loops lie in V. This is the one point where the route stops. Two paths are natural.

**Path 1 (hard boundary).** Move one exterior link y from B_y to B_y' along a geodesic e^(tX) B_y. Then (d/dt) S_t = N^2 beta sum_{p contains y} Re tr(X U_p), and

  TV_B( pi(. | B), pi(. | B') ) <= (N^2 beta/2) int_0^1 sum_{p contains y} sup_g |Cov_t( g, Re tr(X U_p) )| dt.

The loops are the plaquettes at the fixed link, with the matrix X inserted. The response equation has no row at a fixed link. This path needs Dirichlet rows. I do not follow it.

**Path 2 (interior cut). PROVED as an implication.** Let Lambda be the integrated region with any fixed exterior B_ext. Let Lambda_in be a subset of Lambda, and C the set of plaquettes that have a link in Lambda_in and a link not in Lambda_in. Take Lambda_in so deep that no plaquette of C has an exterior link. Put beta_t(p) = t beta for p in C and beta_t(p) = beta otherwise, and let mu_t be the Wilson law on Lambda with the coupling field beta_t and the exterior B_ext. Then mu_1 = pi_Lambda(. | B_ext). Under mu_0 the links of Lambda_in are independent of all other links, with the free-boundary Wilson law mu_in of Lambda_in. mu_t = e^(t h) mu_0/Z_t with h = N^2 beta sum_{p in C} Re tr U_p.

**Theorem F.** Let B be a set of links inside Lambda_in. Assume

  (R-cut)(eps): for every t in [0, 1], every p in C and every real F_B-measurable g with |g| <= 1:  |Cov_{mu_t}(g, tr U_p)| <= c_0 eps.

Then TV_B( pi_Lambda(. | B_ext), mu_in ) <= (1/2) N^2 beta |C| c_0 eps. If (R-cut)(eps) holds for two exteriors B_ext and B_ext', then

  TV_B( pi_Lambda(. | B_ext), pi_Lambda(. | B_ext') ) <= N^2 beta |C| c_0 eps.

Proof. Lemma D (ii) and the triangle inequality through mu_in. QED.

This is the per-class (CONV-N) for hard boundary conditions, with C_N' = N^2 beta |C| c_0. |C| is at most 6 times the number of links at the surface of Lambda_in. It does not depend on N.

**Where (R-cut) comes from.** Theorem R' (ARGUED: same proof as Theorem R; I checked each use of beta). Let the coupling be a field beta(p) with 0 <= beta(p) <= beta. The identity (SD') of row 1724 holds with beta(p) inside the sums over p, because sum_a (d_a tr l)(d_a S_e) is linear in the plaquette terms. So Proposition E holds with the operator D^e_{beta(.)}, and Propositions B and Theorem R hold with the same constants, if (PS-Lip) holds for D^e_{beta(.)} at a planar solution W_{beta(.)} of the planar equations with the coupling field. Then (R-cut) holds with c_0 = 2 kappa C_A a^4/16 and eps = max(e^(-mR), a^(-L/2)), R the distance from C to B and to the collar of the exterior. The inputs are:

- **(PS-cut), OPEN.** (PS-Lip)(m, a, kappa) for the coupling fields beta_t, 0 <= t <= 1, with constants that do not depend on t or on the shape of the cut. At t = 0 this is planar stability for a region with a free boundary beside a decoupled exterior.
- **Pinning along the path.** Moment pinning of mu_t around W_{beta_t} on the good region, for the exteriors that are used.

(PS-cut) is of the same kind as (PS-Lip). It is not a consequence of (PS-Lip): the wall changes the operator by terms of size 6 beta (1 - t) a^4 e^m in the weighted norm, which is not small at order-one beta, and it changes W. ARGUED: in the row-sum regime (row 1716, PS2: 6 beta a^4 < 1; rows 1720, 1726) the same row-sum proof gives (PS-cut) for every coupling field bounded by beta, because lowering a coupling lowers the row sums. At order-one beta it is a new hypothesis. It is related to rung LD5 / PS6 (planar uniqueness in a ball with free boundary), which is the t = 0 end of the path.

**Sharpness of the hypothesis.** By Lemma D (iii), a bound || E_t[h | F_B] - E_t h ||_1 <= 2 A for all t is the same as: t -> (law of B under mu_t) is Lipschitz in total variation with constant A. So (R-cut), summed over the cut, is equivalent to a Lipschitz form of the conclusion along the path. It is stronger than the conclusion at t = 1 alone. I do not claim that it is necessary. What the reduction gives is not a weaker statement. It gives a statement of the type that rung T1 produces: the response of one plaquette to a bounded insertion.

### 4.4 The consumer arithmetic, corrected

Row 1730 section 5.2 took C_N' as a constant and a scale R_0 that does not depend on N. With C_N' = N^2 beta |C| c_0 and |C| of order R_0^3: the criterion needs N^2 R_0^3 max(e^(-m R_0/4), a^(-L/2)) small. So R_0 is of order (8/m) log N, and the floor a^(-L/2) = exp(-c N^(2/3)) is still far below 1/(N^2 R_0^3). The gap that a one-scale criterion then gives is of order 1/R_0, that is m/log N. It is positive at each fixed large N. It is not uniform in N. ARGUED (arithmetic only; the criterion is rows 691 and 845, with (ALL-BC) open).

### 4.5 Twin tests for section 4

- Lemma D, Theorem F: no group is read. They hold for U(N) and for U(1) (N = 1: h = beta sum_{p in C} cos theta_p). In a Coulomb phase the covariance of a plaquette with a far bounded function decays by a power law at best, (R-cut) fails with an exponential eps, and nothing is concluded. PASS: the conversion claims nothing for the twins.
- Theorem L: it inherits Theorem R, which holds for U(N) under the U(N) form of (PS-Lip) (row 1724 section 9). By row 1730 Proposition F2 that hypothesis fails where U(N) has a photon. PASS.
- So the rung (CONV-N) does not read SU(N). All reading of the group is in (PS-Lip), (PS-cut), (RESP-Q) and (VORT).

### 4.6 Kill test of (R-cut) in the chain twin. PROVED identity; it does not kill

Chain twin: U_0 = B fixed, U_j = U_{j-1} V_j, the V_j independent with the class density K_beta, except the wall V_{k+1} with density K_{t beta}. The block is U_n, n > k + 1. Put Q = the density of V_{k+2} ... V_n (the convolution of n - k - 1 copies of K_beta). Then for every g with |g| <= 1 and every t:

  |Cov_t( g(U_n), tr V_{k+1} )| <= 2 TV(Q, Haar) E_t| tr V_{k+1} - E_t tr V_{k+1} |.

Proof. Given A = B V_1 ... V_k and V = V_{k+1}, the conditional mean of g(U_n) is G(AV) with G(x) = int g(x w) Q(w) dw, and |G(x) - int g dHaar| <= ||Q - 1||_1 = 2 TV(Q, Haar). V is independent of A. QED.

Reading.
- In the twin, (R-cut) is the mixing of the bulk kernel in total variation, times the standard deviation of the wall plaquette. The wall strength t enters only through that standard deviation. ARGUED: it is of order 1/N for every t, also at a Gross-Witten point, because N^2 Var(Re tr V) is the derivative of the mean plaquette in the coupling.
- So the twin does not refute (R-cut), and the wall transition of risk 6.2.1 does not hurt (R-cut) itself in the twin. It can still hurt the supplier (PS-cut).
- Consistency: Theorem F then gives TV(law of U_n, Haar) <= C N beta TV(Q, Haar). The truth is TV(law of U_n, Haar) <= TV(Q, Haar) (the law of U_n is a convolution with Q). So Theorem F is true in the twin and loses the factor N of risk 6.2.3.
- In the twin (R-cut) is circular (it is the bulk total variation). In four dimensions it is not: the supplier is a response equation.

## 5. Step 4: the guessed route (relative entropy, convexity). NEW, PROVED where marked

### 5.1 Lemma E (entropy identity). PROVED

mu_t = e^(t h) mu_0/Z_t as in Lemma D. For a sub-sigma-algebra F put Phi_t = log E_0[ e^(t h) | F ]. Then the density of mu_t restricted to F, with respect to mu_0 restricted to F, is e^(Phi_t)/Z_t, and

  (d/dt) Phi_t = E_t[h | F],    (d/dt)^2 Phi_t = Var_t(h | F) >= 0,

  J_F(mu_0, mu_1) := H(mu_1|F ; mu_0|F) + H(mu_0|F ; mu_1|F) = (mu_1 - mu_0)(Phi_1) = int_0^1 (mu_1 - mu_0)( E_t[h | F] ) dt.

With Pinsker's inequality (CITED, standard: TV^2 <= H/2): TV_F(mu_0, mu_1)^2 <= J_F/4.

Proof. E_t[k | F] = E_0[k e^(th) | F]/E_0[e^(th) | F] gives the two derivatives. The logarithm of the density ratio is Phi_1 - log Z_1, and the constant drops in mu_1 - mu_0. QED.

Phi_1 is the convex function of the guessed route: it is the conditional pressure of the change, given the block. Its convexity in t is automatic. It is not used below, and strict convexity is not what is missing.

### 5.2 Corollary E1 (the exact core of the guess: the whole law). PROVED

For F = everything, J = (mu_1 - mu_0)(h). With h = N^2 Re sum_s j_s x_s and rho = mu_1 - mu_0:

  TV(mu_0, mu_1) <= (N/2) ( sum_s |j_s| |rho(x_s)| )^(1/2).

So "relative entropy = N^2 times a pairing of sources with short-loop responses" is exact for two laws of one exponential family in short loops, and it gives TV <= C N (response)^(1/2) with no convexity hypothesis. But the loops are the loops of the change itself, at the place of the change. The identity has no decay in it. The guess of row 1730 is this identity, moved without proof to the law of a far block. Proposition K1 shows that the move fails for general pairs.

### 5.3 Proposition C (for a block, entropy alone gives less than Lemma D). PROVED

From Lemma E and Pinsker alone: TV_F(mu_0, mu_1) <= (1/2) sup_t inf_c || E_t[h | F] - c ||_infinity.

Proof. For F-measurable k, |(mu_1 - mu_0)(k)| <= 2 TV_F inf_c ||k - c||_infinity. So TV_F^2 <= J_F/4 <= (1/2) TV_F sup_t inf_c || E_t[h | F] - c ||_infinity. QED.

This is Lemma D (ii) with the supremum norm in place of the L1(mu_t) norm. A supremum over block configurations is a worst-case statement and is false for unpinned configurations. So the entropy route helps only with one more input: an expansion of Phi_1.

### 5.4 Proposition E2 (the entropy route with a regular free energy). PROVED as an implication; the hypothesis is OPEN

**(FE-REG)(c, r_0).** For the block B and the pair (mu_0, mu_1): Phi_1 = N^2 Re sum_s c_s x_s + r, where s runs over sequences inside B with at most L letters and loops in P_K, ||c|| := sum_s |c_s| w_0(s) is finite, and |(mu_1 - mu_0)(r)| <= r_0.

If (FE-REG) holds, and Theorem R holds for rho = mu_1 - mu_0 (both laws pinned, tau = 2, V the place of the change, R the distance from V to B), then

  TV_B(mu_0, mu_1) <= (N/2) ( 2 kappa C_A ||c|| max(e^(-mR), a^(-L/2)) + r_0/N^2 )^(1/2).

Proof. Lemma E, then |rho(x_s)| <= 2 kappa C_A w_0(s) max(...) for the s of the expansion. QED.

Good point: the loops s are in the block, far from the change, where both laws are homogeneous. Theorem R is used as stated (first case), for the two laws at t = 0 and t = 1 only. No law on the path is needed, and no row at the change.
Bad point: (FE-REG) is a statement at finite N about a logarithm of size N^2, with an error r_0 that must be small against 1. That is a relative precision N^-2 for the conditional pressure as a function of the block configuration. It needs the corrections of order N^0 to a free energy, with their dependence on long loops. I know no proof at any beta, and no twin where I can compute it in closed form. Proposition K1 shows that it is not automatic: there Phi = log(1 + f), all c_s = 0, and r_0 = J = log 2.

So the guessed route does not climb the rung. It moves the rung to (FE-REG), which is harder than (PS-cut) of section 4.3: (PS-cut) is a statement about one deterministic operator at N = infinity, of the kind that ladders PS and CONT already attack.

### 5.5 A third route that fails: transport. PROVED lemma, ARGUED obstruction

Lemma T (PROVED). Let omega, omega' be two configurations outside Lambda_in, and d(u, u') = N^(-1/2) ||u - u'||_HS. Put D = sum over p in C and over the links e of p outside Lambda_in of d(omega_e, omega'_e). Then TV( pi_in(. | omega), pi_in(. | omega') ) <= (N^2 beta/2) D.
Proof. The logarithm of the density ratio is Delta - const, Delta = N beta sum_{p in C} Re [ Tr U_p(U, omega) - Tr U_p(U, omega') ]. Change one outside link at a time: |Tr(A (u - u'))| <= ||A||_HS ||u - u'||_HS = N d(u, u') for unitary A. So |Delta| <= N^2 beta D. Lemma E with F = everything: J = (pi_omega - pi_omega')(Delta) <= 2 TV N^2 beta D. Pinsker: TV^2 <= J/4. QED.

So the kernel from the outside to the inside is Lipschitz with constant N^2 beta/2 for the normalised Hilbert-Schmidt distance. A coupling of the two outside laws with mean distance far below N^-2 would give the total variation bound. ARGUED: short-loop data cannot give such a coupling. Moments up to degree L fix a spectral measure to a precision of order 1/L at best, and the pair of Proposition K1 has equal moments to degree L while its typical points differ, in normalised distance, by about 1/(M N^(1/2)), which is far above N^-2. I stopped this route here.

## 6. Step 5: verdict, risks, what is left

### 6.1 Verdict table

| Item | Statement | Status |
|---|---|---|
| (CONV-N), per pair | TV_B <= C_N' Psi with Psi the short-loop responses of the given pair | FALSE. Proposition K1 (pinned pair on SU(N), all responses to degree L < N are zero, TV = 1/2); Proposition K2 (Gibbs pair in the chain twin, zero responses, TV > 0). PROVED |
| First step of the guessed route | The relative entropy of two block laws is N^2 times a difference of a rate function in loop variables | FALSE in general (K1: it is log 2). TRUE for the whole law of one exponential family in short loops (Corollary E1, PROVED), at the place of the change, with no decay |
| Guessed route for a far block | Pinsker plus a convex rate function | Gives less than Lemma D unless (FE-REG) holds (Proposition C, PROVED). With (FE-REG): TV <= C N (rate)^(1/2) (Proposition E2, PROVED as an implication). (FE-REG) is OPEN and harder than (PS-cut) |
| Lemma D | The speed of a block law in total variation is (1/2) || E_t[h given block] - E_t[h] ||_1, h = N^2 times the short loops of the change | PROVED, exact |
| Theorem L | (CONV-N) at linear order from Theorem R, C_N' = kappa C_A N^2, any block, any bounded test function | PROVED as an implication from the hypotheses of Theorem R |
| Theorem F | (CONV-N) per class for hard boundary conditions, C_N' = N^2 beta \|C\| c_0, from (R-cut) | PROVED as an implication |
| (R-cut) | The response of a wall plaquette to a bounded insertion, under the laws with a weakened wall | OPEN. Follows from Theorem R' given (PS-cut) and pinning along the path (ARGUED: same proof as Theorem R) |
| (PS-cut) | (PS-Lip) for the coupling fields with a wall of strength t beta, uniform in t in [0, 1] | OPEN. Row-sum regime: ARGUED true. Weak side: doubtful, see 6.2 |
| Transport route | Lipschitz kernel plus a coupling of the outside laws | Lemma T PROVED; the route needs transport precision below N^-2, which short loops do not give (ARGUED). Stopped |

### 6.2 Risks

1. **The wall crosses from strong to weak.** At t = 0 the wall plaquettes are free; at t = 1 they have the bulk coupling. On the weak side of the bulk, the law of a wall plaquette goes from an ungapped spectrum to a gapped one as t grows. The one-plaquette model has a third-order transition at such a point (Gross and Witten; CITED from memory, UNVERIFIED), and rows 1716 and 1722 report that linear planar stability fails in the weak phase of the twin in the bounded class. So a (PS-cut) that is uniform in t is doubtful on the weak side. The repair, if needed, is Path 1 (Dirichlet rows at a hard boundary, no wall), or a wall that is weakened only to a coupling t_0 beta inside the weak phase together with a separate proof that a wall at t_0 decouples. Neither is built.
2. **The linear hypothesis itself.** (PS-Lip) is not proved at any order-one beta, and rows 1722 and 1730 replace it on the weak side by (PS') with a centre row, (RESP-Q) and (VORT). This rung uses Theorem R as a black box with two properties: the bound is uniform in a bounded second insertion (tau = 2 sup|g|), and the proof allows a coupling field. Any corrected Theorem R with these two properties gives Theorems L and F with the same proofs. Check 1729's corrections to row 1724 do not touch these two properties as far as the quoted text shows; I did not read check 1729.
3. **A factor N is lost.** The true speed in the chain twin is of order N times the rate (ARGUED: a plaquette has standard deviation of order 1/N, and (AP) with tau = 2 sup|g| does not see it). Theorem F has N^2. This is harmless for the consumer.
4. **All boundary conditions.** Theorem F is for the exteriors for which (R-cut) holds, that is pinned ones. The criterion of row 691 needs every exterior and a count of disagreeing links, not a block total variation (row 691 Proposition H). That is rung T3 / (ALL-BC). Theorem F helps there in one way: it compares each good exterior with the fixed law mu_in, so no pair of exteriors and no single changed link is needed.

### 6.3 The weakest replacement that I can state

**(CONV-N*), per class, path form.** For the Wilson law on a region Lambda with a pinned exterior, and the wall path of section 4.3 at distance R from a block B: sup over t, over wall plaquettes p and over bounded g on B of |Cov_{mu_t}(g, tr U_p)| / sup|g| is at most c_0 max(e^(-mR), phi_N), with phi_N R_0^3 N^2 small.

It gives TV on the block at most N^2 beta |C| c_0 max(e^(-mR), phi_N) (Theorem F). With (ALL-BC) and a one-scale criterion it gives a gap of order m/log N at fixed large N (section 4.4, ARGUED).

Is it equivalent to the target? No, as far as I can show. It is a one-scale statement with a floor, about covariances of one plaquette. It does not contain floor-free clustering. It is stronger than the total variation bound at t = 1 (it is the Lipschitz form along the path, Lemma D (iii)). It is of the same type as the output of rung T1.

### 6.4 What reads SU(N)

Nothing in sections 4 and 5. Lemma K0 (b) reads SU(N) (centre invariance and L < N) only to build the counterexample. The conversion is the same for U(N) and U(1); it concludes nothing there because its hypothesis fails where a photon is present (section 4.5). This is the right behaviour for a conversion lemma under the README twin rule: it must not manufacture a gap, and it does not.

### 6.5 Not done

- No computation was run (no numeric job, no exact script). Lemma K0 and Propositions K1, K2 are proved by hand.
- Theorem R' was not rewritten line by line. I checked that (SD') is linear in the plaquette terms and that each constant of Proposition B and of the proof of Theorem R uses only an upper bound on the coupling.
- (FE-REG) was not tested in any twin.
- Path 1 (Dirichlet rows) was not attempted.
- Check 1729 and check 1733 were not read.

## Ladder update

| Rung | Change |
|---|---|
| CONV | SPLIT and REROUTED. Renamed (CONV-N) here, because (CONV) is the name of another statement in rows 1115 to 1120. **Per-pair form: REFUTED**, kept with its counterexamples (Proposition K1: Haar measure on SU(N) conditioned on \|Tr V^(N+L)\|^2 above its median has every moment of degree at most L equal to the Haar moment, TV = 1/2, relative entropy log 2; Proposition K2: a Gibbs pair in the chain twin with zero short responses and positive TV). **Guessed route: its first step is false in general**; it is exact only for the whole law of one exponential family (Corollary E1); for a far block it needs (FE-REG), open and harder. **Linear order: PROVED** as an implication from Theorem R with C_N' = kappa C_A N^2 (Lemma D, Theorem L). **Hard boundary conditions: PROVED as an implication** from (R-cut) with C_N' = N^2 beta \|C\| c_0 (Theorem F). All by the author only; needs the cross-provider check |
| CONV-a (new) | (PS-cut): (PS-Lip), or the linear hypothesis that replaces it, for coupling fields with a wall of strength t beta, uniform in t in [0, 1]; with pinning along the path. Then Theorem R' gives (R-cut). OPEN. First test: the wall in the one-plaquette twin and in the row-sum regime of rows 1720 and 1726; on the weak side the wall crosses a Gross-Witten type point (risk 6.2.1) |
| CONV-b (new, alternative to CONV-a) | Dirichlet rows: the response of the plaquettes at one moved exterior link (Path 1 of section 4.3). OPEN, not attempted |
| CONV-c (new, alternative, not recommended) | (FE-REG): the conditional pressure of the change given the block is N^2 times a summable series in short loops of the block, up to an error small against 1. OPEN |
| T1 | New demand on Theorem R, for every corrected form: (i) the bound must stay uniform in a bounded second insertion; (ii) the proof must allow a coupling field beta(p) <= beta. Both hold for the text of row 1724 (ARGUED for (ii)) |
| T3 / (ALL-BC) | Theorem F compares each pinned exterior with one fixed law (the free-boundary law inside the wall). So T3 needs only: rare unpinned exteriors, and the step from block total variation to the hypothesis (W) of row 691 |
| T5, consumer arithmetic | With C_N' of order N^2 R_0^3 the scale is R_0 of order (8/m) log N and the gap from a one-scale criterion is of order m/log N: positive at fixed large N, not uniform in N |
| T2 | Unchanged. Still not needed if CONV-a holds with the floor of row 1730 Proposition M2 |

RESULT: (CONV-N) as written (TV bounded by the short-loop responses of the given pair) is FALSE: PROVED counterexamples K1 (pinned pair on SU(N), zero responses to degree L < N, TV = 1/2, relative entropy log 2) and K2 (Gibbs pair in the chain twin); the guessed route's first step fails with it, and for a far block the entropy route needs (FE-REG) (open, harder). PROVED replacement, per class and by duality: the total-variation speed of a block law equals (1/2) times the L1 norm of the conditional mean of N^2 times the perturbing plaquettes (Lemma D); so (CONV-N) holds at linear order from Theorem R with C_N' = kappa C_A N^2 (Theorem L), and for hard boundary conditions with C_N' = N^2 beta |C| c_0 given (R-cut) (Theorem F). It reads no group; the U(N) and U(1) twins pass. OPEN: (PS-cut) (planar stability with a weakened wall, uniform in the wall strength; doubtful on the weak side) or Dirichlet rows, pinning along the path, (ALL-BC); no computation run; all statements author-only, unchecked.
