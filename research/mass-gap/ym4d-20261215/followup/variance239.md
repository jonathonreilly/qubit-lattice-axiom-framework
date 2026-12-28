# VC239. The Wilson response, six parallel updates and integrated time covariance

28 December 2026 UTC. Use [NT238 §§1–2](nodal238.md), [NT238b](posterior238.md) and [PB239 §§1,3](bridge239.md). Supplied four-dimensional pure isotropic Wilson SU(2), probability Haar, cost $\beta(1-\operatorname{Tr} U_p/2)$, $\beta\ge1$, even spatial side $s\ge8$. Fix the stationary time law at these parameters, both spatial half weights, time links integrated and true Perron normalization. We obtain absolute comparison constants without a lower on the strength of any staple and without a power loss in $\beta$.

## 1. Recover the unobserved changes

Use temporal gauge on the stationary open path as in PB239, retaining all spatial-link derivatives. The joint law of the three rows $a,x,b$ is the transported law in the middle frame. This follows by Haar changes on the two adjacent time links and invariance of the end Perron factors. The path transfer on invariant readings is the true Markov conjugate $P$. Write $h=a+b$ and read each $x_i$ independently with density proportional to $\exp(\kappa x_i\cdot Y_i)$ on the unit quaternion sphere, $\kappa=96\beta$. For real gauge-invariant $f\in L^2(\pi)$, with $\pi$ the stationary marginal, put
$$
 V=E\operatorname{Var}(f(x)\mid h,Y),\qquad
 H_C=E\operatorname{Var}(f(x)\mid a,b,x_{C^c}),\qquad H=\sum_C H_C .
$$
Color spatial links by their axis and the parity of the sum of their two transverse coordinates. No two links of a color lie on one square. $H_C$ is half the mean squared change from drawing every link of $C$ independently from its one-link law given the actual six staples. There are six such updates. Write
$$
 K=\inf_u\{\|f-u\|^2+\beta^{-1}E|\nabla u|^2\},\qquad
 \lambda=\inf_{u:\operatorname{Var}u>0}
              \frac{E|\nabla u|^2}{\beta\operatorname{Var}u},
$$
on smooth functions of finitely many spatial rows of the same temporal-gauge path. With the absolute constant $C_0$ from [HR195 (2)](refresh195.md),
$$
       V\le\frac{15}{11}H,\qquad H\le(6+C_0)K,\qquad
                  K\le97 V,\qquad V\le\frac{34}{33}K .           \tag{1}
$$
In particular the optimized quadratic response of NT238b is comparable to $H$ at fixed $\kappa=96\beta$. No computation of its auxiliary coupling or conditional mean is needed to test $H$.

**First inequality.** At fixed $h,Y$ let $R$ be the average of the six conditional projections refreshing one color in the posterior. The Euclidean norm of the vector of per-link chord Lipschitz constants contracts by at least the fraction $(1-24\beta/(\kappa-6\beta))/6$. Indeed the updated coordinates cease to affect the answer. The others retain their old bound plus influences through the updated links. Differentiating in each of their fields along a segment costs at most $2/(\kappa-6\beta)$ times the corresponding Lipschitz constant by NT238b §1 and Cauchy. The field stays of norm at least $\kappa-6\beta$. The staple Lipschitz matrix has both row and column sums at most $12\beta$ from four spatial squares with three other links each. Each influence occurs in just one refresh color. Thus the averaged bound follows. $R$ is positive self-adjoint. Iteration first bounds powers on each centered Lipschitz function by this geometric rate times a size-dependent constant. The spectral theorem and density give the centered operator bound. Apply the resulting Poincaré inequality for $I-R$ and integrate. Removing $Y$ in each conditional variance increases its average. The law of $x$ given the exterior depends only on $h$.

**Second inequality.** Condition on everything off $x_C$. For $f$ this gives exactly $H_C$ upon averaging the variance. For a general smooth $u$ the product conditional variance is at most the sum of its one-link conditional variances by the product orthogonal decomposition. Pair each varied link with its copy in $a$. Conditional on the rest these two quaternions have density proportional to
$$
              \exp\{\beta(x_i\cdot a_i+A_i\cdot x_i+B_i\cdot a_i)\},
                    \qquad |A_i|,|B_i|\le5 .
