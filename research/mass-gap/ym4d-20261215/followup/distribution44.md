# DF44. A localized curvature distribution and its reflection

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, shellcritic44. Working implication of [SW44](shellcritic44.md), [SHL44](shell44.md) and [EH44 §2](exterior44.md) with their Wilson inputs. Same family, no independent or formal verification.

Use the scales, actual common-root trees and exterior $\mathcal E_D$ of SW44. Fix real $\chi\in C^\infty_c((0,1)^4)$ in a lifted cell of side $r$, translating its corner to zero. Regard the unit cube as a torus solely to specify a norm. In all six positive face orientations and three colors form
$$
 \mathcal F_r=r^{-2}\sum_x\chi(x/r)F^T(x)\delta_{x/r},
 \qquad \mathcal F=\chi\,\mathcal G ,
$$
where $\mathcal G$ is the centered Gaussian two-form on **Euclidean space** with covariance $p\wedge\iota_p/|p|^2$ in each independent color and Fourier measure $d^4p/(2\pi)^4$. Equivalently apply the exact-form projection to real white noise, then restrict by the bump. For every $s>2$ in $H=H^{-s}(\mathbb T^4;\mathbb R^{18})$,
$$
 \limsup\ \mathbb E\, W_{1,H}\big(\mathcal L(\mathcal F_r\mid\mathcal E_D),
                              \mathcal L(\mathcal F)\big)
                      \le C_{\chi,s}D^{-2}.                            \tag{1}
$$
Use the dual Lipschitz distance in SW44. First take the cutoff limit at sufficiently large fixed dyadic $D$, then increase $D$ for unconditional convergence. The same result holds for a fixed list of cells in a fixed multiple of $r$ with converging rescaled positions, in the finite product space, using the same noise. Tree frames include paths to one common root. Gauge-invariant tests of separate cells can discard prefixes when they are invariant under the corresponding rotations.

## Countable tails

Use a real orthonormal trigonometric basis and weights $q_a=(1+4\pi^2|a|^2)^{-s/2}$ on its frequencies. The $H$ norm is the Euclidean norm of all coefficients multiplied by $q_a$. The delta masses belong to $H$ and each Gaussian coefficient before weighting has variance bounded by $C_\chi$ by the projection norm, so the Gaussian series converges in mean square in $H$. Write $B_j$ for frequencies $2^j\le 1+|a|<2^{j+1}$, including components.

For independent random signs $\varepsilon_a$ let $L_j=\sum_{a\in B_j}\varepsilon_a e_a$ with $e_a$ these unweighted basis functions, carrying their component indices. Then
$$
   \mathbb E_\varepsilon\|L_j\|_\infty\le C2^{2j}\sqrt{j+1}.             \tag{2}
$$
Indeed the deterministic gradient is $O(2^{5j})$ from the count $O(2^{4j})$. A mesh of spacing $2^{-3j}$ loses $O(2^{2j})$. At each grid point each component has moment generating function bounded by $\exp(Ct^2 2^{4j})$ by $\cosh u\le e^{u^2/2}$. Optimize the exponential bound on the maximum of both signs over $O(2^{12j})$ points and the fixed components. For any real $z_a$, the random sum $S=\sum\varepsilon_a z_a$ has fourth moment at most $3(\sum z_a^2)^2$, so interpolation gives $\|z\|_2\le\sqrt3\,\mathbb E_\varepsilon|S|$.

Write $Z_a=\langle\mathcal F_r,e_a\rangle$. Bound $q_a$ on $B_j$ by $C_s 2^{-sj}$. Apply this last random sign inequality to the unweighted list at each configuration and the SHL44 first moment to $\chi L_j$ with its actual sup norm by homogeneity. This is legitimate for **all** frequencies, even above the lattice resolution, because the first moment only uses amplitude. Thus
$$
 \mathbb E\|(q_a Z_a)_{B_j}\|_2\le C_{\chi,s} 2^{(2-s)j}\sqrt{j+1}.
$$
The sum from $j\ge J$ tends to zero uniformly at large cutoffs. The expected conditional first norm of the omitted tail has this same bound by the tower property. The Gaussian tail admits the bound even without the square root loss.

## Uniform shell cost

