# FINISH row 2323: check of row 2320 (pinned flat push, quadratic form, two-cut extension)

Status: complete (2026-12-06).

Checker: Claude Opus 5.5 (laptop subagent). Object: library/cmtem-october-vacuum.md (row 2320, Codex).
October source: own blobless clone of yang-mills-group/OpenAI-YM-20261028 at 3456e5e75cf8d4cd558955a5c7638fba2d68f464,
in the scratch folder `oct/`. Row 2320's scripts were not opened or run.

## 1. Rejection criteria for the scalar diagnostic (fixed before any computation)

Model. Real nearest-neighbour scalar on a 4D periodic box (sides n_0..n_3), H = m^2 + sum over bonds (x_i-x_j)^2 terms,
two copies. Cut direction 0 (a short side, length n_0 = L even). Cut 1 = bonds from layer L-1 to layer 0;
cut 2 = bonds from layer L/2-1 to layer L/2. Swap at a cut: a cut bond from copy a joins copy 1-a.
Corners H_00, H_10, H_01, H_11; interpolation H(s,t) = bilinear combination of the four.
Measure: dx/sqrt(2 pi) per orthonormal coordinate, so log integral = -(1/2) log det (massive) and
-(1/2) log det' on the orthogonal complement of the kernel (massless, "mean-zero per component").

Reject the corresponding claim if any of these occurs (tolerance 1e-9 relative unless exact):
- R1 (corner identification): sorted spectrum of H_11 differs from H_00, or H_10 from H_01, or H_10 from
  the doubled torus (2L x n_1 x n_2 x n_3) computed by an independent Fourier formula, or H_00 from two copies of the
  Fourier spectrum of the single box.
- R2 (additivity): H_11 - H_10 - H_01 + H_00 is not exactly the zero matrix (integer arithmetic).
- R3 (floor): some grid point (s,t) has lambda_min(H(s,t)) < m^2 or lambda_max > m^2 + 16.
- R4 (nullity, m^2 = 0): corner nullities differ from (2,1,1,2) for (00,10,01,11) or an interior grid point
  has nullity different from 1.
- R5 (interpolation formula): the direct mixed log-det M = ld(11)-ld(10)-ld(01)+ld(00) differs from the Fourier
  value 4 ld(B) - 2 ld(B doubled), or from a Gauss-Legendre quadrature of -int int tr(H^-1 X H^-1 Y) ds dt.
- R6 (decay): |M| exceeds the walk bound (1/2)... stated in section 6 with the computed chi, R=1, separation k_d.
- R7 (multipliers): a factor c per site changes M or the directional difference ld-integral(10)-ld-integral(00)
  by anything but 0; a factor c per connected torus does not change M by 2 log c and the directional difference
  by -log c.
- R8 (zero-mode measure, m^2 = 0): pinning one site per connected component does not change each corner's log
  integral by +(1/2) log V_component relative to the mean-zero measure (cofactor identity), and hence M's
  log integral by (1/2)(2 log V + 2 log V - 2 log 2V) = log(V/2) ... (V = sites of one box).

What a failure would invalidate. R1/R2: the identification of the four corners and the exact cancellation that
the two-cut extension needs. R3: the claim that an interpolation keeps the uniform floor. R4/R8: any measure
normalization that silently drops or adds zero modes; then a torus-count factor could be mistaken for a bulk term.
R5: the formula expressing the mixed difference as a covariance between cut neighbourhoods. R6: the decay
statement. R7: the ability of the bookkeeping to tell a bulk (per-site) factor from an orbit (per-torus) factor.
A pass tests signs and normalization only; no floating-point number is a proof step.

## 2. Labels and sources

Labels: PROVED (complete written proof here), CHECKED (by whom), ARGUED, GUESSED, CITED (file:line at the pin).
"Re-derived" means I redid the row's argument step by step; it is a check, not an independent derivation.
Paths are relative to the pinned release. All line numbers were read in my own clone.

Primary declarations used (CITED):
- `YM/RG/Block.lean:21-25` `StepData c f` (cubic `Side`s only, `sizes : f = c * L`); `:36-45` `frames`, `connector`
  (frame indexed by the coarse site `x` and its tag `t x`); `:49-51` `likelihood`; `:53-58` `penaltyWeight`,
  `penaltyZ`; `:68-72` `noise`, `density`; `:77-79` `push`; `:123-136` `chosen` (tag sum 1);
  `:146-155` `noise_mass`; `:203-208` `isKernel` (needs only `Branches`, any real beta).
- `YM/RG/Patch.lean:51` radius h=(J+3)L; `:87-96` patch weight; `:100` `FrameTag = Points x Order`;
  `:105-129` `via`, `usesMin`, `score`, `minimizing`; `:148-155` `frameMass`, `frame`; `:159-180` `bondCost`,
  `usesBest`, `predict`, `predictorMass`; `:182-186` `Branches` (quantifies over `CoverConfig`, no side).
- `YM/RG/History.lean:64-73` `Calendar` (one `kernel` for all levels); `:88-91` `op m p` (patch
  `(block m, J(m+1))`, same kernel); `:97-110` `Fits` incl. `mesh : Gentle` and `stepSlow`; `:120-128`
  `BlockControl.branches`; `:213-249` `Conv`, `Transfer`, `Selected`.
- `Construction.lean:15-16` `constructed`: for every `b>0` a witness with `kernel.penalty = b`.
- `YM/Wilson/Law.lean:29,55,58` `energy` (one face per positive axis pair), `prior` (product probability
  Haar), `bare = exp(-beta*energy)`. `YM/Gauge/MatrixGroup.lean:112` `price = 1 - Re tr/repDim`.