$$
One may include a further preceding row so both are interior. This is precisely the conditional pair in HR195 (2). That argument uses the negative direction of the two-site potential on weak staples, plus a polynomial comparison on the pair before cutoff iteration. A uniform strong one-link inequality with arbitrary frozen neighbors would fail at zero staple. The pair inequality charges the derivatives in $x_i,a_i$ once each across all the colors. By the triangle inequality in the direct sum of the six residual norms,
$\sqrt H\le\sqrt6\|f-u\|+\sqrt{C_0/\beta}\,\|\nabla u\|$.
Square by Cauchy and minimize.

**Remaining inequalities.** Write $F=E[f(x)\mid h,Y]$, $g(x,h)=E_{Y|x}F(h,Y)$, $D=E(f-g)^2$. Then
$$
 D\le V,\qquad E|\nabla_x g|^2\le\kappa(V-D),\qquad
 E|\partial_h g|^2\le\frac{2\beta^2}{\kappa-30\beta}\,V .          \tag{2}
$$
For the first two use conditional projection and differentiate the observation density. In any unit tangent direction the score has squared norm at most $\kappa$. On one sphere this follows from the negative expected second log derivative along a unit geodesic, equal to $\kappa E(x_i\cdot Y_i\mid x)$ by differentiating the constant normalizer twice. Independent coordinates add the variances with the squared tangent lengths. Cauchy in the direction of the gradient gives the bound without counting links. Here $E\operatorname{Var}(F\mid x,h)=V-D$. For the third inequality differentiation in $h$ gives $\beta$ times the posterior covariance of $f$ with the corresponding linear measurement of the row. Apply [NT238b (2)](posterior238.md) to the unit linear test and use Jensen over $Y$. Smooth data suffice first, followed by density. Each neighbor derivative costs at most the $h$ derivative. Therefore $D+\beta^{-1}E|\nabla g|^2\le D+96(V-D)+2V/33\le97V$. Conversely condition on the entire exterior of the middle row and $Y$. Conditional projection of $f$ still gives $F$. For $u$ the squared residual costs at most $2 E|\nabla_x u|^2/(\kappa-30\beta)$ by the same posterior estimate. The triangle inequality with $f-u$ and Cauchy give $V\le(1+2/66)K$.

## 2. The same direction at all translates

For a centered unit $f$ translate it and $g$ by $i$ rows and put $\chi_l=l^{-1}\|\sum_{i=1}^l f_i\|^2$. For $i\ne j$ the residual $f_i-g_i$ is orthogonal to $f_j$. Indeed one can insert $F_i$ before averaging its observation and then condition on the whole exterior of row $i$ and that observation. On the diagonal $\langle f_i,f_i-g_i\rangle=V$ by projection. Each derivative row meets at most three translates of $g$. This gives
$$
 \lambda(\chi_l-V)^2\le291\chi_l V,\qquad
 V\ge\frac{\min(1,\lambda)}{1164}
          \underbrace{\langle f,(I+P)(I-P)^{-1}f\rangle}_{\chi}.   \tag{3}
$$
Indeed pair the two sums by Cauchy, then apply the gradient inequality to $\sum g_i$, using (2). Send $l\to\infty$ first at fixed spatial side and coupling. The strict fixed-parameter centered contraction gives $\chi_l\to\chi$. Split at $V=\chi/2$. All estimates pass by density for the row input.

Let $W=\langle f,(I-P^2)f\rangle$. Conditioning gives $V\le W$. Since the transfer is nonnegative, spectral Jensen gives $\chi\ge 1/W$. In particular PB239 (2) implies $\lambda\ge(1/10+o(1))m^{-2}$ by its proof on this very temporal-gauge path. This would force $V\gtrsim m^{-1}$ on **every** direction with $W\le1/m$, including normalized signals after arbitrary waits. Even a direct lower on $\lambda$ of this order would suffice. One can seek the same lower on $H$ without any gradient test. If it holds, (1) gives $W\ge c/m$ on all centered units by the split at $1/m$, and hence $\|P^{w+m}f\|^2\le e^{-c}\|P^w f\|^2$ for every integer $w\ge0$. The missing lower must hold on the same logarithmic tuning and side limits as PB239, with a total unselected matched limit needed for physical identification.

