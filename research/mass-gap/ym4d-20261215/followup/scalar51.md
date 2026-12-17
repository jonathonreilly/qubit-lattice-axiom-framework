# SC51. A scalar test with two different completions of a Wilson pair

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-scalar51. Same-family working argument using [DY50](dyad50.md), [EX50](ext50.md) and [NE49](noise49.md). No empirical premise or independent review.

The scalar test below uses a **probability** under the projected thermal law, without prefix or squared-score weights. Given its history, draw one completion from the stationary posterior and one from the thermal posterior. The stationary posterior supplies the density in a one-dimensional integral. A second test uses the remaining scalar interaction directly. A probability strictly above $1/2$ would suffice for projected heat below two. The Wilson probability lower bound is open.

## 1. Which law pays for the last scalar

Use isotropic four-dimensional pure Wilson SU(2), half trace and probability Haar, even periodic spatial side $n\ge4$, $N=3n^3$ links, $\beta\ge2$, stationary time first. Use the true Perron top. As in [DR49 §1](drift49.md), the consecutive raw pair $V=(X,X')$ has density
$$
 q(dx,dx')=c\,h_0(x)h_0(x')e^{\beta x\cdot x'}dx\,dx'
$$
in unit quaternion coordinates. Here $h_0$ is the half-spatial factor times the unit Perron function, $\pi$ is the one-end law and $P_0$ is the raw Markov operator. Let $R$ be its restriction to gauge invariance, flat neutrality and **exact zero spatial momentum**, extended by zero. At odd $j=2s+1\ge3$ write
$$
 B_i=\operatorname{Tr}R^i,\quad B=B_j,\quad h=\log B,\quad
 \Delta=\log(B_{j-1}/B),\quad f_y(x)=R^s(x,y),\quad
 a=f_y(X),\quad b=f_y(X'),\quad dQ=ab\,dq\,d\pi(y)/B .
$$
The kernel is relative to $\pi$. Thus $E_q a=1$ for each $y$, and integration against $q\,d\pi(y)$ gives $B$ for $ab$ and $B_{j-1}$ for $a^2$ by $R^sP_0R^s=R^j$ and symmetry.

For each $y$ use [EX50 (1)](ext50.md) on $S=X+X'$ with initial precision $\beta I$, prior **$q$** and score **$a$**. Start with $H=\beta I$. While rank exceeds one, take a measurable unit $c$ in its range perpendicular to $\operatorname{Cov}_q(S,a\mid\text{past})$, read $\sqrt{d}\,c\cdot S+G$ and subtract $dcc^T$ from $H$, with $d=\min\{b_0,1/(c^TH^\dagger c)\}$ and fresh standard Gaussian $G$. Denote this history by $T$, the remaining precision by $\gamma uu^T$, $|u|=1$, and put $d_x=\sqrt\gamma\,u\cdot x$. Finish with $Z_1=d_X+d_{X'}+G_*$. Apply the *same* rule under either input law, with $y$ a fixed column parameter. This need not predict an unseen $y$.

Write $q_T$ for the conditional pair law from $q$ and
$$
 a_T=E_{q_T}a,\quad M_T=E_{q_T}ab,\qquad Q_{y,T}=ab\,q_T/M_T .
$$
Both pair laws are exchangeable. The marginal of $(y,T)$ under $Q$ is $M_T\pi(dy)q(dT\mid y)/B$, with the last kernel denoting the history law run on raw $q$. For $0<\epsilon\le1$, take $b_0=c_0\epsilon/(\beta N^3)$ with small absolute $c_0$. Then
$$
 \boxed{\qquad E_Q\frac{a_T^2}{M_T}\le \frac{e^\epsilon}{B}.\qquad}              \tag{1}
$$

Indeed at a step let $D$ be the current raw pair posterior and $D'$ its tilt by $a/E_Da$. They have the same mean of $c\cdot S$. Subtract it and call the residual $A$, so $|A|\le4\sqrt N$. Relative to centered unit noise, the density under $D$ is at least $e^{-8dN}$ by Jensen. For the difference of densities the squared integral against that noise is
$$
 \iint e^{d A(v) A(w)}\,(D'-D)(dv)(D'-D)(dw)\le C d^2 N^2 ,
$$
by the Gaussian integral and cancellation of the constant and linear terms. Thus the conditional second moment of the ratio of the new to the old $a_T$ under the raw observation is at most $e^{Cd^2N^2}$. Compensating its square by the product of these bounds gives a supermartingale. Since $\sum d^2\le4\beta N b_0$ pathwise and $a_{\varnothing}=1$, this gives $E_q a_T^2\le e^\epsilon$ for every column. Integrate to obtain (1). Positivity and the rank drop at the second threshold follow by conjugating with $H^{-1/2}$ on its range. There are at most $4N+4\beta N/b_0$ steps, with no bound here on exact posterior integration. This multiplicative estimate avoids any factor $B_{j-1}$ at preparation.

## 2. Two possible readings after that history

For each reading denote its raw and thermal conditional laws by $\mu,\nu$ and put $F=\sqrt{d\nu/d\mu}$, $A=\int F\,d\mu$. In both cases $A^2\le a_T^2/M_T$. Choose the type using only $(y,T)$, for instance to maximize the conditional probability defined below.

**First endpoint.** Take the $X$ marginal on both laws. With $v(x)=E_{q_T}[b\mid X=x]$ one has $F(x)=\sqrt{f_y(x)v(x)/M_T}$. The affinity assertion follows by arithmetic-geometric mean and exchange. The cost
$$
 I=\iint(F(x)-F(x'))^2\,q_T(dx,dx')\quad\text{satisfies}\quad E_Q I\le4\Delta.  \tag{2}
$$
In fact $F(X)^2q_T$ has the first marginal of $Q_{y,T}$ and retains the raw conditional second endpoint. The divergence from $Q_{y,T}$ to this law averages to
$$
 E_Q\log(b/v(X))=E_Q\log(a/v(X))
 \le\log E_Q[a/v(X)]=\Delta ,
$$
since the $b$ integrates to $v(X)$ at fixed $X,y,T$ before undoing the observation. The squared distance of square roots is bounded by divergence by $-\log t\ge1-t$. Insert $\sqrt{ab/M_T}$ between the two terms in (2) and use exchange.

This reading also has a scalar comparison. The likelihood through $T$ contributes a linear tilt in $S$ and quadratic $-S^T(\beta I-\gamma uu^T)S/2$. Thus for a positive one-end probability $\rho$ obtained by absorbing the linear tilt and $e^{d_x^2}$ into $h_0$,
$$
 q_T(dx,dx')=k(x,x')\rho(dx)\rho(dx')/Z,\qquad
 k=e^{-(d_x-d_{x'})^2/2},\quad l(x)=\int k(x,x')\rho(dx'),\quad Z=\int l\,d\rho .
$$
Consequently the density relative to $\mu^2$ is $J(x,x')=Zk(x,x')/[l(x)l(x')]\ge k(x,x')$. Indeed $l(x)^2\le Z$ by Cauchy applied to $e^{iG d_x}$ and $\int e^{iG d_y}\rho(dy)$ for standard real $G$. Keep $J$ if available.

**Noisy scalar.** At fixed history draw $t$ uniformly on $[1/2,1]$ and use $Z_t=d_X+d_{X'}+\sqrt t G_*$ under each law, with the same $t$ in the two distributions. Write their densities $\mu_t,\nu_t$ and $F_t=\sqrt{\nu_t/\mu_t}$. Here
$$
 I_t=\int (F_t')^2\mu_t,\qquad E_{Q,t} I_t\le2\Delta .                         \tag{3}
$$
At $t=1$ the remaining quadratic cancels, hence $X,X'$ are conditionally iid under $q$ given $(y,T,Z_1)$. With $g=E_q[a\mid y,T,Z_1]$ the density ratio is $g^2/M_T$, so $A_1=a_T/\sqrt{M_T}$. Adding Gaussian noise increases affinity by Cauchy, giving $A_t\le A_1$.

The divergence lost from the pair to $Z_1$ given $y,T$ averages to
$$
 E_Q\log(ab/g^2)\le2\log E_Q[a/g]=2\Delta ,
$$
using exchange, conditional independence and $E_q[b\mid y,T,Z_1]=g$. For fixed $(y,T)$ the heat equations for each density and integration by parts give
$$
 -\partial_t D(\nu_t\Vert\mu_t)
 =\tfrac12\int\nu_t |(\log(\nu_t/\mu_t))'|^2=2I_t .
$$
Indeed substituting $\partial_t p=p''/2$ gives after parts the two terms $-\int\nu_t'(\log(\nu_t/\mu_t))'/2$ and $\int(\nu_t/\mu_t)'\mu_t'/2$. At fixed cutoff all shifts are bounded and the likelihood ratio is bounded above and below by positive constants, with Gaussian tails times polynomial bounds for the differentiated integrands on this time interval. By data processing $D(\nu_{1/2}\Vert\mu_{1/2})\le D(Q_{y,T}\Vert q_T)$. Integration gives (3). The stronger scalar read at $t<1$ uses no conditional independence there. It is only a comparison within the divergence lost at $1$.

## 3. The probability test

Draw $(y,T)$ from $Q$, choose a type as above, then draw **independent** $x\sim\mu$, $z\sim\nu$ given those data and $t$ when used. For any $K>0$ count a success by the following rule.

* First endpoint. Require $J(x,z)\ge 1/K$. When $K\ge1$ it suffices to have $|d_x-d_z|\le\sqrt{2\log K}$.
* Noisy scalar. Put $r_x(z)=|\int_x^z du/\mu_t(u)|$, and let $p_x(z)$ be the raw mass above $z$ if $z>x$ and below $z$ if $z<x$. Require
$$
                   \min\{1/B,p_x(z)\}\,r_x(z)\le K .
$$
Take success at equality of the two readings in the scalar test.

With $p$ the probability of success,
$$
 \boxed{\qquad p\le e^\epsilon/B + C\sqrt{K\Delta}.\qquad}                     \tag{4}
$$
No test of the ratio $F$ itself occurs in the event. To prove (4), split $1=F(x)/F(z)+(1-F(x)/F(z))$. The first term integrated on the event costs at most $A^2$ by independence, so (1) applies. For the first endpoint the remaining term costs at most $\sqrt{K I}$ by Cauchy, changing both endpoints to $\mu$ for the squared difference and using $J$ on the event.

For the noisy scalar, first count the part with $p_x(z)r_x(z)\le K$. For each fixed $x$ the restriction of $\mu_t$ to these good endpoints on the right has tail above any $u>x$ bounded by $K/r_x(u)$. This follows by taking the first good point at or above $u$, or a sequence tending to its infimum. The reflected statement holds on the left. Thus the integral of $(F_t(z)-F_t(x))^2$ against this restriction on both sides is at most $4K I_t$. In detail, for $z>x$ Cauchy gives the pointwise bound
$$
 2\sqrt{r_x(z)}\int_x^z (F_t')^2\mu_t\sqrt{r_x}.
$$
Integrating $\sqrt{r_x}$ against the restricted right tail from $u$ up costs at most $2K/\sqrt{r_x(u)}$ by parts. Interchange integrals and reflect. Another Cauchy gives $2\sqrt{K I_t}$ for the remaining ratio term on this part. On the other part use $r_x(z)\le BK$, hence $|F_t(z)-F_t(x)|\le\sqrt{BK I_t}$. Integration of $1/F_t(z)$ against $\nu_t$ costs $A_t$. Finally use (1)–(3) and Cauchy, including $E_{Q,t} A_t^2\le e^\epsilon/B$. Selection by history can only decrease each nonnegative cost from the corresponding unconditional bound. This proves (4).

Take $K=C_0 m/(1+h)$, $\epsilon=1/m$ for $m\ge2$. Use the full trajectory inputs of [NE49 (6)](noise49.md), including dyadic $m=1/a_{\rm lat}$ tending to infinity, $L=n/m$, $n/m^2\to\infty$, common polynomial $\beta_m$ at the [MC35 §4](matching35.md) calibration and even $j_*$ with $j_*/m\sim C_*\log L$. Suppose $p\ge\eta>0$ on a fixed positive fraction of the odd periods $3\le j<j_*$ with fixed $C_0$. At each such period either $h\le H$ for any fixed $H>\log(1/\eta)$, or $h\le C_1 m\Delta$ for a uniform $C_1$ depending also on $H$. This follows by the strict slack in (4) at $H$. Monotonicity and iteration from $\log B_2\lesssim N\log(2+\beta)$ give
$$
             \log B_{j_*}\le\max\{H,L^{6-c C_*+o(1)}\}.
$$
One still needs a sufficiently large **feasible** $C_*$. If $\eta>1/2$ choose $H<\log2$. Then $B_{j_*}$ stays strictly below two and the excited projected ratios at this period are bounded away from one. Under the other matching and reconstruction hypotheses of [ZM49 §2](zero49.md) this would imply a simple vacuum and a contraction factor at most $e^{-3\tau/C_*}$ over every physical $\tau>0$ after every wait on the matched vacuum complement. For smaller $\eta$ the bound on heat alone leaves the splitting test open. One can test with an upper bound for $B$ by using the smaller $K$ and retaining only the directed-tail condition or the first endpoint. The population probability requires exact integrations, with no sampling complexity assertion.

## 4. Controls and method sources

For the stationary unit Gaussian pair of [DY50 §4](dyad50.md), $r=e^{-E/m}$, $\beta=r/(1-r^2)$, there is no preparation. The raw scalar variance is $(1+r)/(1-r)-1+t$ and the unconditional thermal variance is $(1+r)(1+r^j)/[(1-r)(1-r^j)]-1+t$. For fixed $E>0$ and $j/m$ bounded below they are comparable to $m$. With probability arbitrarily close to one, both readings lie in a fixed multiple of $[-\sqrt m,\sqrt m]$, using the thermal marginal after averaging $y$. The raw density there is at least $c/\sqrt m$. Thus $r_x(z)\le C m$ and $h=-\log(1-r^j)$ is bounded, so a fixed $C_0$ suffices. For $E=2\pi/L$ and $j/m\asymp\log L$, $B\to\infty$ while $m\Delta=O(1/\log L)$, so (4) forces $p\to0$. These Gaussian tests use the same cancellation and finite Gaussian integrals directly. For the unbounded shifts, the conditional scalar laws at each $y$ are Gaussian with strictly positive variances and the same parts calculation holds by their tails.

For a reversible two-state sign with stationary masses $w,1-w$ and physical energy $E$ take transition $rI+(1-r)\mathbf1\pi$, $r=e^{-E/m}$. Its positive symmetric pair has the crossing form on $\{\pm1\}$ with $4\beta=\log(q_{++}q_{--}/q_{+-}^2)$. There is no preparation. The first endpoint has $J=1-r$ across signs and $J\ge1$ within a sign. Thus for fixed $E>0$, $j/m$ bounded below and large enough fixed $C_0$, it passes everywhere even for vanishing $w$. At $E=e^{-L^2}$ and $j/m\asymp\log L$, $B=1+r^j\to2$, $m\Delta\to0$. Only equal signs pass this reading and their probability is
$$
       \sum_{i=\pm}\pi_i\,[\pi_i+(1-\pi_i)r^j]/B\to 1/2 .
$$
Here the thermal one-end marginal follows by closing the circle. The convergence is uniform over $0<w<1$. Equation (4) also bounds the other reading by $1/2+o(1)$. Hence a non-strict threshold misses both a surviving invariant sign at fixed weight and a heat level invisible to bounded stationary tests at vanishing weight. An exactly static sign is the singular limit, without a finite positive crossing. None of these comparisons asserts such a sector in Wilson theory.

* Bo’az Klartag and Or Ordentlich, [The strong data processing inequality under the heat flow](https://arxiv.org/pdf/2406.03427#page=7), Proposition 1.5 (32)–(33), [§4, Lemma 4.1 and its parts calculation](https://arxiv.org/pdf/2406.03427#page=19). We use first differentiation only and prove it for the scalar laws here. No log-concavity, second derivative conjecture or Wilson functional inequality is imported.
* Franck Barthe and Cyril Roberto, [Studia Math. 159 (2003), p. 483, (5)](https://www.impan.pl/shop/publication/transaction/download/product/89465#page=3), on Benjamin Muckenhoupt's two-measure Hardy bound. The restriction above is on the measure of endpoints, keeping the *whole path* in the derivative integral. Yury Polyanskiy and Yihong Wu, [§2.3 and Proposition 7](https://people.lids.mit.edu/yp/homepage/data/contraction.pdf#page=14), compare translated-noise laws through couplings. Here the two completions are independent for the affinity term. Reusing the thermal completion for both draws changes the raw marginal and can violate (4).
* Default-branch and open-PR searches for “Wilson Gaussian mixture”, “Wilson reverse Poincare” and “Wilson stochastic localization” gave no matches. See also the [previous search](sources50.md). [Finite diagnostic](scalar51.py) · [output](SCALAR51.txt). Run `python3 scalar51.py`. Sign probabilities and the likelihood normalization use exact fractions. The energy and divergence tests use floats with absolute allowance $10^{-12}$. Scalar checks use trapezoids on $[-14,14]$ at two spacings and a central difference of step $10^{-4}$, with no certified quadrature error. These are finite checks only. Next bound the probability in (4) from below on the projected Wilson circle, retaining the stationary posterior even when the second input is highly tilted. No such lower, continuum construction or physical gap has been proved.