- `YM/Lattice/Path.lean:224-225` `expandAt b U e = U(wrap e.1 + b, e.2)`; `YM/Lattice/Box.lean:33-44` routes.
- `YM/Lattice/Scale.lean:28-34,129-130` `Schedule` (block odd, >=3), `Gentle`.
- `YM/PREC/FrameResponse.lean:57-68` `tau`, `adjusted`, `fixRoot`, `mean`, `probe`; `:92-96` `root_gradient`
  (a Lean theorem: probe o d0 = d0 o centered); `:101-105` `differentiates` is a *definition of a Prop*,
  not a theorem. The file header (`:3-9`) says these lemmas "do not linearize the physical resolution".
- `YM/Push/SECTOR_MEASURE/Gauges.lean:26-36` `choice_gauge` (any cubic sides); `YM/Branch/Transport.lean:111`
  `frame_gauged` and `YM/Branch/Predict.lean:54` `bond_gauge` (patch level, on `CoverConfig`, any gauge
  `Cover -> G`).
- `YM/SectorNext/VACUUM_NORMALIZATION/Factors.lean:33-36` `bonds_nt` (free links = 3 f^4 + c^4 for every
  forest); `Stripped.lean:69-79`, `Composition.lean:27-35` (`flat_density`, `reveal`; scheduled reps only).
- `YM/RG/Push.lean:37-43` `push_integral` (coarse mass preservation).

The release was not rebuilt. "Lean theorem in the release" means a declaration with a proof in the source;
its compilation was not replayed by me.

## 3. The physical push (row 2320, identity (1))

Notation as in the brief: m=N-1, b=block(m), J=clock.J(N), l=r d_m, D=bl, kappa = kernel.penalty,
beta = C.path.beta N p N. Patch P=(b,J,...) is `(clock.op m p).patch`; by `History.lean:88-91` it does not
depend on p, and `kernel` is the calendar's single kernel. By `Construction.lean:15-16` kappa can be fixed
first. So kappa, b, J do not depend on the target period. CITED.

**PROVED (identity at both auxiliary sides).** Let c in {l, 2l}, f=cb. `StepData c f` needs only
`patch`, `kernel` and `sizes : f = c*b` (`Block.lean:21-25`); take `sizes` by arithmetic. `Branches` for this
patch is `(C.path.levels.blocks m p).branches` (`History.lean:120-121`); `Branches` quantifies only over
`CoverConfig` and patch connectors (`Patch.lean:182-186`), so it carries no side. Then `isKernel` holds for
every real beta (`Block.lean:203-208`). Unfolding `push` (`:77-79`), `density` (`:71-72`), `noise` (`:68-69`)
and `bare` (`Law.lean:58`) at V=1, with `V b * (Q b)^-1 = q_e^-1` and `|Edge (Site c)| = 4c^4`:

    push_beta(bare_beta)(1) = z^(-4c^4) int dprior(U) sum_t L_t(U) exp[-beta(E(U) + kappa sum_e p(q_e(U,t)^-1))],

with z = int exp(-beta kappa p) dHaar = `penaltyZ`. This is literally the brief's formula with V=c^4. The
same beta enters `bare` and the noise; this matches `Transfer` for the first step, where the push coupling is
`beta N p (m+1) = beta N p N` (`History.lean:225`). Positivity and finiteness: `density_positive`,
`density_bound`, `bare_pos`. `push_slice` (`Push.lean:16-24`) makes the value at the single point V=1 an
integral of a bounded measurable function. Nothing here uses `Fits`, a `Rep`, or the scheduled side.
The side l is the scheduled side `side(m,0)` but the coupling is the period-p one; no scheduled rep is used.

**PROVED (same frame tag on all incident bonds).** `frames U t x` depends on the coarse site x only through
`expandAt (embed x) U` and `t x` (`Block.lean:36-37`); `connector U t e` uses `frames U t e.1` and
`frames U t (e.1 + step e.2)` (`:39-42`). So the one tag `t x` serves all eight bonds at x. The bond tag
`t.2 e` enters only `predict` and `predictorMass` of that bond (`:44-45,49-51`). CITED + PROVED by reading.

**PROVED (B_j by periodic lift).** For periods (n_0,...,n_3), each a multiple of b, let U be a link field on
the rectangle, U~(e) = U(e mod n) its periodic lift on Z^4, and (shift_y U~)(e) = U~(e.1 + y, e.2). Define
frames(x) = P.frame kappa (shift_{b x~} U~) (t x), connectors, `prediction`, `likelihood`, `noise`,
`density` and `push` by the same formulas, x~ any lift of the coarse site x. The choice of lift does not
matter: two lifts of x differ by multiples of the coarse periods n_i/b, so the fine shifts differ by
multiples of n_i, under which U~ is invariant. On a cube, `expandAt (embed x) U` equals
shift_{b lift(x)} U~, since `wrap(e.1) + embed x = wrap(e.1 + b lift x)` (`Subdivision.lean:29`,
`Path.lean:224-225`). So the cube restriction is the release kernel exactly, and every patch-level fact
(`frameMass_sum`, `predictorMass_sum`, `frame_gauged`, `bond_gauge`, measurability) transfers verbatim, since
those are statements about `CoverConfig`. `chosen` and `noise_mass` hold with the same proofs (they are
products over sites and bonds). The release itself has no rectangle `Config`; the rectangle object is a
definition made here, not a primary declaration.

