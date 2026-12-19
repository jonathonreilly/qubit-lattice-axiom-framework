# Check 2483: targeted check of the Neon crux return (row 2481)

Checker: Claude Opus 5.5 (Anthropic), run as a subagent from the team lead's brief
~/ym4d-lead/check-2483/BRIEF.txt. Started 2026-12-17.

INPUT: ~/ym4d-lead/crux-neon/cmtey-crux-neon.md (row 2481, Google gemini-4-neon-xhigh).
BRIEF of the run: ~/ym4d-lead/committee/Y-opus/brief-crux-y.txt (section "THE MEASURE, THE
FAMILIES AND THE FORMS OF THE ESTIMATE" only).
LANE: ~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030.

Status: complete (verdict section written before reading any committee file; none was read).

## 0. Plan and sources (updated in place)

Sources read: the INPUT in full (357 lines); BRIEF section "THE MEASURE, THE FAMILIES AND THE FORMS
OF THE ESTIMATE" (lines 45-128 of brief-crux-y.txt); FINISH rows 688 (T1), 708 (Prop. BE, by
quotation in 1411), 780, 783, 812, 815, 843, 1409, 1411 (check file passages), 1948, 1953, 2092,
2097, 2101, 2106, 2252, 2263, 2281, 2297, 2344, 2348, 2420, 2431, 2433, 2434, 2453, 2466, 2468,
2473 (and its return's beta-monotonicity passage), 2475, 2476, 2481; the yardstick line;
ym4d-cube-test-astra63/solution.md (64)-(66) with proof; library/prior/external-watch-2026-12-12.md,
outside-port-2026-12-12.md (sources, finite-subgroup, negative-results and usable-results
sections); the return's script line2_round2_test.py (to see what its "Fourier check" tested).
I did not read committee reports, other committee files, or any other check of this return.
LANE at f5fb26648 (2804af015 is an ancestor).

Steps: (1) faithfulness; (2) line-by-line checks of every PROVED claim, with my own derivations
and independent numerical guides (scratch scripts in ~/ym4d-lead/check-2483/scratch/);
(3) scale; (4) novelty; (5) band; (6) selectivity; (7) consumer; verdict table; RESULT.
Lean: the return names no Lean file, so there is nothing to replay (see section 9).

## 1. Faithfulness: what the return claims to have PROVED (my words, quantifiers in order)

Labels are the return's. None of these statements is made on the October, Sussman-Alpoge or
November family at that family's couplings. Only C6 and C7 speak about the Wilson SU(2) measure
on the torus pair of h; C7 does so with a modified (anisotropic) action.

- C1, Lemma 1.1. For every finite plaquette set S (any lattice dimension) whose edges all have even
  degree 2 m_e: the Haar integral of prod_{p in S} 2 tr U_p equals the sum over all global edge
  pairings pi of prod_e 2^{m_e}/(m_e+1)! times prod over the glued closed surfaces of
  tau * 2^chi, tau in {-1,0,1}. Scope: an exact identity for polymer integrals; no coupling, no
  side, no family. Field domain: SU(2) link variables, fundamental characters only.
- C2, Lemma 1.2. For every finite polymer (S, k) on a periodic 4-torus, spins k_p >= 2, that does
  not wrap all four axes: |int prod_p k_p chi_{k_p}(U_p) dU| <= prod_p k_p. Scope: polymer
  amplitudes of the character expansion; coupling-free.
- C3, Lemma 1.3. 4D Z_2 gauge theory, t = tanh K: for every finite 4-torus (or Z^4),
  sum over edge-connected closed plaquette sets S_0 containing p_0 of
  (t/(1+t m*(t))^9)^{|S_0|} <= t m*/(1 + t m*), with m* the Z^4 one-plaquette-deleted mean.
  Scope: an auxiliary Z_2 model used as an entropy count; the numbers (mu <= 4.528) are GUIDE.
- C4, Theorem 2.1. For every finite 2-complex, every U in the principal stratum, every smooth
  gauge-invariant F = f o pi: Gamma_2^Q(f) = ||Hess_Q f||^2 + <X, B_Q X> with
  B_Q = (2 + Hess_M V + R_ONeill + R_2FF) restricted to the horizontal space; on one isolated
  plaquette B_Q = 4 beta cos(theta) + 8/sin^2(theta) > 0 for all beta <= 3 sqrt 3.
  Scope: an identity of the Langevin (Bakry-Emery) calculus on SU(2)^E/G; every beta; pointwise in
  U. It is not a statement about the transfer spectrum, a trace or a twist.
- C5, Theorem 2.2. d >= 2, L >= 3, at the single configuration U = I (all links trivial): for
  every X in ker D_I^*, <X, R_ONeill(I) X> >= d^-2 (3(d-1)/4 - 4d/L^d) |X|^2; for d = 4,
  >= 665/5184. Scope: one configuration, which is a singular point of the orbit space (stabilizer
  SU(2)), not in the principal stratum of C4; independent of beta; no measure enters.
- C6, Proposition 3.1(1). For every compact simple G, beta > 0, D >= 2: d/db h(D; b) =
  6 (2D)^4 Delta_p(D; b) = 2D sum_{n>=1} (w_n(D) - w_n(2D)) (-dE_n/db), and
  h(D; beta) = 6 (2D)^4 int_0^beta Delta_p db. Scope: the actual Wilson measure on the torus pair of
  h; an identity.
- C7, Proposition 3.1(2). Anisotropic Wilson action with temporal coupling beta and spatial
  coupling 0 on u x (2D)^3, all u >= 2: the partition function equals a_0^{3u|B|} times a 3D
  "O(4) heat-kernel" model with bond weight sum_k k r_k^u chi_k(g_x g_y^-1); r_k(beta) <
  (2beta/(2beta+3))^{k-1}; and h(D; beta, 0) <= 1/100 at D = O(beta) (u >= C_0 beta, C_0 absolute).
  Scope: a modified action (beta_s = 0), not the measure of any family.
- C8, Lemma 3.2(1). 2D Wilson SU(2) on periodic tori, every beta > 0, D >= 1: h_2D and Phi_2,2D are
  strictly increasing in beta. Scope: two dimensions.
- C9, Lemma 3.2(2). Gaussian lattice Maxwell on u x Z^3, every integer u >= 1: the Poisson-kernel
  identity for delta(u) > 0, delta(1) = 1/6, delta ~ pi^2/(45 u^4); the formal first-order
  coefficient of the compact-U(1) thermal pressure is c_1 = (3/4) delta(u)^2 > 0. The sign of
  d p_1/d beta at large beta is labelled with an ARGUED remainder. Scope: U(1), perturbative.
- C10, Theorem 3.3(a). Exact N_0, N_v (all seven v != 0 equal), d_neu for Z_2, Q_8, 2T (by hand)
  and 2O, 2I (GUIDE). Scope: finite groups.
- C11, Theorem 3.3(b). For every finite H in SU(2) containing -I, every 4-torus with all periods
  >= 3, every beta: Z^{H,v} = |H|^{|V|-|E|} (N_v + R_v) with 0 <= R_v <= |H|^{|E|-|V|} e^{-5 beta
  Delta_H}; hence, at each fixed D >= 3 as beta -> infinity, h^H -> log N_0, Phi_2^H -> 15 log N_0,
  zbar -> d_neu/N_0, theta^neu -> d_neu - 1. Scope: finite subgroups, fixed side, beta -> infinity.
- C12, Theorem 3.3(c). 4D Z_2 at each fixed K > 1.39, sides -> infinity: (1) h -> log 8 and
  Phi_2 -> 15 log 8; (2) 0 <= p_1(u; K) <= C u^3 (16 e^{-2K})^{u^2} for u >= 4, hence some K has
  d p_1/dK < 0; (3) Z_sub(t; s^3) = 8 (1 + O(e^{-cKs^2})) for t >= s/8, so the (2567) defect -> 0,
  and log p - B_link >= log p - log 8 -> infinity in (65). Scope: Z_2 comparator.
- Not claimed as proved: Theorem 3.3(d) (ARGUED); every Monte Carlo or eigenvalue number (GUIDE),
  including the Line 1 floor c_2 >= 1.280916, the Line 2 F2/F3 findings and the Line 3
  anisotropic "9-sigma" observation behind its K3.

Faithfulness findings. (i) No PROVED claim is an estimate on the Wilson SU(2) measure of a family
at that family's couplings; the closest are the identity C6 and the modified-action C7.
(ii) C11's "violate E(r), h, zbar, N(r)" is a fixed-side statement; E(r) quantifies over sides
up to r/a along the family, so a violation of E(r) by a non-abelian finite group needs the D ->
infinity statement, which is Theorem 3.3(d) and only ARGUED. (iii) C5 is stated at a point
outside the principal stratum on which C4 holds; it is a statement about the formula for
R_ONeill evaluated there (with a pseudo-inverse), not about the curvature of the quotient
diffusion. (iv) The RESULT line's "promoting row 780/843 from ARGUED to PROVED" is not supported
for Q_8, 2T, 2O, 2I: what row 780 argued (ordering at fixed large beta in infinite volume) is (d).

## 2. Load-bearing steps, line by line (checker: Claude Opus 5.5; all derivations below are mine)

Labels: PROVED here = complete hand proof written below; GUIDE = float computation; ARGUED = sketch.
Notation: chi_k is the character of the k-dimensional irrep, r_k = I_k(beta)/I_1(beta),
a_0 = 2 I_1(beta)/beta, hat-chi = (1/2) tr.

### 2.1 C1, Lemma 1.1 (S^3 Wick resolved-surface identity): HOLDS
- S^3 moments: for u uniform on S^3 in R^4, E[u_a1 ... u_a2m] = (sum over pairings of products of
  deltas) / (4*6*...*(2m+2)), and 4*6*...*(2m+2) = 2^m (m+1)!. Correct.
- U = sum_a u_a E_a, U^-1 = U^dagger = sum_a u_a E_a^-1 (E_0 = I, E_k = i sigma_k). From
  sum_{a=0..3} (sigma_a)_ab (sigma_a)_cd = 2 delta_ad delta_bc: (1/4) sum (E_a)_ab (E_a^-1)_cd =
  (1/2) delta_ad delta_bc and (1/4) sum (E_a)_ab (E_a)_cd = (1/2)(delta_ab delta_cd - delta_ad delta_bc)
  = (1/2) eps_ac eps_bd. Correct.
- Faces give 2, paired edges 1/2, corner cycles tr M_v with M_v in {+-I, +-eps}, so tr in {+-2, 0};
  each glued component gives 2^(V-E+F) tau = 2^chi tau. Correct.
- Hand cross-checks: one cube (a sphere, all edges of degree 2) gives 4. Two cubes sharing one link:
  one link can be gauged to I, so the integral factorises as 4 * 4 = 16; the formula gives
  (2/3)(16 + 4 + 4) = 16.
- Scope: an exact identity for fundamental-representation polymer integrals; no coupling, no side.
  In four dimensions a link lies in at most 6 plaquettes, so each integrand has degree at most 6 in
  each link's quaternion; the binary icosahedral group 2I (a spherical 11-design, as the return and
  S1 state) reproduces every such integral exactly. The identity does not separate SU(2) from 2I.

