# Row 2328 · Complete-cut kernel inequality (C): falsifiers, verdict, variant

Author: Claude Opus 5.5 (Anthropic), laptop subagent. No second model has checked anything here.
Record read: ~/ym4d-lead/clone, lane ym4d-hard-route-20261030: FINISH.md rows 2214, 2245, 2283,
2286, 2299, 2302, 2306, 2325, 2328 (dispatch text only) and library/cmteo-check-sources.md lines 1-160
(the verdict, "What the fold measures", the falsifier sections). No committee report and no other run
of this brief was read.
Scripts, Lean file and outputs: `scratchpad/cmteo-complete-cuts/` (list in section 9).

Notation. B is one of the four spatial boxes B_j = (2D)^j D^(3-j); X is the gauge quotient of the
slice; T = T_B is the probability-Haar transfer operator (positive, self-adjoint, Hilbert-Schmidt);
lambda_0 > lambda_1 >= ... its eigenvalues, Omega > 0 the ground state, pi = Omega^2 dx the vacuum law
of one slice. k = floor(D/2). K = K_k is the kernel of T^k with every temporal link integrated (so K
is invariant under separate gauge transformations of each end). The normalized density is
p(x,y) = K(x,y) / (lambda_0^k Omega(x) Omega(y)); it is symmetric and integrates to 1 in each variable
against pi. theta(t) = sum_{n>=1} (lambda_n/lambda_0)^t, and theta(2k) = int int (p-1)^2 dpi dpi.
CR(x,x',y,y') = K(x,y)K(x',y') / (K(x,y')K(x',y)); (C) is sup CR <= 1 + 1/64 (K is continuous and
positive and Haar has full support, so ess sup = sup).

## 0. Verdict in one paragraph

(C) as stated FAILS in a gapped comparison theory: for the massive free lattice field in a box of
side r, with m r = 12, time r/2, and pins restricted to amplitude 1/4 (the size of a compact link
angle), log CR >= (r/a)^2/400 for every even r/a >= 12. This is PROVED by an exact Gaussian
computation; the Lean kernel checked the integer inequality behind it for r/a = 8, ..., 128. In the
same theory the consumer's target theta(2k) <= 1/4096 holds with room to spare, so (C) is strictly
stronger than both the gap and the target. Per the kill rule this is **K1 for (C) as stated**.
On the actual SU(2) trajectory: (i) PROVED: (C) implies a bound on every electric-flux sector
trace at half time. Effective-string spectral data (GUESSED) say this bound fails at the expected
seed size r sqrt(sigma) ~ 3.0-3.2, by a factor of 2 to 4. It is not a mesh effect, and it would pass
for r sqrt(sigma) >~ 3.4. (ii) ARGUED: the mechanism that makes (C) grow like (r/a)^2 in abelian
and free theories, namely linear transmission of coherent pin amplitude, does not carry over to
SU(2). Abelian Cartan pins of that size lie far beyond the Nielsen-Olesen threshold. Whether the SU(2)
cross ratio grows with r/a is UNDECIDED.
The weakest variant found restricts the pins to a set G of vacuum probability at least 1 - 1/16384
and pays for the excluded set through its periodic-torus probability (section 6). Its consumer is
PROVED with every multiplicity counted. It passes the falsifiers. Its first unproved step is (H1): a
bound, uniform over pins in G, on the boundary-to-boundary covariance of the pinned slab at time
separation r/2 (identity (I) in section 1). That is **a covariance at physical separation, restated**.
By the kill rule **this line ends**.

## 1. The implication (C) => Phi_2 <= 1/100, re-derived, and two equivalent readings of (C)

