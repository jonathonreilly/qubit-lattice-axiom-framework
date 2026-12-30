# WA115. Wilson boundary area for long products and a Gaussian response test

**Correction, 30 December 2026.** The curvature inference after (13) has the wrong sign. Withdraw the unrestricted long-product step of (10) and (14). See [LP292 §§1,5](paths292.md) for a replacement with a length and multiplicity cost.

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, area. Working proof, same family. Use the isotropic four-dimensional pure SU(2) probability, plaquette cost $\beta(1-\operatorname{ReTr} U_p/2)$, probability Haar and the product of unit-sphere metrics as in [WH114](heat114.md). No modification of either spatial half, temporal integration or Perron normalization. The area lower below costs a response of this law. Its size at the [OM114](midpoint114.md) crossing is open.

## 1. The estimate

Use $N=4s^3T$ positive links of the ordinary circle, $s,T\ge8$, $4\mid T$, and $U$ the full configuration. Fix
$$
             a^2=C_0(1+\beta+\log N),\qquad \varepsilon=N^{-20}
$$
with an absolute sufficiently large $C_0$. For $0\le r\le a$ form the normalized tilt of the **whole** Wilson law by $\exp(r y\cdot U)$, in ambient real quaternion coordinates. Call its mean and covariance $m_r(y),K_r(y)$. With $g$ standard Gaussian in $4N$ dimensions solve
$$
 y'_r=m_r(y_r),\quad y_0=g,\qquad
 A'_r=rK_r(y_r) A_r,\quad A_0=I.                                    \tag{1}
$$
Write $D_g=\operatorname{diag}(|g_e| I_4)$ and $P_y$ for orthogonal projection off the tangents to the site gauge orbit of $y$. Put
$$
 \mathcal G=\{a/2<\min_e |y_{a,e}|,\ \max_e|y_{a,e}|<2a\},\quad
 J=1_{\mathcal G}\|P_{y_a}A_aD_g\|_{\rm op},\qquad M^2=E_gJ^2.
$$
There are dimension-free positive constants $c_b,C_b$ for $0<b<1/2$. Every gauge-invariant regular cut $E$ of probability in $[b,1-b]$ obeys
$$
 E_g[J 1_{J>B}]\le c_b,\quad B\ge1
 \quad\Longrightarrow\quad
 \operatorname{Per}(E)\ge a(c_b/B-C_b\varepsilon).                  \tag{2}
$$
In particular $B=1+M^2/c_b$ works. For any smooth gauge-invariant map $F$ to a real finite-dimensional unit ball,
$$
 \operatorname{Var} F \le C(1+M)
 \left(a^{-2}E|\nabla F|^2+\varepsilon\right)^{1/2}.                 \tag{3}
$$
Variance is mean squared distance to the mean. Use the Hilbert-Schmidt norm for the differential of the reading.

Take $H=\max(1,TD/36)$ from OM114 and $k=\lfloor T/(2^{18}H)\rfloor\to\infty$. If $B\ge1$, $E_g[J 1_{J>B}]\le c_{1/256}$, $\sqrt\beta B H/(aT)\to0$ and $B\varepsilon\to0$, (2) gives the required strict lower on $\mathcal P_k(1/256)$ for the balanced repeated readings. The alternative
$$
             (1+M)(\sqrt\beta H/(aT)+\sqrt\varepsilon)=o(1)           \tag{4}
$$
already implies $Z_T<3/2$ eventually. Otherwise OM114 §2 gives a map $W$ of variance at least $1/5$ and energy at most $2880\beta H/(kT)$, contradicting (3). This uses that map before binary rounding. In the original calibration $a\asymp\sqrt\beta$ by [RL111 (1)](refine111.md), so $M=o(T/H)$ suffices. This leaves the separate early estimate of [QT115](quantile115.md). These statements assume no edge.

## 2. Proof

The distribution of $y_r$ is that of $rU+G$ with $G$ an independent standard Gaussian. Indeed the latter law satisfies the continuity equation with velocity $m_r$, by testing a smooth function and differentiating, since $|U|^2=N$. The velocities are smooth with $\partial_y m_r=rK_r$ and bounded derivative at each finite size on the interval. Backward transport of a test gives uniqueness. Hence $A_a$ is exactly the derivative in $g$. The display identities concern one-time laws, without independent noise along the flow.