### 2.2 C2, Lemma 1.2 (axis-min transfer bound): HOLDS WITH CORRECTION
- Transfer representation along an axis mu that S does not wrap: correct. A slice with no plaquette
  of S exists, temporal gauge closes, each spatial link has at most one timelike plaquette to the
  next slice, P_k is the orthogonal projection onto the k-isotypic block, |k chi_k| <= k^2, and
  ||Omega|| = 1. So |I_norm| <= prod_{p in S_perp(mu)} k_p^2 for every unwrapped mu.
- First failing line: "minimizing over mu yields min_mu prod_{p in S_perp mu} k_p^2 <= prod_p k_p
  (when S wraps an axis mu, we drop that axis)". The inequality uses the geometric mean over all four
  axes (each plaquette lies in exactly two of the four sets S_perp(mu)). With only a unwrapped axes
  the geometric mean gives prod_p k_p^(c(a)), c(4) = 1, c(3) = 4/3, c(2) = c(1) = 2.
- Corrected statement: |I_norm(gamma)| <= prod_p k_p for every polymer that wraps no axis (for
  example every polymer inside a box with sides below the periods); a polymer with a >= 1
  unwrapped axes has |I_norm(gamma)| <= prod_p k_p^(c(a)). Whether the stated bound is true for
  wrapping polymers is not decided here.
- The floor c_2 >= 1.280916 is a float eigenvalue: GUIDE, as the return labels it.

### 2.3 C3, Lemma 1.3 (Z_2 closed-surface bound): HOLDS on Z^4 and on free-boundary boxes;
HOLDS WITH CORRECTION on tori
- High-temperature expansion: P_t(p0 in S) = 1 - Z(Lambda minus p0)/Z(Lambda) =
  t m*_L / (1 + t m*_L), where m*_L = <sigma_p0> in Lambda with p0 deleted, computed in Lambda
  itself; m* = (m - t)/(1 - t m) is correct. The decomposition S = S_0 + S' and the count
  |N(S_0)| <= |S_0| + sum_e (6 - d_e) = 6|E(S_0)| - 3|S_0| <= 9|S_0| (closed: d_e >= 2) are correct.
