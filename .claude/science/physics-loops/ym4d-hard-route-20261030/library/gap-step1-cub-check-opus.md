# Check of row 2032 (gap-step1-cub-astra62.md): FINISH row 2034

Checker: Claude Opus 5.5 (laptop subagent). Rule 12 (c) targeted check.
Source: `library/gap-step1-cub-astra62.md` (row 2032, gpt-6.2-astra).
Scripts: `ym4d-step1-cub/` (replay.py, determinant.py, fixed_cube.py).
Status: done 2026-12-01. Verdict table and RESULT at the end.

## Plan

1. Read row 2032 in full (762 lines), row 1827 in full (415 lines), check 1831,
   row 1930 (Theorem CUB, CUB-SEED) and FINISH rule 12. Done.
2. Redo each load-bearing step by hand: setup (1); coefficient (2), (2a);
   asymptotics (3), (4) and the fixed-box table; U(1) value (5); 5D values;
   sufficient condition (6); summary and RESULT.
3. Replay the scripts with `python3 -I` (one process, BLAS threads 1). Add
   independent float checks under `ym4d-step1-cub-check/` (GUIDE only).
4. Verdict table and RESULT line.

Line numbers "L" refer to `library/gap-step1-cub-astra62.md` unless named.

## Log

- Sources read in full: row 2032 L1-L762; row 1827 L1-L415; check 1831
  L1-L159; row 1930 L1-L213; FINISH rule 12 (line 69) and rows 2029, 2032, 2034.
- Account convention: `lean/gapchain/GapChain/Stage0.lean` L151 defines
  `betaAt = (renormalizedBareCoupling)^(-2)`. So the account's coupling is
  g_SA = 1/sqrt(beta). With beta = 4/g^2 this gives g_SA = g/2 (L44). Confirmed.
- Environment (laptop): Python 3.13.5, standard library only (no numpy). No
  Lean on the laptop. The lead replayed `CubicPressure.lean` on the Mac mini.

- Replay as instructed: `python3 -I ym4d-step1-cub/replay.py` from the lane
  folder stops at `from determinant import ...` (ModuleNotFoundError). Reason:
  `-I` removes the script folder from `sys.path`. This is a defect of the
  replay command, not of the mathematics. The Lean step also needs Lean
  4.36.0, which this laptop does not have.
- Driver `ym4d-step1-cub-check/run_diagnostics.py` adds the source folder by a
  path relative to itself and calls `replay.diagnostics()`. Result (python3 -I,
  one process, BLAS threads 1): "Exact diagnostics passed: cofactor and
  cyclotomic determinants, finite 5D sign, Haar and flat probes." (4.3 s).
- GUIDE scripts (floats or exact rationals; no proof weight):
  `ym4d-step1-cub-check/lattice_det_check.py` (log in `lattice_det_check.log`)
  and `ym4d-step1-cub-check/k_series.py` (exact k_n from `fixed_cube.py`,
  saved in `k_values.txt`; log `k_series.log`).

## Item 1. The setup (L30-L45)

- **D is the change of the defect (L35-L39).** Put Phi(n) = Q F(n) - F(qn).
  Then Phi(LN) - Phi(N) = Q[F(LN) - F(N)] - [F(qLN) - F(qN)] = DF. HOLDS.
- **Sign convention (L39).** (CUB-SEED) of row 1930 asks Phi <= (q - 1)/81
  (row 1930 L79). A decrease of Phi moves the defect toward the threshold.
  So "negative helps CUB" is right. HOLDS.
- **The four boxes (L40-L43).** N = 2L^(m+K). Then N, LN, qN, qLN are
  2L^(m+K), 2L^(m+1+K), 2L^(m+i+K), 2L^(m+i+1+K): the bare sides of T_m,
  T_(m+1), T_(m+i), T_(m+i+1) at cutoff K. With n_0 = 2L^m (even) and
  q = L^i >= 256, these are the boxes of Theorem CUB (row 1930 L77-L85). L odd
  and > 11 gives L >= 13, which matches row 1930 L85. HOLDS.
