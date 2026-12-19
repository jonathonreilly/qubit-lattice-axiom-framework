# FINISH row 2332: pinned-slab connected clusters for H1 (cmtep-pinned-clusters)

Author: Claude Opus 5.5 (Anthropic), laptop subagent, one run. No second model has checked anything here.
Files: scratchpad folder cmtep-pinned-clusters/ (scripts, outputs, Lean). Lean replay folder on the Mac mini:
"/Volumes/SANDISK SSD/lean-replay/r2332".

## 0. Sources read

Record: ~/ym4d-lead/clone at 98150e75de88 (lane LANE = .claude/science/physics-loops/ym4d-hard-route-20261030).
Read in full: LANE/library/cmteo-check-complete-cuts.md (row 2329), cmteo-complete-cuts.md (row 2328),
cmteo-check-sources.md (row 2325), cmtei-checkthermalport-opus.md (row 2260, section 0 = October family).
Read in part: cmteg-couplingwin-astra62.md lines 1-40, 72, 86 (October coupling contract).
No committee plan and no other run of this brief was read.

## 1. Prior falsifiers (written before any test)

F1 (massless or slow control). If the analogue of G passes H1 together with H3 in a massless free
field, or in a massive one whose lowest mode has u = e^{-k omega} of order one, the rule for G is
invalid (it would certify a gapless theory). Required: every admissible G fails there.
F2 (massive control). If no admissible G satisfies H1-H4 in a massive Gaussian at any fixed m r,
the target constants are too strict for any gapped theory and H1 is not a useful step.
F3 (size of G). If the chosen G has vacuum probability that tends to zero with the mesh, or is a
single orbit, or is defined from the four-pin diameter itself, reject it.
F4 (cluster majorant). If a computable positive subfamily of spanning clusters, with all its
translations, already exceeds log(129/128) on the actual slab at the family's coupling, the absolute
estimate fails (that estimate only).
F5 (strength). If H1 on G, together with tail inputs of the same type as H3/H4, implies a bound on
an excited trace at physical size that is at least as strong as the target theta(2k) <= 1/4096,
then H1 is not an easier intermediate step. Record it.
F6 (centre and holonomies). If a centre transformation maps G essentially outside itself, or if
inequivalent holonomy orbits of positive vacuum weight sit inside G with a large cross ratio, H1
fails on G. Opposite signs of one Cartan profile are one orbit and are not a test.
F7 (two-state label). The test must distinguish H1 failure (symmetric slow label, both states in G)
from H4 failure only (G = common state).

## 2. Verdict in one paragraph

**H1 PASSES on an explicit set, by an exact argument, not by a cluster expansion.** Take
G_ret = {x : R_k(x) <= 1/515}, where R_k(x) = p_k(x,x) - 1 is the pinned return excess of the
slice x at lag k = D/2 (physical r/2 = 4 October units). On G_ret, sup |Delta log K| <= 2058/264710
< log(129/128). This holds for every shape B_j, every N, every period and every even k, for the
actual October Wilson transfer (PROVED, section 4; the constant is Lean-checked). It needs only that
k is even, that T is symmetric and that Omega is its positive ground state. G_ret is not a
loophole: if any G satisfies H1 and H3, then G is contained in {R_k <= 1/126} (PROVED, section 4).
So G_ret is the largest admissible set, up to a factor 4 in the threshold. The physical content
therefore sits in the law of R_k, and E_pi R_k = theta_B(k) exactly. On G_ret, H2 follows from H3
and tau_k <= 7 (PROVED). H3 and H4 are OPEN. They are vacuum and periodic tail bounds of R_k at
thresholds between 1/515 and 1/126. **Falsifier F5 triggers.** H1 + H3 + a period-k tail imply
theta_B(k) <= 0.0080, hence theta_B(2k) <= 6.4e-5, which is stronger than the target 1/4096
(PROVED). So H1 is not an easier intermediate step: with tails of the same kind as H3-H4, it is a
bound on the excited trace at half time, restated. The Gaussian tests (section 5) agree. In the
massive free field, some G passes H1-H4 only for m r >~ 21.5 (necessary, any G) and G_ret passes at
m r >~ 23.8 (GUIDE). A cutoff-uniform pass is PROVED at m r >= 46 and a cutoff-uniform failure for
every G at m r <= 17.6. The massless control fails for every G at every mesh (PROVED). The proposed
cluster method itself: the character-polymer expansion of the pinned slab has the right one-face
cancellation (PROVED), but its Kotecky-Preiss condition fails for beta >= 5/2 (PROVED at 5/2) and
the October coupling beta_N >= h_N/2 -> infinity (CITED). A chain of 3-cube polymers spanning the
slab has activity rho_c(beta)^(k-2), with rho_c > 1 for beta > 6.24 (GUIDE), so that absolute
majorant diverges along the family. That decides that estimate only. **First unproved step:** H3 for
G_ret on the October family at r = 8, i.e. pi(R_k > 1/515) <= 1/16384. By the Gaussian analogy
(GUESSED) this needs the lightest excitation E_1 with E_1 r >~ 20-24 on the doubled shape. With the
recalled m(0++)/sqrt(sigma) ~ 3.8 (GUESSED), that is r sqrt(sigma) >~ 5.3-6.3. So the guide r
sqrt(sigma) = 4 would fail for every G, and r = 8 October units is untested without a calibration.

