# Check of library/gap-conj-astra62.md (row 1969) — FINISH row 1972

Read in full: `library/gap-conj-astra62.md` (663 lines, row 1969); `library/gap-return-fable.md` (306 lines, row 1962); `library/gap-return-fable-check-astra62.md` (103 lines, check 1965); `library/gap-return-astra62-check-opus.md` (187 lines, check 1966). Read in part: `library/gap-gdt-fable.md` (row 1955) L75-L255 (sections 3, 4: setting, Theorem TG, factorisation T_h = kappa^-1 A* tau_h A, (TG1)-(TG3)), L358-L480 (section 6, with 6.4 (GD-T-1)), L604-L662 (9.1, TG-inf); `library/gap-return-astra62.md` (row 1963) L53-L217 ((1)-(6)) and L271-L430 (obstruction (9), constants, averaging, consequence); `library/gap-solve2-astra62.md` (row 1145) L7-L53 (section 1, (1)-(4), the definitions of eta and b_beta) and L198-L236 (section 5, (16)-(18)); `library/gap-solve2-check-opus.md` (check 1146) grep lines for (16), (17): both HOLDS there.

Checker: Claude Opus 5.5, laptop subagent. Target author: gpt-6.2-astra. This is a cross-provider check. It grants no status.

## Plan

1. Read row 1969 in full. Read the cited parts of rows 1955, 1962, 1963, 1145 and checks 1965, 1966, 1146.
2. Check every PROVED step line by line. Give one verdict per step.
3. Use exact rational computation and float guides only as guides (scratch folder, not committed).
4. Answer the reduction question. Write the summary and the RESULT line.

Method. I re-derived each step by hand. Guides (not proof steps), in the session scratchpad `c1972/guide2.py`, run with `python3 -I` (no numpy or sympy on the laptop, so pure Python):

- Exact rational (Fraction) test of (3b) after cyclic reduction. For even N, the left side of (3b) equals Tr((S^T X S X)^(N/2)) and the right side equals Tr(X^(N/2) S^T X^(N/2) S). 200 random rational X = F F^T and permutations S, with N/2 = 1 to 4: no violation (largest ratio exactly 1, at N/2 = 1, where both sides are equal).
- Float guides: (3c) on Gaussian pairs (no violation); the cosh scaling; the two ratio bounds of the (3a) proof; the per-component Gaussian factor of (4).

## 1. "What matched links already determine" (L59-L73). HOLDS

- A coordinate rectangle has four sides. Each side lies on one coordinate line of N links. So it reads at most 4N distinct positive links, also with windings. Its holonomy is a function of these links. So the joint marginal on these links fixes the whole holonomy law. Correct.
- With n = 4N^4 and m = floor(alpha n), 4N <= m for large N. So a matched law has every rectangle law of Wilson, and P-AR for the matched law is equivalent to P-AR for Wilson on that torus. Correct.
- The last sentence (a temporal source may use every spatial link in every layer) is a remark. It is true: P-TG tests read order n links, so o(n) marginals do not fix them.

## 2. Interpolation with prescribed Wilson paths (L75-L306)

### 2.1 Field and background (L111-L122). HOLDS

- l = L^k <= sqrt(y) < L l and f = 1/y give l^2 f in (L^-2, 1]. Correct.
- chi is +1 on 4l sites, -1 on the next 4l, 0 on the rest of the period d. a(t+1) - a(t) = chi(t) and the zero period sum make a periodic.
- B_2(x) = exp(I f a(x_1) chi(x_2)), all other links 1. The links commute. F_12(x) = f chi(x_2)(a(x_1+1) - a(x_1)) = f chi(x_1) chi(x_2). F_(2,0) = F_(2,3) = 0, since B_2 does not depend on x_0, x_3. Only the 12-curl is nonzero. Correct.
- Over one period in direction 1 or 2, chi is nonzero on 8l sites. So a time segment of d layers on an active axis has at most 8l nonzero background curls over one transverse link. Correct.
- This is the signed profile of the 1965 repair, with a zero interval of length d - 8l >= 8l.

