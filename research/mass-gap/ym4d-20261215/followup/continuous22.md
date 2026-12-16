# Interacting plaquette blocks of arbitrarily large stiffness and their missing-face cost

16 December 2026 UTC, R22 OpenAI Codex same-lineage continuous-transfer worker. Working argument, not independent/formal verification. This attacks CT21's missing spatial reference by retaining a positive density of elementary plaquettes at arbitrarily large Hamiltonian magnetic coefficient in the reference. It also tests the **unretained** plaquettes: an exact normalized likelihood second moment diverges even for a single unretained plaquette on the continuous-time scale. Not a homogeneous isotropic mass-gap proof.

## Sufficient block gap, even on the full link space (PB22.1)

Fix SU(2) with the unit 3-sphere metric, probability Haar, `K_e=-Delta_e/2`, eigenvalues l(l+2)/2. On one elementary plaquette of four oriented edges let
\[
 H_\kappa=\sum_{e=1}^4 K_e-\kappa\chi_1(q),\quad
 q=h_1h_2h_3h_4,\quad\chi_1(q)=2\cos\theta,\quad\kappa\ge0.
\]
Reversing edge orientation by inversion preserves K and Haar. Bounded potential gives compact resolvent and strictly positive heat kernel by the Feynman--Kac formula. Its normalized positive ground vector `phi` is unique; vertex-gauge invariance implies it is a class function of q, since on a single cycle three edges can be gauged to identity and the remaining holonomy is determined up to conjugacy. In the invariant subspace the kinetic action is `-2 Delta_q`: each edge derivative contributes the same bi-invariant Laplacian on a function of q. Radial Haar density is proportional to sin^2(theta); multiplying by sin(theta) reduces the shifted radial Hamiltonian to
\[
 -2\partial_\theta^2-2+2\kappa(1-\cos\theta),\quad 0<\theta<\pi
\]
with Dirichlet endpoints. This identification also follows directly by the character basis sin((l+1)theta), so no additional endpoint self-adjoint extension is assumed. In the following eigenvalue calculation drop the constant -2, and write `epsilon_j` for the ordered eigenvalues of the remaining one-dimensional Dirichlet operator.

For kappa>=1,
\[
 4kappa\theta^2/\pi^2\le 2kappa(1-\cos\theta)\le \kappa\theta^2.
\]
By zero extension to the half-line followed by min--max, the lower bound for the second eigenvalue is `epsilon_1 >= (14 sqrt(2)/pi) sqrt(kappa)`: the odd oscillator levels of -2 d^2+4 kappa theta^2/pi^2 on the line are 3 and 7 times sqrt(8 kappa)/pi. The sine trial v(theta)=sin(pi theta/a) in [0,a] and zero elsewhere has energy at most
\[
 2\pi^2/a^2+\kappa a^2(1/3-1/(2\pi^2)).
\]
Its minimizing a=(2 pi^2/[kappa (1/3-1/(2 pi^2))])^(1/4) is <=pi at kappa>=1. Hence
\[
 \epsilon_0\le2\sqrt{2\pi^2/3-1}\sqrt\kappa,quad
 \epsilon_1-\epsilon_0\ge
 [14\sqrt2/\pi-2\sqrt{2\pi^2/3-1}]\sqrt\kappa>\sqrt\kappa .
\]
For 0<=kappa<=1 the *unshifted* radial kinetic levels start 0,6 and the potential norm is <=2 kappa. The Haar constant trial has zero energy, so radial gap >=6-2 kappa>=4. Thus the radial ground-state-transform Poincare constant (spectral gap) is >=1 for all kappa.