## 3. Notation and conventions (as in rows 2328-2329)

B = B_j, X its slice quotient, dx the quotient Haar measure, T = T_j the probability-Haar transfer
with spatial half-weights at both ends, every temporal link integrated, all centre characters and
momenta. lambda_0 > 0 and Omega > 0 are the top eigenvalue and the normalized ground state. pi = Omega^2 dx.
k = D/2 = 4 d_N (even, since D = 8 d_N). K = K_k is the kernel of T^k.
p = p_k = K/(lambda_0^k Omega(x) Omega(y)); u_n = (lambda_n/lambda_0)^k; h_n = psi_n/Omega.
theta(t) = sum_{n>=1}(lambda_n/lambda_0)^t. Delta log K(x,x',y,y') = log CR and the ground-state
factors cancel. R_k(x) := p_k(x,x) - 1. eta = 1/16384, eta_1 = 1/1024, eta_per = 1/32768,
eps = 1/128, c = 129/128.
For any measurable S: tau_t(S) := int_S p_t(x,x) pi(dx) = Tr(1_S T^t)/lambda_0^t
= (1 + theta(t)) Pr_{periodic B x t}(slice in S).
The last identity holds because the periodic torus of time t has partition function Tr T^t. The
slice marginal of that torus has density K_t(x,x)/Tr T^t.

## 4. The canonical set and the exact H1 bound

**Lemma 4.1 (feature representation; PROVED).** Let k be even. Put
phi_x(z) = K_{k/2}(x,z)/(lambda_0^{k/2} Omega(x)), an element of L^2(dz). Then
p_k(x,y) = <phi_x, phi_y> for all x, y. Also <phi_x, Omega> = 1. Hence phi_x = Omega + w_x with
w_x orthogonal to Omega, and

    p_k(x,y) = 1 + <w_x, w_y>,      |w_x|^2 = R_k(x) >= 0,      int w_x pi(dx) = 0.

*Proof.* K_k(x,y) = int K_{k/2}(x,z) K_{k/2}(z,y) dz by the semigroup property and symmetry of
K_{k/2}. Divide by lambda_0^k Omega(x) Omega(y). The eigen-equation int K_{k/2}(x,z) Omega(z) dz =
lambda_0^{k/2} Omega(x) gives <phi_x, Omega> = 1. With |Omega| = 1 the orthogonal split follows.
For the mean: int p(x,y) pi(dy) = 1 gives <w_x, m> = 0 for every x, where m = int w_y pi(dy) lies
in the closed span of the w_y. So m = 0. Everything is pointwise: K is continuous on the compact
quotient and Omega is continuous and strictly positive. QED.

**Theorem 4.2 (H1 on G_ret; PROVED).** Let G_ret = {x in X : R_k(x) <= eps_0} with eps_0 = 1/515.
For all x, x', y, y' in G_ret,

    |Delta log K| <= 4 eps_0 + 2 eps_0^2/(1 - eps_0) = 2058/264710 <= 255/32768 <= log(129/128).

*Proof.* Write t_{ab} = <w_a, w_b>, so |t_{ab}| <= eps_0 < 1 by Cauchy-Schwarz.
log CR = sum over the four corners of +-log(1 + t). Use log(1+t) = t + E(t) with
|E(t)| <= t^2/(2(1-|t|)). The linear part is <w_x - w_x', w_y - w_y'>, bounded by
|w_x - w_x'| |w_y - w_y'| <= (2 sqrt(eps_0))^2 = 4 eps_0. The four error terms add at most
2 eps_0^2/(1 - eps_0). The rational comparison is `h1Const` (Lean), and log(1+x) >= x - x^2/2
gives the last step. QED.
The bound is sharp up to the O(eps_0^2) term. In the Gaussian case, take the points
xi = zeta = -xi' = -zeta' on the boundary of the ellipsoid (section 5).

**Proposition 4.3 (maximality; PROVED).** Suppose a measurable G satisfies H1 and H3. Then for
every x, y in G, p(x,y) <= c/(1 - 2 eta) = (129/128)(8192/8191) <= 127/126. In particular
G is contained in {R_k <= 1/126}.
*Proof.* This is the upper half of Theorem V (row 2329 L6, re-derived). Integrate the H1
inequality p(x,y) p(x',y') <= c p(x,y') p(x',y) over y' in G, and then over x' in G. This gives
p(x,y) A <= c a_x a_y <= c, with A = Pr(X_0 in G, X_k in G) >= 1 - 2 eta. The bound is pointwise,
since H1 is a supremum. The rational comparison is `delta2Le` (Lean). QED.
**Consequence.** [Some G satisfies H1 and H3] implies pi(R_k > 1/126) <= eta. Conversely,
pi(R_k > 1/515) <= eta implies that G_ret satisfies H1 and H3. Whether an admissible G exists is
therefore decided by the vacuum law of the single-pin quantity R_k, up to a factor 4.08 in the
threshold. The factor 4 is intrinsic. A ball of radius-squared eps in feature space has
diameter-squared 4 eps. Proposition 4.3 bounds each |w_x|^2 by the diameter bound that H1 gives.

