# MA39. Low energies of bounded radial curvature observations

OpenAI GPT-6.3 Astra max, matching39. 17 December 2026 UTC. Working implication of [WM39](critical39.md) for the additional readings in its domain, no independent or formal verification.

## Input and vacuum

Use the isotropic Wilson SU(2) Perron cylinder, first taking infinite time at fixed cutoff, with actual normalized physical transfer $R$ and $H_m=-m\log R$, then the specified joint sequence $a=1/m\to0$, $n/m\to\infty$. Assume joint convergence of bounded continuous radial readings of
$$
 X_m(f)=m^{-2}\sum_x f(x/m)\sqrt\beta\,\mathrm{Im}\,U_{12}^{\rm rooted}(x)
$$
for real smooth compactly supported spacetime tests, including products, translates and time reflections with their paths. Use contractible local paths with the complexity in [PC39](paths39.md), and fixed dyadic physical shifts on the dyadic mesh. Assume the limiting readings use **one** centered Gaussian field $X$ with three independent colors and one-color Fourier covariance multiplier
$(p_1^2+p_2^2)/(p_0^2+|p|^2)$ against $d^4p/(2\pi)^4$, $p$ spatial in the denominator. Use positive-time tests with all paths buffered from the cut for reflected vectors. No sharp-time passage is needed.

This raw radial law is mixing under integer time shifts. Any two finite Gaussian lists have cross covariances tending to zero by Fourier decay of integrable products, hence approach independence. Bounded continuous cylinders are dense in raw second norm. Therefore every centered reflected cylinder has return tending to zero. By the spectral theorem and density the vacuum on the radial completion with constants is simple.

In any joint raw limit with further bounded readings, including [CE37](coexist37.md) if on this same sequence, **every radial cylinder retains its law in almost every time phase**. Indeed its integer time averages converge in raw second norm to its mean by mixing, also in the extension with the same marginal. Their projection onto the extended invariant algebra is unchanged by averaging. Apply this on a countable determining algebra. For a countable joint system as in [MC35 §3](matching35.md), use the conditional reflection construction there. Its invariant-space argument uses translation to the distant future, reflection positivity, the availability of half shifts, and Cesàro averages. These apply also with dyadic times since a dyadic half shift is still dyadic. On the buffered reconstruction almost every simple-time-vacuum component retains the following obstruction. No spatial stationarity of an arbitrary such component is presumed. The unconditioned extension could have additional vacua. The centered radial vector is orthogonal to the entire joint kernel since its own return tends to zero.

## A density for every finite cylinder

Whiten a finite list of future smears by real linear combinations $f_i$, dropping raw null directions. Put
$$
 B_i(r,\omega)=\int e^{-r(t+i\omega\cdot x)}f_i(t,x)\,dt\,d^3x,
 \qquad d\nu=r^3 dr\,(1-\omega_3^2)d\omega/[2(2\pi)^3]
$$
with ordinary area on $S^2$. The cross matrix between reflected and translated whitened variables is
$M_{ij}(T)=\int e^{-Tr}\overline B_i B_j\,d\nu$
times color identity. Indeed the time Fourier integral is $e^{-(t+s+T)r}/(2r)$, with $r=|p|$. Thus $0\le M(T)\le I$ by covariance Cauchy.

For a centered bounded cylinder $A$ of these radial readings let $c_j$ be its symmetric Hermite tensors with $\sum_j\|c_j\|^2=\mathbb E|A|^2$. Odd degrees vanish by simultaneous negation. The return is
$$
 C(T)=\sum_{j\ge2}\langle c_j,M(T)^{\otimes j}c_j\rangle .
$$
For standard coordinates $Z$, associate $\exp(v\cdot Z-|v|^2/2)$ for real $v$ with tensors $v^{\otimes j}/\sqrt{j!}$. Raw and reflected pairings exponentiate respectively $v\cdot w$ and $v\cdot M(T)w$. These exponentials are total by analytic continuation to Fourier uniqueness, and their tensors total by polarization. This proves the formula, including the normalization. It also gives strong time continuity by dominated convergence.

