# CB246. Tiny gradient on the slowest SU(2) row itself

28 December 2026 UTC. Same-family adversarial test of [MS246 (5)](split246.md). It keeps the SU(2) link manifold, true crossing, local gauge invariance, arbitrary spatial volume and normalization. It changes the Wilson spatial multiplier. No inference about the actual Wilson rate is made.

## 1. The eigenfunction can have tiny gradient before smoothing

Use the two-orbit construction and estimates of [CC242 §§3,7](critic242.md) at $M=4m$, $\beta=4\log M$, with the sides and box margins specified there. In its smooth comparison the true slowest centered invariant eigenunit $f$ of transfer ratio $r$ can satisfy
$$
 -m\log r\to1/4,\qquad
 E_\pi|\nabla f|^2=O(\beta^2/m^2)=o(\beta/m),\qquad
 k_{1,\beta/m}=O(\beta/m).                                      \tag{1}
$$
Indeed $f(X)$ itself is a trial in MS246 (5). In addition, for **any** prescribed positive sequence $\varepsilon_m$ one can have $k_{1,\beta/m}\le\varepsilon_m$. These estimates hold after every normalized wait on this unit. The gap conclusion in (1) concerns the whole centered invariant space.

Write $\mu_i$ for the orbit laws of the identity and the divergence-free Abelian perturbation there, $i=+,-$, and
$$
 Z_i(x)=\int e^{-\beta|x-y|^2/2}\mu_i(dy),\qquad
 Z_{li}=Z_i(x)\quad (x\text{ on orbit }l),\qquad Z_0=Z_{++}.
$$
For **every** $x$, $Z_i(x)\le Z_0$. Indeed the spin integral of CC242 (5) uses left and right multiplication by unit quaternions on each edge, still orthogonal for arbitrary $x$. Power expansion and the vertex Haar pairing formula bound each resulting closed trace by four, attained at identity. On any unit-speed product geodesic
$$
 (\log Z_i)''\ge-\beta .
$$
The fixed-$y$ second derivative of the exponent is $-\beta\sum_e |\dot x_e|^2 x_e\cdot y_e\ge-\beta$, and averaging adds a variance. Follow the ascending gradient geodesic a distance $|\nabla\log Z_i|/\beta$. Completeness and the global maximum bound give
$$
 |\nabla\log Z_i(x)|^2\le2\beta\log(Z_0/Z_i(x)).                   \tag{2}
$$
On the two orbits this is $O(\beta^2)$ uniformly in side by CC242 (5), which gives $Z_{+-}/Z_0=e^{-2\beta+o(\beta)}$ and $Z_{--}/Z_0\ge e^{-o(\beta)}$. Bounding a score by the diameter of the row would lose the volume.

With the endpoint mixture $\mu_++b\mu_-$, $b=M Z_{+-}/Z_{--}$, put $p=\pi(-)$, $q(x)=b Z_-(x)/(Z_+(x)+b Z_-(x))$. Write $a$ for the exit probability from minus, $c$ for the exit from plus. Thus $a=1/(M+1)$, $c=M^{-15+o(1)}$, $r=1-a-c$, $p=c/(a+c)$ and $q$ equals $1-a,c$ respectively. The normalized eigenfunction has the canonical smooth extension
$$
 f(x)=\frac{q(x)-p}{r\sqrt{p(1-p)}} .
$$
It is the conditional expectation of the centered standardized next sign divided by $r$. Differentiating $q$ gives $q(1-q)\nabla\log(Z_-/Z_+)$. By (2),
$$
 E_\pi|\nabla f|^2\le \frac{C\beta^2}{r^2}
       \left[\frac{a^2}{1-p}+\frac{c^2}{p}\right]
       =\frac{C\beta^2}{r^2}(a+c)^2 .
$$
The last identity uses balance and retains the rare sign's true normalization.

At each fixed $(m,s)$ use CC242 §7's strictly positive smooth approximations of the endpoint measure, with the same Gaussian crossing. Their invariant centered top ratios converge to $r$, and their other nonconstant invariant ratios tend uniformly to zero by the Hilbert–Schmidt argument there. The normalized integral eigen-equation also gives convergence of the signed top units to the displayed extension in $C^1$. Indeed choose their signs by correlation against the extended sign, use uniform convergence as in §7, and differentiate the compact continuous kernel including the denominator bounded below at fixed parameters. Weak convergence of the endpoint laws gives uniform convergence of these first derivatives by equicontinuity. Thus the gradient estimate persists on taking a sufficiently accurate diagonal.

For the stronger bound on $k$, a smooth invariant function constant at the respective standardized values in open neighborhoods of the disjoint compact orbits exists by smooth separation and gauge averaging. As a trial depending on $X$ alone its squared error against the slowest unit and its mean squared gradient both tend to zero as the smoothing is removed at fixed parameters. Take the diagonal still finer to meet $\varepsilon_m$, retaining any fixed finite list of CC242's marked tolerances. This has no quantitative smoothness or locality bound on the spatial multipliers. With $b=M^2 Z_{+-}/Z_{--}$ the same proof instead gives $a=1/(M^2+1)$ and $c=M^{-14+o(1)}$, hence a collapsing centered level with even smaller gradient. The two rates cannot be distinguished by tiny joint gradient alone.

## 2. A signed directional test on the actual Wilson crossing

For the genuine finite Wilson law write $H(x)$ for the covariance of the transition score of [SG34 §1](score34.md). Its directional size on the slowest eigenfunction can be tested without inverting $H$. Put $v=\nabla f$ and $D=E_\pi|v|^2$. Differentiating $Pf=rf$ and applying Cauchy gives
$$
       r^2 D^2\le(1-r^2) E_\pi v^t H v .                          \tag{3}
$$
The covariance formula pairs $v$ with the score against $f(Y)-rf(X)$. If $D>0$ and $E_\pi v^t H v\le C m D^2$, then $m E_{\min}$ has lower limit at least $1/(2C)$ by (3). Equivalently test only the variance of the score in the direction of the tangent field $v/D$, whose weighted divergence pairs to one against $f$. If tested only when $E_{\min}\le1/m$, take the minimum of the lower with one. It follows from simultaneously requiring $D\gtrsim\beta/m$ and $E_\pi v^t H v\lesssim\beta D$. The latter pair fails in (1). No such bound for Wilson has been shown.

For the flat Gaussian coordinate of MS246, $D=\beta(r^{-1}-r)$, $H=\beta r$ and the price is $r^2/(1-r^2)$, exactly sharp. It exceeds every fixed multiple of $m$ when $mE\to0$. The directional score ratio retains the conditional uncertainty as the gradient tends to zero. [Finite checks](critic246_bond.py) test the normalization, geodesic coefficient and massless discrimination. The input in (3) is a restricted use of SG34, with no converse asserted. Full after-wait transfer, heat multiplicity, the unselected vacuum and continuum identification remain separate obligations.

**Decision.** Do not infer physical collapse from the small gradient of the bond approximation, even with a small gradient of the unsmoothed eigenfunction. Use the actual spatial weight to control a directional score or the low joint spectrum. The smooth counterexamples change that weight, and neither supplies a counterdirection on the Wilson law.