**High field.** Write $Y=aU+G$. For every $y$ in the displayed good range restrict the posterior to the product of caps $U_e\cdot y_e/|y_e|\ge1/2$. Its omitted mass is at most $CN\exp(-a^2/8+12\beta)$. Condition on all but one link and compare the discarded region with projection at least $3/4$, using the six incident faces and their total oscillation $12\beta$. The weighted Ricci curvature of the restriction is at least $a^2/8$. In fact the tilt contributes at least $a^2/4$ on the caps. The second derivative of a plaquette trace along a product geodesic at speeds $v_e$ has magnitude at most $(\sum_{e\in p}|v_e|)^2$, by differentiating four unit factors. Thus the Wilson Hessian costs at most $24\beta$ in operator norm. The caps are geodesically convex.

The restricted law has Poincaré constant at most $8/a^2$ and first-norm inequality $E|f-f'|\le C E|\nabla f|/a$ for independent copies. Here are details of the geometry used also for the source below. For a weighted manifold of nonnegative weighted Ricci curvature with convex reflecting boundary, its heat semigroup $Q_t$ with generator $\Delta-\nabla V\cdot\nabla$ satisfies $|\nabla Q_t f|^2\le e^{-2\rho t}Q_t|\nabla f|^2$ at curvature $\rho\ge0$. This follows from the Bochner identity and the maximum principle, since the outward derivative of squared gradient is nonpositive at a convex Neumann face. Integrating the energy identity gives Poincaré at $\rho>0$. Also $2t|\nabla Q_t f|^2\le Q_t f^2-(Q_t f)^2$ by integrating the same gradient comparison along the semigroup. Duality and integration by parts give $\|f-Q_t f\|_1\le \sqrt{2t}\, E|\nabla f|$. For an indicator of mass $p$ its left side is at least $2p(1-p)(1-e^{-\lambda t})$ at Poincaré rate $\lambda$. Apply to regular cuts by ramps and use coarea at $t=1/\lambda$ to obtain the first-norm inequality. For product caps one may first exhaust their interiors by smooth convex sublevels of $\sum_e (2U_e\cdot y_e/|y_e| -1)^{-1}$, convex there by geodesic differentiation. Pass the smooth-function inequalities by dominated convergence.

For $q(y)=E[F\mid Y=y]$ one has $\nabla q=a\operatorname{Cov}(F,U\mid y)$. The covariance operator of $U$ on the good range is bounded by $C/a^2$ by applying restricted Poincaré to each unit projection, then adding at most $4N$ times the omitted probability. Thus $|\nabla q|^2\le C\operatorname{Var}(F\mid y)$ there, summing over output coordinates. The covariance and derivative assertions also apply to a cut indicator.

Choose an invariant Lipschitz cutoff $\chi$ on the display equal to one if every length belongs to $[3a/4,5a/4]$, zero outside the good range, with slope at most $4/a$ by taking the minimum of the piecewise linear single-link cutoffs. Gaussian tails and a union bound give $P(\chi(Y)\ne1)\le\varepsilon$ on increasing $C_0$. Increasing it further absorbs the cap errors, including the factors $N,a^2$. Consequently with $q_*=\chi q$,
$$
 E|F-q_*(Y)|^2 +E|\nabla q_*(Y)|^2
 \le C(a^{-2}E|\nabla F|^2+\varepsilon).                             \tag{5}
$$
Indeed average conditional Poincaré on the caps, using the omitted mass and the cutoff error for bounded $F$, and average against the joint law to recover the original energy. For an indicator $F=1_E$ the first term is at most $C(\operatorname{Per}(E)/a+\varepsilon)$ by the first-norm inequality instead. To avoid any simultaneous boundary regularity requirement, average the inequality for smooth ramps first, then take the limit on the original Wilson law. Also $|\nabla q_*|\le C$ almost everywhere for indicators.

**The input metric.** For any bounded locally Lipschitz finite-dimensional real vector function $h$ of a standard Gaussian with integrable weighted derivative, with an independent copy denoted by a prime,
$$
           E|h-h'|\le C E\| (\partial_g h)D_g\|_{\rm HS}.           \tag{6}
