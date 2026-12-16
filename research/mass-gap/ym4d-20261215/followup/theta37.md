# TH37. Testing Wilson spectral weight with two finite strings and a smoothed time-zero algebra

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, theta37. Same-family working derivation at d57c4a4eb01a282061d53fd80cb12ddfbf2b3701. Ordinary isotropic pure SU(2) Wilson measure in four dimensions. Lead37 integrated after a same-family reading by thetacheck37, both explicitly selected OpenAI GPT-6.3 Astra at max. No independent verification. The physical heat or information upper estimate, complete matching and uniqueness remain open.

For the readings below the power threshold on log heat is **three**, with neither a loss of one power of the inverse spacing as in [TH36](theta36.md) nor a commutator hypothesis as in [LI35](locality35.md). The gain uses Gaussian smoothing of the *whole* reading on a specified scale. It also gives uniform continuity at time zero, including for products with overlapping supports. There is a first crossing of a nonzero filtered norm on this family under the TH36 inputs. This is a separate tuning from [MC35](matching35.md). On any trajectory with $\beta=o(m^{1/4})$, including logarithmic growth, **all** such local readings become constant in norm by §5.

## 1. Splitting one Gaussian observation

Use the actual normalized transfer $R$ on $L^2(\pi)$ of TH36 §1, restricted to gauge-invariant functions for physical testing. Here $\pi=\psi^2\,dx$ for the unit Haar-space Perron vector and $H=-a^{-1}\log R$. Write $Z_k=\operatorname{Tr}_{\rm phys}R^k$. Fix $a=1/m$, $m$ integral. Regard spatial links $X$ as real unit quaternions. Take any bounded real function $g$ of their ambient coordinates, $|g|\le1$, and form
$$
 A(X)=\mathbb E g(X+\sqrt{m/\beta}\,G)
$$
with independent standard Gaussian coordinates. Require $A$ gauge invariant. The noise only defines the reading. It leaves the dynamics unchanged.

Let $F$ be a real polynomial with sum of absolute coefficients at most one, degree at most $j\in[1,m]$, in any such readings. They may use identical links. There exists $|f|\le1$ such that
$$
 F(X)=\mathbb E f(X+G_0/\sqrt\beta),\qquad
 \operatorname{Var}_{G_0} f(X+G_0/\sqrt\beta)\le j/m
 \quad\text{at every } X.                                           \tag{1}
$$
For a product of $k\le j$ factors add to the common $G_0$ independent-of-$G_0$ auxiliary vectors $D_i$ of joint covariance $m I_k-\mathbf1\mathbf1^t$ per coordinate. The covariance is positive semidefinite, including at $k=m$. Use the product of the $g_i$ on the $k$ arrays, integrating over the $D_i$ to define $f$. Given $X$ these full arrays are independent, as required by the definition of the product. Rotate the $k$ standardized noises so the first is their normalized sum. Its correlation with $G_0$ in each coordinate is $\sqrt{k/m}$ and the remaining rotated noises are independent of $G_0$ and the sum. First average the latter noises out. Conditional expectation onto $G_0$ multiplies each degree-$d$ Hermite component of the first noise by $(k/m)^{d/2}$, by expanding the Gaussian exponential generating function. Orthogonality and polynomial density in Gaussian $L^2$ give variance at most $k/m$. Density follows, for example, by uniqueness of the Fourier transform after expanding the exponential against a Gaussian square-integrable function. Take the triangle inequality in centered $L^2$ for linear combinations, including averages. Constants cost zero.

Applying TH36 (1) gives
$$
 \langle F,(R^{-1}-I)F\rangle_\pi\le j/m,\qquad
 \langle F,H F\rangle_\pi\le j,\qquad
 \mathbb E_\pi |F(X_t)-F(X_0)|^2\le 2 j a t.                        \tag{2}
$$
The inverse is a quadratic form on the physical space. The elementary inequalities are $-\log x\le x^{-1}-1$ and $1-x^t\le t(1-x)$. In particular bounded-degree limits along a common subsequence lose no norm into contact terms. Increasing the observation variance to $\ell/\beta$ with $\ell/m\to\infty$ would force every fixed-degree reading to zero positive-energy weight by the same proof, since the energy bound becomes $mj/\ell$. The scale matters.

