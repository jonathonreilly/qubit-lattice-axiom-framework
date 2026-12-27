# MD217. Moving a whole Wilson row in a prescribed family of directions

27 December 2026 UTC. Working estimate on the stationary isotropic four-dimensional SU(2) Wilson law at every $\beta>0$. A change can involve every spatial link. Its cost below depends on the total squared speeds and a description of the allowed directions. The test controls **all** slow vectors after any wait, including vectors invisible to given local readings. It leaves collective hidden labels possible.

## 1. Two conditionally independent neighbors control a score

Use $s\ge4$, row and vertex probability Haar, spatial half weight $h(x)=\exp[-(\beta/2)\sum_{p\ {\rm spatial}}(1-F_p(x))]$ and the unintegrated transfer
$$
 T_g(x,y)=h(x)h(y)\exp\big[\beta\sum_\ell(x_\ell\cdot(gy)_\ell-1)\big].
$$
Write $\phi>0$ for the positive unit Perron vector of $\int T_g\,dg$, $\Lambda$ for its eigenvalue, $\mu=\phi^2 dx$ and
$$
 P_x(dy,dg)=\frac{T_g(x,y)\phi(y)}{\Lambda\phi(x)}\,dy\,dg.
$$
The row transition $P$ integrates the transports. Inversion of $g$ verifies symmetry of the integrated transfer. These are the true stationary factors, without truncation. For a deterministic array of imaginary quaternions $v$ with $\sum |v_\ell|^2\le1$ put $x_t=(e^{t v_\ell} x_\ell)_\ell$ and write $D_v$ for its derivative. Let $a_{Y,g}=D_v\log T_g(x,Y)$, $u=D_v\log\phi(x)$, $S_v=a_{Y,g}-u$. Differentiating the Perron formula gives $E_{P_x}a_{Y,g}=u$. At fixed geometry smoothness follows by integration of a smooth strictly positive kernel on a compact space.