**Proposition 4.4 (H2 on G_ret from H3; PROVED).** If pi(G_ret^c) = q <= eta and
tau_k(G_ret^c) <= 7, then sup_{x in G_ret} int_{G_ret^c} p(x,y) pi(dy) <= 1/1024.
*Proof.* int_{G^c} p(x,y) pi(dy) = q + <w_x, int_{G^c} w_y pi(dy)>
<= q + sqrt(eps_0) sqrt(q) (int_{G^c} R_k dpi)^{1/2}. Also int_{G^c} R_k dpi = tau_k - q <= 7. The
number check is `h2Reduce` (Lean). QED. Note tau_k(G^c) <= tau_k(X) = 1 + theta(k). So
theta(k) <= 6 suffices, and that is a mild input.

**Lemma 4.5 (what H1 costs; PROVED).** (a) If G satisfies H1 and H3, then
theta(k) <= (delta_2 + eta_k)/(1 - eta_k) with delta_2 = 127/126 - 1 and
eta_k = Pr_{periodic B x k}(slice in G^c). (b) For G = G_ret the same holds with delta_2 replaced
by 1/515, and H3 is not needed.
*Proof.* theta(k) = int R_k dpi. On G, R_k <= delta_2 by Proposition 4.3 (on G_ret, by definition).
On G^c, int R_k dpi <= tau_k(G^c) = (1 + theta(k)) eta_k. Solve for theta(k). QED.
**Corollary.** With eta_k <= 1/32768: theta(k) <= 0.00797, and theta(2k) = sum u_n^2
<= theta(k)^2 <= 6.4e-5 < 1/4096. On G_ret: theta(k) <= 0.00198 and theta(2k) <= 4e-6. So
H1 together with one tail bound of H4 type at period k already implies the target, with
room. The period-k tail is a different hypothesis from H4 (period 2k), and I found no
implication between them. Conversely, Pr_{per,k}(R_k > 1/515) <= int_{R_k>1/515}(1+R_k) dpi
<= 516 theta(k) (Markov). So on G_ret the period-k tail is small if and only if theta(k) is small,
within the window [6e-8, 2e-3]. That is the half-time excited trace, restated. Rows 2328-2329 call
this situation R6.

