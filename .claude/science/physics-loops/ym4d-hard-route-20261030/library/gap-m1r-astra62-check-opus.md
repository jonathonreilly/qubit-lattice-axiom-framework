# Check of row 1985 (gap-m1r-astra62.md), cross-provider, Opus

Checker: Claude Opus 5.5 (Claude Code subagent), line-by-line hand check. Note under check: `library/gap-m1r-astra62.md` at clone head `0c1fd6b2c` (branch `claude/ym4d-hard-route`), written by gpt-6.2-astra. This is a research check. It grants no status and changes no standing.

Read in full: the note (352 lines); row 1982 (`gap-m1-astra62.md`, all, for equations (1)-(6)); the crux card (`gap-purity-crux-card.md`, all). Read in part: row 1967 (`gap-direction-fable.md` §§5-6.4: (M-1), the kill tests, the layer, A_R, Lemma ROT); check 1983 (`gap-direction-fable-check-astra62.md`, all); row 700 Lemma T (`gap-seed-limit.md` lines 50-66); row 1600 Lemma HS (`gap-wmix-solve-fable.md` lines 20-40). Not read: rows 839, 849, 1348, 1867, PR 10114, and the Sussman-Alpoge sources the note cites. Those citations are NOT CHECKED below.

Scratch computation (guide only, outside the repository, `python3 -I`, exact integers and `Fraction`): on the 3D torus of side 4 the spatial plaquettes that meet the four edges of one plaquette number 13; the even-parity 1,2 squares on three even rectangles number L1L2L3/2 and are edge-disjoint; the real trace of u -> a u c on H equals 4 Re a Re c on 200 rational pairs; sum_{j>=1} 1/(2j)! < 1. Each of these is also proved by hand below. No step of this check rests on the scratch run.

## 1. Bound (1) and its proof

**Cut identity (2).** I re-derived it. The cut 0|1 has crossing reading w(x_ij g_j y_ij^{-1} g_i^{-1}). Integration over the crossing links gives the product kernel k(x_ij, g_i y_ij g_j^{-1}), that is, K composed with a vertex-gauge average on one boundary. The half integral H and the test f = X_i - b_i are gauge invariant, so the average drops. The two cuts have disjoint time links. Each plaquette of the torus is counted once: spatial ones at slices 1..q in H, at q+1..2q in the reflected H; temporal ones at t = 0 and t = q in K, the others in the two halves. Reflection t -> 1-t maps slice q to q+1 and preserves the Wilson weight, since w(g^{-1}) = w(g). So (2) is one quadratic form <F, KF> with F = fH. **HOLDS.**

**Counting (3).** A spatial edge of a 3D slice lies in 4 spatial plaquettes. Four edges give 16 incidences; p_i is counted four times, so 13 distinct plaquettes. No other plaquette contains two edges of p_i (periods at least 4). Each edge also lies in one temporal plaquette between slices 1 and 2, inside H, and one between 0 and 1, inside K. So 17 readings in H change, each by at most 2 in w. The pointwise ratio is at most e^{34 beta} at fixed interior links; integration keeps it. h(o) > 0 because H is continuous and positive on a compact set. **HOLDS.**

**Factorisation and positivity.** K is a product over bonds, so K = K_B (x) K_o with K_B the four bonds of p_i at cut 0|1. The bond kernel is e^{beta <u,v>}/N with <u,v> = Re(u v-bar) = w(u v^{-1}). Its series is a sum of Gram kernels <u^{(x)n}, v^{(x)n}> with nonnegative coefficients. It converges uniformly. So each factor is a positive operator with a pointwise positive kernel. **HOLDS.**

**K_B W = r_beta^4 W.** Put v = g^{-1} u in the one-link mean. Then the mean of the new link is (int e^{beta w(g)} g-bar dg / N) u = r_beta u, because g -> g^{-1} cancels the imaginary part. The inverse link has mean r_beta u^{-1}. W = Re(s1 s2 s3^{-1} s4^{-1}) is linear in the coordinates of each link, and the four integrations are independent. Under Haar, W is the real coordinate of a Haar quaternion, so int W = 0 and int W^2 = 1/4. Also int w e^{beta w} = int w sinh(beta w) > 0 by g -> -g, and r_beta < 1. **HOLDS.**