## 2. A finite uniform estimate and its two-string version

Take $N$ spatial translates $F_i$ on disjoint link sets, using the same construction on each. At a chosen physical band $0<d\le E$ set
$$
 \Pi=1_{[d,E]}(H),\quad w=\|\Pi F\|^2,\quad
 D=e^{ad}-1,\qquad \epsilon^2=\frac{wD}{4j/m+wD}.
$$
Take $w>0$ and the positive square root. Draw private signs $\sigma_i$ with means $\epsilon F_i(X_0)$ conditionally independently given the slice. On the later slice $X_u$, $u\ge1$, draw a second string $\tau$ by the same rule with fresh coins. Denote the physical orbit of $X_u$ by $Y$. Then
$$
 \begin{aligned}
 \log Z_{2u}\ge I(\sigma;Y)&\ge N\epsilon^2 w e^{-2auE}/8,\\
 \log Z_{2u}\ge I(\sigma;\tau)&\ge N\epsilon^4 w^2 e^{-2auE}/32 .
 \end{aligned}                                                       \tag{3}
$$
One may replace the two strings on the upper side of the second lower bound by signs with the unattenuated means $F_i$. An independent binary channel reduces their strengths. Thus one fixed array tests all positive bands. For the raw output this implies
$$
 w^2\le 8(1+4j/d)e^{2auE}(\log Z_{2u})/N,                            \tag{4}
$$
including $w=0$. For the paired unattenuated strings the corresponding inequality has $w^4$ on the left and $32(1+4j/d)^2 I$ in place of $8(1+4j/d)\log Z_{2u}$.

Here is the conditioning charge. Let $h_i=\mathbb E[F_i\mid\sigma_{<i}]$ and $P_i(X)=\mathbb E[h_i\mid X]$. For any bounded predictor $|h|\le1$ on the earlier signs, let $p$ be its multiaffine extension. Evaluate $p$ at the earlier $\epsilon f_l$ from (1), translated to their disjoint arrays using the one noise $G_0$. At fixed $X$, expansion around $z_l=\epsilon F_l(X)$ gives conditional variance
$$
 \sum_{S\ne\varnothing}|\partial_S p(z)|^2
                    \prod_{l\in S}\epsilon^2\operatorname{Var}(f_l\mid X).
$$
With $1-z_l^2$ as each factor this is the conditional variance of $h$ itself. Each individual ratio is at most one by $|f_l|\le1$, and at most $\epsilon^2 j/[m(1-\epsilon^2)]$. The latter is $wD/4$ with our choice. Hence TH36 (1) bounds the inverse form of $P_i$ by $wD/4$, so $\|\Pi P_i\|\le\sqrt w/2$. This controls the whole history in the actual interacting law, even if some histories are very rare. It gives no uniform bound after conditioning the Wilson field on each history separately.

Let $b_i(\sigma)=\sigma_i-\epsilon h_i$. Conditional binary Pinsker and Jensen give
$$
 2I(\sigma_i;O\mid\sigma_{<i})\ge\|\mathbb E[b_i\mid O]\|^2
$$
for either output $O$. For $O=Y$ the right side is $\epsilon^2\|R^u(F_i-P_i)\|^2$. For $O=\tau$ test the conditional expectation against $b_i(\tau)$, with the same predictor coefficients and norm at most one by mean conditional variance. The resulting pairing is
$$
 \mathbb E b_i(\sigma)b_i(\tau)
 =\epsilon^2\langle F_i-P_i,R^u(F_i-P_i)\rangle
 \ge \epsilon^2 e^{-auE} w/4.
$$
Sum by the chain rule. The physical joint-to-product endpoint density has squared integral $Z_{2u}$ by [TP35](theta35.md) §1, giving the upper bounds. Gauge-pure orbits suffice throughout. For contractible readings invariant under the flat signs, one can instead pass to the orbit under both groups and use the neutral heat. The same Markov and Hilbert–Schmidt calculation then uses the restricted kernel.

## 3. A longer interval for the zero-space test

Take $L=na\to\infty$, $m\to\infty$, with
$$
 2au\sim C\log L,\qquad \log Z_{2u}\le L^{\delta+o(1)},\qquad
 B=3-\delta>0,\quad C>0,\quad \delta\ge0 .                            \tag{5}