For each $a$ write $w_a$ for the lattice weight defining $Z_a$ and $R_a=\langle b_a-w_a,F^T\rangle$ for the SHL44 §4 shell residual. Use **one** scalar cutoff and enlarged tree, so the construction is linear in $w$. For every fixed shell, (2) and the same signed sum argument using SW44 (3) give
$$
 \limsup\ \mathbb E\|(q_a R_a)_{B_j}\|_2
       \le C_{\chi,s}D^{-2} 2^{(2-s)j}\sqrt{j+1}.
$$
Only finitely many signs enter each fixed shell. The constant before summation uses the unit amplitude class and is independent of $j$.

For a fixed list of cells make the common-tree change for each finite truncation before taking the cutoff limit, using the original single-cell laws for the tails. Sum the residual bounds over those cells. Project onto $j<J$ with the weighted coordinates. In the finite SW44 proof choose a smooth approximation of an anchored unit Lipschitz function with uniform value error $\epsilon>0$. The **vector** of Stein coefficients has Euclidean norm at most one, since it integrates $e^{-t}$ times an averaged gradient of norm at most one. The shell term is therefore bounded by the expected Euclidean norm of the weighted residual list. Its limsup is at most $C_{\chi,s}D^{-2}$ uniformly in $J$ by the summable bound just proved. The compact-score errors may depend on $J,\epsilon,D$ and vanish with those fixed. The finite Gaussian comparison passes to the stated continuum covariance by rescaling lattice Fourier variables. Smooth compact profiles give arbitrary inverse powers of the rescaled frequency by summation by parts and the bounded symbols converge away from zero. Translation phases converge by hypothesis. In finite dimension convergence of covariance gives first-norm convergence by coupling the positive square roots against one standard Gaussian, also for singular limits.

Send $\epsilon$ to zero after the cutoff limsup. For the full distance add the two first-moment tails to the projected distance by the Lipschitz bound, then send $J$ to infinity. These projections also justify measurability. For each pair of laws of finite first moment the projected dual distances increase to the full distance by the tail bound, and the finite-dimensional suprema are countable as in SW44. This proves (1). No growing-dimensional bound on the derivative errors was used.

## Site reflection, including time faces

Take time as the first axis and a cell starting at time zero with its tree rooted on the cut. For a reflected partner use the same coordinate argument $x/r$ as for the unreflected mark, reflecting the **links**. The Gaussian partner uses the pullback under $\theta(t,\mathbf x)=(-t,\mathbf x)$, with a minus sign on time faces. Here is the base correction for any fixed finite set of coefficients.

Spatial faces stay positive at $\theta x$. For a time face $0i$, split its original weights into the sixteen residue classes of $x$ modulo two. On each class change to a translated larger positive dyadic tree whose corner has that parity, with a short incoming path from the old root. The support and its one-step enlargement fit inside. The first-norm cost is $o(1)$ by [WB43 §5](bccheck43.md) in the chart regimes and the direct rectangle estimate of EH44 §2 in the elementary regime. Make this comparison **before reflection**, which preserves its cost. On that class the path to $x+e_0$ is the path to $x$ followed by the one positive link. By SHL44 §3 reflection therefore gives exactly minus the positive face based at $\theta x-e_0$ read in the reflected tree, including the inverse conjugating link. Change the sixteen resulting positive readings to one common tree at $o(1)$ cost using the signed-axis version. The translated classes reassemble to the full shifted array. For a fixed smooth coefficient moving this one-step shift to the weight costs $O(1/r)$ in first norm by the amplitude bound. No high-frequency derivative bound is needed for the tails of the actual reflected field, whose marginal is unchanged by reflection. Thus the joint assertion including the reflected field follows by the same truncation argument, taking the exterior beyond the union.

In particular bounded continuous functionals on the positive field and their reflected partners have the corresponding limiting expectations. For a function and its complex-conjugate reflection the product expectation is nonnegative by site-plane conditional independence at each cutoff with the original paths in their own closed halves. Time reflection passes first to the stationary law at fixed cutoff. This concerns the local tree readings. Raw colored components depend on a root gauge, and a total physical continuum algebra or spectral gap does not follow.

**Analytic controls only.** Summing absolute moments one coefficient at a time in the $H$ norm would need $s>4$. At $s=2$ even the squared norm of one nonzero delta mass diverges by four-dimensional shell counting. Omitting the shifted base at a time face fails the conjugation identity, while reflecting a spatial face introduces no sign. No computation verifies the underlying Wilson estimates.