$$
Indeed use log radii and directions on each quaternion. The product source consists of uniform unit three-spheres and independent real densities proportional to $\exp(4z-e^{2z}/2)$. In this product metric the derivative norm is precisely the weighted one in (6). Weighted Ricci curvature is nonnegative and the Poincaré rate is bounded below absolutely by tensorization. For the line use log concavity, which bounds the smaller tail by a constant times the density, by integrating density ratios away from a median. This gives first-norm control relative to the median point by integration on each ray. Apply it to the squared difference from the value there and use Cauchy to get Poincaré. The constants stay bounded on increasing symmetric truncations, allowing the preceding heat argument with reflecting endpoints and then passage to the limit. For products of intervals one can smooth the convex corners by exhaustion. Apply the scalar inequality to a common standard Gaussian projection of the output, average and use Cauchy on the derivative to obtain (6).

For $h=q_*(y_a)$ the derivative of $q_*$ kills every gauge tangent, so the right side of (6) is at most $C E[J|\nabla q_*(y_a)|]$. Cauchy, (5), $|F|\le1$ and $\operatorname{Var}F\le E|F-F'|$ prove (3). For indicators replace $q_*$ by a ramp from zero at $1/4$ to one at $3/4$. Its expected distance to the bit and the probability that its gradient is active are at most $C(\operatorname{Per}(E)/a+\varepsilon)$ by (5)'s indicator version. Its gradient is bounded by an absolute constant, vanishing off the good range. Splitting (6) at $J=B$ now gives
$$
  2b(1-b)\le C(1+B)(\operatorname{Per}(E)/a+\varepsilon)
                    + C E[J 1_{J>B}],
$$
which proves (2).

## 3. Controls and the missing bound

For product Haar ($\beta=0$, $N\to\infty$) the factor $D_g$ removes the singular angular amplification at a tiny initial radius. Each radius $q_r$ satisfies $q'_r=h(r q_r)$, $q_0=|g_e|$, where $h(z)$ is the mean first coordinate $v$ under the sphere tilt $e^{zv}$. Integration by parts gives $h(z)/z=E_z(1-v^2)/3$, decreasing for $z\ge0$ since the density of $|v|$ is tilted by $\cosh(z|v|)$ with increasing likelihood ratios. Hence $|g_e|\partial_{|g_e|}q_r\le q_r$ by the scalar variational equation, and the weighted angular derivative is $q_r$ exactly. Thus $J\le 2a$ on this control, giving a dimension-free positive area lower in (2). Without the radial weights a single initial radius of order $N^{-1/4}$ gives an unprojected angular derivative of order at least $aN^{1/4}$ on the good event, which occurs jointly with such a radius with probability bounded away from zero by the independent radial laws. A bound on an unweighted maximum over links would already lose a power in this example.

For the Wilson law, ordinary gauge invariance gives $K_0=I/4$ by Haar invariance and center flips at one endpoint. This is an initial value only. The still needed bound concerns the ordered response in (1) on the actual tilted configurations at intermediate precisions.