This is not yet the full block: residual plaquettes need not be invariant under the reference block vertex group separately. Use coordinates (h1,h2,h3,q), product Haar, and the exact ground measure `mu=phi(q)^2 Haar^4`. If F on original links becomes f in these coordinates, differentiating at fixed q changes only h_i and h4. Group multiplication translations and inversions are isometries, so
\[
 \sum_{i=1}^3|\nabla_{h_i}f|^2+|\nabla_q f|^2
 \le2\sum_{i=1}^3|\nabla_{h_i}F|^2+7|\nabla_{h_4}F|^2
 \le7\sum_{i=1}^4|\nabla_{h_i}F|^2.
\]
Indeed each free-coordinate gradient is bounded by the sum of the indicated original gradient norms; the q derivative only changes h4. The transformed ground-state Dirichlet form of H_kappa-E0 is one half the last original gradient sum integrated against mu, by integration by parts and the ground equation (first for smooth functions, then closure). The three free Haar coordinates each have kinetic gap 3/2. In q coordinates, use angular conditional variance on S^2 uniform (gap 2 for -Delta, with coefficient sin(theta)^(-2)>=1), then radial variance of the angular average. The radial gap above was for kinetic coefficient 2, hence coefficient 1/2 gives gap >=1/4. Jensen bounds the squared derivative of angular averages by the averaged squared radial derivative. Therefore q measure has Poincare gap >=1/4, including nonradial functions. Tensorizing the four product probability measures by iterated conditional variance, the full block gap is
\[
                        \boxed{g=1/28\quad\text{uniform in }\kappa\ge0.}\tag{PB22.1}
\]
This argument uses the true block ground weight; Haar Poincare for a strongly pinned block without that transformation would not show its gap.

## A spatially interacting exact reference and all-period thermal bounds (PB22.2)

On an even cubic spatial torus of side n>=6, N=n^3, select xy plaquettes based at even x and even y in each z layer. There are N/4 selected faces with disjoint edge sets (in fact disjoint vertex sets). Use for reference blocks these four-edge plaquettes and each remaining individual edge. Retain magnetic coefficients kappa_p anywhere in [0,K] on selected plaquettes, K>=0 arbitrary finite. The reference Hamiltonian is their independent sum and singleton kinetics. The target H is this reference plus residual magnetic interactions -kappa_p chi_1 on other faces. The reference full product Hilbert space is used, not a gauge projection on each independent block. Its positive unique ground is also invariant under global gauge and flat-sign symmetries, and so is the target's unique positive ground at any fixed box; the restricted heat has the same true top and is bounded by full heat.

For clarity the coarse mixing estimate is on one block. Fix s0>0 with free kinetic block heat kernel in [a,b] uniformly for all one- and four-edge blocks at time s0 (compactness/strict positivity; s0 can be chosen large using the ordinary Peter--Weyl tail). Feynman--Kac gives bounds a exp(-2Ks0), b exp(2Ks0) for its unnormalized heat kernel. The ground equation gives max(phi)/min(phi)<= (b/a) exp(4Ks0); normalization in Haar then gives min(phi)>=(a/b)exp(-4Ks0). Since E0<=2K, the ground-transformed kernel p_s0 w.r.t. phi^2 Haar is at most C exp(12Ks0), with C independent of K. It is a symmetric Markov kernel. For s>=2s0, p_s(x,y)-1 is the inner product of p_s0(x,.)-1 with the centered Markov semigroup of time s-2s0 applied to p_s0(y,.)-1. The two squared norms are <=sup p_s0, since their integrals before centering are 1. By (PB22.1) (and singleton gap),
\[
                \sup_{x,y}|p_s(x,y)-1|\le C e^{12Ks0-g(s-2s0)}.
\]
Choose a common L=A(1+K) with absolute A large enough to make this <=epsilon0 below. This is one-block mixing, not whole-volume Doeblin. No rate at the physical continuum follows from it.

Fix D=512 and epsilon0=1/(100D^2). Restrict residual coefficients by |kappa_p|<=log(1+epsilon0)/(2L), so exp(2|kappa_p|L)-1<=epsilon0. Over time circle mL, use independent endpoints with the normalized block ground laws and independent bridge seeds in each block segment. The conditional bridge is that of the actual ground-transformed block process (a compact elliptic diffusion); its path law at given endpoints is normalized to one. Feynman--Kac, cutting at the coarse endpoints, gives exactly
\[
 e^{mL E_{0,ref}}\operatorname{Tr}e^{-mL H}
   =\mathbb E_{base}\prod_{b,j}p_L(x_{b,j},x_{b,j+1})
              \prod_{p\,unretained,j}\exp\left(\kappa_p\int_{jL}^{(j+1)L}\chi_1(q_p(t))dt\right).
\]
The additive reference energy is the sum of the actual block ground energies. Time boundaries do not duplicate potential integrals. Each kinetic factor minus 1 and each residual factor minus 1 has sup norm <=epsilon0. Every residual face touches at most four blocks. A four-edge block touches at most 16 distinct spatial faces; an endpoint thus occurs in at most 34 factors (two blocks of time and at most two kinetic factors); a seed occurs in at most 16. A factor uses <=12 base variables. The graph of factors sharing any base variable has closed degree <=D; number of factors <=6Nm. The base variables are independent, not the actual paths under the reweighted law. Every connected-component moment of a subset of factors factors exactly between disconnected components.

