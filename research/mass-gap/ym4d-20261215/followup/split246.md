# MS246. The Wilson exterior split and a bounded test on one bond

28 December 2026 UTC. Working argument on [OC245](color245.md)'s stationary isotropic four-dimensional Wilson SU(2) model. Probability Haar, action $\beta(1-\operatorname{Tr}U_p/2)$ once per square, $\beta\ge4$, even spatial side $s\ge8$, time infinite first. Use the open temporal-gauge chain with both spatial half weights, the two unit Perron ends and the divisor equal to the top eigenvalue to the number of bonds. Work at fixed cutoff before taking limits. Write $\pi$ for the row law, $P$ for its reversible Markov transfer, nonnegative in operator order. On spatial gauge invariants it agrees with the ordinary physical transfer with time links integrated. No empirical input.

## 1. A comparison at every gradient scale

Take $X$ with $d=1$ or $2$ immediate neighbors $Y_i$, written together as $Z$. Given $X$, they are independent with law $P(X,\cdot)$. Write $I_X f=f(X)$, $I_X^*$ for conditioning back on $X$, and $\Pi_Z$ for conditional expectation onto all pins. On this joint law put
$$
 L_D=\nabla_D^*\nabla_D,\qquad A=L_X+dL_Z,\qquad
 B_d=I_X^*(1-\Pi_Z)I_X,\qquad
 K_{d,t}=I_X^* A(A+t)^{-1} I_X .
$$
Derivatives use the unit round link metrics, adjoints the **joint** law. Work on centered spaces with $t\ge0$. Set $K_{d,0}=I$. All inverses used below are bounded at fixed cutoff on their centered spaces. For gradient generators on the full product this follows from smooth positive density on a connected compact product. For conditional variances used as row forms it follows by comparison to product Haar with cutoff-dependent constants. For instance minimize over functions of the conditioning record and use the lower density bound, then compare row variances by the upper bound. For sums over the six colors also use the product variance inequality by subsets of colors.

Let $a_d=d(\beta-1/100)/2$ and $Q_d=(1-P^2)/(1+(d-1)P^2)$. Then for $t>0$,
$$
 \boxed{\quad
 K_{d,t}\ \preceq\ (a_d+t) B_d(a_d B_d+t I)^{-1}
 \ \preceq\ (a_d+t) Q_d(a_d Q_d+t I)^{-1} .\quad}                 \tag{1}
$$
For $d=1$ one has $B_1=Q_1$. For $d=2$ predict by the sum of the two copies of $P(1+P^2)^{-1}f$ on the pins. Their cross covariance uses $P^2$, giving $B_2\preceq Q_2$. The second comparison in (1) follows by inverse order. With $t=\beta/m$ this tests a bounded quantity on **one stationary bond** already at $d=1$. The comparison keeps the denominator even when the tested response is order one. In [VC239b](row239.md) the one-row prediction at parameter $\alpha=m$ incurs a factor $1+2m^2$ for moving both neighbors in the full-path comparison. Here all gradients in $A$ are varied together and the coefficient on the small conditional variance in (1) costs only order $m$. The central conditional resolvent alone is a different quantity.

**Proof.** For smooth centered real $f$, abbreviate $F=f(X)$, $u=(A+t)^{-1}F$, $K=K_{d,t}$, $k=\langle f,Kf\rangle$ and
$$
 S=L_Xu,\quad v=\nabla_Xu,\quad w_i=\nabla_{Y_i}u,\quad
 J_t=\langle u,Au\rangle=\|v\|^2+d\sum_i\|w_i\|^2 .
$$
Then $\Pi_Z S=0$, $I_X^*S=Kf$ since $I_X^*L_Zu=0$, and $\langle S,F\rangle=k$. Among joint readings centered off the pins with this row projection the least squared norm is $\langle Kf,B_d^{-1}Kf\rangle$. Indeed $(1-\Pi_Z)I_X B_d^{-1}Kf$ realizes it and is orthogonal to every difference of such readings.

