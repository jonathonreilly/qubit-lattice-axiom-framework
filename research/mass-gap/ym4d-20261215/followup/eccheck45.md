# ER45. Many large projected directions at the same late times

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, eccheck45. Same-family adversarial reading of [EC45](elcheck45.md) and [EL45](external45.md), on the [round input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/4af35afce372449fa52060b378418772b84f62a6). Working argument only. See EC45 and the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round45.md) for prior work. No physical identification or independent verification.

## 1. A bound after arbitrary deletions

Use the stationary isotropic Wilson SU(2) pair, probability Haar, half trace, even spatial side $n\ge4$, $N=3n^3$ links, $\beta\ge2$, $S=X+Y$, $Z_t=tS+B_t$ as in EL45 §1. In the posterior at $Z_t$, project the centered coordinates of $S$ in second norm onto the span of the centered sums of the two half traces at each spatial plaquette. Let $J_t$ be the covariance matrix of these projections. Equivalently it is the matrix of linear least squares with an intercept, using all these readings. The readings are invariant under separate vertex gauges and separate flat signs. Thus
$$
 0\preceq J_t\preceq K_t\preceq C_t
$$
for the simultaneous flat-neutral orbit of EC45, and likewise for the ordinary simultaneous orbit. Here $C_t$ is the raw posterior covariance of $S$. Order eigenvalues decreasingly.

There are absolute constants $C,C_0$ such that, with $p=e^{-C_0\beta}$, for every integer $0\le k<4N$,
$$
 \Pr\left\{\int_{\beta/2}^\beta \lambda_{k+1}(J_t)\,dt<\beta/16\right\}
 \le \frac{C}{\beta N p^2}\left(1+\frac{k}{\beta}\right).          \tag{1}
$$
By the min-max principle this holds with the integrand replaced by the norm after orthogonally compressing $J_t$ or $K_t$ to any subspace of codimension at most $k$. The deletion may change measurably with the time and observations. The good event for the eigenvalue works for all such choices.

## 2. The cost of finding many blocks

Use the $M_0\ge cN$ disjoint thirteen-link blocks of EC45 §§1–2. Its lower bound on each central four-coordinate block applies to $J_t$ itself. Indeed the posterior kernel $e^{(\beta-t)x\cdot y}$ is positive semidefinite, giving $\mathbb E_t|S_e|^2\ge2$. With $|\mathbb E_t S_e|\le1/2$ this leaves trace at least $7/4$. The four return paths prescribed in EC45 reconstruct an orthogonal transform of $S_e$ with posterior squared error at most $4\cdot36\cdot10^{-4}$. Least squares on the full span can only improve the error. In particular each positive cutoff $B_i$ gives trace at least $3/2$ on its central link. Here $B_i$ denotes the smooth cutoff of EC45, distinct from the Brownian motion in $Z_t$.

At each fixed $t\in[\beta/2,\beta]$, condition on the true signal $S$ only for the Gaussian integration. Write $E_i$ for integration in observation block $i$ with mean $tS_i$ and covariance $tI$. Use $a_i=E_i B_i\ge p$ as in EC45. The Gaussian ball lower bound holds for every exterior observation. Conversely $\mathbb E B_i\le C e^{-c\beta}$, since even one path observation must be at distance at most $1$ from a vector of length $2D\beta$, its true mean has length at most $2\beta$, and we may take $D\ge 3$.

Use the unnormalized differences $f_i=a_i-B_i$. Then $E_i f_i=0$ and, for $i\ne j$,
$$
 \langle f_i,f_j\rangle=\langle (1-E_j)f_i,(1-E_i)f_j\rangle,
 \qquad
 \|\nabla_j f_i\|_2\le\|\nabla_j B_i\|_2.
$$
The Gaussian block projections commute. The second inequality follows by differentiating with the signal fixed and using orthogonal contraction. The posterior mean inside $B_i$ is still computed from $Z_t$ alone, so its derivative in block $j$ is the corresponding block of $C_t$. Bound twice each cross term by the two squared norms, use Gaussian Poincaré with factor $t$, and sum over disjoint rows and columns. Averaging back over the signal, with $\mathbb E f_i^2\le\mathbb E B_i^2\le\mathbb E B_i$, gives
$$
 \mathbb E\left(\sum_i f_i\right)^2
 \le C\left(N e^{-c\beta}+t\,\mathbb E\|C_t\|_{\rm F}^2\right).   \tag{2}
$$

On this late interval the posterior mean martingale of EL45 §1 has a smaller available second moment. Write $b_t=\mathbb E_t S$. Orthogonality of prediction errors and the estimator $2Z_{\beta/2}/\beta$ give
$$
 \int_{\beta/2}^{\beta}\mathbb E\|C_t\|_{\rm F}^2\,dt
 =\mathbb E|S-b_{\beta/2}|^2-\mathbb E|S-b_\beta|^2
 \le \mathbb E|S-2Z_{\beta/2}/\beta|^2=8N/\beta .                 \tag{3}
$$
If fewer than $M_0p/2$ cutoffs are positive then $\sum_i f_i\ge M_0p/2$. By (2)–(3) the expected duration of these times is at most $C/(Np^2)$.

## 3. Paying for concentration into a few eigenvalues

At all other times let $r\ge M_0p/2$ be the number of positive cutoffs and $P$ the coordinate projection on their central links. Its rank is $4r$, and $\operatorname{Tr}(P J_t)\ge3r/2$. If $\lambda_{k+1}(J_t)<1/4$, the contribution of the tail to that trace is at most $r$. Therefore
$$
 r/2\le\sum_{a=1}^k \lambda_a(J_t)\le\sqrt{k}\,\|C_t\|_{\rm F}.
$$
For $k=0$ this is impossible. For positive $k$, (3) bounds the expected duration of such times by $Ck/(\beta Np^2)$. Adding the previous duration estimate and applying Markov at $\beta/4$ proves (1).

For example, fix even $n$ just above $\exp(m^2)$ **before** taking the stationary [MC35 §4](matching35.md) crossing with dyadic $m$ and $0<q<q_*$. On the inputs of [RH41](rh41.md) and [DC44 §5](driftcheck44.md), $\beta_m\gtrsim m$ and $\beta_m=o(m^2)$. For every fixed $0<\epsilon<1$ one may discard $\lfloor N^{1-\epsilon}\rfloor$ adaptive directions and the logarithmic budget still fails with probability tending to one. This says nothing about polynomial volumes. A single large eigenvalue can give large traces on every selected block, so counting those blocks alone would not justify the deletion claim. The [finite controls](eccheck45.py) include that example and a shared parity event.

The remaining issue is the relative drift of a prescribed matched observable and its transfer iterates. Neither its overlap with the large directions nor the persistence of one direction through the interval follows from (1). No claim about the physical lower edge, the zero space or completeness of matching.