Apply the CT21.4--7 elementary deletion and connected coefficient argument with these constants: for any subset S and distinguished a, the polynomial Z_S(z) is Z_{S\setminus a}(z) plus the sum over connected B containing a of z^{|B|} E prod_{i in B}(f_i) times Z_{S\setminus N[B]}. The induction for |z|<=2 bounds deletion ratio minus 1 by delta=1/(2D) because
\[
 \sum_{k\ge1}(2e\epsilon_0)^k D^{2(k-1)}<\delta.
\]
Telescoping logs gives |log Z(z)|<=12 delta Nm. A nonzero coefficient of degree k of this log, with individually marked factors before setting all z_i=z, has connected support of at most k indices, by factorization and the logarithm identity. For k<m/2 rooted supports and their moments identify with those on every longer circle: one temporal index-step at most per adjacency, and no variable aliasing before wrapping. Weight each choice of root by its exponent divided by total degree k. The log coefficient per coarse time is exactly equal between periods through degree <m/2. Cauchy's bounds and subtracting the two tails show |`log Z_m/m-log Z_{m'}/m'`|<=48 delta N 2^(-m/2) for m'>=m>=8. Only then let m'→infinity at fixed box and couplings to subtract the true target ground energy. Positivity, compact resolvent and trace summability give that limit. It follows that with the *target* E0,
\[
 \boxed{0\le\log \operatorname{Tr}e^{-t(H-E_0)}
        \le C Nm 2^{-m/2},\quad t\ge mL,\quad m\ge8.}\tag{PB22.2}
\]
Monotonicity in t is spectral, not in any magnetic coupling. Taking the root at fixed cutoff gives gap >=log 2/(2L). This is a spatially interacting reference with an arbitrarily large bare product on a fixed positive fraction of spatial faces, rather than independent Haar link bridges. The bound deteriorates as K grows because of the conservative mixing length and its residual-coupling requirement; it is not isotropic.

## Return to genuine anisotropic discrete Wilson (PB22-D)

The same construction works at finite large temporal inverse coupling beta, with selected face spatial factors exp((kappa_p/beta) chi_1), 0<=kappa_p<=K, and residual |kappa_p|<=c/(1+K). For every fixed finite K the beta threshold can depend on K but not n. Here is the needed uniform block estimate. In CH21.2 the norm convergence over time beta s works for any fixed bounded spatial potential, not just small coupling: its proof uses B_beta=(exp(V/beta)-1) beta, the bounded Dyson tail and all-degree norm convergence of C_beta^j. On a single four-edge block V=kappa chi_1, 0<=kappa<=K; B_beta converges uniformly to V, and all estimates on finite time simplices are uniform on that compact interval (B_beta uniformly bounded and the free C_beta independent of kappa). Thus T_{beta,kappa}^{ceil(beta s0)} converges in norm to exp(-s0 H_kappa) uniformly in kappa. The true moving top and first excitation eigenvalue converge by min--max. The limiting ratio is <=exp(-g s0) and the limiting top >=1 (constant trial E0<=0). Uniform norm convergence therefore yields second/top ratio of the ceil(beta s0)-th powers <=exp(-g s0/2) once beta>=beta_*(K); enlarging threshold to beta>=1 and ceil(beta s0)<=2 beta s0 yields one-step ratio <=exp(-g/(4beta)). Singleton block has the same or stronger estimates.

