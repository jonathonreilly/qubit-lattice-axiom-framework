# Check of row 1908: library/gap-cafail-link-astra62.md

Checker: Claude Opus 5.5 (this file). Source written by gpt-6.2-astra (Codex).
Status: COMPLETE. Nothing committed or pushed.

## Plan

1. Read the source file in full.
2. Read Proposition CA-FAIL (row 1072, library/gap-bridge-exercise-opus.md near L337)
   and its checks (rows 1074, 1075).
3. Read the constraint audit (row 1907) and the strong-edge criteria of rows
   1854, 1840, 1885, 1889 with their checks, as far as the source relies on them.
4. Check each PROVED claim:
   (a) whole vertex-block contraction does not imply all-pinnings strong mixing;
       the unweighted 8x8 test can pass inside the CA-FAIL slab.
   (b) the CA-FAIL obstruction beta > 2 I_3 and the bounds 1 < 2 I_3 < 6/5,
       with proved rational Bessel enclosures.
   (c) each of the three printed isotropic rules needs beta < 1.
   (d) the direct implication at beta < 2/9.
5. Give a verdict per claim, then one VERDICT line.

Scripts, if any: cafail-check-opus/ (exact rational arithmetic only).

## Sources read

- Source file, all 216 lines, at lane HEAD `b1f63cb1f`.
- CA-FAIL, `gap-bridge-exercise-opus.md` L337-L368, and check 1074,
  `gap-bridge-exercise-check-astra.md` L94-L164 (the corrected strong-mixing
  form and the FSS convention `J = beta`, threshold `2 I_3`).
- Corollary V1 and Lemma DC, `gap-vmf-lip.md` L120-L313, and their check
  `gap-vmf-lip-check-opus.md` (V1 HOLDS for all fields, DC HOLDS).
- Row 1840 GF2 and Lemmas 2L-W, 2L-J, 3L-W, 3L-J, `gap-strong-edge-neon.md`
  L120-L330 (prices, Pareto tables, certified edge `219/500`).
- Row 1854 sections 1-4 and 7, `gap-strong-bigblock-astra62.md` L36-L130,
  L236-L272 (nested rows, leaf, ceilings).
- Row 1885 section 2.1, `gap-band-carbon.md` L108-L180, and its leaf solver
  `carbon5/generate_and_verify_strong_edges.py` L230-L290.
- Constraint audit row 1907, `gap-constraint-audit-opus.md` A1-A3.

## (b) Slab obstruction at beta > 2 I_3, and 1 < 2 I_3 < 6/5

### (b1) Inequality (5), the FSS bound. HOLDS.

I re-derived each step by hand.

- Reflection step. The crossing kernel factors as stated. `exp(beta a.b)` is a
  positive-definite kernel (power series of Gram kernels). Cauchy-Schwarz gives
  `Z(h)^2 <= Z(h+) Z(h-)`. PROVED.
- Maximizer argument. With `h(0)=0`, `Z -> 0` as `||h||_inf -> infinity`
  (one bond difference grows, spin differences are at most 2, other factors
  are at most 1). Reflection through a nonzero bond makes the crossing bonds
  zero for both copies. Off the cut the counts add to twice the old count
  minus at least 2. So one copy has fewer nonzero bonds. Both copies are
  maximizers. PROVED.
- Second derivative. The first derivative at `t=0` is zero (maximum; also the
  spin flip). The second-order condition is
  `beta^2 E[(sum (s.u)(Lh))^2] - beta <h,Lh> <= 0`. This is the printed
  inequality. PROVED.
- Eigenmodes. For `Lh = lambda h`, the coefficient has second moment at most
  `1/(beta lambda)`. The torus Laplacian has eigenvalues `2 D(k)`. Parseval
  over four components gives `E|sbar|^2 >= 1 - (4/(beta V)) sum_{k!=0} 1/(2D)`.
  The limit is `1 - 2 I_3/beta`. PROVED.
- Riemann sum near zero. `1 - cos x >= 2x^2/pi^2` on `[-pi,pi]`. The shell
  count `(2j+1)^3 - (2j-1)^3 = 24 j^2 + 2` is exact. Each shell contributes at
  most a constant over `L`. The `O(delta + 1/L)` estimate holds. PROVED.

The normalization agrees with check 1074: one term per unoriented bond, and
`Re(T_x T_y^{-1}) = T_x . T_y` at pinned spatial links. So the FSS coupling
is `beta`.

### (b2) From (5) to the failure of (1). HOLDS.

