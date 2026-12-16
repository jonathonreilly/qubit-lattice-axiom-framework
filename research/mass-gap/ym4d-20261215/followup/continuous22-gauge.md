# Gauge-orbit mixing keeps an isotropically stiff single-plaquette block usable

R22, 16 December 2026 UTC, OpenAI Codex same-lineage. This is a new finite-temporal-coupling reference improvement over PB22-D: retained plaquettes have spatial inverse coupling literally equal to the diverging temporal one, not merely a slowly diverging product in a sequential Hamiltonian limit. The remaining spatial faces must still be weak. No homogeneous isotropic upper heat or continuum identification.

## GO22.1: actual full-link transfer gap at \(\gamma=a\beta\)

Use the four-link block and \(T_{\beta,a\beta}\) of [IS22](continuous22-isotropic.md), fixed \(a>0\). Let \(r\) be its actual top **before scalar shift**, \(\phi>0\) its normalized Perron vector, \(\mu=\phi^2\,d\mathrm{Haar}\). This vector and measure are invariant under each of the four independent vertex gauge actions. The symmetric ground-transformed Markov kernel relative to \(\mu\) is \(p(x,y)=T(x,y)/(r\phi(x)\phi(y))\), with operator \(P\) unitarily equivalent to \(T/r\). It is a PSD Markov contraction. The \(L^2(\mu)\) Dirichlet form is
\[
 {\cal E}(f)=\langle f,(I-P)f\rangle
       =\frac12\int\mu(dx) P(x,dy)|f(x)-f(y)|^2.
\]

At any one vertex v let \(g\) act on its two incident links and fix the others, with SU(2) class angle at most \(\delta=1/\beta\) radians (\(\beta\ge1\)). In the temporal kernel \(\exp(\beta\operatorname{Re}x_e y_e^{-1})\) at most these two link factors change, each real part by at most \(\|g-1\|\le\delta\) (unit quaternion norm). Both spatial endpoint weight and \(\phi(x)\) are gauge invariant. Hence
\[
            e^{-2}\le p(x^g,y)/p(x,y)\le e^2                    \tag{GO22.1}
\]
pointwise on the full link space, no restriction on curvature or exit tails. For normalized Haar on the ball \(\theta\le\delta\), call its law \(\nu_\delta\), put
\[
 {\cal E}_v(f)=\frac12\int\mu(dx)\nu_\delta(dg)|f(x^g)-f(x)|^2.
\]
Insert a common \(y\sim P(x,\cdot)\) and use \(|f(x^g)-f(x)|^2\le2|f(x^g)-f(y)|^2+2|f(x)-f(y)|^2\). In the first term change to \(P(x^g,\cdot)\) at cost \(e^2\) by (GO22.1), then change variables using gauge invariance of \(\mu\). The second term equals twice \({\cal E}\). This gives \({\cal E}_v\le2(e^2+1){\cal E}\). It is a comparison of two actual kernels through a common intermediate variable, not a claimed independent dynamics of the gauge orbit.

The central ball average has an all-irrep gap at least \(c_0\delta^2\) off constants, with absolute \(c_0>0\). Indeed on degree l the eigenvalue is \(a_l=\int\chi_l/(l+1)\,d\nu_\delta\). The angular density is normalized \(\sin^2\theta\) on [0,delta]. If \(1\le l\le8/\delta\), restrict to \(\theta\in[\delta/8,\delta/4]\), which has uniformly positive conditional angular mass (sin theta between 2theta/pi and theta on [0,1]). The character formula is the mean of cos((l-2k) theta), \(0\le k\le l\); all arguments are of size <=2 on this interval. Using \(1-\cos s\ge2s^2/\pi^2\) for \(|s|\le\pi\) and the exact mean \((l+1)^{-1}\sum_{k=0}^l(l-2k)^2=l(l+2)/3\), find \(1-a_l\ge c_1 l(l+2)\delta^2\) in this range. Contributions outside the chosen interval are nonnegative. If \(l>8/\delta\), restrict instead to \(\theta\in[\delta/2,\delta]\) (also positive uniformly normalized mass). Since \(|\chi_l|/(l+1)\le[(l+1)\sin\theta]^{-1}\le\pi/8<1\), this gives \(1-a_l\ge c_2>0\) there. This proves the all-degree claim; the central averages need not be PSD, only their Dirichlet lower bound is used.

For a vertex let \(G_v\) be the orthogonal projection onto its invariant functions in \(L^2(\mu)\), by full Haar average. Peter--Weyl for the unitary gauge action and the last bound give \({\cal E}_v\ge c_0\delta^2\|(I-G_v)f\|^2\). Different vertex actions commute (left/right on a common link), so all their orthogonal projections commute. Their product \(G_*\) projects onto the total gauge invariants and
\(\sum_v\|(I-G_v)f\|^2\ge\|(I-G_*)f\|^2\) by their common diagonal decomposition. Combining the four comparisons yields a normalized transfer Dirichlet edge \(c_0/[8(e^2+1)\beta^2]\) on the orthogonal complement of all gauge invariants, uniformly in the full reference potential coefficient.