Normalize the actual reference block by its own top r and ground phi. Put u0=ceil(beta s0) and choose s0 large enough that CT21.2 on each link bounds the u0-step kinetic kernel between fixed positive constants. Pointwise the u0-step reference kernel is between exp(-2K u0/beta) and exp(2K u0/beta) times the kinetic block kernel (exact path expansion, endpoint half-weights counted once). The same ground ratio estimate bounds min(phi); minmax using C_beta^(1/2) W C_beta^(1/2) gives r>=exp(-2K/beta). Hence p_u0<=C exp(12K u0/beta). Centered semigroup composition now bounds p_Ld-1 by C exp(12K u0/beta-g(Ld-2u0)/(4beta)). Choose Ld=ceil(A' beta(1+K)) and A' absolute large to make this <=epsilon0. Residual per microscopic face coefficient |kappa_p|/beta, so for absolute c>0 sufficiently small, |kappa_p|<=c/(1+K) ensures the coarse residual product minus 1 has norm <=epsilon0 (Ld/beta<= (A'+1)(1+K)). The exact product reference transfer is replaced by the full target via multiplication by residual W^(1/2) on both sides. Its trace paths use independent reference-block bridge seeds and endpoints as above, with the scalar product of block tops to the appropriate time power removed; true *target* top subtraction again follows by the common-period rooted cancellation. This proves (PB22.2) with Tr(T/r_target)^u instead of the Hamiltonian heat and u>=m Ld instead of t>=mL.

In particular for beta~log n choose K=K(beta)→infinity slowly with K<=beta, beta>=beta_*(K) for every sufficiently large beta (take an increasing envelope of the finite thresholds at integer K). Assign kappa_p=K on selected faces and sufficiently small positive c/(1+K) on others. Then Ld=O(beta^2), so at any time u≥eta n for fixed eta>0, taking m=floor(u/Ld) gives log heat→0. The actual Wilson temporal/spatial inverse-coupling product on selected faces is 2K→infinity (classical quadratic convention of CH21), and on all residual faces is O(1/K)→0. Thus this does go beyond CT21's bounded-product interval locally on a positive density of spatial faces, but it does **not** give a uniform homogeneous large-product interval or physical matching. The beta threshold has no claimed quantitative rate. SO(3) and other compact groups are not addressed here.

## Failure of the missing-face expansion at large homogeneous coupling (PB22.3–4)

The reference above leaves xz plaquettes based at odd x entirely made of singleton edges (the horizontal x edges there are not selected, and all z edges are unselected). At each time the four singleton coordinates are probability Haar and independent under the independent *periodic* reference paths. Consider adding one such face with coefficient kappa in continuous time, time period t>0. Its actual path likelihood ratio W normalized by its own mean under the four-edge unweighted kinetic periodic reference has the exact second moment
\[
 1+\chi^2=\mathbb E_0[(W/\mathbb E_0 W)^2]
           ={Z_{2\kappa}(t)Z_0(t)\over Z_\kappa(t)^2},\qquad
 Z_\kappa(t)=\operatorname{Tr}e^{-t H_\kappa}.
\tag{PB22.3}
\]
Here W=exp(kappa integral chi_1 over the full period); Feynman--Kac with the same reference period gives all three factors. This is an actual weighted SU(2) one-face subsystem, not a formal rank count.

The radial result also proves sharp ground asymptotics:
\[
 E_0(\kappa)=-2\kappa+3\sqrt{2\kappa}+o(\sqrt\kappa).
\]
To check this, scale theta=kappa^(-1/4) x in the shifted Dirichlet operator above and divide by sqrt(kappa). The potential tends to x^2 uniformly on each compact half-line interval; globally it is >=4 x^2/pi^2. Compactly supported approximations of the normalized odd oscillator ground give limsup of the rescaled first eigenenergy <=3 sqrt2. For liminf, normalized ground functions extended by zero to the half-line have uniformly bounded H^1 norm and second x moment from this confining lower bound and the finite limsup. Rellich compactness on each finite interval and the second-moment tail give strong L² convergence along any subsequence of bounded energies, with Dirichlet trace at zero. Lower semicontinuity of both kinetic and locally convergent nonnegative potential terms, then enlarging the interval, gives liminf >= ground energy 3 sqrt2 of -2 d²+x² on the half-line. The fixed -2 in the radial conjugation disappears in this rescaling. This is the actual full block E0 by its positive gauge-invariant ground.

We also need control of the multiplicity cost; a ground-energy approximation alone is not the trace. Let e0=E0+2kappa>=0 for H'=H+2kappa≥K_total. Its j-th eigenenergy is >=max(e0,E_j(K_total)). Therefore for t>=t0>0,
\[
 1\le M_\kappa(t)=e^{tE_0} Z_\kappa(t)
 \le \#\{j:E_j(K_total)\le 2e_0\}+\operatorname{Tr}e^{-t_0 K_total/2}
 \le C_{t_0}(1+e_0)^6+C_{t_0}.
\]
The last count is elementary: each of four link degrees is <=O(sqrt(1+e0)), with multiplicity (l+1)^2; each link sum <=C(1+e0)^(3/2). Thus log M_kappa(t)=O_{t0}(log(2+kappa)) uniformly in t>=t0. Using actual normalized heats in (PB22.3) now gives
\[
 \boxed{\lim_{\kappa\to\infty}\; {\log(1+\chi^2)\over t\sqrt\kappa}
     =(2-\sqrt2)3\sqrt2>0,\quad\text{uniform over }t\ge t_0.}
\tag{PB22.4}
\]
In particular even exact scalar normalization of this one unretained face does not keep its second-moment comparison small. For independent whole-period importance samples from this reference, sample-mean relative variance is exactly chi²/R for R draws, so bounded RMS relative accuracy requires exp(c t sqrt(kappa)) samples. This is only the stated reference/estimator; no sampling lower bound for other estimators or references is asserted. Equation PB22.4 also arises in genuine Wilson transfers in the ordered limit beta→infinity at fixed box, t and kappa, followed by kappa→infinity: CH21.2's norm/trace convergence applies to these one-face Hamiltonians with fixed bounded potential. It is **not** claimed as an approximation uniform up to homogeneous isotropy kappa=beta²/2.

There is a separate exact sup-smallness obstruction in the discrete model even without taking a Hamiltonian limit. For any proper block decomposition leaving an unretained p, with positive finite-cutoff reference kernels and ground measures of full support, all path coordinates in a block segment have full support. The residual plaquette path factor for microscopic coefficient gamma reaches the limits exp(±2 gamma Ld) (neighborhoods of constant paths realizing q_p=±1 have positive base probability). Even optimizing a positive scalar multiplier, its smallest possible uniform distance from 1 is tanh(2|gamma| Ld), by balancing the two endpoint deviations. Hence at homogeneous gamma=beta/2 the CT21.4 smallness premise fails for every Ld>=1, even when the retained blocks are interacting instead of Haar. The positive result PB22.2 only handles the missing faces as weak couplings; neither sup nor this particular local second-moment expansion supplies a homogeneous strong crossing. A nonconstant boundary-matched reference, or control of connected *normalized* residuals not requiring these costs, remains necessary.

## Controls and sources

A massless oscillator on a spatial side n with frequency 2 pi/n has even-sector heat (1-exp(-4 pi t/n))^(-1), and fails an analogue of PB22.2 at t/n fixed sufficiently small, or of its fixed-K gap conclusion. Block-local confining potentials and the small crossing premise are doing work. The constructed inhomogeneous spatial lattice (including time-continuous limit) does not supply a nontrivial isotropic spacetime continuum or its vacuum lower spectral edge.

Verified CT21/CH21/CI21 text in scratch against live research commit 30c6205d2ddfbcfb7e2cd25f9e9a49ad03c2fc90; used current remote reading-openai.md, reading-alpoge.md and magnetic21.md, rather than stale scratch copies of the former two. The separate pinned reading records cover Euclidean common-index prices; arithmetic Euclidean-error/divisibility and abelian code ranks; adelic/simultaneous norm-height compatibility and Dedekind activation after charged powers, as well as Alpöge's distinct November remark p.1,4 (theta multiplicity/common period, further averaging) and December release via unofficial mirror e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92, no independent archive-byte check or Lean replay. The concrete analogy here is a spatially interacting common-index reference with exact common-period rooted cancellation and a charged weighted-replication comparison: PB22.3 evaluates a square on one common actual periodic reference path with doubled coupling, whose exact first moment supplies both denominators. Independent full replicas multiply raw partitions and add log expenses; repeated readings in one chain are not independent samples. Neither arithmetic divisibility, adelic norm hypotheses, automorphic lifts nor a zeta result is imported. CT21's earlier literature and prior-work search are retained; the elementary local oscillator/ground transform is derived here. See continuous22.py for finite arithmetic, spectral cutoff, and cost checks; none is independent proof verification.

Next: analyze reference decompositions retaining overlapping faces through shared positive boundary labels and estimate their genuine normalized connected costs instead of assigning them independent block bridge laws. PB22.4 shows why a free missing face cannot simply be included by an uncharged weighted comparison. No continuum construction or mass-gap solution for isotropic SU(2), nor general compact-simple-group theorem.