### 2.2 Segments, interpolation and link error (L124-L145). HOLDS

- A_0 = 1 and A_d = (D B_d^-1) B_d = D. So the product of the d links U_r = A_r^-1 A_(r+1) is D.
- U_r = Z_r^-1 B_r^-1 R^(1/d) B_(r+1) Z_(r+1), with R = D B_d^-1. The shortest logarithm of R has norm at most pi. So the root step R^(1/d) has chord at most pi/d. Left and right multiplication by unit quaternions are isometries. Each jitter has chord at most 1/d. The triangle inequality gives |U_r - b_r| <= (pi + 2)/d = e, with b_r the background link. Correct. The bound holds pointwise for every value of D.

### 2.3 Network marginal and cycle rank (L147-L158). HOLDS

- On a prescribed segment, set g_0 = g_d = 1 and fix the interior gauges by the partial products. Then the constructed links and the Wilson links agree after this gauge. The segment interiors are disjoint. So the two restrictions to the network lie on one site-gauge orbit, sample by sample.
- The site gauges g are Haar and independent of both fields. So g_0 g is Haar and independent of the Wilson field. Wilson is gauge invariant. So the network marginal is the Wilson marginal. Correct.
- A tree attachment adds no cycle. So the gauge extends along it for any link values. Correct.
- The coarse graph has v = (N/d)^4 vertices and 4v edges. It is connected. Its cycle rank is 4v - v + 1 = 3v + 1. Subdivision and tree attachment do not change it. Correct.

### 2.4 Temporal sources and P-TG (L160-L231). HOLDS

- **K_*.** A time-like plaquette chord changes by at most 4e when its four links are replaced by background links. The background chord is |1 - exp(I f)| <= f on at most 8l layers of a d-layer segment, and 0 elsewhere. With (a + b)^2 <= 2a^2 + 2b^2, the sum over d layers is at most 16 l f^2 + 32 d e^2. Correct, on every axis.
- **Free lines.** On a free time line the segment products D are independent Haar and independent of everything else. The anchor gauge gamma_x is Haar. So Q_0 = gamma_x is Haar, and Q_(j+1) = Q_j D_j with fresh Haar D_j. By induction all Q_j are independent Haar. This holds on the open lift, also when the last boundary is the periodic copy of the first. Conditioning on spatial links, prescribed data, their anchors and jitters does not touch these variables. Correct.
- **Conditional Haar transport.** The transport at offset r is a function of (Q_j, Q_(j+1)). Simultaneous left multiplication of the pair left-multiplies the transport. The pair law is invariant under it. So the transport is conditionally Haar. Correct.
- **Free endpoint.** A prescribed time line has all three transverse coordinates divisible by d. Two neighbours differ by one in one coordinate. With d >= 2 they cannot both be prescribed. So each spatial edge has a free endpoint line. The two lines are distinct and independent. The Haar mean is the zero four-vector. So the framed link and K_(t,l) have conditional mean zero. Correct.
- **Groups and colours.** The group (j, l) is a function of the boundary variables j, j+1 at the free endpoints. It is centred. Schwarz with sum over the segment of |K|^2 <= K_* gives |X_(j,l)| <= K_*^(1/2) (sum |h|^2)^(1/2). The 12 colours are 3 directions x 2 start parities x 2 segment parities. Within one colour, two groups use disjoint sets of independent free variables: different links of one matching share no site, and segments j, j+2 share no boundary. So the groups are independent. For a centred X with |X| <= a, convexity gives E e^(tX) <= cosh(ta) <= e^(t^2 a^2/2). Hoelder with 12 equal exponents gives exp(12 K_* t^2 ||h||^2/2). Correct. The six matchings need even N; the note assumes it.
- **Windows.** A window of fewer than N layers splits into at most two parts. Each part pads with zero sources to distinct whole segments. Reanchoring: the old anchor Haar times a raw transport to the new anchor is Haar and independent of the raw field. The framed variables read only the anchor gauges. So each part keeps its law. Cauchy-Schwarz at 2t gives the variance proxy 24 K_*. Correct.
- **Constants.** 24 y K_* = 384 l/y + 768 (pi+2)^2 y/d. With l^2 <= y, l/y <= 1/l. With l >= 3072 and d >= 6144 (pi+2)^2 y, each term is at most 1/8. So 24 y K_* <= 1/4. Correct. (The step l/y <= 1/l is not written; it uses l <= sqrt(y).)