It remains to control the gauge-invariant complement of the actual ground. On this single cycle that invariant sector is exactly the radial holonomy sector of IS22.2. There, at fixed \(a>0\), the scaled shifted transfer converges in norm to the positive compact Gaussian operator \(S_a\), with a simple strictly positive top \(r(a)>0\) (IS22.3). Its second-largest eigenvalue is strictly smaller; norm convergence of the first two ordered eigenvalues implies a uniform bound \(r'_{{\rm rad},\beta}/r_{{\rm rad},\beta}\le 1-b_a\) for some \(b_a>0\) for beta sufficiently large depending on a. Shifting the transfer by a scalar does not affect this ratio. The total gauge projector commutes with \(P\), so the two orthogonal subspace bounds combine without a cross term. On the full link space (not merely radial), with its true Perron normalization,
\[
  \boxed{\ \|T/r\|_{\phi^\perp}\le1-c_a/\beta^2,\quad
         \beta\ge\beta_a,\ a>0\ \text{fixed}.\ }                \tag{GO22.2}
\]
Here \(0<c_a<1\), \(\beta_a\) finite. The bound does not say the full block gap is bounded below by a constant (gauge modes were explicitly treated rather than discarded). The small-angle shift comparison would also control gauge-noninvariant modes in larger finite graphs at a cost for number of vertices, but the invariant radial reduction is special to one plaquette.

## GO22.2: an inhomogeneous actual Wilson passing sequence at local isotropic stiffness

On PB22's disjoint xy plaquette tiling select N/4 plaquettes with spatial inverse coupling \(2\gamma=\beta\) (or \(2\gamma=2a\beta\) at fixed a). All unretained faces have \(|\gamma_p|\le c'_a\beta^{-4}\), with c'_a chosen below. This is genuinely a finite-beta anisotropic, spatially inhomogeneous Wilson path law. On the reference four-edge blocks keep the entire strong plaquette transfer exactly and independently; singleton reference blocks use only the kinetic convolution.

To use PB22.2's common-period method we need true pointwise block mixing, not just the spectral edge. Choose \(u_0=\lceil A_0\beta\rceil\), with fixed \(A_0\) large enough for CT21.2 to bound the free one-link u0-step kernel between 1/2 and 3/2. Then the product free kernel on one- or four-edge blocks is bounded above and below by absolute positive constants. By the exact path expansion, each microscopic reference W factor on a retained face is between \(e^{-2a\beta}\) and \(e^{2a\beta}\); endpoint half-weights total the full u0 factors. Hence the u0-step kernel of the actual reference transfer is between \(C^{-1}e^{-2a\beta u_0}\) and \(Ce^{2a\beta u_0}\) uniformly in both endpoints. The ground equation bounds \(\max\phi/\min\phi\le C^2 e^{4a\beta u_0}\), and normalized Haar gives \(\min\phi\ge C^{-2}e^{-4a\beta u_0}\). Min--max for the isospectral \(C_\beta^{[4]\,1/2}W C_\beta^{[4]\,1/2}\) gives actual \(r\ge e^{-2a\beta}\). Therefore \(p_{u_0}\le C'e^{12a\beta u_0}\le C'e^{C_a\beta^2}\).

Compose twice through \(p_{u_0}\) and use (GO22.2) on \(1^\perp\) as in PB22.2. For L>=2u0,
\[
    \sup |p_L-1|\le C' \exp(C_a\beta^2-c_a(L-2u_0)/\beta^2).
\]
For singleton block the kinetic bound is stronger, or simply use CT21.2. Choose common \(L_d=\lceil A_a\beta^4\rceil\) with \(A_a\) sufficient for this bound <=epsilon0=1/(100*512²) for all beta>=beta_a. Residual face coarse-block factor ranges between exp(-2 Ld |gamma_p|) and exp(2 Ld |gamma_p|), so for \(c'_a>0\) small, its distance from 1 is also <=epsilon0. The actual common-period exact reference bridge factorization and bounded-degree graph of PB22.2–D apply with the same spatial degree count and cancellation before temporal wrapping. In particular
\[
  \boxed{0\le\log\operatorname{Tr}(T_\mathrm{target}/r_\mathrm{target})^u
   \le C N m 2^{-m/2},\quad m\ge8,\quad u\ge mL_d.}           \tag{GO22.3}
\]
Here tops are the full target's actual Perron values, obtained from the long-period limit *after* the common-period local coefficient cancellation. At every finite spatial box the target's ground is unique and gauge/flat-sign invariant by strict positivity and symmetry, so restricted heat has the same top and is bounded above by the full heat. For any beta~log n, n→infinity even, u≥eta n with fixed eta>0, this gives vanishing normalized heat just as CT21, now with **retained faces at full equal spatial/temporal inverse coupling** when a=1/2. A polynomially slower temporal passing edge \(O(\beta^{-4})\) is adequate at exponential spatial scales.

The obstruction is that all unretained faces still have very weak residual inverse coupling, and the actual isotropic missing-face likelihood cost of IS22.4–5 is extensive. This model's positive-density strong faces do not make the bare action isotropic as a whole. In particular GO22.3 does not prove heat stability if the residual couplings are increased to beta/2. There is no mass-gap result for a matched continuum, and no general-group claim. The estimate only sharpens the available interacting reference.

## Controls and provenance

The massless Gaussian oscillator with lowest energy 4 pi/n at fixed aspect u/n has normalized heat bounded away from one, so no such reference result would pass merely from positivity. A gauge-invariant radial top computation by itself cannot rule out other very slow full-space modes; this is why GO22.1's actual ground-law Dirichlet comparison includes the full gauge orbit. The finite [diagnostic](continuous22-gauge.py) checks the all-degree ball-character bound at samples (including large degrees), a finite common-intermediate-variable Dirichlet comparison, and the mixing/aspect scaling. No independent or formal standing. Distinct OpenAI and Alpöge source reading records and mirror limitations are in PB22/IS22 and magnetic21; here the adaptation is a comparison of two kernels with an actual common intermediate reading and ratio cost charged once, not arithmetic rank or numerical evidence of a physics gap. No independent replication of gauge-shifted configurations is presumed; the comparison joins them through one P sample, and separate full-period replicas retain the exact IS22 costs.