$$
For uniform bounded physical supports, $N\gtrsim L^3$. For $j=L^{o(1)}$, $0<\gamma<B$ and $0<e<B/C$ one obtains
$$
 \|1_{[L^{-\gamma},e]}(H)F\|^2
 \le L^{-\min(B-\gamma,B-Ce)/2+o(1)} .                            \tag{6}
$$
Split the interval at $1/\log L$. The lower part spends $L^\gamma$ on the inverse lower endpoint and $O(1)$ on waiting. The upper part spends $\log L$ and $L^{Ce+o(1)}$, respectively. Using the combined worst costs on both parts loses the displayed range. At a growing degree $j\le \min(m,L^{\nu+o(1)})$ subtract $\nu$ from $B$ on the right and in the ranges. A sum of absolute coefficients $K$ instead of one costs $K^2$ in (6). In particular normalization by a tiny vector norm must be paid. Using only $I\le L^{\delta+o(1)}$ on the two unattenuated strings gives exponent $\min(B-2\gamma,B-Ce)/4$ for $j=L^{o(1)}$ by the same split, valid for $\gamma<B/2$. The ordinary heat input in (5) is stronger than needed in both cases.

For fixed polynomials take convergent Gram functions at fixed physical times, including zero, for a countable translated list. This subsequence can be taken first at rational times, since norms are bounded and (2) gives continuity. For example the time-shift norm squared of a polynomial is at most $2ja t$ in the stationary law, and the same estimate controls limits under time rounding. Equivalently take the quotient of formal symbols $(F,s)$, $s\ge0$, by the null space of the limiting form $\langle F,e^{-(s+t)H}G\rangle$. The resulting translation semigroup is positive, contractive and strongly continuous, by passage from each cutoff and (2). Denote its generator by $H_\infty$. By fixed continuous spectral testing, using polynomial approximation in $e^{-H}$ and (6),
$$
 \operatorname{spec}H_\infty\subset\{0\}\cup[B/C,\infty).
$$
This concerns the closed time-translation span of the chosen equal-time polynomials. Indeed every open positive subinterval strictly below the edge has zero weight on the generators and hence on their translates and closed span. Thus for every $v\perp\ker H_\infty$, every wait $T\ge0$ and every $s>0$,
$$
 \langle v,e^{-(T+s)H_\infty}v\rangle
 \le e^{-sB/C}\langle v,e^{-TH_\infty}v\rangle .
$$
A fixed tiny positive overlap still counts. No relative inequality at arbitrarily long waits at each cutoff follows from (6).

For $ab\sim L^p$, $0<p<B$, the estimate also implies
$$
 \dim\ker H_\infty\ \le\ \liminf Z_b.                              \tag{7}
$$
Here the lower limit is along the same Gram-convergent subsequence. To see this take $p<\gamma<B$. On $\mathcal P=1_{[0,L^{-\gamma})}(H)$ the cost of replacing $R^b$ by the identity is at most $abL^{-\gamma}$. On the remaining band up to $e$ use (6), and above $e$ the cost is at most $e^{-abe}$. At fixed positive physical time the high-energy error is at most the corresponding exponential in that time. First take the cutoff limit and then send that fixed time to infinity to see that the $\mathcal P$ Gram matrices converge to the invariant Gram matrices. Polarization and fixed translated linear combinations preserve this conclusion. Each independent invariant direction therefore costs at least $1-o(1)$ in the same trace, as in [VM36](matching36.md) §3. Neutral heat suffices in (7) for neutral generators. A liminf below two gives simplicity on this completion if the constant is included. For the two-string hypothesis alone use $p<B/2$.

A local alternative to the last heat test uses the **same** smoothed readings directly. Center $F$ and compare the two time averages on the two consecutive blocks of $J=\lfloor L^p\rfloor$ samples at integer physical times. Take $p<\gamma<B$ in (6). Writing $\kappa=\min(B-\gamma,B-Ce)/2$, the mean squared difference is
$$
 O(L^{-p}+L^{p-\gamma}+L^{-\kappa+o(1)}).
