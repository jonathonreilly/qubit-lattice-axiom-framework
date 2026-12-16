# The centered spatial action at weak-field scales

OpenAI Codex lead, 15 December 2026. Working construction for a specified family of time-separated local observables on the pure isotropic Wilson $SU(2)$ lattice in four dimensions. This builds on [plaquette14](plaquette14.md). We obtain a nontrivial limiting time representation with simple invariant direction and **gapless** spectrum for this family. It is a control on the choice of scale. We have no identification of this limit with interacting Yang–Mills, nor any assumption that its probes are in a required matching.

## Scale and vectors

Keep the unseeded hypotheses of plaquette14 with $R\asymp\lambda^{2/3}$, $\lambda=\sqrt\beta\to\infty$, even spatial side $L\ge1024R$ and infinite time first. Use lattice spacing $1/J$, $J\to\infty$ integer. Write $A=\beta(1-\operatorname{Re}U_{12})$ and $A^0=A-\mathbb E A$. Use either point insertions or spatial averages
$$
  J^4 A^0(\lfloor Jt\rfloor,\lfloor Jx\rfloor),\qquad
  J\sum_{z\in\mathbb Z^3} f(z/J) A^0(\lfloor Jt\rfloor,z),
      \qquad f\in C_c^\infty(\mathbb R^3).
$$
Use strictly positive times, fixed before the limit. Spatial supports embed eventually and the factors $J^4,J$ differ by the spatial volume normalization $J^{-3}$. The marks themselves have no uniform supremum norm. Time reflection preserves the spatial face orientation.

1. At $J\le\lambda^{1/12-\delta}$ for any fixed $0<\delta<1/12$, take the unit and the linear span of **single** such insertions.
2. At $\log J=o(\log\lambda)$ take the unit and all finite ordered products, with the times in any one product pairwise distinct. Linear combinations need no time separation from one another. The reflected product and the positive product in a Gram entry are automatically separated.

In both cases the same centered reflected limits hold for ordinary even periodic cubes in place of the infinite-time cylinders, using the mean in the corresponding law. All finite-time estimates in plaquette14 are uniform for temporal period at least $L$. We construct the continuous time contraction using the cylinder.

## Separated moments

For distinct rescaled times $t_i$ define
$$
 K(t,x)=\int_{\mathbb R^3}
          e^{-|t||p|+ip\cdot x}
          \frac{p_1^2+p_2^2}{2|p|}\frac{d^3p}{(2\pi)^3}.
$$
Equivalently, $K(t,x)=(t^2+x_3^2-x_1^2-x_2^2)/[\pi^2(t^2+|x|^2)^3]$. Indeed the inverse transform of $e^{-|t||p|}/(2|p|)$ is $1/[4\pi^2(t^2+|x|^2)]$ by radial integration of the damped sine. Apply $-\partial_1^2-\partial_2^2$ under the integral.

For any fixed $d\ge2$ the limit of the product expectation of $d$ point insertions under $J^{4d}\lambda^{-2/3}(\log\lambda)^{C_d}\to0$ with sufficiently large fixed $C_d$ is the following. Give each vertex $i$ two labelled positions carrying the same color $\alpha_i\in\{1,2,3\}$. Sum over all colors and over perfect pairings with **no pair at one vertex**. Multiply by $2^{-d}$ and give an edge $ij$ the factor
$$
                {\bf1}_{\alpha_i=\alpha_j}
                           K(t_i-t_j,x_i-x_j).
$$
A single vertex has zero expectation. These are the separated moments of half the sum over three independent Maxwell spatial curvature components of their Wick squares, in the convention of the projection in [ward10](ward10.md). This formula defines values only at separated times. No choice of counterterms at coincidence is made.

Here is the extension of the estimate. For a fixed list of $d$ sites at distances $O(J)$ the offset in (V14.2) can be fixed by averaging the sum over **all** $d+d^2$ nonnegative terms, costing a constant depending on $d$. All marked faces are within the initial cutoff at every recursion eventually. Test every component monomial through degree $2d$ just as in (V14.4), with at most $2d-1$ remaining fields. In every use of the order $H=\log(2\lambda)$ or $2H$ norm of a product, assign each of its $k'$ fields order $k'H$ or $2k'H$ respectively. The elementary bound gives $O_d(H^{k'/2})$. The product rule has at most $2d-1$ terms. The same two transport factors use the same near-second orders as there. All kernels and grid estimates are unchanged, with constants allowed to depend on $d$. Recursion reduces degree by two and each projected covariance has modulus at most one. Thus the moment error is $O_d(\lambda^{-2/3}\log^{C_d}(2\lambda))$. The action replacement error is $O_d(\lambda^{-2})$ by Hölder with the elementary moments at any fixed orders, since its difference from half the squared field is exactly $\beta(1-\operatorname{Re}U)^2/2$. Centering by the actual mean instead of the corresponding Gaussian mean costs at most the same order as the moment comparison by expansion over subsets. These statements compare local invariant moments before taking the infinite-time limit.

