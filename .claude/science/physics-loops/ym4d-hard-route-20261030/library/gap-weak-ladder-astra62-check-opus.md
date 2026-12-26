# Check of gap-weak-ladder-astra62.md (row 1902)

Checker: Claude Opus 5.5 (laptop subagent). Status: DONE (2026-11-29). Nothing committed or pushed.

## Plan

1. Read the write-up in full, and the context: design section 6.2, tool ternary
   block (row 1860), bare Gaussian coefficient (row 1868), and their checks.
2. Item (1): check the composition of complete Gaussian functions on the
   regular branch, and that b_j does not depend on the coupling.
3. Item (2): rederive the tadpole ladder formula and its 4D values.
4. Item (3): redo the U(1) b_1 enclosure by a different route. Scripts go in
   weak-ladder-check-opus/.
5. Item (4): check the exact finite SU(2) formula (10).
6. Give one verdict per item, then a VERDICT line.

## Findings

Sources read in full: the write-up (229 lines), design 6.2, tool lines 1-60
(ternary block), gauss note lines 20-339, its check verdict table, and the
author script `ym4d-weak-ladder/check_neutral.py`. Lane HEAD `855745b1e`.

### Item 1. Composition on the regular branch -- hand check

- Flat rank. A closed fine form is a constant c plus a gradient. The composite
  linear block sends c to N c and a gradient to the coarse gradient of the
  root values, since every path runs root to root. So c + d phi in ker Q forces
  c = 0 and phi constant on the roots. After the constant is removed this is a
  root-fixed gauge mode, so curl is injective on K. The dimension count
  (d-1)(V_f - V_c) per colour holds. HOLDS.
- Two-stage Gaussian. The joint Hessian on the fibre M_(j+1) = v splits by the
  Schur complement. The inner block is the depth-j fibre Hessian at u_*(v). The
  Schur complement is the Hessian of the classical value function A_j on the
  last shell. So log det(joint) = log det(inner) + log det(shell). Measure and
  coarea factors are changes of variables and compose. This gives
  G_(j+1)(v) = G_j(u_*(v)) + G_shell(v), with the shell built on the classical
  A_j, as the note says. HOLDS.
- Coupling. A factor y scales the joint Hessian; log det moves by
  k log(y)/2 with k the fixed joint fibre dimension. Constant in v. HOLDS.
- Pullback readout B(G_j o u_*) = 3^(d-4) B(G_j). The low alias carries
  amplitude 1/3, volume ratio 3^d, curl ratio -> 1/9. Translation invariance
  of G_j's Hessian on the depth-j lattice kills low-high cross terms. The first
  variation of G_j at one is zero, so the second jet of u_* does not enter.
  HOLDS.
- Limits at fixed J. Bounded flat inverse at fixed J gives analytic Bloch
  symbols; the paired probes make the numerator even; the constant lift at
  p = 0 is a flat connection, so the numerator vanishes there. HOLDS (same
  argument as row 1868, which check 1879 accepted).

### Item 2. Quartic ladder -- hand check and exact arithmetic

- Saddle, multiplier and Jacobian jets agree through order two for q and
  q - alpha q^2, because the difference of the actions is O(a^4). The only
  change is the quartic insertion. BCH corrections to the plaquette log are
  degree five in q^2 and do not reach order t^2. HOLDS.
- Projector rank (d-1)(V_f-V_c) over C(d,2) V_f plaquettes gives mean
  diagonal (2/d)(1 - N^(-d)). The fine curl over (z-1)v tends to N^(-2): I
  rederived equation (1) from the cell-sum recursion. The boundary weights
  sum to N^2 e_j + ((N^2-1)/6)(e_(j-1) - 2e_j + e_(j+1)), so
  e_j = (z-1)v_j/(N^2 - (N^2-1)|z-1|^2/6). At N = 3 this is row 1868 (2).
  At p = pi the k = pi e_1 profile (3(N^2+1) - 12r^2)/(2N(N^2+2)) has cell
  sum one and boundary slope -6/(N^2+2), equal to (1) at z = -1. HOLDS.
- Values (exact): Wilson minus geodesic is alpha = 1/6, so
  B_J = (m+2)(1 - 81^(-J))/12 in 4D. Differences: (100/243) 81^(-j) for SU(2),
  (20/81) 81^(-j) for U(1); sums 5/12 and 1/4. HOLDS.

### Item 3. U(1) kill test (8) -- hand check and an independent float route

Hand check of the chain, line by line.