- The Wilson conditional on the temporal links of the layer over a spatial
  cube, with both slices pinned to 1, depends only on the `(t,i)` faces of that
  layer. Its law is the 3D O(4) cube law with the rim spins as boundary data.
  This matches check 1074's corrected form. PROVED.
- The rim is at sup distance at least `r+1` from `e`. Telescoping (1) over the
  rim sites bounds the oscillation of the conditional mean of a component by
  `[(2r+3)^3 - (2r+1)^3] C e^{-m r}`. Spin flip gives zero unconditional mean.
  So each conditional mean is within this oscillation of zero. PROVED.
- The covariance with any `s_y` outside the cube has the same bound. The
  average gives `limsup_L E|sbar|^2 <= 4 osc(r)`, which tends to zero. This
  contradicts (5) for `beta > 2 I_3`. PROVED.

### (b3) Rational enclosure 3/2 < 3 I_3 < 9/5. HOLDS.

Identity: `D(k) = 3(1 - phi)`, so `3 I_3 = E[(1-phi)^{-1}]`. This is a
definition, not an import.

Lower bound, re-derived by hand:

- `1/(1-phi) = sum_{n<=9} phi^n + phi^10/(1-phi)`. Odd moments vanish by the
  shift by `(pi,pi,pi)`. The even part is `S`. The remainder is nonnegative.
- On `|k| <= sqrt 6`, `cos k_i >= 1 - k_i^2/2` gives `phi >= psi := 1 - |k|^2/6
  >= 0`. The map `phi -> phi^10/(1-phi)` increases on `[0,1)`. So the
  remainder integrand is at least `6 psi^10 / |k|^2`.
- Radial integration over the ball, with `(2 pi)^{-3}` normalization and
  `r = sqrt 6 t`, gives exactly `(3 sqrt 6/pi^2) int_0^1 (1-t^2)^10 dt`.
- The ball lies in the cube since `sqrt 6 < 3 < pi`.

Upper bound, re-derived by hand:

- Pairing `phi` with `-phi` gives `E[1/(1-phi^2)] = sum_n p_{2n}` by monotone
  convergence.
- `p_{2n} <= 2 E[phi^{2n}; phi >= 0]` by the same shift. On `phi >= 0`,
  `phi <= e^{phi-1}`. Dropping the indicator and factoring gives
  `p_{2n} <= 2 J_n^3`. Here `J_n = e^{-a} I_0(a)`, `a = 2n/3`, is the modified
  Bessel factor.
- `1 - cos t >= 4t^2/pi^2` on `[0, pi/2]` (concavity of sine on `[0,pi/4]`)
  and `>= 1` on `[pi/2, pi]`. The Gaussian extension gives
  `J_n <= sqrt(3 pi/(32 n)) + e^{-2n/3}/2`.
- `sqrt(n) e^{-2n/3}` decreases for `n > 3/4`. At `n = 5`, `e^{10/3} > 24 >
  10 sqrt 5`. So `J_n < 3/(5 sqrt n)` for `n >= 5`.
- `sum_{n>=5} n^{-3/2} <= int_4^inf t^{-3/2} dt = 1`.

Exact arithmetic: `cafail-check-opus/watson_exact.py`, run with
`python3 -I`. All 21 checks PASS. It confirms every rational in the source:
the walk counts `1, 6, 90, 1860, 44730` (two formulas agree to `n = 12`),
`S = 2187882/1679616` in `(651/500, 131/100)`, `262144/969969 > 27/100`,
`(22/9)^2 < 6`, `(22/7)^2 < 10`, `651/500 + (11/15)(27/100) = 3/2` exactly,
`3 pi/32 < 121/400`, the exponential partial sum `> 24`, and
`131/100 + 54/125 < 9/5`.

The lower-bound margin is zero in the rationals. The strict inequality comes
only from `S > 651/500`, `262144/969969 > 27/100` and `3 sqrt6/pi^2 > 11/15`.
Each of these is strict. So the bound is strict, but tight.

Independent data paths, not the source's derivation:

- Lower bound. Exact partial sums `S_N = sum_{n<=N} p_{2n}` are lower bounds
  for `3 I_3` (nonnegative remainder only). The script finds `S_811 > 3/2`
  exactly. This does not use the ball estimate.