### 2.5 P-GD and P-AR for eta (L248-L257). HOLDS

- d >= 4 (pi+2) y gives 4e <= 1/y, so v = f + 4e <= 2/y and y q_p <= y v^2/2 <= 2/y <= 1 for y >= 2.
- P-GD: y sum t_p q_p <= sum t_p <= -2 sum log(1 - t_p) pointwise. Correct.
- P-AR: removing the A elementary squares of the lifted sheet one at a time gives |1 - U_C| <= A v, also with windings. So q_C/A <= min(2/A, A v^2/2) <= v (geometric mean). Then y q_C/(RT) <= y v <= 2, and e^(2s) <= (1-s)^-2. Correct.

### 2.6 Blocked face (L259-L283). HOLDS

- For z_1 = z_2 = 0 mod d, the box Q_k(z) of Corollary CC-k has in-plane coordinates in [0, 2l - 1], inside the constant patch where chi(x_1) = chi(x_2) = 1. There a_2 = f x_1. This is the constant-curvature cochain. CC-k (check 1965 HOLDS) gives angle l^2 f in (L^-2, 1] and nonzero means. So the background cost is at least q_* = 1 - cos(L^-2).
- The box inputs depend only on L, k, f, that is on y. Continuity of the finite block composition at inputs with nonzero means gives a radius rho(y). Then d is increased (in multiples of 8 l) until e < rho. The order of choice is valid. Gauge covariance keeps the cost. Each eta sample is within e of the background linkwise, so the cost is at least q_*/2 pointwise.
- |W| = (N/d)^2 (N/l)^2 = w n with w = 1/(4 d^2 l^2). Correct. The fraction of coarse 12-faces is l^2/d^2 > 0.
- s_0 (y - k delta_2) q_*/2 > c_0 + 1 gives a violation of (c) at every label y' >= y - k delta_2, already from one face. Correct.

### 2.7 Density of eta (L285-L306). HOLDS (the prescribed-version paragraph NOT CHECKED; not load-bearing)

- Links to partial products is a Haar-preserving bijection. A_d = D is Haar. Given D, each A_r (0 < r < d) is a translate of Z_r, with density at most J_0. So the segment density is at most J_0^(d-1). Marginals keep the bound. Segments are independent, and a set S meets at most |S| segments, so the bound J^|S| holds. Gauge averaging keeps it. Correct.
- The prescribed version's absolute continuity cites row 1866. I did not check it. The main law sigma uses only the all-free eta.

## 3. All small marginals (L308-L357). HOLDS

- Row 1963 (1)-(3) (check 1966 HOLDS) needs: Wilson conditional density on A at least K^-|A| with K = e^(12y) (six faces per link, cost at most 2, normaliser at most 1), and eta marginal density at most J^|A|. Both hold here.
- epsilon = tau/C_(n,m) gives epsilon |P| <= tau mu. With x = min(1/2, b/[8(1+JK)]) and alpha = min(1/2, b/[8 log(1/x)]): log C <= m log(1/x) + n(1+JK)x <= bn/8 + bn/8 = bn/4. So epsilon >= e^(-bn/2). Correct.
- TV(sigma, mu) <= epsilon(1 + C)/2 <= (epsilon + tau)/2 <= tau. Correct.
- Site-gauge averaging keeps matched marginals (gauges act link by link and Wilson is invariant), TV and the domination. Correct.
- (6) of row 1963 needs eta supported on y q_p <= 1 (true pointwise here) and tau <= tau_y (true for large N). It gives P-GD with exponent 3/2 <= 2. Correct.
- **(1).** sigma >= (1 - tau) mu + epsilon eta. On eta the exponent is at least s_0 (y - k delta_2)(q_*/2)|W| = (c_0 + g)|W| = c_0|W| + bn. With log epsilon >= -bn/2 this gives (1). Correct. Only the eta part is used, so the zero-mean convention of the block does not matter.