- First failing line on a torus: "by the GKS inequality (since Q minus {p} is a subset of Z^4 minus
  {p})". GKS compares plaquette sets inside one lattice. A torus is not a subset of Z^4, so the
  comparison with the Z^4 mean m*(t) is not available there.
- Corrected statement on a finite torus Lambda: the inequality holds with m*(t) replaced on both
  sides by m*_L(t) (GKS inside Lambda), hence also with m* replaced by 1:
  sum_{S_0 containing p0} (t/(1+t)^9)^|S_0| <= t/(1+t).
- The numbers (chessboard bound f <= f_{2,2,2,infinity}, m*(0.2720) <= 0.08610, z_eff = 0.22083,
  mu <= 4.528) are float computations with an unproved chessboard step: GUIDE. The return's RESULT
  line lists "mu <= 4.528" among PROVED items; it is not proved.

### 2.4 C4, Theorem 2.1 (quotient Bochner identity): HOLDS WITH CORRECTION (three minor corrections)
- Gamma_2 on the quotient: the gauge group acts by isometries and fixes V, so L_beta maps basic
  functions to basic functions and |grad(f o pi)| = |grad_Q f| o pi; hence Gamma_2^Q(f) o pi =
  Gamma_2^M(f o pi). Bochner on M = (S^3)^E, Ric_M = 2. Correct.
- Killing field: right-trivialised Levi-Civita connection nabla_Z Y = dY - (1/2)[Z, Y]; for
  W_lambda(U)_e = lambda_{e-} - Ad_{U_e} lambda_{e+} along U_e(t) = exp(t Z_e) U_e this gives
  -[Z, Ad_U lambda_+] - (1/2)[Z, lambda_- - Ad_U lambda_+] = -[Z, M_U lambda]. Correct.
