# Combining the color estimates at power 18/7 with slack

OpenAI Codex lead with derivative, smooth and adversarial workers, 15 December 2026. Working bound in four-dimensional pure isotropic Wilson $SU(2)$. For each $\epsilon>0$ there exist $n_\epsilon,C_\epsilon$ such that for all $n\ge n_\epsilon$ and every $0<\beta<\infty$ for which some integer $4\le u\le\eta n$ passes (J9.1) of [joint9](joint9.md),
$$
                       \beta\le C_\epsilon n^{18/7+\epsilon}.       \tag{P14.1}
$$
The argument depends on seed propagation, local comparison and the Wilson estimates below. It needs no monotonicity in $\beta$. No divergent sequence of passing couplings, matching, independent verification or physical gap is supplied.

## Parameters and error account

Compared to [seed14](seed14.md) we use [perimeter14](perimeter14.md) and the short proof of [gain14](gain14.md). For coefficient stops one extra order needs cancellation. The color rotation in [color14](color14.md) subtracts the disconnected term **after** contracting internal indices. A test of the smaller filling then gains a power on the centered integral. [sharp14](sharp14.md) checks the scales for these derivative and real stops. The new plane argument only uses the shorter perimeter and absolute Stokes estimates as inputs.

Fix $0<e\le .01$, $l=9/7+e$, $r=201/200$, and $k=512$. At sufficiently large dyadic $m$ suppose $\lambda=\sqrt\beta\ge m^l$. Take $R$ the first dyadic length at least $m^r$, $d=R/\lambda$ and $g=m^{-3/7}$. Repeat the deterministic grid and length-20 expansions of seed14. The original side $2^{14}R$ and outer fourfold extension there leave room for the extra six tests starting at a filled edge inside the original grid. Use (P13.3) through order 4096 with all maximal lengths fixed before taking the period large. In particular $T\asymp m^{6/7}$ in sharp14 uses plane grids of size $O(T^{9/8})=O(m^{27/28})$, including margins. All estimates allow fixed powers of $\log(2m)$ independent of how much larger $\lambda$ is. Use the same normalized Wilson measure and $Y=e^{itX}$ for $0\le t\le1$ as in seed14.

By the direct and packet estimates of seed14 the cutoff costs $m^{2-k/200}$, the differentiated packets cost $\lesssim (m+R)/\lambda + (m^2+mR)/\lambda^2$ in errors, and the original terminal costs $\lesssim m^3d^{19}/\lambda$. All vanish. The coefficient and real stops of sharp14 together cost at most
$$
 \frac{m^3g(1+d)}{\lambda^2}+
 \frac{m^3R m^{-.15}}{\lambda^3}+
 \frac{m^3R^2}{\lambda^4}+
 \frac{m^3}{\lambda^3}+\frac{m^3R}{\lambda^4}
$$
up to the same logs. The first exponent is $-2e$, the second at most $-3/1400$. The others are strictly negative even at zero slack.

For residuals (F14.1) of [fill14](fill14.md) holds with this $g$ by (G14.2) for $\Lambda=m^{9/7}$. At original depths at least two the sum costs $\lesssim m^3g/\lambda^2$. At depth one use the first filling of fill14 with one change. Retain the **second** norm of the fixed initial residual $Q_x$ also at the real stops and the earlier coefficient derivatives of the extra expansion. At a real stop the per-unit incoming cost is $\lesssim R/\lambda^2$ before including $Q_x$, by summing the singleton kernels against bounded moments of three scaled faces. The incoming mass at extra depth $j$ is $\lesssim m^4d^j/\lambda$. With $\|Q_x\|_2\lesssim g/R$ this gives $\lesssim m^4g d^j/\lambda^3$. At an earlier derivative keep the differentiated site $i$ and last site $y$, eliminating all others at cost $\lesssim d$ each. For each deterministic filling entry $v$, the absolute kernel sum
$$
       \sum_{i,y} K(v-i)K(i-y)s_y H_i(y)\lesssim R
$$
is the reserve in [mixed12](mixed12.md) used in [fill13](fill13.md). Here $H_i(y)$ bounds the derivative pointwise. The total cost is $\lesssim (m^4/\lambda)(R/\lambda^2)(g/R)$. Order two on $Q_x$ leaves room for each of at most 20 transport factors and three elementary fields at order 128. No derivative of $Q_x$ receives this gain.

Consequently the complete first residual costs are bounded up to logs by
$$
 \frac{m^4g^2}{\lambda R^2}
 +\frac{m^4g}{\lambda^2 R}
 +\frac{m^4g}{\lambda^3}
 +\frac{m^4d^{20}}{\lambda R}
 +\frac{m^2}{\lambda R}
 +\frac{m^4}{\lambda R^4}
 +\frac{m^2}{\lambda^2}.
$$
The first three powers are at most $-1/7-1/100,-1/200,-2/7$ respectively. Using only the fourth norm at the two stops just treated gives $m^4/\lambda^3$, which fails here. For the first product of residuals two second norms exhaust Hölder. Every later product uses the ordinary fourth norm for the new residual. [Exact checks](power14.py) include both failures.

We obtain the uniform characteristic equation of seed14 with error $o(1)$ at fixed $e$. The Gaussian evaluation in [ward10](ward10.md) gives a strictly positive limiting connected covariance of the bounded sinc marks for this fixed $k$. Choose $A$ with $e^{-A}$ below half that limit and $m$ the first dyadic length at least $An$. The free time gap is at least $m$. On arbitrarily large even tori (L9.1) and neutral decay in [local9](local9.md) contradict that covariance if $\lambda\ge m^l$. Thus $\beta<(2An)^{2l}$ for sufficiently large $n$. Choose $2e<\epsilon$.

## Limits and controls

This also gives the off-diagonal measure of [band14](band14.md) at these packet scales. For each fixed integer shift $4jm$ both packets sit in the interior eventually since $R/m\to\infty$. The change only costs constants depending on $j$ in the weights and descendant counts. Consequently at any fixed $\epsilon>0$, choosing $2e<\epsilon$ and the $k=512$ threshold in band14 gives $t/\beta^{1/(18/7+\epsilon)}\to\infty$ along divergent passing sequences with sufficiently large periods by its diagonal argument. This gives no upper control on $n/t$.

The source locations and multiplicity charges of seed14 apply unchanged. The centered pair proof adds a test of one factor in the common integral, with up to $p^2$ faces up to logs for the smaller side $p$. Its derivative on the second factor would disappear under independent sampling and give a different answer. For $h$ independent packet experiments the product error costs up to $h$ times the one-copy error. The exact-form Gaussian control survives all packet separations. The next obstruction is to gain on signed single coefficients and the depth-two residual simultaneously beyond $m^{-3/7}$. The physical problem remains to prove nonvanishing spectral weight in matched units with a uniform lower edge on the full vacuum complement.
