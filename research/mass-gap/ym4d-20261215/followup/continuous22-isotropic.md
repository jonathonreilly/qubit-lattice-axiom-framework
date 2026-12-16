# Actual isotropic missing-plaquette replication-cost exponent

16 December 2026 UTC, R22 continuous-transfer OpenAI Codex same-lineage complement to [continuous22](continuous22.md). PB22's continuous-time likelihood cost used an ordered Hamiltonian limit and therefore did not give an estimate when the spatial Wilson inverse coupling equals the large temporal inverse coupling. This note calculates a strictly positive *per microscopic time step* normalized second-moment exponent at actual equal couplings. It concerns the four-link, one-spatial-face subsystem used for an unretained singleton plaquette of PB22's interacting reference, not the full homogeneous transfer. This is a scoped obstruction to sampling/expanding that missing face from the stated reference, not a mass-gap obstruction.

## IS22.1: radial sector contains the actual top

Fix \(\beta>0\) temporal coupling, \(\gamma=a\beta\) spatial coefficient with fixed \(a>0\), and four SU(2) links around one oriented elementary plaquette. Haar probability and the kinetic convolution \(C_\beta\) are exactly those of CT21: the one-link Fourier eigenvalue on degree \(l\ge0\) is \(c_l=I_{l+1}(\beta)/I_1(\beta)\), multiplicity \((l+1)^2\). On the four-link space use the product convolution, denoted \(C_\beta^{[4]}\), and multiplication \(W_\gamma=\exp(\gamma\chi_1(q))\), \(q=\prod_{e=1}^4 h_e\), \(\chi_1=2\cos\theta\). The transfer is \(T_{\beta,\gamma}=W_\gamma^{1/2}C_\beta^{[4]}W_\gamma^{1/2}\). All omitted Wilson constants are known scalars and cancel in likelihood-normalized trace ratios. The positive compact kernel gives a simple true Perron top, invariant under the four vertex gauges by commutation and uniqueness. Thus its positive eigenfunction depends only on the conjugacy class of \(q\), exactly as in PB22.1. On that subspace the kinetic eigenvalues are \(c_l^4\) in the orthonormal basis \(\chi_l(q)\): each separate link convolution integrates the representation matrix of its own increment to the scalar \(c_l\) times identity (centrality and character integral). Gauging along three edges and the Haar pushforward of the holonomy give the ordinary radial Haar density \(2\sin^2\theta/\pi\). Conjugating to \(L^2([0,\pi],d\theta)\), the normalized kinetic eigenbasis is \(\sqrt{2/\pi}\sin((l+1)\theta)\).

Define the *shifted* transfer \(A_{\beta,a}=e^{-2a\beta}T_{\beta,a\beta}\) on the full four-link space; this only removes a known per-step scalar. Its actual top \(r_\beta(a)>0\) equals the largest radial eigenvalue. On the radial space it is the above kinetic convolution with multiplication by \(\exp[-a\beta(1-\cos\theta)]\) on each side. We show
\[
 \boxed{r_\beta(a)\longrightarrow r(a)=
  [\,1+4a+\sqrt{(1+4a)^2-1}\,]^{-3/2}.}                     \tag{IS22.1}
\]
No convergence to the CH21 Hamiltonian is taken in this regime.

## IS22.2: all-degree Bessel estimate and scaled Gaussian kernel

The integer Bessel formula
\[
 I_j(\beta)=(2\pi)^{-1}\int_{-\pi}^{\pi} e^{\beta\cos\theta} e^{ij\theta}d\theta
\]
gives the following two estimates. First rescale \(\theta=x/\sqrt\beta\). The density proportional to \(\exp[\beta(\cos(x/\sqrt\beta)-1)]\) on \([-\pi\sqrt\beta,\pi\sqrt\beta]\), extended by zero, converges in \(L^1\) after normalization to standard Gaussian density: pointwise exponent limit \(-x^2/2\), global bound \(-2x^2/\pi^2\), then dominated convergence. Therefore \(I_j(\beta)/I_0(\beta)\) differs from \(\exp[-j^2/(2\beta)]\) by \(o(1)\) uniformly in \(j\) (character bounded by one under both densities). In particular \(I_1/I_0\to1\). Thus for \(j/\sqrt\beta\to\xi\) in any compact interval, \((I_j/I_1)^4\to e^{-2\xi^2}\) uniformly there. Absolute Gaussian characteristic convergence alone does not bound sums over unbounded j.

