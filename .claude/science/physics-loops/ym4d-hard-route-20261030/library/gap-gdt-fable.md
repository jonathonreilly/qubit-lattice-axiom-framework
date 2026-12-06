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
holds on a torus with a factor 1 + O(T/N). Section 9.1 proves it for every limit state of tori,
hence as a lim sup over tori.

### 4.3 Corollaries (PROVED from Theorem TG)

**(TG1) Quadratic forms.** Let M be a real symmetric matrix on the index set {(t, l)}, M >= 0,
and ||M|| < 1. Then E_gs[exp((y/2) <K, M K>)] <= det(1 - M)^(-2) <= exp(2 tr M/(1 - ||M||)).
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
and |a^(-1) - b^(-1)| = |a - b|, |1 - a b| <= |1 - a| + |1 - b|, |1 - g a g^(-1)| = |1 - a|,
and |1 - a|^2 = 2 q(a). Put B_L = L^2 + 12 L (L - 1) and M_L = 1 + 24 (L - 1). For L = 2: B_2 = 28, M_2 = 25.

**Lemma POLAR (PROVED; deterministic; any lattice gauge field with all r_c > 0).** One block step of
side L in D = 4. For every coarse plaquette P there are weights beta^P_p >= 0 on the fine
plaquettes with

    |1 - V_P| <= sum_p beta^P_p |1 - U_p|,   sum_p beta^P_p <= B_L for every P,   sum_P beta^P_p <= M_L for every p.

Hence q(V_P) <= B_L sum_p beta^P_p q(U_p).

Proof. (a) A 1 x L rectangle R spanned by plaquettes p_0, ..., p_(L-1) has
the bound |1 - U_R| <= sum_k |1 - U_(p_k)|: U_R is the holonomy of the 1 x (L-1) rectangle times a conjugate of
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

Guide check of Lemma POLAR (not a proof step): Appendix A. On random fields the inequalities (b)
and (d) hold, the largest row sum is B_L exactly, and the largest column sum is 13 for L = 2 and 17
for L = 3 (exact fractions), below M_L = 25 and 49. The theorem keeps M_L, which is proved.

## 6. How far frames built from sharp paths can reach, and why not to the end of the weak zone

### 6.1 Theorem TG*: the contraction principle (PROVED; a two-line extension of Theorem TG)

In the setting of 4.1 and 4.2, let C_0, ..., C_(T-1) be any contractions on K = L^2((R^4)^E)
(operators of norm at most 1). Then

    lambda_0^(-T) kappa^(-T) | <A Omega, C_0 (A A^*) C_1 (A A^*) ... (A A^*) C_(T-1) A Omega> | <= 1.

Proof. The same norm count as in 4.2, step 2. QED

Reading. Write each time-like Wilson weight as an integral over a midpoint variable psi in R^4:
exp(-(y/2)|phi - phi'|^2) = (2y/pi)^2 integral of exp(-y|phi - psi|^2) exp(-y|psi - phi'|^2) dpsi.
The extended law has the sphere variables phi_t at integer times and the flat variables
psi_(t+1/2) in (R^4)^E at half-integer times. Theorem TG* says: in the ground state, any contraction
may be applied to the half-time variables, at every half-time at once, and the total weight does
not grow. Contractions include: a translation (Theorem TG); the map u -> u o Theta^(-1) for any
bijection Theta of (R^4)^E that preserves Lebesgue measure, for example any composition of
translations of one link variable by a vector that depends on the other link variables of the
same half-time slice, or the flow of a divergence-free vector field such as the gradient of a
function that is linear in each link variable; multiplication by a function of modulus at most 1.

With Theta psi = psi + H(psi) the statement reads

    E_ext[ exp( sum_t ( -2y <H_t(psi_t), psi_t - phi_t> - y |H_t(psi_t)|^2 ) ) ] <= 1.            (TG*-shift)

The quadratic term is exact: the weight is a Gaussian in the flat variable, so no Hessian term of
the action appears. (The Haar shift identity E[exp(-y(S(U e^a) - S(U)))] = 1 has such a term,
<F, [a, a]>, with no deterministic bound of coarse size; see section 2.) The price is twofold. The
sources may depend only on the flat variables of their own half-time slice. And only the time-like
plaquettes carry sources.

### 6.2 The exact identity behind the frames (PROVED) and the bound that would follow (ARGUED, not proved)

Lasso identity (PROVED). Let a loop C be the ordered product of lassos l_1, ..., l_n, with
l_i = P_i U_(p_i) P_i^(-1) (P_i a path from the base point to the plaquette p_i). Then

    U_C - 1 = sum_i (l_1 ... l_(i-1)) P_i (U_(p_i) - 1) P_i^(-1).

