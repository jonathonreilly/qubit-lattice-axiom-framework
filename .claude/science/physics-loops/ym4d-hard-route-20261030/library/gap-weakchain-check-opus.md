# Row 2057: targeted check of the weak-side chain 2035 -> 2049 -> 2054

Checker: Claude Opus 5.5 (laptop subagent), by hand. Rule 12 (c) of FINISH.md.
Status: done 2026-12-01. Verdict table and RESULT at the end.

Notes checked (all by gpt-6.2-astra, unchecked before this row):
- row 2035, library/gap-cub6-astra62.md: (S) at the stated calibration gives (6).
- row 2049, library/gap-suscept-astra62.md: (A) gives (S); re-derives row 1827's n^2 cancellation.
- row 2054, library/gap-actionA-astra62.md: (P) gives (A); beta 2.2 outside the tail.
Base: row 2032 (library/gap-step1-cub-astra62.md), condition (6), checked by row 2034.

## Log

- Read in full: row 2032 (L1-L762), check 2034 (L1-L383), row 2035 (L1-L751),
  row 2049 (L1-L969), row 2054 (L1-L924), crux card, FINISH rule 12.
- Lean calibration read: `lean/gapchain/GapChain/PurIo.lean` (coupling_limits_at_offset)
  gives only beta_K/(K log L) -> 11/(3 pi^2); `Stage0.lean` L151 betaAt = g_SA^-2.
- Link 1 (row 2035): (S) => (6) redone by hand. Notes follow in Section 1.
- Link 2 (row 2049): Laplace identity, envelope, (1), (3), (4), (5), (9) and the
  n^2 cancellation redone by hand. Notes in Section 2.
- Link 3 (row 2054): (P) => (A), (2), (6)-(7), (12)-(16) redone. Notes in Section 3.
- GUIDE script `ym4d-weakchain-check/vacuum_guide.py` (floats, no proof weight),
  log `ym4d-weakchain-check/vacuum_guide.log`. Run: `python3 vacuum_guide.py` in that
  folder (needs numpy; `python3 -I` hides the user site-packages here).

Line numbers: "2035 Lx" is library/gap-cub6-astra62.md, "2049 Lx" is
library/gap-suscept-astra62.md, "2054 Lx" is library/gap-actionA-astra62.md,
"2032 Lx" is library/gap-step1-cub-astra62.md.

## Section 1. Link row 2035: (S) gives (6) with f_K = p(beta_K)

### 1.1 Statement and quantifiers (2035 L77-L113)

Target (6) (2035 L80-L82) is row 2032's (6) (2032 L582-L585) with
a_t = c x_t log L, c = 11/(8 pi^2). Check: a_t = 3d/(2u_t) with u_t = 4/x_t,
d = 11 log L/(3 pi^2) gives a_t = 3 (11 log L/(3 pi^2)) x_t/8 = 11 x_t log L/(8 pi^2).
Same boxes n = tL^K, same beta_K on all four tori, same "every sufficiently
late K", same fixed x_t. Match.

(S) (2035 L103-L105): for each t in {s, qs} and every late K,
int_0^inf y |D_(n,M) V(beta_K + y) + 3d/(u_t + y)^3| dy <= a_t/8, with
M = 2L^(6K + r_K), L^(r_K) >= 1 + beta_K.

### 1.2 The implication, redone by hand

- Bulk bound (1) (2035 L122-L132). The tile product and the large torus use the
  same 4(kb)^4 Haar links. The plaquette lists are in bijection by origin and
  orientation. Only origins with x_mu = b - 1 or x_nu = b - 1 (mod b) differ:
  at most 2(kb)^4/b per orientation, six orientations, each a_p in [0, 2], so
  |A_large - A_tiles| <= 24 (kb)^4/b. Hence |F(kb) - k^4 F(b)| <= 24 B (kb)^4/b.
  Cauchy via common multiples gives p(B) and |F_B(b)/b^4 - p(B)| <= 24B/b. HOLDS.
- Replacement of the auxiliary pair by p(beta)(L^4 - 1)n^4: the error is
  (n/M)^4 (24 B L^3 M^3 + 24 B M^3) = 24(L^3 + 1) B n^4/M. With
  M >= 2(1 + beta_K)L^(6K): at most 12(L^3 + 1) t^4 L^(-2K) -> 0. HOLDS.
- Endpoint (2035 L142-L158). From Z_b(B) ~ c_b B^(-p_b) log B, p_b = (9b^4 - 3)/2:
  D_(n,M) of p_b is (9/2)[(Ln)^4 - n^4 - w((LM)^4 - M^4)] = 0 and the -3/2 parts
  cancel pairwise; the log log B coefficient is 1 - 1 - w(1 - 1) = 0. In log c_b,
  6 log b - 3(2 log b) = 0, constants and b^4 terms cancel. So
  D_inf = -3 D_(n,M) rho with rho_b -> 0 (2032 (3): rho_b = -kappa_4/b^2 + O(b^-4)).
  D_inf -> 0 as K -> inf. HOLDS (rests on the cited fixed-cube equivalent, rows
  1143/1145, accepted by check 2034 Item 3).
