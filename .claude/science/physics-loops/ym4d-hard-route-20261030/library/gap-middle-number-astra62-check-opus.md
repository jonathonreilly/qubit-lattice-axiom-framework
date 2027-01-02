# Check of row 1921, `library/gap-middle-number-astra62.md`

Checker: Claude Opus 5.5 (this file). Subject: row 1921 by gpt-6.2-astra.
Lane HEAD at start: `adeed3739` (tracks `origin/claude/ym4d-hard-route`).
Context: row 1915 `library/gap-middle-fable.md` (Theorem TWIN), row 1917
`library/gap-middle-fable-check-astra62.md` (HOLDS WITH CORRECTION).

## Plan

1. Read row 1921 in full, and the parts of rows 1915 and 1917 it relies on.
2. Item (1): define the source-direction jump; trace (16) to ORD-S
   (`library/gap-sk-dual-neon.md` 265-284) and ISO-SD (`lean/isosd/IsoSD.lean`,
   `limit4D2`); recompute 6(8123/9999 - (3+e^-4)/16) exactly.
3. Item (2): check §6, (13), the low-side trace bound (14) and the tangent step.
4. Item (3): check §5 (interpolation, Gram matrix, fixed point s_q, positivity).
5. Item (4): check §3, (5), (7), and the secant arithmetic for (6).
6. Say what (1)-(2) imply and do not imply.
7. Look for code `middle-number-astra62/`; run it from a scratch copy if it exists.
   Exact checks of my own go in `middle-number-check-opus/`.
8. Verdict line.

## Findings (written as I go)

### Step 1. Sources read (done)

- Row 1921 read in full (443 lines). Row 1915 read in full. Row 1917 read in full.
- ORD-S: `library/gap-sk-dual-neon.md` 266-296 (Theorem 4). ISO-SD: same file
  308-375 (§7.1-7.2). Lean: `lean/isosd/IsoSD.lean` 1-82 (definitions) and
  676-680 (`limit4D2`). Check 1811: `library/gap-sk-dual-neon-check-opus.md`
  Steps 6-7 and RESULT (ORD-S HOLDS AFTER CORRECTION, ISO-SD HOLDS).
- Code: the brief asked for code under `middle-number-astra62/`. That folder
  does not exist at `adeed3739`, on disk or in `git ls-tree`. Row 1921 line 441
  says "No new computation is used as a proof step". So there is no author code
  to run. My own exact checks are in `middle-number-check-opus/`.

### Step 2. Exact checks (done)

`middle-number-check-opus/exact_checks.py`, output `exact_checks.out` beside it.
I ran it from a scratch copy with `python3 -I`, nice 15, one thread, peak RSS
about 16 MB, 0.6 s. It makes 38 exact comparisons (Fractions and integers; e and
pi only through rational enclosures; logs through integer powers of e). All 38
pass. The float section is a guide only. It compares (2) and (7) with numerical
Haar integrals at q = 10^3 and 10^5; the bounds hold there.

What the script tests. It tests every rational inequality that items (1), (2)
and (4) use: (16), the window constants of (6), the constants of §4, and all
numbers in §6 (high side, low side, (14)). These are load-bearing steps, but they
are only the arithmetic. The analysis steps are checked by hand below. The
script does not test §5 (item 3), which has no numerical content.

### Step 3. Item (1): Wilson jump at beta = 2 below 15/4 -- HOLDS

**Definition (row 1921 lines 25, 288-293).** P(w) is the limit of
L^-4 log of the integral of prod_p w(x_p) dU, with x_p = (1/2) tr U_p, probability
Haar measure, six plaquettes per site. §2 (line 60) proves the limit exists for
weights with 0 < a <= w <= b. I checked that argument: dropping one face factor
changes log Z by at most ||log w||_inf; the cut faces number O(L^4/n + n L^3);
torus and free cube differ by at most 12 L^3 wrapping faces. The source
direction is the one-parameter family h -> P(w e^(h x)). It is convex in h.
Delta_x(w) is its right derivative minus its left derivative at h = 0, per site.
For Wilson, u_2 e^(h x) = u_(2+h). So Delta_x(u_2) = P'_+(2) - P'_-(2) in the
coupling. It is six times the jump of the mean plaquette between the two sides.
The bound 15/4 per site is 5/8 per plaquette.

**Proof as written (lines 307).** I checked each step.

1. Left slope. At a differentiability point beta of P, the torus derivatives
   6 mu_L(beta) converge to P'(beta) (convexity). ORD-S (Theorem 4 of row 1787,
   `library/gap-sk-dual-neon.md` 266-296, isotropic case b = beta) gives
   mu_L(beta) >= (2 beta - 1 + e^(-2 beta))/(8 beta) on every even torus. The
   bound is continuous in beta. Let beta rise to 2: P'_-(2) >= 6 (3 + e^-4)/16.
