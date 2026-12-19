# Row 2053: consolidated chain check part 2 (rows 2039, 2050)

Checker: Claude Opus 5.5 subagent on the laptop, 2026-12-01. FINISH rule 12 (a)-(c),
targeted check. The sources were written by gpt-6.2-astra and were unchecked:
`library/gap-drift-astra62.md` (row 2039) and `library/gap-driftv-astra62.md` (row 2050).
Part 1 (row 2033, Theorem MET) is checked by another model. I use its statements as given
and do not recheck them.

No git command that changes the repository was run. Files written: this note and
`ym4d-drift-check/check_chain.py`.

Verdict words: HOLDS, HOLDS WITH CORRECTION (stated), GAP (a missing step), FAILS (a false
step or a counterexample). Line numbers are those of the source files at the time of reading.

## 0. Log and method

- Read in full: row 2039 (L1-L835), row 2050 (L1-L511), row 2033 (L1-L232), row 1995
  Section 4 (`library/gap-bntyp-fable.md` L175-L260, Theorem OBS and its proof).
- Read for the cited inputs: row 785 (`library/gap-vmf-lip.md` L57-L75 Theorem V, L192-L313
  Corollary V1 and Lemma DC) and its check 790 verdicts (all HOLDS); row 1912
  (`library/gap-irx-dobrushin-astra62.md` L30-L66, L90-L136, L246-L308: norm (1), block law
  (5)-(10), test (17), (19)) and check 1916 items 3 and 5; FINISH rule 12; the band ledger
  update of 2026-12-01 (123/250); the Lean definitions `purity`, `PurityAlong`,
  `neutralProj`, `transferKernel`, `betaAt` that rows 2039 and 2050 cite.
- Every load-bearing step below was redone by hand. Cited results that a different model has
  already checked (rows 785/790, 1912/1916) were read at their statements and used as CITED.
- Exact script: `ym4d-drift-check/check_chain.py` (python3 -I, fractions and integers only,
  under one second): "tests 118 failures 0 PASS". It solves the layer system (6) of row 2050
  exactly. It builds the actual comparison graph of the eight-step slab on explicit tori of
  side 4 and 6, and checks site by site that the type-constant vectors solve their equations,
  that the largest row sum of C is 15/16, and that every column sum of the restricted G is
  22/329. It also checks the endpoint arithmetic of (3), (8), (9), (12) of row 2050 and of
  (10) of row 2039. This is a different data path from the authors' Lean files (which hold
  closed rational statements only). I did not replay the Lean files; the lead did.

## 1. Row 2039

### 1.1 The drift theorem, Section 1 (L43-L205): HOLDS

Statement. A bridge velocity J(x,z;w) satisfies identity (1) (L76-L78). For an equivariant
tensor U, the two quadratic-form inequalities (2) (L94-L99) must hold for every m >= 1, every
pin x and every middle w, with Z drawn from Q_m(w, .). With D = 1 - 4AB > 0, q = 2A/(1+sqrt D),
q_+ = (1+sqrt D)/(2B) and a base constant d_1 < q_+, the conclusion (3) is
Gamma_U P f <= q^2 P Gamma_U f and 0 <= r_1 <= q <= 2A.

Checks, by hand.

1. k^o (L58) is symmetric: k^o(w,x) = int k(gw,x) dg = int k(x,gw) dg = int k(g^{-1}x,w) dg.
   It is invariant in each argument. On invariant f, h_m and Q_m are the usual ones. HOLDS.
2. The joint law of the first two slices has density proportional to
   k^o(x,w) k^o(w,z) h_{n-2}(z), so W given Z = z has law b_xz (L139-L142). HOLDS.
3. The Jensen step (L145-L149). d_x G_f(x,z) is the covector b_xz(J^* df). The squared U-norm
   of a mean is at most the mean of the squared U-norm. This gives the displayed bound for both
   ends; the z-end uses J(z,x;w) and U(z). HOLDS.
4. (4) (L154-L157). Integrate over Z, use W given Z ~ b_xZ to undo the conditioning, then
   condition on W = w: Z given W = w has law Q_{n-1}(w, .). Inequality (2) at m = n - 1 is
   applied at fixed w and fixed covector df(w). So the test gradient stays at the middle point
   where it sits. This is the order of operations that MET's Step 3 does not have (MET takes
   the sup over f inside a_g before the mean over the drawn end). HOLDS.