- B F'_B(b) -> -p_b (2035 L160): I redid the convex secant argument. With
  F(B) = -p log B + log log B + c + o(1) and F convex,
  B F'(B) <= [F(B(1 + e)) - F(B)]/e -> -p log(1 + e)/e and the left secant gives
  the reverse bound; e -> 0 gives the limit. So B D'(B) -> 0. HOLDS.
- Integration by parts (2035 L164-L177): int_0^T y D''(beta + y) dy =
  T D'(beta + T) - D(beta + T) + D(beta). As T -> inf: T D'(beta + T) -> 0,
  D(beta + T) -> D_inf. The comparison T_t(y) = -3d/(2(u_t + y)) has T_t(0) = -a_t,
  T_t'' = -3d/(u_t + y)^3 and int_0^inf y T_t'' dy = T_t(0). Subtracting:
  D(beta) + a_t = D_inf + int y [D'' - T_t''] dy, and D'' - T_t'' is exactly the
  integrand of (S). So |D(beta_K) + a_t| <= |D_inf| + a_t/8. Late K makes |D_inf|
  and the bulk error each <= a_t/16. Total <= a_t/4. HOLDS.
- f_K = p(beta_K) is common to t = s, qs and independent of s, q. HOLDS.

The implication (S) => (6) uses no growth condition on beta_K. It holds on any
index set where (S) holds at both t.

### 1.3 Reference response (2035 L215-L290)

- (2) (L221-L247): I redid it. |Z(vz)| <= Z(v Re z) <= Z(v/2) for |z - 1| <= 1/2
  (A >= 0); G_v is uniformly bounded, converges to z^(-p) on the real segment,
  so its Taylor coefficients at 1 converge (Cauchy bounds plus subsequences).
  Then v^k (log Z)^(k)(v) -> (-p log z)^(k)(1): -p, p, -2p. Adding alpha log v,
  alpha = p + 3/2, gives 3/2, -3/2, 3. HOLDS.
- (3) (L249-L263): T'' + 3d/w^3 = -int_(w-d)^w [(3 + e(tau))/tau^3 - 3/w^3] dtau with
  |e| <= eps(u - d) and tau >= w(1 - d/u). The bound (3) follows. HOLDS.
- Scope correction (L261-L268). The bracket in (3) tends to zero only as u -> inf.
  Here u_t is FIXED in K. So the fixed-cube reference meets the pole within
  a_t/16 only when u_t >= u_*(d, h), that is at small enough box coupling x_t.
  "The cost in (S) is o(d/u)" is a statement about large u, not about late K.
  The text sets u_* but does not say that u_t >= u_* is an extra condition.
  The implication (S) => (6) does not use this section.

### 1.4 Bare-boundary error (2035 L422-L502)

- Two-copy covariance formula: (1/2) E[(e0 - e0~)(ez - ez~)] = Cov. HOLDS.
- (7): J = 2r concentric boundaries; one failed plaquette per boundary; 2J = 4r
  direction incidences on four axes, so one axis occurs >= r times; distinct
  boundaries give distinct plaquettes. Row 1149 (23) (CITED, checked by row 1150;
  not redone here) per copy and independence give z_B^(-r) e^(-r delta B).
  z_B >= c(1 + B)^(-3/2) redone (Haar density (2/pi) sin^2, cap of radius
  (1 + B)^(-1/2)). HOLDS given row 1149 (23).
- (8): |integrand| <= 12 * 12/2 = 72; four volume factors give
  (1 + L^8)(n^8 + n^4 M^4); the y-integral of e^(-r delta y/2) y is finite. HOLDS.
- Order of choices (L489-L502): needs limsup K/beta_K < inf. True on the
  first-passage sequence under the hypotheses of PurIo.coupling_limits_at_offset
  (beta_K/(K log L) -> 11/(3 pi^2) > 0). HOLDS on that sequence.
- Outermost good boundary and conditioning (L504-L516): the selection event is
  measurable with respect to the boundary and outer links; domain Markov
  property of the Wilson measure. HOLDS. Not used by (S) => (6).

### 1.5 Order of limits and calibration

Row 2032's (6) is a calibrated statement: same beta_K on four boxes of sides
tL^K, K -> inf, x_t fixed. Row 2032's coefficient (2) is iterated (g -> 0 at
fixed N first); (6) does not use it. Row 2035 works in the calibrated order. It
uses fixed-cube (iterated) asymptotics only for B -> inf at fixed K (the
endpoint D_inf), and then K -> inf. That use is legitimate. The orders match.