2. Right slope. Take differentiability points beta_n down to 2 and even cubes
   N_n -> infinity with 6 mu_(N_n)(beta_n) close to P'(beta_n). The twelve ISO-SD
   moments lie in [-1, 1]; take a convergent subsequence. The two loop
   equations are linear in the moments with coefficients linear in beta
   (`sd1`, `sd2`, IsoSD.lean 40-44), so they pass to beta = 2. Seven blocks hold
   on every even cube (§7.1 of row 1787). The eighth, `mono_R`, holds with
   t = 2^-k once N >= 2^k + 2; for fixed k this holds eventually, so the limit
   satisfies it for every k, then for t = 0 by closedness. So the limit vector
   satisfies `Feasible 4 2 0 x` exactly as defined in IsoSD.lean 70-75.
   `limit4D2` (lines 676-680) is an implication from that predicate to
   x 1 <= 8123/9999. Hence P'_+(2) <= 6 * 8123/9999.
3. Arithmetic (exact). 6 (8123/9999 - (3 + e^-4)/16) <= 6 * 8123/9999 - 9/8, and
   15/4 minus this is 19/26664 > 0. The margin is small but exact. The e^-4 term
   only helps.

Inputs. ORD-S: CITED, checked in row 1811 Step 6 (HOLDS AFTER CORRECTION; the
correction is an attribution of the anisotropic chessboard, not needed in the
isotropic case used here). ISO-SD constraints: CITED, hand derivation, checked
in row 1811 Step 7 (HOLDS). The certificate: Lean kernel, row 1815. I did not
re-derive the eight blocks; I read the Lean statement and checked that the
limit argument meets its hypotheses. The new step of row 1921 here is the
limit from beta_n > 2. It is correct and it is needed: ISO-SD as stated is at
beta = 2 exactly, and a one-sided slope is a limit from beta != 2.

**Observation (no correction).** The separation 15/4 < 81/16 does not need
ISO-SD. Since x <= 1, P'_+(2) <= 6. With ORD-S alone,
Delta_x(u_2) <= 6 - 6 (3 + e^-4)/16 < 39/8 < 81/16 (exact). So the Wilson-TWIN
separation in the x direction rests only on the lower bound 0.1886 for the
Wilson mean plaquette below beta = 2, against the TWIN low-phase bound
|mu_-(x_p)| <= 1/32. ISO-SD only improves 39/8 to 15/4.

### Step 4. Item (2): TWIN jump at J_t at least 81/16 in the x direction -- HOLDS

Statement checked: for every integer q >= 10^280 and the J_t of row 1915,
h -> P(e^(J_t phi_q + h x)) has Delta_x >= 81/16 per site (27/32 per plaquette).
Proof in §6, lines 226-264. Each step:

1. Inputs from rows 1915/1917: BAD holds for every J >= 0 and even L >= 4096
   with delta < 10^-7 (row 1917 item 5); PAIR with u = 6400 delta; the
   deterministic bounds rho_T/8 <= E <= eta + rho_T + rho_B; concentration of
   E at f'(t)/6 at differentiability points; f' < 3/16 below J_t and f' > 3/8
   above J_t. All used at the stated scope. pi_0 = 1/350 bounds
   4u + 32u^2 + 8 L u^(L/2) (exact, Step 2).
2. High side (lines 236-242). On {E >= 3/50, rho_B <= 1/200}, rho_T > 1/20, so
   rho_N <= 20 rho_T rho_N. Hence limsup E(1 - rho_T) <= 20 pi_0 + 201 delta_0
   < 3/50. Faces with label T are at least a fraction rho_T (each face in four
   cells, row 1915 (a)). Hence the mean of x_p >= 1 - 4/q - 2 E(1 - rho_T) > 7/8.
   Exact numbers pass.
3. Low side (lines 244-260). On {E <= 1/30, rho_B <= 1/100}, rho_N > 7/10, so
   limsup E(1 - rho_N) <= (10/7) pi_0 + 101 delta_0 < 1/240. A face is N if one
   chosen incident cell is GN; by translation invariance each of the six faces
   at a link fails N with probability at most E(1 - rho_N). Given the exterior,
   the link density is proportional to exp(t sum_i phi_i(U)); restricted to D
   (all six faces N) it is g. Each face holonomy A U B is Haar under Haar U, so
   nu(D^c) <= 6 v(17/q) <= 258 q^(-3/2), and the Haar mean of x_i is zero. The
   bound (14) is correct: e^v - 1 <= v e^v, phi_i <= 1/4000 on D, (2) for the
   Haar mean of phi_i, t <= 2 log q (from (6)), log q <= sqrt q, 12/4000 < 1/2.
   (The note drops a factor 1/sqrt(pi) < 1 in the second term; that only
   weakens the bound.) Then the conditional mean is at most
   eps/(1 - eps) = 1/999 in modulus, uniformly in the exterior. Total:
   |mu_-(x_p)| <= 6/240 + 1/999 < 1/32. Exact numbers pass.