5. Recursion (L162-L176). Q_n f(x) = E G_f(x, Z) with Z ~ Q_n Q_{n-1}(x, .). The chain rule
   splits d(Q_n f)(x) into the explicit term T1 = E d_x G_f(x, Z) and T2, the derivative of
   x' -> (Q_n Q_{n-1} phi_x)(x') at x' = x with phi_x frozen. Then
   |T1|_U <= A (Q_n Gamma_U f)^{1/2} by Jensen and (4), and
   |T2|_U^2 <= d_n^2 d_{n-1}^2 E Gamma_U^z G_f(x,Z) <= d_n^2 d_{n-1}^2 B^2 Q_n Gamma_U f(x).
   So d_n <= A + B d_n d_{n-1}. Finiteness of d_n (L162-L166) uses a compact Poincare
   inequality and covariance Cauchy-Schwarz; Section 2 L277-L291 gives one. HOLDS.
6. Fixed point (L178-L182). B t^2 - t + A = B (t - q)(t - q_+). The roots are
   (1 -/+ sqrt D)/(2B), and (1 - sqrt D)/(2B) = 2A/(1 + sqrt D). For q <= t < q_+ one has
   B t < 1 and q <= A/(1 - B t) <= t. The iterates from max(q, d_1) decrease to q. HOLDS
   (B = 0 is the trivial case d_n <= A; the note allows enlarging zero bounds, L136).
7. Limit and spectrum (L183-L205). Standard for a smooth strictly positive kernel on a compact
   product: simple top eigenvalue, invariant positive Omega, C^1 convergence of Q_n f to P f.
   Integration of r^2 Gamma_U f <= q^2 P Gamma_U f against nu gives r <= q. T positive gives
   r >= 0. HOLDS.