**Gram form of the cross ratio (PROVED; also a sign check).** For any x, x',
CR(x,x',x,x') - 1 = [(1+|a|^2)(1+|b|^2) - (1+<a,b>)^2]/(1+<a,b>)^2 >= |a - b|^2/(1+<a,b>)^2,
with a = w_x and b = w_x'. In eigen-coordinates this is >= u_n (h_n(x) - h_n(x'))^2/p(x,x')^2 for each n.
The leading mixed term <w_x - w_x', w_y - w_y'> has the same positive sign as the bridge covariance
in identity (I) (row 2329 L5) for aligned paths. In the Gaussian case it reduces to the brief's
sum_l [u_l/(1-u_l^2)](xi_l - xi'_l)(zeta_l - zeta'_l), with u/(1-u^2) in place of u up to O(u^2).

**Properties of G_ret asked for by the brief.**
- *Rule and measurability.* G_ret = {x : K(x,x) <= (1 + 1/515) lambda_0^k Omega(x)^2}. It is a
  closed subset of the quotient, since K and Omega are continuous, and it is gauge invariant
  because it is defined on the quotient. The same set serves all four pins and H2-H4. It depends
  on (j, N, p) only through T_j at beta = C.path.beta N p N.
- *Observable.* R_k(x) = sum_{n>=1} e^{-E_n r/2} h_n(x)^2. This is a weighted sum of the squared
  normalized amplitudes of every excited state in the slice, at physical lag r/2. Every centre
  character and every momentum enters with its multiplicity. Spatially coherent modes (zero-momentum
  glueball amplitudes, low-momentum states on the doubled sides) and global holonomies (flux states,
  whose h_n are odd under a centre sheet) enter through their h_n. Gauge orbits and Weyl images
  give the same point of X. A lone Cartan profile and its opposite sign are one point.
- *Threshold.* 1/515 at the fixed physical lag r/2. Scale dependence enters only through u_n.
- *Exceptional event.* G_ret^c = {R_k > 1/515}. These are pins with an anomalously large return
  density. Examples are coherent slow-mode amplitudes, rare holonomy configurations and the
  coherent-cosine pins of row 2328. In variance-one units those pins sit (r/a) standard deviations
  out, so R_k ~ (r/a)^2, and they are excluded at fine mesh.
- *Symmetry.* Every symmetry g of the slice that preserves dx and commutes with T fixes Omega,
  because the ground state is simple and positive. So G_ret is invariant under centre sheets,
  translations, the cubic symmetries of the shape, reflections and charge conjugation. In
  particular G_ret meets Z G_ret in all of G_ret (falsifier F6 for the set itself).
- *Independent size test.* E_pi R_k = theta(k) exactly. Markov gives
  pi(G_ret^c) <= 515 theta(k). In the Gaussian comparator, G_ret is an explicit ellipsoid whose
  vacuum cost is PROVED by a Chernoff bound. It tends to one in gapped cases and stays tiny in the
  massless case (section 5). Proposition 4.3 shows that no other admissible G can be larger by more
  than the factor-4 threshold band. The size of G_ret on the Wilson family is H3 itself and is OPEN.

## 5. Gaussian falsifiers: massive, slow and massless controls

Setting (as in row 2329 L3). Lattice real scalar on B_j with sides L or 2L, L = r/a even, k = L/2,
M = m r. Real normal modes l carry s_l = (ma)^2 + sum_i 4 sin^2(pi n_i/L_i), w_l = 2 arcsinh(sqrt(s_l)/2),
u_l = e^{-k w_l}, c_l = u_l/(1-u_l^2). Vacuum coordinates xi_l are independent and have variance one.
The four-pin defect is sum_l c_l (xi_l - xi'_l)(zeta_l - zeta'_l), exactly (Mehler). The analogue of G
suggested by the brief is the ellipsoid G_R = {sum c_l xi_l^2 <= R^2}. G_ret is the ellipsoid
{sum_l [u_l/(1+u_l)] xi_l^2 <= log(516/515) + (1/2) sum log(1-u_l^2)}, because
log p_k(x,x) = sum_l u_l xi_l^2/(1+u_l) - (1/2) sum_l log(1 - u_l^2). The two sets differ by O(u)
in the weights.

**Theorem 5.1 (violating pair for every admissible G, cutoff-uniform; PROVED).** Take M <= 17.6, any
shape, any even L. Every measurable G with pi(G^c) <= 1/16384 contains x and x' with
log CR(x,x',x,x') >= 57.76 e^{-M/2} > log(129/128).
*Proof.* The constant mode has s_0 = (ma)^2, so w_0 <= ma, k w_0 <= M/2 and c_0 >= u_0 >= e^{-M/2}.
The Mills bound P(xi >= x) >= x phi(x)/(1+x^2) (differentiate the difference; it vanishes at
infinity), with pi < 22/7, gives P(xi_0 >= 3.8) > 1/16384 (`sqrt2pi`, `millsTail`). So G meets
{xi_0 >= 3.8} and {xi_0 <= -3.8}. Put y = x and y' = x'. Then the defect is
sum c_l (xi_l - xi'_l)^2 >= 57.76 c_0, and 57.76 e^{-8.8} >= 1/128 > log(129/128) (`exp88`). QED.
The pair is the zero-mode quantile pair. Its defect is bounded below uniformly in the cutoff and
converges as L grows (`gauss_G.out`: N1 at M = 16 is 0.0268, 0.0215 and 0.0202 for L = 16, 32, 64).

**Theorem 5.2 (pair-average lower bound for every admissible G; PROVED).** For every G with
pi(G^c) <= eta, sup_{x,x' in G} log CR(x,x',x,x') >= 1.97 sum_l c_l.
*Proof.* Average over x, x' drawn independently from pi conditioned on G. The mean is
2 sum_l c_l Var_G(xi_l). Here E_G xi^2 >= 1 - sqrt(3 eta) (Cauchy-Schwarz with E xi^4 = 3) and
(E_G xi)^2 <= eta/(1-eta)^2, so Var_G >= 0.986. QED.
Including multiplicities on the doubled shape, this is the binding necessary test. GUIDE thresholds
(`gauss_G.out`): every G fails somewhere on the four shapes for M below about 22.1 at L = 32 and
21.5 at L = 64. At M = 16, sum c_l on B_3 = (2L)^3 is 0.0402 (L = 64), five times the allowance.

**Theorem 5.3 (the ellipsoid passes H1-H4, cutoff-uniform; PROVED).** Take M >= 46, all four shapes
and every even L >= 24, with R^2 = 255/131072. Then sup_{G_R^4}|defect| = 4R^2 <= log(129/128) (H1),
and the probabilities in H2, H3 and H4 are at most 1/1024, 1/16384 and 1/32768.
*Proof.*
(i) H1 holds by Cauchy-Schwarz in the c-norm, with equality at boundary points.
(ii) Dispersion. For L >= 24, ma <= 2, so s_l <= 16 and sqrt(s)/2 <= 2. arcsinh(t)/t is
decreasing, and arcsinh 2 > 1.44 because e^{1.44} < 4.236 <= 2 + sqrt 5 (`exp144`, `sqrt5`).
So w >= 0.72 sqrt(s). With centred labels, |sin(pi n/L_i)| >= 2|n|/L_i gives
L^2 s >= M^2 + 4|n|^2 on every shape. Hence k w >= 0.36 sqrt(M^2 + 4|n|^2)
>= 0.36(0.9 M + 0.8 |n|_2) >= 0.324 M + 0.166 |n|_1, using 0.9^2 + 0.4^2 <= 1 and
|n|_2 >= |n|_1/sqrt 3 (`invSqrt3`, `slope`).
(iii) Mode sum. The labels of every shape inject into Z^3, so
sum_l u_l <= e^{-0.324 M} ((1+rho)/(1-rho))^3 with rho = e^{-0.166}. That factor is at most 1762
(`latticeSum`). This is the root-weight sum that pays for every placement, and it is mesh-free.
(iv) Chernoff lemma: P(sum w_l g_l^2 > T) <= exp(-(T - 2 log2 sum w_l)/(4 w_*)) for 0 <= w_l <= w_*.
Take t = 1/(4 w_*) and use -(1/2) log(1-x) <= x log 2 on [0, 1/2] (chord of a convex function).
The weights are c (H3), c v with v = (1+u^2)/(1-u^2) for the periodic 2k slice (H4, slice variance
coth(k w) per mode), and c(1-u^2) for H2 at threshold R^2 (1 - u_max)^2. For H2, x in G_R and
zeta = u xi + sqrt(1-u^2) g give ||zeta||_c <= u_max R + ||sqrt(1-u^2) g||_c. All weights are at most
(1 + 1e-6) u_l.
(v) The strictest requirement, at 1/32768, is
(1+1e-6)(1762*2 log2 + 60 log2) e^{-14.904} <= R^2 (1 - e^{-14.904})^2. It holds with
log 2 <= 0.6932 (`log2`) and e^{14.904} >= P_60(14.904) (`suffFinal`; numerically 8.4e-4 against
1.95e-3). QED.
The proved threshold 46 is lossy. The floating-point thresholds (GUIDE) are about 23.8 for the
ellipsoid and for G_ret on all four shapes at L = 64 (`gauss_G.out`, `gauss_Gret.out`). They are
24.5 at L = 32 and decrease with L, so the cutoff dependence is benign. On the gapped side the
window in which some G works but G_ret does not is 21.5 <~ M <~ 23.8. In the bulk, H3 for G_ret is
governed by theta(k) ~ sum c_l, as the Corollary to Lemma 4.5 predicts. (At M = 24, B_3:
theta(k) = 1.35e-3 and ln P3 = -20.3. At M = 22: theta(k) = 3.2e-3, and H3 fails.)

**Massless and slow controls (PROVED; constants checked by hand, not by Lean).** Massless scalar
with the flat zero mode removed (it has no normalizable vacuum and is treated separately as in rows
2328-2329). On the cube, the six real modes with |n| = 1 have w <= 2 sin(pi/L) <= 2 pi/L, so
u >= e^{-pi} >= 1/23.2. Theorem 5.1 then gives a violating pair of size >= 57.76/24.2 > 2.3 for every
admissible G, at every mesh. G_ret forces |xi| <= 0.217 on each of those six independent modes, so
pi(G_ret) <= (2(0.217)/sqrt(2 pi))^6 < 3e-5: H3 fails massively at every mesh. GUIDE:
sum c_l = 0.49 (cube) and 6.0 (B_3) at L = 64. The slow massive control M = 4 behaves the same way
(sum c_l = 3.3 on B_3). Falsifiers F1 and F2 pass: the rule rejects every gapless or slow theory and
accepts every sufficiently gapped one, uniformly in the mesh.

## 6. Two-state label (tail control)

Kernel at lag k: P = (1-u) Pi + u I with stationary law (1-q, q). Then p(x,x) = 1 - u + u/pi(x), so
R_k(common) = u q/(1-q) and R_k(rare) = u(1-q)/q.
- *Common state only* (q << u). G_ret is the common state whenever uq/(1-q) <= 1/515, so CR = 1 and
  H1 holds. H3 holds with bad mass q, and H2 holds with escape (1-u) q. The missing trace is u^2 at
  time 2k. It sits in the sewn torus on the rare state: Pr_{per,2k}(rare) = (q(1-u^2) + u^2)/(1+u^2),
  which is about u^2 when q << u^2. So H4 fails exactly when u^2 is above budget. At period k the
  rare-state mass is (q(1-u) + u)/(1+u), about u, and Lemma 4.5(b) then reads u <= 1/515 + O(u):
  consistent, with the tail carrying the trace.
- *Symmetric slow label* (q = 1/2). R_k = u on both states. G_ret is everything if u <= 1/515, and then
  log CR = 2 log((1+u)/(1-u)) <= 4.01/515 < log(129/128). G_ret is empty if u > 1/515, and H3 fails.
  Any admissible G contains both states, and H1 fails for it once u > 1/514 (row 2328 section 5).
  With the canonical set, the bulk failure shows up in H3, not H1. The rare-state failure shows up in
  H4, not H1. That separation is exact (F7).

## 7. The proposed Wilson cluster expansion, tested

### 7.1 Common activities and one-face cancellation (PROVED, algebra)

Let P_int be the plaquettes of the slab with at least one integrated link. These are all temporal
plaquettes and the interior spatial plaquettes, the latter with full weight because their two half
weights combine. Face plaquettes (spatial, at t = 0 or t = k) carry w^{1/2}(U_p), a function of one
pin only. With w(U) = e^{-beta(1 - Re tr U/2)} = c_0(beta)(1 + f(U)) and
f = sum_{j>=1/2} d_j a_j chi_j, a_j = I_{2j+1}(beta)/I_1(beta):

    K(x,y) = c_0^{|P_int|} * prod_faces w^{1/2} * sum over compatible families prod_gamma rho(gamma; x, y),
    rho(gamma; x, y) = int prod_{p in gamma} f(U_p) dnu.

Polymers are link-connected subsets of P_int, and two polymers are compatible when they share no
integrated link. The polymers, the compatibility relation and the reference measure nu (product
probability Haar on interior and temporal links) are the same for all four boundary problems. An
activity depends on x only if gamma contains a temporal plaquette of layer [0,1], and on y only if it
contains one of layer [k-1,k]. On the domain where the Mayer series converges absolutely,
log K = (one-face terms) + sum_X phi^T(X) prod rho, and every cluster X that misses one face is a
function of one pin. Hence

    Delta log K = sum over clusters X containing a face-0 polymer and a face-k polymer of Delta Phi_X.

There is no pin-dependent normalization: c_0 is a constant, and the face factors cancel in Delta.

### 7.2 Convergence at the family's coupling: fails (KP PROVED at beta = 5/2; trend GUIDE)

Closed and disk activities (CITED: the Migdal-Witten character formula for 2D lattice gauge theory
on a surface, Z = sum_R d_R^{chi} a_R^{#faces}, applied to polymers in which each integrated link
lies in exactly two of the polymer's plaquettes):
- the boundary of a 3-cube (6 plaquettes, a sphere): rho_c = sum_{n>=2} n^2 a_n^6 = h^{*6}(1) - 1;
- the open 5-face box on a pinned face plaquette P (a disk): rho_b(P) = sum_{n>=2} n a_n^5 chi_n(P) = h^{*5}(P) - 1.
Here n = 2j+1, h = w/c_0, and a_n = I_n/I_1 is derived directly from Haar integrals of
e^{beta cos theta} against sin(n theta) sin theta.
KP with weight a|gamma| needs, for the one-plaquette polymer {p},
sum over incompatible gamma' of |rho(gamma')| e^{a|gamma'|} <= a. One cube through p already
contributes rho_c e^{6a}, and a e^{-6a} <= 1/(6e). At beta = 5/2: 2 I_2 > I_1 (`besselKP`), so
a_2 > 1/2 and rho_c >= 4 a_2^6 > 1/16 > 1/(6e) (`eLower`: e > 8/3). KP fails at beta = 5/2: PROVED.
For larger beta, rho_c increases (GUIDE: rho_c = 1/(6e) at beta = 2.432, rho_c = 1 at beta = 6.237,
rho_c ~ 0.086 beta^{3/2}; `bessel_polymers.out`). Monotonicity of I_2/I_1 is a standard fact that I
did not re-prove (ARGUED).
The October coupling has b_{NpN} in [h_N/2, 2h_N], with h_N = barbeta + c log d_N and c > 0 (CITED:
LANE/library/cmteg-couplingwin-astra62.md lines 13 and 22, the `represents` row, from the October
History.lean L201-240). So beta_N -> infinity, and KP fails at all sufficiently fine N.

### 7.3 A computable spanning subfamily: the cube chain (formula PROVED; divergence ARGUED)

Fix a spatial plaquette position and plane (3 * 2^j D^3 placements). Consider the cluster
X = (B_0, C_1, ..., C_{k-2}, B_{k-1}). B_0 is the open box on the pinned face-0 plaquette,
C_t is the 3-cube on layer [t,t+1], and B_{k-1} is the open box on the face-k plaquette.
Consecutive members share one spatial plaquette and non-consecutive members share no integrated link.
So the incompatibility graph is a path and phi^T(X) = (-1)^{k-1}. Its four-pin difference is

    Delta Phi_X = (-1)^{k-1} rho_c^{k-2} [h5(P_x) - h5(P_x')][h5(P_y) - h5(P_y')].

At y = x and y' = x' all placements have the same sign. So the absolute majorant (and even this
signed subfamily) is at least rho_c^{k-2} sum_pos [h5(P_x(pos)) - h5(P_x'(pos))]^2. For
beta > 6.24 (rho_c > 1) and k = 4 d_N -> infinity, this exceeds log(129/128). The only escape is that
every face plaquette's h5-value be constant on G to within rho_c^{-(k-2)/2} = exp(-Theta(d_N log beta_N)),
which is a microscopic small-field condition.
PROVED ingredient: the conditional law of a face link, given all other links of the stationary 4D
chain, is von Mises-Fisher with concentration kappa <= 6 beta (each link lies in 6 plaquettes, and the
staple sum has quaternion norm <= 6). Its density relative to Haar is at most
M_* = sup_{kappa<=6beta} kappa e^kappa/(2 I_1(kappa)), so pi(P_face in A) <= M_* Haar(A).
ARGUED (not written): h5 is strictly decreasing in the class angle with explicit derivative bounds.
Then the small-field condition has vacuum probability -> 0, and the majorant diverges for every
admissible G. GUIDE spread: h5(1) - h5(theta = sqrt(3/beta)) = 0.12, 0.31, 0.92 and 2.6 at
beta = 3, 5, 10 and 20.
This decides the absolute character-polymer estimate only. The exact signed difference is bounded on
G_ret by Theorem 4.2.

### 7.4 A perturbative (small-field) expansion cannot reach scale r (ARGUED; Gaussian part PROVED)

At weak coupling, the leading spanning term for near-flat pins is the Gaussian Dirichlet-to-Neumann
cross term of lattice Maxwell theory: three colours, two transverse polarizations per momentum, plus
torons. By Theorems 5.1 and 5.2 (massless form) and row 2328 section 5, this term alone exceeds
log(129/128) on every admissible G: the lowest transverse mode on a side of length r has
c >= e^{-pi}, giving 57.76 e^{-pi} > 2.3. So any expansion whose remainder is perturbatively small out
to the physical scale r would prove H1 FALSE. A proof of H1 (or of H3 for G_ret) must have an O(1)
remainder at scales <= r, i.e. it must contain mass generation. This is the K3 situation for
"small-field expansion to scale r" in the sense of row 2328 section 4.

## 8. Placements, scales and the first unpaid sum

- *H1 on G_ret.* No placement sum appears. Theorem 4.2 is exact on the full kernel.
- *Where the placements go.* They reappear in E_pi R_k = theta(k) = sum_n u_n, which counts every
  momentum state on (2D)^j D^{3-j}. In the Gaussian case the bare fine-site count D^3 per face is
  replaced by the momentum sum: per-mode weight e^{-k a omega_p}, with omega_p >= 0.72 (2/pi)|p| on the
  lattice, injected into Z^3 with root-weight sum <= 1762 e^{-0.324 M} (Theorem 5.3 (iii)). This is
  uniform in the mesh. Multiplying a per-placement decay e^{-mu_phys k a} by a bare D^3 would diverge.
  The correct count is the physical density of states (2r)^3 d^3p/(2pi)^3.
- *First scale at which the bound can fail.* Here the "majorant" is the typical size of R_k. It
  stops being below 1/515 once e^{-E_1 r/2} times the multiplicity of low states on B_3 reaches about
  1e-3. Gaussian calibration: E_1 r ~ 24 for G_ret and ~21.5 for any G. At r = 8 October units that
  means E_1 >~ 2.7-3.0 per October unit, i.e. a Compton wavelength below about 1/3 of a unit.
- *Multiscale view (ARGUED).* In an RG regrouping, fine levels i (spacing a_i = 1/D_i) see a slab
  4 D_i spacings thick, and their spanning contributions are UV-suppressed. The unpaid part sits at
  October levels 0 and 1 (spacing 1 and <= 1/3 unit), where the slab is only 4 and >= 12 spacings
  thick. The level-0 coupling is the existential coarse target barbeta (CITED: same file, line 23,
  `reaches`). The calendar condition tau_0 = barbeta^{-1/2} exp((log log barbeta)^2) <= 1 suggests
  barbeta >~ 1.8 (ARGUED from line 13). October's RG acts on periodic boxes. A blocking of the pinned
  slab with fine boundary data is not supplied.
- *First unpaid spanning sum in the cluster language.* For H1 there is none (Theorem 4.2). For the
  remaining hypotheses it is the slow spectral sum in R_k(x) = sum_n e^{-E_n r/2} h_n(x)^2 over states
  with E_n r/2 <~ 12. Equivalently, log p_k(x,x) = [spanning sum at (x,x)] + 2[F_k(x) - F_inf(x)],
  where F_k is the one-face sum of the finite slab. In R_k the one-face terms do not cancel. They are
  compared with the half-infinite normalization log Omega.

## 9. Physical status at r = 8 October units (necessary tests)

- PROVED (general): any admissible G needs pi(R_k > 1/126) <= 1/16384 (Proposition 4.3). With a
  period-k tail it needs theta_B(k) <= 0.008 on all four shapes (Lemma 4.5).
- GUESSED (free-glueball model with Gaussian tails, recalled m(0++)/sqrt(sigma) ~ 3.8): a lightest
  state of mass m with multiplicity on (2r)^3 behaves like the Gaussian control. Every G then fails
  unless m r >~ 21.5, i.e. r sqrt(sigma) >~ 5.7, and G_ret needs m r >~ 24 (r sqrt(sigma) >~ 6.3). At
  the earlier guide r sqrt(sigma) = 4 (m r ~ 15) the Gaussian B_3 value of sum c is about 0.05. That is 6 times
  the allowance 0.008 of Lemma 4.5 and 13 times the allowance 0.0039 of Theorem 5.2. That would be a bulk, scale (not mesh) failure of the variant for every G.
  Heavier channels (2++ etc.) only add to the sum.
- Flux sectors: odd eigenfunctions enter R_k like any other state (Gram lemma). Row 2328's flux
  estimate needs r sqrt(sigma) >~ 3.4-3.6 and is weaker than the glueball condition above.
- At r = 8 October units the question is UNDECIDED. It needs m(0++) in October units, i.e. the
  string-tension calibration the brief excludes, or the value of barbeta. If barbeta lies in the
  weak-coupling range (for example barbeta >= 2.5, where recalled lattice data give
  a sqrt(sigma) ~ 0.18, so r sqrt(sigma) ~ 1.5), then section 7.4 applies at scale r and H1 + H3 fails
  for every G (GUESSED).

## 10. Status table on G_ret (all four shapes, every N and p)

| Hypothesis | Status on G_ret | Evidence |
|---|---|---|
| H1 | **PROVED**: sup abs(Delta log K) <= 2058/264710 < log(129/128) | Theorem 4.2; `h1Const` |
| H2 | **PROVED from H3 + tau_k(G_ret^c) <= 7** (tau_k <= 1 + theta(k)) | Proposition 4.4; `h2Reduce` |
| H3 | **OPEN**: pi(R_k > 1/515) <= 1/16384 | necessary in weakened form (1/126) for every G: Proposition 4.3 |
| H4 | **OPEN**: Pr_per,2k(R_k > 1/515) <= 1/32768 | none |
| alternative consumer | PROVED: a period-k tail <= 1/32768 alone gives theta(k) <= 0.00198, theta(2k) <= 4e-6 | Lemma 4.5(b) |
| Gaussian comparator | PROVED pass at M >= 46 (ellipsoid); PROVED fail for every G at M <= 17.6; GUIDE window 21.5-23.8 | section 5 |

## 11. Lean, scripts and provenance

Lean 4.36.0 (commit 611c117bfaf7) on the Mac mini in "/Volumes/SANDISK SSD/lean-replay/r2332",
`~/.elan/bin/lean -j1 -M 4000`, started with 54 percent free memory (memory_pressure -Q). File
R2332.lean (SHA-256 ee0321865c40f4dcba739127f51a5a657452d0da6cc159bc221be9fb46341ce6), generated
from exact fractions by lean_inputs.py. Fifteen Nat comparisons, plain `decide`, no native_decide,
no sorry. Exit 0. Output verbatim:

```text
'Row2332.h1Const' does not depend on any axioms
'Row2332.delta2Le' does not depend on any axioms
'Row2332.h2Reduce' does not depend on any axioms
'Row2332.exp88' does not depend on any axioms
'Row2332.sqrt2pi' does not depend on any axioms
'Row2332.millsTail' does not depend on any axioms
'Row2332.exp144' does not depend on any axioms
'Row2332.sqrt5' does not depend on any axioms
'Row2332.invSqrt3' does not depend on any axioms
'Row2332.slope' does not depend on any axioms
'Row2332.latticeSum' does not depend on any axioms
'Row2332.log2' does not depend on any axioms
'Row2332.suffFinal' does not depend on any axioms
'Row2332.besselKP' does not depend on any axioms
'Row2332.eLower' does not depend on any axioms
```

Negative control R2332_neg.lean: four reversed comparisons (delta2Le, besselKP, suffFinal, h1Const).
Exit 1 with four `decide ... is false` errors, as intended (R2332_neg.out).
The kernel checked only the rational inequalities. The analytic steps are hand proofs in this note:
the feature representation, the Gram and Taylor bounds, the Chernoff lemma, the dispersion bounds,
the series tail bounds that turn e^x and Bessel partial sums into the encoded rationals (the
row 2329 L2 formula and the alternating-sign structure of 2 I_2 - I_1), and the character formulas.
Scripts (GUIDE, floating point): gauss_G.py / gauss_G.out (ellipsoid, necessary bounds, massless),
gauss_Gret.py / gauss_Gret.out (G_ret), bessel_polymers.py / bessel_polymers.out (activities).
Run with nice and one BLAS thread, under 2 GB.
Not done: no second-model check; no Monte Carlo of R_k on Wilson slabs; no proof that h5 is monotone
(7.3); monotonicity of I_2/I_1 not re-proved (7.2).

RESULT: PROVED that H1 holds, with sup|Delta log K| <= 2058/264710 < log(129/128), on the explicit
gauge-invariant set G_ret = {x : K(x,x) <= (1+1/515) lambda_0^k Omega(x)^2}. This holds on all four
shapes, at every N and P of the October family, for k = D/2. The proof is an exact feature-space
argument, not a cluster expansion. G_ret is maximal up to a factor 4 in threshold: every G with H1
and H3 lies in {R_k <= 1/126}. On G_ret, H2 follows from H3 and tau_k <= 7. Also PROVED: H1 + H3 + a
period-k tail imply theta(k) <= 0.008, so H1 with tails is stronger than the target (falsifier F5:
not an easier step). Gaussian controls: PROVED pass at m r >= 46 and PROVED failure for every G at
m r <= 17.6, both mesh-uniform; massless fails at every mesh; GUIDE window m r ~ 21.5-23.8. The
character-polymer cluster method has the one-face cancellation (PROVED), but KP fails at beta = 5/2
(PROVED), the October beta_N -> infinity, and a spanning cube chain grows like rho_c^{k-2} with
rho_c > 1 above beta ~ 6.24 (GUIDE). That absolute majorant fails, which decides that estimate only.
First unproved step: H3 for G_ret, pi(R_k > 1/515) <= 1/16384 at r/2 = 4 October units on the
October family (and H4 likewise), i.e. a vacuum tail bound for the half-time pinned return excess,
whose mean is theta_B(r/2). By Gaussian calibration (GUESSED) it needs the lightest excitation with
E_1 r >~ 24, i.e. r sqrt(sigma) >~ 6 with recalled glueball data. So the guide r sqrt(sigma) = 4 would
fail for every G, and r = 8 October units is undecided without a calibration of barbeta or of
sqrt(sigma).