4. Limits. For each fixed differentiability point t_k the finite-box bounds
   hold for L large; a diagonal choice L_k gives limit states mu_-, mu_+.
   The bounds pass to the limit because x_p is a continuous cylinder function.
   The DLR property at J_t is not needed for the jump; it is shown in row 1917
   and here (line 262) by the same continuity argument.
5. Subgradient (line 264). The finite-volume pressure is jointly convex in
   (t, h); its gradient at (t, 0) is (6<E>, 6<xbar>). The tangent inequality to
   (J_t, h), with |6 (J_t - t) <E>| <= 6 |J_t - t| -> 0 and
   |P_L(t, 0) - P_L(J_t, 0)| <= 6 |t - J_t|, gives
   P(J_t, h) >= P(J_t, 0) + 6 h mu_pm(x_p) for all h. So 6 mu_pm(x_p) are both
   subgradients at h = 0, and Delta_x >= 6 (7/8 - 1/32) = 81/16 (exact).

No gap found. The jump is a statement about the original TWIN weight only. It
uses the specific constants delta < 10^-7 and pi_0 < 1/350 of the unmodified
model.

### Step 5. Item (3): coexisting weights with exact finite Wilson data -- HOLDS

Statement checked (§5, lines 190-222): fix beta > 0, M, finitely many real
central probes f_i in L^2(nu), finitely many points xi_i in [-1, 1) with orders
r_i. For all large q (threshold depends on these data) there is a positive,
real-analytic, strictly increasing W_q = B e^(s_q phi_q) with strictly positive
characters, site and link RP, the same spin 0..M/2 coefficients, the same
probe integrals and the same derivatives at the xi_i as u_beta, and with two
translation-invariant Gibbs states.

The construction has two parts. I checked both.

A. **Bounded background keeps a located transition (§4).** For
   a <= B <= b (B continuous, central), delta_B <= (b/a)^6 delta_pure. This
   compares the fully copied event before the root, so the factor is
   (b/a)^(6 L^4) and its root is fixed. Correct. delta_pure <= C q^(-135/1024)
   follows from row 1917 item 5 (each of fewer than 2^25 terms is
   43^alpha 320000^gamma q^((3/2)(gamma - alpha)) with gamma - alpha <= -45/512).
   Site RP and the chessboard hold for any bounded nonnegative central weight
   (row 1917, chessboard section). So PAIR and the forbidden window carry
   over, with errors that vanish uniformly in t, B, L as q grows. Concentration
   holds with B fixed. Location: F_q + 6 log a <= F_B <= F_q + 6 log b, and with
   K = 128 (1 + log(b/a)) the two secants give slopes below 3/16 at Q - K and
   above 3/8 at Q + K (exact, Step 2; the worst case is log(b/a) = 0). The set
   where 9/32 is a subgradient is one point T(B): an interval would make F_B
   affine with slope 9/32 there, which the window forbids. The Lipschitz bound
   (12) follows from the sharp-minimum inequality with d* = 3/32 and
   |F_B - F_D| <= 6 ||log B - log D||_inf. I checked the three lines.
