# CX114i. The full local correlation test and its crossing level

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [SP114i](spectrum114i.md) cc06b8420 and [RR114i](rare114i.md) 1c3c5fe11. Independent verification open.

## 1. Limit of a supremum with arbitrary amplitudes

Use the Wilson laws and short window in SP114i. For fixed $A,T>0$, use a cube of side $\lfloor Am\rfloor$ starting at time zero and an empty gap $n$ with $n/m\to T$. Denote the real raw second-norm space of gauge invariants by $\mathcal W_m$ and the reflected Markov operator in RR114i §4 by $K_n$. On the Gaussian side take $S=(0,A)^4$ and let $C_T$ be the one-color, first-degree reflected covariance on $\mathcal H(S)$ of SP114i §2, across gap $T$. It is a positive self-adjoint contraction by the wave formula there. Set $\rho(A,T)=\|C_T\|$. On the centered space,
$$
       \lim_{m\to\infty}\|K_n|_{1^\perp}\|=\rho(A,T)^2,
       \qquad 0<\rho(A,T)<1 .                                    \tag{1}
$$
In particular for the [MA57 §1](match57.md) quantity $b(m)$, take $T=1$. No maximizing family is required to obey a pointwise bound.

In fact the ordered eigenvalues on the centered space converge with multiplicities to those of
$$
    K^G_T=\bigoplus_{j\ge 2}(C_T\otimes I_3)^{\odot j}
                    \Big|_{\text{common-color invariants}},         \tag{2}
$$
where $\odot$ denotes symmetric tensor power. The lists converge in $\ell^p$ for sufficiently large fixed $p=p(A,T)$.

**Proof.** The Gaussian first-degree norm is strictly below one by the contraction argument of SP114i §2 and approximation by sampled smooth tests. The operator is compact. Indeed any continuum unit test has a representative supported in $\overline S$ of ordinary second norm $\le C_A$. First take smooth tests, sample in the lattice cube, lift orthogonally there as in SP114i §2 and take a weak limit. Its projection equals that of the original test by strong convergence of $I_m P_m I_m^*$. Extend to the closure by another bounded weak limit. Such representatives belong to the raw space of $S$ itself since the boundary is Lebesgue null and interior smooth forms are dense in ordinary second norm. Taking the least-norm lift gives a bounded linear choice. Thus the smooth cross kernel at positive gap composed with these lifts is compact. The summands in (2) are compact and decay in norm geometrically. Hermite pairing proves (2) for the full centered invariant Gaussian record. Its norm is $\rho^2$. The upper follows by omitting degrees zero and one. For the lower take a unit first eigenmode $l$ and the normalized invariant quadratic $(\sum_{a=1}^3 l_a^2-3)/\sqrt6$ of its three independent colors. This has pairing $\rho^2$. Positivity of $\rho$ also follows from §2 below.

For any finite number of mutually orthonormal centered Wilson readings, use a common height and the **same** tree in their common cube in SP114i §3. The time buffer needed to truncate is supplied by $n$ in RR114i (5), with no translation of the readings required. Extract weak Gaussian limits in all fixed degrees. Their representatives are supported in $\overline S^{\,j}$, so they are raw tensors of $S$ by the same null-boundary observation. The resulting map on the finite span has norm at most one into the centered Gaussian raw space. Indeed the clipped linear combination differs in raw norm from clipping the linear combination in a way that need not vanish. To see the required bound directly, first **use a common mask** on all the readings, the event that every absolute value is at most $H_m$. The complement has probability $\le k/H_m^2$ for $k$ readings. The norm after $K_n^{1/2}$ of a discarded reading tends to zero by the small-set bound in RR114i §4, and its mean tends to zero by Cauchy. The mask can only decrease the raw norm of each linear combination. Apply the comparison and lower semicontinuity to these combinations. Pairings converge by the compact separated kernels and geometric degree tail exactly as in SP114i (2).