## 4. (2): A(sigma) = A(mu) and the time test of sigma (L359-L392). HOLDS

- A(sigma) = A(mu): section 1, with 4N <= m.
- **Sign symmetry.** On even N, the central gauge (-1)^(parity of x) on the anchor slice sends phi_(t,l) to gamma_x phi gamma_(x')^-1 = -phi, since x, x' have opposite parity. So K -> -K. Every gauge-invariant law (mu, eta, sigma after averaging) is symmetric. So each numerator is E[cosh(y<h,K>) - 1], with a nonnegative integrand. Correct.
- sigma <= (1 + tau) mu + epsilon eta and sigma >= (1 - tau) mu. With T(eta) <= 1/4 this gives (2). T(eta) <= 1/4: E_eta e^(y<h,K>) <= exp(24 y K_* u) <= e^(u/4), and e^(u/4) - 1 <= (e^u - 1)/4 by convexity. Correct.
- The remark on windows of o(N) layers (O((T+1)N^3) links) is correct.

## 5. The time reserve (3a) on the bare Wilson torus (L394-L531). HOLDS WITH CORRECTION (one justification)

This is a new finite-torus result. It proves P-TG for the bare Wilson law on every sufficiently large even cubic torus, with a strict reserve. Row 1955, 4.2 ("Not proved on a torus") and row 1962, 3.1 said this was open. I checked it with special care.

- **Cited trace ratio.** Row 1145, (17) (check 1146: HOLDS) gives 1 <= Tr T^T / Tr(P T^T) <= [1 + eta(T/(7 b_beta))]^(n^3), with eta(x) = sum_(d>=2) d^2 e^(-(d-1)x) and b_beta = 1 + 6 beta (row 1145, (1), (2)). The plaquette weight there is exp(beta Re U_p), so beta = y. Row 1145's transfer is M C M, the same operator as row 1955's T_0 up to a scalar, and the ratio does not see the scalar. With n = T = N this is the displayed xi_N. Correct. xi_N <= N^3 C e^(-N/(7(1+6y))) for N >= 7(1 + 6y). So xi_N is smaller than every inverse power of N. Correct.
- **Polar step.** F = X^(1/2) V with V a partial isometry and V V* the support projection of X. So T_h = V* (X^(1/2) S_h X^(1/2)) V, and the nonzero singular values agree. Correct.
- **(3b).** G(z) = X^(Nz/4) S_h X^(Nz/4). On Re z = 0 the norm is at most 1. On Re z = 1 the Hilbert-Schmidt norm is at most ||X^(N/4) S_h X^(N/4)||_2. At theta = 2/N, 1/p = theta/2 = 1/N. The dual test a_i -> a_i^(p'(1 - z/2)) with p' = N/(N-1) gives a_i at theta, trace norm 1 on Re z = 0 and HS norm 1 on Re z = 1. Three lines gives ||G(theta)||_N <= M^(2/N). This is standard complex interpolation. Correct. Exact rational guide: no violation.
- **Affinity.** Y = X^(N/2) has a nonnegative real kernel (N/2 is an integer power of a nonnegative kernel). ||Y||_2^2 = Tr X^N = Tr T_0^N = D_0. Tr(Y S* Y S) = integral of Y(v,w) Y(v+h, w+h). So the ratio is the affinity of P = Y^2/D_0 and its translate by (h,h). The first marginal is X^N(v,v)/D_0. Correct.
- **Variance V_y.** In the cyclic chain behind X^N(v,v), v enters only exp(-y|v - phi_N|^2 - y|v - phi_1|^2). So given the sphere variables, v_l is Gaussian with mean (phi_N + phi_1)/2 and component variance 1/(4y). The mean has norm at most 1. So the variance in a unit direction is at most 1/(4y) + 1 = V_y. Correct.
- **(3c).** With Z centred at the midpoint of the two means: r = integral of Z(P - P_h). Schwarz with (sqrt P + sqrt P_h)^2 <= 2(P + P_h) and E Z^2 <= V_y + r^2/4 under each law gives r^2 <= 2(1 - a)(4V_y + r^2). So a <= 1 - r^2/(8V_y + 2r^2) <= exp(-min(r^2,1)/(8V_y + 2)). Correct. Float guide on Gaussian pairs: no violation.
- **All layers.** The window has fewer than N layers, so the seam layer lies outside it. Temporal gauge from the window anchor gives e^(-u) E_mu e^(y<h,K>) = Tr(Pi prod_t T_(h_t))/Z. Pi is a contraction. Trace Hoelder (the Horn-Weyl argument written there is standard) gives at most prod_t ||T_(h_t)||_N. With ||T_0||_N^N = D_0, the bound is (D_0/Z) prod_t a_t^(1/N). There are 3N^3 spatial links per slice, so sum_t min(r_t^2, 1) >= min(2u/(3yN^3), 1). A case split on u <= 1 and u > 1 gives the exponent -gamma_N min(u,1). So (3d) holds. Correct.
- **From (3d) to (3a).** Case u >= u_* = gamma_N/16: xi_N <= gamma_N^2/32 gives exponent <= -v with v = gamma_N min(u,1)/2 <= 1/2. Then the ratio is 1 - (1 - e^-v)/(1 - e^-u) <= 1 - gamma_N/4. Correct. Case u < u_*: scale h by sqrt(u_*/u). The power series gives cosh(sqrt(a) z) - 1 <= a (cosh z - 1) for 0 <= a <= 1. Then the ratio is at most (1 - gamma_N/4)(e^(u_*) - 1)/u_*. **Correction (L530).** The note justifies (e^(u_*) - 1)/u_* <= 1 + 2u_* by "e^v <= 1 + 2v on that interval". That fact gives only (e^v - 1)/v <= 2. The correct reason: e^v <= 1 + v + v^2 on [0, 1], so (e^v - 1)/v <= 1 + v <= 1 + 2v. The inequality is true (float guide on (0, 1/2]). Then (1 - gamma/4)(1 + gamma/8) <= 1 - gamma/8. (3a) holds.
- The reserve gamma_N/8 is of order N^-4. tau = e^(-bn/4) is exponentially small in N^4. So the reserve exceeds 2 tau for large N. Correct. The threshold N_0 is very large (b contains w = 1/(4 d^2 l^2) with d of order y), but finite.

## 6. Consequence for the exact conjunction (L533-L539). HOLDS WITH CORRECTION (scope wording)

- Forward: any law with matching through m >= 4N has Wilson rectangle laws. So P-AR for it gives P-AR for Wilson.
- Reverse: if A(mu) <= 1 then A(sigma) <= 1; T(sigma) <= (1 + tau)(1 - gamma_N/8) + tau/4 < 1; P-GD by (6); matching through m. So sigma is in the class, and (1) holds.
- **Correction (scope).** The "if and only if" is for a matching threshold m with 4N <= m <= floor(alpha n), on even cubic tori with N >= N_0(y), at y >= y_0(s_0, c_0, y_a, delta_2, L). The note says "with the stated matching through m", so the body is exact. For a general o(n) threshold m(n), the reverse direction holds once m(n) <= alpha n. The forward direction needs m(n) >= 4N. The Summary and RESULT should state the 4N <= m condition.

## 7. (4) from P-TG by Gaussian integration (L541-L570). HOLDS

- r = min(R,T), t = max(R,T), time along the long side. If rt >= y then y q_C/(rt) <= 2, and e^(2s) <= (1-s)^-2 <= (1-s)^(-2r).
- Otherwise t < y < N, so the window is shorter than the period, and r < N, so the r spatial links are distinct.
- In the temporal frame U_C = Phi(0) Phi(t)^-1. Telescoping with isometries gives |Phi(0) - Phi(t)| <= sum_j |Delta_j|. Schwarz gives 2 q_C <= r sum_j |Delta_j|^2. Correct.
- The source h_(a,j) = v_j/y on the r strips turns P-TG into E e^(<v,Delta>) <= e^(t||v||^2/(2y)). Gaussian v with component variance s y/t gives E_v e^(<v,Delta>) = exp(s y sum|Delta|^2/(2t)) and, per scalar component, E e^(t g^2/(2y)) = (1-s)^(-1/2). There are 4r components. Fubini gives (1-s)^(-2r). Correct (float guide on the factor).
- sigma has P-TG unconditionally, by (2) and (3a). So (4) holds for sigma, and also for Wilson itself, since A(sigma) = A(mu). Power 2 holds for min(R,T) = 1 and for RT >= y. Correct.

## 8. (5): the sharp probability (L572-L603). HOLDS

- **Necessity.** Let nu(E) = p and let nu(.|E) have the Wilson marginals through m >= 4N. For the nonnegative f = e^(sX) - 1 of a rectangle, E_nu f >= p E_mu f. P-AR for nu gives p A(mu) <= 1. With p <= 1 this gives p <= 1/max(1, A(mu)). Correct, and it holds for every law, with or without the coarse violation.
- **Attainment.** nu = p_* sigma + (1 - p_*) flat orbit. On the flat orbit every plaquette is 1, every temporal chord is 0 and every rectangle cost is 0. P-GD and P-TG are linear in the law, and both parts satisfy them. The P-AR numerator is p_* times the Wilson numerator, so A(nu) = p_* A(mu) <= 1. Correct.
- **The event q(U_(p0)) > 0.** sigma is absolutely continuous (mu, eta and each R_A are). The set U_(p0) = 1 is Haar-null: for fixed other links it fixes one link to a point. So sigma(q > 0) = 1 and the flat part has q = 0. Hence nu(E) = p_* and nu(.|E) = sigma exactly. This holds for every queried set. Correct.
- **Violation kept.** log E_nu[...] >= c_0|W| + bn/2 + log p_*. The excess is extensive. Correct.
- **Volume-free bound.** Shapes with min = 1 or RT >= y give ratio at most 1 (section 7 above). Unresolved shapes have area >= 4, so X <= y/2. Convexity gives numerator <= s(e^(y/2) - 1), and the denominator is >= 2s. So p_* >= min{1, 2/(e^(y/2) - 1)}. Correct.

## 9. Volume convention (L605-L621). HOLDS

- Segments of length in [d, 2d), starts at multiples of l (d is a multiple of 8l). Each profile restarts and its primitive returns to zero after 8l sites. The marked boxes see the same background.
- Interpolation with the segment's own length keeps the root chord <= pi/d and the error <= e.
- K_* with 64 d e^2 (up to 2d layers), and d >= 12288 (pi+2)^2 y keeps 24 y K_* <= 1/4.
- The colouring uses segment parity on the open lift. No parity of the segment count enters.
- J = J_0^(2d) bounds J_0^(d'-1) for d' < 2d. floor(N/d) >= N/(2d) gives |W| >= n/(16 d^2 l^2). All bounds use only this lower bound. Correct.
- Even N is still needed for the matchings, the sign gauge, (3a) and row 1963 (5), (6). The paragraph says "even cubic torus". Correct.

## 10. Consequence for (b) (L623-L633). HOLDS

- k applications of (b) give labels y_j >= y - j delta_2 >= y - k delta_2 >= y_a. So every input label is above the floor. (c) at y_k, with q >= 0 and monotonicity in the label, contradicts (1). Correct.
- The dichotomy is correct and complete. If bare Wilson fails P-AR on these tori, the conjunction excludes Wilson, so it fails (a). If Wilson passes, sigma breaks (b) with (c). **So the conjunction cannot be the (H_y) of (GD-T-1) in either case.** The note says this ("either ... or"). Its Summary and RESULT stress only the second horn.
- The flux example (y = l^3/12, f = 1/l^2, cost 1 - cos 1, normalised cost l(1 - cos 1)/12) is a remark. The numbers are correct.

## 11. Items not checked

- The CITED bullets L20-L57 (repository and Sussman-Alpoge line references). Not load-bearing.
- Row 1866 (absolute continuity of the polar block image), used only for the prescribed version. NOT CHECKED.
- Row 1145 (17), row 1963 (1)-(6), CC-k of row 1962: I re-read the statements and checked each application. I did not re-derive the cited proofs. Their checks 1146, 1966 and 1965 record HOLDS.

## Summary

| Step | Verdict |
|---|---|
| Matched links fix rectangle laws (L61-L73) | HOLDS |
| Field, segments, link error e (L111-L145) | HOLDS |
| Network marginal, cycle rank 3(N/d)^4 + 1 (L147-L158) | HOLDS |
| K_*, free lines, conditional Haar, 12 colours, windows, 24 K_* (L160-L231) | HOLDS |
| Constants, P-GD and P-AR of eta, blocked face, density w (L233-L283) | HOLDS |
| Density J^|S| of eta (L285-L297) | HOLDS; prescribed AC (row 1866) NOT CHECKED |
| Marginal replacement, alpha, x, b, tau, epsilon, TV, P-GD, (1) (L308-L357) | HOLDS |
| (2) (L359-L392) | HOLDS |
| (3a)-(3d), time reserve on the bare Wilson torus (L394-L531) | HOLDS WITH CORRECTION (justification at L530) |
| Exact conjunction iff Wilson P-AR (L533-L539) | HOLDS WITH CORRECTION (scope: 4N <= m <= floor(alpha n)) |
| (4) (L543-L570) | HOLDS |
| (5), necessity, attainment, event, bound on p_* (L572-L603) | HOLDS |
| Volume convention (L605-L621) | HOLDS |
| Consequence for (b) (L623-L633) | HOLDS |

Corrections:

1. L530: "e^v <= 1 + 2v" does not give (e^(u_*) - 1)/u_* <= 1 + 2u_*. Use e^v <= 1 + v + v^2 on [0, 1]. The bound and (3a) stand.
2. Scope of the equivalence: it needs a matching threshold m with 4N <= m <= floor(alpha n), even cubic tori with N >= N_0(y), and y >= y_0(s_0, c_0, y_a, delta_2, L). For an o(n) threshold below 4N, the forward direction is not covered. Say this in the Summary and RESULT.
3. Reading: the dichotomy excludes the conjunction as the (H_y) of (GD-T-1) whatever the bare P-AR answer is. Bare P-AR decides only which clause fails: (a) if Wilson fails P-AR, (b) with (c) if it passes.
4. New content to record: (3a) proves P-TG for the bare Wilson law on every sufficiently large even cubic torus, with reserve gamma_N/8. This supersedes "Not proved on a torus" in row 1955, 4.2 and the matching sentence of row 1962, 3.1. It also gives (4) for Wilson itself: power 2 for thin rectangles, power 2 min(R,T) in general.
5. Minor: L245 uses l/y <= 1/l (from l^2 <= y) without saying so.

Answer to the reduction question. Yes. On even cubic tori of side N >= N_0(y), at y >= y_0, with exact Wilson matching on all sets of at most m links and 4N <= m <= floor(alpha n), the conjunction P-GD + P-TG + P-AR + matching is nonempty exactly when the bare Wilson law satisfies P-AR. Only rectangles with both sides >= 2 and area < y can fail: the other shapes pass by (4) and the pointwise bound. When the conjunction is nonempty, it contains sigma, and sigma does not return (it violates (1)). So deciding bare Wilson P-AR on those shapes decides whether the conjunction contains a non-returning law. In both cases the conjunction cannot be the (H_y) of (GD-T-1).

RESULT: HOLDS WITH CORRECTION. Every PROVED step of row 1969 checks, including the new finite-torus time reserve (3a). Corrections: one wrong justification at L530 (the bound is true), and the scope of the equivalence needs 4N <= m <= floor(alpha n). Reduction: yes. On the stated tori, the conjunction is feasible exactly when bare Wilson P-AR holds on rectangles with both sides >= 2 and area < y, and then it contains the non-returning law sigma. Either way the conjunction is not a valid (H_y). Bare Wilson P-AR and the Wilson return stay open.