For disjoint blocks $D,E$, two integrations by parts give
$$
 \langle L_Du,L_Eu\rangle
 =\|\nabla_D\nabla_Eu\|^2+
 E\,\operatorname{Hess}_{DE}V(\nabla_Du,\nabla_Eu),                 \tag{2}
$$
where $V$ is minus the joint log density. Differentiate $L_Eu$ along $D$. The $E$-Laplacian commutes and differentiating its drift supplies the second term. In the middle-to-pin blocks only $-\beta X\cdot Y_i$ contributes. Pair $(A+t)u=F$ with $S$ to get the exact signed identity
$$
 \|S\|^2=k-t\|v\|^2+\tfrac{d\beta}{2}J_t-\mathcal D,\qquad
 \mathcal D=\tfrac\beta2\sum_i\|v-dw_i\|^2+
               d\sum_i\|\nabla_{Y_i}v\|^2 .                       \tag{3}
$$
The differences use common ambient quaternion coordinates. No curvature bound on a Perron factor is required.

Here $\mathcal D\ge d J_t/200$. For each neighbor extend the stationary path one step if necessary to put that neighbor in the interior. Given every other link a single quaternion $y$ there has density proportional to $\exp(h\cdot y)$ with $|h|\le6\beta$. Apply the one-sphere calculation in [PB241 §3](pin241.md) to the corresponding ambient component $v_e$ of $v$. Explicitly, with conditional norms $p=\|v_e\|$, $q=\|y\cdot v_e\|$, $l=\|D_y v_e\|$, it gives
$$
 p^2\le 4q^2+pl+(\sqrt3+2)ql+\sqrt{18\beta}\,pq,
 \qquad \beta q^2+l^2/2\ge 4p^2/121 .
$$
For the first inequality integrate the divergence of $(y\cdot v_e)\Pi_y v_e$ with $\Pi_y$ tangent projection. The field term costs $q\|\,|v_e||\nabla(h\cdot y)|\,\|$, bounded by $q(\sqrt{18\beta}\,p+2l)$ by integrating the divergence of $|v_e|^2\nabla(h\cdot y)$. For $z^2=\beta q^2+l^2/2$ the first right side is at most $\sqrt{20}\,pz+4z^2$ for $\beta\ge4$, yielding the second inequality. Tangency of $w_i$ gives $|y\cdot v_e|\le |v_e-dw_{i,e}|$. Integrating and summing yields $\mathcal D\ge 2d\|v\|^2/121$. Also
$J_t\le3\|v\|^2+(2/d)\sum_i\|v-dw_i\|^2\le (363/2+4/\beta)\mathcal D/d$.
Dropping this sphere argument gives (1) with $a_d=d\beta/2$ whenever the same mixed estimate (2) holds with operator norm of each mixed potential block at most $\beta$.

Finally $\|Kf\|^2\le\|Au\|^2=k-tJ_t$. Hence
$$
 K B_d^{-1} K\preceq K+(a_d/t)(K-K^2).
$$
Congruence by $K^{-1}$ and inverse order give (1), without assuming commutation. Smooth approximation suffices. In particular at $t=0$ (3) gives $\langle f,B_d^{-1} f\rangle\le\|f\|^2+a_d J_0$ directly.

## 2. Price the six exterior means

Use $d=2$ and the six colors of OC245, indexed by direction and parity of the transverse coordinate sum. Write $B_C=X_{C^c}$ and define row operators $R,H$ by the quadratic forms
$$
 R(g)=\sum_C E\operatorname{Var}(g(X)\mid B_C),\qquad
 H(g)=\sum_C E\operatorname{Var}(g(X)\mid B_C,Z).
$$
Put $S_C=L_Cu$ and $f_C=I_X^* S_C$. Then $E[S_C\mid B_C,Z]=0$, $E[f_C\mid B_C]=0$, $\sum_C f_C=Kf$. For $t\ge0$,
$$
 \boxed{\quad
 \langle Kf,R^{-1}Kf\rangle\le\langle Kf,H^{-1}Kf\rangle
 \le\sum_C\|S_C\|^2\le k+(6+\sqrt{37})\beta J_t .\quad}          \tag{4}