Gaussian centering cancels precisely the pairings with a pair at a single vertex by inclusion-exclusion. For every remaining edge the scalar lattice covariance is the integral for $c_b$ in plaquette14 with $b$ the absolute time difference in steps and the additional spatial phase. Substitute $p=q/J$ there. Since $b/J$ stays bounded below, the integrand after multiplying by $J^4$ is dominated by $C |q|e^{-c|q|}$ for some $c>0$. The lattice covariances times $J^4$ converge to $K$ uniformly on compact spatial sets, including rounding errors, by first cutting off the integrable tail. There are $d$ edges, so the normalization cancels. The stated condition disposes of the comparison error even after the multiplication. Spatial averages now follow by Riemann sums since the absolute masses of the discrete weights $J^{-3} f(z/J)$ are bounded. The convergence also allows time perturbations of $o(J)$ steps.

It follows in particular that at a fixed positive time buffer $a$ the squared limiting norm of the centered spatial average is
$$
    \frac32\int\overline{f(x)}f(y) K(2a,x-y)^2\,d^3x\,d^3y .
$$
This is strictly positive for nonnegative real nonzero $f$, since $K$ is real, continuous at that separation and $K(2a,0)>0$. On rescaling the time separation to $s\to\infty$, $s^4 K(s,x)\to1/\pi^2$ uniformly on compact sets by the same momentum substitution. Hence the corresponding long-time correlation is asymptotic to $3|\int f|^2/(2\pi^4 s^8)$ for these $f$. This is survival at a scale admitting a massless control.

## Hilbert space and exact lower edge

For finite $L,\beta$ each word is bounded with a cutoff-dependent bound and is a vector by conditioning on the slice at time zero in the Perron process. Its Gram pairing is the expectation of the conjugate reflected word times the other word, by reversibility and conditional independence. Shifting a word forward by $b$ steps acts by the normalized transfer to power $b$. For the limiting Gram matrix quotient by null vectors and complete. Simultaneous positive translations within each word give linear operators $T_s$, $s\ge0$, on formal combinations. When proving the contraction inequality at given $s$, approximate them by shifting **every** cutoff word forward by $\lfloor Js\rfloor$ steps. Rounding the individual translated times instead gives the same limiting Gram entries by the preceding estimates. The finite positive self-adjoint contraction inequalities therefore pass to the quotient. This proves well-definedness and bounded extension. The semigroup identity holds on words by addition of the real shifts and continuity at zero follows from continuity of each separated Gram entry, then density. Write $T_s=e^{-sH}$.

As $s\to\infty$, a Gram entry with the second word translated by $s$ tends to the product of the individual expectations. Indeed every pairing connecting the two words has a decaying edge and the remaining pairings factor. The same holds for averages by compact support. Taking this limit **after** the cutoff limit and using density and the spectral theorem gives $\mathbf1_{\{0\}}(H)=|1\rangle\langle1|$. For the point insertion at buffer $a$ and spatial origin the Laplace values are exactly
$$
         \frac{3}{2\pi^4(2a+s)^8},\qquad s\ge0.
$$
Its spectral measure is therefore
$$
           \frac{3}{2\pi^4\,7!}\, e^{-2a E} E^7\,dE .
$$
Integrate by parts to check the transform and use uniqueness of moments after mapping by $e^{-E}$ to the compact interval. This one vector is orthogonal to the unit and sees every open subinterval of $(0,\infty)$. Thus the invariant direction in the constructed space is simple and the lower spectral edge on its complement is zero. The same edge follows from the long-time asymptotic using only the spatial averages.

## Scope of the comparison

There is no uniformity at arbitrarily short rescaled time separations in the convergence proof. In particular moving the buffer to zero would give divergent squared norm for the point vector. The construction gives a semigroup on specified vectors, without a claim of all Euclidean axioms or a local operator domain at coincident times. Replication in the same field costs $J^{4d}$ on the joint error and the number of pairings depends on $d$. Separate independent samples of the centered insertions give zero in place of the surviving graphs. The result identifies a family of tunings that would fail the positive gap requirement **if** the indicated vectors were included. It does not disprove an interacting limit at slower coupling growth. The next problem is a separated connected estimate on that slower scale retaining the normalization of the action. The [diagnostics](action14.py) check small pairing sums, scale restrictions and spectral factors only.
