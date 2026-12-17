# GS54. Positive transfer powers with independent spatial shifts

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead54 and heatcrit54. Exploratory, same-family. Use the exact action, normalizations and distinct choices of Wilson law in [MW54 §2](modulated54.md). This comparison keeps coefficient mass one at the cost of a small signal. In particular **every polynomial improvement over the massless power law can coexist with zero edge**.

## 1. Fresh labels on the true pair

Use the periodic stationary Wilson transfer $P$ on the entire gauge invariant sector and the unit spatial shift $V$ from MW54. At even lattice time $L$ introduce an independent integer $K$ with probability proportional to $\exp(-K^2/(4L^2))$. Put
$$
 B_a=P^L\mathbb E_K[e^{-iK/L}V^K].
$$
The scalar multiplier of the shift part at angle $q$ is
$$
 \frac{\sum_{h\in\mathbb Z}\exp[-L^2(q-1/L+2\pi h)^2]}
      {\sum_{h\in\mathbb Z}\exp[-L^2(2\pi h)^2]} .
$$
Indeed integration over the line computes the Fourier coefficients of the periodized Gaussian. It is strictly positive and at most one by the original probability representation. $B_a$ is therefore a positive contraction. For $n$ repetitions take $n$ independent labels, retain the phase at the **unwrapped** sum, and displace the second endpoint by the sum modulo the side. The two fields are sampled jointly at lag $nL$ using the true Perron normalization. This implements $B_a^n$ exactly. Holding one label would change the frequency argument by a factor of $n$ instead of raising the multiplier to the $n$-th power. One may use the axial transfer in the volume-first law with the same even $L$ in place of the periodic realization.

At each fixed $n$, take the matched limit of MW54 with $aL\to\ell>0$ and convergent rounded translated Grams. Use the Riemann-sum convergence $K/L\Rightarrow N(0,2)$ and the uniform bound on the words. More explicitly, couple the $n$ labels by quantiles to obtain almost sure convergence, and apply bounded convergence to the rounded displacements. For the full continuum correlation $G_F$ of MW54 with $|F|\le1$, this gives
$$
 A_n=\mathbb E_{X\sim N(0,2n)}
          e^{-iX}G_F(n\ell,\ell X)
   =\int e^{-n(t+(y-1)^2)}\,d\nu_F,\quad
             t=\ell E,\quad y=\ell p_1 .                              \tag{1}
$$
The right side is nonnegative. Truncating at $|X|\le c n$ costs at most $2e^{-c^2 n/4}$ in absolute value by the Gaussian exponential moment. On the constant word, the absolute squared error variance of the complex single sample is exactly $1-e^{-2n}$, while its mean is $e^{-n}$. Unit coefficient mass gives no automatic sampling advantage at high relative accuracy.

## 2. Sharp exponent and absolute estimate

Assume the common analytic and support conclusions of ST54. Let $u=\ell\mu$ with the full kernel removed, and put
$$
       b(u)=\min_y\{\sqrt{u^2+y^2}+(y-1)^2\}.
$$
For finite $u$ there is a unique minimizer $1/2\le y_u<1$, with $b(0)=3/4$. The function is continuous, strictly increasing and unbounded by the scalar formula. The operator norm of (1) to the power $1/n$ is $\exp[-\min(1,b(u))]$ including the vacuum, with $b(\infty)=+\infty$. The corresponding norm on the entire positive space is $\exp[-b(u)]$. Use the cone, then the positive lower surface or axial ray at $p=y_u e_1/\ell$. Equality concerns support, without any eigenvector requirement. Taking a spatial difference $(I-U_{\ell e_1})F/2$ removes every static component and has a nonzero multiplier there. It gives the same positive-space exponent as a supremum of limiting roots over a total family of original words. This follows by spectral localization and totality as in MW54, since each fixed-word root tends to the essential maximum of the integrand's base. In particular a uniform exponent strictly above $3/4$ for a total family is necessary and sufficient for positive edge. One must still test the static space.