Calibration caveat (applies to the whole chain). x_t (u_t = 4/x_t) is a free
fixed constant in (S), (A) and (P). No row relates u_t to the release's
beta_K. The Lean result gives only the ratio limit beta_K/(K log L) ->
11/(3 pi^2); it allows beta_K - (11/(3 pi^2)) log(tL^K) to drift by o(K). For
(S) to have a chance, the bare sequence must keep the box coupling at side t
fixed. The chain carries this as part of each hypothesis, together with
0 < x_qs <= 2 x_s (2035 L347-L372). The cross test (L360-L370) is redone:
subtracting the two tests at side qs gives |a_qs - a_s| <= a_qs/8 + 3a_s/4,
so a_qs <= 2 a_s. HOLDS.

### 1.6 Strength (2035 L676-L714)

(S) is the Taylor form D(beta) = D_inf + int y D'' with the absolute value moved
inside the integral. The example (Q_a - P = z(1 - z)(z - a), checked) shows (S)
is strictly stronger than the endpoint bound. So link 1 is not a restatement,
and not a weakening: it proves f_K = p(beta_K), the endpoint and the bulk error,
and replaces (6) by a strictly stronger, more local hypothesis.

Verdict link 1: HOLDS. Scope correction: Section 1.3.

## Section 2. Link row 2049: (A) gives (S) for every late cutoff

### 2.1 Laplace identity and envelope (2049 L75-L112)

- With eight independent copies at beta, tilting by e^(-yS) moves every copy to
  beta + y. E_(beta+y) Q = sum_b c_b Var_(b, beta+y)(A_b). So the (S) integrand is
  L(xi + mu*h)(y)/L mu(y); L h(y) = (3d/2) 2/(u + y)^3 = 3d/(u + y)^3. HOLDS.
  The coefficients c = (1, -1, -w, w) on (Ln, n, LM, M) are exactly D_(n,M) of
  row 2035. Match.
- int y L g(y) dy = int_0^(1/u) dr/(2r(1 + log(1/(ur)))^(3/2)) = int_1^inf dv/(2v^(3/2)) = 1.
  HOLDS.
- Envelope: for nu restricted to [0, T], L nu(y) = y int e^(-yE) H(min(E, T)) dE.
  |H(min(E,T))| <= (a/16) J(min(E,T)) <= (a/16) J(E) (J nondecreasing). So
  |L nu(y)| <= (a/16) L mu(y) L g(y), cost <= a/16. HOLDS.

### 2.2 High-energy estimate (1) (2049 L114-L168)

Redone line by line.
- Lower bound: tree gauge leaves 3V + 1 Haar links; the cap theta <= beta^(-1/2)
  has Haar mass >= (8/(3 pi^3)) beta^(-3/2); each plaquette angle <= 4 beta^(-1/2),
  a_p <= 8/beta, beta A <= 48V. HOLDS.
- Upper bound: temporal gauge with one seam per line; dropping plaquettes
  increases the integral; 3b^3 chains of b - 1 differences give
  z_(beta/2)^(3b^3(b-1)); z_v <= (pi^(5/2)/2) v'^(-3/2) with 1 - cos >= 2 theta^2/pi^2.
  The log beta coefficient is exactly (9b^3 + 3)/2. The constants obey the stated
  bound since log c_0 < 0 and log C_0 > 0. HOLDS.
- (9b^3 + 3)/2 <= 6 b^4/n for b >= n gives E exp(beta S/2) <= e^(DW). Markov gives
  mu(S > T/4) <= e^(-DW), mu(S > T/2) <= e^(-3DW) with T = 16DW/beta. Then
  P_(beta+y)(S > T/2) <= 2 e^(-3DW - yT/4) (needs e^(-DW) <= 1/2). HOLDS.
- |Q| <= 72 sum b^8 <= 18 W^2 since W^2 = 4 (sum b^4)^2 >= 4 sum b^8. Marked tail
  cost 18W^2 * 2 * 16/T^2 * e^(-3DW) = 576 W^2 T^(-2) e^(-3DW). Convolution:
  2a e^(-3DW) and int_(T/2)^inf h r^(-2) dr = a e^(-uT/2). HOLDS.
- (1) -> 0: W >= M^4 >= (1 + beta)^4 and W^2/T^2 = beta^2/(256 D^2). HOLDS for
  every sequence with beta_K >= 2; boundedness of D is not needed.

### 2.3 Bottom of the interval (2049 L170-L301)