- Hessian blocks: HH = Hess_Q f (O'Neill). HV: Hess F(E_i, W_lambda) = <[E_i, M_U lambda], X> =
  +<[X, E_i], M_U lambda> by ad-invariance; the return writes a minus sign (correction 2; harmless,
  the block enters squared). VV = -K_X; K_X is symmetric since [D lambda, M mu] - [D mu, M lambda] =
  D[lambda, mu] is vertical (checked edge by edge). Orthonormal vertical frame D G^(1/2) e_alpha.
  So R_ON = 2 sum_i ||G^(1/2) M^* [X, E_i]||^2 and R_2FF = ||G^(1/2) K_X G^(1/2)||_HS^2. Correct.
- Plaquette Hessian from the second-order expansion of (1/2) tr(e^{tY1} ... e^{tY4} U_p) with
  [x, y] = 2 x cross y: correct.
- Single plaquette, independent derivation: the horizontal unit vector splits equally over the four
  links, so the quotient is theta in (0, pi) with arclength s = theta/2 and weight
  sin^2(theta) exp(beta cos theta); the one-dimensional Bakry-Emery curvature is
  -d^2/ds^2 [log sin^2(2s) + beta cos(2s)] = 8/sin^2(theta) + 4 beta cos(theta). Correct.
- Correction 1: min_theta (4 beta cos theta + 8/sin^2 theta) > 0 iff beta < 3 sqrt 3 (the maximum
  of x(1 - x^2) on (0, 1) is 2/(3 sqrt 3) at x = 1/sqrt 3). At beta = 3 sqrt 3 the minimum is 0, at
  cos theta = -1/sqrt 3. "Strictly positive for all beta <= 3 sqrt 3" holds for beta < 3 sqrt 3.
  Correction 3: the display "2 + 4 beta cos theta + 8 cot^2 theta" in section 2.1 of the return is
  the theorem's expression minus 6; the theorem's expression is the right one.
- Scope: an identity at each U of the principal stratum, at every beta. It bounds no quantity of
  the measure.

### 2.5 C5, Theorem 2.2 (flat-connection O'Neill bound): HOLDS WITH CORRECTION
(the stated inequality is true; the displayed proof formula is wrong)
- At U = I, with modes e^{ik.x}: D^* has symbol khat_mu = 1 - e^{-i k_mu}, M^* has symbol
  m_mu(p) = (1 + e^{-i p_mu})/2, and a mode eta at momentum k is horizontal iff
  sum_mu khat_mu eta_mu = 0.
- For X = X_{q,xi} tensor tau_3 and E = E_{k,eta} tensor tau_c, M^*[X, E] = sum_mu a_mu eta_mu
  with a_mu = m_mu(q+k) xi_mu. Summing |a^T eta|^2 over an orthonormal basis of the horizontal eta
  gives ||P conj(a)||^2, P the projector onto the complement of conj(khat); by Lagrange's identity
  this is sum_{mu<nu} |khat_nu m_mu(q+k) xi_mu - khat_mu m_nu(q+k) xi_nu|^2 / |khat|^2.
- First failing line: the displayed lower bound, which has conj(khat) where khat belongs (it
  projects a instead of conj(a)), and the averages "E[khat_mu m_mu(q+k)] = 1/2" taken from it.
- Corrected average (k uniform, L >= 2): E|khat|^2 = 2, E|m|^2 = 1/2,
  E[khat_nu conj(m_nu(q+k))] = (1 - e^{i q_nu})/2, E[m_mu(q+k) conj(khat_mu)] = (1 - e^{-i q_mu})/2.
  With z_mu = qhat_mu xi_mu the full average is (d-1)||xi||^2 - (1/4)(|sum z|^2 - sum |z|^2) =
  (d-1)||xi||^2 + (1/4) sum_mu |qhat_mu xi_mu|^2, using horizontality sum_mu qhat_mu xi_mu = 0.
- Corrected statement: <X, R_ON(I) X> >= d^-2 ((d-1) - 4d/L^d) ||X||^2 (the k = -q term is at most
  4d ||xi||^2 as in the return; the positive k = 0 term is dropped). For d = 4, L >= 3 this is
  >= 227/1296, which exceeds 665/5184 (Lean, section 9). The stated inequality follows.
- GUIDE (scratch/ron_flat.py, output scratch/ron_flat.out): my matrix built from the definition
  (brute-force sum over an orthonormal basis of H; it equals the closed form 16 (K0 o P0) x I_3,
  K0 = M0 G0 M0^T, P0 = I - D0 G0 D0^T, to 2e-15) agrees with the corrected formula on every tested
  horizontal mode and disagrees with the return's display, e.g. d = 3, L = 3, q = 0,
  xi = (1,1,1)/sqrt 3: matrix 1.371742, corrected 1.371742, return's display 1.231824. The return's
  own check used q = 0 and xi = e_1, where both pairings coincide. lambda_min(R_ON(I) on H) =
  1.084591 (d = 4, L = 3) and 1.163202 (d = 4, L = 4).
- Scope: one configuration. U = I has stabiliser SU(2) and is outside the principal stratum of
  Theorem 2.1; R_ON(I) is the formula evaluated with a pseudo-inverse there. It is not the limit of
  R_ON(U) as U -> I (ARGUED: lambda_min(D_U^* D_U) -> 0 along global colour rotations, so G_U
  blows up; the return's section 2.4 reports R_ON of order c beta/L^d on thermalised small boxes).
  The bound is independent of beta and involves no measure.

### 2.6 C6, Proposition 3.1(1) (coupling-integral identity): HOLDS
- d/dbeta log Z_beta(Lambda) = 6|V|(<hat-chi>_Lambda - 1); |V| = 8D^4 and 16D^4, so
  dh/dbeta = 96 D^4 (<hat-chi>_{D x (2D)^3} - <hat-chi>_{(2D)^4}) = 6 (2D)^4 Delta_p, and
  h(D; 0) = 0. The spectral form follows from Hellmann-Feynman on the transfer operator; the
  per-slice constants cancel since 2*D = 2D. It is an identity: "h <= 1/100" and
  "6 (2D)^4 int_0^beta Delta_p <= 1/100" are the same statement.

### 2.7 C7, Proposition 3.1(2) (pure-electric corner): FAILS (identity and conclusion); the r_k bound HOLDS
- Correct reduction (PROVED here). Per plaquette f(U) = e^{-beta} e^{beta hat-chi(U)} =
  e^{-beta} a_0 sum_k k r_k chi_k(U). In temporal gauge each spatial bond carries u links coupled in
  a ring; the u-fold convolution is f^{*u} = (e^{-beta} a_0)^u sum_k k r_k^u chi_k, and the last
  integral is int chi_k(V P' V^-1 P^-1) dV = chi_k(P') chi_k(P)/k. Hence
    Z(u x B; beta, 0) = (e^{-beta} a_0)^{3u|B|} Zhat_B(u),
    Zhat_B(u) = int prod_x dP_x prod_{<xy>} sum_{k>=1} r_k(beta)^u chi_k(P_x) chi_k(P_y),
  a model of conjugacy classes (Polyakov loops), not an O(4) heat-kernel chain.
- First failing line: the displayed identity with bond weight sum_k k r_k^u chi_k(g_x g_y^-1). It
  differs from the correct model on every cycle of B: a cycle of length l carrying spin k gives
  k^2 r_k^{u l} in the return's model and r_k^{u l} in the correct one (for k = 2 on one elementary
  square: 4 r_2^{4u} against r_2^{4u}); (2D)^3 contains 3 (2D)^3 elementary squares. The two
  sides are different functions of beta (PROVED here): in both expansions a term whose bond support
  is a forest vanishes (integrate a leaf: int chi_k = 0 for k >= 2), the shortest cycle in the
  cubic lattice has length 4, and r_k is of order beta^{k-1} as beta -> 0 (r_2 ~ beta/4), so the
  lowest-order non-constant terms are the elementary squares carrying spin 2, of order
  (beta/4)^{4u}; their total coefficient is 3 (2D)^3 in the correct model and 12 (2D)^3 in the
  return's (for D >= 3; at D = 2 the winding 4-cycles add to both coefficients in the same ratio 1 : 4).
- The conclusion "h(D; beta, 0) <= 1/100 at D = O(beta)" is false (PROVED here). Every term of the
  character expansion of Zhat is >= 0 and Zhat_B(u) is non-increasing in u (0 < r_k < 1 for k >= 2,
  r_1 = 1). The bulk factors cancel in h, so
    h(D; beta, 0) = 2 log Zhat(D) - log Zhat(2D) >= log Zhat(D) >= log(1 + 24 D^3 r_2(beta)^{4D}).
  With r_2 = I_0/I_1 - 2/beta >= 1 - 2/beta (I_0 - I_2 = (2/beta) I_1, I_1 < I_0) and
  log(1 - x) >= -x/(1 - x): for D = C beta and beta >= 4, h(C beta; beta, 0) >=
  log(1 + 24 C^3 beta^3 e^{-16 C}), which tends to infinity as beta -> infinity for every fixed C.
  So no absolute C_0 gives h <= 1/100 at D >= C_0 beta for all large beta. The same bound with 96 in
  place of 24 holds in the return's own model. Since r_2 = 1 - 3/(2 beta) + O(beta^-2), h <= 1/100
  needs D of order at least (beta/2) log beta (ARGUED).
- Rule 14(b): if this FAILS verdict is used to reject or deny credit, its exact text must first be
  checked by two providers other than Google at their highest effort.
- The bound r_k < (2 beta/(2 beta + 3))^{k-1}: HOLDS (from g_j' > 0 in Lemma 3.2(1), solving the
  quadratic). It makes each bond's non-constant weight small at u >= 6 beta, but the cycle sum
  carries the volume factor 24 D^3, which the step "h <= 1/100" omits.
- Proposition 3.1(3) is a Monte Carlo observation (GUIDE), not a PROVED claim. Its base point is C7.

### 2.8 C8, Lemma 3.2(1) (2D monotonicity): HOLDS
- g_k = I_{k+1}/I_k satisfies g_k' = 1 - (2k+1) g_k/beta - g_k^2; 0 < g_k < 1; g_k' > 0 (at a first
  zero of g_k', g_k'' = (2k+1) g_k/beta^2 > 0, impossible); alpha_k = d log r_k/dbeta =
  sum_{j<k} g_j'/g_j is strictly increasing in k. On a 2D torus of area A, Z = a_0^A sum_k r_k^A
  (normalised Haar; the e^{-beta} factors cancel in h and Phi). dh_2D/dbeta = 4D^2 (E_{2D^2}[alpha]
  - E_{4D^2}[alpha]) and dPhi_2,2D/dbeta = 4D^2 (E_{D^2}[alpha] - E_{4D^2}[alpha]); p(A1)/p(A2) is
  proportional to r_k^{-(A2-A1)}, increasing in k, so p(A1) dominates and both derivatives are
  positive. Scope: two dimensions.

### 2.9 C9, Lemma 3.2(2) (U(1) Poisson kernel): HOLDS as a formal first-order identity; the sign
claim is ARGUED; the SU(2) comparison is not proved
- a/(4 sin^2(theta/2) + a) = tanh(alpha/2)(1 + 2 sum_m e^{-m alpha} cos m theta) with
  a = 4 sinh^2(alpha/2); averaging over theta_j = 2 pi j/u keeps m in uZ; delta(1) = 1/6;
  delta(u) ~ pi^2/(45 u^4) (alpha ~ |k|, tanh(alpha/2) ~ |k|/2, int_0^inf k^3/(e^{uk}-1) dk =
  pi^4/(15 u^4)); c_1 = (1/8)[3(1/2+delta)^2 + 3(1/2-delta)^2 - 6/4] = (3/4) delta^2. Correct.
- The sign of d p_1^{U(1)}/dbeta rests on an uncontrolled remainder (compact zero modes, monopoles),
  labelled ARGUED by the return. The SU(2) term "+1/(2 beta^2)" is not derived. The claimed
  U(1)/SU(2) separation is therefore not proved.

### 2.10 C10, Theorem 3.3(a) (finite-group table): HOLDS for all five groups
- Maximal abelian subgroups of these groups are cyclic and meet pairwise in {+1, -1}, so
  |Hom(Z^4, H)| = 16 + sum_C (|C|^4 - 16): Q_8 (3 C_4) 736 = 8 * 92; 2T (3 C_4, 4 C_6) 5856 = 24 * 244;
  2O (3 C_8, 4 C_6, 6 C_4) 18816 = 48 * 392; 2I (6 C_10, 10 C_6, 15 C_4) 76320 = 120 * 636; Z_2:
  16 = 2 * 8. Anticommuting unit quaternions are orthogonal pure-imaginary units; for each of the
  seven twists (planes pairwise sharing an index) |Hom_v| = 4P, P = 24, 24, 96, 120 ordered
  anticommuting pairs, so N_v = 12, 4, 8, 4 (0 for Z_2); d_neu = (N_0 + 7 N_v)/8 = 1, 22, 34, 56, 83;
  Delta_H = 2, 1, 1/2, 1 - 2^(-1/2), (3 - sqrt 5)/4.
- PROVED here by hand; arithmetic checked in Lean (section 9); an integer recount by table
  enumeration agrees (GUIDE, scratch/finite_groups.out). The return labels 2O and 2I GUIDE; this
  count proves them.

### 2.11 C11, Theorem 3.3(b) (fixed-side limits): HOLDS at fixed D >= 3 as beta -> infinity
- Non-abelian Bianchi identity: a cube cannot have exactly one non-trivial face; a plaquette lies in
  four 3-cubes that share only that plaquette when all periods are >= 3; so a non-flat
  configuration has at least 5 bad plaquettes. Flat count |H|^{|V|} N_v; bound on R_v; the limits
  of h, Phi_2, zbar and theta^neu (|V| and |E| double from D x (2D)^3 to (2D)^4). Correct.
- Scope: fixed side, beta -> infinity. This does not separate SU(2) from H: at fixed side SU(2) also
  has h -> infinity (S1 via outside-port-2026-12-12.md line 154: fixed-box pressure exponent
  (3/2) log c; the return's own table: small-box h ~ (3/2) log beta). A violation of E(r) along a
  family needs D -> infinity at fixed beta, which is part (d), ARGUED. Rows 780/843 are not promoted.

### 2.12 C12, Theorem 3.3(c) (Z_2 at large K)
- Exact formula (PROVED here). Untwisted plaquette fields are coboundaries, so with weights
  e^{K sigma_p} and Haar probability per link
  Z = 2^{|V|-|E|} * 8 * e^{K|P|} * sum_{B exact} e^{-2K|B|},
  B the frustrated set, exact = cohomologically trivial; 8 = |Z^1(T^4; Z_2)|/2^{|V|} =
  2^{|V|-1} * 16 / 2^{|V|}. The return sums over all closed dual 2-cycles; only null-homologous ones
  occur in the untwisted function.
- Finite-size corrections: null-homologous winding surfaces exist on a torus and not in Z^4. Flip
  one spatial link at all u times (a tube around a time-like line): 4u frustrated plaquettes, weight
  e^{-8Ku}; a finite segment of length n costs 4n + 2. So corrections to log sum_B are
  O(|Lambda| e^{-c K L_min}), not O(|Lambda| (16 e^{-2K})^{L_min^2}).
- (1) HOLDS WITH CORRECTION. The limits h -> log 8 and Phi_2 -> 15 log 8 as D -> infinity hold at
  every K above an absolute K_0, with the corrected formula and rate. The threshold 1.39 rests on
  mu <= 4.528 (GUIDE). With the corrected Lemma 1.3 (m* <= 1), Kotecky-Preiss for connected closed
  cocycles (incompatible when they share a 3-cube) holds if e^{-2K+a} <= t/(1+t)^9 and
  9t/(1+t) <= a for some t, a > 0; optimising gives K about 1.92 (ARGUED; my count, not
  Lean-checked).
- (2) FAILS. First failing line: the step behind "0 <= p_1(u; K) <= C u^3 (16 e^{-2K})^{u^2}",
  namely that the null-homologous cycles form a gas "with uniform bulk free energy" and only
  non-trivial classes (area >= L_min^2) cause finite-size terms. That omits the null-homologous
  winding polymers, which exist on u x Z^3 and not in Z^4 (the time-winding tube above, 4u
  plaquettes; an exact fact), so the derivation does not give the bound. Moreover the bound is
  false at leading cluster order: the tube gives p_1(u; K) = (3/u) e^{-8Ku} (1 + o(1)) as
  K -> infinity (ARGUED, standard cluster expansion), which exceeds C u^3 (16 e^{-2K})^{u^2} for
  every u >= 5 at large K, whatever C. Rule 14(b) applies as in 2.7. The conclusion survives: since 1 <= sum_{B exact} e^{-2K|B|} <=
  (1 + e^{-2K})^{|P|}, the per-site pressure difference obeys |p_1(u; K)| <= 6 log(1 + e^{-2K}) -> 0
  (PROVED here); with p_1(u; K_1) > 0 at one K_1 (leading high-temperature term (3/u) t^{4u} from
  tubes around the time circle, or the large-K tube above; ARGUED), p_1(u; .) is not
  non-decreasing. Not new in kind: row 2473 proved, with models having r >= 2 ground states, that
  naive beta-monotonicity of the bulk-subtracted torus free energy fails
  (library/cube-attack-2567-carbon.md line 27).
- (3) HOLDS WITH CORRECTION, as an ARGUED-level statement. The rate O(e^{-cKs^2}) is wrong for the
  same reason (winding tubes of length t = s/8 and s; corrections O(s^4 e^{-cKs})). The limits
  (defect of (2567) -> 0 at fixed K >= K_0; B <= log 8 + o(1) in (65) through (66) with M -> 8)
  follow from the corrected expansion; the return gives no polymer estimate for them.
- Part (d) is labelled ARGUED by the return and is not checked as a proof here.

## 3. Scale

No PROVED statement of the return is an estimate of the SU(2) Wilson measure at a side on any family.
- C1, C2: polymer integrals, coupling-free; they bound no form at any side.
- C3: auxiliary Z_2 model. C10-C12: finite groups and Z_2 (C11 at fixed D >= 3 in the limit
  beta -> infinity; C12 at fixed K >= K_0 as D -> infinity).
- C4: identity at every beta on every finite complex. C5: one configuration, every L >= 3,
  independent of beta, no measure. C6: identity at every D and beta.
- C7: modified action (beta_s = 0), and it fails; the corrected lower bound shows that the
  pure-electric corner needs D of order at least (beta/2) log beta (ARGUED) for h <= 1/100.
- C8: two dimensions. C9: Gaussian U(1), formal first order.
Physical scale (about exp(3 pi^2 beta/11) spacings on October and SA): not reached by any statement
about SU(2). Strong coupling (beta <= 0.816009490): no SU(2) estimate either; Line 1 stops below
0.816009490 by the return's own GUIDE numbers. No statement on short times, power-of-beta boxes or
thin geometries is proved for SU(2) either.

## 4. Novelty and strength of each new input

Grep of LANE (library/ and FINISH.md) for each idea; outside comparison with
library/prior/external-watch-2026-12-12.md and outside-port-2026-12-12.md. Of its two check files,
outside-port-2026-12-12-check.md lines 140-146 re-derive S1's local KP failure at b >= 1.28 (used
under N1); a grep of both check files found nothing else bearing on these items. I did not read the
check files in full.

- N1, Line 1: a convergent strong-coupling polymer gas for SU(2) above 0.816009490 built from
  Lemmas 1.1-1.3. Not proved; the return stops below 0.816009490. Not one of (a), (b) or (c): it
  reduces no form. On file: the S^3 pairing formula with coefficient 1/(2^m (m+1)!) is the Haar
  vertex projector "as a sum over pairings divided by (s+1)!" of row 2097 (checked by row 2101) and
  the Wick integration of row 2092; the endpoint 0.816009490 is the full KP of rows 2186/2187;
  outside, S1's local KP fails for b >= 1.28 (outside-port line 155). Lemma 1.1's surface packaging
  (2^chi tau) is a restatement with a different bookkeeping. Free-field test: a convergent
  polymer expansion holds for a free field only when its mass is large in lattice units and fails
  for light massive and massless fields; it separates as the gap does but is much stronger than the
  gap, and cannot hold at a correlation length of exp(3 pi^2 beta/11) spacings.
- N2, Line 2: a uniform quotient Bakry-Emery bound B_Q >= kappa > 0 for the Wilson measure, with
  Theorem 2.1 as the identity and Theorem 2.2 as the flat O'Neill term. Not proved; the return's
  GUIDE numbers say it fails near beta = 0.33 and on typical fields once L >> sqrt(beta). Not new:
  row 708 Proposition BE (gap-mid-max.md line 79: the pointwise floor is false for beta > 1/3,
  PROVED there by an explicit configuration); row 1409 and its check row 1411
  (gap-c7-submersion-check-opus.md lines 172, 180 and 245-251: the pointwise class is empty above a
  fixed constant both upstairs, where the constant is 1/3, and on the quotient with the O'Neill and
  orbit-volume terms; line 141: zero O'Neill gain in the U(1) case);
  gap-brainstorm-max.md line 690 (orbit-space Bakry-Emery: Feynman 1981, Singer 1981, Mondal);
  outside, Rayn-McLean note v1.3 of 2026-11-22: Bakry-Emery on the quotient fails above beta about
  0.45 to 0.5 on sampled 2^4 to 4^4 boxes, measured (outside-port line 290). Free-field test: a
  free massive field has Bakry-Emery constant m^2 > 0, a massless field or Maxwell has 0, so it
  separates as the gap does, but it is stronger than the gap (it gives a Poincare inequality with
  constant kappa uniformly), and for SU(2) its positive part is the group curvature Ric = 2, which
  is the same in five dimensions and on slabs. Theorem 2.2 itself is (a) proved (with the corrected
  proof) and, as far as my grep shows, new as a computation, but it is a single-configuration bound
  at a singular point with no consumer; it is not progress toward any form.
- N3, Line 3: (i) the coupling integral of Proposition 3.1(1): (c), identical to the one-torus form
  (h <= 1/100 and 6 (2D)^4 int_0^beta Delta_p <= 1/100 are the same statement); the integral method
  itself is standard (the return credits Engels and Karsch). (ii) The beta_s = 0 corner plus the
  anisotropic path: the corner claim is false at D = O(beta) (C7); since h(D; beta, 0) >= 0, bounding
  3 (2D)^4 int_0^beta Delta_s db_s by 1/100 - h(D; beta, 0) is the one-torus form again, so (c), not
  weaker. (iii) beta-monotonicity of p_1 or h: unproved for 4D SU(2); proved only in 2D (C8); false
  for deconfined Z_2 (C12(2) repaired) and already falsified in kind by row 2473. An increasing h
  bounds h from below, not from above, so this input does not lead to the form. Free-field test for
  (i)-(ii): these are the form itself. The test is on file for (2567) and (65): rows 2468 and 2475
  record that the free massive scalar passes and the massless scalar and compact U(1) Maxwell fail.
  For h the same split holds for the same reason (exponentially small finite-size terms with a
  mass; order-one shape and zero-mode terms without one): ARGUED here. For (iii) beta is a trivial
  scale for Gaussian fields, so the test does not apply.
- Comparators (C10-C12) are tests of the forms, not inputs. On file: frozen Q_8 and 2T as tests
  (rows 843, 1066; gap-council-geom-fable.md line 159); deconfined Z_2 passes N(r) and fails the full
  criterion (row 2281); a TQFT passes (2567) without r = 1 (row 2468); centre deconfinement costs at
  most log 8 (row 2476); S1 (Bhattacharjee et al., v4 posted 2026-12-08): no closure for Z_2 at
  K = 2.495, X >= log(8/1.007) (outside-port line 285), and 2I a spherical 11-design (line 153).
  The exact table of N_0, N_v and d_neu appears only in this return in the lane; it is new as a table.

## 5. Band statement

The return says Theorems 2.1-2.2 and Proposition 3.1(1) hold "at all beta > 0 and all L >= 3
(covering all cutoffs on Oct, SA, and Nov ...)". Checked: C4 and C6 are identities at every beta,
and C5 is independent of beta; so they hold at in-band couplings. None of them bounds Phi_2, h,
theta^neu, zbar, N(r), (2567) or (65), and none speaks about the measure at the physical scale. What
they tell apart from SU(2): the O'Neill and second-fundamental-form terms vanish identically for
U(1) and are not defined for finite groups; they are unchanged for 5D SU(2), thin slabs and
spectators. Consumer: none (the return says so in section 4.3). No proved statement lies strictly
inside the band, in the brief's sense of a proved estimate at a named in-band coupling.

## 6. Selectivity

- Weak compact U(1): Line 2 uses the separating property (non-zero bracket, Ric_M = 2) in C4 and
  C5, but these prove no estimate of a form, so what is separated is a curvature term, not a form
  or the gap. Line 3's sign separation (Lemma 3.2) is proved only on the U(1) side as a formal
  first-order identity; the SU(2) side is not derived, so the separating property is not used in
  any proof. Line 1's numbers at beta ~ 1 are GUIDE.
- Weak 5D SU(2): not separated (the return agrees; C5's corrected bound is positive in d = 5 too).
- Finite subgroups with the same centre (rows 780, 783, 843): Line 1 does not separate (2I
  reproduces every 4D fundamental polymer integral, section 2.1). Line 2's "separation" is that the
  construction is undefined for a finite group; no property of the H-measures is shown to fail.
  Line 3: at fixed side the forms fail for H and for SU(2) alike as beta -> infinity (C11 scope);
  the separating statement at D -> infinity for Q_8, 2T, 2O, 2I is part (d), ARGUED. For Z_2 the
  D -> infinity statement holds (C12(1) corrected) and is on file (rows 2281, 2297; S1).
- Coexistence twins (rows 1948/1953): the return says Proposition 3.1 separates them by the
  log-affinity of the Wilson weight in beta. Log-affinity is used to write the identity C6, but C6
  proves no inequality, so no estimate separates the twins. The separation by bare log-affinity is
  the result of rows 2252/2263 (checked), not of this return.
- Thin slab: not separated (the return agrees). The "thin-slab deconfinement" reading of
  Proposition 3.1(3) is GUIDE.
- Decoupled spectator: C4-C6 hold unchanged with a spectator; C12(3) shows (2567)/(65) pass with
  8 flat sectors, which is row 2468's caveat, already on file.

## 7. Consumer

The return proves no sufficient estimate other than the forms and uses no outside heat criterion
(GA30, TR42, RF42 do not appear). Step 7 is therefore vacuous. Two remarks: (i) Line 2's implied
consumer (uniform quotient Bakry-Emery gives a Poincare inequality and decay) is standard, but its
input fails at moderate coupling: upstairs above beta = 1/3 (PROVED in row 708; row 1411), and on
the quotient near beta = 0.33 by the return's GUIDE numbers and above about 0.45 to 0.5 by
Rayn-McLean's measurements. (ii) C12(3) is an example for row 2468's scope note on the November
consumer (Theorems 1204/1207 do not force r = 1), not a new consumer.

## 8. Verdict table (one row per PROVED claim of the return)

| Claim | Scope | Scale reached | Verdict | First failing line or correction |
|---|---|---|---|---|
| C1 Lemma 1.1, S^3 Wick resolved-surface identity | SU(2) fundamental polymer integrals, any lattice | none (identity; no coupling, no side) | HOLDS | none |
| C2 Lemma 1.2, axis-min transfer bound | spin polymers on a periodic 4-torus | none (polymer amplitudes) | HOLDS WITH CORRECTION | the geometric-mean step needs all four axes unwrapped; corrected: <= prod k_p for polymers wrapping no axis, <= prod k_p^c(a) with a unwrapped axes (c = 1, 4/3, 2, 2); floor 1.280916 is GUIDE |
| C3 Lemma 1.3, Z_2 closed-surface bound | auxiliary 4D Z_2 model | none | HOLDS on Z^4 and free boxes; HOLDS WITH CORRECTION on tori | GKS comparison with Z^4 unavailable on a torus; use the torus's own deleted mean, or m* = 1; mu <= 4.528 is GUIDE |
| C4 Theorem 2.1, quotient Bochner identity | Langevin quotient, principal stratum, every beta | none (identity) | HOLDS WITH CORRECTION (minor) | single-plaquette positivity is strict only for beta < 3 sqrt 3; HV-block sign slip; section 2.1 display off by 6 |
| C5 Theorem 2.2, flat O'Neill bound | the single configuration U = I (singular point), d >= 2, L >= 3 | every L, one configuration, beta-independent, no measure | HOLDS WITH CORRECTION | displayed Fourier formula pairs conj(khat) with m; the correct pairing gives d^-2((d-1) - 4d/L^d), 227/1296 for d = 4, so 665/5184 holds |
| C6 Proposition 3.1(1), coupling integral | Wilson G on the torus pair of h, every beta, D | identity at every D, beta | HOLDS | none |
| C7 Proposition 3.1(2), pure-electric corner | modified action beta_s = 0 | claimed D = O(beta); in fact h >= log(1 + 24 C^3 beta^3 e^{-16C}) at D = C beta | FAILS (rule 14(b) before use) | displayed identity: the bond weight is sum_k r_k^u chi_k(P_x) chi_k(P_y) (the two sides differ at order (beta/4)^{4u}); the conclusion h <= 1/100 at D = O(beta) is false; the r_k bound holds |
| C8 Lemma 3.2(1), 2D monotonicity | 2D SU(2) tori, every beta, D | two dimensions only | HOLDS | none |
| C9 Lemma 3.2(2), U(1) Poisson kernel | Gaussian Maxwell on u x Z^3; formal first order for compact U(1) | U(1), perturbative | HOLDS as a formal identity; sign of dp_1/dbeta ARGUED; SU(2) side unproved | the claimed U(1)/SU(2) separation is not proved |
| C10 Theorem 3.3(a), finite-group table | Z_2, Q_8, 2T, 2O, 2I | not applicable | HOLDS (2O and 2I proved too) | none |
| C11 Theorem 3.3(b), fixed-side limits | finite H in SU(2) with -I, fixed D >= 3, beta -> infinity | fixed side only | HOLDS | scope: SU(2) also has h -> infinity at fixed side, so no separation; D -> infinity is part (d), ARGUED |
| C12(1) Theorem 3.3(c)1, Z_2 limits | 4D Z_2 at fixed K >= K_0, D -> infinity | every D at fixed K | HOLDS WITH CORRECTION | exact (null-homologous) cocycles only; finite-size corrections O(abs(Lambda) e^{-cKL}); threshold 1.39 not proved (K_0 about 1.92, ARGUED) |
| C12(2) Theorem 3.3(c)2, p_1 bound | Z_2 thermal pressure at fixed u | fixed u | FAILS (rule 14(b) before use); conclusion recoverable | the derivation omits null-homologous winding polymers (exact); the time-winding tube gives p_1 about (3/u) e^{-8Ku} (ARGUED), above the bound for u >= 5; repair: abs(p_1) <= 6 log(1 + e^{-2K}) -> 0 (PROVED) plus p_1 > 0 at one K (ARGUED); not new in kind (row 2473) |
| C12(3) Theorem 3.3(c)3, (2567) and (65) for Z_2 | Z_2 cube test at fixed K | s -> infinity at fixed K | HOLDS WITH CORRECTION (ARGUED-level) | rate O(s^4 e^{-cKs}), not e^{-cKs^2}; not new (rows 2281, 2468, 2476; S1) |

Not claimed PROVED by the return and not checked as proofs: Proposition 3.1(3), Theorem 3.3(d), and
every Monte Carlo or eigenvalue number (Line 1 floor, Line 2 F2/F3, Line 3 anisotropic window).
Overclaims in the return's RESULT line: "mu <= 4.528" is GUIDE, not proved; "resolving Singer's
lattice orbit-space curvature question" rests on GUIDE numbers; "promoting row 780/843 from ARGUED to
PROVED" is not supported (section 2.11).

## 9. Lean and GUIDE record

- The return names no Lean file (it says its sandbox had no access to the Mac mini), so there is
  nothing to replay.
- My Lean file (exact arithmetic behind sections 2.5 and 2.10; the structural group facts are hand
  proofs): "/Volumes/SANDISK SSD/lean-replay/check-2483/Check2483.lean" on the Mac mini (copy at
  ~/ym4d-lead/check-2483/scratch/Check2483.lean), SHA-256
  d2b7d9f5f6478c84bb0e499463661d6ba8564e91faa05131a3f196e40cb9eb65. Free memory before the run
  76 percent. Command: ~/.elan/toolchains/leanprover--lean4---v4.36.0/bin/lean -j1 -M 4000
  Check2483.lean (the Mini's default ~/.elan/bin/lean is 4.37.1, so the 4.36.0 toolchain binary was
  called directly). Plain decide only; no native_decide, no sorry. Exit 0. Output verbatim:
    'z2_N0' does not depend on any axioms
    'q8_N0' does not depend on any axioms
    't2_N0' does not depend on any axioms
    'o2_N0' does not depend on any axioms
    'i2_N0' does not depend on any axioms
    'q8_P' does not depend on any axioms
    't2_P' does not depend on any axioms
    'o2_P' does not depend on any axioms
    'i2_P' does not depend on any axioms
    'dneu_all' does not depend on any axioms
    'thm22_stated' does not depend on any axioms
    'thm22_corrected' does not depend on any axioms
    'thm22_order' does not depend on any axioms
    'thm22_decimal' does not depend on any axioms
- GUIDE scripts (nice, one BLAS thread, well under 2 GB): scratch/ron_flat.py (output
  scratch/ron_flat.out), the flat O'Neill matrix from the definition; scratch/finite_groups.py
  (output scratch/finite_groups.out), integer recount of N_0, N_v, d_neu, Delta_H from group tables
  (floats only to identify elements).
- Not done: no Lean or numeric check of the K_0 estimate in 2.12 or of the cluster-expansion
  statements labelled ARGUED; no replay of the return's scripts.

## 10. First unproved step of the return

Stated by the return: "the nonperturbative weak-to-strong crossover upper bound at one fixed
physical side r uniformly in the cutoff - equivalently h(D; beta) = 6(2D)^4 int_0^beta Delta_p(D; b)
db <= 1/100 at 3 <= D <= r/a on SA/Oct, October's neutral seed N(r), or November (2567)/(65)."
Exactly, it is the one-torus form h(D) <= 1/100 at one side 3 <= D <= r/a on the cutoffs of the
family (on SA, OneFoldSA), or N(r) on October, or (2567)/(65) on November. The integral
representation is the identity C6, so the step is one of the forms itself (class (c)), not a weaker
input. The return's "at 3 <= D <= r/a" should read "at one side D with 3 <= D <= r/a" to match the
forms.

RESULT: Of the return's 14 PROVED claims, 5 hold as stated (Lemma 1.1; Proposition 3.1(1); Lemma 3.2(1), two dimensions; Theorem 3.3(a) for Z_2, Q_8, 2T, 2O, 2I, with 2O and 2I proved by my count and Lean-checked arithmetic; Theorem 3.3(b) at fixed side as beta -> infinity), 6 hold with correction (Lemma 1.2 only for polymers wrapping no axis; Lemma 1.3 on tori with the torus's own deleted mean; Theorem 2.1 with strict single-plaquette positivity only for beta < 3 sqrt 3; Theorem 2.2 with the corrected Fourier pairing, which gives the stronger 227/1296; Theorem 3.3(c)(1) with exact cocycles, rate e^{-cKL} and an unproved threshold; Theorem 3.3(c)(3) with rate s^4 e^{-cKs}), Lemma 3.2(2) holds only as a formal first-order identity, and 2 fail (Proposition 3.1(2): wrong bond weight, and h(D; beta, 0) <= 1/100 at D = O(beta) is false because h >= log(1 + 24 C^3 beta^3 e^{-16C}) at D = C beta; Theorem 3.3(c)(2): its derivation omits null-homologous winding polymers, and the bound is false at leading cluster order by the time-winding tube (ARGUED), although its non-monotonicity conclusion survives), and both FAILS verdicts need the rule 14(b) two-provider check before any use to reject; no proved statement is an estimate of the SU(2) Wilson measure at any side on any family, so nothing is proved at strong coupling, strictly inside the band (Theorems 2.1-2.2 and Proposition 3.1(1) hold at every beta but are identities or a beta-independent bound at one singular configuration) or at the physical scale; no new input is progress (Line 1 restates the S^3 pairing formula of rows 2097/2101 and stops below 0.816009490 by its own GUIDE numbers; Line 2's quotient Bakry-Emery input is stronger than the gap, on file in rows 708 and 1409/1411 and outside in Rayn-McLean's note of 2026-11-22, and fails near beta = 0.33 by the return's own GUIDE numbers (the upstairs floor fails above 1/3, PROVED in row 708); Line 3's input is the one-torus form itself; the Z_2 and finite-group results repeat rows 2281, 2468, 2473, 2476 and Bhattacharjee et al.); first unproved step: the return's own, h(D; beta) = 6(2D)^4 int_0^beta Delta_p db <= 1/100 at one side 3 <= D <= r/a on SA or October (or N(r), or (2567)/(65) on November), which is one of the forms through an identity (class (c)), not a weaker input.
