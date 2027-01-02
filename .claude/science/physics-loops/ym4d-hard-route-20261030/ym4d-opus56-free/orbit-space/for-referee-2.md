# Text for review (sections 2, 6, 7 of a longer manuscript)

## 2. Setting

Torus (Z/L)^D, D >= 2, L >= 2 (so every link has two different endpoints; Lemma 2(a) is false for L = 1: f = (1/2)tr U on one closed link has Hess f = 0, grad f != 0 at tr U = 0);
E = positively oriented links, P = plaquettes, |E| = D L^D, |P| = D(D-1)/2 L^D; C = SU(2)^E with Haar measure dU.
T_a = -i sigma_a/2, [T_a,T_b] = eps_abc T_c, <X,Y> = -2 tr XY, so (T_a) is orthonormal and exp(theta T_a) has period 4 pi. Tangent vectors
are written in left trivialisation, U_l exp(s x_l), x = (x_l) in su(2)^E. -Delta has eigenvalue j(j+1) on spin j; the metric is
bi-invariant, nabla_X Y = [X,Y]/2 for left-invariant fields, and Ric = 1/2 (each link is a 3-sphere of radius 2).
Gauge group SU(2)^sites, (gU)_(x,i) = g_x U_(x,i) g_(x+i)^-1. B = C/gauge, the orbit space.

  H = (s/2)(-Delta) + t V,   V(U) = sum_p (1 - (1/2) tr U_p),   s = g0^2, t = 4/g0^2  (Kogut-Susskind); energies are H/a.

H has compact resolvent and exp(-tau H) is positivity improving, so the ground state Omega > 0 is unique, smooth, and invariant under every
symmetry of H (gauge, lattice, centre). mu = Omega^2 dU, normalised; E[.] is its expectation; E_0 the ground energy.
  Lf := Omega^-1 (2/s)(H - E_0)(Omega f) = -Delta f - 2<grad log Omega, grad f>,   E[f Lh] = E<grad f, grad h>.
A gauge-invariant eigenfunction Lf = lambda f is a state of excitation energy (s/2a) lambda. lambda_1 = lowest non-zero one.

For xi in su(2)^sites let K_xi be the infinitesimal gauge transformation, (K_xi)_l = Ad(U_l^-1) xi_v - xi_w for l = (v,w); D_U: xi -> K_xi(U);
N = N_U = D_U* D_U (covariant Laplacian, 0 <= N <= 4D). Horizontal = orthogonal to all K_xi. P_H, P_V the projections.
M_x xi := nabla_x K_xi. From nabla_X Y = [X,Y]/2:  (M_x xi)_l = -(1/2)[x_l, R_l xi],  R_l xi := Ad(U_l^-1) xi_v + xi_w.
Regular point: stabiliser {+1,-1}; the regular points are open, dense and of full measure, and B is a smooth manifold there.

## 6. The same budget for the Euclidean lattice theory (transfer matrix)

**Theorem 2T (PROVED).** Let W be a smooth gauge-invariant function on C, tau = g0^2/2, T = exp(-W/2) exp(tau Delta) exp(-W/2) (for W = - sum_p log k_tau(U_p), k = heat kernel,
this is the transfer matrix of the isotropic heat-kernel lattice action in D+1 dimensions). T Phi = Lam Phi the ground state, Psi = exp(-W/2) Phi, Psi_sig = exp(sig Delta) Psi,
nu_sig = Lam^-1 Psi_sig Psi_(tau-sig) dU for 0 <= sig <= tau. These are probability measures, nu_0 = nu_tau = Phi^2 dU. Let T(Phi f) = exp(-aE) Lam Phi f with f gauge invariant and
not constant, f_sig = exp(sig Delta)(Psi f)/Psi_sig. Then
  int_0^tau int 2 Hess log Psi_sig (grad f_sig, grad f_sig) dnu_sig dsig = int_0^tau int [ |Hess f_sig|^2 + (1/2)|grad f_sig|^2 ] dnu_sig dsig - (1/2)(1 - exp(-2aE)) int |grad f|^2 dnu_0 .