$$
For the first two comparisons use $H\preceq R$ and pair against $g(X)$ after removing its six conditional means separately, then optimize over $g$. In fact $\langle h,R^{-1}h\rangle$ is the exact minimum of $\sum_C\|h_C\|^2$ over row splits $\sum_C h_C=h$ centered off their respective exteriors. Apply each exterior-complement projection to $R^{-1}h$ for the optimizer and use orthogonality to differences.

For the last inequality expand $\|S\|^2$ by (2) over distinct colors. The mixed derivative squares help. Each spatial face gives mixed Hessian blocks of norm at most $\beta$ by multilinearity of the real quaternion product with norm-one factors. Each link meets four such faces, three other links per face. Thus $\sum_C\|S_C\|^2\le\|S\|^2+12\beta\|v\|^2$. Before completing the square in (3), the time mixed term is at most $2\beta\|v\|\sqrt{2\sum_i\|w_i\|^2}$. The top eigenvalue of the matrix with diagonal $12,0$ and off-diagonal $1$ is $6+\sqrt{37}$.

At $t=0$ this prices the **original** exterior split for any $f$ and gives a signed lift of cost at most $\|f\|^2+(\beta-1/100)J_0$. At $t>0$ it prices the split for $Kf$. The lift can use both pins and every color coordinate. It bypasses OC245 (2)'s triangular representation and gives no upper on its more restrictive predictable cost $\mathcal A$. A positive expectation $k$ alone would not control $K^{-1}f$.

## 3. A uniform two-site comparison fails on the same links

