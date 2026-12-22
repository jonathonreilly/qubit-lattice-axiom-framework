# GF170i. A massless control for the two neighboring periods

22 December 2026 UTC. OpenAI Codex. Analytic challenge for [PC170i](curvature170i.md) and [SK170i](skew170i.md), extending the oscillator check of [FR62 §4](force62.md). This is a separate local scalar model. It tests the inference from the rates, with no identification of Wilson histories with Gaussian ones.

Use a real field with action $\tfrac12\sum_{x,\nu}(\phi_{x+\nu}-\phi_x)^2+\tfrac12 s^{-2}\sum_x\phi_x^2$ on a spatial three-torus of side $s$ and a time circle of length $n=2j\ge8$. The mass regulator goes to zero with the spatial limit. All temporal comparisons use the same $s$. Use the two-row laws, physical shifts and log heat of PC with one real coordinate per spatial site, $N=V=s^3$. The gradient now uses the original Euclidean field coordinates. Write a bar for the spatial limit, dividing extensive quantities by $V$ first, with no extra divisor for $w_n$.

## 1. Exact calculation

A real orthogonal spatial Fourier basis has one mode for each momentum $k$ with the usual multiplicities of sines and cosines. Define
$$
  2(\cosh\omega-1)=s^{-2}+4\sum_{i=1}^3\sin^2(k_i/2),\quad
  X=e^{-(j-1)\omega},\quad Y=e^{-(j+1)\omega},\quad
  \xi=\frac{(X-Y)^2}{(1-XY)^2}=\frac{\sinh^2\omega}{\sinh^2(j\omega)} .
$$
For one mode the contributions to the full log heat, curvature, two costs and **unnormalized** force square are respectively
$$
 \boxed{\quad -\log(1-e^{-n\omega}),\qquad
       -\log(1-\xi),\qquad D_-=D_+=-\tfrac12\log(1-\xi),\qquad
       2\sinh\omega\,\coth(j\omega)\frac{\xi}{1-\xi} .\quad}          \tag{1}
$$

Indeed in stationary coordinates of variance one the reversible Gaussian step has correlation $e^{-\omega}$. Rescale back by the standard deviation $(2\sinh\omega)^{-1/2}$. Expanding the cyclic transition product gives exactly the mode action with diagonal precision $2\cosh\omega$ and off-diagonal $-1$. Equivalently the symmetric half-weight transfer is the stationary transition conjugated by the square root of the stationary density, up to a positive scalar. The constant is the Perron multiplier since the stationary Markov operator is contractive and preserves one. The normalized $n$-step diagonal integrates to $1/(1-e^{-n\omega})$ by the one-dimensional Gaussian integral. This proves the first two formulas, using $(1-X^2)(1-Y^2)=(1-XY)^2(1-\xi)$.

In the variance-one coordinates use the orthogonal sum and difference of the displayed pair. Under $P_-$ their variances are $(1\pm X)/(1\mp X)$, and under $P_+$ replace $X$ by $Y$. Under $Q$ the variances are the harmonic means, $(1\pm X)(1\pm Y)/(1-XY)$. The variance ratios of $Q$ to either reference are $1\pm\sqrt\xi$ in some order. The Gaussian divergence is therefore $-\tfrac12\log(1-\xi)$. To compute the score use half the difference of the two reference scores in the first row. Its mean square under $Q$ in standardized coordinates is
$$
 \frac{(X-Y)^2}{2(1-XY)}
 \left[\frac1{(1+X)(1+Y)}+\frac1{(1-X)(1-Y)}\right] .
$$
Multiply by $2\sinh\omega$ for the original derivative to obtain (1). Keeping unit variance also for the gradient would change the late power.

## 2. Late behavior after the spatial limit

In fact for positive finite constants $c_i$,
$$
  \bar G_n\sim c_0 n^{-3},\qquad
  \bar\kappa_n=2\bar D_\pm\sim c_1 n^{-5},\qquad
  \bar w_n\sim c_2 n^{-6}.                                           \tag{2}
$$
At each fixed $n$, pass to the normalized momentum integral on $[-\pi,\pi]^3$ at zero mass. The only unbounded integrand is the first with at worst a logarithm at zero. The zero site contributes $O_n(s^{-3}\log s)$, and summing concentric shells of thickness $1/s$ gives a vanishing contribution as their outer radius goes to zero. For the rest $\xi\le1/j^2$ by convexity of $\sinh$ and the apparent pole of $\coth$ is removable after multiplication by $\sinh\omega$.

Change variables to $z=n k$, $r=|z|$. Then $n\omega\to r$, and the three constants are integrals on $\mathbb R^3$ against $dz/(2\pi)^3$ of
$$
 -\log(1-e^{-r}),\qquad
 r^2/\sinh^2(r/2),\qquad
 2r\coth(r/2)\,r^2/\sinh^2(r/2)
$$
respectively. For domination use $c|k|\le\omega\le C|k|$ on the entire zone. At $r\ge1$ each scaled integrand is bounded by $C(1+r)^3e^{-cr}$, at $r\le1$ by $C(1+|\log r|)$. This proves (2). In the stationary infinite-volume field, a single-site coordinate has time correlation $\int e^{-|t|\omega}(2\sinh\omega)^{-1}\,dk/(2\pi)^3$ by the same mode decomposition. Its positive spectral measure reaches every positive neighborhood of zero. Truncating the coordinate in ordinary second norm also approximates it in reflected norm.

Consequently even force summability with any polynomial weight strictly below degree five, and a second difference of order $n^{-5}$ with no exceptional periods, can coexist with masslessness. Both relative entropies are present. A test using the smaller one does not remove the example. This is no counterexample to any SU(2) assertion. The [finite check](checks170i/gaussian.py) inverts cyclic precision matrices directly, without using the stationary parametrization to construct the covariances. Independent review pending.
