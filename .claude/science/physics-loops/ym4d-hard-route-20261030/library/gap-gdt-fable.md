lead: anthropic/claude-fable-5-2/high mac-mini-worker
lease_until: 2026-12-01T05:09:28Z

# gap-gdt-fable — queue row 1955: the integrated curvature bound (GD-T) after k block steps

Worker file, written section by section. Pinned commit 8c9848ec7, branch claude/ym4d-hard-route.
Started 2026-11-30T17:09:28Z (clock read with `date -u`). Not committed, not pushed (worker has no push rights).

Labels: PROVED (full argument in this file, or in a file cited by line and re-read in this run),
CITED (published source, named), ARGUED (argument with a named gap), GUESSED.

Status: see the last section on file; the file grows section by section.

## 1. Check of Theorem GD (row 1949), done before building on it

Read in full: `library/gap-wpar-fable.md` (row 1949), `library/gap-weak-step2-fable.md` (row 1859),
`GOAL.md`, FINISH.md header and row 1955.

**Check of Theorem GD, `library/gap-wpar-fable.md` L140-L238: HOLDS (read line by line by the same
model in a new session; this is not an independent check).** Steps re-derived:

- Step 1. (2 pi/y)^2 N(0, 1/y) * N(0, s) at K gives (1 + y s)^(-2) exp(-(y/2)|K|^2/(1 + y s)). Correct.
- Step 2. With N_mu >= 4 the layers t, t+1, t', t'+1 are four different layers, so the end sites of the
  crossing links are distinct and are not start sites of crossing links. The gauge map sets the
  crossing links to 1. A plaquette not in P_1 or P_2 has two crossing links and
  q_p = |alpha_p - beta_p|^2/2. The reflection maps t+1 to t and t' to t'+1. Correct.
- Step 3. I(c) is real and positive. |exp(-i sum <k, c>)| = 1, so the Schwarz bound does not depend
  on c. The two factors are Zhat(S_1 s.) and Zhat(S_2 s.) with w_0(q) = exp(-y q) on X. Correct.
- Step 4. Zhat <= prod (1 + y s_p)^(-2) gives a maximiser. The count
  n(S_1 s*) + n(S_2 s*) = 2 (n(s*) - n(s* on X)) is right. Correct.
- (GD1) to (GD4): correct as consequences.

One limit of the statement, used below: Theorem GD needs every period even and at least 4.

## 2. First consideration of the attack (written before the attack; revised in section 3)

- 2026-11-30T17:25Z (date -u at the append): this section holds the first analysis. Each item is
  ARGUED unless a later section proves it. It records which roads were weighed, so that a later
  session does not weigh them again.

**What (GD-T) is.** For W = one plaquette it says that the block-averaged plaquette at scale L^k has
cost of order 1/y_k with an exponential tail. With y in the place of y_k and W arbitrary it is the
large-field half of ultraviolet stability at every scale of the weak zone. I found no way to refute
it: the cheap ways to make a coarse large field (a coherent coarse field, a small polar radius
r_c, a thin centre vortex) all cost a multiple of y or of y_k in the exponent.

**Why no soft tool reaches all scales (the precision count).** Take W = all coarse plaquettes. Then
(GD-T) is a bound c_0 per coarse cell on log(Z_tilted/Z), that is c_0 L^(-4k) per fine site. A
coherent coarse field with flux of order 1 per coarse plaquette costs y/2 per coarse cell, that is
y L^(-4k)/2 per fine plaquette (marginality in D = 4, Lemma T). Every tool on file bounds the
free energy with a slack of order 1 per fine plaquette (the constant 2 against 3/4 in (GD1)). So
each of them stops where L^(4k) is of order y (Theorem FS, Remark OPT). To pass that scale a proof
must know the fluctuation integral in a background to an accuracy of order 1 per coarse cell. No
correlation inequality can supply this with the right sign: asymptotic freedom says that the
fluctuation integral grows with the background (the coupling falls), so "the fluctuation integral
is largest at zero background" is false at one loop.

