# TN51. Entropy of a component label and separation of stationary Wilson slices

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor51. Same-family exploratory argument from [the handoff](sources50.md). A common label in (2) may retain logarithmically many bits. The independent tests in (6) and (6a) can disregard entire components of vanishing **stationary** mass. Neither of the two required Wilson estimates is established.

Use ordinary four-dimensional isotropic pure Wilson SU(2), probability Haar, half trace, even periodic spatial side $n$, stationary time first, dyadic $m=1/a\to\infty$, $n/m^2\to\infty$, $L=n/m$. Keep the unshifted positive [MC35 §4](matching35.md) coupling on every period and box, its packet, bridge, shifts and calibration hypotheses. Use the stationary law $\pi$, the consecutive **raw** pair $q=\pi P_0$ with its true Perron normalization, and the physical transfer $R$ in stationary coordinates divided by its true top. Put $K_i=P\Pi_0R^i$ for the commuting spatial mean and flat-neutral projection, $B_i=\operatorname{Tr}K_i$. Let $j_*$ be even with $j_*/m\sim C_*\log L$, $0<C_*<\infty$. Use the same record
$$
 V=(X,X'),\quad Z=\sqrt\beta(X+X'),\quad W_t=Z+G_t
$$
under two different input laws, with independent standard Euclidean Brownian noise in the $4N$ real coordinates of $N=3n^3$ quaternion links.

## 1. A static upper for projected heat

