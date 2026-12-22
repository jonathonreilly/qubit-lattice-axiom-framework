# AQ172i. A fourth factorial for one transported Wilson link

22 December 2026 UTC. OpenAI Codex. Working proof, independent verification open. Use [ST172i §1](star172i.md) at finite sizes. Constants can depend on the fixed coupling. This estimates the actual change after discarding both remote observations. It uses the spherical inversion of [RC76 §§1,3](recovery76.md) and the local gauge integrations of [PE60 §3](period60.md), now at every degree.

## 1. Estimates

Let $p_a,p_j$ be the conditional densities of the single transported first-step link $v$ given $x,z$ and $x,y$ respectively, on the same ordinary path. Use probability Haar for all density norms. For every $0<\alpha<4/5$,
$$
 \boxed{\begin{aligned}
 I(v;z\mid x,y) &\le C_\beta E\|p_a-p_j\|_2^2\le C_{\beta,\alpha}J^\alpha,\\
 c_\beta J^2\ \le\ \Delta_* &\le C_{\beta,\alpha} J^{1+\alpha}.
 \end{aligned}}                                                     \tag{1}
$$
The last power can approach $9/5$. It holds uniformly in $s,n,k$ and strengthens ST (1) at small $J$. The first line compares full distributions of a group element, including tests of arbitrarily high degree. For fixed degrees the better powers in RC76 still apply. There is no claim of optimality.

## 2. The deleted temporal interaction

Gauge the first step into the starting frame. Its time links become independent Haar even given the two pins of the bridge, since changing variables at time one preserves the future integral. The spatial row $V$ at time one has a law proportional to
$$
        W_i(V)\exp\big(\beta\sum_f x_f\cdot V_f\big),\qquad i=a,j,
$$
where $W_i$ includes the full spatial weight at time one and the future integral to the appropriate pin. It is invariant under independent vertex gauges of $V$. In particular it is not permissible here to retain an ungauged next row with its connecting time links fixed when invoking that invariance.

Delete the term for $e$. Write $\mu_i$ for the resulting marginal probability density of $v=V_e$, with $x_{e^c}$ and the terminal row fixed. With $t=x_e$ and
$$
 C h(t)=\int e^{\beta t\cdot v}h(v)\,dv,\qquad F_i=C\mu_i,\qquad
 p_i(v)= e^{\beta t\cdot v}\mu_i(v)/F_i(t),
$$
the $\mu_i$ do not depend on $t$. All four densities $\mu_i,p_i$ have uniform positive lower and finite upper bounds depending only on $\beta$, by the one-link conditional on the other links of the path. Also $e^{-\beta}\le F_i\le e^\beta$. The pin gradient difference $d_e$ equals $\nabla_t\log(F_a/F_j)$. At fixed $x_{e^c},z,y$ the conditional density of $t$ is bounded above and below by constants depending only on $\beta$ by the six touching faces. Therefore
$$
                    E\|C(\mu_a-\mu_j)\|_{H^1}^2\le C_\beta J.       \tag{2}
$$
Indeed the ratio $F_a/F_j$ has mean one for weight proportional to $F_j$, since $\int C\mu_i$ is independent of $i$. Sphere Poincaré first controls the variance with respect to Haar and boundedness of the weight controls the shift of the mean. Multiply the difference from one by $F_j$, using also its bounded first derivative.

## 3. Angular suppression from nearby vertex gauges

Let $\Pi_l$ be orthogonal projection onto degree $l$ sphere harmonics. Uniformly in the remaining starting links and the remote pin,
$$
                  \|\Pi_l\mu_i\|_2\le
                     \frac{A_\beta^{1+l}}{(l!)^4},\qquad l\ge1 .     \tag{3}
$$

Write $e=AB$. Let $U$ contain $A,B$ and all their nearest neighbors, and $L$ all spatial edges incident to $U$ except $e$. This list has bounded size. Delete the time-zero couplings on $L$ as well. Let $\nu$ denote the resulting probability on the first spatial row. It is invariant at every vertex of $U$, since the undeleted couplings have both endpoints outside $U$. For an $L^2$-unit real harmonic $h_l$, its integral against $\mu_i$ equals
$$
 \frac{E_\nu h_l(V_e)e^{S}}{E_\nu e^S},\qquad
                      S=\beta\sum_{f\in L} x_f\cdot V_f .
$$
Expand the numerator alone. A monomial in $S^m$ with edge multiplicities $r_f$ integrates to zero unless $m\ge3l$.

Here are details of the count. Rotate at $A$ alone. As a function of that unit quaternion the inserted harmonic has pure degree $l$ because multiplication and inversion are orthogonal. Every other incidence gives a linear factor. Orthogonality to lower polynomials requires at least $l$ incidences at $A$, and at least $l$ at $B$ by the same argument. At each other neighbor $P$ the edge from the endpoint appears with a power $r_f$, but a power can carry **lower** harmonic degree. Thus raw multiplicities at this step would be insufficient. First decompose every factor $(x_f\cdot V_f)^{r_f}$ into pure degrees $d_f\le r_f$. Use those degrees throughout the count. Each edge factor remains pure of its assigned degree under rotation of either endpoint alone. The sum of the $d_f$ on edges from $A,B$ is at least $2l$. At each other neighbor the sum on its remaining edges must be at least the degree on its edge to the endpoint, by the same orthogonality. The neighbor sets are disjoint on the stated cubic tori and no neighbor is joined to both endpoints. Summing these requirements counts each remaining edge at most twice, so those edges contribute at least $l$ more. This proves the vanishing for $m<3l$ without assuming conservation of an Abelian flux through a cut.