**Rank-one bound (4).** K_B is self-adjoint and has W as eigenvector, so it preserves span(W) and its complement. For g = c W/sqrt(v) + g', <g, K_B g> = r^4 |c|^2 + <g', K_B g'> >= (r^4/v)|<W,g>|^2. **HOLDS.**

**(5) and assembly.** W(sgn W - b) = |W| - bW >= 0 since |b| <= 1, and b_i is constant in s because the plaquettes are edge-disjoint. With H >= h(o) and int W = 0, B_i(o) >= h(o) int |W| >= h(o) int W^2 = v h(o). The tensor bound gives numerator >= (r^4/v)<B_i, K_o B_i> >= r^4 v <h, K_o h>, by the nonnegative kernel. The denominator is at most e^{68 beta}<h, K_o h> because int int K_B = 1. The quotient is r_beta^4 e^{-68 beta}/4 = a_beta. **HOLDS.**

## 2. The spectral-measure argument for (7)

**Positivity of R.** K commutes with simultaneous vertex gauges, since w(g x y^{-1} g^{-1}) = w(x y^{-1}). So the gauge-averaged kernel is KP = PKP >= 0. Conjugation by the positive half spatial weight keeps positivity. The kernel is continuous on a compact set, so R is Hilbert-Schmidt and R^T is trace class for T >= 2. **HOLDS.**

**Trace formula.** C_i(s) = Tr(R^{T-s} M_f R^s M_f)/Tr R^T is the one-slice case of row 700 Lemma T (lines 56-66, stated there for the cube L^3; the factorisation proof does not use equal sides). Lemma T is marked PROVED GIVEN (TR) there; the one-slice case is also direct from the layer integration. **HOLDS.**

**Measure and moments.** In an eigenbasis, Tr(R^{T-s} M R^s M) = sum_{j,k} lambda_j^{T-s} lambda_k^s |<e_k, M e_j>|^2. For lambda_j > 0 write this as lambda_j^T (lambda_k/lambda_j)^s; terms with lambda_j = 0 vanish since T-s > 0. The weights are nonnegative and the points lie in [0, inf) because R >= 0. The total mass is Tr(R^T M^2)/Z = E f_i^2 = v_i, and v_i = E[1 - b_i^2] for the conditional-mean choice. **HOLDS.**

**Convexity.** For integer d >= 1 Jensen gives C(d)/v >= (C(1)/v)^d. With C(1) >= a_beta and v <= 1, v (C(1)/v)^d = C(1)^d v^{1-d} >= a_beta^d. **HOLDS.**

**C_i(t) = C_i(T-t).** Cyclicity of the trace (equivalently the exchange of j and k). **HOLDS.** The rate cap m <= -log a_beta follows from a_beta^d <= C e^{-md} for all d. **HOLDS.**

## 3. Information bound (6), (8), mixture bound (9), affinity (10)

**(8).** f_i(Y) and b_i(X_<i) are measurable for (X_<i, Y), so E[u_i f_i(Y)] = E[f_i(X) f_i(Y)] = C_i(t). Cauchy-Schwarz and equal marginals give E u_i^2 >= C_i(t)^2/v_i >= a_beta^{2d}. **HOLDS.**