Consider using [Jonathan Leake and Anqi Li, Theorem 3](https://arxiv.org/abs/2611.05228) on all individual links of the stationary triple, retaining the central row as six disjoint blocks. Read the [mirrored statement and proof](https://arxiv.cnoctave.top/pdf/2611.05228), pp. 4–5 and §§3.3–3.4, with [authorship](https://www.jleake.com/index.html) and arXiv abstract cross-checked. Connectedness requires that only constants are fixed by full random-scan Glauber dynamics. Positive density gives this here. The theorem requires a symmetric nonnegative matrix $M$ with zero diagonal and largest eigenvalue below one such that for **every** pair $i,j$ and pinning of all other sites the two-site random-scan gap is at least $(1-M_{ij})/2$. The proof bounds off-diagonal projection blocks by the entries of $M$, uses positivity of $I-M$ before compression, then takes a Schur complement for discarded sites. We test only this premise.

Take two central parallel links opposite each other on a spatial square. Set every transverse link of $X$ to identity. For direction 1 with bases $0,e_2$ the six other parallel links on the remaining incident spatial squares have bases $-e_2,\pm e_3$ and $2e_2,e_2\pm e_3$, all distinct. Since every transverse factor is identity, each square contributes exactly the dot product of parallel links. For each free link choose its three parallel neighbors and its two time neighbors as the five vertices of a regular pentagon on a great circle, summing to zero. All ten choices are independent assignments of coordinates. The common square contributes $x\cdot y$ and all other terms involving either free link cancel. The two outer Perron factors are fixed. The central spatial half weights combine to the full spatial weight. Thus the exact conditional law is proportional to $\exp(\beta x\cdot y)$. Both marginals are Haar and $E[y\mid x]=\rho x$ with $\rho=E[x\cdot y]$. The sum of matching real coordinates has random-scan eigenvalue $(1+\rho)/2$, so $M_{ij}\ge\rho$. The same holds for bounds demanded almost surely, since the Rayleigh quotient of the centered test is continuous and every neighborhood of the pins has positive probability.

In fact $\rho>1/4$ for $\beta\ge2$. It increases with $\beta$ by differentiation. At 2, for a Haar coordinate $z$, $E z^2=1/4$, $E[z\sinh(2z)]\ge1/2$ and $E\cosh(2z)\le1+(\cosh 2-1)/4<2$ by the power series. Each central link in this direction has four such neighbors. Testing $M$ on the indicator of those central links gives a Rayleigh quotient at least $4\rho>1$. Different pairs may use different pinnings. This rules out that uniform input before marginalization. It leaves open a signed estimate, an averaged estimate or a direct argument in the marginal.

## 4. Physical scale and a failed converse

For $t>0$ one has
$$
 k=\inf_w \{\|F-w\|^2+t^{-1}(\|\nabla_X w\|^2+d\|\nabla_Z w\|^2)\} .       \tag{5}
$$
The optimizer is $tu$. In particular $K_{2,t}\preceq K_{1,t}$. Average two copies $w(X,Y_i)$ of a bond trial on the same triple. The error and middle gradient decrease by Jensen and the two weighted end derivatives together cost exactly the original single end derivative. In fact the decrease in cost is half the sum of $E\operatorname{Var}(w\mid X)$ and $t^{-1} E\operatorname{Var}(\nabla_X w\mid X)$, taking the trace for vectors. This uses the conditional product, as in [Xavier Mak and James P. Hobert, Proposition 4.12](https://arxiv.org/pdf/2601.06745), pp. 18–19. We use the forward implication for three blocks in the positive-density setting. Conditional independence of the two pins given $X$ makes the two pin-refresh projections commute, since integrating their product laws in either order gives conditioning on $X$.

The moving-label trial of VC239b (2) at $\alpha=1/2$ already gives $k_{2,\beta/m}\le4m D_{1/2}$ for $m\ge1$ by (5), writing $k_{d,t}=\langle f,K_{d,t}f\rangle$. Its time gradients cost at most $4\alpha^2$ times its central gradient with these weights. Hence the order-$m$ comparison alone follows by switching scales. Equation (1) supplies the rational bound with its limiting constant and applies also to the larger one-bond response.

Take $m\to\infty$, $s/m\to\infty$, $\beta\asymp\log m$ as a running hypothesis. For **one** real slowest centered invariant eigenunit of ratio $r=e^{-E_{\min}}$, either $d$ at $t=\beta/m$ gives
$$
  \frac{k}{1-k}\le\frac{a_d+t}{dt}(e^{2E_{\min}}-1) .
$$
Consequently $\liminf k\ge c\in(0,1)$ suffices for $\liminf m E_{\min}\ge c/(1-c)$. If only tested on cutoffs with $E_{\min}\le1/m$, take the minimum with one. Denote the resulting bound by $b$. Then $\|P^{w+\lfloor m\rfloor}g\|^2\le e^{-2b+o(1)}\|P^w g\|^2$ uniformly for every integer wait $w\ge0$ and every centered invariant row $g$, by spectral calculus. This includes cylinder states represented on the row and requires the true slowest sector including hidden directions. Passage to the limit still needs a total unselected strongly continuous match identifying constants.

**Gaussian control.** In a scalar coordinate of [OC245 §4](color245.md) write $\sigma^2=r/[\beta(1-r^2)]$, $f=X/\sigma$. Conditional on $X$ the pins are normal with mean $rX$ and variance $r/\beta$. For the joint Gaussian precision $G$ and $D=\operatorname{diag}(1,d,\ldots,d)$ the linear subspace is invariant under $A$ with coefficient action $GD$. Inverting on that subspace gives
$$
 k=\sigma^{-2}(G+tD^{-1})^{-1}_{00}
  =\left[1+t\sigma^2\left(1+\frac{r^2}{1+tr/(d\beta)}\right)\right]^{-1},
 \qquad J_0=\sigma^2(1+r^2).
$$
Indeed $G_{00}=\sigma^{-2}+d\beta r$, $G_{0i}=-\beta$, $G_{ZZ}=(\beta/r)I$. At $mE\to g\ge0$, $k\to g/(1+g)$, attaining the limiting bound with the flat coefficient $d\beta/2$. At $E=1/m^2$ an extra invariant can survive. For a simple gapless vacuum take independent coordinates $1\le j\le m$ with $E_j=1/(mj)$. Fixed products of normalized Hermites give a countable completion with energies $\sum_j l_j/j$ for finite degree lists. Only constants are invariant. The vector with first-degree coefficients $2^{-j}$ has squared return $\sum_j 4^{-j} e^{-2u/j}$ at time $u$ and retention tending to one after late waits, since any fixed initial segment becomes negligible. The slowest cutoff response tends to zero. Testing only the first coordinate misses that collapse.

An edge test does not supply [GA30.5](activation30.md). For example $\lceil e^L\rceil$ independent oscillator copies of physical energy one keep the same slowest test and edge but at period $C\log L$ have log heat $-\lceil e^L\rceil\log(1-L^{-C})$. Conversely one hidden oscillator with physical energy $L^{-2}$ contributes only $O(\log L)$ there but fails the edge test. These comparisons impose no Wilson locality or multiplicity rule.

**A bounded response can survive an arbitrarily expensive inverse.** In the gapped scalar example $E=1/m$ attach a fresh circle mark $y$ to each row, independently given the scalar path. Give it density
$$
 \rho_\epsilon(y)[1+\delta\tanh(X/\sigma)h(y)],\qquad 0<\delta<1 .
$$
Take $h$ smooth, odd under a half-turn, bounded by one and equal to $\pm1$ on two opposite arcs. Let $\rho_\epsilon$ be a half-turn symmetric mixture of smooth bumps inside these arcs with weight $1-\epsilon$ and uniform density with weight $\epsilon$. The transfer factors through averaging the mark, hence its nonzero spectrum and slowest unit are unchanged. The mixed derivative still has norm $\beta$. Relative to independently attached marks of density $\rho_\epsilon$, the joint density ratio is at least $(1-\delta)^{d+1}$. Formula (5) retains that fraction of the unmarked response, since averaging independent marks can only lower the trial cost. Yet testing the inverse on $h(y)$ at the center gives
$$
 J_0\ge\frac{\langle F,h\rangle^2}{E|h'|^2}\gtrsim_\delta\epsilon^{-1}.
$$
Here $\langle F,h\rangle=\delta E[N\tanh N]\int h^2\rho_\epsilon$ for a standard normal $N$, while $h'$ vanishes on both bumps. Choosing $\epsilon=m^{-3}$ disproves necessity of $J_0=O(m/\beta)$ even for a gapped direction with this mixed derivative control. This is outside Wilson.

**The bounded test is sufficient only.** Keep the same gapped scalar transfer but attach $n=m^2$ conditionally independent fresh circle readings at each row, each of density $1+\delta\sin(y)\tanh(N/L)$ against uniform measure with $N=X/\sigma$ and $L=m^{1/4}$, taking integer $m$. Again all nonzero transfer ratios and the mixed derivative bound are unchanged. In (5) take the central reading
$$
 w=\frac{2L}{\delta n}\sum_{i=1}^n \sin y_i.
$$
Its conditional mean is $L\tanh(N/L)$, its conditional variance is at most $4L^2/(\delta^2n)$ and its squared gradient obeys the same bound. Since $|z-\tanh z|\le |z|^3/3$, the trial cost at $t=\beta/m$ is at most $15/(9L^4)+4(1+m/\beta)L^2/(\delta^2 n)$, tending to zero. This defeats necessity even for the bounded one-bond test in this enlarged class. The added readings do not have the Wilson action.

**Decision.** Seek a lower on (5) for $d=1$ first. For unit $F$ it suffices to bound $\|1_{[0,\eta\beta/m)}(A)F\|^2\le1-\eta$ with fixed $0<\eta<1$. Spectral calculus gives $k\ge\eta^2/(1+\eta)$. Test this compressed low spectrum before asking for a global Poincaré constant or the full inverse. If this direction fails, test whether low gradient cost is bought by redundant readings as in the last example. No such lower, GA30.5 upper, unselected matched vacuum or interacting construction has been obtained.

Main and open-PR searches for Wilson mixed Bochner, Wilson three-row inverse and Gibbs pin resolvent gave no matching construction. Compared VC239, VC239b, PB241, PC244, OC245 and GA30. [Finite diagnostics](split246.py) test the pinned geometry, the matrix comparison, scale constants and hidden modes. Same-family working material without independent or formal verification.