- Reduction to row traces. For U(1) the neutral S' is zero: the cos/r
  weight of a normalised mean has zero first variation at flat links, and the
  flat neutral constraint Hessian is zero. So G'' = (1/2)Tr(X11 H'') +
  Tr(L Q'') + current. The geodesic action gives H'' = 0 on the regular
  branch, so B_J = T_N + C_N with C_N from Tr(L Q'') alone. The current is
  O(p^3) per site because lambda' = O(p^2) by (1) and the first variation of
  F_J'' is O(p) (it vanishes on the constant lift at every stage). HOLDS.
- Composite second variation. By the chain rule,
  Q_J'' = D^2Q_out[b',b'] Q_in(0) + Q_out(0) D^2Q_in[a,a]; the cross term and
  DQ_out[b''] vanish since all first variations of the weights vanish at flat
  links. Each D^2Q is minus the centred square of the first relative angle.
  The relative angle is (curl) x (strip area 3 t_nu in stage units), so its
  ratio to (z-1)v tends to 3n^2 t_nu/N^2, and rho_n = 9n^4/N^4
  (1/9 and 1/729 at N = 9, 1/9 at N = 3). HOLDS.
- Formulas (3) and (4) and the straight term: I rederived W, the lift, the
  identity g_mu conj(g_i) W_(i mu) = G(v_mu delta - v_mu v_i), the vanishing
  sum over mu, and the cancellation of the s x terms after the swap i <-> nu.
  HOLDS.
- (5): w_1 >= 2/3, 0 <= w_2 <= 2/3, -1/3 <= w_3 <= 0, sum w = sum w^2 = 1.
  Prefix two: 3w^2/2 - w - 1/2 is convex with values -1/2 and 0 at the ends of
  [-1/3, 0]. Fourth powers by Cauchy with 1 - w_3^2 >= 8/9. Abel summation
  with decreasing nonnegative weights. HOLDS.
- (6): w^3 - w^2 + b/27 = 0 follows from x(3-x)^2 = 2 - 2cos 3q. The
  coefficients of prod (1 - w_j z)^(-1) are complete symmetric polynomials;
  h_k(w_1, w_3) = (w_1^(k+1) - w_3^(k+1))/(w_1 - w_3) >= 0 since w_1 >= |w_3|;
  multiplying by the w_2 series keeps the sign. So d p_l/db <= 0 for l >= 3,
  p_1 and p_2 are constant, and the heat sum is a nonnegative combination of
  p_(e+k), e = 2, 4. HOLDS.
- Use of (5) and (6) at each digit. Inner digit: the outer window is constant
  on the three aliases and e^(-tx) decreases. Outer digit: the inner alias sum
  is (6) with e = 2, or e = 4 on the axis that carries |H_3(q)|^2 = 9w(q)^2.
  The factors are nonnegative, so the per-coordinate bounds multiply under the
  heat integral. Straight ratio in [-1/6, 0]; (1/3)(1 - 3/2) = -1/6. With
  sum over mu != nu of (1 - v_mu) = (d-1)^2 the loss per pair is
  (d-1)/(6d) = 1/8. Internal: per-coordinate factors 3/2, 3/2, 3/2 - s/2,
  3/2 - s/2, integral 57/16; D_nu >= 3 D_*; G v_nu = A_nu/D_nu <= 4/D_nu;
  loss 19/144. The N = 3 straight loss 3/32 is row 1868's exact ratio (check
  1879 F11). HOLDS.
- Arithmetic (exact, `weak-ladder-check-opus/exact_arith.py`): 57/16,
  19/144, C_3 >= -65/1296, C_9 >= -(82/81)(37/648), T_9 - T_3 = 20/6561,
  endpoints [-5748, 5585]/104976, inside (-1/18, 1/18). HOLDS.

Independent float route (GUIDE, not a proof step). Scripts in
`weak-ladder-check-opus/`, run serially under the lane guard (nice 10, one BLAS
thread, peak RSS below 140 MB).

- `trace_check.py`: enumerates the 633 ternary paths per bond, builds the
  composite row as the product of two actual stages (outer internal paths
  included), solves the flat constrained curl minimum per Bloch momentum by a
  pseudo-inverse on g-perp, and contracts with the enumerated weighted rows.
  It does not use D, W or the t formulas. Against the note's reduced
  expressions at 12 random k: physical trace for rows 1, 2 agrees to 1.2e-15;
  per-pair traces with a straight outer stage agree to 3.3e-15; the 12-pair
  sum agrees with (4) plus the straight term to 8.3e-15; weighted rows kill
  fine gradients to 1.6e-15.
- `composite_jet.py`: differentiates the actual nonlinear U(1) nine-block
  (unit inner means on every intermediate bond, then the unit outer mean) on
  the lift (1), in a truncated (t, eps) series. The jet over |z-1|^2 matches
  -(1/9)(outer-weighted row) - (1/729)(inner-weighted row) with relative error
  7e-4 at p = 0.04 and 4e-5 at p = 0.01 (order p^2). Both stages carry large
  shares in the test fields, so both weights are tested.