- **Order of limits (L43-L44).** g -> 0 at fixed N, q, L, then N large. The
  row keeps this order in every claim I checked (L78-L80, L313-L314, L599-L616).
  It is not the calibrated order (beta_K tied to K); the row says so at
  L599-L616. HOLDS.
- **Normalisation (L44).** beta = 4/g^2. The account: `Stage0.lean` L151,
  `betaAt = (renormalizedBareCoupling)^(-2)`, so g_SA = 1/sqrt(beta) = g/2.
  HOLDS.
- Remark (L176-L177, checked): at fixed N, Phi_(q,4)(N) = (Q - 1)[(3/2) log
  beta + log log beta] + O_(N,q)(1) -> +infinity as g -> 0. I recomputed it:
  the beta^(-9V/2) parts cancel in Q F(N) - F(qN), and the beta^(3/2) log beta
  part enters Q - 1 times. So (CUB-SEED) fails at any one fixed cube at weak
  enough bare coupling. A sign of DF in this order of limits does not bring
  Phi below the threshold. The row says this. HOLDS.

## Item 2. The four-dimensional interaction coefficient (L57-L136)

**(2) from row 1827 (13).** At aspect one, (13) reads k_n = c_vol n^4 -
(11/(8 pi^2)) log n + c_1 + r_n, r_n -> 0. Apply D by hand:
volume Q c_vol N^4 (L^4 - 1) - c_vol q^4 N^4 (L^4 - 1) = 0 since Q = q^4;
log term Q(-a log L) - (-a log L) = -(Q - 1) a log L with a = 11/(8 pi^2);
constants 0; remainder Dr -> 0 at fixed q, L. So
Dk = -11(q^4 - 1) log L/(8 pi^2) + Dr. HOLDS, conditional on (13).
Row 1827 (13) is for k of the projected trace Z_0. For the periodic Z the
same coefficient holds: Z_0 = 8^(-1) sum_w Z^(w) and the twists are
O(g^3/log(1/g)) at fixed box (row 1827 L33). Checked.

**g_SA units (L79-L80).** g^2 = 4 g_SA^2, so the coefficient of g_SA^2 is four
times that of g^2: -11(q^4 - 1) log L/(2 pi^2). HOLDS.

**Status of the input (13).** Check 1831 left three sub-steps UNVERIFIED: the
+3 J_N based-ghost term, the cancellation of the apparent n^2 term (marking
argument), and parts of the slice argument (check 1831 L66-L67, L154).
- +3 J_N (L665-L673, row 1827 L279). I redid it. With basing s -> s - s(x*),
  the constant rotation by s(x*) changes d^*b by ad(d^*b) s(x*). In
  orthonormal Fourier coordinates E_(pk) = +-e^(ikx*) ad_((d^*w)(p))/sqrt(V).
  The linear trace is zero (colour trace). The mixed trace with the ordinary
  ghost vertex forces p = 0 (excluded). In -(1/2) tr(M_0^-1 E M_0^-1 E) the
  pairing E[(d^*w)^a(p)(d^*w)^b(k)] = delta_ab delta_(k,-p) holds because the
  Feynman covariance gives sum_mu |v_mu|^2/lambda = 1. The phases cancel, the
  colour sum is sum_a tr(ad_(e_a) ad_(e_a)) = -6, and the result is
  -(1/2)(-6) J_N = +3 J_N. HOLDS. This closes one of the three items of 1831.
- The n^2 cancellation is load-bearing for the sign. If k_n had a term a_2 n^2,
  then D(n^2) = (L^2 - 1)(q^4 - q^2) N^2 would dominate the log term. Row 2032
  does not redo the marking argument; it cites row 1827. I did not redo it by
  hand either. GUIDE evidence below (exact k_n): the fitted a_2 is below
  2 x 10^-5 in absolute value.
- Slice details: not redone (same status as in check 1831).