Second, shift the contour by \(i s\) for \(s\ge0\) in the above periodic entire integrand: the vertical edges cancel since j is integer. Taking absolute values gives
\[
 I_j(\beta)\le e^{-js} I_0(\beta\cosh s).
\]
The same real Gaussian bound and a lower estimate from the convergence just proved give \(I_0(b)\le C e^{b}/\sqrt b\) and \(I_1(\beta)\ge c e^\beta/\sqrt\beta\) for \(b,\beta\) sufficiently large (absolute constants). For \(0\le s\le1/2\), \(\cosh s-1\le s^2\), so
\[
 I_j(\beta)/I_1(\beta)\le C e^{\beta s^2-js}.
\]
If \(1\le j\le\beta\) select \(s=j/(2\beta)\); if \(j>\beta\) select \(s=1/2\). This proves the absolute, uniform all-degree tail
\[
 0\le c_{j-1}\le C
 \begin{cases}
 e^{-j^2/(4\beta)},&1\le j\le\beta,\\
 e^{-j/4},&j>\beta.
 \end{cases}                                                   \tag{IS22.2}
\]
Positivity follows from the Bessel power series. This tail is stronger than the simple geometric degree bound when \(j\asymp\sqrt\beta\).

Now scale \(x=\sqrt\beta\,\theta\) and embed the radial Hilbert spaces into \(L^2((0,\infty),dx)\) by unitary scaling and zero extension. The rescaled kinetic kernel on the interval \(0<x,y<\pi\sqrt\beta\) is
\[
 k_\beta(x,y)=\frac2{\pi\sqrt\beta}\sum_{j\ge1}c_{j-1}^4
       \sin(j x/\sqrt\beta)\sin(j y/\sqrt\beta)
\]
and zero elsewhere. For each fixed \(x,y>0\) the Gaussian convergence on compact \(j/\sqrt\beta\) and (IS22.2) give the dominated Riemann limit
\[
 k_\beta(x,y)\to \frac2\pi\int_0^\infty e^{-2\xi^2}\sin(\xi x)\sin(\xi y)d\xi
   =\frac{1}{\sqrt{8\pi}}\left(e^{-(x-y)^2/8}-e^{-(x+y)^2/8}\right).
\]
The rigorous sum tail is bounded by \(C/\sqrt\beta\sum_{j>R\sqrt\beta}^{j\le\beta}e^{-j^2/\beta}+C/\sqrt\beta\sum_{j>\beta}e^{-j}\), tending uniformly to zero with \(R\to\infty\) after \(\beta\to\infty\). Also (IS22.2) gives \(|k_\beta|\le C\) uniformly in \(x,y,\beta\) sufficiently large.

The side multipliers \(\exp[-a\beta(1-\cos(x/\sqrt\beta))]\) are bounded on their interval by \(\exp[-2a x^2/\pi^2]\), converge pointwise to \(e^{-a x^2/2}\), and can be taken zero off the interval. Hence the shifted radial transfers converge in Hilbert--Schmidt norm by dominated convergence of the squared weighted kernels. The limit on the half-line has kernel
\[
 S_a(x,y)=\frac{1}{\sqrt{8\pi}}e^{-(a/2+1/8)(x^2+y^2)}
               \left(e^{xy/4}-e^{-xy/4}\right),\quad x,y>0 .
\]
The embedded operators and limit are positive semidefinite; operator norm convergence follows. The fixed-\(a>0\) restriction is substantive for integrable domination; at \(a=0\) use the exactly known reference top 1, not the above HS assertion.

## IS22.3: top of the half-line Gaussian operator

Put \(A=a/2+1/8,\ B=1/4,\ d=\sqrt{A^2-B^2/4}>0\). Since \(S_a\) is strictly positive for \(x,y>0\), its top has a strictly positive eigenfunction. Direct integration of the odd Gaussian \(v(y)=y e^{-d y^2}\) (extend oddly to the real line) gives
\[
 \int_0^\infty S_a(x,y)v(y)dy
  =\frac{B}{2(A+d)\sqrt{8(A+d)}}\,x\,e^{-Ax^2+B^2 x^2/[4(A+d)]}
  =[8(A+d)]^{-3/2}\,v(x).
\]
Indeed complete the square in \(\int_{\mathbb R}y e^{-(A+d)y^2+Bxy}dy\). The exponent uses \(d=A-B^2/(4(A+d))\), and \(B/2=1/8\). The integrable positive v on the half-line cannot be orthogonal to the top eigenfunction, so this eigenvalue is the top. Finally \(8(A+d)=1+4a+\sqrt{(1+4a)^2-1}\). Norm convergence therefore proves (IS22.1), using the actual top of the full transfer identified by exact symmetry. A scalar touching only the radial kinetic ground rather than the shifted interacting top would miss this O(1) per-step normalization.