- `bulk.py`: midpoint grids L = 8, 16, 24 (converged to 6 digits; a direct
  enumeration grid at L = 4, 8 agrees). C_3 = -0.0099698059,
  C_9 = -0.0125304886 (inner stage -1.9e-5), b_0^U(1) = 0.2369437744,
  b_1^U(1) = 0.0004876331. The b_0 value equals the neutral column of check
  1886's full bordered-determinant guide (0.2369437744) to 10 digits. That is a
  different data path, and it confirms the reduction and its sign at N = 3.
- Per-k bound scan on the L = 16 grid: straight ratio min -0.109 (N = 3, bound
  -1/8) and -0.129 (N = 9, bound -1/6), max below 0; internal ratio in
  [1.00, 2.37] (bound 57/16); D/D_* min 4.05 and 4.23 (bound 3) and 33.9 for
  the N = 9 inner digit (bound 9). `ineq_scan.py`: no violation of (5) or (6)
  on a grid.

Remarks, no change to any number.

- Clarity. The sentence "an outer gradient pairs to zero with the transverse
  multiplier" is true for the full coarse trace (all four coarse rows), not
  for each ordered pair. My first enumeration used the full outer stage with
  one nu on every intermediate direction and gave per-pair values different
  from the note. The physical operator (each intermediate row with its own nu)
  gives the note's value per k. Suggest: "summed over all coarse rows, the
  outer gradient part vanishes because the lift of a coarse gradient is a fine
  gradient and the weighted rows kill it".
- The bound D_nu >= 9 D_* for the N = 9 inner digit is stated but not used.
- Not done: a full bordered-determinant evaluation at N = 9, and a proved
  enclosure by a different method. The enclosure rests on the hand chain
  above, which I checked line by line.

Verdict item 3: HOLDS. The true value sits near 0.0005, so the window
[-1/16, 1/16] has a wide margin; the proved enclosure is loose but correct.

### Item 4. Exact finite formula (10) -- hand check

- B_J = -B(G_J) and G'' = (1/2)(log|det S|)'' = (1/2)Tr(X S^(2) - X S^(1) X S^(1)),
  so B(G_J) = L_N and b_1 = B_2 - B_1 = L_3 - L_9. HOLDS.
- Measure. Tree gauge gives a constant site factor. Normalised rows: at the
  constraint point Q_norm = Q_raw / r per row, so (1/2)log|det S_norm| =
  (1/2)log|det S_raw| - m sum log r_c, which is row 1868's raw form. The Im
  chart has unit density at the origin and its second derivative acts only off
  ker Q, so the bordered determinant does not depend on it. HOLDS.
- Jets. Cartan parity makes the saddle and multiplier odd in t, so t a and
  t lambda' are exact through t^2. The multiplier normalisation
  lambda = N^(d-1)(e_(j-1) - e_j)/N follows from backward minus forward slope
  = N^(1-d) lambda_j and the cell sum; it reduces to row 1868 (2) at N = 3.
  HOLDS.
- Ring rule. delta = b.b - 1 has no constant term and degree at most four, so
  the (1+delta)^(-1/2) series to delta^4 is exact in the ring. Row count
  3[(d-1)N^d + 1 + d]V is right. HOLDS.
- Scope. (10) is a specification. Nobody has evaluated it; it decides nothing.
  The enclosure budget numbers (width 1789/104976; B_2 window offsets
  0.734163, 0.814795, width 0.080632) are exact (`exact_arith.py`).

Verdict item 4: HOLDS.

### Other PROVED lines (arithmetic only)

The k = pi e_1 profile, cell sum, boundary slope and row responses -4/33,
-4/249, -12/83; the 5D quartic (2/3)3^j + (80/243)81^(-j); the K7 shift
800/(1053 x 81): all exact in `exact_arith.py`. I did not recheck the
two-axis path count by hand; `trace_check.py` covers it at generic k.

## Verdicts

| Item | Verdict |
|---|---|
| (1) composition, coupling-independent b_j | HOLDS |
| (2) quartic ladder, 100/243 and 20/81 times 81^(-j) | HOLDS |
| (3) U(1) b_1 in [-5748, 5585]/104976, inside [-1/16, 1/16] | HOLDS (hand chain checked; independent float b_1 = 0.00049) |
| (4) exact finite formula (10) for SU(2) b_1 | HOLDS (specification only, not evaluated) |

VERDICT: HOLDS -- all four PROVED items check line by line, and an independent path-enumeration float route puts the U(1) depth-one decrement at 0.00049, inside the proved interval (8), with one clarity remark on the outer-gradient sentence and no change to any number.