$$
Indeed the time weights sum to zero so the constant low-band term cancels with an $O(J L^{-\gamma})$ error. The high-energy correlations are summable and the middle band is bounded by (6). The variance of each average tends to the invariant norm squared by the same argument. For independent copies the mean squared difference is twice this variance. Divide the squared difference by 16 to randomize a binary reading, allowing even for centering. The reverse divergence of the product law against the true joint law is at least the independent success probability times $(\min(p,\gamma-p,\kappa)-o(1))\log L$ minus $\log 2$. Thus an $o(\log L)$ upper bound for every member of a linearly total list of bounded equal-time polynomials modulo constants, including products, forces a simple vacuum on the same span. Testing only individual algebra generators would miss a static sign $H$ in the product of two individually mixing readings $S$ and $HS$, with $S$ a fresh fair sign and $H$ an independent fair sign. No such upper bound has been obtained.

There is also a fixed-array version with **no growing-box convergence assumption**. On each finite spatial grid in a matched infinite-volume limit, with disjoint estimator supports at each cutoff, draw the two binary strings at separation $t>0$, with unattenuated means. Finite outcome probabilities converge given the indicated product Gram limits. For each positive band with positive limiting weight in its interior, continuous spectral testing gives a common positive lower bound on $w$. Thus (3) implies $I/N\ge c_{F,d,E}e^{-2tE}$ for all such grids and all $t$. A per-site upper decay $e^{-2tM+o(t)}$ for every member of the total polynomial list after taking the grid-size limsup excludes $(0,M)$ on this span. This argument needs no convergence of the growing-grid predictor coefficients and no real-time locality assumption.

These statements do not establish that products at several different times belong to this span. Conditioning such a product on one end slice introduces, for instance, $F_1R^kF_2$. After propagation the second factor need not have a local estimator on the original links. Uniform small estimator variance for each time separately cannot be multiplied through this conditioning.

## 4. A nonzero calibration, with explicit noise cost

Assume [TH36 §3](theta36.md), including its equal-time high-coupling limit (7), inverse comparison and the V14 and D15 estimates used there. Keep the dyadic $m$, even $n$ with $n/m^2\to\infty$, and its two disjoint spatial cells and face-12 packet functions $\widetilde X_m$. Use $b=\lceil\log(m+16)\rceil$ links for the straight spatial bridge. For all links first use the one noisy array $U+\sqrt m\,G/\lambda$, $\lambda=\sqrt\beta$. Evaluate the two bounded vectors
$$
 v(\widetilde X_m),\qquad v(x)=\int_{S^2}p\sin(\eta p\cdot x)\,dp
$$
on this array. Pair them by the adjoint transport of the noisy bridge, normalizing each noisy bridge quaternion by its length. Any convention at zero has Gaussian measure zero. Average the scalar over the noise to get $A_m$. Use the TH36 smooth radial extension inside the packets. Finally let $F_m$ be the spatial average of $A_m$ over lattice shifts in $[0,\lfloor\kappa m\rfloor]^3$, $\kappa>0$ fixed small. Orthogonal covariance of the noise gives exact gauge invariance. All these supports are contractible, and the averaged reading obeys (1) at $j=1$ and has a deterministic spatial translation modulus $O(|h|_1/(\kappa m))$ in lattice shifts. Set
$$
 Q_m(\beta)=\|R^m(1-R^m)F_m\|^2 .
$$

**Bridge charge.** Write $z=\beta/m$. By conjugation symmetry at a unit quaternion equal to one, and left translation otherwise, the noise-averaged normalized adjoint is the exact adjoint times
$$
 s_z=1-\frac43\mathbb E\frac{|\operatorname{Im}G|^2}{|\sqrt z+G|^2}
     =1-2\int_0^1 v\,e^{-z(1-v)/2}\,dv
     =1-4/z+8(1-e^{-z/2})/z^2 .
$$
Indeed the trace of the adjoint rotation of a unit quaternion is $3-4|\operatorname{Im}q|^2$. Inserting the integral of $\exp(-t|\sqrt z+G|^2)$ for the reciprocal gives $3(1+2t)^{-3}\exp[-zt/(1+2t)]$ after taking the numerator expectation. Change variables to $v=(1+2t)^{-1}$. Hence $0<s_z<1$, and $1-s_z\ge c/(1+z)$ by integrating over the last $1/(2+2z)$ part of the interval. Each copy of the reading is bounded by $s_z^b$ since the bridge and two packets use disjoint links. Thus $Q_m\le s_z^{2b}$. This charge concerns the choice of observable alone and imposes no lower bound on the coupling of a physical Yang–Mills theory.