B. **Exact matching (§5).** B_s = u_beta + h_s + H^2 sum_j c_j(s) p_j.
   - Derivative data: h_s interpolates u_beta (e^(-s phi_q) - 1) to order r_i
     at each xi_i, and the H^2 term vanishes there to order 2(r_i + 1). So
     B_s e^(s phi_q) and u_beta agree through order r_i. The Hermite
     interpolation map is a bijection (kernel = multiples of H, equal finite
     dimension). The data tend to zero uniformly for s in I_q, since on
     x <= 1 - d all derivatives of y^q are at most q^k (1 - d/2)^(q-k) and
     s = O(log q).
   - Integral data: G(0) invertible. If no choice of p_j worked, a nonzero
     l = sum a_i l_i would satisfy int l H^2 p dnu = 0 for all polynomials p;
     by Weierstrass the measure l H^2 dnu vanishes; H != 0 a.e.; so l = 0, a
     contradiction. G(s) -> G(0) and v(s) -> 0 uniformly on I_q: the split
     |l| <= A / |l| > A with H_q(s) -> 0 (from (7), since
     e^(Q+K) (q (Q-K))^(-3/2) -> 0) and ||e^(s phi_q) - 1||_2 bounded (from (9)
     at p = 2). Discarding dependent probes is harmless, because
     f -> int f W dnu is linear and continuous on L^2 for bounded W.
     Restricting to central probes is no loss for a central weight.
   - Positivity: B_s - u_beta is a polynomial of bounded degree with all
     coefficients -> 0, so for large q: a <= B_s <= b, B_s' > 0, and the finitely
     many changed character coefficients stay near the fixed positive Wilson
     ones. Higher coefficients are Wilson's. Multiplying by e^(s phi_q)
     (nonnegative coefficients, positive trivial coefficient) keeps every
     coefficient strictly positive. Absolute convergence gives the
     positive-definite link kernel.
   - Fixed point: s -> T(B_s) - s is continuous at fixed q (c(s) and h_s are
     continuous in s; then (12)), >= 0 at Q - K and <= 0 at Q + K by (10). A zero
     s_q exists. At t = s_q with B fixed, F_B has left slope <= 3/16 and right
     slope >= 3/8. Limits from both sides at fixed B give two translation-
     invariant Gibbs states with phi_q means at least 1/32 apart.
   - L^p claims: from (9), a <= B <= b, and the reverse triangle inequality;
     the log claim from the integral form of (2) at exponent pq.

The seed failure for W_q (line 220) uses REG and the transfer kernel for
B e^(t phi_q). I checked that the kernel properties used by row 1917 (strictly
positive, positive operator, continuous in t) hold for this weight. REG and
Theorem S stay CITED at the scope that row 1917 checked.

Scope note. The match is to a finite list chosen before q. The threshold in q
depends on the list. The identity curvature (log W_q)'(1) = (log B)'(1) + q s_q/2
is not matched; the note says this itself (lines 431-437).

### Step 6. Item (4): J_t within a constant of (3/4) log(q log q) -- HOLDS

Statement: Q - 5 <= J_t <= Q + 16, Q = (3/4) log(q log q), all q >= 10^280.

- (3) and (4): checked (Step 3 definition, plus the directional Hoelder). In
  T_i the far transverse link (x + e_i, j) of the face at x is used by no face
  of T_i with base coordinate <= x_i other than itself; reverse integration
  makes the T_i holonomies independent Haar. Each face is in two lists;
  Hoelder with four factors of exponent four gives prod_p ||h_p||_2.
  With about 6 L^4 faces this gives P(w) <= 3 log int w^2 dnu.
- (5): with r = 1/(40 sqrt(qs)) <= 1/40, 1 - y <= 4 r^2, Bernoulli gives
  s phi_q >= s - 1/400; b(r) >= r^3/5; 3 log b(r) >= -(9/2) log(qs) - 3 log(5 * 40^3).
  Correct.
- (2) and (7): the y density is (8/pi) sqrt(y(1 - y)); the Gamma integral
  gives 4/(sqrt(pi) q^(3/2)). The Poisson identity
  E[1/((N+1)(N+2)(N+3))] = (1 - e^-s (1 + s + s^2/2))/s^3, the bound
  (k+1)(k+2)(k+3) <= 24 k^3 for k >= 1, and Cauchy-Schwarz give the constant
  4 sqrt(24/pi) < 20. The cap {1 - y <= 1/(2qs)} has mass >= (4/(3 pi)) (qs)^(-3/2)
  (using sqrt(1 - z) >= 1/sqrt 2). Correct. Float guide agrees.
- (6): H_q(2Q) <= 20 (log q/(2Q))^(3/2) <= 20, so F_q(Q) <= 3 log 21 < 12.
  F_q(Q - 4) <= 3 H_q(2Q - 8) <= 60 e^-8 (log q/(2Q - 8))^(3/2) <= 60 e^-8 < 3/16.
  Since F_q >= 0, F'_+(Q - 5) <= F_q(Q - 4) < 3/16, so J_t >= Q - 5.
  F_q(Q + 16) >= 96 - C_0 - (9/2) log 2 > 32 (exact: the bound is < 43.07), so
  F'_-(Q + 16) >= (32 - 12)/16 > 3/8, so J_t <= Q + 16. All side conditions
  (2(Q - 4) >= log q, Q + 16 <= 2 log q) pass exactly. Here F_q is the full
  limit pressure; row 1917 identified it with TWIN's dyadic limit.

### Step 7. What (1) and (2) imply, and what they do not