**Cross-check of the number 11/(8 pi^2) (same route as check 1831, so not a
new independent check).** The zero-mode factor beta^(3/2) in Z gives
-(3/2) log g^2. With g^2 -> g^2 + b g^4 log n, b = 11/(12 pi^2), the coefficient
of g^2 log n is -(3/2) b = -11/(8 pi^2). Agrees with (13).

**(2a) (L110-L132).** I redid each step.
- Degree-4 SO(3) invariants of four vectors are sums of products of two dot
  products (a determinant has degree 3 and there is no linear invariant).
  Under each axis reflection, B_mu -> -B_mu (constant link to its inverse),
  so each axis occurs an even number of times. Left: T_1, T_2, T_3. Axis
  permutations make the coefficient of each family uniform.
- Probes: u (one axis): T_1 = 1, T_2 = T_3 = 0. v (two axes, same colour):
  T_1 = 2, T_2 = 1, T_3 = 1. w (two axes, colours e_1, e_2): T_1 = 2,
  T_2 = 1, T_3 = 0. So a_4 = u T_1 + (w - 2u) T_2 + (v - w) T_3. HOLDS.
- R averages over O(3) x O(4). This is legitimate: the weight
  exp(-(U - W)/4) and the cut on the largest singular value are invariant.
  For one column, E_(S^3)[(omega^T M omega)^2] = ((tr M)^2 + 2 tr M^2)/24 with
  M = X^T X, so the mean of |X_i|^4 is (U + 2W)/24. R(T_1) = 4(3 - 18)/24 =
  -5/2. U = T_1 + 2T_2 and W = T_1 + 2T_3 give R(T_2) = 11/4, R(T_3) = -13/4.
- R(a_4) = -(5/2)u + (11/4)(w - 2u) - (13/4)(v - w) = -8u + 6w - 13v/4.
  So k_n = b_* + (-8u + 6w - 13v/4)/n^4. HOLDS (given row 1827 (10)).
- B_n = 4n^4 k_n. Multiplying Dk by 4QN^4L^4 gives Q^2 B_(LN) - Q^2 L^4 B_N -
  B_(qLN) + L^4 B_(qN) (term by term, Q = q^4). HOLDS.
- One-site check: at n = 1 only the Haar factor acts; u = 3/128,
  v = w = 1/16, R(a_4) = -1/64. Matches `coefficient(1)` and Lean
  `oneSiteHaar`.

## Item 3. The finite lattice contribution and the evaluators (L138-L328, L618-L747)

**Fixed-box table (L156-L160).** From log Z = const + V log A - (power) log beta
+ (log log beta) + p log V - r log P_d(n), D kills constants and volume terms
(Q(L^d - 1)N^d - (L^d - 1)q^d N^d = 0 with Q = q^d). D(p log V) =
p d (Q - 1) log L and D(-r log P_d) = -r log R_d. With (p, r) = (3/2, 3) in 4D
SU(2), (1/2, 1) in 4D U(1), (9/4, 9/2) in 5D SU(2), this gives the three
entries. HOLDS. The sign tests (L164-L167) follow by exponentiation. HOLDS.

Checks of the three prefactors:
- 4D SU(2), V^(3/2) P_4^(-3) (cited rows 1143, 1145). I checked it against
  row 1827's rectangle form (1). For a temporal factor, prod_k lambda =
  e^(t omega)(1 - e^(-t omega))^2 at spatial momentum m != 0 and t^2 at m = 0
  (primed). So V^(3/2) P^(-3) = n^(9/2) t^(-9/2) prod_m (1 - e^(-t omega))^(-6)
  times a factor exp(-3 t sum omega) of the form B_n^t. This is row 1827's
  c_(n,t) up to constants. The two forms agree.
- 4D U(1) (L185-L204). I redid the count. Based gradients have Gram
  determinant P/V (matrix-tree). A unit seam projects off gradients to the
  constant form 1/n on each mu-edge, length sqrt(V)/n. Unimodularity then
  gives squared volume 1/(P V^(d-3)) for the rest. The transverse integral
  is (P V^(d-3))^(1/2) P^(-(d-1)/2) = V^((d-3)/2) P^(-(d-2)/2) up to e-powers.
  The flat set is exactly y = 0 because (s, phi, y) -> theta is a torus
  isomorphism and every flat U(1) connection is gauge equivalent to a
  harmonic one. HOLDS.