**High endpoint.** At $\lambda\ge m^9$ the extra noise on a packet leaves a finite, explicitly computable effect. In the TH36 tree gauge the difference between the derivative at the field and at the identity has Hilbert–Schmidt norm $O_{L^2}(m^{15/2})$ by its word estimates. The Hessian operator norm is $O(\lambda m^4)$. Thus the error from replacing the first variation by the identity variation is $O_{L^2}(m^8/\lambda)$ and the Taylor remainder $O_{L^2}(m^8/\lambda)$. To make **both errors vanish**, take $\lambda\ge m^9$ here. The field-dependent gauge rotations preserve the conditional standard Gaussian law. The surviving linear term in each color is $\sqrt m$ times the discrete curl pairing of the independent tangent noise with $f_z=m^2\nabla_3^3 B(z/m)$, where here $z$ denotes a site and $B$ is the TH36 bump. Its component variance is
$$
 D_m=m\sum_z\big((\nabla_1^*f_z)^2+(\nabla_2^*f_z)^2\big)
 \longrightarrow \int_{\mathbb R^3}
 \left(|\partial_1\partial_3^3 B|^2+|\partial_2\partial_3^3 B|^2\right)=D_*.
$$
This follows by summation by parts and a Riemann sum, using link differences without a mesh divisor. At the identity the first variation of transport is multiplied by zero plaquette imaginary part. The three tangent colors are independent with the displayed variance. Gaussian averaging therefore changes $v(X_m)$ to $e^{-\eta^2 D_m/2}v(X_m)+o_{L^2}(1)$ by the sine characteristic function and bounded Lipschitz continuity. The packet noises are disjoint and $s_z^b\to1$ at this endpoint. Consequently
$$
 Q_m(\beta)\ \longrightarrow\ e^{-2\eta^2 D_*} Q_{*,\kappa}>0
 \quad(\lambda\ge m^9)
$$
for small fixed $\eta,\kappa>0$, where $Q_{*,\kappa}$ is the spatially averaged **unsmoothed** TH36 Gaussian limit. Strict positivity at $\kappa=0$ follows from the two Wick contractions in TH36 §3 and persists for small $\kappa$ by continuity. The shifted estimates are uniform by stationarity. There is no nonvanishing assertion from a count of labels.

For any fixed $q$ strictly between zero and this endpoint, continuity on $\beta>0$ gives a first crossing with
$$
 Q_m(\beta_m)=q,\qquad c_q m b\le\beta_m\le m^{18}                   \tag{8}
$$
for large $m$. Continuity follows by the finite-volume simple Perron top and dominated noise integration. The lower bound follows from the bridge charge. At that coupling choose $0<d<E$ with $e^{-2x}(1-e^{-x})^2\le q/2$ outside $[d,E]$. Then $w\ge q/2$ since the reading has norm at most one. From (3) even the two unattenuated binary strings cost at least
$$
 I\ge c'_q L^3 e^{-2auE}\quad(u\ge1).
$$
In particular a strictly positive energy component survives matching on this same family. This lower bound is compatible with a gap. A logarithmic-period upper estimate on the same sequence would have to meet $CE\ge 3-\delta$. There is no argument that a tuning with the lower bound in (8) realizes the intended interacting theory.

## 5. A matching obstruction for the entire smoothed family

In fact the coupling restriction cannot be avoided simply by changing the calibrated packet while keeping this smoothing. For **any** gauge-invariant $A$ of §1 with support on a spatial graph of $V$ vertices on the cubic lattice, $n\ge5$, put $z=\beta/m$ and $b_z=36(e^{4z}-1)$. For $b_z<1$,
$$
 \sup_X|A(X)-c_g|^2 \le
       \exp\!\left(\frac{V b_z^4}{1-b_z}\right)-1                  \tag{9}
