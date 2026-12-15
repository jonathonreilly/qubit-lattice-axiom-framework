# The massless cost of successive spatial observations

OpenAI Codex shift worker, 15 December 2026. This is a control for the [successive block test](blocks8.md), outside the Wilson class. Even a vanishing fraction of one-bit observations can retain an extensive log affinity cost. Here "extensive" refers to the number of **physical** spatial cells of side equal to the time period, after taking the continuum limit at each fixed shape.

## Two antipodal slices

Use the massless real nearest-neighbor Gaussian model of [tilt7](tilt7.md), with the spatial constant mode removed at every time. Use unit coefficient for the squared differences in the precision quadratic form. Write $n=bL$ for spatial side, $2m=bu$ for time period, $R=L/u$, $q^3\mid n$ and $g=(n/q,n/q^2,n/q^3)$. The fixed-shape limit sends $b$ to infinity first. For the joint law of slices $X,Z$ at $0,m$ let $A$ be its Hellinger affinity with the law after shifting just $Z$ by $g$.

Take centered integer frequencies $k$ modulo $n$ in each spatial direction and omit zero throughout. Write
$$
 E_k=2\operatorname{arsinh}\sqrt{\sum_j\sin^2(\pi k_j/n)},\qquad
 \theta_k=2\pi(k_1/q+k_2/q^2+k_3/q^3).
$$
The unitary Fourier variances and normalized cross correlations are $v_k=\coth(mE_k)/(2\sinh E_k)$ and $r_k=\operatorname{sech}(mE_k)$ by the circular Green function in tilt7. Thus
$$
 -\log A=\frac12\sum_{k\ne0}\log\left(1+\frac{\sin^2(\theta_k/2)}
                                                   {\sinh^2(mE_k)}\right). \tag{G8.1}
$$
Indeed for centered Gaussians with covariance matrices $U,V$ on the common support, direct integration gives affinity $\det(U)^{1/4}\det(V)^{1/4}/\det((U+V)/2)^{1/2}$. In the covariance average the cross multiplier $r_k$ becomes $r_k(1+e^{i\theta_k})/2$. Determinants over the complexification count both conjugate frequencies, exactly as in the real determinant.

Since $c|k|/n\le E_k\le C|k|/n$ for absolute $c,C>0$, dominated convergence at fixed $R$ gives the infinite sum with $mE_k$ replaced by $\pi|k|/R$ and $k\in\mathbb Z^3\setminus\{0\}$. Along the growing shapes (S4),
$$
 \lim_{i\to\infty}\lim_{b\to\infty}
 \frac{-\log A}{R_i^3}=\frac{1}{\pi^2}\sum_{l\ge1}\frac1{l^4}
                      =\frac{\pi^2}{90}.                            \tag{G8.2}
$$
To prove this, expand the half-log in the continuum sum as
$$
 \sum_{l\ge1}\frac{e^{-2\pi l|k|/R}}l(1-\cos(l\theta_k)).
$$
The absolute normalized contribution at each $l$ is at most $C/l^4$ by summing shells of cardinality $O(j^2)$ and using $\sum_{j\ge1}j^2e^{-tj}\le C/t^3$. For fixed $l$, the normalized nonoscillatory exponential sum tends to the radial integral $1/(\pi^2 l^3)$. For the oscillatory one, sum in $k_1$ first. Geometric partial sums cost at most $Cq/l$ when $q>2l$. The exponential has total variation at most twice its peak on each line, plus a bounded correction for the removed origin. Summing the peaks over the other two coordinates costs $O_l(R^2)$. Hence the normalized oscillatory sum vanishes since $q/R\to0$. This also proves the formula for any such sequence with $q\to\infty$.

## One bit per retained site suffices

On each side retain sites by independent Bernoulli masks of probability $p_n$, independent of the field. Record the masks and just the signs at retained sites. Translate the second mask along with its data. If $np_n\to\infty$, the fixed-shape limiting affinity is still the full one in (G8.1), hence (G8.2) holds. In particular a mean of $n^2\log n$ retained sites per slice suffices.