If int [ |Hess h|^2 + ((1/2) - 2 Hess log Psi_sig)(grad h, grad h) ] dnu_sig >= c int |grad h|^2 dnu_sig for all sig and all smooth gauge-invariant h, then aE >= c g0^2/2.
With a defect: if the left side is >= c int |grad h|^2 dnu_sig - K int h^2 dnu_sig for all sig and h, then lambda (c - lambda) <= K for lambda := 2aE/g0^2.
Hence Theorem 2 holds for the Euclidean theory with log Omega replaced by log Psi_sig: a margin 1 - theta implies 1 - theta <= 2aE/(k_D g0^2).
Proof. Psi_tau = Lam exp(W/2) Phi, so Psi_0 Psi_tau = Lam Phi^2 and f_tau = exp(-aE) f. (d_sig - Delta)(Psi_sig f_sig) = 0 gives d_sig f_sig = A_sig f_sig, A_sig = Delta + 2 grad log Psi_sig . grad.
Integration by parts: d/dsig int g dnu_sig = int (d_sig - A_sig) g dnu_sig. With g = |grad f_sig|^2 Bochner's formula gives (d_sig - A_sig) g = -2 Gamma_2^sig(f_sig). So
F(sig) = int |grad f_sig|^2 dnu_sig has F' = -2 int Gamma_2^sig(f_sig) dnu_sig and F(tau) = exp(-2aE) F(0): the identity. Under the hypothesis F' <= -2cF, so exp(-2aE) <= exp(-2c tau).
Defect (argument of the referee, checked by me): G(sig) = int f_sig^2 dnu_sig has G' = -2F, and F' <= -2cF + 2KG. So R = F/G satisfies R' <= 2(R^2 - cR + K). R(0) = R(tau), because F and G both change by exp(-2aE), and the mean of R over
[0,tau] is -(1/2 tau) log(G(tau)/G(0)) = aE/tau = lambda. So R takes the value lambda. If lambda^2 - c lambda + K < 0, R would decrease strictly at each passage through lambda, impossible with equal end values. QED
**Corollary 2T' (PROVED relative to drafts/one-coupling.md, Theorem 7 and Theorem 5, and so relative to the unrefereed inputs named there; the step from box numbers to a level is proved here).** Take
the isotropic heat-kernel action of SU(2) in four Euclidean dimensions. There are x > 0 and C such that for all large beta, with n the admitted integer nearest to x xi_a(beta), at least one of the
space tori with sides in {2n, 4n} carries a gauge-invariant and CENTRE-NEUTRAL excitation (no electric flux) of energy aE <= C/xi_a(beta). On that torus every margin satisfies 1 - theta <= C' beta/xi_a(beta), also if the
margin inequality is asked for centre-neutral functions only, and log xi_a(beta)/beta -> 3 pi^2/11.
So in a box of fixed physical size the vacuum cancels the curvature up to a fraction that is exponentially small in beta.
Proof. For the transfer matrix on the space torus w let lambda_1 > lambda_2 >= ... be the eigenvalues on gauge-invariant functions, S(t;w) = sum_(i>=2) (lambda_i/lambda_1)^t, g(t;w) = log(1 + S(t;w)).
Box number: D(n) = sum_j 2^(3-j) p_j with p_j = 2g(n;w_j) - g(2n;w_j) >= g(n;w_j), w_j having j sides 2n and 3-j sides n. So g(n;(2n,2n,2n)) <= D(n).
 (1) Fact of section 7.7 there (re-derived by me: monotonicity of (Tr T^h)^(1/h), convexity of the ground energy in a side, symmetry of Z): (b-t) g(t;(h,c)) <= (h-t) g(t;(b,c)) for t < b < h. With t = n,
     b = 2n, h = 4n, applied to each long side: g(n;w) <= 27 D(n) for every w with sides in {2n,4n}.
 (2) Lemma 7.9 there at size 2n: D(2n)/16 <= F((2n)) <= sum of g(2n;w) over four such w. So g(2n;w) >= D(2n)/64 for one of them, that is 1 + S(2n;w) >= exp(D(2n)/64).
 (3) Neutral part. For k in {0,1}^3 let C_k change the sign of the links that cross the slices y_i = 0 with k_i = 1. C_k commutes with T and with gauge transformations, and T^t has a positive kernel, so Tr(C_k T^t) > 0 on gauge-invariant functions.
     The trace over the sector of electric flux e is (1/8) sum_k (-1)^(k.e) Tr(C_k T^t), so it is largest for e = 0, and the neutral trace is >= 1/8 of the whole. The lowest level is neutral. With S_0 = the sum over the other neutral levels:
     1 + S_0(t;w) >= (1 + S(t;w))/8. If lambda_2^0 is the second neutral eigenvalue, S_0(2n;w) <= (lambda_2^0/lambda_1)^n S_0(n;w) <= (lambda_2^0/lambda_1)^n exp(27 D(n)) by (1).
 (4) Theorem 7: D(n) -> DD(x), D(2n) -> DD(2x) as beta -> infinity (DD = the limit function); DD is finite and continuous, and DD(y) -> infinity for y -> 0. Choose x with DD(2x) >= 178 > 64 log 16. For large beta then 1 + S(2n;w) >= 16,
     so S_0(2n;w) >= 1 and n log(lambda_1/lambda_2^0) <= 27 D(n) -> 27 DD(x).