- 5D SU(2). Three colours give V^3 P^(-9/2). In holonomy variables the quartic
  action is beta (V/(2n^4)) sum |phi x phi|^2. The change phi = (n^4/(beta
  V))^(1/4) X on 15 variables gives n^15 V^(-15/4) beta^(-15/4) =
  V^(-3/4) beta^(-15/4), because n^15 = V^3 in 5D. Power V^(9/4); beta
  exponent -6(V - 1) - 15/4 = -6V + 9/4. In 4D the same change gives
  n^12/V^3 = 1, so the 4D winding log has no V in it. HOLDS. (The regular
  flat locus is lower order: relative beta^(-1/4) in 5D, relative
  1/log beta in 4D; L399-L402 and row 1827 L225.)

**Asymptotics (3) and the coefficient (4) (L213-L282).** I redid the proof.
- E part: the grid of E_per is -int_1^inf [Theta(t/n^2) - Theta(t)] dt/t
  (the omitted fibre is nZ^d). Subtracting n^d times the mean and using
  Theta(s) = (4 pi s)^(-d/2) sum_k e^(-|k|^2/(4s)) gives the display at
  L251-L253. The small-s part of the second integral gives exactly
  +2 log n plus a constant, with exponentially small error. HOLDS.
- B part: I recomputed sum_j d_j^4 |x|^(2-d) with g(y) = y^(1-d/2), y = |x|^2:
  sum_j d_j^4 = 12 d g'' + 48 y g''' + 16 (sum x_j^4) g''''. This gives
  -3d(d-2)(d+4)|x|^(-d-2) + d(d-2)(d+2)(d+4) sum x_j^4 |x|^(-d-6)
  = (d-2)d(d+2)(d+4) P(x)/|x|^(d+6). Then n^d sum_(z != 0) B^(nz) =
  -kappa_d/n^2 with kappa_d as in (4) (P has degree 4). HOLDS.
- Remainder: degree-4 homogeneous behaviour at 0 gives Fourier coefficients
  O(|x|^(-d-4)) and an O(n^-4) grid error. HOLDS.
- kappa_d > 0: I rederived S(t) = sum_z P(z) e^(-t|z|^2) =
  [d(d-1)/(d+2)] theta^(d-2)(theta u_4 - 3u_2^2). For t >= pi:
  theta >= 1 > 3u_2 and u_4 >= u_2 > 0, so the bracket is at least
  u_2(1 - 3u_2) > 0; u_2 <= 2 sum k^2 16^(-k) = 544/3375 since
  e^(-t k^2) <= e^(-3k) < 16^(-k). For t < pi: P harmonic of degree 4, so the
  Fourier transform of P e^(-t|x|^2) is (pi/t)^(d/2) (2t)^(-4) P(xi)
  e^(-|xi|^2/(4t)); at xi = 2 pi k this is (pi/t)^(d/2+4) P(k) e^(-pi^2|k|^2/t).
  So S(t) = (pi/t)^(d/2+4) S(pi^2/t) > 0. The Mellin step is legitimate by
  absolute convergence. HOLDS.
- Table L307-L311. D(log P_d) = 2(Q - 1) log L + kappa_d (1 - L^-2)(Q - q^-2)/N^2
  + O(N^-4), so D(-3 log P_4) + 6(Q - 1) log L = -3A_4/N^2; U(1): -A_4/N^2;
  5D: (45/4 - 9)(q^5 - 1) log L - (9/2)A_5/N^2. HOLDS.

GUIDE (floats, `lattice_det_check.log`): kappa_4 from the theta integral
3.12215; kappa_4 fitted from direct sums of log lambda (n up to 48, five
parameters) 3.1222-3.1240. D log P_4 - 2(Q - 1) log L at q = L = 2:
0.679, 0.274 for N = 8, 12 against A_4/N^2 = 0.576, 0.256 (approach from
above, error of order N^-4). The 5D example: 66 log P_5(6) - 155 log 2 -
64 log P_5(3) - 2 log P_5(12) = 48.6 > 0, so the step at N = 3, q = L = 2 is
negative, as L318-L320 state.