**Sources.** Ewan Davies, Holden Lee, Juspreet Singh Sandhu and Jonathan Shi, [arXiv:2607.08160v1](https://arxiv.org/pdf/2607.08160v1), Assumptions 1.1–1.3, Theorem 1.4, §§4.2–4.4 and Theorem 5.1. Their proof obtains conductance through Gaussian overlap, then a weak inequality via the proximal sampler and a localized inequality. Their errors in approximate magnetization, global Lipschitz drift and localized inequality on a cube or round sphere are unavailable as a package here. The cap calculation proves the local step for Wilson directly. Yuan Gao, Jian Huang and Yuling Jiao, [Gaussian Interpolation Flows](https://www.jmlr.org/papers/volume25/23-1515/23-1515.pdf), Assumption 2.1, Definition 3.3 and Lemma 4.1, use a velocity derivative given by conditional covariance. We verify it above at finite noise for a singular product-of-spheres input. Their absolute continuity assumption on the target does not hold for the undisturbed links. Compare [EL45](external45.md), which uses a stopped Brownian process on an adjacent pair. The paths here are deterministic given one Gaussian, and the matrix product keeps the directions. Main code and open PR searches for approximate stochastic localization, Gaussian Cheeger Wilson and localization perimeter returned no matches. Algebra checks only, no numerical, formal or independent verification.

## 4. Eliminating an initial interval for Wilson

For $\beta\ge2$ and an absolute small $r>0$ let $\nu_r$ be the display law of $G+rU$, $\sigma_r$ the display law of $G+rU^{\rm flat}$, where the latter field is the identity transformed by independent Haar site gauges. Write $p=\min(s,T)$ and $Q=Nr^8/\beta^2$. On the [H17.3](heat17.md) fourth moment,
$$
 cQ\le D(\nu_r\Vert\sigma_r)\le C[Q+N(Cr^2)^p],\qquad
 \|\nu_r-\sigma_r\|_{\rm TV}\ge1-2e^{-cQ}.                          \tag{7}
$$
In particular on RL111 and OM114 geometry one can start the ordered response at amplitude of order $(\beta^2/N)^{1/8}$, as follows. Take $r_*=c_*(\beta^2/N)^{1/8}$ with sufficiently small fixed $c_*>0$, depending on the desired balance. Write $z=y_t$ with law $\nu_t$, $t\in[r_*/2,r_*]$, and use (1) only on $[t,a]$, starting at $z$ with $A_t=I$. Set
$$
 J_t=1_{\mathcal G}\|P_{y_a} A_a\operatorname{diag}((1\wedge |z_e|)I_4)\|_{\rm op}.             \tag{8}
$$
Then (2) and the sufficient test (4) hold with $J$ replaced by $J_t$ and expectation also over $dt/(t\log 2)$ on this interval, including the expectation in the tail condition of (2). The same applies to a fixed $t$ there with the Fisher cost in (9) below at most its average. The estimate (3) itself incurs an additive $O(c_*^4)+o(1)$. The order of the initial interval is sharp for replacing the display by the pure gauge display in variation, since $Q\to\infty$ forces separation. This limitation concerns that replacement only.

**Proof of (7).** The comparison uses the channel idea of [EL45 §3](external45.md), applied to single raw links on the actual four-torus, with a fixed flat reference. Here the radii are independent of the entire field. The following derivation keeps track of the reference law required for the inequality.

Condition on all output radii $R_e$. The direction at a link has density $L_x(v)\propto\exp(w v\cdot x)$ against sphere probability, $x=U_e$, $w=rR_e$. For small $w$ replace this by a flag open with probability $Cw^2$ sending a noisy direction with density $H_x=1+(L_x-1)/(A w)$ on opening, and a blank on closing. Take $A$ absolute large, then $w_0$ small so that $1/2\le H_x\le3/2$ and $Cw_0^2\le1$. For any two probability mixtures of the inputs, the divergence between their $L$ outputs is at most $Cw^2$ times the divergence between their $H$ outputs. Indeed their differences are related by $Aw$ and entropy is comparable to squared density distance on this interval. The replacement thus increases or preserves the relative entropy against the other law, by conditioning on all other outputs and applying the divergence chain rule. At $w>w_0$ always open and keep $H_x=L_x$. The probability of opening is at most $C' w^2$ in both cases.

For a fixed open component with $j$ links, compare the law of the noisy directions given the original orbit with its flat law. Tree components have identical uniform laws by integration from leaves. For a cyclic component make a fixed spanning tree trivial by a site change of frames. Let $d_e$ be each remaining chord's quaternion chord distance from identity in that frame. The divergence on this component is at most
$$
              C^j e^{C\sum w_e}\left(\sum d_e\right)^4 .
$$
Indeed extend the normalized density formulas to the ambient unit ball, using the corresponding normalizer there. The first two derivatives in $x$ are bounded by $Ce^{Cw}$, and each density is bounded below by $ce^{-Cw}$ on the sphere. Taylor expand the product around the flat inputs to first order. An extra common Haar conjugation, absorbed in the independent site gauges, averages the displacement of a quaternion to the real displacement $-d_e^2/2$. The quadratic remainder costs at most $C^j e^{C\sum w_e}(\sum d_e)^2$. Square the total difference and divide by the lower bound for the flat density. For any component the crude bound $C^j e^{C\sum w_e}$ also holds. Conditional on the orbit, different components have independent gauges. Average the sum of component divergences by convexity, with the same fixed reference.

If $j<p$, each chord is a contractible loop of length at most $j$ in the cover. Sorting its steps takes at most $j^2$ plaquette exchanges, so telescoping and H17.3 give $\|d_e\|_4\le C j^2/\sqrt\beta$. For a prescribed set of links the probability of all opening weighted by $\exp(C\sum w_e)$ is at most $(C'r^2)^j$ by independence of the radii and Gaussian moments. There are at most $NC^j$ connected sets by a traversal of doubled edges. Discard the closed boundary conditions. Sum from $j=4$ up to $p-1$ with the fourth moment, then the crude bound from $p$ onward. This gives the upper estimate.

For the reverse test choose at least $cN$ plaquettes with pairwise separated vertices and with no common incident plaquette for their distinguished first links, by bounded degree. Read the half trace of the product of the four noisy directions around each. Each conditional mean given $U$ is $h_r^4\operatorname{Re}U_p$ with $h_r\asymp r$ the mean component of a shifted Gaussian direction along its shift axis. This follows from conditioning on the radius and $h'(0)=1/4$ in §3, or by differentiating the Gaussian density at zero. Under the flat law the readings are independent with mean $h_r^4$. Under Wilson condition on all but the distinguished links. The readings are then independent since no face contains two such links and their noises are disjoint. Each distinguished link is linearly tilted by a field of norm at most $6\beta$, so each conditional mean is at most $h_r^4(1-c/\beta)$. Indeed $1-h(z)\ge c/(1+z)$ for $z\ge0$ by the axial density proportional to $\sqrt{1-v^2}e^{zv}$, or by substitution $q=(1+z)(1-v)$ and restricting $q$ to $[1/2,1]$. Divergence to the flat product dominates the sum of marginal divergences, each bounded below by a constant times the mean difference squared by Pinsker. Testing the average halfway between the two mean bounds and using the bounded independent tail bound conditionally gives the TV assertion.

**Removing the interval.** Put $l_t=\log(d\nu_t/d\sigma_t)$. The two continuity equations and $\nabla l_t=t(m_t-m_t^{\rm flat})$ give exactly
$$
 \int_{r_*/2}^{r_*}E_{\nu_t}|\nabla l_t|^2\frac{dt}{t}
 =D(\nu_{r_*}\Vert\sigma_{r_*})-D(\nu_{r_*/2}\Vert\sigma_{r_*/2})
 \le C c_*^8+o(1).                                                 \tag{9}
$$
Differentiate entropy and integrate by parts against both velocities, justified at finite size by the Gaussian tails. By monotonicity and Pinsker the variation cost at any intervening time is $O(c_*^4)+o(1)$. The winding term vanishes here because $T\gg m$, $N\ge s^3$, $\beta^2\le m^{25/2}$ and both sides diverge.

We use one product inequality. For independent four-dimensional Gaussians of covariance identity and arbitrary means of length at most one, the bound (6) holds with $D_g$ replaced by the blocks $(1\wedge|z_e|)I_4$ at the actual arguments. To see this take on each punctured copy the metric $|dz|^2/h(|z|)^2$, with $h(v)=v$ below $1/2$ and $h(v)=1$ above 2, joined smoothly and positively. It is cylindrical at the small end and Euclidean at the large end. The potential against metric volume is $|z-u|^2/2-4\log h$ for shift $u$. Weighted Ricci curvature is bounded below by an absolute negative constant, since the small end has coordinate $\log v$ with bounded second derivatives of this potential there, and on the large end the Hessian is the identity. Truncate in both ends with convex reflecting boundaries. The Poincaré rate is bounded below uniformly. On each ray integrate in arc length from the fixed unit radius. The mass from a point out to the corresponding end is at most a constant times the density at that point, by the exponential tail in $\log v$ at the small end, the tail $v^3\exp(-v^2/2+v\,u\cdot\theta)$ at the large end and compact comparison in between. Applied to the square of the difference from the value at radius one, integration along the ray and Cauchy give squared control by radial energy. Replace the anchor by the average over radii $[1,2]$ at the same cost, then use spherical Poincaré on that average, since the density and metric on that annulus are uniformly comparable to product. Tensorize the gap. The heat argument in §2 still applies at a fixed time, replacing $2t$ by $2\int_0^t e^{2\rho v}\,dv$ for the lower curvature $\rho<0$. Corners can be rounded by sums of convex barriers supported near the two truncation ends, constant on the interior. Remove truncations. Gaussian projection again covers vector outputs.

For bounded locally Lipschitz gauge-invariant $f$ of the earlier display with $|f|\le1$, multiply it by a Lipschitz function of $l_t$ which is one for $l_t\ge-1/2$ and zero for $l_t\le-1$. Apply the preceding product inequality under $G+t\mathbf 1$ with independent links, where $\mathbf 1$ is the identity field. By invariance of the reading, the weight and the derivative norm, this is exactly the estimate under $\sigma_t$. Replacing the left side by its value for the original $f$ under $\nu_t$ costs $O(\|\nu_t-\sigma_t\|_{\rm TV})$ since $\sigma_t(l_t<-1/2)$ is bounded by a constant times that distance. On the right where the cutoff or its derivative is active, $d\sigma_t\le e\,d\nu_t$. Its derivative costs at most $C(E_{\nu_t}|\nabla l_t|^2)^{1/2}$, using the clipped weights. This avoids multiplying any variation error by a large derivative of (1).

Apply this inequality with $f$ the final $q_*$, or its ramp, transported from $t$ to $a$ by (1). It is invariant since the flow commutes with simultaneous gauge changes. Average in $t$ and use (9), or take one $t$ with the indicated Fisher bound. The left side without the cutoff is the same at every $t$. This proves the assertions after (8), absorbing the extra error in the balance or variance by fixing $c_*$ sufficiently small.

The test left by (8) concerns the ordered covariance response **after** the removable interval. Dropping the cost of a whole gauge orbit, or summing raw link responses without the conditional correlations, has no justification from (7).

## 5. A lower for many long products together with a small graph

At $\beta\ge2$ there is a direct Wilson bound independent of (1). It covers arbitrarily many long products with enough private links, even if retaining all of them has large information cost.

Let $D$ be any subgraph of observed links. Fix a spanning forest. For each of its $q$ off-tree chords write $X_j$ for the link after making the forest trivial by rooted gauge changes. Write $d$ for the round distance. Define
$$
 A=q+\beta E\sum_{j=1}^q d(X_j,1)^2 .
$$
At $\beta\ge2$, if each fundamental cycle is a product of $a_j$ conjugated plaquettes or their inverses (the conjugating paths can depend on the chosen filling), then $A\le q+C\sum_j a_j^2$ by telescoping in chord distance, $d(x,1)\le (\pi/2)|x-1|$, and [H17.3](heat17.md). The distance to one is unchanged by the root conjugation.

In addition observe the ordered products $V_i$ along **any number** of paths. On path $i$ mark $l_i\ge24\beta$ private occurrences, meaning the corresponding raw links are outside $D$ and each occurs exactly once in the entire list, counting both orientations. All unmarked links may repeat, be shared or come from $D$. The paths may wind. Let $E$ be a regular cut of balance $b$ whose smooth defining gauge-invariant reading factors smoothly through the links of $D$ and these products. Then
$$
                \operatorname{Per}(E)\ge c_b\sqrt\beta\, e^{-C_b A}.   \tag{10}
$$
In fact every balanced regular gauge-invariant cut, without this support restriction, satisfies
$$
     \frac{\operatorname{Per}(E)}{\sqrt\beta}
       +\inf_{B\in\sigma(U_D)} P(E\triangle B)\ge c_b e^{-C_b A}.    \tag{11}
$$
Thus at $k=1$ no reading of the form (10) with $A=o(\log(T/H))$ can be the small-area witness of OM114 (3) as $T/H\to\infty$. The same exclusion holds at longer admissible windows if the **whole** reading has the stated form. In particular any number of paths having the specified private marks together with $D$ a union of $o(\log(T/H))$ mutually vertex-disjoint elementary plaquette cycles qualify. A graph with $n<\min(s,T)$ edges alone has $A\le C n^5$ by sorting steps in the cover. No sparsity of the prescribed thermal map has been established.

**Proof of (11).** By invariance a best binary predictor given $D$ can be chosen as a function $B(X)$ of the chord variables. Indeed the conditional mean has an invariant version by gauge averaging, making the tree links trivial, and thresholding at half minimizes the error. If $q=0$ the predictor is constant and (11) follows from balance.

Condition on $W$, all links other than the $q$ raw chords, including the tree. Denote the conditional density of $X$ against product Haar by $p_W$. The coordinate transformations are fixed isometries. By the plaquette Hessian bound in §2,
$$
 \nabla^2\log p_W\succeq -24\beta I,\qquad
 E(|\nabla\log p_W|^2\mid W)\le72\beta q.                           \tag{12}
$$
The second follows by integrating the negative Laplacian of the log. At a maximizer integrate the geodesic lower expansion $p_W(z)\ge (\max p_W)e^{-12\beta d(z,z_0)^2}$ to get $\max p_W\le(C\beta^{3/2})^q$, using the product metric.

For $v>0$ let $\gamma_v$ have density proportional to $e^{-v d(x,1)^2}$ on this product against probability Haar, using the identity tuple. For $v\ge1$ the normalizing integral is between $(c v^{-3/2})^q$ and $(C v^{-3/2})^q$ by polar integration. On a set of $W$ of probability at least $3/4$, $E(\beta d(X,1)^2\mid W)\le4A$. For each such $W$ there is $x_0$ satisfying
$$
 \beta d(x_0,1)^2\le32A,\qquad |\nabla\log p_W(x_0)|^2\le576\beta q,
 \qquad p_W(x_0)\ge\tfrac14\gamma_\beta(x_0)
$$
where the last symbol denotes density. This follows by Markov and by integrating $p_W$ on the set where its ratio to $\gamma_\beta$ is less than $1/4$. Expand (12) along a minimizing geodesic from $x_0$. The linear term is bounded below by $-144q-\beta d(x_0,x)^2$ using Cauchy. Hence for all $x$, with $\gamma=\gamma_{26\beta}$,
$$
 p_W(x)\ge e^{-CA}\gamma(x).
$$
Conversely the unconditional chord density is at most $e^{C_b A}\gamma$ on $\beta d(x,1)^2\le4A/b$ by the uniform maximum estimate. If $\delta=P(E\triangle B)<b/4$, this region and the balance imply $\min(\gamma(B),1-\gamma(B))\ge c_b e^{-C_b A}$, by Markov on its complement. The larger error case already gives (11).

The law $\gamma$ has first-norm constant at most $C/\sqrt\beta$. In exponential coordinates at one the ball of radius $\pi$ has extra density $(\sin r/r)^2$ relative to Euclidean measure on each factor. Its logarithm is concave since the radial logarithm is decreasing with second derivative $2(r^{-2}-\csc^2r)\le0$. Thus the lifted law has curvature at least $52\beta$ on a convex product of balls, and the exponential map is nonexpanding. Apply §2 first on radii bounded away from $\pi$ and pass to the limit.

Take ramps converging to $1_E$ and bound their full gradients from below by the chord gradients. Integrate over the good $W$ using the lower comparison and the first-norm bound under $\gamma$. After taking the limit this gives
$$
 \operatorname{Per}(E)/\sqrt\beta
 \ge c e^{-CA}\int_{\rm good}\gamma(E_W)(1-\gamma(E_W))\,dP(W).
$$
Here $E_W$ is the section in chord coordinates. The integrand is at least $\gamma(B)(1-\gamma(B))-\gamma(E_W\triangle B)$. The integral of the error over the good set is at most $e^{CA}\delta$. These inequalities prove (11).

**Removing long products.** Given $U_D$, write $f(V)$ for the conditional density of the product list under Wilson relative to product Haar. It is smooth and positive since the independent Haar reference can be disintegrated by replacing the last marked link in each path by the product. Along any product geodesic with left generators $v_i$,
$$
              \nabla^2\log f[v,v]\ge-24\beta\sum_i |v_i|^2/l_i.       \tag{13}
$$
To prove this, on a path with $l$ marks let $P_j$ be its ordered prefix through step $j$, $n_j$ the number of marks in that prefix and $L_j$ its $j$-th oriented link. Keep every unmarked link fixed. At marked steps send
$$
 L_j\longmapsto P_{j-1}^{-1}\exp(t v/l) P_{j-1} L_j.
$$
Conditional on all unmarked links this triangular map preserves product Haar. Its new prefix is $\exp(n_j t v/l)P_j$ by induction, so the product follows the prescribed geodesic. Every marked link follows a geodesic of speed $|v|/l$. For inverted coordinates the same is true by isometry. The independent Haar conditional fibers are carried to the new conditional fibers, directly by the triangular changes on all marks before the last on each path. Differentiate the integrated Wilson weight twice in log form. The conditional variance of the first derivative is nonnegative, and the second derivative costs at most $24\beta$ times the sum of the squared raw speeds. This proves (13), keeping all other links and action terms in the integral.

Now the weighted Ricci curvature on the product variables given $U_D$ is at least $2-24\beta/\min l_i\ge1$. Its conditional first-norm inequality from §2 has absolute constant. For any ramp of the reading the squared gradient on the marked links is exactly $\sum_i l_i|\nabla_i f_{\rm ramp}|^2$, since each marked link acts on just its own product by an isometry. Conditional averaging and passage to the indicator limit bound twice the expected conditional variance of the bit by $C\operatorname{Per}(E)/\sqrt\beta$. The best error given $D$ is at most twice that variance on average. Apply (11) to get (10). With no long products the predictor is exact.

The threshold $24\beta$ is a sufficient curvature choice. For a one-link observation with uncontrolled staples (13) gives no positive curvature at large $\beta$. Using shared edges as marks would require new arguments in both the triangular transformation and the gradient identity. The estimate does not cover the unrestricted repeated three-row class.

**Short products in place of the graph.** Another form of (10) takes only a list of product readings with $l_i\ge1$ private marks each, no additional graph inputs. Let $S_0=\{i:l_i<24\beta\}$. Then (10) holds for such balanced regular thresholds with
$$
 A=|S_0|+\beta E\sum_{i\in S_0}d(V_i,1)^2/l_i.                     \tag{14}
$$
Indeed use the product density of (13) with $D$ empty. Measure gradients on the short variables in the metric with each round squared length divided by $l_i$. This is the norm paid by the marked raw gradients, and (13) gives (12) for their conditional density given the long variables in this metric. Run (11)'s proof in the space of products with $W$ the long list, $X$ the short list and $B$ any predictor from the short products. The gauge reduction is unnecessary in this proof. More explicitly, the squared distance is $\sum_{i\in S_0}d_i^2/l_i$, so at $v=\beta,12\beta,26\beta$ the polar integrals have sizes $\prod_{i\in S_0}(l_i/v)^{3/2}$ up to factors $C^{\pm |S_0|}$, since $v/l_i\ge1/24$. The trace in (12) uses $3|S_0|$ orthonormal directions of the scaled metric. The lifted comparison Gaussian still has curvature at least $52\beta$ in scaled Euclidean coordinates. All density and first-norm comparisons thus have the same constants up to absolute changes. Conditional on the shorts, the long products retain the curvature and gradient estimates after (13), bounding the error of the best short predictor. The cases of an empty short or long list use just the corresponding part of the proof.

For example, take $o(\log(T/H))$ ordinary coordinate rectangles, each with at least a fixed positive fraction of its perimeter private, together with any number of long products as above. If each rectangle has longer side $r\le\beta^{1/128}$ and $\min(s,T)>C_0(1+r)^4$, [SEAM50 (1)](seam50.md) gives $E d(V_i,1)^2\le Cr/\beta$. Thus each short rectangle costs only a constant in (14). For a different example with both side lengths below half the corresponding periods, the colored-transfer argument of [W10.6](ward10.md), using each actual period as in SEAM50 §1 and H17.3 for the one-face mean, gives $E d(V_i,1)^2\le C r w/\beta$ for shorter side $w$. Indeed the positive trace expression is log convex in each side and the zero-side value is one, so the expectation of the real part is at least the elementary expectation to power $rw$. The charge in (14) is then at most $C(1+w)$ with the same private fraction, without an upper bound on $r$ beyond the period condition. These consequences use the named rectangle inputs. The bounds (10)–(14) in terms of the actual moments do not.

**Algebra checks.** Take two marked links $L_1=\mathbf j,L_2=1$ and generator $v=\mathbf i$ in the quaternions. The conjugation at the second link gives the product $e^{t\mathbf i}\mathbf j$ as required. Omitting the conjugation gives $e^{t\mathbf i/2}\mathbf j e^{t\mathbf i/2}=\mathbf j$ identically, failing even at the first derivative. Counting the same full path twice as if its marks were private would give a law supported on the diagonal of two product variables, which has no density as required in (13).

**Next test.** For a short graph with many cycles estimate the conditional score variance in (13) before bounding the action Hessian. If the score variance cancels most of that Hessian, the same curvature test could apply with fewer private links. The open issue is uniformity as the number of cycles grows.

[Exact algebra checks](checks115.py) · [output](CHECKS115.txt). These are finite stress tests only.