The test functions of Theorem 2T may be restricted to the neutral sector, because exp(sig Delta), W and Psi are centre symmetric. Theorem 2T with tau = (2/beta)(1+o(1)) gives c <= aE/tau <= C' beta/xi_a(beta). QED
Earlier trace in the record: drafts/stress.md, section 7, item 19, one sentence without proof ("at one site it is cancelled by the magnetic energy at leading order").

## 7. A family of Hamiltonians H_j on SU(2)^E

(No theorem has the number 7 here, because "Theorem 7" of drafts/one-coupling.md is cited in section 6.) Notation of this section: D >= 2, s > 0 arbitrary, b >= 2 an integer. For x in Z^D let p_x be the
plaquette in the (1,2)-plane with lowest corner bx; two different p_x have no link and no site in common. u_x = (1/2)tr U_(p_x), theta_x = arccos u_x in [0,pi], phi_x = theta_x - pi/2 = - arcsin u_x.
phi_x is a gauge-invariant, centre-neutral, continuous function of four links, |phi_x| <= pi/2. Let Lam be a finite box in Z^D with its nearest-neighbour bonds ("free"), or Lam = X_M = (Z/M)^D, M >= 4 even
("periodic", gauge lattice = torus of side bM). On L^2(C) let

  H_j = (s/2)(-Delta) + V_j,    V_j = - j sum_<xy> phi_x phi_y,    j >= 0.

Same configuration space, gauge group, orbit space, metric, curvature, strata and kinetic operator as in section 2; only the potential is another one. It is continuous, gauge invariant, centre neutral, of finite range,
bounded by j D pi^2/4 per block, invariant under translations by b, and reflection positive in the planes midway between neighbouring p_x.

**Theorem 8 (PROVED; CITED inside: the inequalities of Griffiths-Ginibre, Ellis-Monroe-Newman and FKG, and the infrared bound of Froehlich-Simon-Spencer).** There is a number kappa_D that depends only on D,
1.169/D <= kappa_D <= (I_D/0.6449)^2 with I_D = int d^Dk/(2 pi)^D [2 sum_i (1 - cos k_i)]^(-1/2)  (D = 3: 0.389 <= kappa_3 <= 0.499), such that for j_c = kappa_D s:
(a) Reduction. The functions of (theta_x) form a closed subspace Rad of L^2(C) that reduces H_j and contains the vacuum. On Rad, H_j is unitarily equivalent to the lattice scalar field
      h = sum_x ( -(s/2) d^2/dphi_x^2 - s/2 ) - j sum_<xy> phi_x phi_y   on L^2([-pi/2,pi/2]^Lam), Dirichlet conditions.
    On the orthogonal complement of Rad in L^2(C), gauge invariant or not, H_j >= E_0 + 3s/32.
(b) Tori. The vacuum on X_M is unique and strictly positive. The gap delta_M(j) on gauge-invariant, centre-neutral functions satisfies delta_M(j_c) -> 0 for M -> infinity, and
      limsup_M delta_M(j) <= (2 D s (j_c - j))^(1/2)   for j < j_c.
(c) Infinite volume. For 0 <= j <= j_c the vacuum expectation values of the time-ordered products of the phi_x converge as Lam -> Z^D (free boxes). The limit theory has a Hamiltonian H >= 0 with exactly ONE vacuum, and
    truncated correlations of local observables tend to 0 at large separation in time or space. At j = j_c there is spectrum in (0,m) for every m > 0. For j < j_c there is spectrum in (0, (2 D s (j_c - j))^(1/2)].