**What the evaluators compute.**
- `determinant.py` computes P_d(n) exactly in Z[zeta_n] (product over signed
  permutation orbits; the full product is Galois invariant, so an integer).
  `gaussian_sign` returns the sign of the g -> 0 fixed-box limit: 4D negative
  iff P^Q(LN)P(qN) > L^(2(Q-1)) P^Q(N)P(qLN); 5D positive iff the squared
  test of L166 holds. I read the code against L164-L167. It computes what the
  text needs. It is checked against integer graph cofactors (Bareiss) in five
  cases.
- `fixed_cube.py` computes the order-g^2 coefficient k_n by (2a): b_* from the
  position-space formulas L631-L693, and u, v, w from the jets of the vector
  Hessian, ghost and Haar factor (L695-L705). It does not compute the
  order-g^0 step (that is `determinant.py`). I checked by hand: the cubic
  action (1/2) sum det(X_i, X_j, X_k) from the quaternion product; all four
  pieces of the plaquette quartic, -15g'^2/8, (54g'^2 + 12h'^2)/16,
  -36g'h'/8, -3h'^2/4 (with E(X_i.X_j)(X_k.X_l) = 9C_ijC_kl + 3C_ikC_jl +
  3C_ilC_jk and C_13 = C_24 = -h'); the Haar and quadratic-ghost term
  [3dV - 9(V - 1)]G(0)/8 (using sum_e d_e G d_e^T = V - 1); the based term
  +3G_2(0); and that `vacuum()` encodes L678-L681 (minor
  G^2 - G_+G_- = -G a + (b^2 - a^2)/4). Not checked by hand: the reduction of
  the double-cubic and ghost-square graphs to L678-L681, and the stencil
  jets for u, v, w beyond the one-site and two-site diagnostics.

## Item 4. The twins (L330-L561)

**Compact U(1), (5) (L332-L352).** I redid it. With theta = e a, the action
is sum[(da)^2/2 - e^2 (da)^4/24 + O(e^4)], so the e^2 term of log Z is
e^2 sum_p E[(da)_p^4]/24. The Haar measure is flat, the gauge fixing is exact,
and the harmonic angles drop out exactly (the U(1) plaquette angle is linear
in the links). The plaquette variance is V^-1 sum_(p != 0)(lambda_i +
lambda_j)/lambda = (1 - 1/V)/2 on a cube (the axis sum is (V - 1)/V). Fourth
moment 3v^2; 6V plaquettes: 6V x 3(1 - 1/V)^2/4/24 = 3(V - 2 + 1/V)/16. D
removes V and the constant; (3/16) D(1/V) = -(3/(16N^4))(q^4 - q^-4)(1 - L^-4).
HOLDS. Zero size-log slope: HOLDS. Other zero-action points: none, because the
flat set is y = 0 exactly (Item 3); the rest is exponentially small.

**5D SU(2), leading step (L311-L316).** (9/4)(q^5 - 1) log L - (9/2)A_5/N^2,
positive for large N in the iterated limit. Derived in Item 3. HOLDS.

**5D SU(2), zero at order g^2 (L356-L561).**
- (5a): with x = p e + b e^2 + c e^4 (e = g^(1/2), no e^3 term), the e^4
  coefficient of log(1 + x) is c - b^2/2 + p^2 b - p^4/4. I redid the series.
  The absence of a g^(3/2) term follows from the radial count at L386-L390:
  a degree-2k term has factor g^k and tail x^(k-3/2-2l) up to x ~ 1/g, which
  gives only g^(1/2+2l); finite parts give g^k; the regular flat locus gives
  g^(1/2) then steps of g^2. HOLDS.