**Controls.** For [NT238 §4](nodal238.md)'s scalar Gaussian chain, $\beta=1$ and additive precision 96, write $r=e^{-t}$, $\sigma^2=1/(2\sinh t)$ and $f=x/\sigma$. Then $\chi=(1+r)/(1-r)$, $V=1/(\sigma^2(2\cosh t+96))$ and $\lambda=2(\cosh t-1)$ in the Gaussian counterpart. The last equality follows from the precision Fourier symbol by Gaussian Poincaré and arbitrarily long sums of the linear coordinates. At $t=c/m$ the three quantities have orders $m,1/m,1/m^2$. At $t=2\pi/(mL)$, $L\to\infty$, the required lower on $V$ fails. The actual collapsing Wilson control in PB239 §4 forces $H=o(1/m)$ by (1) and $V\le W$ on the second eigenfunction. An additional frozen bit would escape any test that omitted its coordinates.

## 3. Common labels, sampling and decision

Read the [saved OpenAI record](reading-openai.md) and the [primary build sources](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints). Euclidean intro.tex 69–108 distinguishes one common triangle label from independent wires. Arithmetic main.tex 445–496 finds a single identity block by squared error and then expands a minor under a divisibility premise. Adelic main.tex 401–450 sums expected local deficits after subtracting the product comparison from height. Simultaneous main.tex 956–1006 retains the same placements and chooses the alternative off-diagonal estimates before taking the copy limit and iterating. Dedekind main.tex 6069–6136 chooses a minimizing clause after the change but an active facet before it, then charges fresh rows while retaining one common sector. In (1) keep the same trial $u$ for all six changes before minimization. In (3) use the same translated row input and its actual orthogonal residual. The projection onto one row direction alone need not control the common residuals. Real Wilson weights give no divisible error or height estimate.

Separately, [Levent Alpöge](https://alpo.ge/remark.pdf), p. 1, p. 3 and p. 4 items 8–10, 12, 14–16, outlines multiplicity via iterated theta lifts, common Bessel period, per-lift cost, divisibility and averaging across characters. Following the [separate December record](reading-alpoge.md), consulted the [Alpöge–Anonymous–Claude distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html), [Andrew Sutherland's report](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) and the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M40988 defines the integrated profile and two truncations. M71675 lines 40–74 distinguishes metric approximation and weighted cost with auxiliary independence and congruence conditions. M56340 lines 18–44 starts the finite weighted prime estimate from five hypotheses. M13249, w528948, assembles conditional estimates at $0<\delta<1/2$. No archive comparison, Lean replay or transfer of arithmetic conclusions. The common-period idea in (3) yields linear derivative cost for $l$ translated copies while the squared norm can gain the factor $\chi_l$. Replacing these by independent centered copies gives only $\chi_l=1$. No lift or divisibility theorem is available here.

For a bounded input $|f|\le M$, draw a fresh stationary triple, one uniform color and an independent conditional redraw of that color. Then $3(f-f')^2$ has mean $H$ and is bounded by $12 M^2$. With $H\ge c/m$, Chebyshev costs at most $\lceil12 M^2m/(c\epsilon^2\eta)\rceil$ such independent trials for relative tolerance $\epsilon$ and failure probability $\eta$. Refreshing many times in one exterior does not resample its conditional mean. On independent paths (1) holds also for joint inputs by using the same six colors across paths. A product transfer on $d$ such copies needs its true $d$th power normalization. No bounded-input sampling estimate covers arbitrary normalized rare directions.

For score comparisons see Ori Aharon and Joseph Tabrikian, [Theorem 1 and Appendix I](https://arxiv.org/pdf/2311.13834). The scalar integration by parts uses boundary conditions C1–C2 for its first bound. Here (2) comes from normalized directional scores on spheres. Compared [MS196](multi196.md) and HR195. Searches on main and open PRs for Wilson posterior hybrid Gibbs, conditional variance susceptibility and Bayesian Cramer yielded no matching result.

**Decision.** For this response stop optimizing auxiliary observations. Seek the six actual color losses at scale $1/m$ on the slow subspace, or control the weighted long bridges in PB239. Formula (3) retains a gain that is lost by treating successive translations as independent. Neither that lower, the physical edge, the simple unselected vacuum nor total interacting identification is proved. [Finite controls](variance239.py) test the exact projection and the cost of splitting a joint color update. Same-family argument only.