(d) Confinement. For all j >= 0: on functions with a static charge (spin 1/2) at two sites whose distance in some lattice direction is R, H_j >= E_0 + (3s/8)(R(1 - 1/b) - 1).
(e) Kogut-Susskind potential almost everywhere. Let t >= 0 and add t(1 - u_p) for all plaquettes p that have no link in common with any p_x. On the tori the vacuum is still unique and positive, and the bounds of (b) for the gap
    stay true with the same j_c. The plaquettes left out are a fraction <= 13/(3b^3) of all (D = 3).
(f) Same zeros, same germ at the flat fields. Let t > 0. For every delta > 0 there are a torus, a number eta > 0 and a continuous, gauge-invariant, centre-neutral potential V' whose range and size do not depend on delta, such that
    V' >= 0; V'(U) = 0 if and only if all plaquettes are 1; V'(U) = t sum_p (1 - u_p), the full Kogut-Susskind potential, whenever all 1 - u_p are <= eta; V' has the unchanged term t(1 - u_p) for all plaquettes except the fraction
    in (e); and the gap of (s/2)(-Delta) + V' on gauge-invariant, centre-neutral functions is < delta.

Proof of (a). theta_x is half the distance of U_(p_x) from 1, so |grad_l theta_x|^2 = 1/4 for each of the four links of p_x. For fixed other links Delta_l acts on a function of U_(p_x) as the Laplacian of SU(2) (bi-invariance);
on class functions this is (1/4)(d^2 + 2 cot(theta) d). So on functions of theta: -Delta = - sum_x (d_x^2 + 2 cot(theta_x) d_x). The U_(p_x) are independent and Haar distributed, so the products of characters
prod_x sin(n_x theta_x)/sin(theta_x), n_x = 1,2,..., are an orthonormal basis of Rad, with -Delta = sum_x (n_x^2 - 1). Multiplication by prod_x (2/pi)^(1/2) sin(theta_x) takes them to the Dirichlet basis of [0,pi]^Lam. V_j is a
bounded function of theta. exp(-TH_j) is positivity improving on L^2(C), and so is exp(-Th) on Rad; two positive ground states are not orthogonal, so they agree.
Complement. The gauge transformations at the four corners of p_x, acting on the four links of p_x only, form a group SU(2)^4 of isometries of SU(2)^4 whose orbits are the level sets of theta_x (gauge three links to 1, then conjugate).
Let F be a function of the four links with mean 0 on every orbit. The part of grad F along the orbit has square >= |N|^(-1) sum_(v,a) |K_(v,a) F|^2, N the covariant Laplacian of a 4-cycle, |N| <= 4, and the Casimir operator
- sum_(v,a) K_(v,a)^2 of the four corners is >= 3/4 on such F. So int |grad_orbit F|^2 >= (3/16) int |F|^2. Across the orbits, |d_theta rho|^2 <= mean over the orbit of |d_theta F|^2 for rho = (mean over the orbit of |F|^2)^(1/2)
(Cauchy-Schwarz; the flow of grad theta commutes with the group and so preserves the means). Now L^2(C) is the orthogonal sum over subsets S of Lam of the spaces of functions that have mean 0 on the orbits of p_x for x in S and are constant
on them for x not in S, tensored with functions of the links outside all p_x. H_j respects this sum. For S not empty, <F,H_j F> >= <rho,H_j rho> + (s/2)(3/16)|S| |F|^2 >= (E_0 + 3s/32)|F|^2, rho now being the root of the mean of |F|^2
over all orbits and outer links, a function of theta. Functions that are not constant in the outer links cost >= (s/2)(3/4). QED (a)