**Roads weighed and where each stops.**

| Road | What it gives | Where it stops |
|---|---|---|
| (GD1) + deterministic domination (Theorem FS) | product-form exponential moments | L^(4k) of order y |
| Chessboard on the fine Wilson law, cells of side about 2 L^k | reduces every W to the periodic pattern W = all | the periodic pattern is the coherent field; same limit |
| Convexity of log W(R, T) in T from reflection positivity (Seiler's argument) with (GD2) | E[q(R x T loop)] <= 2 R T/y, first moment only | R T of order y; no exponential tail (a Fourier lower bound allows a mixture with Haar) |
| Exact shift identity E[exp(-y (S(U e^a) - S(U)))] = 1 (Haar invariance, fixed or triangular a) | sub-Gaussian bounds on the smeared equation-of-motion field | the Hessian term <F, [a, a]> has no deterministic bound of coarse size; its mean is the one-loop running |
| Gaussian domination in one direction with sources fixed in the temporal frame (operator bound for the electric field along a time line) | exponential tails for 1 x T loops with rate y d/T | proved only for the ground state (time extent to infinity); Polyakov loops block the torus proof; no common frame across spatial links |
| Induction over scales with a diagonal hypothesis | loses L^4 per step | the hypothesis must hold curvature in a common frame; that is the effective action |

**Decision.** The all-scale statement needs the renormalization group with explicit constants. It
is not a one-lemma statement. Sections 3 onward do three things: (a) fix the statement so that it
is well posed, (b) prove the strongest product-form statement for the block variable V^(k) itself
that the tools reach, and the one new common-frame bound (time direction), (c) state the next
necessary statement as one inequality.

## 3. The statement, made well posed

**Objects.** D = 4, group SU(2), unit quaternions in R^4, q(u) = 1 - Re u = |1 - u|^2/2.
The block map is the cell-averaged block of row 1859, section 3
(`library/gap-weak-step2-fable.md` L51-L55) with the delta kernel: for a coarse link c = (y, mu),

    W_c(U) = L^(-4) sum over x in B(y) of h_(c,x),
    h_(c,x) = U(Gamma(y, x)) U([x, x + L e_mu]) U(Gamma(y + L e_mu, x + L e_mu))^(-1),

and V_c = W_c/|W_c| (defined off a null set, Lemma A item 1 there). V^(0) = U and V^(k) is the
block map applied to V^(k-1). The fine law is the Wilson law at y on a torus whose periods are
even, at least 4, and multiples of L^k.

**(GD-T; s, c) at scale k.** For every set W of plaquettes of the k-th coarse lattice,
E[exp(s y_k sum over P in W of q(V^(k)_P))] <= exp(c |W|).

Three remarks fix what the statement can mean.

1. **Trivial range (PROVED).** q <= 2, so (GD-T; s, c) holds at scale k whenever 2 s y_k <= c. The
   statement has content only where y_k > c/(2 s). So a floor y_a <= c_0/(2 s_0) is no floor.
2. **Monotone in the coupling (PROVED).** The left side grows with y_k. So the form with y in the
   place of y_k implies the form with any y_k <= y.
3. **The name "running coupling" needs a formula (ARGUED; recalled coefficients, not load-bearing).**
   With the one-loop formula y_k = y - b k log L, b = 11/(3 pi^2), the statement for every y >= y_a
   is expected to be false for very large y. The two-loop flow is
   dy/d(log l) = -b - b_1/y with b_1 = 17/(3 pi^4), so the true coupling at scale l is about
   y - b log l - (b_1/b) log(y/y_l), with b_1/b = 17/(11 pi^2), about 0.157. At y = 2^2800 the last
   term is about 300 units of beta, that is about 1170 dyadic steps. Where the one-loop y_k is a
   moderate y_a, the true coupling is then far below y_a. A correct statement defines y_k by a
   recursion that holds the two-loop term, or it asks for k <= (y - y_a)/(b log L) - C log y.
   The step count of row 1751 changes by this amount (small against 2^2800, large against a
   moderate y_a).

In what follows I write the results with y itself (remark 2) and an explicit s that depends on k.

## 4. Theorem TG: Gaussian domination in the temporal frame (a common-frame bound in one direction)

Row 1949 proved that Theorem GD holds only diagonal information (its 6.2 (a)) and asked for a
bound on curvatures carried to a common frame. This section proves one for the frame carried along
time lines. It gains one power of the scale: l^3 in the place of l^4. It does not reach all scales.

On file before (CITED): `library/gap-d2-inputs.md` L111-L143 proves a Lemma GD and an infrared
bound for a pinned slab (row 1000); `library/gap-crux-fp.md` L236 lists infrared bounds as "wrong
quantity" for decay. PR 10114, `agents/ym4d-proof/TQ55.md` L231-L238 (read through Appendix B of
row 1949) says, ARGUED there, that in temporal gauge the time-like plaquettes have the
Frohlich-Simon-Spencer form in one direction, and that the torus keeps Polyakov loops. I found no
proof of the statement below and no use of it for loops. Greps: "temporal gauge" 20+ library files,
none with an exponential bound for 1 x T loops; "GD-T" only rows 1949 and 1955; open-core.md 0.