**PROVED (measure after gauge fixing; no torus factor).** Use the block tree: inside the centred block of a
root, the parent of a non-root moves the first nonzero centred coordinate one step toward 0. Each block has
b^4-1 trunks, trunks stay inside blocks, and the tree is invariant under block translations (Lean check for
b=3 in section 8; general b: the parent strictly decreases the l1 distance to the root, and the bond {x,par x}
determines x as its endpoint farther from the root). For fixed trunk links let g(x) be the transport along
the tree from the root of x's block to x, g(root)=1. The map on free links U_e -> g(x)^-1 U_e g(y) is a
product of left and right translations for fixed trunks, so it preserves product Haar; the integrand is
invariant under gauges equal to 1 at all roots because `bare` is gauge invariant (`Law.lean:68`) and
`choice_gauge` gives invariant likelihood and prediction changed by `g o embed = 1` (`Gauges.lean:26-36`;
on B_j the same proof from `frame_gauged`, `bond_gauge`). Fubini integrates the trunk variables to 1
(probability Haar). Hence

    e^Q = z^(-4c^4) int prod_{free} dHaar sum_t L_t exp(-beta S_t)   at trunks = 1,

with Jacobian exactly 1 and no factor per torus or per root. The remaining symmetry (one constant g on the
whole torus) acts by simultaneous conjugation on free links; it is kept inside the integral and never
quotiented, so it contributes no factor. Free links per block: 4b^4-(b^4-1) = 3b^4+1, total
n_c=(3b^4+1)c^4, which is the release theorem `bonds_nt` (`Factors.lean:33-36`) for cubes. CITED + PROVED.

**Verdict (physical push).** Identity (1) holds at c=l and c=2l as an unfolding of release definitions at
V=1, for the period-p target beta, with the witness's own patch, branch proof and kernel. It extends to every
B_j by periodic lift, with cube restrictions equal to the release kernel. The tag commitment, the gauge-fixed
measure (product Haar on 3b^4+1 free links per coarse cell, Jacobian 1) and the absence of any torus-wide
factor all check. No failing step.

## 4. The linear map B at flat fine field (row 2320 (3)-(5))

**PROVED (independent derivation from the stationary equations).** Colours: A = sum_a a^a (i sigma_a), so
|A|^2 = -(1/2) tr A^2 and, for SU(2), p(exp A) = 1 - cos|A| = |A|^2/2 + O(|A|^4). Put U = exp(tA) on fine
links (lifted), h(x) = exp(t k_x) with k_0 = 0 (anchor `h center = 1`, `Patch.lean:121`). For a route of
order l from u+x to u+y, travel = exp(t T^l_xy + O(t^2)), where T^l_xy is the signed line integral (a negative
step reads U(x-e_i,i)^-1, `Path.lean` `Step.neg_read`). BCH corrections are O(t^2) inside the exponent and
change p only at order t^3. So the quadratic part of `score` (`Patch.lean:114-115`) is

    s_2(k) = (1/2) avg_x avg_y avg_l |k_x - k_y + T^l_xy|^2 .