Proof of (b), (c). From here on everything is about h.
Step 1 (path measure and inequalities). Omega, E: ground state and energy of h on Lam; <phi_(x1)(t1) ... phi_(xn)(tn)> := (Omega, phi_(x1) exp(-(t2-t1)(h-E)) phi_(x2) ... phi_(xn) Omega) for t1 <= ... <= tn. These are the moments of a
stationary reversible process. They are limits (first time step eps = T/2^m -> 0, then period T -> infinity) of classical spin systems on Lam x {eps,...,T} with spins in I = [-pi/2,pi/2], single-spin law exp(-phi^2/(s eps)) dphi and
ferromagnetic pair couplings 1/(s eps) (neighbours in time, periodic) and eps j (neighbours in space): the kernel of (1_I exp((eps s/2)d^2) 1_I)^n is the Gaussian kernel times the probability that a Brownian bridge is in I at the
times k eps, and for eps -> 0 this decreases to the probability that it is in I all the time, which gives the Dirichlet kernel; V_j is bounded and continuous. (Time integrals converge too: for real A, <A(0)A(t)> is convex in t on [0,T].)
For these spin systems, hence for the limits:
 (G)   correlations are >= 0 and non-decreasing in every coupling, for fields >= 0 (Griffiths, Ginibre: any even single-spin law).
 (GHS) d^2<phi_a>/dh_b dh_c <= 0 for fields h >= 0 (Ellis-Monroe-Newman, CMP 46 (1976) 167: single-spin density exp(-v), v even, v' convex on [0,infinity); here v = phi^2/(s eps) + (2 phi/pi)^(2n), n -> infinity).
       At h = 0 the third derivatives of log Z vanish, so (L): <abcd> - <ab><cd> - <ac><bd> - <ad><bc> <= 0 at h = 0 (Lebowitz).
 (FKG) the spins are associated. So for functions A, B of finitely many spins with |d_a A| <= alpha_a, |d_b B| <= beta_b:  |Cov(A,B)| <= sum alpha_a beta_b Cov(phi_a,phi_b). (With A' = sum alpha_a phi_a, B' = sum beta_b phi_b the functions
       A' +- A, B' +- B are increasing; add Cov(A'+A,B'+B) >= 0 and Cov(A'-A,B'-B) >= 0, and the same with B replaced by -B.)
 (IR)  on X_M, k != 0: (1/T) <|int_0^T phi^(k,t) dt|^2> <= 1/(j eps(k)), eps(k) = 2 sum_i (1 - cos k_i), phi^(k) = |X|^(-1/2) sum_x e^(ikx) phi_x (Froehlich-Simon-Spencer, CMP 50 (1976) 79, for spins in R^n with any single-spin law:
       the time slices of phi_x are one spin in R^(T/eps), and j sum phi_x phi_y = -(j/2) sum (phi_x - phi_y)^2 + jD sum phi_x^2).
By phi -> -phi: <phi_x> = 0. (On C: multiply one link of every p_x by -1.)
Step 2 (spectral bounds). For real f on Lam let rho_f be the spectral measure of h - E in the vector sum f_x phi_x Omega; it has no mass at 0. Then int E drho_f = (s/2)|f|^2 (double commutator), and
2 int E^-1 drho_f = sum f_x f_y int dt G(x,0;y,t), G = two-point function. On X_M, for k != 0, with rho_k for the vector phi^(k) Omega and S_M(k) = int drho_k: 2 int E^-1 drho_k <= 1/(j eps(k)) by (IR), so by Cauchy-Schwarz
      S_M(k) <= (1/2)(s/(j eps(k)))^(1/2),     int e^(-tE) drho_k <= 1/(2e t j eps(k))   (e = 2.718..., from y e^(-y) <= 1/e).                       (8.1)
Step 3 (differential inequality). For a free box let chi_Lam(j) = max_x sum_y int dt G_Lam(x,0;y,t). By (L), d/dj G(a;b) <= int dt sum_z sum_(w~z) G(a;z,t) G(w,t;b). Sum over b: d/dj chi_Lam <= 2D chi_Lam^2 (first at finite eps, T), so
      1/chi_Lam(j1) - 1/chi_Lam(j2) <= 2D (j2 - j1)   for j1 < j2.                                                                                  (8.2)
By (G) all moments increase with Lam (added bonds) and are bounded: limits exist for Lam -> Z^D and are translation invariant. chi(j) := sum_x int dt G(0,0;x,t) in (0,infinity] is the limit of chi_Lam(j), and (8.2) holds for chi (1/infinity = 0).
Let j_c = sup{j: chi(j) < infinity}. At j = 0 the sites are independent: with <n|phi|1> = -8n/(pi(n^2-1)^2) for even n (0 for odd n) and E_n - E_1 = (s/2)(n^2-1),
      chi(0) = (256/(pi^2 s)) sum_(n even) n^2/(n^2-1)^5 = 0.42753/s,   so by (8.2)   j_c >= 1/(2D chi(0)) = 1.169 s/D.
If j_c < infinity (step 4), then chi(j_c) = infinity, since otherwise (8.2) would keep chi finite beyond j_c; and chi(j) >= 1/(2D(j_c - j)) for j < j_c. Scaling: h/s depends only on j/s, so j_c = kappa_D s.
Step 4 (chi(j) < infinity excludes long-range order on X_M; j_c < infinity). Claim: if chi(j) < infinity then S_M(0)/|X_M| -> 0. Suppose S_M(0) >= c0 |X| for infinitely many M. Let B = sum_x phi_x, E(h) the ground energy with -hB added.
On X_M take the trial state (Omega + BOmega/|BOmega|)/2^(1/2): E_per(h) <= E_per(0) + s/(4 c0 |X|) - h c0^(1/2)|X| (odd moments vanish; step 2). On the free box with the same sites, (GHS) says that -E_free'(h) is concave for h >= 0; it vanishes
at h = 0 and has slope <= |X| chi(j) there: E_free(h) >= E_free(0) - |X| chi(j) h^2/2. The two Hamiltonians differ by O(M^(D-1)). Divide by |X|, M -> infinity: c0^(1/2) h <= chi(j) h^2/2 for all h > 0, a contradiction.
Now |X|^-1 sum_k S_M(k) = <phi_0^2> >= pi^2/12 - 1/2 = 0.32247, the value at j = 0, by (G). With (8.1): S_M(0)/|X| >= 0.32247 - (1/2)(s/j)^(1/2) |X|^-1 sum_(k != 0) eps(k)^(-1/2), and the last mean tends to I_D (finite for D >= 2). So
for j > s (I_D/0.6449)^2 there is long-range order, hence chi(j) = infinity. This is the upper bound on j_c.
Step 5 (at j_c correlations still decay). Let 0 < j < j_c. G_Lam <= G on X_M (free box inside the torus, (G)). Fourier: G on X_M at (x,t) is |X|^-1 sum_k e^(ikx) int e^(-|t|E) drho_k. By step 4 the mode k = 0 contributes o(1). So by (8.1) the free
limit satisfies, for x = 0 and then for all x (Cauchy-Schwarz: |G(x,t)| <= G(0,t)),
      0 <= G(x,t) <= g_j(t) := int d^Dk/(2 pi)^D min{ (1/2)(s/(j eps(k)))^(1/2), 1/(2e t j eps(k)) },
and G(x,t) <= int e^(ikx) dnu(k) with a measure nu <= (1/2)(s/(j eps(k)))^(1/2) d^Dk/(2 pi)^D (a weak limit point, at fixed t). For a finite box G_Lam is continuous and non-decreasing in j, so G at j_c is the supremum over j < j_c, and both bounds
pass to j_c (weak limit of the nu). g_(j_c)(t) -> 0 for t -> infinity (dominated convergence), and G(x,t) -> 0 for |x| -> infinity (Riemann-Lebesgue).
Step 6 (one vacuum). The limit process for j <= j_c is stationary and reflection positive in time (limits of reversible Markov processes): reconstruction gives the Hilbert space, H >= 0 and the vacuum. By (FKG) and step 5 Cov(A, B shifted in time by t)
-> 0 for all Lipschitz functions A, B of finitely many phi_x(t_i); they are dense. So exp(-tH) converges weakly to the projection on the vacuum, and 0 is a simple eigenvalue. In the same way for shifts in space.
Step 7 (no gap). For f >= 0 of finite support step 2 gives in the limit int E drho_f <= (s/2)|f|^2 and 2 int E^-1 drho_f = sum f_x f_y int dt G(x-y,t), and rho_f({0}) = 0 by step 6. If H had no spectrum in (0,m), then
sum f_x f_y int dt G(x-y,t) <= s|f|^2/m^2. With f = R^(-D/2) on a cube of side R -> infinity the left side tends to chi(j) (or to infinity). So m^2 <= s/chi(j) <= 2Ds(j_c - j), and m = 0 at j_c. This is (c).
Step 8 (tori). On X_M step 2 with f = |X|^(-1/2) gives delta_M^2 <= s/chi_M, chi_M = sum_x int dt G_per(0,0;x,t) >= sum_y int dt G_Lam(0,0;y,t) for every fixed free box Lam, so liminf_M chi_M >= chi(j). This is (b). QED (b), (c)

Proof of (d). Let the charges sit at v and w, i the direction. For integers c, c' let g = -1 on the sites of the slab c < y_i <= c' and g = 1 elsewhere, the slab containing w and not v. F is odd under this gauge transformation, which changes the
signs of the links in direction i that leave the slices y_i = c and y_i = c', and nothing else. So F is a sum of a part that is odd in the first slice and a part that is odd in the second. A function that is odd in a slice has a half-integer spin
on at least one link of the slice, so there (s/2)(-Delta_slice) >= 3s/8. Slices with c not = 0 mod b contain no link of any p_x; V_j does not depend on them, the sign changes commute with H_j, and the rest of H_j is >= E_0. On the torus there are
>= R(1-1/b) - 1 disjoint pairs (c,c') of such slices, one on each of the two ways from v to w (single slices do in a free box). QED (d)
Proof of (e). The links of the p_x and the other links are independent tensor factors and H is a sum over the two factors: the vacuum is the product of the two vacua, and excitations of the first factor are excitations of the whole. Each p_x
shares a link with 12 other plaquettes for D = 3. QED (e)
Proof of (f). Take j = j_c and by (e) a torus on which the gap of the Hamiltonian H'' in (e) is < delta/2. Up to a constant its scalar part is A0 = sum_x a_x, a_x = (j/2) sum_(y~x) (pi^2/4 - phi_x phi_y) >= 0. For eta > 0 let kap_x in [0,1]
be a continuous function of the numbers 1 - u of p_x and of its neighbours p_y, equal to 1 if all of them are <= eta and to 0 if one is >= 2 eta. Put
      V' = t sum_(p in e) (1 - u_p) + sum_(p left out in (e), p not a p_x) min{ t(1 - u_p), t eta } + sum_x [ (1 - kap_x)(a_x + eta) + kap_x t(1 - u_(p_x)) ].
All terms are >= 0. If V' = 0, then kap_x = 1 for all x (else the term with eta is positive), so u_(p_x) = 1, and the other terms give u_p = 1 for the other plaquettes. If all 1 - u_p <= eta, V' is the Kogut-Susskind potential. Where kap_x > 0, the
angles theta at x and its neighbours are <= arccos(1 - 2 eta), so a_x <= j D pi arccos(1 - 2 eta). So V' differs from the potential of H'' + const by at most C eta^(1/2) times the number of blocks, C independent of eta. On this fixed torus every
eigenvalue moves by at most that (min-max). Choose eta small. QED (f)

**Remark 8.1 (PROVED; cubic symmetry).** D = 3, b >= 4: take in each block the central plaquettes of the six faces of a cube of side 3 instead of one plaquette. They have no link in common, and V_j = - j sum over the six kinds and over neighbouring
blocks is invariant under all rotations and reflections of the block lattice. This is six independent copies of h; Theorem 8 holds with the same j_c.
**Remark 8.2 (PROVED; a second example, with the vacuum written down; D >= 3, tori).** Let Omega_J = exp((J/2) sum_<xy> u_x u_y) and W_J = (s/2) Delta Omega_J/Omega_J. From Delta u_x = -3u_x, |grad u_x|^2 = 1 - u_x^2 and disjointness
      W_J = (s/2)[ (J^2/4) sum_x (1 - u_x^2)(sum_(y~x) u_y)^2 - 3J sum_<xy> u_x u_y ],
a polynomial in the traces of neighbouring p_x. (s/2)(-Delta) + W_J >= 0 has the vacuum Omega_J with energy 0. Its density Omega_J^2 is the classical nearest-neighbour ferromagnet with coupling J and single-spin law (2/pi)(1-u^2)^(1/2) du. With
f = |X|^(-1/2) sum_x u_x, |grad f|^2 <= 1, so the gap is <= (s/2)/chi_M(J), chi_M = E f^2. The single-spin law is of Ellis-Monroe-Newman type (v' = u/(1-u^2)), so steps 3, 4 and 8, now without time, give J_c with 2/D <= J_c <= 4G(0) (D = 3: 0.66 to
1.02; E u^2 = 1/4 at J = 0) and gap -> 0 at J_c. (Step 4 classically: if E B^2 >= c0|X|^2 then |B| >= (c0/2)^(1/2)|X| with probability >= c0/2, so the pressure has a cusp at h = 0.) Nothing about paths is needed for this example.
