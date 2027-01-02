# Statements and proofs to be checked

## 2. Setting

Torus (Z/L)^D, D >= 2; E = positively oriented links, P = plaquettes, |E| = D L^D, |P| = D(D-1)/2 L^D; C = SU(2)^E with Haar measure dU.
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

## 3. The curvature of the orbit space is a cutoff-size constant

**Lemma 1 (PROVED; O'Neill's formula in Bochner form).** Let f be smooth and gauge invariant, U regular, x = grad f(U). Then
  |Hess f|^2 = |Hess f restricted to horizontal|^2 + Q_U(x),   Q_U(x) = 2 |P_H M_x N^(-1/2)|^2 + |P_V M_x N^(-1/2)|^2  (Hilbert-Schmidt),
and the Bakry-Emery Ricci tensor of the orbit space B with the image of mu is, on horizontal x,
  Ric_{B,mu}(x,x) = (1/2)|x|^2 + Q_U(x) - 2 Hess log Omega (x,x).
Proof. The flow of K_xi consists of isometries that preserve f, so [K_xi, grad f] = 0 and nabla_{K_xi} grad f = nabla_{grad f} K_xi = M_x xi.
Hence Hess f(K_xi, .) = <M_x xi, .>. The vectors D_U N^(-1/2) e_j are an orthonormal basis of the vertical space; splitting the
Hilbert-Schmidt norm into HH, 2 x HV and VV parts gives Q_U. L maps gauge-invariant functions to gauge-invariant functions, so
Gamma_2 = |Hess f|^2 + ((1/2) - 2 Hess log Omega)(grad f, grad f) is also the Gamma_2 of the quotient; the Hessian of f on B is the
horizontal block (O'Neill). Subtract. Every covector at a regular point of B is the differential of an invariant function. QED

**Lemma 2 (PROVED; pinching).** (a) On the torus, at every regular U and horizontal x:  Q_U(x) >= |x|^2/(4D). Consequently
|Hess f|^2 >= |grad f|^2/(4D) everywhere on C for every smooth gauge-invariant f.
(b) D >= 3. Take a finite box with gauge transformations equal to 1 on the boundary (then the gauge group acts freely and B is a smooth compact
manifold). For EVERY field U and every horizontal x
  Q_U(x) <= (4 G(0) - 1/D) |x|^2,   G = Green function of -Delta on Z^D;   D = 3: G(0) = 0.25273..., 4G(0) - 1/3 = 0.6776...
So the curvature term (1/2)|x|^2 + Q_U(x) of the orbit space lies between 1/2 and 1.178 times |x|^2 in D = 3, for all fields and all box sizes.
In energy units: between 1/2 and 1.178 times g0^2/(2a). It carries no information on the field and no scale except the cutoff.
Proof. (a) Q_U(x) >= tr(N^-1 M_x* M_x) >= (4D)^-1 tr M_x* M_x, as N <= 4D. The components of M_x xi on different links are orthogonal, and
sum_a |[x_l, T_a]|^2 = 2|x_l|^2, so tr M_x* M_x = sum_l (1/4)(2 + 2)|x_l|^2 = |x|^2 (two endpoints per link). The last claim follows by
Lemma 1 and density of regular points.
(b) Q_U(x) <= 2 tr(N^-1 M_x* M_x) = 2 sum_l (1/4) tr( ad_{x_l} R_l N^-1 R_l* ad_{x_l}* ) <= sum_l |x_l|^2 |R_l N^-1 R_l*|. Now N = 2D - A_U on the
interior sites, where A_U is a sum of parallel transports, and N^-1 = sum_n A_U^n/(2D)^(n+1). The norm of the (v,w) block of A_U^n is at most
the number of n-step paths from v to w in Z^D, so |N^-1(v,w)| <= G(v-w). Hence |R_l N^-1 R_l*| <= 2G(0) + 2G(e_1) = 4G(0) - 1/D, because
2D(G(0) - G(e_1)) = 1. (Links with one endpoint on the boundary give less.) QED
Remark. In D = 2 the upper bound is lost: G(0) is replaced by (1/2 pi) log L. The orbit-space curvature then grows like the logarithm of the box.

## 4. The budget

**Theorem 1 (PROVED).** Let f be a gauge-invariant eigenfunction, Lf = lambda f, lambda > 0. Then
  2 E[Hess log Omega(grad f, grad f)] = E[ |Hess f|^2 + (1/2)|grad f|^2 ] - lambda E|grad f|^2 ,                                        (1)
and E[|Hess f|^2 + (1/2)|grad f|^2] >= k_D E|grad f|^2 with k_D = 1/2 + 1/(4D). Therefore
  2 E[Hess log Omega(grad f, grad f)] / E[ |Hess f|^2 + (1/2)|grad f|^2 ]  >=  1 - lambda/k_D .                                         (2)
Proof. Integrated Bochner formula on the closed manifold C with weight Omega^2: E(Lf)^2 = E[|Hess f|^2 + ((1/2) - 2 Hess log Omega)(grad f,grad f)].
The left side is lambda^2 E f^2 = lambda E|grad f|^2. The lower bound is Lemma 2(a). QED
In words: along a light state the vacuum functional is, on average, log-CONVEX, and it uses up the whole curvature except the fraction lambda/k_D.

**Theorem 2 (PROVED; curvature arguments prove too much in D = 3).** Let c > 0, K >= 0 and suppose
  (CI)   E(Lf)^2 >= c E|grad f|^2 - K E f^2     for all smooth gauge-invariant f.
(a) Then every eigenvalue lambda of L on gauge-invariant functions satisfies lambda (c - lambda) <= K. With K = 0: lambda_1 >= c.
(b) (CI) follows from each of: Ric_{B,mu} >= c pointwise at the regular points (K = 0); the margin inequality
  CM(theta):  2 E[Hess log Omega(grad f,grad f)] <= theta E[|Hess f|^2 + (1/2)|grad f|^2],  theta < 1   (c = (1-theta) k_D, K = 0);
  the same with an extra + K E f^2 on the right (c = (1-theta) k_D).
(c) Let a_n -> 0 with couplings g_n and boxes L_n, and let there be gauge-invariant eigenstates of excitation energy E_n in [M_1, M_2],
  0 < M_1 <= M_2 < infinity. If a_n/g_n^2 -> 0, then in (CI) with K = 0 necessarily c_n <= 2 a_n M_2/g_n^2 -> 0, and in CM
      1 - theta_n <= 2 a_n M_2/(k_D g_n^2) -> 0.
  If c is kept fixed, the defect must satisfy (g_n^2/2a_n) K_n/c >= E_n/2 for large n: it is at least of the size of every physical energy that occurs.
Proof. (a) Insert the eigenfunction: lambda^2 >= c lambda - K. (b) First: Gamma_2 >= Ric_{B,mu}(grad f,grad f) by Lemma 1. Others: Bochner
and Lemma 2(a). (c) lambda_n = 2 a_n E_n/g_n^2 -> 0 and (a). QED
Where the dimension enters. In D space dimensions g0^2 = e^2 a^(3-D) classically, so a/g0^2 = a^(D-2)/e^2.
  D = 1: a/g0^2 -> infinity. No contradiction; indeed V = 0, Omega = 1 and the gap IS the curvature effect.
  D = 2: a/g0^2 = 1/e^2. No contradiction: a fixed margin is compatible with a finite mass (this is the Feynman / Karabali-Nair case).
  D = 3: asymptotic freedom, g0^2 ~ 1/log(1/a), so a/g0^2 -> 0: the margin must close. D >= 4: a^(D-2)/e^2 -> 0 as well.
The hypothesis in (c) is only that the continuum limit has some neutral state of finite, non-zero energy. A theory that violates it has no
particle content to have a gap for.

## 5. Three statements that assume nothing about a continuum limit

**Theorem 3 (PROVED; no margin holds for all boxes and couplings).** D = 3, L even, 12 g0^2 L^4 <= 1. Then lambda_1 <= 2/L on gauge-invariant
functions. Hence CM(theta) on that box forces 1 - theta <= (24/7)/L, and no theta < 1 (no c > 0 with K = 0 in (CI)) works for all L and g0, although the
curvature term is >= (7/12)|x|^2 on every one of these orbit spaces.
Proof. Write p(y) = (1/2) tr P(y), P(y) = Polyakov line in direction 1 through y in (Z/L)^2, pbar = L^-2 sum_y p(y).
 1. E_0 <= 6|E|. Trial state prod_l Z^(-1/2) exp(b (1/2)tr U_l), b = 16/g0^2. With z = 1 - (1/2)tr U_l the law of z has density proportional to
    exp(-2bz) sqrt(z(2-z)); since sqrt(2-z) decreases, E z <= 3/(4b). |grad (1/2)tr U|^2 = z(2-z)/4 <= z/2 gives kinetic energy <= (s/2)(3b/8) per
    link. |U_p - 1| <= sum over its 4 links of |U_l - 1| (quaternion norm, |q-1|^2 = 2(1 - Re q)) gives 1 - (1/2)tr U_p <= 4 sum z_l, so potential
    energy <= 12 t/b per plaquette. With |P| = |E|: 3 + 3 = 6 per link.
 2. t E V <= E_0, so by symmetry E(1 - (1/2)tr U_p) <= (3/2) g0^2 for each plaquette.
 3. For neighbouring y, y': P(y) = product of L factors p_j v_j with W P(y') W^-1 = product of the v_j, p_j plaquettes. So |p(y) - p(y')| <= sum_j |p_j - 1| and
    E|p(y)-p(y')|^2 <= L^2 * 2 * (3/2) g0^2. Any two y, y' are at most L steps apart: E|p(y)-p(y')|^2 <= 3 g0^2 L^4.
 4. E p(y)^2 >= 1/4. Indeed p^2 = (1 + chi_1(P))/4, chi_1 = character of spin 1, and E chi_1(P) >= 0 by reflection in the site planes x_1 = 0, L/2:
    P = AB with A, B the two halves; the reflection takes A to B^-1, so chi_1(P) = sum_mn R_mn(A) R_mn(A reflected). E[.] is the limit tau -> infinity,
    then Trotter step -> 0, of a path measure with weight (heat kernels, one per link) x exp(-V), and no plaquette crosses the planes; given the path of
    the links in the planes, the two sides are independent mirror images, so each term is the mean of a square.
 5. E pbar^2 = mean over y,y' of (E p(y)^2 + E p(y')^2 - E(p(y)-p(y'))^2)/2 >= 1/4 - (3/2) g0^2 L^4 >= 1/8. E pbar = 0 (centre symmetry).
 6. |grad_l p(y)|^2 = (1 - p(y)^2)/4 for the L links of the line, so |grad pbar|^2 <= L^-4 L^2 L/4 = 1/(4L). lambda_1 <= (1/(4L))/(1/8). QED
What it does not say. The trial state is odd under the centre symmetry and the boxes are tiny in physical units. In that sector and regime the gap closes by
tunnelling for every D >= 2 (also D = 2), so Theorem 3 does not separate D = 2 from D = 3. Only Theorem 2 does.

**Theorem 4 (PROVED; the pointwise criterion is false for the true vacuum).** D = 3, L >= 3 odd. Let T be the field U_(x,i) = q_i := exp(pi T_i) = -i sigma_i.
Then [T] is a smooth point of the orbit space, grad Omega(T) = 0, and Ric_{B,mu} at [T] has an eigenvalue at most
        6 G_L - 8/g0^4      (also at most 6 G_L + 12/g0^2 - 16/g0^4),
  G_L = L^-3 sum_k [2 sum_i (1 - cos k_i)]^-1, k_1 in (2pi/L)Z, k_2,k_3 in (2pi/L)(Z+1/2).   G_L < 0.41 for all odd L, G_L -> 0.2527.
So for g0^2 <= 1.8 it is negative for every odd L, and it tends to -infinity as g0 -> 0. No bound Ric_{B,mu} >= c > 0, and no bound from below that is uniform
in g0, holds on the lattice at weak coupling.
Proof. (i) q_i q_j = - q_j q_i for i != j: every plaquette of T is -1, V(T) = 2|P|.
(ii) A gauge transformation that fixes T satisfies g_{x+i} = q_i^-1 g_x q_i; around the cycle g_x commutes with q_i^L = +- q_i (L odd) for i = 1,2,3, so g = +-1: regular.
(iii) Conjugation of all links by q_k followed by multiplication of all links of the directions i != k by -1 fixes T and is a symmetry of H. On tangent vectors at T it acts by
x_l -> Ad(q_k) x_l. The Ad(q_k), k = 1,2,3, are the three diagonal matrices diag(+,-,-), diag(-,+,-), diag(-,-,+): no common fixed vector. So grad log Omega(T) = 0.
(iv) From H Omega = E_0 Omega: Delta log Omega (T) = Delta Omega/Omega (T) = (2/s)(t V(T) - E_0) >= (2/s)(2t|P| - t|P|) = 24 L^3/g0^4, as E_0 <= <1,H 1> = t|P|, |P| = 3L^3.
(With E_0 <= 6|E| instead: >= (48/g0^4 - 36/g0^2)L^3.) As grad log Omega(T) = 0, Hess log Omega(K_xi, .) = 0 at T by Lemma 1's argument, so the trace over horizontal
directions is the full trace.
(v) sum over an orthonormal basis x of |M_x xi|^2 = (1/2) sum_l |R_l xi|^2 = 2D|xi|^2 - (1/2)<xi,N xi>. So the trace of Q_T over horizontal x is at most
2 tr N^-1(2D - N/2) = 12 D L^3 G_L - 3L^3 (D = 3: (36 G_L - 3)L^3), since at T the colour component a of N is sum_i (2 - 2 eps_ia cos k_i), eps_ia = +1 if a = i, -1 otherwise,
and k -> k + pi turns periodic momenta into half-integer ones for L odd; so tr N^-1 = 3 L^3 G_L.
(vi) dim(horizontal) = 9L^3 - 3L^3 = 6L^3. Trace of Ric_{B,mu} <= 3L^3 + (36G_L - 3)L^3 - 48 L^3/g0^4; divide by 6L^3.
(vii) G_L = int_0^inf h a^2 dtau with h, a the periodic / antiperiodic heat kernels at 0 on Z/L. h <= p(0) + 1/L, 0 < a <= p(0), p = heat kernel on Z (decreasing in |m|). So
G_L <= G(0) + L^-1 L^-2 sum_{k,k' half-integer} [2(1-cos k)+2(1-cos k')]^-1 <= 0.2528 + L^-1 (0.735 + (1/2) log((L+1)/2)), using 2(1-cos k) >= 4k^2/pi^2; this is < 0.41 for
L >= 11, and the finite sums for L = 3,5,7,9 are 0.2114, 0.2288, 0.2358, 0.2396 (scripts/green_twist.py). QED
This is the hypothesis of the conditional gap theorem in the literature (a uniform positive bound on the Bakry-Emery Ricci tensor of the vacuum), tested with the lattice cutoff.

**Theorem 5 (PROVED; smooth fields never see the cancellation).** Any D >= 2, L, and ANY positive smooth function Omega on C invariant under gauge and centre transformations. On the
circle of flat fields c(theta): U_(x,1) = exp(theta T_3), all other links 1, one has V = 0 and
   (1/period) int [ (1/2)|c'|^2 - 2 Hess log Omega(c',c') ] dtheta = (1/2)|c'|^2.
Proof. c is a geodesic, c' = T_3 on the links of direction 1, horizontal. c(theta + 4pi/L) is gauge equivalent to c(theta) by g_x = exp(4 pi x_1 T_3/L). Along a geodesic
Hess log Omega(c',c') = (log Omega(c))'', and the integral of the second derivative of a periodic function is 0. QED
So on average over this circle of flat fields the curvature criterion announces a gap of at least g0^2/(4a), in every dimension, in gapped and in massless theories, whatever the vacuum
is (at a single flat field nothing is claimed). By Theorem 1 the light states see the opposite. (For U(1) the same integral is 0.)

**Proposition 6 (PROVED; no cutoff, no scale).** On R^D the dilation (d_s A)(x) = s A(sx) maps gauge orbits to gauge orbits, multiplies the L^2 metric by s^(2-D) and the magnetic
energy by s^(4-D). Hence for D != 2 the orbit space is isometric to itself with the metric multiplied by any positive constant. Every number in [0,infinity] that is attached to
Riemannian (or metric) spaces in an isometry-invariant way and scales with a non-zero power of the metric (infimum of the Ricci tensor, spectral gap of the Laplacian, inverse
squared diameter, Cheeger constant, ...) is therefore 0 or infinity on it. Only for D = 2 can it be a finite non-zero number, in units of e^2.
Proof. |d_s a|^2 = s^2 int |a(sx)|^2 dx = s^(2-D)|a|^2; F scales by s^2; d_s intertwines g(x) with g(sx). QED   (The scaling of distances is in Orland's paper.)

## 6. The same budget for the Euclidean lattice theory (transfer matrix)

**Theorem 2T (PROVED).** Let W be a smooth gauge-invariant function on C, tau = g0^2/2, T = exp(-W/2) exp(tau Delta) exp(-W/2) (for W = - sum_p log k_tau(U_p), k = heat kernel,
this is the transfer matrix of the isotropic heat-kernel lattice action in D+1 dimensions). T Phi = Lam Phi the ground state, Psi = exp(-W/2) Phi, Psi_sig = exp(sig Delta) Psi,
nu_sig = Lam^-1 Psi_sig Psi_(tau-sig) dU for 0 <= sig <= tau. These are probability measures, nu_0 = nu_tau = Phi^2 dU. Let T(Phi f) = exp(-aE) Lam Phi f with f gauge invariant and
not constant, f_sig = exp(sig Delta)(Psi f)/Psi_sig. Then
  int_0^tau int 2 Hess log Psi_sig (grad f_sig, grad f_sig) dnu_sig dsig = int_0^tau int [ |Hess f_sig|^2 + (1/2)|grad f_sig|^2 ] dnu_sig dsig - (1/2)(1 - exp(-2aE)) int |grad f|^2 dnu_0 .
If int [ |Hess h|^2 + ((1/2) - 2 Hess log Psi_sig)(grad h, grad h) ] dnu_sig >= c int |grad h|^2 dnu_sig for all sig and all smooth gauge-invariant h, then aE >= c g0^2/2.
Hence Theorem 2 (b), (c) hold for the Euclidean theory with log Omega replaced by log Psi_sig: a margin 1 - theta implies 1 - theta <= 2aE/(k_D g0^2).
Proof. Psi_tau = Lam exp(W/2) Phi, so Psi_0 Psi_tau = Lam Phi^2 and f_tau = exp(-aE) f. (d_sig - Delta)(Psi_sig f_sig) = 0 gives d_sig f_sig = A_sig f_sig, A_sig = Delta + 2 grad log Psi_sig . grad.
Integration by parts: d/dsig int g dnu_sig = int (d_sig - A_sig) g dnu_sig. With g = |grad f_sig|^2 Bochner's formula gives (d_sig - A_sig) g = -2 Gamma_2^sig(f_sig). So
F(sig) = int |grad f_sig|^2 dnu_sig has F' = -2 int Gamma_2^sig(f_sig) dnu_sig and F(tau) = exp(-2aE) F(0): the identity. Under the hypothesis F' <= -2cF, so exp(-2aE) <= exp(-2c tau). QED
Finite levels: relative to its inputs T1 to T6, C, T10 the record shows that the Wilson transfer matrix on every torus of fixed physical size has infinitely many levels with a finite limit
(CITED: drafts/one-coupling.md, Corollary 7.10 and (b)). So the hypothesis of Theorem 2(c) is not empty there. (For the heat-kernel action the same is expected from Theorem 7 of that file; I have
not checked that its proof covers the levels: ARGUED.) In that setting the uncancelled fraction is at most C beta/xi(beta), exponentially small in beta.
Earlier trace in the record: drafts/stress.md, section 7, item 19, one sentence without proof ("at one site it is cancelled by the magnetic energy at leading order").