- (2): dimension counts redone: based quotient 9b^4 + 3; at a centre 12 constant
  link coordinates and D_0 = 9(b^4 - 1) transverse ones; v^(D_0/2 + 2) = v^(p_b - 1);
  regular flat locus of dimension 6 with normal rank 2p_b. The radial change
  (s, h_1, h_2) redone: dx dy dz' = 2 s^(-3) ds dh_1 dh_2 and the Jacobian gives
  2 (ds/s)(h_1 - h_2)(1 - h_1/s^4)(1 - h_2/s^4); sum |X_i x X_j|^2 = h_1 + h_2 +
  h_1 h_2/s^4. The ds/s gives (1/4) log(1/v). The O(v^(1/4)) remainder is a hand
  sketch; I accept it at that level. Laplace transform consistent with the
  B^(-p) log B equivalent. HOLDS (sketch level).
- (3): Dirichlet(alpha_1..alpha_8, 1) moments give
  E(z_b - z_b')^2/2 = alpha/(alpha_0(alpha_0 + 1)) with alpha_0 = P + 8h' + 1;
  sum_b c_b (p_b + h') = (9/2) sum c_b b^4 + (h' - 3/2) sum c_b = 0. HOLDS.
- (4): substitution v_i = E z_i gives E^(P+2) for xi and E^P for mu; the m^8
  coefficient against q is (3) at h' = 0; the m^7 coefficient is a constant times
  (3) plus -d/dh'(3) at 0; both vanish. So |xi| <= C_K mu E^2/m^2. The h-part is
  <= (d/2) E^3 mu. J >= c mu E^2 m^(-3/2) from r in [E/4, E/2] and
  mu([0, E/2])/mu([0, E]) -> 2^(-P). Ratio -> 0. HOLDS (E_- depends on K).

### 2.4 Composition (A) => (S) (2049 L329-L355)

[0, E_-] by (4), [E_-, T] by (A): a/16; (T, inf) by (1): a/16 at late K; sum a/8.
This is exactly row 2035's (S) at each t and every late K for which (A) holds.
HOLDS.

### 2.5 Inverse-log tower (2049 L303-L327, L549-L694)

- (5): transform of (2) is l Gamma(p) B^(-p)(log B + k), k = j/l - psi(p).
  B^2 F'' = p - (log B + k)^(-1) - (log B + k)^(-2) + O_b(B^(-1/4)). Sum c_b p_b = 0,
  sum c_b = 0, so the contrast is k_D/(B^2 log^2 B) + O(1/(B^2 log^3 B)). HOLDS at
  fixed K.
- (9) structure: charged colours give, per scalar mode, orbit volume lambda^(1/2)
  and three normal Gaussians lambda^(-3/2); two charged colours give
  U_b(theta)^(-2). The constant C_b = 4/|S^3| is forced by epsilon-independence
  of the total. I accept the matching at sketch level.
- Size comparison (L645-L683) redone: H_0 part by Poisson summation,
  b^4 sum_(k != 0) H0^(bk)(e^(ik.theta) - 1) <= C b^-2 min(|theta|, 1) (sum |k|^-5
  converges in 4D, H0^ = O(|k|^-6) from a degree-2 homogeneous remainder);
  D part: only s in [1/b^2, 1/b'^2] remains and Theta_theta - Theta_0 has no k = 0
  dual term, so it is O(s^-2 e^(-1/(8s)) min(|theta|, 1)). Hence |k_b - k_inf| <= C b^-2.
  HOLDS (given (9)).
- Cost O(n^-2/log beta): d/dk of d^2/dB^2 log(log B + k) is O(1/(B^2 log^2 B));
  sum c_b f(k_b) = sum c_b (f(k_b) - f(k_inf)); int y/(B^2 log^2 B) dy <= int_beta^inf
  dB/(B log^2 B) = 1/log beta. HOLDS. Scope (stated by the row, L693-L694): this
  bounds the explicit subtracted function only, not the remainder of F_b'' at
  B near beta_K with b = n growing.

### 2.6 The n^2 cancellation of row 1827 (2049 L696-L880), redone by hand

This is the item check 2034 left open. I redid every step that (10) uses.

(a) Double-cubic graph. With X_1 = u_mu(x), X_2 = u_nu(x + e_mu),
X_3 = -u_mu(x + e_nu), X_4 = -u_nu(x), the cubic action is
(1/2) sum_(a<b<c) det(X_a, X_b, X_c). Grouping: det(X1, X2, X3) + det(X1, X3, X4) =
det(u_mu(x), u_mu(x + e_nu), u_nu(x) + u_nu(x + e_mu)); and
det(X1, X2, X4) + det(X2, X3, X4) = det(u_nu(x), u_nu(x + e_mu), u_mu(x) + u_mu(x + e_nu)).
So A_3 = (1/2) sum_x sum_((i,j), i != j) det(u_i(x), u_i(x + e_j), u_j(x) + u_j(x + e_i)).
Wick: E[det(a) det(b)] = 6 det C (contractions inside one det vanish by
antisymmetry; colour sum eps.eps = 6 sgn). A nonzero det C needs the same ordered
axes. Then C = [[G, G(r + e_j), 0], [G(r - e_j), G, 0], [0, 0, 4G + A_i]] and
G^2 - G(r + e_j)G(r - e_j) = -G A_j + (B_j^2 - A_j^2)/4. So
(1/2) E A_3^2 = (3V/4) sum_r sum_(i != j) [-G A_j + (B_j^2 - A_j^2)/4](4G + A_i). HOLDS.
(b) Ghost square. With M_1 s = d*[(b_e/2) x S_e s], -(1/2) E tr(G M_1)^2 =
-(1/2) sum_(e,f) (1/4)(S_e G d_f^t)(S_f G d_e^t) E tr(ad_(b_e) ad_(b_f)). Only parallel
edges have E b_e . b_f = 3G != 0; there S_e G d_f^t = -B_mu(r), S_f G d_e^t = +B_mu(r);
tr(ad_v ad_w) = -2 v.w. Result -(3V/4) sum_(r,mu) G B_mu^2. HOLDS. The linear terms
vanish (tr ad = 0; the Haar density is even), so j_w A_www gives nothing.
(c) Sum identity: G(r +- e_i) = G + (A_i +- B_i)/2; the sum of Delta(G^3) over the
torus is zero; the cubes of forward differences cancel in opposite pairs. So
sum_r G sum_i (A_i^2 + B_i^2) = -2 sum_r G^2 S_r. HOLDS.
(d) Expansion: sum_(i != j) X_j Y_i = sum_j X_j (12G + S - A_j) at d = 4, then (c),
gives -16 G^2 S - 4 G sum A_i^2 - G S^2 + (1/4) sum_i (S - A_i)(B_i^2 - A_i^2). HOLDS.
Multiplying by 3V/4: 12 V g_b^2 - 12 J_b; -3V sum G sum A^2; -3V g_b (1 - 2/V)/4;
3V k^2 + (3/16) sum (B^2 - A^2) - (3V/16) sum A (B^2 - A^2) (S-contact with
A_i(0) = -2k, B_i(0) = 0). HOLDS.
(e) Assembly with the pieces checked by row 2034 (plaquette quartic
9V(g_b^2 - 3 g_b h_b), Haar plus quadratic ghost (3V + 9) g_b/8, based ghost +3 J_b),
using h_b = g_b - k, 8Vk = V - 1: the g_b^2 coefficient is -18 + 12 = -6; the g_b
terms are 27(V - 1)/8 + (3V + 9)/8 - 3V/4 + 3/2 = 3V - 3/4; J terms -12 + 3 = -9.
This is (10) with the stated O(1). HOLDS.
(f) No V delta_b term: (11) and evenness give G_b(r) - G(r) = delta_b +
O((1 + |r|)^2 b^-4), A_i - A_i^inf = O(b^-4), B_i - B_i^inf = O((1 + |r|) b^-4); all
weighted sums converge in 4D. The V delta_b coefficient is -12g + 3 - 3I.
I = int sum lambda_i^2/lambda^2. Integrating sum_i d_i(sin p_i/lambda) (boundary
O(eps^2)), with sum cos p_i = 4 - lambda/2 and sin^2 p_i = lambda_i - lambda_i^2/4,
gives 4g - 1/2 = 2g - I/2, so I = 1 - 4g and the coefficient is 0. HOLDS.
(g) Winding part: w_2 = O(b^2) (periodic integral of second derivatives of
log lambda vanishes; degree -2 grid error), quartic part O(V log b); so
(u, v, w)/n^4 = O(1 + log n) and has no n^2 term. HOLDS at power-count level.

GUIDE (no proof weight; ym4d-weakchain-check/vacuum_guide.log): on the 3^4 and
4^4 tori, the brute-force Wick sum over the original plaquette triples equals
the regrouped formula (a) to 2e-13; the ghost square (b) from edge definitions
equals its formula to 4e-15; identity (c) to 1e-17; and 1 - 4g_b - I_b =
2.2e-3, 9.7e-4, 5.5e-4, 3.5e-4 at b = 16, 24, 32, 40 (about 0.55/b^2 -> 0).

Conclusion: b_* = c_bulk V - 9 J_b + O(1), so k_n has no n^2 term. This closes
the n^2 item that check 2034 left open (2034 L98-L103). Still open from check
1831: parts of the based-slice argument (2049 says so, L702-L703). The chain
(A) => (S) does not use this result (2049 L704-L705).

### 2.7 Other parts of row 2049

(7) density bound: structure redone (greedy selection >= b^4/7 links; Hoelder
plus AM-GM; P(R < r) <= C(1 + B)^(3/2) r^3 by the isometric image of the opposite
link). HOLDS at sketch level; row 2054 uses it for U. (8) Haar moment
cancellation and the trial-pole expansion: not load-bearing; not checked.

Verdict link 2: HOLDS. The n^2 cancellation HOLDS.

## Section 3. Link row 2054: (P) gives (A)

### 3.1 The implication (2054 L69-L188)

- (1): nu^ = mu^ R with R = P'' + 3d/(u + y)^3 (row 2049 identity). HOLDS.
- R_eps - R: forward second difference = E P''(y + v + w), v, w uniform on
  [0, eps]; |P'''| <= C_3 since F''' = -kappa_3 and |A - EA| <= 12 b^4; power
  coefficients of B_(N,k) sum to <= 3^N. Error <= eta. HOLDS.
- Ramp f: Lipschitz <= 1/m_*, m_* = tau delta e^(-tau(T+1)) (delta <= 1, E <= T).
  Bernstein error <= 1/(2 m_* sqrt N). p = sum_k (f(k/N) - f((k-1)/N)) B_(N,k),
  weights >= 0, total f(1) <= 1. HOLDS.
- Thinning: p(zx) = sum_i C(N,i) x^i (1-x)^(N-i) E f(Bin(i,z)/N); coefficients
  increase in i from 0 to <= 1. Averaging z = e^(-tau S) gives p_mu with power
  coefficients p_j mu^(j tau) and nonnegative tail weights of total <= 1. Then
  int p(e^(-tau v)) d nu = [p_mu] R and [p_mu] g^ = int p(e^(-tau v)) d omega. HOLDS.
- Sharp cut: |nu|_TV <= 18W^2 + int h, densities <= UV and U int g; costs
  <= D/(2 m_* sqrt N) + delta U D <= 2 eta. Result |nu([0,E])| <= (a/32) omega([0,E])
  + 4 eta <= (3a/64) omega([0,E]) since omega([0,E]) >= j_* and eta = a j_*/256.
  So (A) holds with room. HOLDS.
- j_* (2049 L468-L475) redone: all angles <= rho gives S <= 48 W rho^2 <= E_-/2;
  4W links; Z <= 1. HOLDS. U from 2049 (7) (Section 2.7).
- Endpoints, sides, c, M, r_K, T, E_- are exactly row 2049's. Match.

Scope note: (P) is finite at each cutoff only after E_- is fixed. Row 2049
defines E_- through non-explicit constants C_K, c_(K,u) of (2)/(4) (2049
L296-L301). No explicit E_- is given, and N grows without bound in K (the row
says so, L187-L188). So (P) is finite but not effective as written.

### 3.2 Beta 2.2 and the required tail (2054 L32-L56)

The chain needs (S) at every late K, that is at the couplings
{beta_K + y : y >= 0, K >= K_0}, for some K_0 that the prover chooses. (A) uses
{beta_K : K >= K_0}; (P) uses {beta_K + j tau + {0, eps, 2 eps}: 0 <= j <= N, K >= K_0}.
All lie in [min_(K >= K_0) beta_K, inf). If beta_K -> inf, then for every B_0 there
is K_0(B_0) with this set inside (B_0, inf). Under the hypotheses of
PurIo.coupling_limits_at_offset, beta_K/(K log L) -> 11/(3 pi^2) > 0, so
beta_K -> inf, and 2.2 is outside the tail for K_0 = K_0(2.2). No numerical
K_0 follows (the Lean limit has no rate). HOLDS. GUIDE 2051 also used L = 2,
pole at u = beta and sides (4, 2, 6, 3), outside the release family. So its
result at 2.2 neither supports nor refutes (A) on the tail.

### 3.3 Winding supports (2054 L291-L444)

- Moebius identity sum_D L_D = F_full. HOLDS.
- Forest factorisation: partial integrals over private links are invariant
  under vertex gauges acting on the common links (Haar invariance), and a forest
  can be gauged to one. Subsets keep the forest property. So L_D = 0 for D split
  across a forest. HOLDS.
- (5): p_B^(*m) = sum_j j r_j^m chi_j; sum j^2 r_j^2 = ||p_B||_2^2 <= ||p_B||_inf
  <= 1/z_B; |r_j'| <= 2, |r_j''| <= 8. The bound follows with the cited r_j decay
  (row 1145, checked by row 1146). HOLDS.
- (7) and (6): a temporal plaquette set depends only on its complete columns;
  for D not a union of complete columns L_D = 0 by pairing; for column unions
  L_D is the column Moebius coefficient. The multilinear coefficient norm is
  submultiplicative; ||H||, ||H'||, ||H''|| are bounded by the stated powers of
  (1 + eps_b); eps_b <= C b^2 (1 + B)^(3/2) e^(-c(b - 4)/(1 + B)) is
  superpolynomially small on B <= b^(1 - delta_0). HOLDS on the source interval (4).
  Scope: only sets whose plaquettes all share one coordinate direction.

### 3.4 Magnetic interpolation (2054 L557-L810)

- (11): mean 3b^4 by the centre flip; covariance r^(4l)/4 per matching plaquette;
  (1/4)(1 + r^4)/(1 - r^4) per plaquette. HOLDS (long-arc errors as stated).
- (12): Taylor in z with integral remainder, z = vB:
  F(B, B) = F(B, 0) - B E A_m + (B^2/2) Var A_m - (1/2) B^3 int (1 - v)^2 kappa_3 dv. HOLDS.
- (13), (14): the bracket contrast vanishes by sum c_b b^4 = 0; at the top cut (A)
  forces |I''(beta) - 6d/u^3| <= (a/8) G(inf) + o(1), G(inf) <= 1/(4u^2), so the
  allowance is 1/128 of 6d/u^3. HOLDS.
- (15): the added temporal factor e^(-(zeta - B) A_col) with A_col <= 2h stays
  within sigma of one on the bidisk by the stated choice of c_*; the cancellation
  of 3b^4 log z_B + (b^4/h) theta uses sum c_b b^4 = 0; the error
  12 (b^4/h) e^(-b/(16h)) gives C n^4 e^(-c' n/h). HOLDS given row 1145 Section 7 and
  its rooted-tree bound (CITED, checked by row 1146; the lifting step for lists
  with count < b/(16h) is accepted, not redone).
- (16): for v <= v_0 = min(1, c_*/(4hB)) the ray stays in a smaller bidisk;
  Cauchy in z (three) and zeta (two) gives C (1 + B)^3 h^5 n^4 e^(-c'n/h). HOLDS.
  Scope: v_0 is of order 1/B^2, so the controlled strip shrinks to zero as
  beta_K -> inf. The row says so (L792-L793). It controls no fixed fraction of
  the interpolation.

Verdict link 3: HOLDS. Scope notes: 3.1 (P not effective), 3.2, 3.4.

## Section 4. Composition and strength of the chain

### 4.1 Interfaces

| Interface | Output of earlier link | Input of later link | Match |
|---|---|---|---|
| 2054 -> 2049 | (A) on [E_-, T], allowance a/16, at beta_K, sides (Ln, n, LM, M), c = (1, -1, -w, w) | same (2049 L331-L337) | yes |
| 2049 -> 2035 | (S) with allowance a/8 at each t, every late K | (S) (2035 L103-L105), D_(n,M) = sum c_b | yes |
| 2035 -> 2032 | (6) with f_K = p(beta_K), a_t = c x_t log L, same beta_K, late K | (6) (2032 L582-L585) | yes |
| 2032 -> step | Phi_K(Ls) - Phi_K(s) <= -c x_s log L (3q^4/4 - 5/2) | checked by row 2034 | yes |

Cutoffs, couplings, boxes, M = 2L^(6K + r_K), u_t, d, a and T agree in all
three notes. Allowance budget: (P) gives (3a/64) <= a/16 for (A); (A) plus the two
proved ends give a/8 for (S); (S) gives |D(beta) + a| <= a/4 for (6). The chain
composes.

Carried hypotheses (not composition errors): x_t fixed in K with
0 < x_qs <= 2x_s (or the cross test); beta_K -> inf with limsup K/beta_K < inf
(true under the Lean first-passage hypotheses; needed only for the bare-boundary
side result and the beta 2.2 statement). No row relates u_t to the release
sequence (Section 1.5).

### 4.2 Reduction or restatement

Each link is a valid implication. None is a restatement. But each new
hypothesis is STRICTLY STRONGER than the one it implies, and all three test the
same unknown: the curvature discrepancy R(y) = sum_b c_b V_b(beta_K + y) + 3d/(u + y)^3.
- (S): weighted L^1 norm of R on y >= 0. Strictly stronger than (6) (2035 L678-L714).
- (A): cumulative domination of the inverse Laplace measure of R mu^ by mu*g, at
  one coupling. Strictly stronger than (S) (2049 L357-L391). It forces a pointwise
  bound at y = 0: |R(0)| <= (a/16) G(inf) + o(1), about 1/128 of 3d/u^3 (2054 (14)).
- (P): Bernstein-filtered grid values of R. Strictly stronger than (A)
  (2054 L812-L872).
What is new and proved: f_K = p(beta_K); the endpoint and bulk errors; both ends
of the energy interval; the bare-boundary bound; finitisation at each cutoff;
the winding-support class; the electric strip. What is not touched: the sign and
size of the interacting contrast at the calibrated coupling. The chain is a
finitisation of the hypothesis, not a reduction to an easier one.

## Verdict table

| # | Claim (lines) | Verdict |
|---|---|---|
| 1a | (S) => (6) with f_K = p(beta_K) (2035 L115-L180) | HOLDS |
| 1b | Bulk bound (1) and auxiliary replacement (2035 L122-L140) | HOLDS |
| 1c | Endpoint D_inf -> 0, B D' -> 0 (2035 L142-L161) | HOLDS (cited fixed-cube equivalent, rows 1143/1145) |
| 1d | Reference response (2), (3) (2035 L215-L269) | HOLDS WITH CORRECTION: the a_t/16 reference bound needs u_t >= u_*(d, h), an extra small-x_t condition; "o(d/u)" is a large-u statement, not late-K |
| 1e | Bare-boundary error (7), (8) (2035 L422-L502) | HOLDS given row 1149 (23); needs limsup K/beta_K < inf |
| 1f | Order of limits matches row 2032 (6) | HOLDS (both calibrated; iterated limits only for B -> inf at fixed K) |
| 1g | Cross test gives x_qs <= 2x_s (2035 L360-L370) | HOLDS |
| 2a | Laplace identity and envelope (2049 L91-L112) | HOLDS |
| 2b | High-energy bound (1) (2049 L114-L168) | HOLDS |
| 2c | Bottom: (2), (3), (4), E_- (2049 L170-L301) | HOLDS ((2) at sketch level) |
| 2d | (A) => (S) for every late cutoff (2049 L348-L355) | HOLDS |
| 2e | Inverse-log tower O(n^-2/log beta_K) (2049 L551-L694) | HOLDS for the explicit subtracted function; (9) matching at sketch level; no uniform bound on the remainder (row's own scope) |
| 2f | n^2 cancellation of row 1827 (2049 L696-L880) | HOLDS, redone by hand; closes check 2034's open item; based-slice details of 1831 still open |
| 3a | (P) => (A) (2054 L117-L188) | HOLDS |
| 3b | Beta 2.2 outside the required tail (2054 L34-L56) | HOLDS: tail = {beta_K + y: y >= 0, K >= K_0}, any K_0 with beta_K > 2.2 for all K >= K_0; exists since beta_K -> inf under the Lean hypotheses; no explicit K_0 |
| 3c | Populated middle interval (2), (3) (2054 L217-L289) | HOLDS |
| 3d | Winding supports (6), (7) (2054 L291-L444) | HOLDS on B <= b^(1 - delta_0), one-direction sets only |
| 3e | Magnetic interval (12)-(16) (2054 L557-L810) | HOLDS given row 1145 Section 7 (checked by 1146); strip width v_0 ~ 1/B^2 -> 0 |
| 3f | (P) is a finite test (2054 L71-L130, L187) | HOLDS WITH CORRECTION: finite only after E_- is fixed; E_- comes from non-explicit saddle constants |
| 4a | Composition (interfaces, cutoffs, couplings, boxes, budgets) | HOLDS |
| 4b | Genuine reduction | Each link is a valid implication and not a restatement, but each hypothesis is strictly stronger than its successor's; the unknown (signed contrast R) is unchanged |

Checker: Claude Opus 5.5 (laptop subagent), row 2057. Authors of rows 2035,
2049, 2054: gpt-6.2-astra. Different provider. One targeted check by hand, not an
audit. Not redone: row 1149 (23); rows 1143/1145 fixed-cube equivalents; row 1145
Section 7 polymer bound and the list-lifting step; the O(v^(1/4)) remainder in
2049 (2); the (9) matching normalisation; 2035 (9)-(10) and 2049 (8) (not
load-bearing). Lean files were replayed by the lead, not here.

RESULT: The chain (P) => (A) => (S) => (6) => negative cubic step HOLDS as a conditional chain, with no FAILS and no GAP: each load-bearing implication was redone by hand, and the interfaces (cutoffs, beta_K, boxes, M, u_t, allowances a/16 -> a/8 -> a/4) match. Row 2049's position-space n^2 cancellation HOLDS (redone by hand; GUIDE script agrees), closing the item check 2034 left open. Corrections: row 2035's fixed-cube reference meets the pole only for u_t >= u_*(d, h); (P) is finite only after the non-explicit E_- is fixed. Beta 2.2 lies outside the required tail {beta_K + y : K >= K_0} because beta_K -> inf under the Lean hypotheses (no explicit K_0). Composition caveat: every link carries fixed u_t = 4/x_t and x_qs <= 2x_s as hypotheses; no row ties u_t to the release sequence. Strength: each new input is strictly stronger than the one it implies; the chain finitises, but does not reduce, the open signed susceptibility contrast.