### 4.1 Setting

Sigma is a finite spatial lattice (here the torus (Z/N_s)^3; the proof uses nothing of it). E is
its set of links. A spatial configuration is phi in SU(2)^E. S(phi) is the sum of q over the
spatial plaquettes. H = L^2(SU(2)^E, Haar). For h in (R^4)^E put

    T_h(phi, phi') = exp(-y S(phi)/2) prod over l in E of exp(-(y/2) |phi_l - phi'_l - h_l|^2) exp(-y S(phi')/2),

and T_0 = T_(h = 0). T_0 is the transfer operator of the Wilson law in temporal gauge: with the
time-like links at 1, a time-like plaquette over the spatial link l between times t and t+1 has
q = |phi_(t,l) - phi_(t+1,l)|^2/2. The torus with time period N has Z_N = Tr((T_0 Pi)^N) = Tr(Pi T_0^N),
with Pi the projection on gauge-invariant functions (the integral over one layer of time-like links).

T_0 has a continuous, strictly positive kernel on a compact space. So it is compact and positivity
improving, its largest eigenvalue lambda_0 is simple, and its eigenfunction Omega can be taken
strictly positive (Jentzsch's theorem; CITED). Omega is gauge invariant, because its gauge
transforms are positive eigenfunctions for lambda_0. T_0 is positive semi-definite (4.2, step 1).

**The ground-state law.** For a bounded function F of (phi_0, ..., phi_T):

    E_gs[F] = lambda_0^(-T) integral of Omega(phi_0) prod_(t < T) T_0(phi_t, phi_(t+1)) F(phi_0, ..., phi_T) Omega(phi_T) prod_t dphi_t.

It is the limit, as the time period N goes to infinity with Sigma fixed, of the torus expectation
of F, for F gauge invariant and read in the gauge with the time-like links of the window at 1
(ARGUED: T_0 is trace class by Mercer's theorem and Pi T_0^n/lambda_0^n tends to the projection on
Omega in trace norm). Write K_(t,l) = phi_(t,l) - phi_(t+1,l) in R^4, the chord of the time-like
plaquette over l at layer t, in the temporal frame.

### 4.2 Statement and proof

**Theorem TG (PROVED here; author only).** For every T >= 1 and every family h = (h_(t,l)) in R^4,
t = 0, ..., T-1, l in E:

    E_gs[ exp( y sum_(t,l) <h_(t,l), K_(t,l)> - (y/2) sum_(t,l) |h_(t,l)|^2 ) ] <= 1.

Proof. Step 1 (factorisation). For a, a' in R^4: integral over psi in R^4 of
exp(-y |a - psi|^2) exp(-y |psi - a'|^2) = (pi/(2y))^2 exp(-(y/2) |a - a'|^2). Put
K = L^2((R^4)^E, Lebesgue), kappa = (pi/(2y))^(2|E|), and A : H -> K,

    (A f)(psi) = integral of prod_l exp(-y |psi_l - phi_l|^2) exp(-y S(phi)/2) f(phi) dphi.

A is bounded (a bounded kernel times a Gaussian in psi). Let tau_h be the unitary translation
(tau_h u)(psi) = u(psi - h) on K. By the identity, for all h,

    T_h = kappa^(-1) A^* tau_h A,     in particular T_0 = kappa^(-1) A^* A >= 0.

So ||A||^2 = ||A^* A|| = kappa lambda_0, hence ||A A^*|| = kappa lambda_0 and ||A Omega||^2 = kappa lambda_0
for the normalised Omega.

Step 2. The expectation in the theorem is, by the definition of E_gs and of T_h,

    lambda_0^(-T) <Omega, T_(h_0) T_(h_1) ... T_(h_(T-1)) Omega>
      = lambda_0^(-T) kappa^(-T) <A Omega, tau_(h_0) (A A^*) tau_(h_1) (A A^*) ... (A A^*) tau_(h_(T-1)) A Omega>.

There are T - 1 factors A A^*. The translations are unitary. So the modulus is at most
lambda_0^(-T) kappa^(-T) ||A Omega||^2 ||A A^*||^(T-1) = 1. QED

What the proof reads. The time-like weight is a Gaussian of the chord in R^4, and the state is
the ground state. Nothing else: not the spatial action, not the spatial lattice, not the
dimension, not the group (for a compact group of unitary matrices use the real matrix space).

The sources are fixed vectors in the temporal frame, at all layers of the window at once. So the
bound holds second moments between different layers over the same spatial link:
E_gs[<a, K_(t,l)> <a', K_(t',l)>] is not zero by symmetry. Between different spatial links the
second moments vanish (the time-independent gauge group remains).

**Not proved on a torus.** With a finite time period the reflection proof of Theorem GD works for
sources in one frame only while no frame-connected strip of sources meets both planes of the
reflection pair, and the reflected configurations leave this class. The obstacle is the layer of
Polyakov loops (the same obstacle as in the passage of PR 10114). I do not know whether the bound
holds on a torus with a factor 1 + O(T/N).

### 4.3 Corollaries (PROVED from Theorem TG)

**(TG1) Quadratic forms.** Let M be a real symmetric matrix on the index set {(t, l)}, M >= 0,
||M|| < 1. Then E_gs[exp((y/2) <K, M K>)] <= det(1 - M)^(-2) <= exp(2 tr M/(1 - ||M||)).
Proof. Let g be Gaussian on (R^4)^(index set) with covariance 1/y times the identity. Then
exp((y/2) <K, M K>) = E_g[exp(y <M^(1/2) g, K>)]. By Theorem TG with h = M^(1/2) g and Fubini, the
expectation is at most E_g[exp((y/2) <g, M g>)] = det(1 - M)^(-4/2). The last bound is
-log(1 - m) <= m/(1 - ||M||) on the eigenvalues. QED

So in the temporal frame the chord field K has covariance at most 1/y as an operator, along time.
This is the non-abelian form, in one direction, of the white-noise bound of row 1949, 6.2.

**(TG2) Thin loops.** For the 1 x T loop C over a spatial link, and 0 <= s < 1:

    E_gs[exp(s y q(U_C)/T)] <= (1 - s)^(-2),   so   P_gs(q(U_C) >= d) <= (1 - s)^(-2) exp(-s y d/T).

Proof. In the temporal frame U_C = phi_(0,l) phi_(T,l)^(-1), so 2 q(U_C) = |sum_(t < T) K_(t,l)|^2.
Use (TG1) with M = (s/T) times the all-ones matrix on the T layers of l. It has one non-zero
eigenvalue, s. QED
Compare: (GD1) with Lemma N gives E[exp(s y q(U_C)/T)] <= (1 - s)^(-2T), a constant that grows
with T. So the diagonal bound is useful for T^2 below y d, and (TG2) for T below y d. In D = 2
the loop is a walk of T independent steps and (TG2) has the true order.

**(TG3) Theorem FS-T: time-like averaged loops up to l^3 of order y.** Let l divide N_s, let W be
a finite set of time-like coarse plaquettes of scale l (cell Y, plane (0 i)), and let c_l(Y) be the
cell-averaged loop cost of row 1949, section 5. Then for 0 < s < 1

    E_gs[exp(s y sum over Y in W of c_l(Y))] <= exp(4 s l^3 |W|/(1 - s)),

and for l^3 <= y d/16:  P_gs(c_l(Y) >= d for all Y in W) <= exp(-y d |W|/4).

Proof. Fix the plane (0 i). For a site z let lambda_j(z), j = 0, ..., l-1, be the i-links from
z + j e_i to z + (j+1) e_i in the time slice z_0, and Delta_lambda(t_0) = phi_(t_0,lambda) - phi_(t_0+l,lambda)
= sum over t in [t_0, t_0 + l) of K_(t,lambda). In the temporal frame the l x l loop at z is
Phi(z_0) Phi(z_0 + l)^(-1), with Phi(t) the ordered product of the phi_(t,lambda_j(z)). Change one factor
at a time. Multiplication by a unit quaternion is an isometry of R^4. So

    sqrt(2 q(U_(C(z)))) = |Phi(z_0) - Phi(z_0 + l)| <= sum_j |Delta_(lambda_j(z))(z_0)|,
    q(U_(C(z))) <= (l/2) sum_j |Delta_(lambda_j(z))(z_0)|^2.

A strip (lambda, t_0) is lambda_j(z) at z_0 = t_0 for exactly l pairs (z, j), and each z lies in
one cell. So sum_(Y in W) c_l(Y) <= l^(-4) (l/2) l sum over strips sigma in Str(W) of |Delta_sigma|^2,
where Str(W) is the set of strips that occur, and |Str(W)| <= l (2l - 1) l^2 |W| <= 2 l^4 |W|. Now
sum_sigma |Delta_sigma|^2 = <K, M' K> with M' the sum over sigma = (lambda, t_0) of the all-ones
matrix on the layers [t_0, t_0 + l) of lambda. Each layer lies in at most l of these intervals, so
every row sum of M' is at most l^2, hence ||M'|| <= l^2, and tr M' = l |Str(W)|. Use (TG1) with
M = s l^(-2) M': ||M|| <= s and tr M <= 2 s l^3 |W|. The second claim is Markov with s = 1/2. QED

Reading. Theorem FS (row 1949) has l^4 here. The gain of one power of l is the frame along
time. The loss that remains is the Schwarz step over the l spatial links of a loop, where no
common frame is available. An abelian guide for the ladder (ARGUED): frames along no direction
give l^4 (Theorem FS), along one direction l^3 (FS-T), the convexity of log W(R, T) in both
directions gives l^2 for first moments (rows 1155 and 1434 hold the rectangle inequality
W(R, T) >= W(1, 1)^(R T); with (GD2) it reads E[q(R x T loop)] <= 2 R T/y), and the block-averaged
field with a frame in all four directions is the statement (GD-T), scale-free.

- 2026-11-30T17:34Z (date -u at the append): sections 3 and 4 written.

## 5. The block variable itself: Lemma POLAR and Theorem BV

Theorem FS of row 1949 bounds the averaged loop cost c_l, a function of the fine field. Row 1949
(section 5) left open a deterministic comparison for the polar block variable. This section
writes it. It gives (GD-T) for V^(k) with an s that falls geometrically in k. It is an entry
statement, like Theorem FS.

Notation. |.| is the norm of R^4 on quaternions. For unit quaternions |a b - a' b'| <= |a - a'| + |b - b'|,
|a^(-1) - b^(-1)| = |a - b|, |1 - a b| <= |1 - a| + |1 - b|, |1 - g a g^(-1)| = |1 - a|, and
|1 - a|^2 = 2 q(a). Put B_L = L^2 + 12 L (L - 1) and M_L = 1 + 24 (L - 1). For L = 2: B_2 = 28, M_2 = 25.

**Lemma POLAR (PROVED; deterministic; any lattice gauge field with all r_c > 0).** One block step of
side L in D = 4. For every coarse plaquette P there are weights beta^P_p >= 0 on the fine
plaquettes with

    |1 - V_P| <= sum_p beta^P_p |1 - U_p|,   sum_p beta^P_p <= B_L for every P,   sum_P beta^P_p <= M_L for every p.

Hence q(V_P) <= B_L sum_p beta^P_p q(U_p).

Proof. (a) A 1 x L rectangle R spanned by plaquettes p_0, ..., p_(L-1) has
|1 - U_R| <= sum_k |1 - U_(p_k)|: U_R is the holonomy of the 1 x (L-1) rectangle times a conjugate of
U_(p_(L-1)) (or of its inverse); use |1 - a b| <= |1 - a| + |1 - b| and induction.

(b) Let c = (y, mu), x in B(y), and Gamma(y, x) = gamma_1 ... gamma_m with sites x_0 = y, ..., x_m = x.
Let S_j = [x_j, x_j + L e_mu] and gamma'_j = gamma_j + L e_mu. Put
g_j = U(gamma_(j+1) ... gamma_m) U(S_m) U(gamma'_(j+1) ... gamma'_m)^(-1), so g_0 = h_(c,x), g_m = U(S_m), and
g_(j-1) = U(gamma_j) g_j U(gamma'_j)^(-1). Then

    g_(j-1) - U(S_(j-1)) = U(gamma_j) [g_j - U(S_j)] U(gamma'_j)^(-1) + [U(gamma_j) U(S_j) U(gamma'_j)^(-1) - U(S_(j-1))].

The last bracket has norm |U(R_j) - 1| with R_j the closed path gamma_j S_j gamma'_j^(-1) S_(j-1)^(-1).
If gamma_j has direction mu, then gamma_j S_j and S_(j-1) gamma'_j are the same path and the
bracket is 0. If gamma_j has a direction rho other than mu, R_j is the 1 x L rectangle in the
plane (rho mu) at x_(j-1), and (a) applies. So, with Sigma(c, x) the set of the plaquettes
(x_(j-1) + k e_mu; rho_j, mu), k in [0, L), over the steps j with rho_j not mu:

    |h_(c,x) - h_(c,y)| <= sum over p in Sigma(c, x) of |1 - U_p|.

Different steps give different plaquettes. The mean over x in B(y) of |Sigma(c, x)| is
L times the mean number of steps in the three other directions, that is 3 L (L - 1)/2.

(c) Put delta_c = mean over x in B(y) of |h_(c,x) - h_(c,y)|. Then |W_c - h_(c,y)| <= delta_c, so
r_c >= 1 - delta_c and |V_c - W_c| = 1 - r_c <= delta_c. Hence |V_c - h_(c,y)| <= 2 delta_c.

(d) Let P = (y; mu, nu) with links c_1, ..., c_4. The products of the four h_(c_i, base of c_i) and of the
four V_(c_i), with the same inverses, are U_(C(y)), the L x L loop at y, and V_P. So

    |1 - V_P| <= |1 - U_(C(y))| + sum_i |V_(c_i) - h_(c_i, base)| <= sum over p in S(y) of |1 - U_p| + 2 sum_i mean_x sum over p in Sigma(c_i, x) of |1 - U_p|,

by Lemma N of row 1859 in its first form (the lasso bound) for the first term. This defines
beta^P_p = 1[p in S(y)] + 2 sum_i mean_x 1[p in Sigma(c_i, x)]. Row sum: L^2 + 2 . 4 . 3 L (L - 1)/2 = B_L.

(e) Column sum. A fine plaquette lies in S(y) for at most one coarse plaquette (its plane and the
two transverse coordinates fix y). For the second term: a coarse link lies in 6 coarse
plaquettes. Let p = (z; rho, mu). For each of the two choices of the direction called mu, and
each k in [0, L), there is one site w = z - k e_mu and one coarse link c = (y, mu) with w in B(y),
and the fraction of x in B(y) whose path has a rho-step at w is at most (L - 1)/L. So the sum
over c of mean_x 1[p in Sigma(c, x)] is at most 2 L (L - 1)/L, and sum_P beta^P_p <= 1 + 2 . 6 . 2 (L - 1) = M_L.

(f) q(V_P) = |1 - V_P|^2/2 <= (1/2) (sum_p beta^P_p) (sum_p beta^P_p |1 - U_p|^2) <= B_L sum_p beta^P_p q(U_p). QED

**Theorem BV (PROVED from Lemma POLAR and (GD1); author only).** Wilson law at any y > 0, torus with
periods even, at least 4 and multiples of L^k, k >= 1. For every set W of plaquettes of the k-th
coarse lattice:

    E[ exp( s_k y sum over P in W of q(V^(k)_P) ) ] <= exp( c_k |W| ),   s_k = 1/(2 (B_L M_L)^k),   c_k = 2 (B_L/M_L)^k.

Hence P( q(V^(k)_P) >= d for all P in W ) <= exp( -|W| (y d - 4 B_L^(2k))/(2 (B_L M_L)^k) ).

Proof. Lemma POLAR holds for the field V^(j-1) and its block field V^(j), for each j. Compose the
weights: |1 - V^(k)_P| <= sum_p b_(P,p) |1 - U_p| with b the product of the k weight matrices. Its
row sums are at most B_L^k and its column sums at most M_L^k. As in (f),
q(V^(k)_P) <= B_L^k sum_p b_(P,p) q(U_p). Put Omega_p = sum over P in W of b_(P,p) <= M_L^k; then
sum_p Omega_p <= B_L^k |W|. With t_p = s_k B_L^k Omega_p <= 1/2, (GD1) and -log(1 - t) <= 2 t on [0, 1/2]:

    E[exp(s_k y sum_W q(V^(k)_P))] <= prod_p (1 - t_p)^(-2) <= exp(4 s_k B_L^k sum_p Omega_p) <= exp(4 s_k B_L^(2k) |W|) = exp(c_k |W|).

The second claim is Markov. QED

**What Theorem BV says about (GD-T).**

- **k = 1: (GD-T; s_0, c_0) holds at the first scale for every y > 0, every torus as above and
  every W, with s_0 = 1/(2 B_L M_L) and c_0 = 2 B_L/M_L.** For L = 2: s_0 = 1/1400, c_0 = 56/25.
  No floor is needed. This is the bare-law half of (E2) of row 1859 for the block variable itself.
- **k >= 2: (GD-T) holds with s_0 replaced by s_0 (B_L M_L)^(-(k-1)).** By remark 1 of section 3 it
  has content while y d > 4 B_L^(2k) for the level d of interest. For L = 2 that is 784^k. So the
  reach is k <= log(y d/4)/(2 log B_L), a number of scales of order log y. The weak zone has about
  y/(b log L) scales. Theorem BV does not move the weak endpoint.
- The constants are crude. Comparing V_P with the mean of the translated loops in the place of one
  loop would bring the loss per step from B_L^2 near L^4, the value of Theorem FS. It cannot go
  below L^4 with (GD1) (Remark OPT of row 1949). I did not write this refinement: it changes
  the reach by a constant factor in log y only.

Twins. Lemma POLAR is deterministic and holds for any compact group of unitary matrices with the
Hilbert-Schmidt norm, and in any dimension with other counts. Theorem BV then holds wherever (GD1)
holds: U(1), every D. Supporting only.

- 2026-11-30T17:36Z (date -u at the append): section 5 written.