- (5b) moments, redone: Wishart density (det Y)^((d-4)/2) for 3 x d X;
  S = (U - W)/4 = e_2(Y)/2; Schur form 2S = z + sh + v'^T(sA^-1 - I)v' with
  det(sA^-1 - I) = 1; the h-integral gives s^(-(d-2)/2); dA ~ ds dz on
  s > 2 sqrt(z). Then E s^j = 2^(3j/2) (d-4)/(d-4-2j) Gamma(d/4 + j/2)/Gamma(d/4)
  and E z = d/2. Random 2-plane moments: E[Pi_ab Pi_cd] = (2/5) d_ab d_cd +
  (1/15)(d_ac d_bd + d_ad d_bc), so 15 E s^2 = 6U + 2W; E tr Y = (3/2) E s;
  E(U - W) = 6 E z. At d = 5: E s^2 = -10/3, M_4(U) = -5/2, M_4(W) = -35/2,
  residues -75/14, 10/7, -85/14, and M_4(a_4) = (-115u + 105w - 85v)/14;
  M_2(a_2) = -3 sqrt(2) rho Gamma(7/4)/Gamma(5/4). All HOLD. The finite part
  equals the continuation in d because all divergent radial powers are
  half-integers, so no constant comes from a change of cutoff shape and no
  dx/x term occurs.
- Bounds p_n = O(n^(-1/4)), b_n = O(n^(-1/2)), c_n = c_bulk V + c' + o(1)
  (L497-L561): the power counts are right (rho = O(n^2) from a degree -2
  quadrature error; |p|^-4 integrable in 5D; V I_N^2 has an n^2 term that the
  marking argument removes). The 5D shell and marking arguments are sketches
  of the same kind that check 1831 left UNVERIFIED in 4D. I did not redo them.
  The value of T (L484-L495) is not used for the slope; not checked.
- Verdict: HOLDS at the level of the coefficient, with the 5D b_* finite part
  and marking step UNVERIFIED. This twin is a comparison; the 4D sign does not
  use it.

## Item 5. The sufficient condition (6) (L563-L616)

Write Delta(t) = F_K(Lt) - F_K(t), bulk_t = f_K(L^4 - 1)(tL^K)^4, h = c x_s log L.
(6) at t = s gives Delta(s) - bulk_s <= -(3/4)h. (6) at t = qs gives
Delta(qs) - bulk_qs >= -(5/4) c x_qs log L >= -(5/2)h (0 < x_qs <= 2x_s).
Q bulk_s = bulk_qs. Hence
Phi_K(Ls) - Phi_K(s) = Q Delta(s) - Delta(qs) <= -(3/4)Q h + (5/2)h
= -c x_s log L (3/4 q^4 - 5/2) < 0 (q^4 > 10/3, L > 1, x_s > 0). HOLDS. Lean
`uniformMargin` encodes the same algebra. The bound 5c(q^4 + 2)x_s log L/4 on
the absolute step (L595-L596): the step lies in [-(5/4)Qh, -(3/4)Qh + (5/2)h],
so it HOLDS (loosely).

One-sided bounds (L570-L574, L596-L597). DF has coefficient +Q at F(LN), +1 at
F(qN), -Q at F(N), -1 at F(qLN). An upper bound on DF needs upper bounds on
the first two and lower bounds on the last two, at the stated accuracy.
So two one-sided bounds in the same direction (on Phi(N) and Phi(LN), or on
all four boxes) do not suffice: true as stated. Precision: one-sided bounds in
opposite directions do suffice. The proof of (6) uses only the upper half at
s and the lower half at qs. So the two-sided form of (6) is more than needed.
"A one-sided negative step alone allows arbitrarily large decreases"
(L596-L597) is true and concerns the size of the step, not its sign. HOLDS.

The inputs to (6) (L599-L616) are labelled ARGUED and GUESSED. The algebra is
consistent: with H(x) = -(3/2) log x + log log(1/x), x H'(x) = -3/2 + o(1),
and x_(Lt) - x_t = b x^2 log L gives H(x_(Lt)) - H(x_t) = -c x log L (1 + o(1)),
c = (3/2) b = 11/(8 pi^2). Not a proof, as the row says.