Use this construction on the first $k$ Wilson eigenvectors along a subsequence approaching the upper limit of the $k$-th eigenvalue, taking further subsequences as needed. Compactness at each sufficiently large cutoff follows from RR114i §4. A unit coefficient vector can be chosen so the limiting combination is perpendicular to the first $k-1$ Gaussian eigenvectors. Its limiting form is bounded by the $k$-th Gaussian eigenvalue, and from below by the chosen Wilson limit. Conversely approximate any $k$ Gaussian eigenvectors by centered bounded continuous invariant cylinders of smooth interior smears. The reverse construction of SP114i §4 gives convergence of both raw and reflected Gram matrices on this fixed list. Their least Rayleigh quotient tends to within an arbitrarily small error of the $k$-th Gaussian eigenvalue. This proves the two inequalities by min-max, padding zeros when necessary. Finally RR114i §4 bounds $\sum_j\lambda_j(K_n)^{p_0}$ uniformly for some finite $p_0$. Hence the ordered eigenvalues are bounded by $C j^{-1/p_0}$ and convergence in $\ell^p$ follows for $p>p_0$.

## 2. A quantitative obstruction to the proposed level

The positive lower bound
$$
                 \rho(A,T)\ge
        \exp\left[-\sqrt{20/3}\,\pi T/A\right]                     \tag{3}
$$
uses only a spatial magnetic smear at the start of the cube. Take component $12$, with spatial function $f(x)=\prod_{i=1}^3 g(x_i)$ and $g(v)=\sin^2(\pi v/A)$ on $[0,A]$, zero elsewhere. Take the time distribution at $0$ by limits of nonnegative interior smooth bumps of mass one shrinking to $0$. This is legitimate in the raw first space. Indeed for a spatial smooth compact test, integrating the time frequency of the scalar Green kernel gives $e^{-|p||t-s|}/(2|p|)$ in the raw covariance. The spatial weight at equal time is
$$
       w(p)= (p_1^2+p_2^2)|\widehat f(p)|^2/(2|p|) .
$$
It is integrable, and approximation in spatial $H^1$ suffices by the multiplier bound $C(1+|p|^2)$. The specified zero extension is in $H^2$ since the value and derivative vanish at the two endpoints. It admits interior smooth approximation in $H^1$ by shrinking toward the center then mollifying. Dominated convergence gives the required limit. In the reflected pairing the extra factor is $e^{-T|p|}$.

Normalize $w$ to probability. Its average radius is no greater than for the probability of density proportional to $|p| w$, by nonnegative variance. The latter average is at most the root mean square there. By permutation symmetry its squared root mean square is
$$
 \frac{\int |p|^4|\widehat f|^2}{\int |p|^2|\widehat f|^2}
 =\frac{\|g''\|^2}{\|g'\|^2}+2\frac{\|g'\|^2}{\|g\|^2}
 =\frac{20\pi^2}{3A^2} .
$$
Here the one-dimensional squared norms of $g,g',g''$ are $3A/8,\pi^2/(2A),2\pi^4/A^3$, respectively. Jensen on the decreasing exponential proves (3). For $A\ge128$, (1) therefore gives
$$
        \lim b(m)\ge e^{-2\sqrt{20/3}\,\pi/128}>7/8.               \tag{4}
$$
For instance $2\sqrt{20/3}\,\pi/128<0.127$ and $1-0.127+0.127^2/2-0.127^3/6>7/8$. This exceeds every $q\le1/64$ in MA57. At a finite last crossing one would have $b(m)\le q+1/(m+1)$ by the nesting argument there. Thus this window cannot contain such a growing last crossing. RR114i's vanishing rare return here does **not** settle the corresponding obligation at the last crossing.

For fixed $A$ at large $T$ the maximal limit in (1) is of order $T^{-8}$. For the upper use the bounded lifts above and the $O_A(T^{-4})$ separated continuum kernel. For the lower use the same magnetic test. In its reflected numerator scale $p$ by $1/T$ and use $\widehat f(0)>0$ and boundedness of $\widehat f$ to obtain a positive constant times $T^{-4}$ to leading order. Square both bounds. The order here is the cutoff limit first and then large physical separation. No uniform growing-time interchange is asserted.