For odd $j=2s+1\ge3$ put $h_j=\log B_j$, $\Delta_j=h_{j-1}-h_j$. Under the tilted law
$$
 Q(dV,dy)=K_s(X,y)K_s(X',y)\,dq\,d\pi(y)/B_j
$$
use any standard Borel label $D$ sampled from $V$ alone, with independent randomization. It can be constant. For the law $\mu_d$ of $W_\tau$ given $D=d$ under $Q$, $0\le\tau<1$, suppose
$$
 \operatorname{Ent}_{\mu_d}(f^2)
 \le 2 A_d E_{\mu_d}|\nabla f|^2 + b_d E_{\mu_d} f^2,\qquad
 \operatorname{Ent}_\mu u=E_\mu[u\log(u/E_\mu u)].                     \tag{1}
$$
Use measurable nonnegative finite constants for almost every component and smooth bounded tests with bounded derivatives. For $\tau=0$ these are ambient gradients, even on singular supports. Interpret all component suprema as essential suprema. Use $p$ for the law of $D$, and $J_d(t)=I_Q(Y;W_t\mid D=d)$. Then
$$
 \boxed{\begin{aligned}
 h_j&\le I_Q(Y;D)+E_Q b_D+
           \int \frac{A_d}{1-\tau}[J_d(\tau)-J_d(1)]\,p(dd)\\
 &\le I_Q(Y;D)+E_Q b_D+\frac{2\sup_d A_d}{1-\tau}\Delta_j .
 \end{aligned}}                                                       \tag{2}
$$
In particular a discrete label costs at most its entropy, and a continuous label independent of $Y$ is free. No reciprocal of its mass is needed.

**Proof.** By [DY50 §1](dyad50.md) and [NE49 §1](noise49.md),
$I_Q(Y;W_1)\ge h_j$ and $I_Q(Y;V\mid W_1)\le 2\Delta_j$. The underlying factorization comes from the crossing $\exp(\beta X\cdot X')$ cancelled by the unit-noise likelihood. Under $q$ the two slices are conditionally iid given $W_1$. The tilted $W_1,Y$ amplitude is $E_q[K_s(X,y)\mid W_1]/\sqrt{B_j}$, whose squared operator norm is $1/B_j$ by composition. Its affinity against the product of its own marginals is therefore at most $1/\sqrt{B_j}$, yielding the first bound by Jensen. The raw observation pair has no projected closure inserted on its short step.

For $t>\tau$, convolution adds $t-\tau$ to the gradient constant in (1) while preserving $b_d$. Indeed split entropy on the product of $\mu_d$ and the independent Gaussian noise. Use (1) on the root mean square in the Gaussian variable, whose squared derivative is bounded by the Gaussian mean squared derivative by Cauchy. The remaining conditional Gaussian entropy costs $2(t-\tau)$ times that mean gradient square by Gaussian log-Sobolev. Approximate zeros by adding a positive constant inside the square root.

In each cell both the conditional density $p$ given $y$ and the unconditional density $u$ evolve by half the Laplacian. Differentiating $\int p\log(p/u)$ and integrating by parts gives $-\tfrac12\int p|\nabla\log(p/u)|^2$. At fixed cutoff both are Gaussian convolutions of measures on the same bounded ball, with Gaussian tails and scores growing at most linearly away from $t=0$. The $y$ likelihood ratios are bounded above and below at fixed cutoff by positivity and compactness of the original kernels, also after conditioning on a label drawn from $V$. Apply the convolution bound to $\sqrt{p/u}$ and average over the cell law of $y$. This gives
$$
 J_d(t)-b_d\le -(A_d+t-\tau)J'_d(t).
$$
Thus $(A_d+t-\tau)(J_d(t)-b_d)$ decreases. At the left endpoint upper bound $J_d(\tau+)$ by $J_d(\tau)$ by data processing. This proves the first line of (2) by adding the label once. For the second,
$$
 \int [J_d(\tau)-J_d(1)]\,p(dd)
 = I_Q(Y;W_\tau\mid D,W_1)\le I_Q(Y;V\mid W_1)\le 2\Delta_j .
$$
Here future Brownian increments are independent and $(D,W_\tau,W_1)$ is conditionally independent of $Y$ given $V$. Selecting a label after inspecting $Y$ would invalidate this step.

This is the relative-entropy heat-flow calculation of Klartag and Ordentlich [pp. 25–26, proof of the upper inequality (40)](https://arxiv.org/pdf/2406.03427#page=25), with a defect, separately conditioned input laws and the true Wilson terminal loss. See also their (13) and the Gaussian constant on p. 4. No log-concavity or lower contraction statement is used.

**Common gauge choices are free.** Let $r(V)$ be any measurable choice from the compact group generated by simultaneous vertex gauges, common flat signs and common spatial translations on the pair. For example gauge a spatial tree of $X$ to identity, making exactly the same rotations on $X'$. Use fresh independent Haar $H$ on this group, replace $V$ by $HV$ and mark $D=Hr(V)^{-1}$. The replacement leaves the joint law with $Y$ unchanged, since $q$ is invariant and the two projected columns are separately invariant on each orbit. Given $HV$, the law of $Y$ depends only on the orbit, so $D$ is still a permissible randomized label. Meanwhile $D$ is independent of the original $(V,Y)$ and $HV=D r(V)V$. Consequently conditional on $D$ the law of the noisy sum is just a fixed rotation of that from $r(V)V$. One can use (1) directly on this representative law, with additional discrete labels at their own cost. The same identity allows selection of a representative depending on both raw slices. It does not allow separate frame changes on the two slices. All noise coordinates remain present. For independent full replicas, component information and defects add for product choices by the chain rule and entropy decomposition, and the largest gradient constant suffices. Repeating a single observed label does not multiply its information.

**Rate.** If $I_Q(Y;D)+E_Q b_D\le b_*\log L$ and $2\sup A_d/(1-\tau)\le C m$ at $k$ odd steps below $j_*$, then
$$
 h_{j_*}\le b_*\log L + h_2(1+1/(Cm))^{-k}.                         \tag{3}
$$
Iterate on the positive part above the floor, using monotonicity elsewhere. The polynomial coupling and initial bound of [NE49 (6)](noise49.md) give $h_2\le L^{6+o(1)}$. Thus $k\ge\theta j_*$ and $\theta C_*/C>6$ suffice for polynomial $B_{j_*}$. One needs a feasible common $C_*$. A fixed $\tau=1/2$ suffices. This gives an alternative to the product acceptance in [TN50](ten50.md) by a conditional input on a family of shorter periods, without requiring a splitting of every rare level.

## 2. A shorter displacement and the actual stationary prediction

Now assume only $\log B_{j_*}=O(\log L)$ in addition to the cutoff conventions. Write
$$
 V_* = L^2/\log L,\quad Y_0=\bar F,
$$
where $\bar F$ averages **all** spatial translates of a real gauge-invariant mark $|F|\le1$ supported in $[0,d]\times[-d,d]^3$ with $d$ even, $d\asymp m$. Let $U_0$ shift time one step. We use the **two-step** separation between the slabs, even though the heat price is still at $j_*$. Uniformly at fixed support and aspect bounds,
$$
 E_{\rm stationary}\exp(cV_* |Y_0-U_0^{d+2}Y_0|)\le e^{C L}.          \tag{4}
$$

For details use [CR50 §2](crit50.md) with $j_*$ for the short spatial side and [PC47 (4)](rpcritic47.md) on its actual ordinary rectangle. For a plane mean of the $r\times r$ grid, $r\asymp L$ and even pitch $8d$, its absolute change $X_i$ at $d+2$ has tail $\le C\mathcal D e^{-cru}$ at height $u$ with $\mathcal D=Z_n(2n,6j_*,2n)^2/Z_{2n}(2n,6j_*,2n)$ in the ordinary normalized heats. Indeed compare the endpoints to time $12d$, using two even strides in $[8d,16d]$ on the even part and the two odd endpoint estimates. Hence $E e^{2\lambda X_i}\le C\mathcal D$ for $\lambda=c_0L$ sufficiently small. There is no telescoping through a logarithmic number of strides.

Take $8dr\le n/4$ and use the grid also in the remaining spatial axis. Split that axis modulo $\lceil4j_* /(8d)\rceil$, giving classes of size $M\asymp L/\log L$ at spacing at least $4j_*$. As in [RP47 (4),(6),(7)](rect47.md), or the positive insertion in [PER51 (4)](period51.md), on the rectangle with periods $(2n,2n,n,2n)$
$$
 E e^{\lambda\sum_{i\ {\rm in\ class}} X_i}
 \le Z_{j_*}(2n,2n,2n)
       [C\mathcal D Z_{6j_*}(2n,2n,2n)]^{M/2}\le e^{CL}.
$$
The width-$j_*$ insertions with two $j_*$ pads use one empty gap in trace norm. Bound each squared Hilbert–Schmidt norm by reflecting the insertion then applying Cauchy to the two exponentials on that short circle. The two heat prices cost $O(\log L)$ in log per factor since the original ordinary heat is $\le8 n^3 B_{j_*}$. No independent planes are assumed. A cube change by $u$ forces a class sum at least $Mu$. Markov, the class count and the stationary enlargement of RP47 (6) give tail $\exp(CL-cV_*u)$, with the fixed root $1/32$ absorbed. Integrate with a smaller $c$ and use Jensen over all translated cubes to get (4).

Let $a(x)$ be the final-slice prediction of $Y_0$, $g(x)$ the initial one, and $b=P_0 g$. Conditioning at the final slice and the **next** raw slice gives
$E_q e^{cV_*|a(X)-b(X')|}\le e^{CL}$ by (4) and Jensen. Since $X,X'$ are iid given $W_1$ under $q$, the same holds with $b(X')$ replaced by $f(W_1)=E_q[b(X')\mid W_1]$.

Fix $0\le\tau<1$, say $\tau=1/2$. Write $s=(V,w)$ with $w=W_\tau$, and use $\rho$ for this joint stationary law. Define
$$
 D(s)=\log E_G\exp(cV_*|a(X)-f(w+\sqrt{1-\tau}\,G)|),
 \qquad E_\rho e^{D}\le e^{CL}.
$$
Here $G$ is a fresh standard normal. Versions can be chosen measurably, and $D$ here is unrelated to the component label. For **any** two states use the same comparison normal about $(w+w')/2$, with covariance $(1-\tau)I$, in the two log moments. The entropy inequality $\log E e^u\ge E_\nu u-D_{\rm KL}(\nu\Vert{\rm law})$ follows from Jensen. Add, then use the triangle inequality to obtain
$$
 \boxed{\quad cV_*|a(X)-a(\widetilde X)|
 \le D(s)+D(s')+\frac{|w-w'|^2}{4(1-\tau)}.\quad}                  \tag{5}
$$
The two shifted Gaussian costs are each $|w-w'|^2/[8(1-\tau)]$. The entropy bound is available at each state before choosing a pair, with no independent-sampling requirement on the choice. One can minimize the square distance over simultaneous vertex gauges, flat twists and translations of either noisy record. The raw pair and observation transform together by an orthogonal map, the spatially averaged predictions are invariant, and $f$ can be symmetrized. This gives the same $D$.

## 3. A static test with no thermal rare-state exclusion

For a probability $\mu$, let $\operatorname{sep}_\epsilon(\mu)$ be the supremum of distances between two Borel sets of $\mu$-mass at least $\epsilon$, using infimum distance between sets. Take $\rho_w$ the $W_\tau$ marginal in §2. A sufficient estimate for a simple matched vacuum, in addition to the polynomial heat bound, is
$$
 \boxed{\qquad\forall\,0<\epsilon<1/2,\qquad
 \liminf_m \frac{\operatorname{sep}_\epsilon(\rho_w)}{\sqrt{V_*}}=0.\qquad}   \tag{6}
$$
This concerns **one** consecutive pair even at $\tau=0$. At $\tau>0$ only a noisy sum of the two is tested. The orbit distance of (5) suffices on invariant sets. Equivalently for that test one may use any common gauge choice from §1 before adding isotropic noise, since invariant sets have unchanged probabilities.

Indeed outside mass $e^{-L}$ one has $D\le(C+1)L$. Take the lower and upper $2\epsilon$ tails of $a(X)$, including ties, with $\epsilon<1/4$. Each tail still has mass at least $\epsilon$ among those good states. Project onto $w$, taking compact subsets of the good tails first by regularity. By (5) their quantile difference is at most
$$
 (c V_*)^{-1}\left[2(C+1)L+
    \operatorname{sep}_\epsilon(\rho_w)^2/(4(1-\tau))\right].
$$
One may saturate projected sets by the compact symmetries. Since predictions have modulus at most one, (6) gives $\liminf\operatorname{Var}_\pi a=0$ by sending $\epsilon$ to zero. Apply this to the time reverse of the mark to obtain the initial prediction bound $\liminf\|Pg_0-\pi g_0\|^2=0$, $g_0$ the original unaveraged prediction.

Under the positive-time Gram matching, strong continuity and local generation with the constant of [CR50 §1](crit50.md), [ZM49 (1)](zero49.md) removes the nonzero lattice momentum at physical delay $L^2$ and [ZC46 (1)](zcritic46.md) identifies the return there with the full limiting zero atom. Indeed $1+\log Z_{n/2}=O(\log L)$. The centered projected return is bounded by the variance just tested, so its lower limit suffices. Density gives simplicity, and [RR46 (1)–(2)](rows46.md) on the same completion gives
$$
 \|e^{-(u+t)\mathcal H}v\|\le e^{-3t/C_*}\|e^{-u\mathcal H}v\|
 \quad(v\perp1,\ u\ge0,\ t>0).
$$
The finite-cutoff estimates are absolute. The positive calibration must survive on this same nontrivial physical completion. Neither that construction nor group generality follows.

### A weaker variance requirement from the quadratic comparison

The same-family reader critictn51 supplied the following improvement. It can replace (6). Use the upper local slope $\operatorname{lip} f(w)=\limsup_{z\to w}|f(z)-f(w)|/|z-w|$ on the ambient Euclidean space. Suppose for each fixed $\epsilon>0$ the stationary law satisfies
$$
 \operatorname{Var}_{\rho_w} f
 \le P_\epsilon E_{\rho_w}(\operatorname{lip} f)^2
          +\epsilon\operatorname{osc}(f)^2,\qquad
 \liminf_m\frac{P_\epsilon}{L^3/(\log L)^2}=0                         \tag{6a}
$$
for bounded invariant Lipschitz functions. The constant can depend on the cutoff and may be infinite off the chosen subsequence. No control on arbitrary normalized indicators of arbitrarily rare sets is imposed.

Put $A(s)=cV_*a(X)$, $\alpha=1/[4(1-\tau)]$, and
$$
 H(w)=\inf_{s'}\{A(s')+D(s')+2\alpha |w-w'|^2\}.
$$
Take all states with the chosen versions, respecting $w=Z$ at $\tau=0$. The infimum is upper semicontinuous and invariant. On each such state $s$, (5) gives
$$
 |H(w)-A(s)|\le D(s),\qquad
 \operatorname{lip} H(w)\le4\sqrt{2\alpha D(s)}.
$$
Indeed any $\eta$-minimizer pays $\alpha |w-w'|^2\le 2D(s)+\eta$ after reserving half the quadratic cost to apply (5). For the upper increment at $z\to w$ use that competitor with $\eta=o(|z-w|)$. For the reverse use an $\eta$-minimizer at $z$. Its distance to $z$ stays bounded by the preceding upper bound on $H(z)$ and $A\ge-cV_*$. Thus it is an $o(1)$-minimizer at $w$, so the same distance bound applies in the limit. Expanding the quadratic costs proves the local slope assertion. Clip $H$ to $[-cV_*,cV_*]$. This only improves the approximation and local slope and gives a globally Lipschitz function since the clipped quadratics individually have a common finite Lipschitz bound.

Now $E D\le CL$ and $E D^2=O(L^2)$ by the exponential bound. Applying (6a) to the clipped function shows
$$
 \operatorname{Var}_\pi a
   \le C_\tau\left(\frac{L^2+P_\epsilon L}{V_*^2}+\epsilon\right).       \tag{6b}
$$
This gives simplicity by the same limit argument. The improvement over applying an ordinary variance inequality to set distances is a factor $V_*/L$ in the allowed variance constant. A single hidden binary coordinate of arbitrarily small stationary mass can have an enormous ordinary Poincaré constant even when its contribution lies inside the oscillation term.

**One-slice option.** The true row is $P_0(x,du)=h_0(u)e^{\beta x\cdot u-\Lambda(x)}du$ by [DY50 §1](dyad50.md), with $\Lambda(z)=\log\int h_0(u)e^{\beta z\cdot u}du$ defined also off the spheres. Put $M(x)=E_{P_0(x,\cdot)}U$. Instead of $w$ one can use
$w(x)=\sqrt\beta(\lambda x+\lambda^{-1}M(x))$
for any $\lambda>0$. Indeed use $D(x)=\log E_{P_0(x,\cdot)}e^{cV_*|a(x)-b(U)|}$, which still has $E_\pi e^D\le e^{CL}$. The direct comparison with the two native rows would cost their sum of directed divergences $\beta(x-y)\cdot(M(x)-M(y))$. The same reader suggested using the single row at $(x+y)/2$ instead. Its combined relative entropy cost is
$$
 \Lambda(x)+\Lambda(y)-2\Lambda((x+y)/2)
 \le \tfrac12\beta (x-y)\cdot(M(x)-M(y))
 \le |w(x)-w(y)|^2/8.
$$
Use the two supporting planes of the convex log partition and the nonnegative square of the difference of the rescaled increments. Therefore (5) and (6a)–(6b) hold for this pushforward of $\pi$ with $\alpha=1/8$. The record is equivariant. This option needs the true conditional mean. It supplies no bound on its sensitivity to a changed slice.

### Paths and the cost of shared copies

More generally couple independent stationary starts and ends of law $\rho$ by a chain $s_0,\ldots,s_r$ with arbitrary dependence in between. Summing (5) and using the entropy inequality on each vertex gives
$$
 cV_* E|a(X_0)-a(X_r)|
 \le 2(r+1)CL+2\sum_i D_{\rm KL}({\rm law}(s_i)\Vert\rho)
              +\sum_{i<r}\frac{E|w_i-w_{i+1}|^2}{4(1-\tau)}.        \tag{7}
$$
Only the marginals need densities. The entire path may be singular. An upper $o(V_*)$ suffices, allowing $r=o(L/\log L)$. A shared bank of $k\ge2$ iid $\rho$ draws including the two prescribed independent endpoints can instead be searched for a shortest path with edge weights $L+\log k+|w_i-w_l|^2/(1-\tau)$. Except on probability $e^{-L}$ all $D$ values are at most $(C+1)L+\log k$. Thus shortest cost $o(V_*)$ in probability suffices. The same bound applies to repeated draws within a path, counting each visit. Duplicating an endpoint as the other end makes the test empty. For a clipped cost in $[0,1]$ at any given scale, fixed-confidence additive precision $u$ costs $O(u^{-2})$ independent banks by the variance bound. One bank uses $k$ independent draws of consecutive stationary pairs, $O(k^2)$ distances and a finite shortest-path computation. No bound for generating stationary pairs is implied. Ordinary Euclidean distances avoid any need for orbit optimization.

### Transfer back to the odd circles

There is a way to test (6) with the law in §1, with an explicit mass price. After (3) gives $\log B_{j_*}=O(\log L)$, take any $s$ in $[j_*,2j_*]$ and put
$$
 I_s=\int K_s\log K_s\,d\pi^2,\quad d_s=I_s-I_{s+1}.
$$
Then for the odd tilt at $j=2s+1$ and **any** event $A$ of $(V,W_\tau)$,
$$
             \rho(A)\le B_j Q(A)+2d_s .                            \tag{8}
$$
Indeed $d_s$ is the average over $q$ of the divergence of $K_s(X',\cdot)$ from $K_{s+1}(X,\cdot)$ against $\pi$. For the unit vector $u_x=\sqrt{K_s(x,\cdot)}$ the squared distance of square roots is bounded by that divergence. Conditional least squares gives $1-\|P_0u\|^2\le d_s$ in the integrated Hilbert norm. Positivity of the raw transfer gives
$E_q\|u_X-u_{X'}\|^2=2\langle u,(I-P_0)u\rangle\le2d_s$.
This is the calculation of [PER50 (4)](per50.md) with the **raw** edge. By Cauchy,
$K_{2s}(X,X')\ge\langle u_X,u_{X'}\rangle^2$.
The square is at least $1-\|u_X-u_{X'}\|^2$. Integrate over $A$ using $dQ_V/dq=K_{2s}(X,X')/B_j$ to get (8), with the unit coefficient suggested by critictn51. Since $I_{j_*}\le\log B_{2j_*}$ by Jensen, averaging selects $d_s=O(1/m)$ even within any prescribed positive fraction of these $s$. Thus (6) follows by testing the odd-circle law at mass $\epsilon/(2 B_j)$ instead of $\epsilon$ along such a sequence. The coupling is unchanged. In particular exponentially small exceptional sets under one law are not being asserted equally small under the other.

## 4. When the static tests discriminate

One can test (8) with components of the thermal law alone. Suppose at suitable $s$ there is a single law on $W_\tau$ satisfying (1) with $b=0$, $A=O(m)$, after any free representative choice in §1. Then the sufficient invariant-set version of (6) follows. Indeed for a 1-Lipschitz function the inequality on its exponential at half tilt gives
$\log E e^{t(f-Ef)}\le At^2/2$
by integrating the derivative of $t^{-1}\log E e^{tf}$. Smooth and truncate before passing to 1-Lipschitz tests. Use the distance to one set and optimize $t$ with both signs. Two sets of mass $p$ have distance at most $2\sqrt{2A\log(1/p)}$. For $p=\epsilon/(2B_j)$ this is $O_\epsilon(\sqrt{m\log L})=o(\sqrt{V_*})$. A mixture also works if every pair of its components on a common full-measure label set have means of each invariant 1-Lipschitz function within $o(\sqrt{V_*})$, uniformly, and each component satisfies that same zero-defect estimate. Apply the two tails in components giving each of the two sets at least mass $p$ separately (or $p/2$). This stronger condition might price invisible components unnecessarily. The additional periods in (8) are **after** the periods used for (3).

**One approximation price.** In (2) one can use a reference law $\widehat\mu_d$ in place of the true $\mu_d$ in (1), e.g. another bounded input convolved with variance $\tau>0$ Gaussian noise. Use both such convolutions, with the two inputs supported on a common bounded ball across labels at each cutoff and integrable $A_d$. Put
$e_d(t)=D_{\rm KL}(\mu_d*\gamma_{t-\tau}\Vert\widehat\mu_d*\gamma_{t-\tau})$
with $\gamma_v$ Gaussian of covariance $vI$. Add to the first upper in (2)
$$
 \int \left\{\frac{A_d}{1-\tau}[e_d(\tau)-e_d(1)]-e_d(1)\right\}\,p(dd).
$$
Indeed in the proof evolve the conditional density given $y$ against the evolving reference, so the averaged relative entropy becomes $J_d(t)+e_d(t)$ by the chain rule. In this use of (1) insert smooth spatial cutoffs before approximation. At positive $\tau$ the density ratio grows at most exponentially in the radius and its log derivative is bounded at fixed cutoff, by comparing Gaussian centers in the ball. Gaussian tails allow removal of the cutoffs. For any input coupling $e_d(\tau)\le E|Z-\widehat Z|^2/(2\tau)$ by data processing on the common coupling and a translated Gaussian. This pays for the full error, which can erase the gain. It would require mean total squared error $O(\log L/m)$ to retain (3) by this estimate alone at $\tau=1/2$, $A_d=O(m)$. A per-link small error does not suffice.

**Controls.** For a stationary normal pair with one-step correlation $r=e^{-E/m}$ and $\beta=r/(1-r^2)$, [DY50 §4](dyad50.md) gives variance of $W_\tau$ on the odd circle
$$
 \frac{1+r}{1-r}\frac{1+r^j}{1-r^j}-(1-\tau).
$$
At fixed physical energy $E>0$ and $j\ge m$ this is $O_E(m)$, which gives (1) by the Gaussian inequality. The stationary variance has the factor involving $r^j$ replaced by one. Independent products with a common lower energy bound therefore pass (6) and the gradient test for those periods. At $E=2\pi/L$ and logarithmic physical period the odd variance grows faster than $m$ and the single-component zero-defect requirement fails already on linearized tests. The zero-oscillator-removed massless gas of [ZM49 §3](zero49.md) violates (3) at polynomial heat by its opposite-momentum pairs. The static test of simplicity by itself need not exclude positive energies approaching zero.

For a slow sign take $P_0=hI+(1-h)\Pi_1$ with $h=e^{-\exp(-L^2)/m}$, $\Pi_1$ averaging with masses $\eta,1-\eta$. Its stationary pair on $\{\pm1\}$ has the crossing form with
$\beta=\tfrac14\log(q_{++}q_{--}/q_{+-}^2)$
by factoring the two one-end weights. It has $B_j=1+h^j$ and the odd-circle cost in (2) is bounded at every period by using the whole two-sign label and $\tau=0$. For fixed positive masses, $\beta\sim L^2/2$ and $Z$ has two macroscopic atoms at distance $4\sqrt\beta$. Thus (6) fails, also at fixed positive noise by taking bounded neighborhoods. For $\eta=e^{-L^3}$ the stationary record has one atom of mass tending to one before noise, so (6) passes, whereas the all-rare circle of length $j=O(m\log L)$ has probability $[\eta+(1-\eta)h]^j/B_j\to1/2$. The strict product test in TN50 fails on this isolated sign at polynomial depth, growing polynomial cap and an even logarithmic period $j$. Indeed two opposite thermal diagonal roots occur with probability tending to $1/2$, and each crossed ratio is bounded by $C(2M+1)^2j^2(1-h)^2/B_j^q$ in the notation of TN50 (1). Their weighted sum is polynomial times $(1-h)^2$. An exactly frozen fair sign also fails (6) at the same growing scale of $\beta$, as a limiting control outside finite strict positivity. No Wilson realization of these comparisons is claimed.

## Sources, limits and replay

I reused [the separate OpenAI source record](reading-openai.md), [round 50](sources50.md), [TN50](ten50.md) and its common-root controls. A short literature screen on Wilson thermal replica swaps and reverse information did not supply (1) or (6). A second screen on Gaussian entropy contraction led to the Klartag–Ordentlich upper proof cited in §1. The following direct readings use original LaTeX in OpenAI's math tree at d8a83e95. They motivate transfers of accounting steps. No arithmetic assertion is used as a physical premise.

* [Euclidean, lines 73–116][eu]. A common interpolation node enforces one integer relation, then two nonnegative squared defects isolate the copied label and a remaining independent label. The overhead vanishes only after division by the power. Here the retained common label costs $I(Y;D)$ exactly once. Independence of the residual noise requires the explicit channel construction.
* [Arithmetic, lines 7613–7639][ar]. The shear restores the common inputs by the span rule. Vanishing of determinants with extra columns in an already full summand then gives the submodular inequality. The Wilson counterpart is restricted to restoring a common frame by an actual symmetry, not an arbitrary column operation.
* [Adelic, lines 8398–8467][ad]. Averaging requires uniform control. A nonexpansive comparator supplies a Monge inequality for ordered pairs before shifted defect integration. In (5) we use a common midpoint with the two actual Gaussian costs. No distance formula on a Wilson lattice of ordered objects is assumed.
* [Simultaneous, lines 9556–9605 and 9648–9669][si]. A sparse row/column table selects a matrix unit. Extracting the full degree still costs a multinomial and interpolation. The determinant average later comes from basis multiplicities. The law in (2) instead retains the true conditional masses in every term, and (8) prices the distribution change.
* [Dedekind application, lines 7590–7653][de]. An independent summand from a larger box and its exact complement keep the old signal. The translated-box cost remains in the upper. In §1 a fresh Haar rotation leaves the original pair recoverable up to the common symmetry. Equation (5) charges a real translation on both distributions. No free sparse spanning or divisibility step has been imported.

[eu]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L73-L116
[ar]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7613-L7639
[ad]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L8398-L8467
[si]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9556-L9669
[de]: https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7590-L7653

[Finite diagnostic](tensor51.py) · [output](TENSOR51.txt). Run Python 3. Rational and integer identities check the projected tilt, free bit, conditional independence at zero reading and active slopes of the quadratic envelope. Rounded values check the entropy price (8), Gaussian limit in (2), and a scalar midpoint test with a halved-cost failure. The latter uses an integrable linear decoder. These are algebra checks, with no formal or independent verification. Next seek (1) on a common-frame noisy sum with a logarithmic total charge, and (6) or (6a) on the stationary law at the same coupling. No actual physical heat upper or mass gap is claimed.