Fix **any** nonzero $f\in L^2(\mu)$, $M=\|f\|_2^2$, and draw independent $(Y,g),(Z,h')$ from $P_X$ given $X\sim\mu$. Under the probability tilted by $|f(Z)|^2/M$,
$$
                          E_* e^{t S_v}\le e^{36\beta t^2}
                          \qquad (t\in\mathbb R).                   \tag{1}
$$
In particular $X$ under this tilt has law $\mu P|f|^2/M$ and the conditional law of $(Y,g)$ given $X$ stays $P_X$.

To verify (1), for a normalized smooth positive row density $p$ with $D_v^2\log p\ge-K$ everywhere, Taylor and invariance of Haar give
$\int p\exp(tD_v\log p)\le e^{Kt^2/2}\int p(x_t)dx=e^{Kt^2/2}$.
The second derivative of a plaquette half trace in absolute value is at most the square of the sum of its link speeds by twice differentiating the quaternion product. Each spatial link occurs in four spatial plaquettes, so $D_v^2\log h\ge-8\beta$. The temporal exponent has second derivative of absolute value at most $\beta$. Thus $D_v^2\log T_g\ge-9\beta$, also for $\log\phi$ by its Perron formula since the Hessian of a log integral includes a nonnegative variance.

Given both neighbors with their transports the $X$ density is proportional to $T_g(x,Y)T_{h'}(x,Z)$ by exact cancellation of the two Perron denominators. Given just $(Z,h')$ it is proportional to $\phi(x) T_{h'}(x,Z)$. Both statements survive the tilt. Apply the preceding bound with $K=18\beta$ to these two conditional densities. Their scores have difference
$$
                  (a_{Y,g}+a_{Z,h'})-(u+a_{Z,h'})=S_v .
$$
Cauchy with arguments $2t,-2t$ proves (1). This does not assert a uniform subgaussian estimate given an arbitrary row $x$. Identifying the two neighbor draws would invalidate the cancellation.

## 2. Directional and finite changes

Set $w=P|f|^2-|Pf|^2\ge0$, $W=\int w\,d\mu=M-\|Pf\|^2$. Strict positivity settles $W=0$ by constancy. For any prescribed finite list $\mathcal V$ of $N\ge1$ directions of norm at most one,
$$
 \int\max_{v\in\mathcal V}|D_v Pf|^2\,d\mu
       \le 288\beta W\log(3N M/W).                                  \tag{2}
$$
Indeed $|D_v Pf|^2\le w E_{P_x}S_v^2$. Chernoff in (1) gives
$\Pr_*(|S_v|>z)\le2e^{-z^2/(144\beta)}$, hence $E_* e^{S_v^2/(288\beta)}\le3$ by integrating the tail. Use Jensen conditionally, sum over $v$, then apply Jensen under $w\,d\mu/W$ using $w\le P|f|^2$.

For $R\ge0$ and every real $p\ge1$ we have
$$
 \int\max_{v\in\mathcal V}\sup_{|t|\le R}|Pf(x_t)-Pf(x)|^2\,d\mu(x)
 \le W\left[
  \exp\left(2\beta R^2+144p\beta R^2+\frac{\log(2N M/W)}p\right)-1
       \right].                                                     \tag{3}
$$
This is the actual shifted starting row in the original transition. The measure in the integral is the original $\mu$. No invariance of $\mu$ under the displacement is assumed.

For the likelihood $L_t=dP_{x_t}/dP_x$ on $(Y,g)$, the $x$ half weight cancels. The raw temporal exponent has second derivative at most $\beta$ and $\log(\phi/h)$ has second derivative at least $-\beta$ by integration. Hence $\log L_t\le tS_v+\beta t^2$. Subtract the conditional mean inside the likelihood comparison and use Cauchy to obtain
$$
 |Pf(x_t)-Pf(x)|^2\le w(x)\big(E_{P_x}L_t^2-1\big).
$$
Bound the maximum and supremum of the second moments by
$e^{2\beta R^2}E_{P_x}\max_v e^{2R|S_v|}$. By (1) its factor after the exponential has $p$-th moment at most $2N e^{144p^2\beta R^2}$ under the tilted $X$ law. Apply Hölder under $w\,d\mu/W$ with $w\le P|f|^2$ to obtain (3).

The set of directions is fixed before sampling. Direction and displacement **within** this set can be chosen after seeing $x$. For finite $s$ these suprema are measurable by continuity. Several alternatives remove a price for the full list.

* For the entire unit ball of a fixed $k$-dimensional real space use a half-net of size at most $5^k$ by disjoint balls. The maximum absolute score on the net controls the supremum within a factor two by linearity. Use $5^k$ in place of $N$, multiplying the right of (2) and the coefficient $144$ in (3) by four.
* Suppose each $v$ in the unit ball family has $v=\sum_j c_{v,j}v_j$ in fixed unit directions with $|c_{v,j}|\le b_j$, $B=\sum_j b_j>0$. Use $N=1$, multiplying the right of (2) and the coefficient $144$ in (3) by $B^2$. Indeed $\sup_v |S_v|\le B\sum_j(b_j/B)|S_{v_j}|$, so use convexity instead of a union bound. For all spatial translates of a given array, a unitary discrete Fourier expansion gives $B\le2\sum_p\|\widehat v(p)\|$ by taking the normalized real and imaginary parts of each mode and bounding their sine and cosine coefficients. This removes the volume price for a bounded sum of Fourier norms. For a test $f$ in one spatial character the individual integrals agree by translation symmetry. This equality alone cannot move the maximum outside the integral.
* If all directions have $\sum_\ell |v_\ell|\le b$, directly $|S_v|\le 2\beta b$. Thus (2) has the alternative right side $4\beta^2 b^2W$ and (3) has $W(e^{2\beta R^2+4\beta bR}-1)$, irrespective of how many translated small supports are tested.

In these alternatives use compact families or their closures. The Fourier assertion concerns the chosen spatial direction arrays, without a momentum constraint on $f$.

## 3. Uniform consequence and contrary controls

For a unit vector $q$ in the entire spectral band $P\in[e^{-E/m},1]$ at fixed physical $E>0$, take $f=P^{-1}q$ on that band. Then $M\le e^{2E/m}$ and $W=M-1\le e^{2E/m}-1$. This works on every normalized nonzero vector after any wait in that band. At $\beta\le c\log m$, $N\le m^D$ with fixed $D\ge0$, (2) is $O_{E,c,D}(\log^2 m/m)$. In (3) take $p=4(D+1)$ and a fixed $R>0$ with $(2+144p)cR^2<1/4$. Dropping the subtraction gives $O_{E,c,D}(m^{-1/2})$ since $W^{1-1/p}M^{1/p}N^{1/p}=O(m^{-3/4})$. There is no loss as $s\to\infty$ first. The volume-free alternatives apply with their stated changes of constants. A uniform lower on this displacement response over centered low-band vectors would exclude that band. The upper supplies no such lower.

For a check on the limitation, on $d$ quaternion links put $S(x)=\sum x_{\ell,0}$, with subscript zero denoting the real part. Use two auxiliary signs with equal weights in the raw positive transfer
$$
 T_\sigma(x,y)=\exp\{a\sigma(S(x)+S(y))\},\qquad \sigma=\pm1,\quad a>0 .
$$
This control has no Wilson identification. Both curvature bounds used above hold with $\beta=a$ and $h=1$. Put $Z(t)=\int e^{t x_0}dx$ on one sphere. The two nonzero eigenfunctions are proportional to $\cosh(aS)$ and $\sinh(aS)$ by sign symmetry. Thus the stationary centered eigenfunction $\tanh(aS)$ has eigenvalue
$$
                    \rho=\frac{Z(2a)^d-1}{Z(2a)^d+1}.
$$
With $d=3s^3$ and fixed $a$, its physical energy $-m\log\rho$ vanishes as $s\to\infty$ at each $m$. Instead choose $Z(2a)^d=m$ for $m>1$, possible by strict increase from one to infinity. Then the energy tends to two as $m\to\infty$, and $a$ tends to zero at each fixed $m$ as $s\to\infty$. Both examples meet (1)–(3) with a common upper bound on $a$ in this order. The soft sign encodes a collective mean. A lower cannot follow just from curvature and two independent neighbors.

## 4. One direction and a sharp test of the losses

For a single deterministic unit-ball direction there is a stronger bound when $W>0$,
$$
             \int |D_v Pf|^2d\mu
              \le \beta W\big(2+72\sqrt{\log(12M/W)}\big).          \tag{4}
$$
Tilt the two-neighbor law instead by $|f(Y)-f(Z)|^2/(2W)$. Its $X$ marginal is $w\,d\mu/W$. Given both neighbors and transports the $X$ score remains $a_{Y,g}+a_{Z,h'}$. The mean of its square is at most $18\beta$ by integrating the negative second log derivative against that conditional density.

Let $A$ be the neighbor with **smaller** $|f|$, including its transport, with a fixed tie rule. Write $S_A=a_A-u$. Under this new tilt,
$$
                  E_{\rm new}\exp(S_A^2/(288\beta))\le12M/W.
$$
Indeed on $|f(Y)|\le|f(Z)|$ bound the numerator of the tilt by $4|f(Z)|^2$ and drop the restriction. This costs at most $6M/W$ by §2 with the original one-neighbor tilt. Exchange the roles for the other half. The choice of $A$ is fixed when differentiating in $X$. The conditional variance $I_v(x)=E_{P_x}S_v^2$ satisfies
$$
 I_v=-D_v S_A+D_v^2\log T_A-E_{P_x}D_v^2\log T
                   \le-D_v S_A+2\beta
$$
by the differentiated Perron formula and cancellation of the spatial half. Integrating by parts in $X$ replaces $-D_v S_A$ in expectation by $S_A(a_{Y,g}+a_{Z,h'})$. Apply Cauchy and Jensen and use $|D_v Pf|^2\le w I_v$. This proves (4). The direction is fixed through the integration by parts.

To test the orders of (3) and (4), modify the auxiliary comparison in §3 by multiplying $T_\sigma$ by $h(x)h(y)$ with $h(x)=e^{b U(x)}$, $U(x)=\sum_\ell x_{\ell,1}$, and fixed $a,b>0$, taking $d$ even. The curvature bounds still hold with $\beta=a+b$. Under the product probability $d\nu=h^2 dx/Z(2b)^d$ put $u_1=E_\nu x_{\ell,1}>0$ and $D=[Z(2\sqrt{a^2+b^2})/Z(2b)]^d$. Spherical symmetry gives $E_\nu e^{2aS}=D$. The two eigenfunctions become $h\cosh(aS),h\sinh(aS)$, so
$$
 \rho=(D-1)/(D+1),\quad d\mu=2\cosh^2(aS)d\nu/(D+1),\quad
 f=\tanh(aS),\quad Pf=\rho f,\quad M=\rho,\quad W=\rho(1-\rho^2)\asymp D^{-1}.
$$
The single fixed direction $v_\ell=-i/\sqrt d$ sends $S$ to
$S\cos(t/\sqrt d)+U\sin(t/\sqrt d)$. For any fixed $R>0$ the event
$$
          -3u_1R/4\le S/\sqrt d\le-u_1R/2,\qquad U/d\ge 7u_1/8
$$
has $\nu$ probability bounded below for large $d$ by the central limit theorem and the law of large numbers. At $t=R$ the sign reverses with both magnitudes growing like $\sqrt d$. On this event $d\mu/d\nu\ge cW e^{a u_1 R\sqrt d}$. Hence the left side of (3) is at least $c_R W\exp(cR\sqrt{\log(M/W)})$, the order in the exponent obtained by optimizing $p$ at fixed $R$ and $N=1$.

On $|S|\le1$, $U/d\ge u_1/2$, one has $|D_v Pf|^2\ge c d$. The $\nu$ probability is at least $c/\sqrt d$. Indeed the excluded $U$ tail is $O(1/d)$ by Chebyshev. Split $S$ into equal independent halves under $\nu$. By variance control the first lies in some $[-C\sqrt d,C\sqrt d]$ with probability at least half. The negative of the second has the same law by symmetry. The probability that both land in the same unit bin there is at least $c/\sqrt d$ by Cauchy applied to the bin masses. This gives $|S|\le1$. Thus the left side of (4) is at least $cW\sqrt{\log(M/W)}$. These lower bounds concern the curvature comparison class alone. They use neither Wilson gauge invariance nor its plaquette geometry.


For the score comparison see also Jason Altschuler and Sinho Chewi, [Theorem 1.2 and Corollary 5.5, pp. 21–22](https://arxiv.org/pdf/2401.00071#page=21). Their Euclidean argument uses a local gradient estimate, the entropy variational formula and a half-net. Here the two conditional Haar shifts prove (1) directly. The new tilt in (4) uses the small-neighbor selection before integrating by parts. [Exact finite controls](motion217.py) test the two conditional densities, use of a fresh neighbor, likelihood Cauchy, curvature and the sign eigenspaces. Run `python3 -I motion217.py`.

**Decision.** Look for a family of changes that forces a response on the actual Wilson survivor, with the costs of (2)–(3). [AD164i](adaptive164i.md) concerns fillings with arbitrary exterior pins, [SR215](sparse215.md) concerns reconstruction from a sparse recorded history and [GH184i](twist184i.md) assumes small inverse coupling for its strip estimate. They are not inputs here. Main de138ed5 and open PR searches for “tilted score”, “bridge score” and “simultaneous displacements” with “Wilson” returned no matches. No physical gap or total matched construction follows. Independent verification remains open.