For $m\ge3l$ use the **original**, undecomposed $S^m$. In the deleted path law giving $\nu$, fix all the other links, including the next time links. The remaining density of $V_e$ is proportional to $\exp(b\cdot V_e)$ with $|b|\le5\beta$. The lower powers than $l$ in this last exponential integrate to zero against $h_l$, while $S$ is independent of $V_e$ as a function of the links. Thus
$$
  |E_\nu h_l(V_e) S^m|\le
       (\beta |L|)^m e^{10\beta}(5\beta)^l/l! .
$$
Divide by the denominator bounded below by $e^{-\beta |L|}$ and sum the tail from $3l$ with $1/m!$. Since $(3l)!\ge(l!)^3$, duality proves (3). The two orthogonality arguments apply in this order. Conditioning on the other links at the outset could destroy the first one.

## 4. Inversion and conditional centering

On degree $l$, $C$ has multiplier
$\lambda_l=\sum_{r\ge0}(\beta/2)^{l+2r}/(r!(l+r+1)!)$.
For example expand $\int e^{u\cdot v}dv=\sum_{r\ge0} (|u|^2/4)^r/(r!(r+1)!)$ by sphere moments. Apply $h_l(\partial_u)$ with the homogeneous harmonic extension. Only derivatives on distinct quadratic factors survive by tracelessness. Evaluate at $u=\beta t$. In particular $\lambda_l\ge(\beta/2)^l/(l+1)!$. By (3), for $h=\mu_a-\mu_j$ and $r=\alpha/(1-\alpha)<4$,
$$
 \|C^{-r} h\|_2\le C_{\beta,r},\qquad
 \|h\|_2\le \|C h\|_2^\alpha \|C^{-r}h\|_2^{1-\alpha}.
$$
The second bound is spectral Hölder. Consequently
$$
        \sup_t\|p_a-p_j\|_2\le C_{\beta,\alpha}\|C h\|_2^\alpha       \tag{4}
$$
with the other variables fixed, using the explicit densities and $|Ch(t)|\le e^\beta\|h\|_2$. Now (2) gives the first line of (1) by Jensen and the chi-squared upper on divergence. The conditional law of the forward step given $x,z,y$ uses $z$ alone besides $x$.

To estimate the conditional score on the star, retain the finitely many time-zero spatial links in it, including $e$, as $X$. The only other data needed are $v,v'$. Indeed the touching temporal links in either first step are independent Haar in the transported coordinates, and the original record and these coordinates determine each other with Haar Jacobian one when the time links are kept. Under $P$ the one-link conditional given the original star is unchanged in these coordinates.

Append $y$ to the duplicate experiment from the ordinary conditional law given $x,z$, independently of the two arms. By ST §2 the full relative score before adding $y$ is $-E[d_e\mid x,z]$. Hence the relative score on the retained record is $-E[d_e\mid X,v,v']$ under this extension, by differentiation of the marginal density. It is also the conditional relative score in $t$ since the normalizing marginal of the other observations has no $t$ dependence. At fixed $X$ the density of $v,v'$ under duplication is $E[p_a\otimes p_a\mid X]$, bounded below by a positive constant. Its product with the negative of this score is
$$
   E[d_e\, (p_a\otimes p_a-p_j\otimes p_j)\mid X].                 \tag{5}
$$
The subtraction is exact since $E[d_e\mid x,y]=0$. No score conditioned on unobserved pins has been set to zero pointwise.

Choose $\alpha<\alpha'<4/5$. For the $L^2(dv\,dv')$ norm of (5), use the triangle inequality, bounded densities, (4) with $\alpha'$ and conditional Cauchy. Its square is at most
$$
             C_{\beta,\alpha'}\,E[|d_e|^2\mid X]\,
                         E[\|C h\|_2^{2\alpha'}\mid X].
$$
The second factor is at most $C_{\beta,\alpha}J^\alpha$ **uniformly in $X$**. Here are the details, since the densities can depend on all the other starting links in the star.

Fix $B=(x_{X^c},z,y)$, using $X$ also for its list of indices. The conditional density of $X$ given $B$ is between two positive constants by bounded face incidence. Thus the conditional distribution of $B$ given $X$ is dominated by a constant times its marginal. At fixed $B$ regard $Ch$ as a function of $X$ valued in $L^2(dt)$, constant in the coordinate $x_e$. It has derivatives of each fixed order bounded uniformly in $B$ and both sizes. Indeed the dependence of each deleted law on the other starting links is an exponential tilt by a bounded sum of dot products on just those links. Differentiating numerator and normalizer gives these bounds. On this fixed compact product of spheres,
$$
  \sup_X\|Ch\|_2\le C_{\beta,\alpha,\alpha'}
     \left(\int \|Ch\|_2^2\,dX\right)^{\alpha/(2\alpha')}.
$$
For instance interpolate the Haar $L^2$ bound with a bounded Sobolev norm of order $m$ by Hölder in the product sphere eigenbasis. Choose $m(1-\alpha/\alpha')$ greater than half the dimension for evaluation by Cauchy. The sum of squared basis elements per degree is constant by symmetry and equals the multiplicity $(l+1)^2$ on each sphere, giving convergence also for Hilbert-valued functions. Integrate the resulting bound to power $2\alpha'$ over $B$, use Jensen and compare product Haar on $X$ back to the actual conditional law in (2). This proves the uniform estimate.

Divide the squared numerator by the positive density of $v,v'$ given $X$ and integrate. The conditional score therefore has mean square at most $C_{\beta,\alpha}J^{1+\alpha}$. The one-link entropy estimate of [ER171i §3](erase171i.md) proves (1).

The angular estimate concerns observation at one end of a duplicated arc. Its upper bound as a function of $J$ improves the linear one. Substituting only the square-root entropy upper for $J$ would lose to [OL171i (1)](link171i.md) in that entropy variable. It does not yet give the physical rate. A finite mode check is required separately.