- Upper bound. The weaker bound `1 - cos t >= 2t^2/pi^2` on all of `[0,pi]`
  gives `J_n <= sqrt(3 pi/(16 n))` for every `n >= 1`. With exact `S_100` and
  tail `2 (3pi/16)^{3/2} (2/sqrt 100) < 0.184`, the script proves
  `3 I_3 < 9/5` exactly. This does not use the `n >= 5` exponential step.
- The source's bound `p_{2n} < 54/(125 n^{3/2})` holds exactly for every
  `5 <= n <= 300` on the walk counts.
- Float guide: Watson's value `3 I_3 = 1.51639...` gives `2 I_3 = 1.0109...`,
  inside `(1, 6/5)`.

**Verdict (b): HOLDS.** The obstruction `beta > 2 I_3` and the enclosure
`1 < 2 I_3 < 6/5` are PROVED by hand. Two separate exact data paths confirm
the enclosure.

## (a) Whole vertex-block contraction does not imply all-pinnings strong mixing

### (a1) Section 1: the two quantifiers. HOLDS.

- Weighted contraction from (2). This is the averaged block update with the
  telescoped single-link changes. It is the argument of row 1840 Theorem R-W(a).
  PROVED.
- The restriction example. Gauge invariance at the vertex `(x,0)` of `Q` makes
  `U_e` Haar for every exterior. With `D = {e}`, all other links `1`, and
  `j = -1`, the six faces at `e` give `exp(6 beta Re U_e)` and
  `exp(4 beta Re U_e)`. I re-derived both. The mean of `Re U_e` increases
  strictly in the field. PROVED. It shows only that the block response does
  not restrict to sub-volumes. It does not by itself contradict (1).
- Clipped premise implies (1). With `v'_i = v_i exp(-t d(e,i))`, a block of
  range `R` has `r(v') <= e^{tR} e^{-t d(e,j)} r(v)`. So `q' = q e^{tR} < 1`
  for small `t`. One averaged update of the two stationary laws gives
  `W <= (1-kappa) W + C_0 e^{-t d}/b` with `kappa = (1-q') min n_j / b`.
  The number `b` cancels. PROVED at hand-sketch level.

### (a2) Section 2: the plaquette model. HOLDS.

I re-derived the structure of the block conditional.

- Each spatial copy at time 0 or 1 lies in one active face only. If `T_x` is
  in `B(Q)`, an endpoint of `T_x` is in `Q`. So each bond from `x` has a free
  copy at that endpoint. A face with both copies fixed has both temporals fixed.
  Integration of a free copy gives `z_beta` for both signs `sigma`. Hence the
  free temporals are i.i.d. Haar for every exterior. PROVED.
- A pair with one free copy has law `nu_M`, `M` a signed product of the other
  three links, `|M| = 1`. With two free copies: Haar, then `nu_M`. PROVED.
- Coupling at any finite `beta`. `nu_M >= e^{-2 beta}` Haar since
  `z_beta <= e^beta`. The residual is a left translate of a fixed law, so its
  cost is `d(M,M')`. So `c = 1 - e^{-2 beta} < 1`. PROVED.
- Weighted test (2). A spatial input moves only its partner copy (ratio `c`;
  partner and input have the same cover count). A temporal input `T_y` moves at
  most one output on each of six bonds. With temporal weight
  `24 n_max/n_min`, its ratio is at most `c/2`. So `q = max(c, 1/2)` works.
  `q = c` also works. PROVED.
- Unweighted `8x8` test at `beta = 6/5`. Corollary V1 with `F = beta M`
  gives `W_1(nu_M, nu_M') <= (beta/4) d(M,M') <= (3/10) d`. The check
  (`gap-vmf-lip-check-opus.md`) has V1 HOLDS for every field. The count of
  affected outputs is one per bond `yz` with `z` in the projection `X` and `y`
  outside `X`. I re-derived the table: `2N^2 + 4N = 160` and `4N + 2 = 34`,
  with `2` and `N + 1 = 9` time translates. So `n_T = 3(128 + 72) = 600` and
  the sum is `3(320 + 306) = 1878`. The ratio is
  `(3/10)(1878/600) = 939/1000 < 1`. PROVED.
- Independent data path: `cafail-check-opus/cover_count.py` enumerates every
  translate and orientation of the `8x8` block on tori with all periods 10 and
  11. It reads `n_T = 600`, affected outputs `1878`, ratio `939/1000`. For a
  spatial input it reads `n_A = n_H = 600` and 313 blocks that hold the
  partner but not the input. So the spatial ratio is `(3/10)(313/600) < 3/10`.
  PASS.