## IS22.4: true periodic likelihood cost, including full trace multiplicities

For integer period \(u\ge2\) use the four-link product kinetic periodic path reference \(Q_0\), normalized by \(Z_0=\operatorname{Tr}((C_\beta^{[4]})^u)\) (trace of the power). Let \(Z_\gamma=\operatorname{Tr}(T_{\beta,\gamma}^u)\). The likelihood for adding the missing spatial plaquette is \(W=\exp[\gamma\sum_{j=0}^{u-1}\chi_1(q_j)]\). The same actual reference path period is used for both its moments:
\[
 1+\chi^2(Q_\gamma\|Q_0)=
 \frac{\mathbb E_0 W^2}{(\mathbb E_0 W)^2}
 =\frac{Z_{2\gamma}Z_0}{Z_\gamma^2}.                         \tag{IS22.3}
\]
No independent time samples are presumed. The singleton missing plaquette of PB22's tiling has exactly this periodic reference marginal, the other independent blocks factoring out before normalization.

Define the full-space true Perron heat for the shifted transfer \(M_{\beta,a}(u)=\operatorname{Tr}A_{\beta,a}^u/r_\beta(a)^u\). Its ordered eigenvalues before powers are those of \(C_\beta^{[4]\,1/2}\exp[-2a\beta(1-\cos\theta)] C_\beta^{[4]\,1/2}\) (the two products of an operator and its adjoint). By Loewner order the latter is at most \(C_\beta^{[4]}\) and is positive. Consequently \(1\le M_{\beta,a}(u)\le M_{\beta,a}(2)\le r_\beta(a)^{-2}\operatorname{Tr}((C_\beta^{[4]})^2)\). From (IS22.2) the one-link trace of \(C_\beta^2\) is \(\sum_{j\ge1}j^2 c_{j-1}^2\le C\beta^{3/2}\), by splitting j<=beta (Gaussian integral) and the exponential tail. Thus the four-link trace is \(O(\beta^6)\). The same bound with r=1 controls the *unperturbed* reference heat. By (IS22.1) the r's for fixed a and 2a are bounded below by constants once beta large. This proves \(\log M_{\beta,a}(u)=O_a(\log\beta)\) uniformly in u>=2. It includes the gauge-variable multiplicities, not just the reduced radial trace.

Using \(Z_{a\beta}=e^{2a\beta u}r_\beta(a)^u M_{\beta,a}(u)\) in (IS22.3), exact scalar terms cancel. For any fixed \(a>0\) and any integer sequence \(u(\beta)\ge2\) with \(u/\log\beta\to\infty\),
\[
 \boxed{\lim_{\beta\to\infty}\frac1u\log(1+\chi^2(Q_{a\beta}\|Q_0))
 =\log r(2a)-2\log r(a)
 =\frac32[2\operatorname{arcosh}(1+4a)-\operatorname{arcosh}(1+8a)]>0.} \tag{IS22.4}
\]
The positivity follows by strict concavity on a>0 of \(\operatorname{arcosh}(1+4a)\) (differentiate, or compare \(\cosh(2x)=2\cosh^2x-1\)), zero at a=0. This includes **actual isotropic spatial inverse coupling \(2\gamma=\beta\)**, \(a=1/2\), and \(u\ge\eta n\) with \(\beta\asymp\log n\). No spatial limiting Hamiltonian approximation at \(\kappa\asymp\beta^2\) was used. The stated reference and full-period importance estimator require at least \(\chi^2/\epsilon^2\) independent complete-period draws for its sample mean relative RMS error <=epsilon. At isotropy this cost grows exponentially in u, even for one missing face. This is not a lower bound on algorithms that change the reference or exploit a different estimator, nor does it prove a spectrum statement about a homogeneous lattice with all other faces also strong.