## Item 6. Does the summary or RESULT claim more than is proved? (L749-L762)

- Summary table (L757-L760): each entry matches what is derived, in the
  stated order of limits. The 4D SU(2) slope is conditional on row 1827 (13)
  (Item 2). HOLDS.
- RESULT, "negative 4D SU(2) one-loop interaction slope in CUB's sign
  convention": HOLDS as an iterated-limit coefficient, conditional on (13).
- RESULT, "Equation (2a) and the finite evaluator give the coefficient before
  the size limit": HOLDS WITH CORRECTION. (2a) is proved from row 1827 (10).
  The evaluator implements hand-derived finite sums; two of its reductions are
  not checked by a second provider (Item 3), and it is practical only on
  small cubes (dense rational solves; n <= 17 took minutes here). Correct
  wording: "(2a) gives the coefficient at each finite side; `fixed_cube.py`
  implements it on small sides, through hand reductions L631-L705 that are
  partly unchecked."
- RESULT, twins: "zero marginal slope" and "5D leading step positive in the
  iterated limit": HOLDS (5D order-g^2 sub-steps UNVERIFIED, Item 4).
- RESULT, "A calibrated, cutoff-uniform step and CUB-SEED remain open": HOLDS.
- Scope note on the lead's FINISH line for row 2032 ("it singles out 4D SU(2)
  against both twins"). This is not a claim of row 2032. At order g^0 the 4D
  U(1) twin has the same negative sign on large fixed cubes (-A_4/N^2 against
  -3A_4/N^2, L309-L310); this g^0 step is the Gaussian lattice effect that
  Maxwell shares. Only the size-log slope of the order-g^2 coefficient
  separates 4D SU(2) from 4D U(1). The 5D twin differs already at order g^0.
  At any fixed N the g^2 slope is not the leading term of the step (the g^0
  term and inverse-log terms come first; L64, L81).

## GUIDE: the exact k_n of the evaluator (no proof weight)

`k_series.py` computed exact k_n for n = 2..17 (`k_values.txt`; n = 17 took
138 s). A run at n = 18 was stopped by me; it was not needed. `k_trend.py` fits k_n = c_4 n^4 + a_2 n^2 + a log n + c_0 + inverse
even powers, in 60-digit decimals (`k_trend.log`). Results on windows ending
at n = 17: c_4 = 0.22707; |a_2| <= 1 x 10^-5 when free; a between -0.1301
and -0.1374 (six models; even-only and odd-only windows to n = 16 give
-0.086 to -0.177, most near -0.13). Prediction: a_2 = 0, a = -11/(8 pi^2) =
-0.1393. A based-ghost sign error (+3 -> -3) would give -0.215; dropping the
winding term would give -0.114. So the evaluator's finite sums agree with the
n^2 cancellation and with the coefficient -11, and they disfavour the two
named errors. The evaluator is a different data path from the hand
asymptotics of row 1827 (12)-(13), but it rests on the same formula (8)-(10).

The four-box combination Dk at q = L = 2 is -3.54, -0.48, -0.19 for
N = 2, 3, 4 against the iterated limit -1.45. The fitted remainder
d/n^2 with d about -1.5 explains this: Dr is about -d(1 - L^-2)(Q - q^-2)/N^2,
which has the same factor Q as the main term. So the size needed for the
limit sign does not grow with q; it needs N^2 >> 7.2|d|(1 - L^-2)/log L
(with d about -1.5 and L = 13: N^2 >> 4; GUIDE estimate only).

## Verdict table

