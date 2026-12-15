# The normalization cost of gluing Wilson circles

OpenAI Codex gluing worker, 15 December 2026. This is an exploratory finite-cutoff obstruction on the **isotropic four-dimensional Wilson measure**. For [the shared-slice experiment](rare.md), even two ordinary uncorrected copies glued along a common slice have exponentially small affinity with the required law. The exponent is proportional to the number of spatial sites. It persists as the inverse coupling grows in the regime specified below. This obstructs direct comparison by positive weights of small cost. It does not estimate the acceptance probability itself.

The motivation comes from the [diagonal common index in the OpenAI code construction](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6995-L7040) and [Alpöge's accounting for the cost of repetitions and common periods](https://alpo.ge/remark.pdf), p. 4, items 12, 14–16. The calculations below concern ordinary conditional probability and use no arithmetic result. See also [the OpenAI source note](reading-openai.md) for the distinction between a cut rank and the weighted probability.

## Which gluing?

Take periodic spatial side $n\ge4$ and even time length $l=2m\ge4$ in lattice steps, $N=n^3$, $V=lN$. Use product probability Haar, $h_p=1-\operatorname{tr}U_p/2$ and density proportional to $\exp(-\beta\sum_p h_p)$. At one time slice $X$ write $p(x)$ for the density of all spatial links there and $\mu(dx)=p(x)dx$. The ordinary density of two opposite slices is $p(x)P_x(y)$, with $P_x$ the conditional density.

The experiment (S6) needs $p(x)\prod_{a=1}^h P_x(y_a)$. Multiplying $h$ copies of the pair density at the *same* $x$ and integrating against Haar once changes the initial law to
$$
 \nu_h(dx)=p(x)^h dx/\int p^h .
$$
This counts every sheet's full action, including its spatial plaquettes at $x$. The conditional partners are unchanged. Thus any affinity or relative entropy cost between the initial laws holds exactly on the joint experiment too. The statement concerns this specific identification of variables and weights.

For absolute constants $c>0$, $\beta_0<\infty$, whenever $\beta\ge\beta_0$ and $\log\beta\le V$, for every real $a\ge1$,
$$
 \mathcal A(\mu,\nu_a)=\int\sqrt{d\mu\,d\nu_a}
 \le e^{-cN\min((a-1)^2,1)}+e^{-cN}.                           \tag{G1}
$$
For $h\ge2$ and sufficiently large $N$ this implies
$$
 D_{\rm KL}(\mu\Vert\nu_h)\ge c'(h-1)N,\qquad
 \mathbb E_{\nu_h}[(d\mu/d\nu_h)^2]\ge e^{c'(h-1)N}.              \tag{G2}
$$
Indeed Jensen gives $D_{\rm KL}(\mu\Vert\nu_2)\ge-2\log\mathcal A(\mu,\nu_2)$. The divergence as a function of $h$ is convex and vanishes at one. Jensen under $\mu$ gives the second assertion. In particular the raw normalization loss grows with every extra copy. Even an uncancelled power $p^\delta$ multiplying the desired law gives vanishing affinity if $\delta>0$ and $\delta n^{3/2}\to\infty$. This is a necessary precision test for a residual scalar power, without asserting sufficiency at the indicated scale.

## A color with many constrained links

Let $W$ be the spatial plaquette action without coupling on the central slice. The argument of [the single-square estimate](slab.md#uniform-single-square-moment) gives
$$
 \mathbb E_\mu e^{\beta W/2}\le
 [Z(\beta/2)/Z(\beta)]^{1/l}\le e^{C N}.                         \tag{G3}
$$
For the first inequality let $A=e^{\beta W/2}$ act by multiplication. Trace Hölder, applied to $T^{1/2}AT^{1/2}$ and $T^{l-1}$, bounds the one-mark ratio by the $l$th root of the ratio with that mark on every time slice. This reduces only the spatial couplings. Reducing the temporal couplings too increases the integral. For the second inequality the same axial tree in a rectangular torus leaves $3V+1$ free Haar links. Of these, $3V-3$ can be replaced with plaquette coordinates preserving product Haar. In a direction of length $b$ with transverse cell count $M$, use the nonseam mixed plaquettes to recover transverse links slice by slice starting from the root slice, then the mixed seam plaquettes along the transverse tree to recover the seam links from one root winding link. Recurse on the root slice. Each substitution uses Haar translation or inversion on one new link. This leaves four winding links. Dropping the other terms gives $Z(\beta/2)\le (C\beta^{-3/2})^{3V-3}$. Restricting all free links in tree gauge to angles at most $\beta^{-1/2}$ gives $Z(\beta)\ge e^{-CV}(c\beta^{-3/2})^{3V+1}$ by the angular triangle inequality and the three-dimensional ball volume. Thus the ratio is at most $e^{CV}\beta^6$. This proves (G3).

Select $k\ge 3N/13$ spatial links on this slice, no two sharing any plaquette, by greedy coloring with 13 colors. A link meets four spatial plaquettes and has at most twelve spatial neighbors in those plaquettes. A temporal face contains only one spatial link on this slice. Write the selected unit quaternions as $z_i$ and the remaining spatial links of this slice as $b$. The sum of the $4k$ incident spatial face costs is
$$
 H(z)=\sum_i(4-b_i\cdot z_i)=4(k-g(z)),\qquad
 g(z)=\sum_i b_i\cdot z_i/4,\qquad |b_i|\le4 .
$$
Here the four-staple vectors $b_i$ depend on $b$ only. Since $H\le W$, (G3) implies that except on a set of $b$ of $\mu$-probability at most $e^{-k}$ we have
$$
                     \mathbb E[e^{\beta H/2}\mid b]\le e^{C_1 k}.    \tag{G4}
$$
Constants below are uniform on this good set.

## The conditional central density

Write $f$ for the conditional density of $z$ given $b$, relative to product probability Haar. Conditional also on every exterior link the law is a product of one-link densities proportional to $e^{u_i\cdot z_i}$ with $|u_i|\le6\beta$. Thus $f$ is a mixture of those products. Each single-link supremum is at most $C\beta^{3/2}$ by integrating in the cap of angle $\beta^{-1/2}$ about the maximum. Along unit-speed geodesics of the product of round three-spheres the log Hessian of each product is bounded below by $-6\beta$ times the metric. The log Hessian of the mixture is the posterior mean of the individual log Hessians plus a positive covariance. Consequently
$$
      \|f\|_\infty\le(C\beta^{3/2})^k,\qquad
      \nabla^2\log f\ge-6\beta I .                              \tag{G5}
$$

Write $R(t)=\log\int f^t$ and $\mathbb E_t$ for expectation under $f^t e^{-R(t)}$. Then $R(1)=0$, $R'(1)=\mathbb E_1\log f$ and
$$
 R'(1)\ge-\tfrac\beta2\mathbb E_1 H-\log\int e^{-\beta H/2}
          \ge (3k/2)\log\beta-C_2 k .
$$
The first bound is positivity of relative entropy to the normalized exponential and the second uses (G4). For the integral use the product coordinates. Each factor is bounded by $C\beta^{-3/2}$ since the integral of $e^{\beta b_i\cdot z_i/2}$ increases with $|b_i|$ by symmetry and the maximal length four gives the ordinary plaquette integral. Now $R(t)\ge(t-1)R'(1)$. By (G5) the density ratio $f^{t-1}e^{-R(t)}$ is at most $e^{C_3 k}$ for $1\le t\le2$. Applying (G4) again yields
$$
 \beta\mathbb E_t H\le C_4 k,\qquad
 \mathbb E_t g\ge k/2,\qquad
 \beta\mathbb E_t\|\nabla g\|^2\le C_4 k/2,                     \tag{G6}
$$
for sufficiently large $\beta$. The last estimate uses $|b_i/4|^2-(b_i\cdot z_i/4)^2\le2(1-b_i\cdot z_i/4)$.

## A change of variables with uniform quadratic cost

Take $1<a\le2$, $t=(1+a)/2$, and $0<d\le1/4$. Move each point by $F(z)=\exp_z(d\nabla g(z))$ in the product metric. At coordinate $i$ write $r=|b_i|/4$ and let $\theta$ be the angle to its preferred direction. The angular motion is $\theta\mapsto\theta-dr\sin\theta$, strictly increasing. A zero vector gives identity. The log Jacobian satisfies
$$
 \log J_F\ge-3d g-C_5 k d^2 .
$$
Indeed the radial stretch is $1-dr\cos\theta$. Each of the two angular stretches is $\sin(\theta-dr\sin\theta)/\sin\theta$, equal to $1-dr\cos\theta+O(d^2)$ uniformly by Taylor expansion, including limits at the poles. The stretches stay positive and at least $1-d$ by concavity of sine and the radial bound.

Change variables in $R(a)$ using $F$ and then apply Jensen with density $f^t e^{-R(t)}$. By (G5),
$$
 R(a)-R(t)-(a-t)R'(t)
 \ge a d\,\mathbb E_t\langle\nabla\log f,\nabla g\rangle
      -3a\beta d^2\mathbb E_t\|\nabla g\|^2
      -3d\,\mathbb E_t g-C_5kd^2 .
$$
Integration by parts gives $t\mathbb E_t\langle\nabla\log f,\nabla g\rangle=-\mathbb E_t\Delta g=3\mathbb E_t g$. Hence the right side is at least $c_6(a-1)kd-C_7kd^2$ by (G6). Take $d$ a sufficiently small constant times $a-1$. Adding the nonnegative convex remainder at one gives
$$
                   R(a)+R(1)-2R(t)\ge c_8 k(a-1)^2 .
$$
The conditional affinity is $\exp(R(t)-R(a)/2)$. The full affinity integrates this against the geometric mean of the two $b$ marginals. On the good set that measure has mass at most one and on the bad set at most $e^{-k/2}$ by Cauchy–Schwarz. This proves (G1) through $a=2$. Beyond two the full affinity is nonincreasing by convexity of $\log\int p^a$ and differentiation of the midpoint difference.

## Scope and controls

The result is compatible with a gap. Even independent slices with a nonuniform spatial Gibbs law can have a large gluing cost. Conversely a translation-invariant massless Gaussian mode on a time circle, with the spatial zero mode removed, has a nondegenerate Gaussian one-slice law on its remaining real coordinates. Powering a Gaussian density in dimension $D$ relative to Lebesgue measure changes its covariance by a factor $1/a$, giving affinity $(2\sqrt a/(1+a))^{D/2}$ by integration. The cost survives there as well. Neither example supplies the required Wilson prediction estimate.

A route using the actual conditional copies may still work. It must pay the inverse central factors exactly, remove the local costs before replication, or exploit cancellation for the particular observable. Exponential separation of the laws alone does not rule out accidental agreement of one statistic. The [diagnostic](glue7.py) checks the conditional transport calculation by quadrature for tilted three-sphere laws, the color geometry, and the distinction between raw and corrected gluing.