## IS22.5: simultaneous positive-density layer cost and the exact bridge base

In the PB22 spatial torus select the xz faces based at odd x and even z for every y. There are N/4 such missing faces; they are edge-disjoint because their x and z anchors are spaced by two (distinct y layers separate them as well). Both x edges begin at odd x and so were not retained; every z edge is a singleton. In the actual independent-block reference, the singleton groups for these complete-period loops are independent. If adding all the chosen plaquettes simultaneously, their likelihood is the product of the individual W's. Hence the exact ratio for the family's normalized likelihood is
\[
 1+\chi^2_{\mathrm{family}}=(1+\chi^2_{\mathrm{one}})^{N/4}.
\]
For every fixed a>0 and joint sequence of even n>=6, beta→infinity and integer u/log(beta)→infinity,
\[
 \frac{\log(1+\chi^2_{\mathrm{family}})}{Nu}
 \longrightarrow\frac38[2\operatorname{arcosh}(1+4a)-
                           \operatorname{arcosh}(1+8a)]>0.
\tag{IS22.5}
\]
The exact counting identity holds before any box limit; no volume-uniform approximation to a full interacting ground is invoked. This says that adding even this disjoint missing family by importance samples from the original reference costs an exponentially large sample count in the actual four-volume at homogeneous a=1/2. It also suggests absorbing this particular family into the reference exactly as PB22 does for its first family, but doing so still leaves additional plaquettes crossing the now enlarged set of independent blocks.

For periods u=m Ld of the PB22 bridge construction, the conclusion also holds with its *independent endpoints/bridge-seeds base* rather than the true periodic reference on these same singleton links. In fact each singleton's normalized free kernel p_Ld lies in [1-epsilon0,1+epsilon0] by CT21.2 once Ld/beta is at least the fixed mixing threshold. For four singleton edges on one missing face the density of its true periodic law relative to its bridge base is \(\prod_{e,j} p_{L_d}/\mathbb E_\mathrm{base}\prod_{e,j}p_{L_d}\), between \(\rho^{-1}\) and \(\rho\) with \(\rho=((1+\epsilon_0)/(1-\epsilon_0))^{4m}\). Its first and second positive likelihood moments are therefore each comparable to the corresponding base moments by these same factors. In the ratio of second moment to squared first, the logs for periodic and base law differ by at most \(3\log\rho=O(m)\), or \(O(1/L_d)\) per microscopic step. Since Ld grows at least proportionally to beta, this is negligible in IS22.4. Disjoint groups remain independent across the family in both laws, so IS22.5 holds also for the independent bridge base under this condition on u=m Ld. This only addresses the full-period likelihood estimator and does not establish a lower bound on every possible local-polymer activity or other comparison method.

## Scope and checks

For a Gaussian massless mode on side n, even-sector heat is \((1-e^{-4\pi u/n})^{-1}\), demonstrating that the local single-face estimate does not control a spatially coherent low mode. Large individual plaquette stiffness in a Gaussian field can coexist with masslessness as well; no mass-gap conclusion from (IS22.4) or even single-face true normalized heat. The independent-block failure is specific to a missing face whose four edges are singleton reference blocks; PB22's regular tiling has many such faces. The separate sup obstruction in PB22 applies more widely to any omitted face with full-support paths, but no claimed per-u chi-square rate for all block decompositions. To lift this obstacle requires a different, boundary-matched reference or genuinely normalized local cancellation beyond an independent weighted sample comparison.

The finite [diagnostic](continuous22-isotropic.py) samples the Bessel ratios and the all-degree trace tail, uses quadrature of the actual finite-beta radial character kernel for its top, checks the odd Gaussian eigenvalue formula independently of the finite-beta samples, scalar strict-positivity, edge-disjoint family counting and normalization arithmetic. Tolerances concern finite sampled approximation only. See PB22's source record for separate OpenAI arithmetic/Euclidean/adelic/simultaneous/Dedekind inputs and Alpöge November versus December common-period/multiplicity arguments, including unofficial-mirror and no-Lean-replay caveats. Exact same-period scalar subtraction and per-replica weights, not arithmetic tensor rank or number-theoretic results, do the work here. The actual isotropic Wilson continuum lower edge, nontrivial matched construction and full general-group result all remain open. Same-lineage only.