**(6).** The binary divergence D(p'||p) has second derivative 1/(p'(1-p')) >= 4, so D >= 2(p'-p)^2. The success probability moves by u_i/2. So I(X_i; Y | X_<i) >= E u_i^2/2. The chain rule sums M terms. The choice M = L1L2L3/2 is edge-disjoint: adjacent squares in one plane have opposite parity, and even periods keep parity at the seam. **HOLDS.**

**TV and Pinsker remarks.** |E_P h - E_Q h| <= 2 ||h|| TV and 2 TV^2 <= D. **HOLDS.**

**(9).** Extending P by Q(j|x,y) keeps the divergence. The decomposition D(P_J||pi) + sum_j P_J(j) D(P_{XY|j} || q_j (x) s_j) is exact, and each inner term is I(X;Y|J=j) plus two marginal divergences. Then I(X;Y) - I(X;Y|J) = I(X;J) - I(X;J|Y) <= H(J) <= log K. The data-processing remark on projections is correct. The L^p bound log E_Q L^p >= (p-1)D is Jensen under P. **HOLDS.**

**(10), total variation.** I re-derived the column chain. Each interface carries 3 L2 L3 T crossing plaquettes (one per vertex of the hyperplane and per transverse direction), so k_- = e^{-3 beta L2 L3 T} <= K <= 1/k_-. Deleting one interface costs density at most k_+/k_- = 1/c. The open-chain step kernel K(s,v)h(v)sigma(dv)/norm dominates c h sigma/int h sigma; this is a Doeblin minorisation of mass c at every step (the chain is inhomogeneous, and that is enough). The reading is bounded by 4, so |Cov| <= 8 * 8(1-c')^{j-i}. Var_open Z_L = O(1/L) and the ring costs 1/c (one ring) or 1/c^2 (two rings). Two independent rings give exactly the product of marginals Q_L. Chebyshev with means >= a_beta^d and = 0 gives P_L(E) -> 1, Q_L(E) -> 0. **HOLDS.**

**(10), affinity.** For a nonnegative matrix B = sqrt(P_L), the best product affinity is ||B||_{2->2} = s with nonnegative singular vectors. Row norms give s u_x <= sqrt(P_X(x)) and s v_y <= sqrt(P_Y(y)), so the affinity to Q_L is at least s^3. This is the same step as the lower bound of row 1600 Lemma HS (there nu >= w_0 psi_0^2 for a positive semidefinite kernel); here it is done for singular vectors of a non-symmetric matrix, and the note writes that out. Mixtures: sqrt(sum pi_j q_j s_j) <= sum sqrt(pi_j q_j s_j) and sum sqrt(pi_j) <= sqrt K. Projection to the strings raises affinity by Cauchy-Schwarz on fibres. **HOLDS.**

## 4. The path-series radius (11)

**Lemma ROT identity.** R_omega R_gamma^{-1} u = a u b^{-1} with a = A_omega A_gamma^{-1}, b = B_omega B_gamma^{-1}, the holonomies of the closed loop c = omega gamma-bar at x. The real trace of u -> a u c on H is 4 Re a Re c (for u -> a u b^{-1} this is 4 w(a) w(b); row 1967 Lemma ROT gives the eigen-angles alpha -/+ gamma, and 2cos(alpha-gamma) + 2cos(alpha+gamma) = 4 cos alpha cos gamma). **HOLDS.**

**h_omega >= 0 for every loop.** W_c is a bounded real gauge-invariant slice function for any closed loop, with repeated or reversed edges allowed. The trace formula of §2 at separation s in [1, T-1] is a sum of nonnegative terms. Erasing an immediate reversal leaves the holonomy unchanged. |h_omega| <= 1. **HOLDS.**

**(12).** The (x,x) block of A_R^n is the sum of R_omega over closed walks at x. Translation invariance makes D_n(empty) the same at every site. Discarding walks that leave Q is allowed because every annealed coefficient is nonnegative. **HOLDS.**

**Flat-patch event.** A spatial link lies in six plaquettes, so its conditional density is at least e^{-6 beta}/e^{6 beta}. There are 2 * 3(b-1)b^2 <= 6 b^3 internal links in the two slices. On the event the constant unit test has Rayleigh quotient (1/|Q|) sum over oriented internal bonds of w(A_e B_e^{-1}) >= 6(1-1/b)(1-eta). The even trace of the real symmetric A_Q is at least the top eigenvalue to the power 2k, and nonnegative elsewhere. The coefficients are expectations of bounded continuous cylinder functions, so the bound passes to weak limits at each k. **HOLDS.**

**Tree bound.** With w = u/(1+5u^2): w > 1/6 iff (5u-1)(u-1) < 0, and 6wu < 1 iff u^2 < 1. On the 6-regular tree, g - wAg = 1_rho holds off rho (u^D - w(u^{D-1} + 5u^{D+1}) = 0) and at rho (1 - 6wu). Since g >= 0 and A >= 0 entrywise, g >= sum_{n<=N} (wA)^n 1_rho, which bounds the weighted walk count. Each lattice walk lifts uniquely to the universal cover and its coefficient equals that of its reduced path. So sum_n w^n D_n(gamma) <= (1-6wu)^{-1} sum_j u^j N_j(gamma). Divergence of the left side and the count 6 * 5^{n-1} give radius exactly 1/5. The condition u < 1/sqrt 5 is not used; it is harmless. **HOLDS.**

**"Which comparison fails".** Given (11), any series with coefficients >= c z^{|omega|} on long nonbacktracking paths, z > 1/5, diverges. **HOLDS for the stated class.**

## 5. The matching-label extension

**Positivity with labels.** For an accepted string L, W_c 1{ell = L} is a bounded real gauge-invariant slice function, so each term is nonnegative. The events are disjoint and sum_L E|...| <= 1, so countable summation is valid. **HOLDS.**

**The operator B.** (B^n) on directed edges chains e_0 = (u_0,v_0), (v_0,v_1), ... with no backtrack. The diagonal forces v_{n-1} = u_0, so Tr B^n sums each cyclically nonbacktracking closed walk once per root, with real trace 4 W_c(A) W_c(B). Each is a rooted nonbacktracking closed walk, and translation invariance of the translated rule gives E Tr B^n/(4|Q|) <= the restricted rooted sum. **HOLDS.**

**(13).** From lambda h_uv = s_v - R_vu h_vu applied to (u,v) and (v,u) and R_vu R_uv = I: (lambda^2 - 1) h_uv = lambda s_v - R_vu s_u. Transporting and summing over u ~ v gives (lambda^2 - 1) s = lambda A s - D s. For lambda != +-1, s = 0 forces h = 0. The converse construction reproduces s and the edge equation; I verified both lines. **HOLDS.**

**|lambda|^2 <= 5.** s* A s and s*(D-I)s are real (A real symmetric, D real diagonal). The quadratic in lambda has real coefficients, so a nonreal root comes with its conjugate and |lambda|^2 = s*(D-I)s/||s||^2 <= 5. **HOLDS.**

**Trace lower bound.** Tr B^{2k} is the sum of lambda^{2k} with algebraic multiplicity (triangularisation). Real eigenvalues, including +-1, give nonnegative terms. There are at most 4 * 6|Q| = 24|Q| eigenvalues, each nonreal one with |lambda^{2k}| <= 5^k. **HOLDS.**

**(14) and the radius.** At the flat field the constant test gives s_0^2 - 6(1-1/b)s_0 + (6(1-1/b) - 1) <= s_0^2 - 6(1-1/b)s_0 + 5, with limit (s_0-1)(s_0-5) < 0. A rule that is constant and accepted near the identity opens every internal bond there, and continuity keeps the sign. The pencil is positive for large lambda, its least eigenvalue is continuous, so it vanishes at some real lambda* > s_0 > sqrt 5, an eigenvalue of B. Then E Tr B^{2k} >= p_Q s_0^{2k} - 24|Q| 5^k. For s_0 > max(sqrt 5, 1/z), z^{2k} times the rooted sum tends to infinity. The connector version maps each cyclic closed walk injectively to (direction, path of length 2k-1). The statement for each of the six tests separately is conditional on cubic symmetry, as the note says. **HOLDS.**

**Infinite-volume passage.** The one-link conditional density is at most e^{12 beta}, so finite marginals have density at most e^{12 beta h}, uniformly in the torus, and the bound passes to weak limits. L^1 approximation then gives convergence of bounded Borel local tests. This covers the label indicators in (14) and the sign-string entropies in (6). **HOLDS.**

## 6. The centred version

**Density continuity.** The full log weight changes by at most 6 beta sum |u_e - v_e| (telescoping in each plaquette, chord length invariant). Marginal densities lie in [e^{-12 beta h}, e^{12 beta h}]. p_Q is invariant under independent vertex gauges on the two patches. **HOLDS.**

**K_B >= c_Q |P_a><P_a|.** The kernel prod_e e^{beta u_e.v_e}/N = sum_alpha gamma_alpha u^alpha v^alpha with every gamma_alpha > 0 (beta > 0). P_a = W^2 - 2W(a)W + W(a)^2 uses a fixed finite monomial set with coefficients bounded on |W(a)| <= 1. Weighted Cauchy-Schwarz gives the bound uniformly in a. **HOLDS.**

**J_Q(a,a) >= j_Q > 0.** phi is gauge invariant under all vertex gauges (gauges off Q do not touch internal links). On its support P_a <= 16 eps^2 by gauge invariance of P_a and the four-link telescoping bound. E phi >= 1/L. With the H ratio at most L = e^{12 beta |B|}, int P_a f H <= h(o)(16 eps^2 L - v/L) <= -h(o) v/(2L), with a sign uniform in o. The tensor bound and the nonnegative kernel give numerator >= c_Q (v/(2L))^2 <h,K_o h>, denominator <= L^2 <h,K_o h>. The quotient is int int phi phi J_Q, which tends to J_Q(a,a) by continuity and separate gauge invariance. j_Q = c_Q v^2/(4L^4). The neighbourhood U of gauge-equivalent pairs follows from the common modulus. **HOLDS.**

**Covariant top-eigenvalue equality.** <psi, A_Q psi> <= sum |psi_x||psi_y| <= lambda_Q ||psi||^2. Equality forces a positive scalar top eigenvector (connected graph) and q_x = a_xy q_y b_xy^{-1} on every edge, that is a = q.b. The converse builds an attaining vector. Bipartite parity makes the norm equal the top eigenvalue. **HOLDS.**

**(15).** Every closed-walk covariance is nonnegative (§2 applied to the centred loop), so walks leaving Q may be dropped. Inside Q, sum of covariances = int J_Q (1/4) Tr A_Q^{2k}. Split: on U' the integrand is >= (j_Q/2) s'^{2k}; on U \ U' it is >= 0; off U it is >= -C_Q * 4|Q| s_Q^{2k}. Dividing by 4|Q| gives (15). With s' > max(s_Q, 1/w) the series diverges at w > 1/6. **HOLDS.**

**Lag-d convexity.** For each centred loop, c(d) >= v (c(1)/v)^d >= c(1)^d since v <= 1. The power-mean inequality gives N-hat_n(d) >= N-hat_n(1)^d/(6 * 5^{n-1})^{d-1}, hence limsup of the n-th root >= 5^d/5^{d-1} = 5. **HOLDS.**

## 7. Twins, the weights, and the scope

**U(1) at the same threshold.** The circle rotation has normalised trace cos(theta_A - theta_B) = cos cos + sin sin. Both products have nonnegative means by the positive transfer (kernel e^{beta u.v} on S^1). Degree 6 and branching 5 are lattice facts. The flat-patch test, labels, density bound (Haar variance 1/2) and the equality case (vertex phases) carry over. The information bound carries over with v = 1/2 and the circle one-bond mean. **HOLDS.**

**5D threshold 1/7.** A 4D spatial slice has degree 8 and branching 7. With w = u/(1+7u^2), w > 1/8 iff (7u-1)(u-1) < 0. In (13), |lambda|^2 <= 7 and the pencil needs sqrt 7 < s_0 < 7. **HOLDS.** Addition (not stated in the note, my derivation): the information bound also carries over in 5D with changed constants (21 spatial plus 4 temporal readings, e^{50 beta}, one-link floor e^{-16 beta}).

**r_beta > 1/5 and beta/4 > 1/5 for beta >= 1.** beta/4 >= 1/4. d r_beta/d beta is the tilted variance of w, positive. At beta = 1, int w sinh w >= int w^2 = 1/4 and int cosh w <= 1 + (sum_{j>=1} 1/(2j)!) int w^2 < 5/4, using (2j)! >= 2^j, strict for j >= 2. So r_1 > 1/5. **HOLDS.**

**Independent chains (scope paragraph 1).** P^s(a,b) = (1 + r^s ab)/2; correlation q = (r^t + r^{T-t})/(1 + r^T) <= 2r^d; the Walsh expansion gives the covariance bound; the binary inequality gives I >= M q^2/2. **HOLDS.**

**Scope of (k1), (k2), (k5), (k6), and the GUESSED paragraph.** Labelled ARGUED and GUESSED in the note. **NOT CHECKED.**

**CITED paragraphs (rows 839, 849, 1348, 1600 attribution text, 1867, PR 10114, Sussman-Alpoge line numbers).** **NOT CHECKED.**

## Answers

**(a) Classes of arguments, or the Wilson covariance itself?** The obstructions exclude the stated classes only. They are consistent with (M-1r). The proofs do establish three true facts about the Wilson law, and none of them conflicts with exponential decay for a fixed pair F, G:
1. Cov(X_p, X_p o tau_t) >= a_beta^{d}. This caps any rate in (M-1r) at m <= -log a_beta = 68 beta + log 4 + 4 log(1/r_beta). It is a lower bound that itself decays exponentially.
2. The mutual information of the two slices grows at least like M a_beta^{2d}/2. This is volume-extensive. The note's independent-chain example proves that such growth coexists with uniform exponential covariance decay.
3. Sums of loop covariances over nonbacktracking paths of length n grow like 5^n at each fixed lag. This is spatial entropy of long loops. (M-1r) lets C(F,G) depend on the test, so it says nothing about these sums.
The obstructions hold at every beta > 0. The information obstruction therefore also holds where clustering is expected (small beta; recalled context, not load-bearing). So it is a statement about the method, not about the truth of (M-1r).

**(b) Same in 4D U(1) and 5D SU(2)?** Yes. Every step uses only: positivity of the transfer for a kernel e^{beta u.v} on a sphere, Haar symmetry, the finite-energy floor, and lattice counting. 4D U(1) gives the same radius 1/5 and an information bound of the same form. 5D SU(2) gives the radius 1/7, from the counting alone, and the information bound with other constants. No step reads the commutator, the centre, or a transition. Under the crux card's twin test (§3) these steps read the lattice and the Haar measure, not the law. They are twin-blind. The coupling at which a named bond weight crosses the radius depends on the group only through the one-bond harmonic. This is a Haar-measure number and does not locate a transition.

**(c) What do they leave open for (M-1r)?**
- Dynamic arguments: bounds that act on the time transfer restricted to the span of local insertions (a contraction or spectral bound on that space), rather than comparing the joint law of two whole slices with a product or a small mixture. Neither (9) nor (10) touches these.
- Expansions with signed cancellation between paths before absolute values, or with path weights that depend on the history (repeated visits, self-avoidance, the nonlinear one-link law). The class in (11) needs a deterministic weight >= c z^{|omega|} on every long nonbacktracking path. A weight that is zero on non-self-avoiding paths is outside it. Whether such a sum survives is NOT CHECKED here. The note's GUESSED paragraph names this option.
- Multiscale arguments whose effective per-step weight after blocking is below the radius.
- Conditional-law comparisons on finite boxes under different boundary data (Dobrushin-Shlosman type), and estimates for named pairs with C(F,G) growing with support.
Each of these still owes the twin test. The obstructions supply no group-reading step.

## Verdict table

| # | Claim | Verdict | Note |
|---|---|---|---|
| 1 | Cut identity (2) | HOLDS | Re-derived; one quadratic form under reflection |
| 2 | Counting (3): 13 + 4, e^{34 beta} | HOLDS | 13 also enumerated exactly at side 4 (guide) |
| 3 | K = K_B (x) K_o, positive operators, positive kernels | HOLDS | Gram series |
| 4 | K_B W = r_beta^4 W, v = 1/4, 0 < r_beta < 1 | HOLDS | |
| 5 | Rank-one bound (4) | HOLDS | |
| 6 | (5) and bound (1), a_beta = r^4 e^{-68 beta}/4 | HOLDS | |
| 7 | Positivity and compactness of R | HOLDS | KP = PKP |
| 8 | Trace formula (Lemma T slice case, rectangles) | HOLDS | Lemma T is PROVED GIVEN (TR) in row 700 |
| 9 | Spectral measure, mass v_i, moments C_i(s) | HOLDS | |
| 10 | Convexity step (7) | HOLDS | |
| 11 | C_i(t) = C_i(T-t); rate cap m <= -log a_beta | HOLDS | |
| 12 | (8) | HOLDS | |
| 13 | Binary inequality, chain rule, (6), M = L1L2L3/2 | HOLDS | |
| 14 | TV and Pinsker remarks | HOLDS | |
| 15 | Mixture bound (9), projection, L^p corollary | HOLDS | |
| 16 | (10) total variation via the column chain | HOLDS | Doeblin minorisation c = k_-/k_+ |
| 17 | (10) best-product and mixture affinity, s^3 bound | HOLDS | Same step as Lemma HS lower bound |
| 18 | Lemma ROT trace identity, h_omega = E[W_c W_c] | HOLDS | |
| 19 | h_omega >= 0 for every loop, <= 1, reversal erasure | HOLDS | |
| 20 | (12) | HOLDS | |
| 21 | Flat-patch event and divergence for w > 1/6, limits | HOLDS | |
| 22 | Tree bound with g(v), radius (11) | HOLDS | u < 1/sqrt 5 unused |
| 23 | Exclusion of the stated path class | HOLDS | For the stated class only |
| 24 | Label-restricted coefficients nonnegative | HOLDS | |
| 25 | Tr B^n as cyclic nonbacktracking sum | HOLDS | |
| 26 | Eigenvalue identity (13) and converse | HOLDS | |
| 27 | abs(lambda)^2 <= 5 for nonreal lambda | HOLDS | |
| 28 | Trace lower bound -24 abs(Q) 5^k | HOLDS | |
| 29 | Pencil root above s_0, (14), connector tests | HOLDS | Six separate tests conditional on cubic symmetry |
| 30 | Infinite-volume passage via density upper bound | HOLDS | |
| 31 | Density continuity and gauge invariance of p_Q | HOLDS | |
| 32 | K_B >= c_Q abs(P_a)(P_a) | HOLDS | Needs beta > 0 |
| 33 | J_Q(a,a) >= j_Q > 0, neighbourhood U | HOLDS | |
| 34 | Covariant top-eigenvalue equality case | HOLDS | |
| 35 | (15) and centred radius at lag one | HOLDS | |
| 36 | Lag-d convexity, N-hat_n(d) root bound | HOLDS | |
| 37 | U(1) twin: same threshold 1/5 | HOLDS | |
| 38 | 5D twin: threshold 1/7 | HOLDS | Information bound also transfers (addition) |
| 39 | r_beta > 1/5 and beta/4 > 1/5 for beta >= 1 | HOLDS | |
| 40 | Independent-chain separation example | HOLDS | |
| 41 | Scope of (k1), (k2), (k5), (k6) (ARGUED) | NOT CHECKED | |
| 42 | GUESSED paragraph on repeated-visit weights | NOT CHECKED | |
| 43 | CITED prior rows and Sussman-Alpoge line references | NOT CHECKED | |

Counts: HOLDS 40, HOLDS WITH CORRECTION 0, FAILS 0, NOT CHECKED 3.

RESULT: Row 1985 checks out. All 40 proof claims HOLD by hand (no corrections, no failures; 3 ARGUED/GUESSED/CITED items NOT CHECKED). The obstructions exclude only static whole-slice product/mixture comparisons and nonnegative-weight nonbacktracking path sums with weight above 1/5. They are consistent with (M-1r): the only bound on the Wilson covariance itself is the rate cap m <= -log a_beta. They are twin-blind (same radius 1/5 for 4D U(1); 1/7 in 5D SU(2) from counting only). (M-1r) stays open for dynamic, signed-cancellation, history-dependent and multiscale arguments.