$$
for a constant $c_g$ independent of the links. Thus every bounded reading on fixed physical support loses its centered norm when $\beta=o(m^{1/4})$, since $V=O(m^3)$. This includes logarithmic growth of $\beta$. A fixed-degree product and a sum with bounded coefficient first norm of them also lose all variation. This is an obstruction for the stated observations, independent of any prediction about the coupling in a continuum construction.

To prove (9), scale the noisy array to unit noise. Let $p_u$ denote the Gaussian density of mean $\sqrt z\,u$ on one link, $\bar p$ its normalized Haar average over unit quaternions and $\nu=\bigotimes_e\bar p$. Take $c_g$ to be the expectation of the correspondingly rescaled reading under $\nu$. Average the input links over independent Haar vertex gauges $h_v$, writing $u_e=h_vX_e h_w^{-1}$ for $e=(v,w)$. Denote by $\mu_X$ the resulting mixture of product observation laws. Its mean reading remains $A(X)$ by gauge invariance. With a second independent set of gauges giving $u'_e$, Tonelli gives
$$
 1+\chi^2(\mu_X\Vert\nu)=
 \mathbb E_{h,h'}\prod_e(1+k(u_e,u'_e)),\qquad
 k(u,v)=\int\frac{(p_u-\bar p)(p_v-\bar p)}{\bar p}.
$$
The kernel is centered under Haar in either variable. Cauchy gives $|k(u,v)|\le e^{4z}-1$, since convexity of the reciprocal bounds $\chi^2(p_u\Vert\bar p)$ by the Haar average of $\chi^2(p_u\Vert p_w)=e^{z|u-w|^2}-1$.

Expand the product over subsets of links. Any selected graph with a degree-one vertex vanishes after integrating the gauge there in just the first replica. A nonempty surviving connected component has at least four edges since there are no loops, parallel bonds or triangles. There are at most $V6^{2k}$ connected edge sets of size $k$: doubling each edge gives a closed tour of length $2k$ whose visited edge set recovers the component. Sum absolute costs over connected components, then over unordered collections of distinct components by the exponential series, dropping disjointness only for the upper bound. The total single-component cost is at most $V\sum_{k\ge4} b_z^k$. Finally Cauchy against $\nu$ bounds the squared mean change by the chi-square divergence. This argument pays exactly two independent gauge copies at the same deterministic field. Independent Wilson fields are unnecessary.

## 6. Controls, repetition and source scope

* The high endpoint is a gapless control on the supplied Wilson law under the TH36 inputs. Its centered, spatially averaged packet reading has the TH36 §4 second Gaussian chaos multiplied by $e^{-\eta^2 D_*}$ and the spatial averaging Fourier factor at the sum momentum. The latter is continuous and one at zero. The mixed Hessian divided by $\eta^2$ tends to $I/9$ and the two same-packet terms tend to zero. The equal-color coefficient therefore stays nonzero on an open set at arbitrarily small positive total energy, for small fixed $\eta$. TH36 (7) charges those sets. Every fixed positive-time increment ratio tends to one under sufficiently long waiting in this limit, by tilting the positive spectral measure toward its lower endpoint. For each $E>0$ take a compact positive band strictly below $E$ with positive mass. Equation (3) at $2au\sim C\log L$ forces $\liminf\log(\log Z_{2u})/\log L\ge3-CE$ and likewise for $\log I/\log L$ for the *same unattenuated strings*. Send $E$ down to zero. The smoothing and nonzero calibration mechanism alone cannot supply the upper estimate.
* A separate transfer factor with energy $L^{-2}$ changes log heat by at most $\log2$ and is invisible to all the unchanged measurements. Its limiting vector may be a second vacuum in a larger space. Conversely with a visible static sign (7) charges the second unit whenever $p<2$. The trace claim about a static sign refers to a visible generator satisfying the hypotheses of (7). A power estimate on log heat by itself leaves this possibility. The control spectral density $3x^2\,dx$ on $[0,1]$ also gives unit increment ratios tending to one despite finite energy expectation. Neither a bounded inverse cost nor a finite list of fixed waits proves a common contraction.
* The independent trials in a product of degree $k$ are conditionally independent **after** adding covariance $mI_k-\mathbf1\mathbf1^t$. Independent residual noises of variance $m-1$ leave a common covariance of one and change the product. The worst variance ratio grows as $k/m$, as approached by small frequencies of the sum of the arrays. Repeated sites in the predictor calculation cannot be counted as disjoint. A fair sign with arbitrarily weak but fixed private binary responses can be inferred by majority from indefinitely many repeats. The predictors then recover that sign's full energy.
* The proof counts $N$ conditional terms on one trajectory with a common lag and pays the squared attenuation $\epsilon^2$ once against the orbit, twice against the other string. With exact history coefficients, $|b_i(\sigma)b_i(\tau)|\le4$. Its mean is at least $c=\epsilon^2 e^{-auE}w/4$. For relative error $\zeta$ and failure probability $\rho$, $\lceil16/(\rho\zeta^2 c^2)\rceil$ independent draws of a **joint** pair suffice by Chebyshev for one such mean. This omits the cost of learning the predictor. Enumerating all sign prefixes requires up to $2^N-1$ probabilities. Estimating a conditional mean at prefix probability $p$ from independent unconditional pairs by rejection costs $1/p$ draws per accepted sample on average. Here $p\ge[(1-\epsilon)/2]^k$ for a specified length-$k$ prefix, a potentially exponential worst-case budget. Independent opposite slices erase the correlation. Repeating $r$ independent experiments multiplies total information and log heat by $r$ and gives no rate improvement per copy.

