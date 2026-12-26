# Row 2311: check of row 2298 (library/cmtek-crossover-openai.md)

Checker: Claude Opus 5.5 (laptop subagent). Date 2026-12-06.
Status: complete.

## 0. Skew-torus test, specified before reading the author's computations

Purpose: a small exact test of how a spatial translation s and a temporal
centre twist z enter a lattice path integral built from the transfer matrix,
so that the author's implementation (if any) can be run against it.

Set-up (written before opening row 2298's files).

- Group G: the quaternion group Q8 = {+-1, +-i, +-j, +-k} in SU(2), counting
  measure /|G| per link (a Haar probability on G). Centre {+1,-1}.
  Plaquette weight w(U) = exp[-beta (1 - Re tr U / 2)]; Re tr U/2 is
  1, -1, 0 on +1, -1, the other six. The identities tested below
  (gauge invariance, beta = 0 normalization, trace = path integral) use only
  the group structure, so the finite group is a fair stand-in for SU(2).
- Lattice: three dimensions, spatial (Z/2) x (Z/1) (direction 1 of length 2,
  direction 2 of length 1), time length T in {1, 2}. Spatial links
  U_1(0), U_1(1), U_2(0), U_2(1): 8^4 = 4096 spatial configurations.
- Operators on functions psi(U) of a spatial configuration:
  (tau_s psi)(U) = psi(U^{(s)}), U^{(s)}_i(x) = U_i(x + s);
  (Omega_z psi)(U) = psi(U^{z}), U^{z}_1(x) = z U_1(x) if x_1 = 0, else
  U_1(x); other links unchanged.
- Trace: for A psi = psi o phi, Tr(A K) = sum_U K(phi(U), U) / |G|^{#links}
  (Haar). Hence in Tr(Omega_z tau_s T^T) the slice-0 links equal
  phi(slice-T links): U^{(0)}_i(x) = z^{[i=1, x_1=0]} U^{(T)}_i(x+s).
  So the site (y, T) is the site (y - s, 0): a temporal link leaving
  (x, T-1) ARRIVES at (x - s, 0). Every plaquette touching the seam uses
  the slice-T link U^{(T)}_i(x) = z^{[i=1, x_1 - s_1 = 0]} U^{(0)}_i(x - s),
  i.e. the link at the translated arrival site, with the centre sign read
  at that arrival site.
- Example where the departure site changes the word: s = (1, 0), T = 1.
  The temporal plaquette at x = 0 in plane (1, 3) is
  U_1(0,0) U_3(1,0) [U_1(0,1)]^{-1} U_3(0,0)^{-1} with
  U_1(0,1) = z U_1(1,0) (arrival: x - s = 1, sign since...) -- the exact
  sign placement is derived in the script and printed. Using the departure
  site instead puts U_1(0,0) in place of U_1(1,0): a different group word.
- Checks: (a) beta = 0 gives Z = 1 for every (s, z) (Haar normalization);
  (b) s = 0, z = +1 gives the ordinary periodic torus, equal to Tr(T^T);
  (c) the direct path integral with arrival-site links equals
  Tr(Omega_z tau_s T^T) for T = 1 and T = 2, every s and z, exactly
  (rational arithmetic in exp(-beta) is not needed: compare as polynomials
  in q = exp(-beta), which is exact because all weights are q^0, q^1, q^2);
  (d) the departure-site variant, and a variant with ONE seam plaquette
  carried at the departure site, must fail (c) for s = (1,0).
- Weights are monomials q^m, q = e^{-beta}, m in {0, 1, 2} per plaquette,
  so Z is an integer polynomial in q divided by |G|^{#links}: exact.

### 0.1 Result of the skew-torus test

CHECKED by me, exact integer computation (GUIDE for implementations, not a
proof step). Script `cmtel-check-crossover/skew_torus.py`, log
`cmtel-check-crossover/skew_torus.log` (both under this scratchpad).
Z times 8^{#links} is an integer polynomial in q = e^{-beta}; lists are its
coefficients of q^0, q^1, ...

- The derived seam rule: in Tr(Omega_z tau_s T^T) the slice-0 links equal
  phi(slice-T links), phi(U)_i(x) = z^{[i=1, x_1=0]} U_i(x+s). So a temporal
  link leaving (x, T-1) arrives at (x - s, 0), and every seam plaquette uses
  the link at that translated arrival site, with the centre sign read at the
  arrival site. In the example (s = (1,0), T = 1) the (1,3) face at x_1 = 0
  is the word U_1(0) U_3(1) U_1(1)^{-1} U_3(0)^{-1} (link list (0,5,3,2) in
  the script). With the departure site it is U_1(0) U_3(1) U_1(0)^{-1}
  U_3(0)^{-1} (list (0,5,0,2)): a different group word.
- (a) beta = 0 (q = 1): the coefficient sum equals 8^{#links} in all 8 cases
  (262144 for T = 1, 68719476736 for T = 2), so Z = 1. This checks the Haar
  normalization only. The SU(2) Wilson action cannot see plaquette
  orientation (Re tr U = Re tr U^{-1}), and the sign of the shift cannot be
  seen by any trace (Tr(tau_{-xi} T^t) is the complex conjugate of
  Tr(tau_xi T^t), and both are real). Only the link identity and the sign
  placement can be wrong, and the test checks these.
- (b) s = 0, z = +1 equals Tr(T^T) (T = 1 and T = 2).
- (c) The trace Tr(Omega_z tau_s T^T), computed from an explicit transfer
  kernel, equals the path integral on the cell complex Z^3/Lambda,
  Lambda = <(2,0,0), (0,1,0), (s,0,T)>, with the sign on the single (1,3)
  face at (x_1, t) = (0, 0). This holds as exact polynomials for all
  T in {1,2}, s in {0,1}, z in {+1,-1} (8 of 8 equal). The sign sits on a
  different face in the two computations, so this also checks that only the
  cohomology class of the twist matters.
- Translation matters: the s = 1 polynomial differs from the s = 0 polynomial
  in all four (T, z) cases.
- (d) All seam links carried at the departure site: the result equals the
  untranslated torus and differs from the arrival result (both z). ONE seam
  link carried at the departure site: the result has odd powers of q, does
  not depend on z, and differs from the arrival result. So a single
  inconsistent carry defeats an implementation, as the brief requires.

Comparison with the author's implementation (read after the test was fixed):
`twist_guide.py`, function `shear_seams`, puts the sign on the top (0,j) face
when (x_j + xi_j) mod n = n-1, i.e. when the ARRIVING spatial link is in the
flipped plane x_j = n-1. With xi = -s this is my derived rule. Its 0
mismatches and the 3,888 departure mismatches (`twist_guide.log`) are
consistent with my test. Note what the author's GUIDE checks: that the
reference words G_e(h°) give face products equal to the arrival rule. It
does not derive the rule from the transfer trace; my test (c) does that on
Q8 in three dimensions. The rule is dimension-independent.

## 1. Claim 1: the trial flow (row 2298 §1, (1), (3), (13))

### 1.1 Leading losses in (1): re-derived by Haar moments

PROVED (by hand, by me; a different derivation from the author's
Gamma-function and periodized-image argument). Write a central density near
the identity as

  log f = const + log(theta/sin theta) - B theta^2/2 + a theta^2
          + b B theta^4 + O(B theta^6) + O(theta^4).                (S)

Use x in R^3, |x| = theta, Haar = (sin theta/theta)^2 d^3x, so f Haar is
(1 - theta^2/6) exp(-B' theta^2/2)(1 + b B theta^4) d^3x, B' = B - 2a, up to
relative O(B^{-2}). Gaussian moments <theta^2> = 3/B', <theta^4> = 15/B'^2,
<theta^6> = 105/B'^3 give

  E theta^2 = (3/B')(1 - 1/(3B) + 20 b/B),
  1 - c = E[theta^2/2 - theta^4/24] = 3/(2B') - (9/8)/B^2 + 30 b/B^2,
  log c = -3/(2B') - 30 b/B^2,   B(f) = B - 2a - 20 b + O(1/B).

(The (9/8) terms cancel exactly in log c.) Powering by m maps
(B, a, b) to (mB, m a + (m-1)/6, b): the curvature (theta/sin theta)^{m-1}
adds (m-1)theta^2/6, and the quartic coefficient keeps its relative size.
Convolution of m copies divides the inverse width by m. Hence

  loss = B_in - B_out = (1 - 1/m)(1/3 - 20 b) + O_{m,b}(1/B).       (L)

- Heat kernel: b = 0 (its shape is exactly log(theta/sin theta) -
  B theta^2/2 near 0, image terms exponentially small): loss = d_m. AGREES
  with (1).
- Wilson: y cos theta = y - y theta^2/2 + y theta^4/24, so with B = y,
  a = -1/6, b = 1/24: B(W_y) = y + 1/3 - 5/6 = y - 1/2, AGREES with the
  author's B(W_y) = y - 1/2 + O(1/y); and loss = (1-1/m)(1/3 - 5/6) =
  -(1/2)(1 - 1/m). AGREES with (1).
- The u-moment check: 1 - c = 3/(2y) - 3/(8y^2) for Wilson, from (S) with
  B' = y + 1/3 and b = 1/24: 3/(2y) - 1/(2y^2) - 9/(8y^2) + 30/(24 y^2)
  + ... = 3/(2y) - 3/(8y^2). AGREES with the author's display.

Remainder. For the two families of the definition, b is fixed (0 or 1/24), so
the O(1/B) in (L) is O_m(1/B), as in (1). CHECKED: the author's remainder
argument for the heat kernel (relative error 1+O(theta^4), E theta^p =
O(B^{-p/2}), derivative of B(c) of order B^2) is correct as written.

GUIDE (floating point, `cmtel-check-crossover/shape_loss.py`): for
f = exp(y cos t + w cos 2t), m = 4, the computed one-step loss is
-0.374705 (y = 400, w = 0; (L) gives -0.375), 1.458, 1.479, 1.489
(B = 200, 400, 800 with b = -1/12; (L) gives 1.5) and -1.001 (b = +1/12;
(L) gives -1.0). The error decays like 1/B.

### 1.2 Summation along k steps and the margin

PROVED (checked by me, line by line): kappa and the induction.
- d_{b^2}/log b = (1 - e^{-2s})/(3s), s = log b, decreases in s, so its
  maximum over b >= 2 is at b = 2: (3/4)/(3 log 2) = 1/(4 log 2) = kappa
  = 0.3606738. g_1 = 11/(3 pi^2) = 0.3715119. Margin g_1 - kappa = 0.0108
  (kappa/g_1 = 0.971).
- kappa < g_1 iff 3 pi^2 < 44 log 2. With pi < 22/7 and log 2 > 56/81
  (2 artanh(1/3) > 2(1/3 + 1/81)) it suffices that 3*22^2*81 < 44*56*7^2,
  i.e. 117612 < 120736. Lean (my own file, see §7): kernel-checked.
- Induction: with Delta = g_1 log L - d_{L^2} > 0, pick B* such that both
  one-step losses are at most d_{L^2} + Delta/3 for B >= B*. Since
  B_0 = beta_k - 1/2 + O(1/beta_k) and beta_k/(k log L) -> g_1, eventually
  B_0 >= k(g_1 log L - Delta/3). Then B_j >= k Delta/3 >= B* for all j <= k.
  The O(1/B_j) remainders are absorbed into Delta/3, so no separate summation
  is needed; if summed they total O_L(k/(k Delta)) = O_L(1). CORRECT.
- Wilson steps have negative leading loss, so the worst case is the
  heat-kernel reset at every step. CORRECT.

### 1.3 Terminal defects (13) and the neutral statement

CHECKED by me (ARGUED level; relies on (11) and (12)). At terminal width
B_k >= k Delta/3 -> infinity on a fixed coarse torus r^4 and (2r)^4, the
Wilson estimate (11) (from row 1143 (5), uniform O(V)) gives
Phi_2 = 15 A_{B_k} + O(r^4) -> +infinity. For the heat-kernel terminal
weight, (12) sandwiches each face between Wilson faces at cB and CB; the
prefactors c^{6V}, C^{6V} cost O(V), and A_{cB} - A_{CB} = O(1). The local
normalization K_B(0) cancels in Phi_2 (16 * 6r^4 = 6(2r)^4 faces). The
neutral statement uses lambda_0^{2t} <= Z_{0,0}(2t) (the vacuum is
translation invariant and centre even) and the fixed-size fold; it needs
t = m/512 >= 3, i.e. m >= 1536. CORRECT as stated. The model fails both
the full seed and the neutral test at every fixed physical side.

### 1.4 Which premise a different character or an unprojected density loses

PROVED at leading order by (L) (remainder O_{m,b}(1/B) not made uniform in
b; ARGUED for that uniformity).
- Different retained character. Reset to the two-character family
  exp(y cos theta + w cos 2theta) matched in c (adjoint coefficient kept).
  Its shape is b = (y + 16w)/(24(y + 4w)). For y + 4w > 0 > y + 16w the
  shape is negative and (L) gives loss > d_m. Example w = -y/8: b = -1/12,
  loss = (3/4)(1/3 + 5/3) = 3/2 at m = 4, far above the calibrated
  g_1 log 2 = 0.2575 (Lean: 2*11*7 < 3*27*10 with pi > 3, log 2 < 7/10).
  At b = 2 any b < -0.000515 already beats g_1 log 2. So the premise LOST is
  d_{b^2}/log b <= kappa, i.e. the one-number bound that drives (3). The
  K3 in (3) is a property of the one-character reset families (Wilson or
  heat kernel), not of potential moving as such. The author states this
  scope ("Keeping all character coefficients is outside (3)").
- Unprojected density. The premise LOST is "every step input is a Wilson or
  heat-kernel density", which is what makes (1) apply. Under (L) the shape
  evolves as b -> b/m^2 per step (powering keeps b; m-fold convolution
  divides the standardized fourth cumulant by m), plus O(1/B) curvature
  injections. ARGUED: the unprojected per-step loss tends to d_m, with total
  excess O(|b_0|) + O(k/B) = O(1). Hence (3) is expected to survive for
  the unprojected flow, but this is not proved (no uniform control of all
  characters).

### 1.5 The eight-step table is a GUIDE, separate from the proof

CHECKED by me against (L): first Wilson step -(1/2)(3/4) = -0.375 (table
-0.3709 at 32, -0.3748 at 512); second Wilson step, input shape
b = (1/24)/16: (3/4)(1/3 - 20/384) = 81/384 = 0.2109375 (table 0.21208 at
32, 0.21101 at 512; differences O(1/B)); later steps tend to d_4 = 0.25
(table 0.2506, 0.2500). The table therefore follows from (L) with the
b -> b/m^2 shape law. It is for the UNPROJECTED recursion. The theorem (3)
is for the PROJECTED recursion. Neither the table nor (L) for general b is a
step of the proof of (3).

### 1.6 Verdict on Claim 1, per scale

- Model trajectory, all steps j = 0..k on admitted SA depths, factor b = L:
  HOLDS (PROVED, checked by me). min_j B_j >= c_L k.
- Model terminal defect at every fixed coarse side r >= 3 (and commensurate
  fixed SA physical sides): HOLDS: Phi_2^model -> +infinity, and the
  neutral trace in vacuum units diverges for 512 | m, m >= 1536.
- What it says about the Wilson theory at any scale: NOTHING. No comparison
  between the projected recursion and the Wilson family is made or claimed.
  The result is a K3 for the one-character projected recursion only (see
  1.4: a two-character reset escapes the bound).

## 2. Claim 2: the Wilson estimate on the growing ultraviolet box ((4), (5), (10))

Notation as in row 2298 §2: T is the Wilson transfer on the gauge-invariant
space of the spatial cube n^3; Z_{eta,xi}(t) = Tr(tau_xi C_eta T^t);
Zbar_eta = n^{-3} sum_xi Z_{eta,xi}; Z_{0,e} = Tr(P_0 P_e T^t);
Z_{0,*} = sum_e Z_{0,e} = Zbar_0; A_beta = (3/2) log beta + log log(2+beta).

### 2.1 Lattice basis: counts, ranges and twist signs, uniform in xi

PROVED (by me; a different derivation from the author's carry identity).
- The sheared torus is R^4/Lambda_xi, Lambda_xi = <n e_1, n e_2, n e_3,
  t e_0 - xi>. Its covolume is n^3 t = V for every xi. So it has V sites and
  4V links; a tree has V - 1 links; 3V + 1 links remain, which are the four
  winding generators and M = 3V - 3 contractible coordinates. These counts
  and the integration ranges (each Y_e over all of SU(2) with Haar, the four
  h_mu over SU(2)^4) do not depend on xi or on the doubling t -> 2t.
- The centre insertion C_eta puts the sign z_i on the top (0,i) faces whose
  arriving i-link lies in the flipped plane (§0.1). This face set is a Z/2
  cocycle (a (0,i,j) cube has its two (0,i) faces both in or both out, since
  the condition reads only (x + xi)_i), Poincare dual to the 2-torus
  Sigma_{jk} = {t = const, x_i = const}. Its value on the basis 2-cycle
  sigma_{mu nu} = span(lambda_mu, lambda_nu) is the intersection number
  det[lambda_mu, lambda_nu, n e_j, n e_k]/V. This is +-1 for {mu,nu} = {0,i}
  (det = +- t n^3) and 0 otherwise (a repeated direction e_j or e_k). So in
  the lambda-basis z_{0i} = z_i and z_{ij} = 1 for EVERY xi. AGREES with the
  author's flat tuple relations [h_0, h_i] = z_i, [h_i, h_j] = 1.
- Exponents: untwisted -(3/2)M - 3 = -(9V - 3)/2 plus a log log; twisted
  -(3/2)M - 9/2 = -9V/2. AGREES with (7) (the author's Lean
  `windingPowers` checks the same arithmetic).
- Cost. The ONLY xi-dependent input is the distortion constant between the
  Wilson action and Q_z, i.e. (8). The upper inequality S_z <= C Q_z has an
  absolute C (at most 16 letters per face word). The lower inequality
  Q_z <= K(s) S_z, K(s) = C(1+s)^8, comes from tree paths of length at most
  3n + t <= 4s for every 0 <= xi_i < n, O(s^2) swaps per word, chord^2 <=
  C s^4 S_z per word, and at most 3V + 3 <= 3s^4 words. CHECKED: the
  exponent 8 = 4 + 4 is right. In log Z this costs (3M/2) log K + O(M) =
  O(n^3 t log(2s)). At doubled time s <= 2n when t <= n, so log K changes by
  O(1). Compared with row 1143's rectangle (absolute O(V)), the shear costs
  a factor log(2s) in the error, nothing else.

### 2.2 The centre-even sector without sheared estimates

PROVED (by me, hand proof; inputs: T >= 0, positivity of the signed
path-integral weights, and row 1143 (4), CITED
`library/gap-solve-astra62.md` lines 82-92, checked HOLDS line by line by
Claude Opus 5.5 in row 1144, `library/gap-solve-check-opus.md` line 195).

(R1) Each Z_{eta,xi}(t) > 0: it is an integral of products of positive
exponentials (row 2298 §2; my §0.1 checks the representation exactly on Q8).
Hence Z_{0,0}(t) = (8n^3)^{-1} sum_{xi,eta} Z_{eta,xi}(t) >=
(8n^3)^{-1} Z_{0,0}^{rect}(t), where Z^{rect}_{0,0} = Z_{0,0} at
xi = 0, eta = 0 = Tr T^t.
(R2) P_0 P_e is a projection commuting with T >= 0, so Z_{0,e}(t) <= Tr T^t
for every e; also n^{-3} Tr T^t <= Z_{0,*}(t) <= Tr T^t.
(R3) Row 1143 (4): for all sides >= 3 and beta >= 2, with an absolute C,
|log Tr T^t + (9/2) n^3 t log beta - A_beta| <= C n^3 t.
(R4) lambda_0, by a finite-u argument (no limit): since all eigenvalues lie
in [0, lambda_0], Tr T^{2u} <= lambda_0^u Tr T^u and lambda_0^u <= Tr T^u.
By (R3), for every u >= 3,
  -(9/2) n^3 log beta - 3C n^3 <= log lambda_0
     <= -(9/2) n^3 log beta + A_beta/u + C n^3.
Take u >= t A_beta. This is a second route to the author's
|log lambda_0 + (9/2) n^3 log beta| <= C n^3 (the author takes u -> infinity
in the same rectangular estimate; CHECKED, also correct).

Consequences, for ALL n, t >= 3 and beta >= 2:
  |log[Z_{0,0}(t)/lambda_0^t] - A_beta| <= 4C n^3 t + log(8n^3) + 1,   (10')
  |2 log Z_{0,0}(t) - log Z_{0,0}(2t) - A_beta| <= 4C n^3 t + 2 log(8n^3). (5')
The volume terms cancel exactly in both. So the excited centre-even,
zero-momentum weight is
  Z_{0,0}(t)/lambda_0^t - 1 >= beta^{3/2} log(2+beta) e^{-4Cn^3 t}/(8e n^3) - 1.
At n = n_beta, 2 n_beta and t in {n/512, n} (and doubles), n^3 t <= 2n^4
= O((log beta)^{1/2}) = o(log beta), so the weight is beta^{3/2+o(1)} after
removing the one vacuum. This reproduces (5) and (10) for e = 0 with error
O(n^4) instead of O(n^4 log 2n), and without the sheared-torus comparison.

### 2.3 The charged sectors and (4): which steps still use the author's proof

- (4) needs, for eta != 0, an UPPER bound on every sheared twisted trace:
  sup_xi Z_{eta,xi}(t) <= exp[-(9/2)V log beta + C V log(2s)]. With it and
  (R1)-(R3): |8 Z_{0,e}/Z_{0,*} - 1| <= 7 n^3 sup_{eta!=0,xi} Z_{eta,xi}/Tr T^t
  <= 7 n^3 exp[-A_beta + C V log(2s) + C V] = beta^{-3/2+o(1)} on the named
  boxes. Given (4), log Z_{0,e} = log Z_{0,*} - log 8 + o(1) for every e, and
  (R2)-(R4) give (5) and (10) for every e with the errors of (5'), (10').
- The sheared twisted upper bound needs: (i) the LOWER inequality of (8),
  Q_z/K(s) <= S_z, on sheared tori: this is row 2298's own argument and is
  the only step for which I have no different derivation. I read it line by
  line: the based tree loops, the closure of lifted words in Z^4, the
  O(s^2) adjacent swaps each inserting a conjugated face, the sign bookkeeping
  by evaluation at h°, and the count giving K ~ s^8 are correct (CHECKED by
  me, hand). (ii) J_z(v) <= C v^{-9/2} for every eta != 0. A different
  derivation exists: row 1145's substitution h_l -> h_i^{-1} h_l reduces any
  twist with z_{0i} = z_i, z_{ij} = 1 to one twisted plane at a universal
  change of strength (CITED `library/gap-solve2-astra62.md` lines 176-180;
  checked HOLDS in row 1146, `library/gap-solve2-check-opus.md` line 639),
  then row 1143 (3) (lines 66-71, checked HOLDS in row 1144). By 2.1 the
  sheared twist has exactly this form, so the reduction applies for every xi.
  The author's own zero-set argument for (9) is also correct in outline
  (ARGUED; its "distance to the zero set is O(epsilon)" step is sketched).
- So: (4) and the e != 0 parts of (5), (10) still use row 2298's lower
  inequality in (8) on sheared tori; nothing else in them is specific to
  row 2298. The e = 0 parts do not use row 2298's sheared estimates at all.

### 2.4 What rows 1143 and 1145 imply for sheared rectangles, exactly

- Row 1143 (1)-(4): rectangular periodic tori, sign planes on corner faces,
  O(V) errors uniform in shape and beta >= 2. Row 1145 lines 176-180: all
  temporal twists w on fixed rectangles, Z^w = O_{n,T}(beta^{-9V/2}) and
  Z_{n,e}/Z_n -> 1/8 (no momentum projection). With row 1143 (1) the
  reduction is uniform (universal constant), so the O_{n,T} can be read as
  e^{O(V)} (ARGUED; row 1146 checked the reduction).
- For xi != 0 they give NO estimate of Z_{eta,xi}: the sheared torus is not a
  rectangle (the only lattice vectors along e_0 are multiples of
  ord(xi) t e_0, so it is a free Z/ord(xi) quotient of the rectangle
  n^3 x ord(xi) t, not a rectangle itself).
- What they DO imply for the projected traces, via positivity and T >= 0:
  n^{-3} Tr T^t <= Z_{0,*} <= Tr T^t; Z_{0,0} >= (8n^3)^{-1} Tr T^t; and
  Z_{0,e} <= Tr(P_e T^t) = (1/8) Tr T^t (1 + o(1)) for every e. This proves
  all e = 0 statements (2.2) and upper bounds for e != 0. It does not give a
  lower bound for Z_{0,e}, e != 0, nor (4): for those a sheared twisted
  upper bound is needed (2.3).

### 2.5 Verdict on Claim 2, per scale

- n = n_beta or 2 n_beta, t in {n/512, n, 2n/512, 2n}, beta -> infinity
  (beta above an inexplicit threshold; t = n/512 >= 3 already needs
  log(2+beta) > 256):
  - (4): HOLDS (ARGUED/CHECKED by me; uses row 2298's lower inequality in (8)).
  - (5): HOLDS for every e; for e = 0 PROVED by a different route (5').
  - (10): HOLDS for every e; for e = 0 PROVED by a different route (10'),
    with the full ordinary top eigenvalue lambda_0. After removing the
    vacuum, the e = 0 excited weight is beta^{3/2+o(1)}. The O(n^4) error
    hides the double logarithm, as allowed.
- Strongest range I can justify: for e = 0, every n, t >= 3 with
  4C n^3 t + log(8n^3) + 2 < A_beta (for example n^3 t = o(log beta)); for
  e != 0 and (4), every n, t >= 3 with n^3 t log(2 max(n,t)) = o(log beta)
  and beta >= 2K(s)^2. The physical width a_k n is then at most
  L^{-k} (log beta_k)^{1/4} -> 0 on the SA family.
- Fixed physical side r (n = r L^k): NOTHING. The errors are extensive,
  of order r^4 L^{4k}, against a signal A_beta of order log k.

## 3. What the two results establish at each scale, and for (14)

| Scale | Claim 1 (projected trial flow) | Claim 2 (Wilson, UV box) |
|---|---|---|
| Shrinking physical width, a_k n with n^3 t = o(log beta_k) | Nothing about Wilson. | Large excited centre-even, zero-momentum thermal weight beta^{3/2+o(1)} in vacuum units; eight electric sectors equal to beta^{-3/2+o(1)}; time fold = A_beta + O(n^4). A weak-side obstruction to fixed fractional suppression there. |
| Fixed physical side r | The MODEL stays weak (B_j >= c_L k) and has Phi_2 -> +infinity; K3 for the one-character projected recursion as a route. Nothing about Wilson. | Nothing: the error is extensive (order r^4 L^{4k}), the signal is order log k. No sign for Phi_2. |
| Pinned-wall inequality (14) | Supplies only the comparison rate kappa that (14) must beat. | Nothing: (7)-(8) bound whole integrals with e^{O(V log s)} errors and give no derivative in a boundary field. |

On (14) itself (GUESSED by the author, labelled the first unproved step):
- CHECKED: the window is consistent. Tree-level H = beta; one-loop running
  gives H(p) - H(q) ~ g_1 log(q/p) > ((g_1 + kappa)/2) log(q/p); the margin
  is (g_1 - kappa)/2 = 0.0054 per unit log length, i.e. about 0.0054
  sqrt(beta_k) at the upper end, so an interacting error o(sqrt(beta_k)) would
  suffice, as stated. Both endpoints are at shrinking physical size
  (q_k a_k = e^{sqrt(beta_k)} L^{-k} -> 0).
- Neither claim proves or refutes (14). Even a proof of (14) would show only
  that the true response runs faster than every one-character projected
  head; by §4 it cannot reach Phi_2.

## 4. Spectator control: Z -> Z (1 + e^{-gamma V})

PROVED (by me; elementary). Put x = e^{-gamma n^3 t}. The decoupled positive
transfer has eigenvalues 1 and e^{-gamma n^3}, and translations and centre
flips act trivially on it, so every Z_{eta,xi}(t) is multiplied by 1 + x.
- (4): every ratio 8 Z_{0,e}/Z_{0,*} is EXACTLY unchanged. Blind.
- (14) (and any boundary-field derivative): EXACTLY unchanged. Blind.
- (10): log[Z_{0,e}/lambda_0^t] gains log(1 + x) in (0, log 2]; the top
  eigenvalue is unchanged. Sees it, but below its O(n^4) error.
- (5): the fold gains 2 log(1 + x) - log(1 + x^2) in (0, log 2] (signed,
  positive). Sees it, but below its error.
- Pressure subtraction: Phi_2(D) gains 16 log(1 + e^{-gamma D^4})
  - log(1 + e^{-16 gamma D^4}), which tends to 15 log 2 = 10.397 when
  gamma D^4 -> 0 (e.g. gamma_k = a_k^5 at fixed physical r), about 1000 times
  the seed budget 1/100.
So the normalized tests (4) and (14) cannot carry a proof of the seed; only a
statement that controls the full scalar normalization can. This AGREES with
row 2298's T7.

## 5. Iteration

Recommendation: do NOT iterate either result.
- Claim 2: the signed change (the time fold, or the change n -> 2n) has a
  controlled remainder only while n^3 t = o(log beta). One doubling at
  n ~ (log beta)^{1/4} already makes the remainder O(n^4) comparable to the
  signal A_beta. There is no signed change with a controlled remainder on
  the next scale beyond that window, and the window shrinks in physical
  units.
- Claim 1: its per-step signed change, (1 - 1/m)(1/3 - 20b) + O(1/B), is
  controlled on every next scale, but it is a model with no comparison to
  Wilson, and its sign already settles the K3. Iterating it adds nothing.
- (14): an endpoint inequality with no iteration rule; not iterable as
  stated.

## 6. Problems found

No claim of row 2298 failed in this check. Points to record:
1. The author's twist GUIDE checks the reference words against the arrival
   rule; it does not derive the rule from the transfer trace. My exact Q8
   test (§0.1) supplies that derivation in a small case. The proof of the
   rule in general is the trace identity Tr(A K) = int K(phi(U), U) dU,
   which is elementary.
2. (10) and the e = 0 part of (5) hold with O(n^4) (not O(n^4 log 2n)) and
   for all n, t >= 3 nonasymptotically, by §2.2.
3. All thresholds in "for large beta" are inexplicit and very large
   (t = n_beta/512 >= 3 needs log(2+beta) > 256; the o(1) exponents need
   log beta >> (C n^4)^{...} with n^4 ~ 512^4 (log beta)^{1/2}). The
   statements are limit statements on the SA family, as written.
4. Row 1145 states its multi-plane bound with O_{n,T}; the uniform form
   needed for growing boxes follows from row 1143 (1) (ARGUED). Row 2298 does
   not rely on it (it uses its own (9)).
5. The K3 in (3) depends on the one-character reset (§1.4). A two-character
   reset with negative quartic shape loses faster than g_1 log b.

## 7. Lean

Exact finite facts used above, in my own file
`cmtel-check-crossover/R2311.lean` (scratchpad), replayed on the Mac mini in
"/Volumes/SANDISK SSD/lean-replay/r2311" with
`~/.elan/bin/lean -j1 -M 4000`, memory 67 percent free at launch,
SHA-256 27a48092cb42dc34a895e365a9abf2ff9e0ba5b8a3641dd68a138be87bacdf26,
exit 0, 0.455 s. Plain `decide`, no native_decide, no sorry. Verbatim output:

```text
'Row2311.kappa_lt_g1_cleared' does not depend on any axioms
'Row2311.wilson_shape_head' does not depend on any axioms
'Row2311.wilson_second_step' does not depend on any axioms
'Row2311.adjoint_loss_value' does not depend on any axioms
'Row2311.adjoint_beats_calibrated' does not depend on any axioms
'Row2311.carry_bounded' does not depend on any axioms
```

Contents: 3*22^2*81 < 44*56*7^2 (kappa < g_1 after the rational bounds on
pi and log 2, which are hand facts); 8 - 20 = -12 (Wilson head in (L));
3*108*384 = 81*4*384 (second Wilson step 81/384); 3*24*2 = 3*4*12 (adjoint
example loss 3/2); 2*11*7 < 3*27*10 (3/2 > g_1 log 2 using pi > 3,
log 2 < 7/10); the shear carry identity
floor((x+xi)/n) + [(x+xi) mod n = n-1] = floor(((x+1) mod n + xi)/n) + [x = n-1]
for all n <= 9 and x, xi < n (bounded check; the general identity has the
two-case hand proof: x < n-1, the floor steps exactly when x + xi = n-1
mod n; x = n-1, both sides equal 1; the author's Lean proves it for all n).

## 8. Provenance

Checked by Claude Opus 5.5 (this laptop subagent), by hand, against the
primary file library/cmtek-crossover-openai.md (row 2298, Codex
gpt-6.2-astra) and its artifacts. Rows 1143, 1145 read at the cited lines;
their checks (rows 1144, 1146) read only at their verdict lines. This is a
check by a different provider, not an independent derivation of every step:
§§1.1, 2.1, 2.2, 4 are different derivations; §2.3 (i) is a line-by-line
reading of the author's argument.

RESULT: CHECKED both claims; neither fails. Claim 1 HOLDS: (1) re-derived by Haar moments as the special cases b = 1/24, 0 of loss = (1-1/m)(1/3-20b) + O(1/B); kappa = 1/(4 log 2) < g_1 (Lean); the projected trajectory stays weak through all k steps and the model's terminal Phi_2 and neutral trace diverge at every fixed side; this is a K3 for one-character projection only, since a two-character reset with negative quartic shape (e.g. adjoint w = -y/8, loss 3/2 per doubling) beats g_1 log 2, and the unprojected flow is only ARGUED to keep rate d_m. Claim 2 HOLDS on the shrinking UV boxes (n^3 t = o(log beta)): for e = 0, (5) and (10) are PROVED by a different route (positivity, T >= 0, row 1143's rectangle bound, finite-u lambda_0) with error O(n^4) for all n, t >= 3, giving excited weight beta^{3/2+o(1)} after removing the vacuum; (4) and the e != 0 parts still use row 2298's sheared lower inequality Q_z/K(s) <= S_z, which I read and found correct; at fixed physical side neither claim says anything, (4) and (14) are blind to the spectator 1+e^{-gamma V} while Phi_2 gains up to 15 log 2. Skew-torus Q8 test: arrival-site carry reproduces the twisted translated trace exactly; one departure carry fails. No iteration recommended. First unproved step: the pinned-wall decrement (14), unchanged.