**They imply (PROVED, given the CITED ORD-S and ISO-SD).** Wilson at beta = 2
has no kink of size 15/4 or more per site in the coupling direction. That is,
the mean plaquette cannot jump by 5/8 or more at beta = 2. In particular Wilson at
beta = 2 has no transition with the x-latent heat of an original TWIN at its
J_t (at least 81/16 per site, 27/32 per plaquette).

**They do not imply** that Wilson at beta = 2 has no first-order transition.

1. Any jump in (0, 15/4) stays allowed. The row says so (lines 9, 305). A bound
   on the size of a jump is not a proof that it is zero. Only Delta_x(u_2) = 0
   would give differentiability in this direction, and nothing here gives it.
2. The excluded size is a TWIN size, not a TWIN mechanism. The row's own §5-§6
   gives TWIN-like weights W_q. They are one-well, have positive characters,
   match any finite Wilson data list at beta = 2, and coexist. Their x-jump
   is bounded below only by 6 (a/b)^6/8 per site, with a = e^-2/2 and
   b = e^2 + 1. That is about 2 x 10^-13 per site (float guide). The bound 15/4
   does not exclude it. So (1)-(2) exclude transitions of TWIN's size only.
   They do not exclude a TWIN-like first-order transition.
3. The separating number is in effect the low-side mean plaquette. ORD-S alone
   gives Delta_x(u_2) < 39/8 < 81/16 (Step 3). The original TWIN low phase has
   |mu_-(x_p)| <= 1/32. Wilson's mean plaquette below beta = 2 is at least
   0.1886. That is the whole separation. It does not read the large-field rate
   of row 1915 §4.2 in a way that controls coexistence.
4. The bounds concern one direction and one coupling. Coexistence with no
   latent heat in x (for example, two states with equal plaquette mean) is
   not addressed. No other beta is addressed.

So the answer to the question is: the jump bound below 81/16 excludes only
transitions of the original TWIN's size. It does not exclude a TWIN-like
first-order transition for Wilson at beta = 2.

### Step 8. Other sections (read, not checked line by line)

§1 (1)-(2), §7 (17), §8 (18), §9 (19)-(22) and "What this settles" are outside
the four items. I read them. I spot-checked the constants of (21) by hand
(K_+ and K_- at most e^197; tilted error under 12 e^-12; Wilson backward secant
at least 15/14 on [7/4, 2] from ORD-S). They are consistent. (21) is again a
size bound (jump < 5). The "What this settles" claim follows from item (3) at
the class stated there; I did not check its continuity-margin variant beyond
the L^p convergence of item (3). Labels in those sections were not audited.

### Summary

| Item | Claim (row 1921 RESULT) | Disposition | Note |
|---|---|---|---|
| 1 | Delta_x(u_2) < 15/4 per site | HOLDS | PROVED given CITED ORD-S (row 1787 Thm 4, check 1811) and ISO-SD (row 1787 §7, check 1811, Lean `limit4D2` row 1815). The limit from beta_n > 2 to `Feasible 4 2 0` is correct. Exact margin 19/26664. ISO-SD is not needed to beat 81/16. |
| 2 | Delta_x(e^(J_t phi_q)) >= 81/16 | HOLDS | PROVED from rows 1915/1917 inputs; all constants exact; subgradient step correct. |
| 3 | Coexisting W_q match finite Wilson data exactly | HOLDS | PROVED; §4 background stability and §5 interpolation, Gram and fixed-point steps checked. Seed failure uses CITED REG/Theorem S. Threshold in q depends on the list. |
| 4 | Q - 5 <= J_t <= Q + 16 | HOLDS | PROVED; (3), (4), (5), (7) and the secants checked; constants exact. |

Code: no author code exists (`middle-number-astra62/` absent; the row states
no computation is a proof step). My script `middle-number-check-opus/exact_checks.py`
tests the load-bearing arithmetic of items 1, 2 and 4 exactly; it does not test
the analysis, which I checked by hand. Not done: re-derivation of the ISO-SD
blocks and of ORD-S (cited, checked in row 1811); Lean was not rerun; no Lean
for any new step of row 1921. Checker: Claude Opus 5.5, cross-provider for this
gpt-6.2-astra row. Not committed, not pushed.

VERDICT: HOLDS - all four PROVED claims check (the Wilson bound by a correct limit into the cited ISO-SD feasibility set, the TWIN 81/16 jump, the exact finite-data matching with coexistence, and the (3/4) log(q log q) window), but the 15/4 versus 81/16 comparison excludes only transitions of the original TWIN's size, not a TWIN-like first-order transition for Wilson at beta = 2.