(Telescoping.) Every term is the chord of one plaquette, turned by unit quaternions. So for a
fixed c in R^4, <c, U_C - 1> = sum_i <H_i(U), U_(p_i) - 1> with |H_i(U)| = |c|: a source of fixed
modulus on each plaquette of the spanning sheet, in a frame that the field carries. For a mean of
transported loops, as in the block average, the source on a plaquette p is a mean of turned copies
of c, so its modulus is at most omega(p) |c|, with omega the weight of Lemma T (row 1859). The sum
of omega^2 is at most 1 in D = 4 at every scale (row 1949, 6.2).

So a domination statement for sources of this kind, with the constant sum |H|^2, would be the
scale-free bound for the block-averaged field. Three facts limit it.

1. (PROVED above) Theorem TG* allows field-carried frames only inside one half-time slice. A frame
   that reads another time is not an operator on the slice space, and the norm count fails.
2. (ARGUED) For an R x T loop the staircase decomposition uses only the two slices next to each
   layer: Phi(phi) - Phi(phi') = sum_j <c_j, phi_j - phi'_j> with
   c_j = (phi_1 ... phi_(j-1))^(-1) c (phi'_(j+1) ... phi'_R)^(-1). The conjugated operator
   e^(aF) T_0 e^(-aF), F = <c, Phi>, is then exp(a^2 R |c|^2/(2y)) times a kernel with these sources.
   If that kernel had norm at most lambda_0, the area form would follow:
   E_gs[exp(s y q(R x T loop)/(R T))] <= (1 - s)^(-2). Without the spatial action (this is D = 2) the
   norm bound holds (Proposition AREA-0 below). With the spatial action I have no proof. A formal
   second-order expansion in a gives the norm lambda_0 (1 + 2 a^2 Sum), with
   Sum = sum_n |F_(n0)|^2 (lambda_0 - lambda_n)/(lambda_0 + lambda_n) over the eigenvectors of T_0. Put
   D_1 = E_gs[(F(phi_0) - F(phi_1))^2] = 2 sum_n |F_(n0)|^2 (1 - lambda_n/lambda_0). The rectangle
   inequality with (GD2) gives D_1 <= R |c|^2/y. The needed value is 2 Sum <= R |c|^2/(2y). When the
   modes that carry F are slow (lambda_n near lambda_0), Sum is about D_1/4 and the check passes.
   For fast modes Sum can reach D_1/2 and the check is not conclusive.
   **(AREA-TG) is an open candidate, not a result.**

   Proposition AREA-0 (PROVED). Let S = 0 and let the row have links 1, ..., R. Let G_j be the
   operator on H with kernel exp(-(y/2)|phi_j - phi'_j|^2) in the variable of link j and the identity
   in the others, and gamma_0 its norm (its eigenvalue on constants). For any measurable h_j with
   values in R^4 that depends on the other links only, the operator G_j^h with kernel
   exp(-(y/2)|phi_j - phi'_j - h_j|^2) has norm at most gamma_0: for each value of the other links
   it is kappa_1^(-1) B_1^* tau_h B_1 on L^2(S^3), as in 4.2 step 1 for one link. The kernel with the
   staircase sources is the ordered product G_R^(h_R) ... G_1^(h_1) (link 1 moves first; when link
   j moves, the links below j are at phi and the links above j at phi'). So its norm is at most
   gamma_0^R, which is the norm of G_R ... G_1. Hence, for S = 0,
   E_gs[exp(a <c, Phi(phi_0) - Phi(phi_T)>)] <= exp(a^2 R T |c|^2/(2y)). QED
   With S the same product has norm at most gamma_0^R, but lambda_0 is smaller than the product of
   the single-link norms, so the count does not close.
3. (ARGUED) Any frame made of sharp paths loses its meaning at scale l of order y: two transports
   over a distance l differ by a loop with cost of order l/y (perimeter growth; row 1949, 6.5). A
   bound for a field averaged in such frames is then a bound on incoherent noise. It says nothing
   on the smooth coarse curvature.

### 6.3 The three regimes (ARGUED; this is the verdict on the method)

| Regime | Scales | What controls the block-averaged curvature | State |
|---|---|---|---|
| I | l^4 below y | diagonal sums of plaquette actions | PROVED: Theorem FS (row 1949), Theorem BV (here, for V^(k)) |
| II | y^(1/4) < l < y, up to logarithms | curvature in frames made of sharp paths; the running b log l is small against y | partly PROVED: l^3 below y for averaged loops of every orientation in the limit states (FS-T with 9.1); first moments to l^2 below y (rectangle inequality); the Hamiltonian twin to l of order y (Proposition KS); candidates (AREA-TG), (DAV) |
| III | l above y, up to exp((y - y_a)/b) | curvature in frames that are themselves block-averaged, scale by scale | OPEN: this is the effective action at each scale |

Regimes I and II together hold about log_L y scales. Regime III holds all the others: about
(y - y_a)/(b log L) of them. **No tool of this row, of row 1949, or any tool that reads the
fine Wilson law through frames of sharp paths, can move the weak endpoint.** A proof of (GD-T) in
regime III must contain, at each scale, a statement on the law of V^(k) that the next step can
read. That is the class B(y) of (W-par-LF), and row 1949's Lemma ORBIT applies: the content is
clause (ii) along the orbit.

### 6.4 The next necessary statement, as one inequality

**(GD-T-1), OPEN. One step from a law that is not the Wilson law.** There are explicit s_0, c_0, y_a,
a block side L and a property (H_y) of a law on lattice gauge fields, such that:
(a) the Wilson law at y has (H_y) for y >= y_a;
(b) if a law has (H_y), y >= y_a, then its image under one cell-averaged block step has (H_(y')) for
some y' >= y - delta_2;
(c) (H_y) implies E[exp(s_0 y sum over P in W of q(U_P))] <= exp(c_0 |W|) for every W.

(GD-T) follows from (a), (b), (c) by induction, with y_k the label of the k-th image. This row
and row 1949 prove: (c) for the Wilson law with s_0 < 1 and c_0 = 2 s_0/(1 - s_0) ((GD1)); and that
(H_y) cannot be the diagonal property (GD1) itself (Remark OPT of row 1949: the field of constant
curvature 2/sqrt(y) has (GD1), and its averaged loops have cost of order 1 once L^4 is of order y,
so (c) fails for its block image when y > c_0/s_0; and for L^4 below y the constants fall by a
factor per step, Theorems FS and BV). So (H_y) must hold information on
products of curvatures at different plaquettes, in a frame that survives the block step. The
only (H_y) known to do this is the small-field representation of Balaban, in the form of the
Sussman-Alpoge account (their large-field cost "must outweigh" the volume factors,
`library/sa-index/chunk-07.md` L161-L162, status assumed there for the step constants), with the
floor of rows 1464 and 1847. I have no second candidate. (GD-T-1) (b) is the same task as (E1) to
(E3) of row 1859 and as "the interacting return" of rows 1874 and 1878.

- 2026-11-30T17:45Z (date -u at the append): section 6 written.

## 7. Twins and kill tests (band ledger notes of 2026-11-30)

| Claim | Label | 4D U(1) at weak coupling | 3D O(4) spin model (SPIN) | TWIN weights (narrow well) | 5D SU(2), D = 2 |
|---|---|---|---|---|---|
| Theorem TG, TG*, (TG1), (TG2) | PROVED (ground state) | hold verbatim (chord in R^2) | Theorem TG in the time direction is the spin-chain form of the Frohlich-Simon-Spencer bound; holds | the proof needs the time-like weight to be a Gaussian of the chord; fails for exp(J phi_q), q >= 2 | hold in every D; in D = 2 (TG2) has the true order |
| Theorem FS-T (TG3) | PROVED (ground state, time-like) | holds | not applicable (no loops) | fails with the weight | written for D = 4; the count l^3 becomes l^(D-1) |
| Lemma POLAR | PROVED (deterministic) | holds (phase of the mean) | not applicable | holds (no weight is read) | holds with other counts |
| Theorem BV | PROVED | holds (uses (GD1), which holds for U(1)) | not applicable | fails: (GD1) fails for TWIN (row 1949, 3.4) | holds; in D = 5 the tree factor L is not used, so it is weaker than the truth |
| Proposition AREA-0 | PROVED (no spatial action) | holds | - | fails with the weight | this is the D = 2 statement |
| Theorem TG-inf (9.1); Proposition KS (9.2, Hamiltonian model) | PROVED | hold verbatim | TG-inf is the spin-chain bound for a limit state | fail with the weight (chord Gaussian needed); KS reads only the kinetic term and holds for any potential | hold in every D |
| (GD-T) in regime III | OPEN | must hold with y_k = y (no running); the non-compact Gaussian model has it (row 1949, 6.2) | - | must fail at J_t (row 1924, 7.3 (T1)) | D = 5: tree factor L, the statement with y_k = L^k y |

Verdict. Nothing proved here reads the group or the sign of the running. All of it is supporting
material for clause (ii) of (W-par-LF), in regimes I and II only. No statement here separates
4D SU(2) from 4D U(1); none is meant to: (GD-T) with y in the place of y_k is a statement that
U(1) has too.

Kill tests of row 1924 for what is proved: (1) no TWIN weight enters (the proofs read the chord
Gaussian); (2) the block map of Theorem BV is the cell-averaged polar block, outside the families
of rows 1793 and 1796; Theorems TG and FS-T name no block map; (3) all statements are integrated
(expectations under the full law or the ground state), none is a sup over fields.

## 8. Summary (revised after section 9; it covers sections 1 to 9)

Section 9 was written after this summary and stands below it. The summary includes its results.

### 8.1 Verdict on the item

**(GD-T) is NOT PROVED at all scales and NOT REFUTED. No explicit y_a. No band endpoint moved; the
weak edge stays the existential y_F > 2^2800.**

- It is proved at the first scale with explicit constants and no floor, and at scale k with a
  rate that falls geometrically in k (Theorem BV). For averaged loops of every orientation, in
  every limit state of tori, the reach is one power of l longer than in row 1949 (Theorem FS-T
  with Theorem TG-inf).
- It is not refuted: every cheap coarse large field costs a multiple of y or y_k in the exponent.
  As worded, with a one-loop y_k and every y >= y_a, it is expected to fail for very large y by the
  two-loop shift (section 3, remark 3; ARGUED); the wording needs a recursion for y_k.
- It is not proved beyond l of order y^(1/3), and the tools cannot be pushed beyond l of order y
  (section 6.3; ARGUED). The weak zone ends at exp((y - y_a)/b).
- An attempt to enter regime III by an induction with frames inside one time slice fails
  (section 9): a smeared link between two sites keeps sharp time-like sides. Its by-products are
  Theorem TG-inf (the temporal-frame bound for every thermodynamic limit state, every axis) and
  Proposition KS (the Hamiltonian twin up to l of order y).

### 8.2 What is proved (author only; no other model read it; hand proofs, no Lean, no computation step)

| Item | Statement | Label |
|---|---|---|
| Check of Theorem GD (section 1) | the proof of row 1949 holds, step by step | same-model re-read, not an independent check |
| Remarks of section 3 | (GD-T; s, c) is trivial where 2 s y_k <= c; it is monotone in y_k | PROVED |
| Theorem TG (4.2) | E_gs[exp(y <h, K> - (y/2) abs(h)^2)] <= 1 for all sources h fixed in the temporal frame, on any window; ground state of the transfer operator, any spatial lattice | PROVED |
| (TG1) | E_gs[exp((y/2) <K, M K>)] <= det(1 - M)^(-2) for 0 <= M, norm of M below 1: the chord field has covariance at most 1/y as an operator along time | PROVED |
| (TG2) | E_gs[exp(s y q(1 x T loop)/T)] <= (1 - s)^(-2), with no power of T | PROVED |
| Theorem FS-T (TG3) | P_gs(c_l(Y) >= d on W) <= exp(-y d abs(W)/4) for time-like W and l^3 <= y d/16 | PROVED (given the definition of c_l in row 1949) |
| Lemma POLAR (5) | abs(1 - V_P) <= sum_p beta^P_p abs(1 - U_p), row sums at most B_L = L^2 + 12 L (L - 1), column sums at most M_L = 1 + 24 (L - 1) | PROVED (deterministic); guide check PASS |
| Theorem BV (5) | E[exp(s_k y sum_W q(V^(k)_P))] <= exp(c_k abs(W)), s_k = 1/(2 (B_L M_L)^k), c_k = 2 (B_L/M_L)^k, every y > 0, every W | PROVED from Lemma POLAR and (GD1) of row 1949 |
| (GD-T) at k = 1 | holds with s_0 = 1/(2 B_L M_L), c_0 = 2 B_L/M_L (L = 2: 1/1400 and 56/25), every y, no floor | PROVED |
| Theorem TG* (6.1) | any contractions may be put on the half-time flat variables; (TG*-shift) for measure-preserving shifts | PROVED |
| Lasso identity (6.2) | U_C - 1 is a sum of plaquette chords turned by unit quaternions | PROVED |
| Proposition AREA-0 (6.2) | area-form sub-Gaussian bound for R x T loops when the spatial action is absent | PROVED |
| (AREA-TG) with the spatial action | the same bound in D = 4 | OPEN candidate; second-order check not conclusive |
| Theorem TG-inf (9.1) | Theorem TG, (TG1), (TG2), FS-T hold for every limit state of tori with all periods to infinity, with any axis as time; on tori as a lim sup | PROVED |
| Proposition KS (9.2) | Kogut-Susskind ground state: E[exp(s y abs(W(X_T) - W(X_0))^2/(2 T Gamma))] <= (1 - s)^(-2) for every convex combination W of spatial path holonomies; Gamma >= 1/6, so the reach is T of order y | PROVED for that model, given the Lyons-Zheng decomposition (CITED) |
| (DAV) (9.3) | the discrete-time form of Proposition KS for the Wilson law | OPEN; known for one link (C = 1/2) and without the spatial action |
| Regimes I, II, III (6.3); the two-loop remark (3) | sharp-frame tools reach l of order y at most | ARGUED |

### 8.3 What stays open

- (GD-T) in regime III (scales above y), and with it (W-par-LF). The next statement is (GD-T-1) of
  6.4: a property of the law of V^(k) that returns under one block step and implies the diagonal
  bound. It is the same task as (E1) to (E3) of row 1859 and the interacting return of rows 1874
  and 1878. No shorter road was found.
- Theorem TG on one torus with explicit size (9.1 gives only a lim sup over tori; the obstacle is
  the Polyakov layer). (AREA-TG) and (DAV) for the Wilson law in D = 4; both live in regime II.

### 8.4 For the lead (ARGUED)

1. Do not queue rows that try to reach (GD-T) from the fine Wilson law by correlation
   inequalities, reflection positivity or frames of sharp paths. Their reach is log_L y scales at
   most (6.3). The weak endpoint needs (GD-T-1) (b), a return statement for a law that is not Wilson.
2. If (GD-T) is restated, give y_k by a recursion with the two-loop term, and note that the
   statement is empty where 2 s_0 y_k <= c_0.
3. Usable now, if a cross-check confirms them: (GD-T) at k = 1 with explicit constants and no
   floor (Theorem BV) is the bare-law half of (E2) of row 1859 for the block variable itself;
   (TG2) pays thin loops at rate y d/T, in every direction, for every limit state of tori
   (Theorem TG-inf). Neither moves an endpoint.
4. A check of this row should read: 4.2 step 1 (the factorisation and the norm of A A^*), the
   limit statement for E_gs (ARGUED only), (TG3) (the count of strips and the norm of M'), Lemma
   POLAR (b), (c), (e), Proposition AREA-0 (the order of the single-link operators), and 9.1 (a)
   to (d) (the independence of the frame from the anchor slice, the gauge fixing of both crossing
   layers on the torus, and the product formula).

### 8.5 Checks owed, limits, credits

- Not done: no Lean (no proof step is a computation). No independent check. The limit statement
  that identifies E_gs with the limit of torus expectations is ARGUED (trace-class convergence,
  not written out). Jentzsch's theorem is CITED. The perturbative coefficients of section 3 are
  recalled, not derived. No primary paper was opened in this row; every step used is written out.
  The Sussman-Alpoge repository was not fetched in this row: no statement of theirs is used
  beyond the pointer of 6.4, read in `library/sa-index/`.
- Repo search before calling statements new: "GD-T" (rows 1949, 1955 only; open-core.md 0);
  "temporal gauge", "infrared bound", "chessboard", "Seiler", "W(1,1)^" (hits listed in 4 and in
  4.3; the rectangle inequality is on file in rows 1155 and 1434 and is not claimed here).
- Plan check: sections 1 to 8 follow the decision of section 2: (a) section 3, (b) sections 4 and 5,
  (c) section 6.4. Section 9 is an added attempt on regime III; it ends in a negative result.
- The Lyons-Zheng decomposition (9.2) and Jentzsch's theorem (4.1) are CITED from memory.
- Credits. Gaussian domination: Frohlich, Simon and Spencer; reflection positivity for lattice
  gauge fields and the transfer operator: Osterwalder and Seiler; the convexity of Wilson loops:
  Seiler (all named from memory, not opened). Theorem GD, Theorem FS, Remark OPT, (GD-T): row 1949.
  The cell-averaged block, Lemmas A, T, N: row 1859, after Balaban's block average. The remark on
  one-direction domination in temporal gauge and the Polyakov obstacle: PR 10114, TQ55 (through
  row 1949, Appendix B). The release, its floor and its large-field scheme: Ethan Sussman and
  Levent Alpoge (with Claude and Codex as authors of their text). The block renormalization group
  and the ultraviolet stability theorem: Tadeusz Balaban.

## 9. Regime III by induction with Theorem TG* (attempt; it fails, with two by-products)

- Opened at 2026-11-30T17:49Z (date -u at the append), after sections 1 to 8. While writing 6.2 I
  saw that Theorem TG* allows any frame that is a function of the half-time slice, also a smooth
  (block-averaged) one. This section tested whether that gives (GD-T) for time-like coarse
  plaquettes at scales above y by an induction over scales. It does not (9.2, 9.3). The summary
  of section 8 was revised afterwards.

### 9.1 Theorem TG-inf: the temporal-frame bound for every thermodynamic limit state, in every direction (PROVED; author only)

This removes two limits of section 4: the finite spatial lattice with its own ground state, and
the single time direction.

Setting. mu_N is the Wilson law at y on a torus with even periods, and all periods go to infinity
along the sequence. By compactness a subsequence converges on cylinder functions to a law rho on
the fields of Z^4. rho is gauge invariant and invariant under translations; for cubic tori it is
invariant under the lattice symmetries. Fix an axis and call it time. For a field U let
phi^(s)_(t,l) = P U_l P'^(-1), with P, P' the products of the time-like links from slice s to slice t
at the two ends of the spatial link l (the temporal frame anchored at slice s).

(a) The law of phi^(s) under rho does not depend on s, and it is invariant under time shifts,
time reflections and time-independent gauge transformations. Proof. phi^(1) = k . phi^(0) with
k_x = U_0(x, 0)^(-1). A gauge transformation g on slice 0 sends phi^(0) to g . phi^(0), k^(-1) to
g k^(-1), and fixes phi^(1). rho is invariant, so given phi^(1) the law of k^(-1) is left invariant:
k^(-1) is Haar and independent of phi^(1). The law of phi^(1) is invariant under gauge
transformations on slice 1. So phi^(0) = k^(-1) . phi^(1) has the law of phi^(1). The law of phi^(1)
is the law of phi^(0) shifted by one, because rho is translation invariant. QED
Call this law rho^tg. K_(t,l) = phi_(t,l) - phi_(t+1,l) and r_h^(t) = exp(y sum_l <h_l, K_(t,l)> - (y/2) sum_l |h_l|^2)
for a finite family h on the layer t.

(b) Let theta be the reflection t -> 1 - t. For bounded continuous local functions X, Y of the fields phi_t,
t >= 1, and a finite family h on the layer 0:

    | E[ theta(conj X) r_h^(0) Y ] |^2 <= E[ theta(conj X) X ] E[ theta(conj Y) Y ],   and  E[theta(conj X) X] >= 0.

Proof. On a torus whose time period exceeds twice the supports plus 4, the functional is
invariant under gauge transformations at the sites of slice 1 and at the end sites of the far
crossing layer. So both crossing layers can be set to 1 (Lemma GF* of row 1949). The integrand is
then theta(conj(X F b_psi b'_psi')) (Y F b_(psi - h) b'_psi') integrated over psi and psi', with F the
weight of the upper half and b, b' the half-Gaussians of the two crossing layers (4.2 step 1).
The Schwarz inequality for the Haar integral of the upper half, then for the integral over psi and
psi', and the translation invariance of dpsi give the claim on the torus. The functionals are
continuous cylinder functions, so the claim passes to rho^tg. QED

(c) Let H be the Hilbert space of the form <X, Y> = E[theta(conj X) Y] on local functions of the
upper fields, and tau the time shift by one. Then <X, tau Y> = <tau X, Y> by (a), and
||tau X|| <= ||X||: ||tau X||^2 = <X, tau^2 X> <= ||X|| ||tau^2 X||, and by iteration
||tau X|| <= ||X||^(1 - 2^(-k)) ||tau^(2^k) X||^(2^(-k)), with ||tau^m X|| <= sup |X|. By (b) the form
<X, J_h Y> = E[theta(conj X) r_h^(0) Y] defines an operator with ||J_h|| <= 1, and J_0 = 1.

(d) For local Z: the class of r_h^(1) tau Z is tau J_h Z. Proof. <X, tau J_h Z> = <tau X, J_h Z>
= E[theta(conj(tau X)) r_h^(0) Z]. Shift by one: this is E[theta(conj X) r_h^(1) tau Z]. QED

**Theorem TG-inf.** For every T and every finite family h = (h_(t,l)), 0 <= t < T:
E_rho[ exp( y sum <h_(t,l), K_(t,l)> - (y/2) sum |h_(t,l)|^2 ) ] <= 1.
Proof. By (d) and induction the expectation is <1, J_(h_0) tau J_(h_1) tau ... tau J_(h_(T-1)) 1>, and
||1|| = 1. QED

Consequences (PROVED). (TG1), (TG2) and Theorem FS-T hold for rho in the place of the ground
state, with any of the four axes as time (the proof uses no symmetry between the axes). So
Theorem FS-T holds for every orientation of the coarse plaquettes, with one of the two
directions of the plane as time (for a set W of mixed orientations use Hoelder over the six
orientations). For a fixed finite set W and every eps > 0 the bounds then hold on all
tori of the sequence beyond some size, with eps added; the size is not explicit.
Theorem TG* extends in the same way (contractions on the psi variables in step (b)).

### 9.2 The Hamiltonian twin: smeared links up to the scale y (PROVED for that model, given a cited decomposition)

Model. The Kogut-Susskind Hamiltonian H = -(1/(2y)) Laplacian + y S on SU(2)^E (the time-continuum
form of the transfer operator; normalisation chosen so that one unit of time has chord variance
1/y per component). Its ground-state process is the stationary reversible diffusion with
generator (1/(2y)) Laplacian + (1/y) <grad log Omega, grad>. This is not the Wilson law.

Lyons-Zheng decomposition (CITED; Lyons and Zheng 1988, named from memory): for a smooth F and a
stationary reversible diffusion, F(X_T) - F(X_0) = (M_T - Mhat_T)/2, with M a forward martingale and
Mhat a backward martingale, both with bracket (1/y) integral of |grad F|^2(X_s) ds.

**Proposition KS.** Let W be any convex combination of holonomies of spatial paths between two
fixed sites (any smearing, sharp or block-averaged, at any scale), sigma_l the total weight of the
paths through the link l, and Gamma = sum_l sigma_l^2. Then for 0 <= s < 1 and every T > 0:

    E_gs[ exp( s y |W(X_T) - W(X_0)|^2/(2 T Gamma) ) ] <= (1 - s)^(-2).

Proof. For c in R^4 put F = <c, W>. A unit tangent change of the link l changes each path
holonomy through l by a unit (count a path that passes l several times with its multiplicity in
sigma_l), so |grad F|^2 <= Gamma |c|^2 everywhere. By the decomposition and the
Schwarz inequality, E[exp(a (F(X_T) - F(X_0)))] <= (E[exp(a M_T)] E[exp(-a Mhat_T)])^(1/2) <= exp(a^2 T Gamma |c|^2/(2y)),
because E[exp(a M - (a^2/2) bracket)] <= 1. Integrate c against a centred Gaussian. QED

Reading (corrected at 2026-11-30T18:07Z; my first reading, written at 18:05Z, was wrong and is removed).

- Gamma is not small for a smeared link between two fixed sites. All paths leave the first site
  through its six spatial links, so the sigma of these six links add to at least 1, and the sum
  of their squares is at least 1/6. The same holds at the last site. Hence Gamma >= 1/6 for
  every such W, and Gamma >= 1/3 when the two sites are not neighbours, whatever the smearing. (For the comb paths of row 1859 the
  trunk gives Gamma of order l.) In gauge-invariant terms |W(X_T) - W(X_0)| is a loop with smeared
  spatial sides and two sharp time-like sides, and the sharp sides cost T/y.
- So Proposition KS has content for T up to the order of y. With a smearing whose Gamma is of
  order 1 it bounds the l x l loops with smeared spatial sides, with exponential moments and rate
  y d/l, for l up to the order of y d. This is the whole of regime II for these loops, in the
  Hamiltonian model. It is not a bound at every scale.
- For a gauge-invariant F, for example the trace of a smeared closed spatial loop of size l, the
  end links are absent and Gamma is of order 1/l. Then the bound holds at every scale, but it is a
  bound on the change in time of a coarse magnetic loop. It does not bound the level of that
  loop. The level is a property of the equal-time law, and the martingale argument does not see it.
- The bound reads no group.

### 9.3 The Wilson law: where the same argument stops (ARGUED), and the open lemma

For the Wilson law time is discrete, and the proof of 9.2 needs, in the place of the martingale
bound, this statement.

**(DAV), OPEN.** There is a universal C such that for every convex combination W of spatial path
holonomies, every c in R^4 and every real a, with F = <c, W>:
E_rho[exp(a (F(phi_0) - F(phi_T)))] <= exp(C a^2 T Gamma |c|^2/y).

What is known. For one link (F linear) it is Theorem TG-inf, with C = 1/2. Without the spatial
action it holds with C = 1/2 for a single path (Proposition AREA-0). For a general F the staircase
identity F(phi) - F(phi') = sum_j <d_j F(phi_(<j), phi'_(>j)), phi_j - phi'_j> writes the conjugated kernel as
a product of chord Gaussians with sources in a mixed frame. The reflection step (b) then needs
the sources on one side. Moving them leaves a residual weight whose exponent holds the term
a (3 n/y) F, with n the path length: the self-energy of a sharp path, paid without the
cancellation that a smooth configuration has. So the reflection method proves (DAV) only while
a |c| n/y is small, that is in regime II. I found no other method: the pointwise form of Davies'
argument needs exponential moments of one step given the present slice, and the present slice
enters through the unknown positive function of the future.

What (DAV) would give (ARGUED; corrected at 2026-11-30T18:07Z). With (DAV), the bound of Proposition KS
holds for rho, for every axis. By the reading of 9.2 this is a bound for loops with smeared
spatial sides and sharp time-like sides, up to l of the order of y: the end of regime II, not
regime III. A statement in regime III needs the time-like sides smeared too, and such an
observable is not the time increment of a function of one slice. So neither Theorem TG-inf nor
(DAV) is a route to (GD-T) above the scale y. The verdict of 6.3 stands.

- 2026-11-30T18:05Z (date -u at the append): section 9 written. 2026-11-30T18:07Z: 9.2 and 9.3 corrected. The
  attempt gives Theorem TG-inf and Proposition KS. It does not enter regime III: the induction
  of the heading is not available, because the frame at the two ends of a smeared link is sharp in time.

## Appendix A. Guide run for Lemma POLAR (not a proof step)

Script `polar_check.py` (pure python, exact fractions for the weights, floats for the fields), kept
in the worker's scratch folder, not in the repository. It can be rebuilt from this description.
Runs: `python3 -I polar_check.py N L seed` with (N, L, seed) = (4, 2, 1955), (8, 2, 7), (6, 3, 1955);
one process, under the numeric lock (taken and released twice), memory free 68 percent at the
start, less than a minute in all.

- Field: on the torus (Z/N)^4 every link is the unit quaternion (1, eps g)/norm with g standard
  Gaussian in R^3, for eps = 0.01, 0.1, 0.5; and a Haar-like link (normalised Gaussian in R^4).
- It builds h_(c,x), W_c, V_c, V_P as in section 3, the sets Sigma(c, x) and S(y), and the weights beta.
- Pass criterion, written in the script before the run: (i) |h_(c,x) - h_(c,y)| minus the sum over
  Sigma(c, x) is at most 1e-12 for all c, x; (ii) |1 - V_P| minus sum beta |1 - U_p| is at most 1e-12
  for all P; (iii) the largest row sum is at most B_L and the largest column sum at most M_L (exact).
- Output: all twelve lines "ok", then PASS for each run. Largest (i): 6.7e-16 (paths with steps in the
  direction mu only: the two sides are equal and the float difference is rounding). Largest (ii): -0.66 (always negative). Row maximum 28 = B_2
  and 81 = B_3. Column maximum 13 (L = 2) and 17 (L = 3).
- What it can show: an error in the path conventions of Lemma POLAR. What it cannot show: anything
  about Theorem BV, which is an expectation bound.

- 2026-11-30T17:46Z (date -u at the append): sections 7, 8 and Appendix A written.

- 2026-11-30T18:08Z (date -u at the append): file reordered (Appendix A moved to the end); twins table and
  summary revised. Row finished. Nothing committed or pushed (no push rights; the relay copies the
  file). No other file of the repository was edited.
- 2026-11-30T18:09Z (date -u at the append): final proof-read; small corrections in 8.1, 9.1, 9.2 and Appendix A.

RESULT: (GD-T) is NOT PROVED at all scales and NOT REFUTED; no explicit y_a; no band endpoint moved (weak edge stays the existential y_F > 2^2800). Theorem GD of row 1949 re-read line by line: HOLDS (same model, not an independent check). PROVED here (author only, hand proofs, no Lean, no computation step): (1) Lemma POLAR (deterministic: abs(1 - V_P) <= sum beta abs(1 - U_p) for the cell-averaged polar block, row sums <= B_L = L^2 + 12L(L-1), column sums <= M_L = 1 + 24(L-1); guide check PASS) and Theorem BV: E[exp(s_k y sum_W q(V^(k)_P))] <= exp(c_k abs(W)) with s_k = 1/(2 (B_L M_L)^k), c_k = 2 (B_L/M_L)^k, every y > 0, every W; so (GD-T) holds at k = 1 with explicit constants and no floor (L = 2: s_0 = 1/1400, c_0 = 56/25), and at scale k with a rate that falls geometrically (reach of order log y scales); (2) Theorem TG / TG-inf: Gaussian domination with sources fixed in the temporal frame, E[exp(y <h, K> - (y/2) abs(h)^2)] <= 1 on any window, for the transfer-operator ground state and for every thermodynamic limit state of tori with any axis as time (on tori as a lim sup), the first common-frame (off-diagonal) bound on file; corollaries: operator bound (TG1), thin loops E[exp(s y q(1 x T)/T)] <= (1 - s)^(-2), and Theorem FS-T, P(c_l >= d on W) <= exp(-y d abs(W)/4) for l^3 <= y d/16 (row 1949 had l^4); (3) Theorem TG* (any contraction on the half-time flat variables), the lasso identity, Proposition AREA-0 (area-form bound without spatial action), Proposition KS (Kogut-Susskind twin: smeared-link chords sub-Gaussian with rate y/(T Gamma), Gamma >= 1/6, reach T of order y; Lyons-Zheng CITED). All of it reads no group and is supporting material for clause (ii) in regimes I and II only. ARGUED: three regimes; tools that read the fine Wilson law through diagonal sums or frames of sharp paths reach l of order y at most (log_L y scales), while the weak zone has about (y - y_a)/(b log L) scales; an attempted induction with slice-local smooth frames fails because a smeared link keeps sharp time-like sides; (GD-T) with a one-loop y_k and every y >= y_a is expected to fail for very large y by the two-loop shift (about 0.157 log(y/y_k)), and it is empty where 2 s_0 y_k <= c_0. OPEN: (GD-T) above the scale y, restated as (GD-T-1): a property of the law of V^(k) that returns under one block step and implies the diagonal bound (the same task as (E1)-(E3) of row 1859 and the interacting return of rows 1874, 1878); Theorem TG on one torus with explicit size (Polyakov layer); candidates (AREA-TG) and (DAV) for the Wilson law, both inside regime II.