- This is the outer test of row 1840 (`sum R_j^a <= 600 alpha_0`,
  `alpha_0 < 1`) with the exact block law in place of the GF2 majorant. The
  source says so (L98). The claim that Neon's unweighted cover contracts in this
  model is therefore correct. The claim is not that GF2 certifies it.
- Pinned slab. With signs `+1` and spatial links at times 0 and 1 pinned to 1,
  (3) is `exp(beta sum T_x . T_y)`. This is the CA-FAIL slab law of the
  isotropic action. By (b), (1) fails at `beta = 6/5 > 2 I_3`. PROVED.
- Strictly positive strengths. The faces with `T_x` of the active layer are the
  six active faces. So new faces of strength `eps beta` leave the slab law
  unchanged. The block responses move by `o(1)` uniformly by compactness, a
  finite list of local patterns and the arc-length bound. The argument is
  correct. It is written at sketch level with no explicit `eps`. ARGUED
  standard; I accept it as PROVED at that level.

The model has unequal plaquette couplings (zero or `eps beta` away from the
active layer). The source states this limit (L102). It does not claim a
counterexample for the homogeneous isotropic action.

**Verdict (a): HOLDS.** The construction is exact. The unweighted `8x8` ratio
`939/1000` is confirmed by hand and by full enumeration.

## (c) Each of the three printed isotropic rules needs beta < 1

The three rules are: row 1840 GF2 (sub-blocks of one, two or three links in
one plaquette, Lyapunov vector); row 1854 nested square rows with one-link
updates; row 1885 nested square rows with `V_4` corner pairs.

### (c1) Row 1840, GF2. HOLDS.

- Forest. Every component has at most one outer vertex, so the forest degree
  sum over `Q` is at most `2|Q| - (number of components) < 2|Q|`. Some vertex
  `z` of `Q` has forest degree at most one. All eight links at `z` lie in
  `B(Q)`. So seven free links `S` exist at `z`. PROVED.
- Each `u` in `S` has at least five perpendicular `i` in `S`. Each pair spans one
  corner face at `z`, which lies in `P(B(Q))`, so `inc(i,u) >= 1`. The face
  `p_c` of a pair or triple holds at most two links at `z`. So at least four of
  these `i` lie outside `p_c`, hence outside `c`. PROVED.
- Prices at those `i`, read from L182-L192 of row 1840. Singleton:
  `inc (beta/4) v_u`. Pair, `i` outside `p_c`: every element of `S_2` has first
  entry `beta a_11(0,q_2)`, and `a_11(0,q_2) >= a(0) c_mid >= 1/4`. Triple:
  `s_3 = beta a_11^(3)` at `r_{1,-} = 0`, so `k_min = 0` and
  `s_3 >= beta/4`. The row's own `s_3 = 687/6250 > (219/500)/4` agrees. The
  pair and triple formulas sum over the outputs, so several outputs add.
  PROVED.
- Summing (GF2) over `S` and keeping only these terms gives
  `sum v >= 7 + 4x sum v`. So `x < 1/4`, that is `beta < 1`. PROVED.

### (c2) Rows 1854 and 1885, the axial leaf. HOLDS.

- Leaf geometry. Row 1854 L46-L55 puts the four normals, the parent rungs, the
  outward rungs on the missing side and two outward axial end spokes in the
  last row. Row 1885 uses the same rows (Lemma 2.1) and its solver builds the
  same free set (`front_spokes`, `front_rungs` minus the pin,
  `outer_rungs_leaf`). So the leaf has `6N + 2` links before its one pin.
- Independent data path: `cafail-check-opus/leaf_graph.py` builds the leaf from
  4D coordinates and plaquette incidence for `N = 2, 3, 4, 8, 16`. It confirms
  a 6-regular contact graph, `18N` contacts and `6N + 1` vertices after the pin.
  It also confirms that each `V_4` pair face meets the leaf only in its pair, and
  that `16N` contacts survive the deletion of the `2N` paired contacts. PASS.
- Dominance. In row 1885, a contact into a singleton output costs `x`. A contact
  into a paired output costs `c_self` on the output and `c_cross >= 0` on its
  partner. By (2.2)-(2.3), `a_11(0,q_2) >= 2/8`, so `c_self >= beta/4 = x`. The
  solver (`kick_exact`, L235-L252) builds exactly these columns, with the
  partner contact deleted. So `L >= x A` entry by entry. PROVED.