**PROVED (re-derivation of row 2325's step).** Ground-state factors cancel in CR, so CR is the same
four-point ratio for p. Fix x, x'. The function y -> p(x,y)/p(x',y) has mean 1 under the probability
p(x',y)pi(dy), because int p(x,y)pi(dy) = 1. Its sup/inf is at most 1+e (e = 1/64) by (C). So it
lies in [1/(1+e), 1+e]. Hence p(x,y) <= (1+e) p(x',y); integrate in x' against pi (int p(x',y)pi(dx') = 1)
to get p(x,y) <= 1+e. The lower bound is the same with 1/(1+e) >= 1-e. So ||p-1||_inf <= e, and
theta(2k) = ||p-1||^2_{L2(pi x pi)} <= e^2 = 1/4096. theta(2k) = sum_{n>=1}(lambda_n/lambda_0)^{2k} is
the squared Hilbert-Schmidt norm of P_k - Pi, so every eigenvalue is counted with its multiplicity. For
D = 2k or 2k+1, |lambda_n/lambda_0|^D <= |lambda_n/lambda_0|^{2k}, so theta(D) <= theta(2k). The fold identity (A)
of row 2325 gives L_j <= 2 log(1+theta) <= 2/4096 on each shape, and Phi_2 <= (8+4+2+1)*2/4096 = 30/4096 < 1/100
(Lean: `foldBudget`). This assumes the absolute sewing identity Z(B,t) = Tr T_B^t with probability
Haar, as the brief states. The step is correct as written in row 2325.

**PROVED (reading 1: psi-mixing at physical lag).** Let X_0, X_k be two slices at distance k of the
stationary vacuum chain. Then P(X_0 in A, X_k in A') = int_A int_A' p dpi dpi. So (C) implies, for
**every** pair of events A, A' of positive vacuum probability,

    (1 - 1/64) pi(A) pi(A') <= P(X_0 in A, X_k in A') <= (1 + 1/64) pi(A) pi(A').

Conversely, if sup_x (p(x,x) - 1) <= d, then |p(x,y) - 1| <= d (Cauchy-Schwarz on the excited
spectral sum), so CR <= ((1+d)/(1-d))^2. So up to constants, (C) is sup over pins of the pinned return
excess p(x,x) - 1 = sum_{n>=1} (lambda_n/lambda_0)^k h_n(x)^2, with h_n = psi_n/Omega normalized in L2(pi).
theta(k) is the pi-average of that sum. (C) asks for its supremum. The rarer the pin, the larger h_n
can be. This is where (C) and the target part company.

**PROVED (reading 2: covariance identity (I)).** Take k >= 2. Write the slab action as
S = S_first(x, z_1) + S_mid(z_1..z_{k-1}) + S_last(z_{k-1}, y), where S_first contains every plaquette
that touches the slice x. Let x_s (s in [0,1]) be a smooth path in SU(2)^links from x' to x, and y_u
a path from y' to y. Differentiation under the integral (smooth integrand, compact domain) gives

    log CR(x,x',y,y') = int_0^1 int_0^1 Cov^{x_s, y_u}( d_s S_first(x_s, z_1), d_u S_last(z_{k-1}, y_u) ) ds du,     (I)

where Cov^{x,y} is the covariance in the Wilson slab measure with both ends pinned (the bridge).
The two observables are supported on the first and on the last layer. They are separated by k - 1
layers, which is r/2 - O(a) in physical units. So **every complete-cut cross-ratio inequality is a
bound, uniform in the boundary data, on a boundary-to-boundary covariance at time separation r/2**.

## 2. Rejection criteria (fixed before the tests)

- R1 (not a valid target). Reject (C) as a target if some comparison theory violates it with the
  same quantifiers (one fixed r, time r/2, sup over pins, uniformly in the mesh) while its gap stays
  bounded below in physical units uniformly in the mesh. It is rejected outright if the comparator
  also satisfies the target theta(2k) <= 1/4096.
- R2 (failure on the trajectory). Record a failure on the SU(2) trajectory only for a lower bound on
  the actual cross ratio, or for a necessary consequence of (C) that the actual theory violates.
  Label it PROVED or GUESSED. Failure of one method of upper bound is reported as such, never as a
  failure of (C).
- R3 (tail or bulk). A violation that disappears when the pins are restricted to a set of vacuum
  probability >= 1 - eta is a tail failure. It points to a restricted variant. A violation that
  persists on every such set (flux sectors, a two-state label) is a bulk failure.
- R4 (mesh or scale). A violation that grows as a -> 0 at fixed r is a mesh failure. A violation that
  is bounded in the mesh at the given r and absent at larger r is a scale failure.
- R5 (variants). A variant is admissible only if (i) massless Maxwell, weak compact U(1) and weak 5D
  SU(2) violate it, with heuristic cases marked as in row 2325; (ii) the two-state label violates it;
  (iii) the constant per torus is charged by the absolute sewing identity; (iv) it has a proved
  consumer to theta_{B_j}(2k) <= 1/4096 on every shape, with multiplicities. A variant that a massless
  or deconfined comparator satisfies is K3 for its style.
- R6 (end of line). If the first unproved step of a variant is the full or zero-momentum excited
  trace at physical size, the physical gap, or a covariance at physical separation, restated, the line
  ends.

## 3. Falsifier results for (C)

### 3a. Massive free field (gapped comparator)

**Lemma G (PROVED, exact Gaussian).** Take the lattice scalar on (Z/L)^3 x {0..k}, k = L/2, a = r/L,
with action (beta/2) sum[(nabla phi)^2 + (ma)^2 phi^2] and the potential of the two end slices split
half and half (that convention does not touch the cross term). Its Fourier modes decouple. For the
real mode phi = alpha cos(q.n) (q != 0, -q), set s_q = sum_i 4 sin^2(q_i/2) + (ma)^2 and
cosh w_q = 1 + s_q/2. Minimizing over the interior slices (the discrete solution is
phi_tau = [x sinh((k-tau)w) + y sinh(tau w)]/sinh(kw), followed by summation by parts) gives the mixed term
of log K:

    log K(x,y) contains  beta (N_s/2) c_q alpha_x alpha_y,   c_q = sinh w_q / sinh(k w_q) = 1/U_{k-1}(1 + s_q/2),

with N_s = L^3 and U the Chebyshev polynomial of the second kind. The fluctuation determinant does not
depend on the pins. Take pins x = y = +alpha cos(2 pi n_1/L) and x' = y' = -alpha cos(2 pi n_1/L),
with every other mode equal to zero. Then **log CR = 2 beta N_s alpha^2 c_q** exactly, and every pin value
satisfies |phi| <= alpha. Independent check (floating point, GUIDE): a full-lattice Schur complement on
L = 4, 6 reproduces c_q to 12 digits (`gauss_check.out`).

*Uniform growth (PROVED, hand).* Take m r = 12, alpha = 1/4, beta = 1 and any even L >= 12 (so ma <= 1).
Then s_q <= 13, w = 2 arcsinh(sqrt(s)/2) lies in [0.749 sqrt(s), sqrt(s)], and
s <= ((44/7)^2 + 144)/L^2. Hence k w <= 6.78, so sinh(k w) <= 441, while sinh w >= w >= 0.749*12/L.
Therefore log CR = L^3 c_q/8 >= 8.98 L^2/(8*441) >= L^2/393 >= (r/a)^2/400. The elementary constants used are
arcsinh(1.803) > 1.35 and e^6.78 < 881.
*Kernel check.* U_n(1 + s/2) has nonnegative coefficients in s (U_n(1+s/2) = sum_j C(n+1+j, 2j+1) s^j),
so it is increasing in s, and replacing s_q by the rational upper bound above is legitimate. The Lean
theorems `gauss_L8 ... gauss_L128` check the exact integer inequality
50 L M^(k-1) >= M^(k-1) U_{k-1}(1 + sigma/(2M)), with M = 49 L^2 and sigma = 1936 + 49*144, computed by
a subtraction-free recursion. That inequality is equivalent to log CR >= L^2/400 at these pins. A
negative control with 30 in place of 50 is refuted by the kernel for L = 32, 64, 128, as it should be.
GUIDE table (`gauss_check.out`): at m r = 4, 8 and 12, log CR / L^2 tends to
2 alpha^2 (w r)/sinh(w r/2), with w r = sqrt(4 pi^2 + m^2 r^2) (for example 0.00388 at m r = 12, L = 512).

*The comparator is gapped and meets the target (PROVED, elementary).* Its transfer spectrum is
lambda_0 exp(-sum_q n_q w_q), with gap min_q w_q >= 0.749 ma per lattice unit. For the exact Fock trace,
log(1 + theta_B(2k)) = -sum_q log(1 - e^{-2k w_q}). Use w_q >= 0.749 sqrt((mr)^2 + 16|n|^2)/L,
sqrt(A^2+B^2) >= (A+B)/sqrt 2 and |n|_2 >= |n|_1/sqrt 3. At m r = 30 this gives
log(1+theta) <= 38.3 e^{-0.5296*30}/(1 - e^{-22}) < 5e-6 on all four shapes and uniformly in L. (The two
exponentials were evaluated in floating point; the margin is a factor of 50.) GUIDE: at m r = 12,
log(1+theta_cube(2k)) is about 2e-5 for L = 16 and 64. So **(C) fails while theta(2k) <= 1/4096 holds**.
By R1, (C) is not a valid target.

*Source of the cross ratio (PROVED from the formula).* In variance-one coordinates xi_q,
log CR = sum_q [u_q/(1-u_q^2)] (xi_q - xi'_q)(eta_q - eta'_q), where u_q = e^{-k w_q}.
- Time separation: u_q is mesh-uniform at fixed physical time r/2 (k w_q -> sqrt(q^2+m^2) r/2).
- Number of modes: u_q = e^{-k w_q} with k w_q >= 0.37 sqrt((mr)^2 + 16|n|^2) (n the integer momentum),
  so with pins of bounded variance-one size the sum over modes converges uniformly in the mesh.
- **Mode amplitude**: xi = alpha sqrt(beta N_s sinh w) ~ alpha (r/a) sqrt(beta w r). A pin with lattice
  amplitude of order one lies (r/a) standard deviations out, and the (r/a)^2 growth is exactly that
  amplitude squared. The noncompact field without the pin restriction has sup CR = infinity at every
  mesh. This is the Ornstein-Uhlenbeck (Mehler) kernel failing to be bounded.

*Compact angle variables (ARGUED).* Take compact U(1) on links with a Stueckelberg mass term
beta (ma)^2 sum_l (1 - cos theta_l): the London-limit abelian Higgs model in its Higgs phase, gapped at
weak coupling. With the same pins at link amplitude alpha = 1/4, plaquette angles are O(a/r) and link
angles are at most 1/4. The kernel then equals the Gaussian one up to relative corrections of order
alpha^2 per term, plus the monopole and vortex sector, whose activity is e^{-c beta}. The Laplace
estimate gives the same log CR ~ beta alpha^2 (r/a)^2 (w r)/sinh(w r/2). Not proved: uniform control
of the non-Gaussian corrections and of the defect gas in growing volume.

### 3b. The running SU(2) trajectory, coherent pins (semiclassical GUIDE)

Abelian embedding. Cartan configurations (U_1(n) = exp(i sigma_3 alpha cos(2 pi n_2/L)), and so on) solve
the SU(2) field equations whenever they solve Maxwell's equations. So the abelian path is a critical point
of the SU(2) slab action, with the abelian action. If it were the dominant saddle, the Lemma G
formula would give log CR ~ beta alpha^2 (r/a)^2 e^{-pi}, growing with r/a.

It is not a stable saddle. The chromomagnetic field of such a pin is B ~ 2 pi alpha/(a r) in units with
g absorbed, that is B ~ c/r^2 with c ~ 2 pi alpha r/a. Charged (W) fluctuations obey
H = -D^2 - 2 s B. In a pinned slab of length r/2 the lowest Dirichlet time mode adds (2 pi/r)^2.
`no_threshold.py` (GUIDE, one-loop continuum Hessian, background B(y) = B_0 cos(2 pi y/r)) finds the
slab unstable for c > c_* ~ 49. Every pin with link angles alpha >> 8 a/r is therefore far past the
Nielsen-Olesen threshold, and the Gaussian transmission formula does not apply to it. A second
structural point (ARGUED): the Bogomolny bound S >= |Delta CS| for the Chern-Simons functional, whose
gradient is B, gives an abelian helicity barrier that is quadratic in the amplitude. In SU(2) the
functional is defined only modulo 8 pi^2 (large gauge transformations lie in the gauge quotient), so
the barrier is capped at 4 pi^2/g^2. Neither topology nor stability forces the abelian (r/a)^2 growth
in SU(2).

Stable pins (c <= c_*), GUIDE: x^2 ~ c^2/(2 pi g^2(r)) (up to the convention for g), with the coefficient renormalized to the
coupling at scale r. This gives log CR ~ 4 e^{-pi} x^2 ~ 67/g^2(r) at c = c_*. It does not depend on the
mesh, but it is far above log(65/64) = 0.0155 wherever semiclassics applies (small r sqrt(sigma)). At
r sqrt(sigma) ~ 3 the coupling at scale r is of order one and semiclassics is no guide.

**Result 3b: UNDECIDED.** No mesh-growing violation was found on the trajectory. The abelian mechanism
behind the comparator failures is blocked by the nonabelian instability (ARGUED). Whether sup CR stays
bounded in the mesh at fixed r is GUESSED yes, without proof. This is not a counterexample to (C) on the
trajectory. It only shows that the comparator counterexample does not transfer by the obvious route.

### 3c. Flat winding (electric flux) sectors

**Lemma F (PROVED).** Let Z_1 be the centre transformation in direction 1: multiply U_1 on one slice
x_1 = c of the spatial box by -1. It preserves every spatial plaquette, and applied to all time slices it
preserves the slab action. So K(Z_1 x, Z_1 y) = K(x,y), and Z_1 commutes with T. With
P_e = (1 + (-1)^e Z_1)/2, let K_e(x,y) = [K(x,y) + (-1)^e K(x, Z_1 y)]/2 be the kernel of T^k P_e. Put
x' = y' = Z_1 x and y = x in (C), and use symmetry of K and K(Z_1 x, Z_1 x) = K(x,x):

    CR = ((K_0 + K_1)/(K_0 - K_1))^2 (x,x) <= 65/64,  so  K_1(x,x) <= rho_* K_0(x,x),
    rho_* = (sqrt(65/64) - 1)/(sqrt(65/64) + 1) = tanh(log(65/64)/4) in (0.003875, 0.003877]

(Lean: `rhoStar_lower`, `rhoStar_upper`). Integrating over x gives
**Tr(T^k P_1) <= rho_* Tr(T^k P_0)**, and the same holds for every nonzero e in (Z_2)^3 and every
shape. rho_* is exactly Birkhoff's contraction bound for projective diameter log(65/64). This is a
necessary condition for (C) that involves only traces. It does not depend on the choice of pins, so it
is a **bulk** condition in the sense of R3.

GUIDE (GUESSED: Nambu-Goto torelon energy E r = s sqrt(1 - pi/(3s)), s = sigma r^2, and the recalled
SU(2) ratio m_{0++}/sqrt(sigma) ~ 3.8, which also sets theta_0(k) ~ 0.01). Tr(T^k P_1)/Tr(T^k P_0) is
at least about e^{-E r/2}:

| r sqrt(sigma) | E r (flux) | e^{-E r/2} | ratio to rho_* | target's flux part 3 e^{-E r} |
|---|---|---|---|---|
| 3.0  | 8.46  | 0.0146 | 3.8  | 6.4e-4 (exceeds the per-shape budget 1/4096) |
| 3.18 | 9.57  | 0.0083 | 2.2  | 2.1e-4 (within 1/4096) |
| 3.4  | 11.02 | 0.0040 | 1.04 | 4.9e-5 |
| 4.0  | 15.47 | 4.4e-4 | 0.11 | 5.8e-7 |

**Result 3c: GUESSED scale failure on the trajectory.** At the size where the record expects the full
seed (rows 2286 and 2302: about 3.18, with flux 81 percent of the budget), (C) fails its own flux
consequence by a factor of about 2. The cause is the loss in passing from the cross ratio to theta:
the cross ratio is about 1 + 4 e^{-Ek} h^2, while theta(2k) is about e^{-2Ek}. The failure does not grow
with r/a. It disappears at r sqrt(sigma) >~ 3.4, and r may be chosen there (the brief allows any fixed r).

### 3d. Summary for (C)

| Test | Result | Kind (R1-R5) | Label |
|---|---|---|---|
| Massive free field, noncompact, all pins | sup CR = infinity at every mesh | gapped counterexample | PROVED |
| Same, pins with abs(phi) <= 1/4, m r = 12 | log CR >= (r/a)^2/400; target holds | gapped counterexample, mesh, tail | PROVED; kernel-checked for L = 8..128 |
| Compact massive U(1) (Higgs phase), link angles <= 1/4 | log CR ~ beta (r/a)^2 | gapped counterexample, mesh, tail | ARGUED |
| SU(2) trajectory, coherent Cartan pins | abelian growth blocked (NO instability, CS periodicity); no violation found | none | ARGUED / UNDECIDED |
| SU(2) trajectory, flux sectors | (C) => Tr(T^k P_e) <= rho_* Tr(T^k P_0); fails at r sqrt(sigma) ~ 3.0-3.2 | trajectory, scale, bulk | Lemma PROVED; failure GUESSED |
| Maxwell, weak U(1), weak 5D SU(2), two-state label, torus constant | as in row 2325 | (falsifiers pass) | as in row 2325 |

**K1 for (C) as stated** (rule: fails in a gapped comparison theory). In its own scope, (C) at time r/2
is strictly stronger than the target theta(2k) <= 1/4096 (Lemma G with the theta bound).

## 4. What a proof of (C) on SU(2) would have needed (for the record, not attempted further)

Through (I), any proof of (C) is a bound on the bridge covariance between the first and last layers,
uniform in the boundary data, at time separation r/2. Through Lemma F it is also at least as strong as
the flux-sector trace bound at half time. Because the free and abelian comparators fail, such a proof
must use nonabelian structure (the instability or the compact gauge quotient). A convergent expansion,
Gaussian domination or any other argument that also applies to the massive free field cannot prove it
(K3 for that style).

## 5. The variant

Since (C) fails as a tail failure in the gapped comparator (R3), the natural weaker statement restricts
the pins and pays for the excluded set. Averaging instead of restricting gives nothing new:
int int (p-1)^2 dpi dpi = theta(2k), so any pi-average of the cross-ratio defect is the full excited
trace restated (R6).

**Variant V_G.** For a measurable G in X, with constants eps = 1/128, eta_1 = 1/1024, eta = 1/16384,
eta_per = 1/32768:
- (H1) CR(x,x',y,y') <= 1 + eps for all x, x', y, y' in G;
- (H2) b_x := P_x(X_k not in G) = int_{G^c} p(x,y) pi(dy) <= eta_1 for every x in G;
- (H3) pi(G^c) <= eta;
- (H4) eta_per := P^per_{B x 2k}(slice in G^c) <= 1/32768, a probability in the periodic Wilson measure
  on B x (time period 2k).

**Theorem V (PROVED).** (H1)-(H4) imply theta_B(2k) <= 1/4096.
*Proof.* Let x, x', y in G. By (H1) and symmetry, for every y' in G,
p(x,y)/p(x',y) <= (1+eps) p(x,y')/p(x',y'). Multiply by p(x',y') and integrate over y' in G:
p(x,y)(1 - b_{x'}) <= (1+eps)(1 - b_x) p(x',y). The reverse gives
p(x,y)(1+eps)(1 - b_{x'}) >= (1 - b_x) p(x',y). Integrate in x' over G. Symmetry gives
int_G p(x',y) pi(dx') = 1 - b_y, and stationarity gives
beta_G := int_G b dpi = P(X_0 in G, X_k not in G) <= eta. Hence on G x G

    (1 - eta_1)^2 / (1+eps)  <=  p(x,y)  <=  (1+eps)/(1 - 2 eta),

so |p - 1| <= d := max(delta_1, delta_2) with delta_1 = 1 - (1023/1024)^2 (128/129) <= 1/100 and
delta_2 = (129/128)(8192/8191) - 1 <= 1/100 (Lean: `delta1`, `delta2`). Split
theta(2k) = int int (p-1)^2 over G x G and over the rest R. The G x G part is at most d^2. On R,
int int_R (p-1)^2 = int int_R p^2 - (1 - pi(G))^2 - 2 beta_G <= int int_R p^2
<= 2 int_{G^c} p_{2k}(x,x) pi(dx) = 2 tau. Here p_{2k}(x,x) = int p(x,y)^2 pi(dy), by Chapman-Kolmogorov.
Since int_{G^c} p_{2k}(x,x) pi(dx) = Tr(1_{G^c} T^{2k})/lambda_0^{2k} and Tr T^{2k}/lambda_0^{2k} = 1 + theta(2k),
tau = (1 + theta(2k)) eta_per. So theta <= d^2 + 2(1+theta) eta_per, that is,
theta <= (d^2 + 2 eta_per)/(1 - 2 eta_per) <= 1/4096 (Lean: `variantBudget`). QED.
The bound counts every eigenvalue with its multiplicity (it is the Hilbert-Schmidt norm). The excluded
set is paid for through its trace contribution tau, not through pi(G^c) alone: rare pins with large
p_{2k}(x,x) are charged by exactly the periodic-torus weight they carry. The fold identity and
monotonicity then give Phi_2 <= 30/4096 as in section 1, with the absolute sewing identity.

**Falsifiers for V_G (CHECKED by this author; heuristic where marked).**
- Massless Maxwell: **pass** (V_G fails). Take y = x and y' = x'. Then
  log CR = sum_q [u_q/(1-u_q^2)](xi_q - xi'_q)^2 >= [u/(1-u^2)](2 q_eta)^2 for the lowest transverse mode
  (u = e^{-pi}). Since pi(G^c) <= eta, G contains pins with xi >= q_eta and pins with xi <= -q_eta, where
  P(xi >= q_eta) = 2 eta, so q_eta ~ 3.67. This gives log CR >= 2.3 > log(129/128) for every admissible G,
  at every mesh and (by scale invariance) every r. PROVED for the free field.
- Massive free field: V_G holds for m r large (G = product of bands |xi_q| <= R_q with
  R_q^2 ~ 2 log(1/eta_q)). This is **required**: V_G is not stronger than the gap. ARGUED (the per-mode
  bookkeeping is routine and was not written out).
- Weak 4D compact U(1), fixed box, cold: **pass**. The vacuum holonomy (toron) law is spread over the
  moduli, so G contains near-flat pins of two winding classes, and the Laplace argument of row 2325
  applies inside G. Large Coulomb box: as Maxwell (effective photon). ARGUED.
- Weak 5D SU(2): **pass** at a fixed side by the same flat-holonomy test. Large box GUESSED, as in
  row 2325.
- Two-state label: **pass**. The pairs (+, w) and (-, w) both lie in G for a set of w of probability
  >= 1 - 4 eta, and their cross ratio is ((1+u)/(1-u))^2. The label is charged unless u < 1/514 (that is, ((1+u)/(1-u))^2 <= 129/128).
- Constant per connected torus: the hypotheses are normalized and miss it. The absolute sewing identity
  charges it, exactly as for (C).
- Flux sectors on SU(2): Lemma F localizes to G (integrate over G ∩ Z_1 G, which has probability
  >= 1 - 2 eta). V_G therefore still needs Tr(T^k P_e) ~< rho_* Tr(T^k P_0) at half time, and the
  restriction does not cure the scale failure of 3c. The choice r sqrt(sigma) = 4 does.
No massless or deconfined comparator satisfies V_G, so there is no K3.

## 6. Attack on V_G at the named scale

Family: (Oct), the October construction at its own coupling beta = C.path.beta N p N, on its good
meshes. Consumer: row 2245 (checked by rows 2260 and 2274). It gives a gap of at least log(10/7)/(2r).
Named scale: r with r sqrt(sigma) = 4 (GUIDE only; any fixed r works for the consumer). There the flux
necessary condition of Lemma F has a margin of about 9 (table in 3c). Sectors: all of them. No centre
averaging and no projection; the four shapes B_j; multiplicities through Theorem V.

The four hypotheses at that scale, uniformly in the mesh:
- (H1) By (I), sup over x, x', y, y' in G of
  int int Cov^{bridge}(d S_first, d S_last) ds du <= log(129/128): a covariance in the pinned Wilson slab
  B x [0, r/2] between its two boundary layers, at time separation r/2, uniform over boundary data in G.
- (H2) uniform escape from G in time r/2, for pins in G (a physical-scale conditional probability).
- (H3), (H4) the vacuum and periodic-torus probabilities of G^c, at physical scale.

**First unproved step: (H1).** By identity (I) it is a covariance at physical separation, restated,
and even uniform over pins in G (stronger than the vacuum covariance). Taken together, (H1)-(H4) imply
theta(2k) <= 1/4096 on every shape. So the variant is at least as hard as the full excited trace
at physical size. **By the kill rule (R6), the complete-cut line ends here.** No upper-bound source in
the record reaches (H1) at r sqrt(sigma) = 4 on the running coupling (section 7).

## 7. Sources of the upper bounds

| Bound used | Source |
|---|---|
| (C) => theta(2k) <= 1/4096; Theorem V | Stationarity, symmetry and Cauchy-Schwarz of the normalized density (algebra; no physical input). Fold identity (A) and absolute sewing: row 2325, cited, unchecked there |
| Lemma G, mixed term of log K | Exact Gaussian integration (Schur complement, discrete Mehler kernel). No expansion |
| theta(2k) of the massive field | Exact Fock trace plus elementary inequalities |
| Lemma F | Exact centre symmetry and sector decomposition of the actual Wilson transfer |
| 3b instability threshold c_* ~ 49 | One-loop continuum Hessian around a Cartan background (GUIDE) |
| 3c spectral numbers | Nambu-Goto effective string and recalled lattice ratio m_{0++}/sqrt(sigma) ~ 3.8 (GUESSED); rows 2286 and 2302 (dilute glueball/torelon model, GUESSED there) |
| Candidates for (H1), not usable | **Convergent expansion**: KP or cluster at small beta, or the conditional-law comparison of row 1843 at beta <= 88/201; the trajectory has beta ~ (11/(3 pi^2)) log(r/a) -> infinity. **Kernel minorization** (row 667): degenerates like exp(c beta D^3). **Extensive anchor** (rows 2299, 2306): holds only at inverse coupling >= 2^1600, at sizes far below r sqrt(sigma) = 4. **Variational gluing**: gives lower bounds on Z, the wrong direction for (H1). **Weak-coupling RG** (Balaban type): controls the slab only while the running coupling is small, which fails before the scale r |

## 8. Answers to the brief's questions, item by item

1a. The cross ratio of the massive free field is not uniform in the mesh. With pins of compact size,
log CR grows like beta (r/a)^2 (m r) e^{-m r/2}. It comes from **mode amplitude**, not from the number of
modes or from time separation. Gapped counterexample: PROVED for the noncompact field with restricted
pins, ARGUED for the compact (Higgs-phase) version.
1b. On the running Wilson trajectory with coherent Cartan pins, the abelian estimate would grow like
(r/a)^2. Those pins are Nielsen-Olesen unstable (threshold c_* ~ 49 in B = c/r^2), so the estimate is not
valid. No growth with r/a was established. Stable pins give a mesh-independent but large semiclassical
violation, valid only at small r sqrt(sigma). UNDECIDED, and not a counterexample on the trajectory.
1c. Flux sectors: PROVED necessary condition; GUESSED failure by a factor of about 2 to 4 at
r sqrt(sigma) ~ 3.0-3.2; GUESSED pass above about 3.4. A scale failure on the trajectory, not a mesh
failure.
Verdict: (C) fails with a counterexample in a gapped theory: **K1**.
3. Variant V_G with a PROVED consumer (Theorem V), passing the falsifiers. Its first unproved step, (H1),
is a covariance at physical separation, restated. **The line ends (R6).**

## 9. Files, Lean and provenance

Folder `<tmp>
- `gauss_check.py`, `gauss_check.out`: Schur-complement check of c_q, scaling table, theta of the massive field (GUIDE).
- `no_threshold.py`, `no_threshold.out`: Nielsen-Olesen threshold (GUIDE).
- `lean_inputs.py`: integer pre-check of the Lean statements and of the U_n recursion against Chebyshev.
- `R2328.lean` (SHA-256 d8c200998f7f0e183736e1d25b8c80f7ea869c13ece7ef705b02e767b6e4f11c), `R2328.lean.out`;
  `R2328_negcontrol.lean`, `R2328_negcontrol.out` (the negative control, expected to fail, does fail).

Lean 4.36.0 (commit 611c117bfaf7), run on the Mac mini in "/Volumes/SANDISK SSD/lean-replay/r2328" with
`lean -j1 -M 4000`, after memory_pressure reported 69 percent free. Exit 0. Plain `decide` over Nat; no
native_decide, no sorry. What the kernel checked:
gauss_L8..gauss_L128: 50 L M^(k-1) >= (UV M sigma (k-1)).1 for L = 8, 16, 32, 64, 128, with M = 49 L^2,
k = L/2, sigma = 8992, where UV is the subtraction-free recursion for M^n U_n(1 + sigma/(2M)).
rhoStar_lower/upper: 64 (10^6 + 3875)^2 <= 65 (10^6 - 3875)^2 and 64 (10^6 + 3877)^2 > 65 (10^6 - 3877)^2.
delta1, delta2, variantBudget: the three constant inequalities of Theorem V. foldBudget: 100*30 <= 4096.
The kernel did not check the analytic steps: the Gaussian minimization, monotonicity of U_n, the sine
bound, or the link from these integers to log CR. Those are hand proofs above.
`#print axioms` output, verbatim:

```text
'Row2328.gauss_L8' does not depend on any axioms
'Row2328.gauss_L16' does not depend on any axioms
'Row2328.gauss_L32' does not depend on any axioms
'Row2328.gauss_L64' does not depend on any axioms
'Row2328.gauss_L128' does not depend on any axioms
'Row2328.rhoStar_lower' does not depend on any axioms
'Row2328.rhoStar_upper' does not depend on any axioms
'Row2328.delta1' does not depend on any axioms
'Row2328.delta2' does not depend on any axioms
'Row2328.variantBudget' does not depend on any axioms
'Row2328.foldBudget' does not depend on any axioms
```

RESULT: K1 for (C) as stated. PROVED (one model, unchecked): in the gapped massive free field (m r = 12,
pins of compact size 1/4), log CR >= (r/a)^2/400 at time r/2 for every even r/a >= 12 (Lean-checked
integer core for r/a = 8..128), while theta(2k) <= 1/4096 holds there. So (C) is stronger than both the
gap and the target. Also PROVED: (C) => Tr(T^k P_e) <= rho_* Tr(T^k P_0) (rho_* ~ 1/258) in every flux
sector, which effective-string data (GUESSED) violate at r sqrt(sigma) ~ 3.0-3.2 but not above 3.4. On the
SU(2) trajectory the abelian (r/a)^2 mechanism is blocked by the Nielsen-Olesen instability (ARGUED), and
mesh growth is UNDECIDED. The weakest variant V_G (pins in a set of vacuum probability >= 1 - 1/16384, with
the excluded set paid through its periodic-torus weight) has a PROVED consumer to theta_B(2k) <= 1/4096 with
every multiplicity, and passes the falsifiers. Its first unproved step, (H1) at r sqrt(sigma) = 4 on the
October family, is a uniform pinned-slab covariance between the boundary layers at physical separation r/2
(identity (I)): a covariance at physical separation, restated. The complete-cut line ends.