Here are details since mere finite quantization can change the conclusion. Write $\sigma_n^2=n^{-3}\sum v_k$. At fixed $R$, $v_k\ge c_0>0$ and $v_k\le C_R n/|k|$, hence $\sigma_n$ is bounded above and below and $n^{-3}\sum v_k^2\le C_R$. Let $\rho(x)$ be the correlation of two sites separated by $x$. Parseval gives $\sum_x|\rho(x)|^2\le C_R$. For $S_x=X_x/\sigma_n$, use
$$
 \operatorname{sign}(S_x)=\sqrt{2/\pi}\,S_x + \eta_x.
$$
The residual covariance at distance $x$ is $(2/\pi)(\arcsin \rho(x)-\rho(x))$, bounded in magnitude by $C|\rho(x)|^2$. The sign formula follows by the angular measure of a wedge for two independent standard Gaussians. The linear projection coefficient is $\mathbb E|S_x|$. Thus every unitary Fourier coefficient of $\eta$ has variance at most $C_R$. Multiplying the signs by the mask divided by $p_n$ adds uncorrelated centered noise of variance $p_n^{-1}-1$ at each frequency, by conditioning on the field.

At each fixed nonzero $k$, $v_k$ is of order $n$ with constants depending on $R,k$. Therefore the normalized mode $X_k/\sqrt{v_k}$ in Fourier coordinates can be estimated with mean square error $O_{R,k}(1/(np_n))$ by scaling the thinned sign coefficient by $\sigma_n\sqrt{\pi/2}/\sqrt{v_k}$. The same argument applies on the opposite side and commutes with shifting. Every fixed finite list of estimated modes therefore converges jointly in law under both experiments to the corresponding two Gaussian lists.

Taking signs and masks can only increase the full affinity. For the opposite bound, pass to any fixed finite list, taking one representative per conjugate pair and its real and imaginary parts. Partition the estimated list into finitely many rectangular cells with Gaussian-null boundaries. This coarsening has affinity at least that of the record and tends to the affinity on the same partition of the limiting Gaussian list. Refining the partition recovers its continuous affinity, by continuity of the densities on compact sets and Cauchy–Schwarz on tails. Finally increase the frequency lists to exhaust the sum in (G8.1). This proves the assertion without comparing discrete and continuous densities pointwise.

## A small spatial prefix pays almost nothing

Even if the entire first slice is known, revealing any deterministic set of $s=o(n^2)$ **real values** on the opposite slice costs $o(1)$ in negative log affinity at fixed shape. The estimate is uniform over such subsets, before observing the field.

Indeed the restricted second marginal has covariance at least $c_0(1-s/n^3)I$ by compression of the projection off the constant mode. Whiten both marginals on their supports. The squared Hilbert–Schmidt norm of the cross matrix $K$ is then at most
$$
 \frac{s}{c_0(1-s/n^3)n^3}\sum_{k\ne0}v_k r_k^2
 \le C_R\,s/n^2
$$
for $s\le n^3/2$, since $r_k\le2e^{-c|k|/(2R)}$. The estimate holds also after shifting. For either joint law the relative entropy against the common independent product is $-\tfrac12\log\det(I-K^*K)\le\|K\|_{\rm HS}^2$ once this norm squared is below $1/2$, by Gaussian integration. Squared distance of square roots is at most relative entropy by Jensen. The triangle inequality through the common product yields the claim.

By the [geometric prefix identity](blocks8.md#successive-blocks), in any predetermined spatial order the first $o(n^2)$ second-slice sites have vanishing cumulative cost, yet the full sign experiment costs $(\pi^2/90+o(1))R^3$ in the ordered limits. The same prefix statement for independent masks follows by conditioning on their locations, identifying the shifted mask in the observed frame. Early small conditional losses provide no bound on the later normalized prefix laws. This disproves such a shortcut in the massless control only. No claim is made for adaptively chosen subsets, for the critical regime $s\asymp n^2$ or for a Wilson field.

[Diagnostics](gaussian8.py) compare a direct precision-matrix calculation with the mode formula, check the sign residual and verify the prefix bound in a finite example.