8. Equivariant averaging (L108-L118). For invariant f, G_f(gx, h'z) = G_f(x,z), b_xz is
   invariant under w -> l w, and df(lw) = df(w) o (Dl_w)^{-1}. So each transported field
   satisfies (1). For (2): Dg U(x) Dg^* = U(gx); h'Z has law Q_m(lw, .) when Z ~ Q_m(w, .);
   and X -> X U X^* is convex in the Loewner order. HOLDS.

Constants. A and B replace MET's alpha_far and alpha_near; q, q_+ and the base condition are
MET's with these replacements. Inequality (2) is a matrix Lyapunov inequality: transport the
middle covector to an end, weight it by U at that end, average over the drawn end.

### 1.2 The link-local test (5) and (5a), Section 2 (L207-L275): HOLDS

Weighted Cauchy-Schwarz with sum_j p_ij <= 1 gives
|sum_j J_ji^* xi_j|^2 <= sum_j L_ij |xi_j|^2 (L231-L233). Multiply by u_i(x), sum over i,
and compare coefficients of |xi_j|^2 with A^2 u_j(w): this is the first line of (5). The second
line is the same with the reversed velocity and u_i(Z). For (5a), insert the product envelope
and bound only the factor at the fixed pin. The mixture remark (L249-L252) holds: for m >= 2,
Q_m(w, .) is a mixture over the next slice y of the laws b_wy. HOLDS.

### 1.3 Velocity construction (6) and the finite-box Wilson test, Section 3 (L293-L435)

- (6) (L304-L313). The difference int pdot(y)(f(y) - f(yH)) has zero second term because
  int pdot = 0 and yH is Haar for fixed y. The derivative of f(yH^t) is df(yH^t)[yH^t l]. The
  change of variables w = yH^t gives (1) with the stated sign. HOLDS.
- The bound ||J_ji|| <= 2 pi beta R (L320-L333): |d log Phi_x| <= beta per unit link
  direction, centred gives |pdot| <= 2 beta p, and |l_j| <= pi. HOLDS (volume dependent, as
  the note says).
- (7), (8), (8a) (L336-L426). Not load-bearing for the chain (row 2050 does not use them).
  Spot checks: 3 E s = r E(1 - s^2) from the derivative of e^{rs}(1 - s^2)^{3/2}; with r <= 6
  beta this gives E s <= 1 - 1/(1 + 4 beta); the cap mass bound 8 d^3/(3 pi^3). These hold. (7)
  is CITED from row 1949 (check 1954) and I did not reread GD1-GD3.

### 1.4 Strict separation, Section 4 (L437-L541): HOLDS

Not load-bearing for the chain; checked because it fixes what the new test adds over MET.
With k = 1 + eps H x H, sigma H = 0 and h = 1, Q_m = P. The velocity is
J = eps H'(x) V_ab(w), and V_ab -> -sin uniformly. On the bump, u = c^2/L^2, so
sup sqrt(u) |eps H'| -> c; off the bump |eps H'| <= eps. So any A in (c, 1) works, and
B^2 = O(eps^2) because k <= 2 and the bump has sigma-measure O(eps^2). The base constant is
bounded independently of eps, and q_+ -> infinity. The test f = cos at x_eps gives a ratio
-> c/sqrt 2 > 1/2. On products, each link of a Q_1 draw hits the interval I with probability at
least sigma(I)/2, independently, so 4 alpha_far alpha_near > 1 for large |E|, while (5) keeps
the one-link constants. In the round metric the ratio is L/sqrt 2 > 1. I rederived each limit.
HOLDS.

### 1.5 The two-well kill test, Section 5 (L543-L646): HOLDS (scope stated below)

1. Bridge (L561-L563). Completing the square in e^{-a w^2/2} 2 cosh(bw) e^{theta w} gives two
   normal laws with means (theta +/- b)/a, variance 1/a, and weight ratio e^{2 theta b/a}. HOLDS.
2. Velocity (11) (L569-L579). Total covariance: Cov(f, W) = sum q_s Cov_s(f, W) +
   q_+ q_- (gamma_+ f - gamma_- f) d. Gaussian integration by parts gives f'/a for the first
   part, and gamma_+ f - gamma_- f = int f'(w) K(w) dw. So J_theta p_theta =
   beta (p_theta/a + q_+ q_- d K), and J_theta >= beta/a = 2/5. HOLDS.
3. Uniqueness (L579-L583). On M = R a second integrable velocity differs by a constant times
   1/p_theta, and integrability forces the constant to be zero. HOLDS.
4. Value at the saddle (L614-L627). I recomputed p_theta(0) =
   sqrt(a/(2 pi)) e^{-(theta^2 + b^2)/(2a)}/cosh(theta b/a). This gives exactly the displayed
   formula for J_theta(0). The last factor is at least e^{(|theta| - b)^2/(2a)} >= 1. For
   |theta| <= b, K(0) is the standard normal mass of an interval that contains [0, T_0] or
   [-T_0, 0], with T_0^2 = 2t/5 >= 80. So K(0) >= 1/2 - 1/(2 T_0^2) > 3/8, and
   J_theta(0) >= (2/5)(1 + 3) = 8/5. HOLDS.
5. Draw from the saddle (L597-L612). I checked that v_j = 2^{-j}/beta satisfies
   (aI - beta N) v = e_1 + beta v_{m+1} e_m on the path for every m >= 1 (also in the script),
   so G_{1j} <= v_j; the conditional mean of beta Z is in [-b, b] and its variance is at most
   beta/2. One-sided Chebyshev gives at least 1/2 - 1/(4t); the note's 1/2 - 1/(2t) is weaker
   and also true. Both are >= 1/4. HOLDS.
6. First line of (2) at x = w = 0 (L628-L631): u(x)/u(w) = 1, so
   A^2 >= (1/4)(8/5)^2 = (4/5)^2 for every weight u. This uses Q_m directly; no limit is needed.
   HOLDS.
7. Second line (L640-L644): (2/5)^2 Q_m u <= B^2 u. Pass to P by total-variation convergence
   (monotone truncation handles unbounded u). If B < 2/5 then P^n u <= rho^n u with rho < 1,
   and stationarity gives nu(u ^ 1) = 0, a contradiction. HOLDS.
8. Hence 4AB >= 32/25 > 1 for every positive smooth weight and every velocity. HOLDS.

Scope (not a correction; the note states it). The class is one real variable per slice,
K trivial, one time step (N = 1), any positive terminal weight. The result says that the drift
hypothesis at N = 1 excludes the two-well chain. It says nothing about the slab kernel T^N of
that chain at large N; there the theorem would give only a rate q^{1/N}, which is consistent
with the tiny gap. M = R is not compact; the test concerns hypothesis (2) itself, not the
compact theorem, as L556-L559 say.

### 1.6 Clustering and the PUR conclusion, Section 6 (L648-L800)

- Cylinder bound (12) (L650-L680). On invariant functions the slab Doob kernel is P^N, so
  rho_i^N <= q and rho_i <= q^{1/N}. Covariance equals <Fbar, P^t Gbar>_nu, and the spectral
  bound with Cauchy-Schwarz gives (12). The fixed-volume time limit is standard (Hilbert-Schmidt,
  trace-norm convergence to the top projection). HOLDS.
- Limits with stated order (L682-L695). Weak local limits pass means, products and second
  moments of bounded continuous local tests. HOLDS.
- Joint limits with orbit pins (L697-L752). NOT CHECKED in detail. Row 2050 does not use it
  (it uses the stated-order limits only), and it carries extra hypotheses on pinned laws.
- Neutral purity (L754-L800). K_0 (vertex gauges and the eight centre translations) preserves
  the transfer; the range of the transfer is gauge invariant; the average of the eight commuting
  involutions is the orthogonal projection onto their fixed space. I read the Lean definitions:
  `purity` is Re(tracePW(P_0 T^{2u})/tracePW(P_0 T^u)^2) with `neutralProj` the average of the
  eight centre translations; this equals (1 + s(2u))/(1 + s(u))^2 when the trace is the spectral
  trace. Then s(u) <= q^{(u-u_0)/N} s(u_0) termwise, purity >= (1 + s(u))^{-2}, and s(u) <= 1/6
  gives 36/49 >= 457/625 (36 x 625 = 22500 >= 22393 = 49 x 457). The product remark
  s(u_0) = (1 + r^{u_0})^d - 1 (L787-L791) is correct and shows that a common link rate does
  not bound the early trace. HOLDS. The identification of `tracePW` with the spectral trace is
  taken as the note states it; I did not read `tracePW`.
- The (PUR-io) sufficiency paragraph (L793-L800) restates row 2033 Corollary PUR with K_0. It
  reads the cube at beta = betaAt(L, M, k, g_0), which is the bare Wilson weight at the
  calibrated coupling (Lean `PurityAlong`, `betaAt` = 1/g_k^2). HOLDS.

## 2. Row 2050

### 2.1 One-sphere current (2), (3) (L94-L137): HOLDS

- (2): write the covariance as half the mean of (f(Y') - f(Y))(s(Y') - s(Y)) with Y = a,
  Y' = ah, a and h Haar; integrate the derivative of f along a h^t; change a to y = a h^t. The
  tangent is y l. Sign and factor 1/2 are right.
- |a + b - y| <= 1: in the plane of the arc, a + b = 2 cos(theta/2) m and m.y >= cos(theta/2)
  because |1 - 2t| <= 1 and theta <= pi. So p(a)p(b)/p(y) = e^{F.(a+b-y)}/Z <= e^r/Z.
- Under Haar, theta has density proportional to sin^2 theta and is independent of the axis e.
  So E theta = pi/2 and E|v.e| = 1/2. With |s(b) - s(a)| <= 2 delta s this gives
  K(r) = pi e^r/(4 Z(F)).
- Z(F) >= 1 + r^2/8 (even series, E y_1^2 = 1/4); e^r/(1 + r^2/8) increases; e^{3/2} < 9/2 by
  the degree-5 partial sum and a geometric tail with ratio 3/14 (script); so
  K <= (9/2)(32/41) = 144/41 < 4 for r <= 3/2.

### 2.2 Product current (4) (L139-L171): HOLDS

This is row 785 Lemma DC (9)-(11) (check 790: HOLDS) plus (2) at each site. I rederived:
delta(P s) <= R^T delta(s) with R = (1 - 1/D) I + C/D; telescoping s - mu(s) =
sum_k (I - P) P^k s; mu(f (I - P) g) = D^{-1} sum_a mu(Cov_a(f, g)); and
D^{-1} sum_k (R^T)^k = (I - C)^{-1} for symmetric C. For a test of the middle slice only the
middle components count, and conditioning on W keeps the envelope by convexity.

### 2.3 Fixed-sign slab, scores, and the layer system (5), (6) (L173-L270): HOLDS

- The four-step physical kernel is the temporal-gauge kernel with one vertex-gauge average at an
  end; for the bridge both gauges can be placed at the pins. The pin spatial factors are constant
  in the integrated variables and cancel. The middle slice has full spatial weight. (5) HOLDS.
- Score s_i = beta Y_{1,i}.[g_{L,a}(c xi) g_{L,b}^{-1}]: |s_i| <= beta, and chord seminorm beta
  on each of its three sites (quaternion multiplication and inversion are chord isometries).
  HOLDS.
- C_ab = (1/4) beta (number of shared factors) by Corollary V1 (row 785, check 790: HOLDS; the
  staple changes by at most beta times the chord change per shared factor). Row sums: layer 1
  and 7 links 12 + 1 + 2 = 15, interior links 14, pin spins 12, all over 16. So alpha = 15/16.
  Tilts are at most 6 beta = 3/2. The script confirms the largest row sum 15/16 on explicit
  tori of side 4 and 6. HOLDS.
- (6): I derived the nine equations from the counts (spin: 6 spin and 6 layer-1 neighbours,
  source 6 beta; layer 1: 12 + 1 + 2 neighbours, source beta; and so on). The exact solution is
  the stated vector over 31255, and v_4 = 2090/31255 = 22/329 (script). The script also checks
  site by site on explicit tori that the type-constant vector solves (I - C) v = B1, so the
  reduction to types is right. Column sums: (B^T (I - C)^{-1} 1_{Y4})_i = beta (2 w_0 + w_1) =
  22/329 at every end link (script, exact and on explicit tori); the counting argument of
  L259-L264 gives the same. HOLDS.
- Free base (L266-L270): the free matrix is entrywise at most a principal submatrix of C, so its
  Neumann series is dominated termwise. The exact free solution has v_4 below 22/329 (script).
  HOLDS.

### 2.4 Restoring the centre projection (7)-(9) (L272-L378): HOLDS

- p = sum_c a_c p_c over 64 sign pairs with a_c = Z_c/sum Z_d. HOLDS.
- First bound of (7). The gradient of log(p_c/p_*) in w_j is the difference of the two
  conditional means of beta (Y_{3,j} + Y_{5,j}).zeta given W = w (normalisers do not depend on
  w). Cut moves are Haar-preserving changes of the pin spins by central signs. With the cuts half
  a period from j, the two sectors differ only in the conditionals of crossing links of layers 1
  and 7 and their pin spins. Each C-edge moves the base site by at most one in each cyclic
  coordinate, so the graph distance is at least n/2 - 1 >= d. Lemma DC (row 785) then gives
  2 (2 beta) alpha^d/(1 - alpha) = 16 alpha^d at beta = 1/4. Freezing W only removes vertices.
  HOLDS.
- Second bound of (7): per-link arc length at most pi < 4, 3 n^3 links, and the normalised
  ratio has mean one, so |log(p_c/p_*)| <= 192 n^3 alpha^d. HOLDS.
- (8): n^3 (15/16)^{n/2 - 2} <= 2^{-30} at n = 2048 (exact integer check), the ratio from n
  to n + 2 is below one, and e^x <= 1/(1 - x) gives M <= 2. HOLDS.
- Sign-probability current. a'_c = a_c (m_c - sum_d a_d m_d), sum |a'_c| <= 2 beta. The score
  b = sum a'_c p_c/p_* has reference mean zero, and sum_c a'_c p_c(f) = Cov_{p_*}(f, b). Its
  round gradient is at most 2 beta M t_n; chord >= (2/pi) arc gives chord seminorm
  <= (pi/4) M t_n <= M t_n. Then (4) on the reference law, row sums of (I - C)^{-1} at most 16,
  K <= 4, and the factor p_*/p <= M give 64 M^2 t_n <= 4096 alpha^d per pair (j, i). HOLDS.
- (9): the second term is present at every pair, so a row or column sum gets
  3 n^3 x 4096 alpha^d = 12288 n^3 alpha^d <= 12288/2^30. Total
  (144/41)(22/329) + 12288/2^30 < 1/4 (exact). HOLDS.
- Free base: all sectors have the same partition function (translate all integrated slices by
  the centre element), so a'_c = 0 and the second current is zero. HOLDS.

### 2.5 Both weights and the late-time factor (L380-L424): HOLDS

- Unit weight: p_ij = 4 H_ji gives sum_j p_ij < 1 and L_ij <= H_ji/4, so both lines of (5) are
  at most 1/16 at every field and every m: A = B = 1/4. The base gives d_1 <= 1/4 by weighted
  Cauchy-Schwarz and Jensen. q solves q^2 - 4q + 1 = 0: q = 2 - sqrt3, q_+ = 2 + sqrt3. HOLDS.
- Plaquette weight: 1/3 <= u_i <= 1 (four defects in [0, 2], beta = 1/4), so A^2 = B^2 =
  d_1^2 = 3/16, q = 1/sqrt3, q_+ = sqrt3. HOLDS.
- The slab kernel meets the hypotheses of row 2039 Section 1 (compact product, Haar, K_0 acts
  by isometries, smooth strictly positive kernel, T^4 positive). Then (10) and (11) follow from
  row 2039 (12) and (13) with N = 4. HOLDS.

### 2.6 Early trace from row 1912 and the passing claim (L426-L475): HOLDS

- Trace identity: inserting the centre translation at the time cut gives the twisted trace,
  and the average over the eight twists is Tr(T^a P_0) = lambda_0^a (1 + s_n(a)); hence
  p_n = log lambda_0. HOLDS.
- Compatibility (check 1916 correction to (19)): for the bare Wilson action there are no
  polymer terms, every plaquette lifts from one local action, and translating the cut while
  multiplying the intermediate slices by the centre element moves the twist back. A twist is a
  plaquette-sign assignment, which row 1912 covers. HOLDS.
- Constants in 1912 (17), (19): K(0) = 1/4; s theta beta K(0) <= 3/32 < 11/100, so tau = 1 and
  q = 83/85 for every theta in [0, 1]; r = 0 so rho_s = omega = 0; planar periods n >= 10, the
  other two n, a >= 6; D = 2 max_B sum v_u <= 2 x 512 x 17/10 < 2048; g = 1, n_- >= 1;
  log(3/2) >= 1/3. So C <= 8 x 2048 x (3/2) x (85/2) x 3 = 3133440 < 2^22, and
  Omega = max(2^{-1/16}, (2/3)^{1/8}) = 2^{-1/16} since 4/9 < 1/2. This gives (12). HOLDS.
- Passing claim: for n = 1024 k with k >= 2048, a = u_0 = 2 floor(n/2048) satisfies a >= 2048,
  n <= 2048 a and u - a >= a with u = n/512 (both parities of k; script). The right side of (12)
  is at most 2^55 a^4 2^{-a/16} <= 2^{-29}, decreasing for a >= 2048. So s_n(a) <= 1, and (11)
  gives s_n(u) <= (2 - sqrt3)^3 < 1/8 < 1/6, purity >= 36/49 >= 457/625. HOLDS.

## 3. Scope of the closed chain at beta = 1/4

**Scope: correct.** The chain proves, for the bare isotropic Wilson weight at the one fixed
coupling beta = 1/4 (and, by the note's monotonicity remark, 0 < beta <= 1/4), on even cubes of
side n >= 2048: the marked-velocity bound, the rate q = 2 - sqrt3 per four steps, cylinder
clustering, and the neutral purity pass for 1024 | n, n >= 2^21. Both RESULT lines say that
no band endpoint moves. beta = 1/4 lies below the proved wide-scope strong endpoint 123/250
(ledger update 2026-12-01), which already gives fixed-coupling clustering there. So the
ledger changes nothing. The new content is a worked instance of the three-slice drift route
from velocity to purity, not new coverage.

**What the calibrated case still needs** (the consumer `PurityAlong` reads the bare Wilson cube
at beta_k = betaAt(L, M, k, g_0) = 1/g_k^2, which grows without bound along the cutoffs):

1. A marked-velocity bound, (2) or (5) of row 2039, with 4AB < 1 and the base, for the slab
   kernel of T^N at beta_k on cubes of side n = l L^k, with N/n small enough for (13):
   (u - u_0) log(1/q)/N >= log(6 s(u_0)) with u = n/512. This is the response part of (H-typ) of
   row 2033 Section 3.2. Its content is a neutral gap of order 1/n in lattice units, which is the
   crux.
2. The single-site majorant of row 2050 cannot supply item 1. Its row sum is at least
   (12 + 3) beta/4 for interior and end layers, so it needs beta < 4/15 before the velocity
   budget 1/4 is even considered; at 51/50 the spatial terms alone give 12 (51/50)/4 > 1
   (row 2050 L501-L504, ARGUED there and correct as arithmetic).
3. An early neutral trace bound s_n(u_0) at beta_k. Row 1912 (19) needs its strict Dobrushin
   test (beta below 3366/7625 in its units) and exact period compatibility; neither reaches
   beta_k. Row 2039 L787-L791 shows that a common link rate does not give this budget.
4. If the route goes through effective actions instead, their period compatibility is open
   (check 1916), and row 2039 L831-L833 notes that the blocked action needs its own return
   estimate.

## 4. Verdict table

| # | Step (source lines) | Verdict |
|---|---|---|
| 1a | Row 2039 drift theorem: statement (2), (3), proof (4), recursion d_n <= A + B d_n d_{n-1}, fixed point, limit, spectrum (L43-L205) | HOLDS |
| 1b | Row 2039 equivariant averaging (L108-L118) | HOLDS |
| 1c | Row 2039 link-local test (5), (5a) and the probability verifier (L207-L275) | HOLDS |
| 1d | Row 2039 velocity (6) and the finite-box Wilson current (L293-L333) | HOLDS |
| 1e | Row 2039 (7), (8), (8a) (L336-L435), not load-bearing | HOLDS on spot checks; (7) CITED, not reread |
| 1f | Row 2039 strict separation example (L437-L541) | HOLDS |
| 1g | Row 2039 two-well test: A >= 4/5, B >= 2/5, 4AB >= 32/25 for every positive weight (L543-L646) | HOLDS (scope: one real variable, K trivial, N = 1) |
| 1h | Row 2039 cylinder clustering (12) and stated-order limits (L650-L695) | HOLDS |
| 1i | Row 2039 joint limits with orbit pins (L697-L752) | NOT CHECKED (not load-bearing) |
| 1j | Row 2039 neutral purity (13) and the PUR-io sufficiency (L754-L800) | HOLDS (tracePW taken as the spectral trace) |
| 2a | Row 2050 one-sphere current (2), K(r) <= 144/41 (L94-L137) | HOLDS |
| 2b | Row 2050 product current (4) via Lemma DC (L139-L171) | HOLDS |
| 2c | Row 2050 slab (5), scores, alpha = 15/16, system (6), v_4 = 22/329, column sums, free base (L173-L270) | HOLDS (exact script, explicit tori) |
| 2d | Row 2050 centre restoration (7), (8), second current, (9) (L272-L378) | HOLDS |
| 2e | Row 2050 both weights, q = 2 - sqrt3 and 1/sqrt3, late-time factor (10), (11) (L380-L424) | HOLDS |
| 2f | Row 2050 early trace (12) from row 1912 (17), (19), compatibility (L426-L463) | HOLDS (CITED 1912, checked 1916) |
| 2g | Row 2050 passing claim for 1024 \| n, n >= 2^21 (L465-L475) | HOLDS |
| 3 | Scope at beta = 1/4: fixed coupling below 123/250, no endpoint moves | HOLDS; calibrated needs listed in Section 3 |

RESULT: no FAILS and no GAP in the load-bearing steps. Row 2039's link-local three-slice drift theorem, its clustering and late-time purity factor, and its two-well kill test (4AB >= 32/25 for every positive weight; scope one real variable, K trivial, N = 1) HOLD. Row 2050's marked velocity bound at beta = 1/4, N = 4 (both weights, centre projection, even n >= 2048), the factor (2 - sqrt3)^((u - u_0)/4), and with row 1912's (19) the purity pass for 1024 | n, n >= 2^21 HOLD (exact script 118/118). The chain is correctly scoped: one fixed coupling below 123/250, no endpoint moves. The calibrated case still needs a marked-velocity bound and an early neutral trace at beta_k = betaAt(L, M, k, g_0); the single-site majorant used here cannot reach beta above 4/15. Not checked: row 2039's joint-limit paragraph with orbit pins (not load-bearing).