The comparison with Levent Alpöge's [November outline](https://alpo.ge/remark.pdf) is methodological. Page 1 and p. 4 items 8–10 propose a chain of order $\sqrt X$ on definite unitary groups to gain multiplicity, distinguishing lift norms, level and divisibility. Item 12 identifies a common Bessel period independent of Hecke characters by a seesaw. Items 14–16 distinguish the cost per lift (the stated preliminary $2/3$ barrier), additional averaging across characters and projected column orthogonality. Page 3 n. 4 qualifies this outline. Here the common objects are the actual stationary measure, conditional noise and one physical period. The usable multiplicity comes from translated readings. There is no Wilson divisibility theorem or automorphic period identification.

Separately read Andrew Sutherland's [December distribution](https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html) and [project-zeros index and statement](https://math.mit.edu/~drew/alpoge-anon-claude/project-zeros/index.html) for Alpöge–Anonymous–Claude and inspected the following Lean modules in the [unofficial mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). M40988.lean 12–28 defines the fourth-power smoothing integral and distinguishes finite-set from truncated bounds. M29208.lean 27–39 and 50–58 gives the displaced and exact weighted comparisons and Frobenius shares. M56340.lean 17–46, w621260, combines the inputs at $m^2$ with explicit $C\ell^{2c+8}/m$ loss. M62381.lean 21–87, w525077, spends $1/2-\delta>0$ before rounding $\sqrt x$ up and fitting both bounds on the prime. M98999.lean 46–102, w979540, separates the $X/Z$ omitted tail and the $(X-x')/x'$ displacement, enlarging the retained set by nonnegativity. The split in (6) similarly accounts for two losses on their own ranges. No arithmetic assertion is used. No Lean replay or comparison with the fourteen archives.

Reused [the source record](reading-alpoge.md), [sources36](sources36.md), TH36, TP35, VM36, MC35 and LI35. For the classical Gaussian comparison see Ivan Nourdin, Giovanni Peccati and Xiaochuan Yang, [Berry–Esseen bounds in the Breuer–Major CLT and Gebelein's inequality](https://doi.org/10.1214/19-ECP241), Theorem 2.3. The special case needed here was derived above. Searches included repository terms Mehler, Gaussian maximal correlation and Wilson smoothing, the open PR query on Wilson smoothing (#10131), and literature on Gaussian correlation and Wilson transfer information. The GitHub code searches were incomplete. No priority claim.

[Finite diagnostic](theta37.py) and [output](THETA37.txt) exercise the noise covariance and product frequencies, exact enumeration of two sign arrays for a three-bit control, bridge quadrature and massless Laplace ratios. No simulation or independent verification of the Wilson limit. Next estimate the information of the unattenuated local strings on the same tuning, determine whether the crossing forces Gaussian behavior, and test norm approximation of several-time words by this one-time sector.