Reversing a route of order l gives the route of the reversed order, a bijection of S_4, so
T_xy := avg_l T^l_xy is antisymmetric. Differentiating in k_x (x != 0):
d s_2/d k_x = (2/N^2)[N k_x - sum_y k_y + sum_y T_xy], N = |Points| = (2h+1)^4. The sum over all x of these
expressions is 0, so the x=0 equation also holds. Hence k_x - kbar = -avg_y T_xy and

    k_z = avg_y (T_0y - T_zy).                                                     (3')

The Hessian of s_2 in k on {k_0=0} is positive definite (s_2 = 0 at T=0 forces all k_x equal, hence 0),
so the implicit function theorem gives a smooth stationary frame near flat. At U=1 the selected minimizer is
h=1 and is unique on the anchored set; compactness of G^N and continuity of `score` (`Patch.lean:117`) force
the selected minimizer (unique by `Branches.frame_unique` while `usesMin` holds) to converge to 1 as U -> 1,
so it equals the IFT branch near flat. `usesMin` holds near flat (chords are 0 < `frame_cut` at U=1 and the
tests are finitely many continuous functions). For the predictor, `bondCost` (`:159`) has quadratic part
(1/2) sum_z w(z)|y_z - q|^2, minimized at q = sum_z w(z) y_z; `usesBest` holds near flat. The connector
(`Block.lean:39-42`) linearizes to y_z = k^u_z + sum_{j<b} A_i(u+z+j e_i) - k^v_z. So

    (BA)_e = sum_z w(z) [k^u_z + sum_{j<b} A_i(u+z+j e_i) - k^v_z],   e=(u,i), v=u+b e_i.      (4')

Near flat all tags give this prediction and their masses sum to 1, so the integrand is
z^(-4c^4) exp(-beta S) with S smooth there; the neighbourhood is pointwise, not uniform, which is all a
Hessian at one point needs.

**CHECKED by me against the primary formula.** In `FrameResponse.lean:57-68`, `tau u a = -avg_b avg_i
integralLink(u+a, route a b i) = -avg_y T_ay`, so k^u_z = tau(u,z) - tau(u,0) by (3'); `adjusted u 0 =
tau(u,0) - sum_b w(b) tau(u,b) = -sum_z w(z) k^u_z = fixRoot(u)`; and `probe = mean + d_coarse fixRoot`
equals (4') term by term. So my derivation and the release's candidate matrix agree. The release proves
only `root_gradient` (B d phi = phi(v) - phi(u), a Lean theorem in the release, `:92-96`); that B *is* the
derivative of the actual predictor is the unproved Prop `differentiates` (`:101-105`). The identification
rests on the hand derivation (row 2320's and, independently, mine above).

**PROVED (path form).** (3') makes k^u_z an average of line integrals over lifted paths u -> u+y -> u+z
(route 0->y, then reversed route z->y), each inside the patch box around u (routes stay in the bounding box
of their endpoints, `Box.lean:36-44`), length <= 12h. So each row of B is a convex average of line
integrals along lifted paths from u to v of length <= 24h+b, all inside sup-distance h+b of u.

**PROVED (Hessian (5)).** faceValue is a product of four links, log = (d_1 A)_p + O(A^2), so
E = (1/2)||d_1 A||^2 + O(A^3); p(q_e^-1) = (1/2)|(BA)_e|^2 + O(A^3). On the tree slice (trunks 0) the Hessian
of S at flat is H_c = I^*(d_1^* d_1 + kappa B^* B) I, and of beta S it is beta H_c. Colour acts diagonally:
H_c = H_c^(1) (x) 1_3. Matches row 2320 (5).

## 5. The quadratic form H_c: nulls, dimension, determinant, range, spectral bounds, rate

**PROVED (null directions and dimension).** On the full fine space, rooted gradients K phi = d phi
(phi = 0 on roots) are null for d_1 (d_1 d_0 = 0) and for B (`root_gradient`, or (4') directly:
B d phi(e) = phi(v) - phi(u) = 0). Constant site gauges have d phi = 0. Every fine field is uniquely
(tree projection) a rooted gradient plus a slice field (trunks 0): integrate A along the tree to get phi.
With the lower bound below, the slice carries no null vector, so null(H_full) = range K, of dimension
3(f^4 - c^4), and the slice has dimension 3(3b^4+1) per coarse cell. Constant fine one-forms (torus
holonomies) are not null: B sends A = const to b A_i. CHECKED by the Lean instance b=3 for the tree counts.

**PROVED (determinant and orbit Jacobian, (6)).** Order rows by trunks then free links. P=[K, I] is square
(3(f^4-c^4) + 3 n_c = 12 f^4). Its trunk block is K restricted to trunk rows, triangular in tree order with
diagonal +-1, and I has no trunk rows, so |det P| = 1. Schur complement of K^T K in P^T P gives
det(K^T K) det(I^T Pi I) = 1 with Pi the orthogonal projector off range K. Since H_full K = 0,
H_c = (Pi I)^T H_full (Pi I), so det H_c = det(I^T Pi I) det' H_full = det' H_full / det(K^T K) > 0.
The sign is positive because H_c is positive definite. A pseudodeterminant without det(K^T K) would miss
the orbit Jacobian; on the slice no such factor arises. Agrees with row 2320 (6).

**PROVED (periodization).** Let H~ be the operator on Z^4 built by the same rows on the repeated tree.
It commutes with translations by b Z^4. For any torus whose periods are multiples of b, the torus
operator is the periodization (H_torus)_{gh} = sum_n H~_{g~, h~ + n.period}: B on the torus is B~ composed with
the lift, and summing products of rows over torus bonds equals summing over all lifts of one index.
The (2D)-cover splits into 16 real character sectors (eta in {0,1}^4), H^eta = signed periodization,
H^0 = H_l (equal rows on D-periodic fields), all of dimension m_l = 3(3b^4+1) l^4.

**PROVED (range).** Rows of B read only links within sup-distance h+b of the root (section 4), so two links
in a common B row have coarse block coordinates differing by at most 2(J+4)+1 <= R := 2 ceil(rho/b)+4,
rho = 40(h+1). Plaquette rows connect adjacent blocks. So H~ has coarse range <= R. Row 2320's R is valid
(generous).

**Upper bound, independent derivation (PROVED).** d_1^* d_1 <= Delta_1 = d_0 d_0^* + d_1^* d_1, whose
symbol on Z^4 (and every periodization / character) is sum_i 4 sin^2(theta_i/2) <= 16. For B use the Schur
test ||B||^2 <= (max row l1-sum)(max column l1-sum). Each row is a convex average of path integrals of length
<= 24h+b, so its l1 sum is <= 24h+b. A route crosses each link at most once, so a path of section 4 crosses
a given link at most 5 times; the bonds whose rows can contain a given (lifted) link have roots within
sup-distance h+b, at most (2J+9)^4 roots, 4 bonds each; column sum <= 20(2J+9)^4. The same bounds hold for
periodizations (sum over lifts of one index). So

    H_c <= Lambda' := 16 + 20 kappa (24h+b)(2J+9)^4,       (24h + b <= 25(J+3) b).

This is a different route from row 2320 (which used 24 and 4 kappa rho^2 M); both are valid, Lambda' is
smaller: O(kappa b J^5) against O(kappa b^2 J^6).

**Lower bound (re-derived, same method as row 2320 (7) steps 2-4; PROVED).** For a slice field and a
forward fine bond g starting in the block of root u: the tree path u -> start(g), g, the tree path
end(g) -> its root, and (if g crosses into the block of v=u+b e_i) a reversed B-path of section 4 form a
closed lifted loop of length t <= 2(b-1)+1+2(b-1)+24h+b < rho. Tree integrals vanish on the slice. Sorting
the loop's steps by axis with adjacent swaps changes its integral by one signed plaquette per swap
(<= t^2 swaps); the sorted loop has zero integral (each axis run is a backtracking walk on a line); all
intermediate paths stay within sup-distance t of u. Averaging over B-paths and Cauchy-Schwarz:
|a_g - 1_cross (Ba)_e|^2 <= t^4 sum_{p in cube(u,rho)} |(d_1 a)_p|^2 (lifted plaquettes with multiplicity).
Each lifted anchor lies in at most M = (2 ceil(rho/b)+3)^4 cubes; each block has <= 4b^4 forward bonds and
b^3 crossings per positive coarse bond. Hence ||a||^2 <= 8 b^4 rho^4 M ||d_1 a||^2 + 2 b^3 ||Ba||^2 and

    H_c >= mu = 1/(8 b^4 rho^4 M + 2 b^3/kappa).

I checked each step, including the torus (multiplicity counted on the lift, so any periods that are
multiples of b, any character sector, any rectangle B_j, and the two-copy geometries of section 6).
This is not an independent derivation: it is the row's method redone.

**PROVED (the cubic winding bound (9)).** T = 1 - H/Lambda has spectrum in [0,q], q = 1 - mu/Lambda, in every
sector. tr (T^eta)^k is a sum over lifted walks of k steps with sign (-1)^{eta.n}, n the winding; each step
moves at most R coarse blocks, a nonzero winding needs coarse displacement >= l, so for kR < l all 16
traces coincide. Dimensions are equal, so the log Lambda terms cancel, and with k_0 = ceil(l/R)

    |D| <= (1/2) sum_{eta != 0} sum_{k >= k_0} m_l q^k / k <= (15/2) m_l chi q^{k_0} / k_0,   chi = Lambda/mu,

(0 <= tr T^k <= m_l q^k makes the trace difference at most m_l q^k, half of the row's 2 m_l q^k). Row 2320's
(9) is valid; mine is a factor 2 sharper.

**Independent second derivation of the cubic rate (PROVED, from section 6).** By the two-cut identity,
2 ld(B_j) - ld(B_{j+1}) = M_j/2 where ld = log det H_c and M_j is the mixed corner difference of section 6;
telescoping, 16 ld(B_0) - ld(B_4) = sum_{j=0}^3 2^{2-j} M_j, so |D| <= sum_j 2^{1-j}|M_j| <= 4 max_j |M_j|.
Section 6 bounds |M_j| by a Neumann-series covariance estimate, with no trace-of-walks or character
argument. It gives the same exponent order, exp(-(l/2 - 2w)/(R chi)) times polynomial factors.

**Audit of b, J, kappa (PROVED).** With h=(J+3)b, rho = 40(h+1) <= 40(J+4)b, ceil(rho/b) <= 40J+134 (b>=3):
R <= 80J+272, M <= (80J+271)^4 <= 80^4 (J+4)^4,
mu^-1 <= 8*40^4*80^4 (J+4)^8 b^8 + 2 b^3/kappa,   Lambda' <= 16 + 500 kappa (J+3)(2J+9)^4 b
<= 16 + 12800 kappa (J+4)^5 b (since (2J+9)/(J+4) <= 9/4). So chi <= C(kappa) b^9 (J+4)^13 with
C(kappa) = (16 + 12800 kappa)(8.4e14 + 2/kappa) (using b, J+4 >= 1; C(1) ~ 1.1e19). Neither depends on beta, on the target period, or on the side.
kappa enters only through C(kappa), which is finite for each fixed kappa > 0 and blows up as kappa -> 0 or
infinity. On the trajectory: `Gentle` (`Scale.lean:129-130`, `Fits.mesh`) gives log b_{N-1}/log d_{N-1} -> 0,
so b = l^{o(1)} at fixed r; `stepSlow` gives J(N) <= J(0)+N and `block >= 3` gives d_{N-1} >= 3^{N-1}, so
J(N) <= J(0)+1+log_3 l. Therefore l/(R chi) >= l^{1-o(1)}, which dominates
log(#slice coordinates on the (2D) torus) = log(3(3b^4+1)(2l)^4) = O(log l). Hence for every 0<eps<1,
eventually |D| <= exp(-l^{1-eps}), uniformly in the target period. The bound is not a fixed-mesh floor: mu
and Lambda are explicit in (b,J,kappa). It is non-effective, since `Gentle` has no rate, and with
C(1) ~ 1e19 and R ~ 80J the tail starts only when l/log l exceeds roughly 1e21 b^9 (J+4)^14.

**Verdict (cubic determinant rate).** Survives. (1), (5), (6), (7), (9), (11) survive on the cube as stated,
with two harmless sharpenings (Lambda', the factor 2 in (9)). The one dependence that is not a primary
declaration is (5)'s identification of B with the derivative of the selected predictor (`differentiates` is
unproved in the release); it is supplied by two hand derivations that agree.

## 6. Extension: two copies of B_j with two separated cuts

Set-up. B_j has j coarse sides 2l and 4-j sides l (l = r d_{N-1} even, r a multiple of 4). Take the cut direction d=j
(short; any short direction works). Cut 1 lies between coarse layers l-1 and 0, cut 2 between l/2-1 and l/2
along d; both are block-aligned. Common product space Omega: fine links, site uniforms and bond uniforms of two copies,
each indexed by (copy, start site); product Haar times Lebesgue on [0,1] (row 2320's selection: the site
uniform picks the frame tag from `frameMass` in a fixed tag order; the bond uniform picks the bond tag from
`predictorMass` of the connector built from both endpoint frames). A_{s1 s2} is the sum of plaquette costs and
kappa times predicted-link costs when fine bonds and coarse bonds crossing cut k that start in copy a end in
copy a xor s_k.

**PROVED (corners).** A_00: two copies. A_10 and A_01: one torus B_j with direction d doubled (= B_{j+1}), read through the bijection "copy label flips when crossing the swapped cut". A_11: the relabelling
sigma = (flip copy labels of every variable whose start lies in coarse layers [0, l/2)) satisfies
A_11 = A_00 o sigma. sigma preserves the product measure, the root set, the tree (trunks lie inside blocks;
cuts are block-aligned) and the slice. CHECKED exactly in Lean for the gluing combinatorics on a ring of
length 8 (components (2,1,1,2) and `relabel`, section 8) and numerically on the scalar (R1, section 7).
So E e^{-beta A_11} = E e^{-beta A_00} = Z(B_j)^2 and E e^{-beta A_10} = E e^{-beta A_01} = Z(B_{j+1}), with the
same base reference (product Haar, z^(-4V) with V = 2|B_j| coarse sites in every corner).

**PROVED (halo).** A coarse-bond term at root u reads the patches at u and v = u+b e_i (radius h=(J+3)b),
the straight connectors, the two site uniforms and its bond uniform: everything within sup-distance h+b of
u, i.e. within J+5 coarse layers (with the block half-width). Plaquette terms read one layer. The tag
selection uses only these patches (`frameMass`, `eligible`, `facesum`, `axialCost`, `predictorMass` are
patch functions, `Patch.lean:131-180`). So a term depends on s_k only if its root lies within t_0 = J+6
coarse layers (circle distance along d, either copy) of cut k.

**PROVED (mixed identity).** If l/2 > 2 t_0 + 1 (i.e. l > 4J + 26), no term depends on both swaps. Each term
v then satisfies v_11 - v_10 - v_01 + v_00 = 0 pointwise on Omega, so
A_11 - A_10 - A_01 + A_00 = 0 identically on the common product space, shared tag uniforms included. On the
fine tail l >= 3^{N-2} r while J <= J(0)+N, so the condition holds eventually.

**PROVED (Hessian of every interpolation at flat).** Let A(s,t) be the bilinear interpolation; by the mixed
identity it equals A_00 + s(A_10-A_00) + t(A_01-A_00). Flat (all links 1) is a zero of every corner action,
each corner is smooth near flat (section 4), so in the common slice coordinates
H(s,t) = (1-s)(1-t)H_00 + s(1-t)H_10 + (1-s)t H_01 + st H_11 = H_00 + sX + tY, X = H_10-H_00, Y = H_01-H_00.
Each H_ab is a permutation conjugate of the slice Hessian of two copies of B_j or of one B_{j+1}; section 5's
bounds are local and hold on these geometries, so mu <= H_ab <= Lambda (same mu, Lambda; Lambda' also works).
A convex combination stays in [mu, Lambda]. In the circle metric along d that ignores the copy label,
every corner, hence every H(s,t), has range <= R.

**PROVED (quadratic covariance between the cuts).** With ld = log det, M := ld(H_11)-ld(H_10)-ld(H_01)+ld(H_00)
= int_0^1 int_0^1 d_s d_t ld H(s,t) ds dt = -int int tr(H^-1 X H^-1 Y) ds dt.
X is supported on S_1 = slice coordinates of links within w = 2t_0 coarse layers of cut 1 (rows of terms that
read across cut 1), Y on S_2 likewise. With T = 1 - H/Lambda in [0,q] of range R,
H^-1 = Lambda^-1 sum_k T^k, so |(H^-1)_{ij}| <= q^{k_d}/mu with k_d = ceil((l/2 - 2w)/R) for i in S_1, j in S_2.
Then |tr(H^-1 X H^-1 Y)| <= ||X|| ||Y|| ||P_2 H^-1 P_1||_HS^2 <= (Lambda-mu)^2 |S_1||S_2| q^{2k_d}/mu^2, so

    |M| <= chi^2 |S_1| |S_2| exp(-2 k_d / chi),   |S_k| <= 2 * 2w * (2l)^3 * 3(3b^4+1).

The Gaussian log integrals (orthonormal per-link units, the same n in all corners, all bulk constants
cancelling) differ by -M/2, and 2 log Z_quad(B_j) - log Z_quad(B_{j+1}) = -M/4. With section 5's audit,
2k_d/chi >= l^{1-o(1)} while log(chi^2 |S_1||S_2|) = O(log l), so the quadratic covariance decays fast enough
to pay both surface counts, and in fact any fixed power of l.

**Interacting direct definition (PROVED).** For each (s,t) in [0,1]^2, Z(s,t) = E exp(-beta A(s,t)) is a
finite positive integral of a bounded function on Omega, smooth in (s,t). With the mixed identity,
log Z_11 - log Z_10 - log Z_01 + log Z_00 = beta^2 int int Cov_{s,t}(A_10 - A_00, A_01 - A_00) ds dt,
and both observables are bounded by surface counts times max(2, 2 kappa). The interacting mixed difference
therefore keeps its direct definition. Its decay (a nonlinear covariance estimate under <.>_{s,t}) is the
separate open question and is not addressed here.

**Verdict (extension to separated cuts).** Survives at the quadratic level, with the explicit separation
condition l > 4J+26 for the mixed identity. Narrowest correct statement: on the fine tail, for each j=0..3,
the four corners are (two copies, B_{j+1}, B_{j+1}, two copies); A_11-A_10-A_01+A_00 = 0 on Omega; every
interpolation has flat Hessian in [mu, Lambda]; and the quadratic mixed log determinant is bounded by
chi^2 |S_1||S_2| exp(-2k_d/chi). Before the halos separate (l <= 4J+26) the mixed identity is not available
and the interpolation formula acquires the extra term -beta <A_11-A_10-A_01+A_00>.

**Remark on measures (PROVED).** If one used the unsliced fine field with an orthogonal pseudodeterminant,
the orbit Jacobian det(K^T K) (Dirichlet-at-roots Laplacian) also changes near each cut and would add its own
mixed term; (6) shows the slice already contains it. A quotient by the global conjugation group would add one
factor per connected torus, which the mixed difference sees as 2 log c (scalar control R7). The slice keeps
global conjugation inside the integral, so no such factor arises.

## 7. Scalar diagnostic (CHECKED by me, floating point; tests signs and normalization only)

Script `cmten-check-pinned-push/two_cut_scalar.py` (written for this row; row 2320's scripts were not opened),
output `two_cut_scalar.out`, resource log `two_cut_scalar.err`; quadrature refinement `quad_refine.py` /
`quad_refine.out`. Run with nice 10, one BLAS thread; peak resident memory 1.47 GB, 103 s.
Real-space matrices are assembled bond by bond from integer outer products; the reference spectra come from
an independent Fourier formula m^2 + sum_i (2 - 2cos(2 pi k_i/n_i)). Cut direction = axis 3, l = 4.

| criterion | result |
|---|---|
| R2 exact mixed identity, B_0..B_3 | max abs entry of L11-L10-L01+L00 = 0 (integer) in all four shapes |
| R1 corner spectra vs Fourier | max mismatch 4.8e-14 .. 1.7e-13 (two copies / doubled torus) |
| components (00,10,01,11) | (2,1,1,2) in every shape |
| R3 floor, m^2 = 1 | min/max eigenvalue over the grid (5x5 for B_0,B_1; 3x3 for B_2,B_3) = 1.000000000000 / 17.000000000000 |
| R5 mixed log det, direct vs Fourier | B_0: -0.351772535744 vs -0.351772535743; B_1: -0.640652208748 both; B_2: -1.184294675963 both; B_3: -2.215100076242 both |
| R5 quadrature of -intint tr(H^-1 X H^-1 Y) | B_0, 6 nodes: diff 2.5e-8 (*above the preset 1e-9*); 8 nodes 5.8e-11; 12 nodes 3.7e-12. B_1, 6 nodes: diff 2.6e-8 |
| R7 per-site factor c=1.7 | shift of mixed and of directional difference: 0 and 0 (all shapes) |
| R7 per-torus factor c=1.7 | shift of mixed 1.061256502124 = 2 log c; directional -0.530628251062 = -log c (all shapes) |
| R4 massless nullities | corners (2,1,1,2); interior points (0.5,0), (0,0.5), (0.5,0.5), (0.25,0.75), (1,0.5): nullity 1 each, first positive eigenvalue 0.38-1.0 |
| R8 pinning vs mean-zero, m^2 = 0 | every corner: pinned log integral = mean-zero + (1/2) sum log V_comp to 1e-12; mixed shift 4.852030263920 = log(256/2) (l^4 box) and 5.545177444479 vs 5.545177444480 = log(512/2) (8x4^3 box) |
| R6 decay (transverse 3^3, L = 4..48) | M from Fourier: m^2=1: -2.3e-1, -3.7e-3, -7.7e-5, -1.6e-6, -7.4e-10 at L=4,8,12,16,24 (then roundoff); m^2=0.25: -1.2 ... -3.8e-10 at L=48. All below the walk bound (very loose) |

Reading. R1-R5, R7, R8 pass. The one preset tolerance that failed was the 6-node quadrature (2.5e-8);
with 8 and 12 nodes the difference falls to 5.8e-11 and 3.7e-12, so this was quadrature error, not a
failure of the interpolation formula. I report it as a failed preset check followed by a convergence check.
The decay ratio between L=8 and L=16 at m^2=1 is exp(-7.71), i.e. 0.96 per unit of L, close to the
free-propagator rate 2 asinh(1/2) = 0.962 for two propagators across L/2: the covariance picture is
consistent. The sign: M < 0, so 2 log Z_quad(B) - log Z_quad(2B) = -M/4 > 0 for the massive scalar.
The massless control shows what the slice avoids: nullity jumps from 2 at the corners 00, 11 to 1 inside
the square, so no uniform floor exists and log det' is discontinuous; the measure choice then shifts the mixed
difference by log(V/2), a torus-count effect, not a bulk one. A per-site factor never moves the mixed or
directional differences; a per-torus factor moves them by 2 log c and -log c. A failed R7/R8 would have meant
that the bookkeeping cannot tell a bulk factor from an orbit factor, and a failed R3/R4 that the interpolation
argument of section 6 cannot rely on a uniform floor.

## 8. Lean kernel check (CHECKED by me on the Mac mini)

File `cmten-check-pinned-push/R2323.lean` (SHA-256 dc656c9ecf7d3adbd17029d72c41431871d4a9fa83215063bdb831475efb201a),
replayed in "/Volumes/SANDISK SSD/lean-replay/r2323" with Lean 4.36.0 (commit 611c117bfaf7), `lean -j1 -M 4000`,
memory_pressure 68% free before the run, exit 0, 0.96 s. Core Lean only; plain `decide` or proof terms; no
native_decide, no sorry. A first version had one statement without a `Decidable` instance and failed to
elaborate (its `#print axioms` showed sorryAx); I restated it as a Boolean check and reran. Content:
the b=3 block tree (`rootFixed`, `unitStep`, `reachesRoot` within 4 steps, `trunksDistinct`, `freeCount`
4*81-80 = 3*81+1); the ring-of-8 replica gluing (`components` = (2,1,1,2), `relabel`: the 11 gluing is the
00 gluing after flipping copies on [0,4)); `torusMixed`; general count cancellations `doubleSide`,
`bondCancel` 16*(4l^4) = 4(2l)^4, `sliceCancel` 16(3b^4+1)l^4 = (3b^4+1)(2l)^4. Verbatim output:

```text
'R2323.rootFixed' does not depend on any axioms
'R2323.unitStep' does not depend on any axioms
'R2323.reachesRoot' does not depend on any axioms
'R2323.trunksDistinct' does not depend on any axioms
'R2323.freeCount' does not depend on any axioms
'R2323.components' does not depend on any axioms
'R2323.relabel' does not depend on any axioms
'R2323.torusMixed' does not depend on any axioms
'R2323.doubleSide' depends on axioms: [propext]
'R2323.bondCancel' depends on axioms: [propext]
'R2323.sliceCancel' depends on axioms: [propext]
```

propext is the standard Lean axiom (from `rw`). The b=3 tree instance and the ring gluing are finite
instances supporting the general arguments in sections 3 and 6; the general statements are proved by hand.

## 9. Verdicts

| item | verdict | first failing step | narrowest valid statement |
|---|---|---|---|
| Physical push (1) at c=l, 2l | holds (PROVED by unfolding release definitions) | none | as row 2320 (1), any real beta, period-p target coupling, witness's own patch/branches/kernel |
| (1) on B_j | holds by periodic lift (PROVED); not a release object | none | cube restriction equals `StepData`; patch-level lemmas transfer verbatim |
| tag commitment, gauge-fixed measure, torus factors | hold (PROVED/CITED) | none | product Haar on (3b^4+1)c^4 free links, Jacobian 1, no per-torus or per-root factor |
| B map and (5) | holds (PROVED twice: row's and my stationary-equation derivation; matches `probe`) | none; but `differentiates` is not proved in the release | H_c = I^*(d_1^*d_1 + kappa B^*B)I at flat; pointwise neighbourhood only |
| nulls, dimension, (6), R | hold (PROVED) | none | nullity 3(f^4-c^4) on full space, 0 on slice, 3(3b^4+1) per cell, det H_c = det'H_full/det(K^TK) > 0 |
| mu, Lambda (7) | hold (mu re-derived by the row's method; Lambda' by an independent Fourier + Schur test) | none | mu as row; Lambda' = 16 + 20 kappa (24h+b)(2J+9)^4 is also valid and smaller |
| cubic determinant rate (9) | holds (PROVED; second derivation via the B_j chain) | none | |D| <= (15/2) m_l chi q^{ceil(l/R)}/ceil(l/R); eventually <= exp(-l^{1-eps}), uniform in the period; non-effective |
| (11) | holds as an exact identity (PROVED) | none | W_c positive, finite; Delta Q = D + I |
| two-cut extension, quadratic | holds (PROVED) for l > 4J+26 | the mixed identity needs disjoint halos | corners (2 copies, B_{j+1}, B_{j+1}, 2 copies); A_11-A_10-A_01+A_00 = 0 on Omega; flat Hessians in [mu, Lambda]; |M| <= chi^2 |S_1||S_2| e^{-2k_d/chi} |
| interacting log integrals | direct definitions hold (PROVED) | - | the nonlinear covariance (row 2320's I, and the interacting mixed term) is open and was not addressed |

Provenance of the verdict.
- Genuinely different derivations (mine): the linear map B from the stationary equations (section 4); the
  upper bound Lambda' (Fourier symbol of Delta_1 and the Schur test); the off-diagonal decay of H^-1 by the
  Neumann series and the Hilbert-Schmidt trace bound (section 6); the second derivation of the cubic rate
  through the B_j chain and the mixed corner differences; the scalar diagnostic with a Fourier reference.
- Re-derived by the row's method (a check, not independent): the lower bound mu (loop fillings, tree
  closures, multiplicity count), the character decomposition and the trace-of-walks bound (9), the Schur
  complement identity (6).
- Primary declarations relied on: `StepData`, `push`, `density`, `noise`, `likelihood`, `frames`,
  `connector`, `isKernel`, `chosen`, `noise_mass` (Block.lean); patch functions and `Branches` (Patch.lean);
  `op`, `Fits.mesh`, `Fits.stepSlow`, `BlockControl.branches` (History.lean); `constructed` (penalty fixed);
  `bare`, `energy`, `price`; `expandAt`; `choice_gauge`, `frame_gauged`, `bond_gauge`; `bonds_nt`;
  `root_gradient` and the definitions `tau`, `fixRoot`, `mean`, `probe` in FrameResponse.lean. The release
  was read at the pin, not rebuilt.
- Finite kernel checks: R2323.lean (b=3 tree, ring gluing, count cancellations). Floating-point runs are
  guides only.
- Not checked here: row 2320's (12)-(15) beyond the count arithmetic of (13), its scalar script, its
  R2320.lean, and the nonlinear term I = 16 log W_l - log W_{2l}.

RESULT: PROVED (independently of row 2320's scripts) that the October first push at the period-p target
coupling is exactly (1) on both auxiliary cubes and, by periodic lift with matching cube restrictions, on every
B_j; that it uses one frame tag per coarse site, product Haar on (3b^4+1) free links per cell with Jacobian 1,
and no torus-wide factor; that the flat linear bond map is (4) (my stationary-equation derivation agrees with
the release's `probe`, whose derivative identification `differentiates` is unproved in the release); that
H_c = I^*(d_1^*d_1 + kappa B^*B)I has nullity 0 on the slice, det H_c = det'H_full/det(K^TK) > 0, range R and
bounds mu (row's method re-derived) and Lambda' (independent, smaller); that (9) holds and gives
|D| <= exp(-l^{1-eps}) on the fine tail uniformly in the period (non-effective; also re-derived through the
B_j chain); and that for l > 4J+26 the two-cut corners are (two copies, B_{j+1}, B_{j+1}, two copies),
A_11-A_10-A_01+A_00 = 0 on the common product space with shared tag uniforms, every interpolation has flat
Hessian in [mu, Lambda], and the quadratic covariance between the cut neighbourhoods decays like
exp(-2k_d/chi), enough to pay both surface counts. (1), (5), (6), (7), (9), (11) survive on the cube. No step
of the physical push, the cubic determinant rate or the quadratic separated-cut extension failed; the only
failed preset criterion was a 6-node quadrature tolerance in the scalar diagnostic, which converged at 8 and
12 nodes. The first unproved step remains the nonlinear one: a uniform bound on 16 log W_l - log W_{2l}
(equivalently on the interacting mixed covariance beta^2 int int Cov_{s,t}(A_10-A_00, A_01-A_00)) at beta_{N,P}.