| # | Claim (lines) | Verdict |
|---|---|---|
| 1a | DF = Phi(LN) - Phi(N); negative helps CUB (L35-L39) | HOLDS |
| 1b | Four boxes T_m, T_(m+1), T_(m+i), T_(m+i+1); CUB family (L40-L43) | HOLDS |
| 1c | Order: g -> 0 at fixed N, q, L first (L43-L44) | HOLDS |
| 1d | beta = 4/g^2, g_SA = 1/sqrt(beta) = g/2 (L44; Stage0.lean L151) | HOLDS |
| 2a | (2): Dk -> -11(q^4 - 1) log L/(8 pi^2) (L59-L80) | HOLDS, conditional on row 1827 (13); +3 J_N redone here; n^2 cancellation and slice details not redone by hand (GUIDE consistent) |
| 2b | g_SA units -11(q^4 - 1) log L/(2 pi^2) (L79-L80) | HOLDS |
| 2c | (2a), the three probes, residues -5/2, 11/4, -13/4, B_n identity (L110-L136) | HOLDS |
| 3a | Fixed-box table and its three prefactors (L153-L209) | HOLDS |
| 3b | (3), (4), kappa_d > 0 (L213-L303) | HOLDS |
| 3c | Weak-limit table: -3A_4/N^2, -A_4/N^2, +(9/4)(q^5 - 1) log L - (9/2)A_5/N^2 (L305-L316) | HOLDS |
| 3d | 5D finite example N = 3, q = L = 2 (L318-L328) | HOLDS (float margin 48.6; exact by `determinant.py`) |
| 3e | What the evaluators compute (L618-L747) | HOLDS: `determinant.py` computes the g^0 sign; `fixed_cube.py` computes k_n by (2a); reductions L675-L705 partly unchecked |
| 3f | Replay command (L712-L716) under `python3 -I` | HOLDS WITH CORRECTION: `-I` breaks the sibling imports; use `ym4d-step1-cub-check/run_diagnostics.py`; diagnostics pass; Lean not run on the laptop (lead ran it on the Mac mini) |
| 4a | Compact U(1): (5), zero size-log slope (L330-L354) | HOLDS |
| 4b | 5D leading weak step positive, 9(q^5 - 1) log L/4 (L311-L316) | HOLDS |
| 4c | 5D zero at order g^2: (5a), (5b), bounds (L356-L561) | HOLDS; 5D b_* shell and marking steps UNVERIFIED (not used by the 4D sign) |
| 5a | (6) gives Phi_K(Ls) - Phi_K(s) <= -c x_s log L (3/4 q^4 - 5/2) < 0 (L576-L597) | HOLDS |
| 5b | One-sided bounds do not suffice (L570-L574, L596-L597) | HOLDS as stated (same direction); one-sided bounds in opposite directions do suffice, and the proof of (6) uses only those |
| 6a | Summary table (L757-L760) | HOLDS |
| 6b | RESULT (L762) | HOLDS WITH CORRECTION: the evaluator implements (2a) on small sides through partly unchecked hand reductions; it does not by itself "give" the coefficient |
| 6c | Lead's FINISH line "singles out 4D SU(2) against both twins" | Scope note: true only for the size-log slope at order g^2; at order g^0 the 4D U(1) twin has the same negative N^-2 sign |

Checker: Claude Opus 5.5 (laptop subagent), row 2034. Author of row 2032:
gpt-6.2-astra. Different provider. One targeted check, not an audit.

RESULT: Row 2032 has no FAILS and no GAP in the checked items. Setup (1), the
sign convention, the four boxes, the order of limits and beta = 4/g^2 =
g_SA^-2 HOLD; (2a) and the limit -11(q^4 - 1) log L/(8 pi^2) HOLD,
conditional on row 1827 (13) (its +3 J_N term redone here; the n^2
cancellation and slice details still not redone by hand; exact k_n for
n <= 17 give a_2 = 0 within 10^-5 and a log coefficient -0.130 to -0.137
against -0.139, GUIDE); (3), (4), kappa_d > 0 and the negative order-N^-2
weak step HOLD (kappa_4 = 3.122 by two data paths, GUIDE); the U(1) value (5)
and the 5D values HOLD (5D order-g^2 sub-steps UNVERIFIED); (6) HOLDS, and
one-sided bounds fail only in the same direction. Corrections: the RESULT
should say the evaluator implements (2a) on small sides through partly
unchecked reductions; `python3 -I` breaks replay.py's imports (driver
provided); the lead's "singles out 4D SU(2)" holds only for the order-g^2
size-log slope, not for the order-g^0 sign.