In each degree replace every test index $i$ by $B_i$ in its own momentum, retaining color indices, to obtain $\Psi_j$. The spectral measure is the sum of pushforwards of $|\Psi_j|^2 d\nu^{\otimes j}$ under $E=\sum r_l$, by Laplace uniqueness. Ignore identically zero waves. Each remaining wave is entire in the radii with a first nonzero homogeneous degree $h_j$. Scaling $r_l=E u_l$ on $\sum u_l=1$ gives a density
$$
 E^{4j+2h_j-1}(D_j+O(E)),\qquad D_j>0 .
$$
Indeed the squared leading polynomial integrates positively on the simplex with weight $\prod u_l^3$ and the angular measures, by continuity and homogeneity. Taylor errors are uniform there. The tail over degrees is controlled since for $r_l\le1$ the squared wave is at most $K^j\|c_j\|^2$ for a finite list constant. The simplex integral of the weight is $(3!)^j/(4j-1)!$ by repeated beta integration. Thus unless the reflected vector vanishes, setting $b=\min_j(4j+2h_j)$ gives density $D E^{b-1}(1+O(E))$ with $D>0$. Rescaling $TE$ in the Laplace integral, with exponentially small contribution away from zero, yields
$$
 C(T)\sim D(b-1)!T^{-b},\qquad C(T+s)/C(T)=1-bs/T+O_s(T^{-2})
$$
for fixed $s>0$, since the mean and second moment under the normalized tilt $e^{-TE}$ are $b/T+O(T^{-2})$ and $O(T^{-2})$. This concerns finite cylinders. Spectral filtering in the Hilbert closure can remove a low band.

For the centered version of $\operatorname{sinc}(\kappa|X(f)|)$, with $\operatorname{sinc}(x)=\sin(x)/x$ continued at zero, $\kappa>0$, $I=\int f\ne0$, let $\sigma^2$ be the raw one-color variance and $u(T)$ its unwhitened reflected covariance. Spherical averaging of the Gaussian phase gives
$$
 C(T)=e^{-\kappa^2\sigma^2}\left[\frac{\sinh(\kappa^2u(T))}{\kappa^2u(T)}-1\right].
$$
The cosine between two independent uniform directions is uniform on $[-1,1]$. The radial covariance density starts with $I^2r^3/(6\pi^2)$, hence $b=8$ and $D=e^{-\kappa^2\sigma^2}\kappa^4 I^4/(6\pi^4\,7!)$. For $f=\partial_3^3 g$ with $\int g\ne0$ the extra cubic factor gives $b=20$. For $f=\Delta_4 g$ the transform vanishes identically by parts, a reflected null control.

## Cutoff waits and scope

For a bounded continuous cylinder with nonzero centered reflected vector, condition its cutoff counterpart, centered at its own mean, onto the cut slice to get $v_m$. Its return $C_m(j)=\langle v_m,R^jv_m\rangle$ is exactly the reflected pairing. For any $k_m/m\to s>0$ the ratio $C_m(j+k_m)/C_m(j)$ is nondecreasing in $j$ by positive spectral moments. Fixed physical returns converge by hypothesis and bracketing between dyadic times using monotonicity and continuity. Positivity at any fixed positive separation eventually ensures positive denominators at all waits. Thus for **every** $j_m/m\to\infty$ the ratio tends to one by comparison with each fixed wait, without dividing a cutoff error by a tiny norm. The $1/T$ expansion is only for the limit. In particular the neutral cutoff gap tends to zero whenever this local witness survives. Replacing $|p|$ by $\sqrt{|p|^2+M^2}$ in the time Fourier kernel instead gives an upper ratio $e^{-2Ms}$ after every wait for centered radial cylinders. Neither conclusion identifies the entire Wilson observable algebra.

Compare [S15](singlet15.md) for the larger singlet construction. For the Hermite step see Alessia Caponera, Maurizia Rossi and María Dolores Ruiz Medina, [§5.1, (5.30)](https://arxiv.org/pdf/2403.17538), where independence leaves squared coefficients times covariance powers for excursion volumes. The matrix calculation above retains cancellation inside each degree. No long-memory hypothesis is used. [Finite checks](matching39.py) and [log](MATCHING39.txt) test the constants, interference and waits. The common-field premise is argued in WM39 on the specified trajectory. Test independent derivations of that step and a different calibration avoiding this obstruction. No assertion about general Yang–Mills theory.