- Necessity. The solver asserts a positive `u >= 1 + L u` (L282-L286). This
  forces `max_i (Lu)_i/u_i < 1`, so `rho(L) < 1`. Row 1854 needs the same
  convergent leaf elimination (section 1, last paragraph; section 2 leaf
  checks). For nonnegative matrices `rho(L) >= x rho(A)`. The constant-vector
  Rayleigh quotient gives `rho(A) >= 2|E|/|V|`. PROVED.
- Bounds. Row 1885: `rho(A) >= 32N/(6N + 1)`, so
  `beta < (6N + 1)/(8N)`: `25/32` at `N = 4`, `49/64` at `N = 8`, limit `3/4`.
  Row 1854 (all `18N` contacts): `beta < (6N + 1)/(9N)`. This matches row 1854
  section 7 (L262-L270). The script confirms both fractions exactly.
- Each bound is at most `13/16 < 1` for `N >= 2`.

The CITED sharper values for row 1854 (`b_hi = 125531150839/250000000000`,
and `13/25`) agree with row 1907 A2 and check 1865. I did not re-check them.

**Verdict (c): HOLDS.** Each rule's own nonnegative coefficients give
`beta < 1`: GF2 gives `beta < 1`, row 1854 gives `beta < (6N+1)/(9N)` and
row 1885 gives `beta < (6N+1)/(8N)`. All certified edges on file
(`219/500`, `12/25`, `5041/10000`, `b_*`) lie below these bounds.

## (d) Direct implication at beta < 2/9

- One-link prices. Corollary V1 gives `C_{ij} = x inc(i,j)`. A link has six
  faces with three other links each. So every row sum is at most
  `18x = 9 beta/2 < 1` for `beta < 2/9`, in every free set and for every pin.
  PROVED.
- Path length. One shared face moves the sup distance between link midpoints by
  at most 1 (parallel links: 1; perpendicular links: 1/2). So the graph
  distance is at least `ceil(d)`. PROVED.
- Constant. Lemma DC as printed compares a Gibbs law on `Lambda = D + {j}` with a
  law that has the Gibbs kernels off `{j}`. Applied to `eta` and `eta'`
  separately, with the triangle inequality, it gives
  `|gamma^eta f - gamma^eta' f| <= 4 sum_{k >= ceil(d)} alpha^k`. The printed
  constant 2 needs the Föllmer comparison form with a discrepancy vector
  `b_k`, which is not the cited statement. The constant in (1) is free. So the
  conclusion is unchanged.

**Verdict (d): HOLDS WITH CORRECTION.** Replace the factor 2 by 4 (or cite a
comparison theorem with a discrepancy vector). The implication (1) at
`beta < 2/9` stands.

## Other points

- Labels. The source marks section 3 PROVED. It is a full hand proof of the FSS
  bound on even periodic cubes. I re-derived it. It is not Lean-checked. Only
  its rational arithmetic is machine-checked here. This upgrades row 1907 A1
  item (ii) to a hand proof; the source does not claim more.
- The source's own ladder note keeps the open question open: a cap for every
  planar estimate of the homogeneous isotropic action. I agree. The
  counterexample needs unequal couplings.
- The lower bound `3 I_3 > 3/2` has zero rational margin before the strict
  steps. Any future edit to those rationals must keep each strict step.

## Summary table

| Claim | Verdict | Label after check |
|---|---|---|
| (a) whole-block contraction does not imply (1); unweighted `8x8` test passes in the slab model | HOLDS | PROVED |
| (b) obstruction at `beta > 2 I_3`; `1 < 2 I_3 < 6/5` | HOLDS | PROVED (hand; exact arithmetic) |
| (c) each of the three printed rules needs `beta < 1` | HOLDS | PROVED |
| (d) (1) at `beta < 2/9` | HOLDS WITH CORRECTION (constant 2 to 4) | PROVED |

Scripts, all run with `python3 -I`, exact integers and Fractions:
`cafail-check-opus/watson_exact.py` (21 checks PASS),
`cafail-check-opus/cover_count.py` (periods 10 and 11 PASS),
`cafail-check-opus/leaf_graph.py` (five sizes PASS).

VERDICT: HOLDS WITH CORRECTION - claims (a), (b) and (c) hold on a full hand re-derivation with independent exact checks (Watson enclosure 3/2 < 3 I_3 < 9/5 by two data paths, the 8x8 count 1878/600 by enumeration, the 6N+1-vertex leaf by geometry), and (d) holds after the comparison constant 2 is replaced by 4, which leaves the implication at beta < 2/9 unchanged.