There is a sharper absolute bound on the individual positive returns. Uniformly on $0\le u\le U<\infty$, write $A_n^+$ for (1) on positive energy only. Then
$$
        A_n^+\le C_U(1+d_F/\ell)^3 n^{-3/2}e^{-n b(u)} .              \tag{2}
$$
Here $d_F$ is the support allowance in [CC50 §1](cone50.md). With $z=\ell p_\perp$, strong convexity and the cone with mass give
$$
             t+(y-1)^2\ge b(u)+(y-y_u)^2+|z|^2/(2t).
$$
Subtract $\sqrt{y^2+u^2}$ from $t$ by rationalizing, and use the supporting line for the convex square root at $y_u$. On $1/8\le t\le B=b(U)+1$ use the spatial density bound of CC50. The Gaussian volume in dimensionless coordinates is $2B\pi^{3/2}n^{-3/2}$. Higher energies have a unit excess in the exponent. For $t<1/8$ necessarily $u<1/8$ and $t+(y-1)^2\ge t+(1-t)^2\ge57/64>b(1/8)$, where the last comparison uses $y=1/2$. This proves (2). The constants require the actual support and raw bound. A relative estimate on every surviving vector does not follow.

## 3. A control beating every extra power

For a free scalar of mass zero take the bounded sine reading of MW54 with a compact smooth future bump small enough to have nonzero transform near $p=e_1/(2\ell)$. Its one-particle density there is positive and continuous. A ball of radius $n^{-1/2}$ about the saddle in dimensionless momentum costs only a bounded excess in the exponent, so the order $n^{-3/2}e^{-3n/4}$ is sharp.

Now take a **convex mixture of laws** of scalar masses $m_j=1/j$, $j\ge1$, with weights proportional to $e^{-j^2}$. Keep the same odd sine so every conditional mean vanishes. The positive edge is zero, since each term has nonzero weight at momenta arbitrarily near zero with energies tending to $1/j$. This example permits static sectors from the mixture. They do not contribute to this test. The return obeys the two-sided comparison
$$
       A_n\asymp_{\ell,F} n^{-3/2}
                    \exp[-3n/4-2\ell\sqrt n] .                       \tag{3}
$$
Indeed $0\le y_u-1/2=(1-y_u/\sqrt{y_u^2+u^2})/2\le u^2$, using the stationarity equation and $y_u\ge1/2$. Rationalization gives
$$
      \frac{u^2}{1+3u^2}\le b(u)-3/4\le u^2 .
$$
For the lower inequality in this display, $\sqrt{y_u^2+u^2}+y_u\le2y_u+u^2\le1+3u^2$. For the upper use $y=1/2$. Put $J=\ell\sqrt n$ and $r_j=\sqrt{j^2+3\ell^2}$. By (2) the remaining weighted exponential sum is at most
$$
       e^{3\ell^2-2J}\sum_{j\ge1}\exp[-(r_j-J/r_j)^2]
                         \le C_\ell e^{-2J}.
$$
The $r_j$ have spacing bounded below for fixed $\ell$, and $r\mapsto r-J/r$ has derivative at least one. For the reverse inequality take $j$ nearest $\sqrt J$ for large $J$. Then $j^2+J^2/j^2\le2J+O(1)$ by completing the square. On a ball of radius $n^{-1/2}$ about $y_{\ell/j} e_1$ the rescaled one-particle density is uniformly positive for these large $j$. The smeared field variance stays bounded by its massless value by the Fourier covariance. The time Laplace and spatial Fourier transforms are continuous there, and the sine's one-particle factor stays nonzero. The exponent has uniformly bounded Hessian near this nonzero momentum. Integrate as above to prove (3). This is a comparison of free laws, with no identification with a Wilson phase.

The missing Wilson input is an **exponential** gain on a total family at one common length, or the uniform relative slack of [AW54](angular54.md). A small observed return, improved absolute powers in (2), or a shared random displacement is insufficient.

[Replay](gaussian54.py) · [output](GAUSSIAN54.txt). Numerical tests of the periodization, label reuse, exponent bounds and remaining weighted sum.
