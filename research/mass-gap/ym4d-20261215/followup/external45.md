# EL45. What a Gaussian observation of the true Wilson crossing reveals

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, external45. Working argument on the [round 45 input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/4af35afce372449fa52060b378418772b84f62a6). This uses [SG34](score34.md), [OM42](outside42.md) and the elementary fourth moments of [H17.3](heat17.md). No independent review or empirical premise.

**Results.** On the MC35 trajectory, in a fixed initial interval of the localization that produces the Wilson transfer, the information about the gauge orbit of the crossing is of order $n^3t^2/\beta^2$ at precision $t$. This whole order is already forced by the radii of the noisy observations. After the radii the directions cost order $n^3t^4/\beta^2$. The general upper bound retains a winding term. A stopped localization bound using the full posterior covariance operator spends *more* than the available logarithm on the [MC35](matching35.md) crossing. I give the obstruction and a projected alternative below. I do not obtain the projected estimate through the terminal precision.

## 1. Pair, observation and relative variance

Take isotropic four-dimensional pure Wilson SU(2) with action $\beta\sum_p(1-\operatorname{Re}U_p)$, half trace and probability Haar. Use even spatial side $n\ge4$, $N=3n^3$ spatial links, $\beta\ge2$, infinite time first. In temporal gauge write $X,Y$ for two successive spatial slices, $S=X+Y$ in the ambient quaternion coordinates, $\pi=\psi^2 dx$ for the stationary law, $h=M\psi$ for the spatial half weight times the Perron vector. With SG34's transfer normalization their law is
$$
 q(dx,dy)=\|T\|^{-1}h(x)h(y)e^{\beta x\cdot y}dx\,dy.
$$
Let $P$ denote the stationary transfer. Its restriction to gauge invariants is the physical one. Let $\mathcal I$ be the orbit under simultaneous gauge transformations of both slices. Observe $Z_t=tS+B_t$ with independent standard Brownian motion $B$. Use $\mathbb E_t$ for prediction from the path up to $t$. Its sufficient statistic is $Z_t$, by the Brownian bridge decomposition. The posterior likelihood is proportional to $\exp(Z_t\cdot S-t|S|^2/2)$. At $t=\beta$ the mixed term cancels exactly and the endpoints become iid given $Z_\beta$, as in OM42.

For real bounded centered gauge-invariant $f$ use $A=(f(X)+f(Y))/2$, $V_t=\operatorname{Var}_t A$, and
$$
 K_t=\operatorname{Cov}_t(\mathbb E[S\mid\mathcal I,Z_t]),\qquad
 C_t=\operatorname{Cov}_t S .
$$
Conditional variance decomposition gives $K_t\preceq C_t$. For flat-neutral $f$ one may further reduce $\mathcal I$ by simultaneous flat signs. At the actual endpoints
$$
 V_0=\tfrac12\langle f,(1+P)f\rangle,\qquad
 \mathbb E V_\beta=\tfrac12\langle f,(1-P)f\rangle .                 \tag{1}
$$
The negative drift of $V_t$ is $|\operatorname{Cov}_t(A,S)|^2\le V_t\|K_t\|_{\rm op}$. Indeed the posterior expectation of a fixed bounded $A$ has stochastic differential $\operatorname{Cov}_t(A,S)\cdot(dZ_t-\mathbb E_t S\,dt)$ by the quotient rule on the likelihood integrals. The innovation has zero conditional drift and identity quadratic variation. Apply the square rule and use measurability of $A$ on the orbit space. Thus for $H>0$,
$$
 \mathbb E V_\beta\ge e^{-H}V_0-
     \operatorname{osc}(f)^2\Pr\{\textstyle\int_0^\beta\|K_t\|_{\rm op}\,dt\ge H\}.             \tag{2}
$$
Stop when the integral reaches $H$ or at the terminal time. Multiplying $V$ by the exponential of the accumulated integral gives a submartingale up to that stop. The bounded conditional variance pays for the exceptional paths. This adapts the stopped process argument of Huang, Mohanty, Rajaraman and Wu, with the two-slice symmetric reading and the projected score.

For instance a common $H=\log m+B$ with fixed $B$ and exceptional probability $o(1/m)$ suffices at spacing $1/m$ for bounded matched predictions. Apply (1)–(2) to $P^jf$, still bounded with the same oscillation bound. Since $1-P^2\ge1-P$, the squared norms decrease at each step by at least $e^{-B}\|P^jf\|^2/m-o(1/m)$ for bounded oscillation. Iterating for $\lfloor ms\rfloor$ steps gives limiting squared norm at most $e^{-e^{-B}s}$ times its initial value. For a total matched centered bounded family this excludes even extra zero mass and gives energy at least $e^{-B}/2$ on the corresponding complement by spectral positivity. There is no relative conclusion on vanishing outputs with unbounded rescaled oscillation.

## 2. The full covariance bound fails on the actual trajectory

Suppose $\beta\ge c m$ and $n/m^2\to\infty$, as at MC35 under [RH41](rh41.md). Then with probability tending to one,
$$
 \int_0^\beta\|C_t\|_{\rm op}\,dt
       \ge \log\beta+10^{-3}\log m.                              \tag{3}
$$
In particular the use of $C_t$ in (2) fails even at $\beta$ proportional to $m$. This is a failure of a bound, without a conclusion about the actual loss.

For $1\le t\le T=(\log m)/48$ consider the six incident links at each even-parity vertex $v$, denoted by a subscript $v$. These stars partition the edges. Conditional on $S$ the events $|Z_{t,v}|\le 1/100$ are independent and each has probability at least
$c_0 t^{-12}e^{-12t}$ by the 24-dimensional Gaussian density and $|S_v|^2\le24$. Call the minimum lower bound on this interval $p_m\gtrsim m^{-1/4}(\log m)^{-12}$. With probability $1-o(1)$ at each such $t$, uniformly in the choice of $t$, at least $p_m/2$ of the stars as a fraction satisfy the event, by conditional variance or a Bernoulli lower tail. The expected fraction with $\mathbb E_t(24-|S_v|^2)>12$ is $O(1/\beta)$ since $4-|S_e|^2=|X_e-Y_e|^2$ and H17.3 applies to the temporal face. Thus with probability $1-o(1)$ there is a small-field star with $\mathbb E_t|S_v|^2\ge12$.

Changing the central gauge by $-1$ flips this entire star. Pairing the two signs in the posterior gives $|\mathbb E_t S_v|\le24|Z_{t,v}|$. Hence the trace of this 24-coordinate covariance is at least $12-(24/100)^2$, so the operator norm exceeds $2/5$. By Fubini and Markov the good times occupy $(1-o(1))T$ in probability. The same raw bound holds if the small-field threshold is lowered to $m^{-1/100}$ (eventually smaller than $1/100$). The probability lower bound loses at most another factor $c m^{-24/100}$ from ball volume, still leaving $p_m\beta\to\infty$ and $p_m n^3\to\infty$.

In fact this particular obstruction disappears on each such star after projection, even with all other observations fixed. The sign flip at $v$ is still allowed **conditional on the orbit**. Thus the same sign pairing gives
$$
 \operatorname{Tr}(K_t)_{vv}
 \le \mathbb E_t\big|\mathbb E[S_v\mid\mathcal I,Z_t]\big|^2
 \le 24^2|Z_{t,v}|^2 .
$$
Here the trace is of the principal block on the star. For the smaller threshold this is at most $576m^{-1/50}$ versus a raw block norm above $2/5$. This does not bound the collective norm over many stars.

For $t\ge T$ use one fixed vertex and an infinitesimal unit gauge rotation $J$ there. On the star $J^*=-J$ and $J^2=-I$. Invariance of the untilted factors and two derivatives of the gauge change in the posterior normalizer give
$$
 \mathbb E_t\langle Z_{t,v},J S_v\rangle=0,\qquad
 \mathbb E_t\langle Z_{t,v},J S_v\rangle^2
       =\langle Z_{t,v},\mathbb E_t S_v\rangle .
$$
Testing the covariance along $J^*Z_{t,v}$ yields
$t\|C_t\|_{\rm op}\ge1-|\mathbb E_t B_{t,v}|/|Z_{t,v}|$ almost surely at each fixed $t$. The expected positive deficit from one is at most $C(t^{-1/2}+\beta^{-1})$. Indeed off $|Z_{t,v}|<t$ use Jensen, and the small-denominator probability is bounded by $\Pr(|S_v|<2)+\Pr(|B_{t,v}|>t)=O(1/\beta+1/t)$. Integration against $dt/t$ gives an $o(1)$ expected deficit over $[T,\beta]$. Adding the first interval proves (3). Both gauge sign and continuous orbit fluctuations can be useless for estimating invariant $A$. In particular $\langle Z_{t,v},J S_v\rangle$ has mean zero even after fixing $\mathcal I$ and hence gives zero projected score in that direction.

## 3. Information remaining after gauge averaging

For $0<t\le t_0$ with $t_0$ an absolute small constant, write $O=Z_t/\sqrt t$, $r_e=|O_e|$ and $u_e=O_e/r_e$. In nats, for absolute $0<c<C$ and $Ct_0<1$ after increasing $C$ and decreasing $t_0$ if necessary,
$$
 \begin{aligned}
 cNt^2/\beta^2&\le I(\mathcal I;r)\le CNt^2/\beta^2,\\
 cNt^4/\beta^2&\le I(\mathcal I;u\mid r)\le CN[t^4/\beta^2+(Ct)^n].
 \end{aligned}                                                     \tag{4}
$$
Both bounds also hold for the flat-neutral quotient. For the upper bound, restricting the observation to any deterministic subset of links replaces $N$ by its size. This includes a union of separated boxes. In fact
$$
 2 I(\mathcal I;Z_t)=\int_0^t\mathbb E\operatorname{Tr} K_s\,ds.      \tag{5}
$$
To see this, take log likelihoods against pure Brownian motion, first integrating $S$ conditionally on its orbit and then unconditionally. By the logarithm rule the drift in the log likelihood with predictor $b$ is $b\cdot S-|b|^2/2$ in expectation over the true experiment. For each of the two predictors its expectation is $\mathbb E|b|^2/2$. Subtract and use conditional projection. Bounded $S$ justifies the finite-time integrals. Thus (4) bounds a trace integrated in time. It does not give a small maximum eigenvalue uniformly in the volume.

### Radius proof

Given the pair, $O_e$ are independent shifted standard Gaussians. The radius density relative to the central radius law is
$$
 L_d(r)=e^{-td/2}\int_{S^3}\exp(\sqrt{td}\,r v_1)\,dv,\qquad d=|S_e|^2\in[0,4].
$$
Here and below sphere measures have mass one. For $0<t\le1$, $L_4\ge e^{-2}$ and $|\partial_d L_d|\le Ct(1+r^2)e^{2r}$ by pairing opposite signs and bounding the hyperbolic sine, with the continuous derivative at zero. The divergence to the reference $L_4$ is bounded by the squared density difference integrated against the reciprocal reference, hence by $Ct^2(4-d)^2$. Compare the entire conditional radius law with the product of these references, average and use H17.3 for $\mathbb E(4-d)^2\le C/\beta^2$. Subtraction of the marginal divergence proves the first upper bound.

For the lower bound use a set $D$ of at least $N/13$ links no two sharing a spatial plaquette, by greedy coloring. Reveal the preceding slice, $Y$ and $X_{D^c}$ as $W$. Given $W$ the $X_e$ in $D$ are independent on $S^3$ with densities proportional to $e^{b_e\cdot x}$, $|b_e|\le6\beta$, from the four spatial and two temporal plaquettes per link. This uses two consecutive transition kernels, so the Perron factors for the middle slice cancel. Since $r_D$ depends on the path only through $d_D$, which is invariant,
$$
 I(\mathcal I;r)\ge I(d_D;r_D)\ge I(d_D;r_D\mid W)
                   =\sum_{e\in D}I(d_e;r_e\mid W).
$$
For every unit $y$, $\operatorname{Var}(x\cdot y)\ge c/(1+|b|)^2$ under this tilt. In fact the axial coordinate $z$ has density proportional to $\sqrt{1-z^2}\,e^{|b|z}$. For $|b|\ge2$, the variable $|b|(1-z)$ has positive probability bounded below in each of $[1/4,1/2]$ and $[1,3/2]$, by direct substitution and integrability of $s^{1/2}e^{-s}$. This bounds axial variance below by $c/|b|^2$ and each perpendicular variance $\mathbb E(1-z^2)/3$ below by $c/|b|$. Smaller fields follow by bounded density comparison. Now $d_e=2+2X_e\cdot Y_e$. The conditional mean of $e^{-r_e^2/2}$ at given $d_e$ is $e^{-td_e/4}/4$ by Gaussian integration. Its derivative in absolute value is at least $ct$. Binary Pinsker after randomizing this bounded read into a bit lower bounds each information by twice the conditional variance of that mean. Independent copies in the variance identity give the stated lower bound.

### Direction upper bound

Condition on all radii. Given the actual link pair, the directions have independent densities
$$
 L_s(u)=\frac{e^{w u\cdot s}}{\int e^{w v\cdot s}dv},\qquad
 s=S_e,\quad w=\sqrt t\,r_e .
$$
For the upper estimate first use the full simultaneous gauge orbit, which also upper bounds information about its flat-neutral quotient by data processing. The independent vertex gauge rotations are still Haar when conditioning on the orbit and radii. A channel comparison will retain a direction with probability only $O(w^2)$. At $0<w\le w_0$ take $R_s=1+(L_s-1)/(A w)$ with $A$ absolute large and $w_0$ small, so $1/2\le R_s\le3/2$. For any two input laws $a,b$, using subscripts for the mixtures,
$$
 D(L_a\Vert L_b)\le C w^2\int(R_a-R_b)^2\le C' w^2 D(R_a\Vert R_b).
$$
The second inequality follows from the second derivative of $x\log x$ on the given interval. Choose $w_0$ small enough that $C'w_0^2<1$. Replace this channel by a flag open with probability $p(w)=C'w^2$, sending a direction drawn from $R_s$ on opening and a blank otherwise. For $w>w_0$ set $p=1$, $R_s=L_s$. At zero use a blank. For every $w$, $p(w)\le Cw^2$, $R_s\ge c e^{-Cw}$ and $R_s$ and its first two derivatives in $s$, on $|s|\le2$, are bounded by $Ce^{Cw}$ from the formula.

Each replacement can only increase the information about $\mathcal I$ conditional on the radii. Condition also on every *other* channel output, including previously replaced ones. The displayed mixture inequality applies to the conditional input law given $\mathcal I$ versus the one omitting it. The conditional divergence on the right times $p$ is exactly that for the flagged channel. This is the channel comparison step of Polyanskiy–Wu. The flags are independent of the orbit given the radii. Keeping their residual noise is essential for continuous links.

For fixed flags, the observed graph splits into connected components. Given the orbit and radii the component channels factor by the independent vertex gauge rotations. For a tree the output is exactly the product uniform law. Integrate a leaf gauge, using isotropy of $R$ and transitivity of quaternion multiplication, then remove that leaf. For the other components compare to the product over components of the corresponding laws from the flat pair $X_e=Y_e=1$. This reference may depend on the flags and radii. As in the radius proof it suffices to bound the expected conditional divergences.

Fix a component of $k$ edges. Use a spanning tree to set all its tree $X$ links to one. Write $x_e,y_e$ for the transformed links and $d'_e=|x_e-1|+|y_e-1|$. Integrate also a simultaneous Haar conjugation of these links, absorbed in the vertex rotations. Comparing the output density with the flat reference gives the bound
$$
 D_{\rm comp}\le C^k e^{C\sum_e w_e}\Big(\sum_e d'_e\Big)^4 .        \tag{6}
$$
Indeed, at fixed vertex rotations expand the product of $R$ densities at the rotated flat signals. The mean linear displacement after the common conjugation has size at most $(d'_e)^2/2$, since the imaginary part averages to zero and $1-\operatorname{Re} x=|1-x|^2/2$. The quadratic remainder is bounded using the same product derivative bound and the square of the sum of displacements. Integrate over rotations, then square the density difference and divide by the reference, bounded below by $c^k e^{-C\sum w_e}$. A crude version drops the final fourth power by the direct density bounds.

When $k<n$, each non-tree loop has length at most $k$ and zero winding. Sorting its steps in the cover uses at most $k^2$ plaquette swaps. Unitary telescoping and H17.3 on the original unconditioned pair give $\|d'_e\|_4\le C k^2/\sqrt\beta$, including $|x_e-y_e|$ from the temporal face. There is no uniform moment premise under a flag event. Instead fix a possible connected edge set and tree in advance. Given the pair, radii are independent, and
$$
 \mathbb E[p(w_e)e^{Cw_e}\mid X,Y]\le C_1 t
$$
by the Gaussian radius bound. Drop the closed-boundary requirements for this set. Paying the open flags first thus leaves the original fourth moment in (6). The number of connected $k$-edge sets is at most $NC_2^k$, by walking twice along the edges from a chosen start. The graph is simple and bipartite, so every informative component has at least four edges. Sum $N(C_3 t)^k k^{12}/\beta^2$ from four to $n-1$, then use the crude bound for $k\ge n$. This proves the second upper bound.

### Direction lower bound, even after the entire radius record

Take plaquettes 12 with bases having all three coordinates even. These have disjoint links. Select the first link $e$ in direction 1 from each plaquette, giving $N/24$ selected links, no two in one spatial face. Use $W$ as in the radius proof with this new selected set. Read the scalar half traces $B_e$ of the corresponding ordered products of the four observed unit directions, conjugating on reverse traversals. Given $r$ and the pair, the conditional law of the entire $B$ record depends only on $r$ and the orbit, even after quotient by simultaneous flat signs. The independent isotropic direction kernels give this invariance and the plaquette products remove all vertex transformations and flat signs. Thus
$$
 I(\mathcal I;u\mid r)\ge I(\mathcal I;B\mid r)
 \ge I(\mathcal I;B\mid r,W)
 =\sum_e I(X_e;B_e\mid r,W).
$$
The inequality uses conditional independence of $B$ and $W$ given $r,\mathcal I$. For the equality, the selected $X_e$ are conditionally independent after $W$ and all radii, since the radius likelihood is a product of single-link factors. Each plaquette channel then depends on its own selected link with the other inputs fixed. No other selected link occurs in it.

On one plaquette require all four radii in $[1,2]$ and $|S_j|\ge1$ on the three unselected edges. This event is measurable in $r,W$ and has probability bounded below uniformly. The Gaussian radii have this property even for fixed pair. For large $\beta$ use H17.3 on the three edges. On any remaining compact coupling interval the three constraints have positive probability uniformly by imposing them successively with the single-site lower density $e^{-12\beta}$ against Haar.

For the sphere law $L_s$ the mean direction equals
$$
 (w/4)s\,b(w^2|s|^2),\qquad b(0)=1,
$$
where $b$ is analytic near zero by expanding the spherical normalizer and its derivative, with $\int u_i^2du=1/4$. Conditional on the pair and radii the mean plaquette read is the half trace of the product of the four means. Hence on the specified event it equals a factor comparable to $t^2$, independent of $x=X_e$, times
$$
 G(x)=v\cdot(x+y)\,b(w_e^2|x+y|^2),\quad |v|=1,\quad y=Y_e .
$$
Indeed quaternion norms multiply, and the three unselected signals have lengths in $[1,2]$. The selected link density after the radius observation is bounded above and below relative to its original linear tilt by absolute constants on this event. Thus it suffices to lower-bound variance in that tilt by $c/(1+|b_e|)^2$, using the infimum over centering constants.

Here are details guarding against a small perturbation canceling tiny axial fluctuations. Write $a$ for the unit tilt axis (arbitrary for zero tilt), $z=x\cdot a$, $x=za+\sqrt{1-z^2}\,\omega$ with $\omega$ uniform in the perpendicular sphere at fixed $z$. The difference $H(x)=G(x)-v\cdot(x+y)$ has ambient first two derivatives bounded by $Ct_0$ on the unit ball. If $|v\cdot a|\ge1/2$, the derivative of the transverse average of $H$ is bounded by $2Ct_0$. In the term involving $-z\omega/\sqrt{1-z^2}$ subtract $\nabla H(za)$ before taking the average, then use the second derivative bound. Thus the averaged $G$ has derivative of constant sign and magnitude at least $1/4$ for small $t_0$. Use the axial variance from the radius proof. Otherwise the linear term at fixed $z$ has standard deviation at least $\sqrt{1-z^2}/2$, while the perturbation has standard deviation at most $Ct_0\sqrt{1-z^2}$ by subtracting $H(za)$. Averaging the conditional variance suffices. Finally apply Pinsker to $(1+B_e)/2$ randomized into a bit. This proves the remaining inequality in (4).

## 4. Interpretation and controls

At the actual MC35 crossing, the input $\beta_m\ge cm$ and the polynomial upper bound there make the winding term negligible relative to $t^4/\beta^2$ uniformly for $0<t\le t_0$. At fixed such precision the information per physical spatial box in a full $m$-grid is of order $m^3/\beta_m^2$. It vanishes if $\beta_m/m^{3/2}\to\infty$, and diverges for the opposite strict scaling. This is about the **noisy pair**, including local temporal defects. It is not a claim that those defects survive any wait.

For any partition into disjoint coordinate records of this one observation and any ordering, the sum of their conditional informations about the orbit given the preceding records is exactly the total in (4). For directions the entire radius record stays given. In particular the same upper bounds apply if the target is any one common collection of orbit functions, even a compressed code. They do not bound every rare conditional history separately. Independent experiments on independent fields add all information costs. Repeating a read without fresh noise adds none. For $k$ independent noises on the same pair at precision $t$ the sample mean is sufficient with precision $kt$, so the small-precision result applies only through $kt\le t_0$. This does not produce independent copies of a vacuum or permit reusing the initial estimate up to $\beta$.

For a sharp adverse comparison take a Gaussian pair with scalar correlation $0<r<1$ and common variance $r/[\beta(1-r^2)]$. Its density has the same mixed exponential $e^{\beta xy}$. For the linear symmetric read the posterior variance formula is exact with
$$
 C_t=K_t=\frac{v}{1+tv},\qquad v=\frac{2r}{\beta(1-r)},\qquad
 e^{-\int_0^\beta C_t\,dt}=\frac{1-r}{1+r}.
$$
Here the observation sector is the entire pair. For independent modes the operator integral uses the largest $r$. For a free massless Bose comparison on a spatial cube of physical side $L$, delete the zero oscillator and include momentum $2\pi/L$ along one axis. Each real oscillator has stationary Gaussian transfer with first correlation $r=e^{-2\pi/(Lm)}$ at spacing $1/m$, up to a coordinate rescaling. The integrated cost is $\log m+\log L+O(1)$, violating (2)'s sufficient budget along $L\to\infty$. A gapped Gaussian spectrum with fixed minimum energy attains $\log m+O(1)$. A tiny nonzero weight on a slower oscillator can still decide the late ratio. A separate static sign invisible to $S$ leaves all the observations unchanged. If adjoined to the physical states, the two endpoints of that sign are identical even given $Z_\beta$, so the terminal iid argument fails on that enlarged space. An independent two-state slow transfer with second correlation $e^{-1/(mL^2)}$ likewise defeats certification by an incomplete observation. Neither construction changes Wilson dynamics. Neither small initial information nor exclusion of charged observations implies a simple vacuum.

## Sources and next test

Read [GA30](activation30.md), [MC35](matching35.md), [sources44](sources44.md), [AX42](critic42.md), [TR42](tensor42.md), SG34, H17.3 and OM42. The latter uses $Z_\beta/(2\beta)$ at the terminal time. Targeted default-branch and open PR searches for “stochastic localization”, “spectral independence” and “point-to-set” gave no hits. No claim of priority.

* Brice Huang, Sidhanth Mohanty, Amit Rajaraman and David X. Wu, [Weak Poincaré Inequalities, Simulated Annealing, and Sampling from Spherical Spin Glasses](https://arxiv.org/pdf/2411.09075), §6, Lemmas 6.6, 6.8, 6.10 and Remarks 6.7, 6.11. They stop a variance-retaining process when a covariance threshold fails and pay for bounded oscillation on the exceptional paths. Their spherical spin glass regime and covariance estimates are not assumptions here. Equations (1)–(3) treat a two-endpoint law and integrated cost, with a separate derivation above.
* Yury Polyanskiy and Yihong Wu, [Application of information-percolation method to reconstruction problems on graphs](https://arxiv.org/pdf/1806.04195), §4 Theorem 3, (14) and Remark 3, and the edge removal in §3 (11). The less-noisy comparison must hold for every auxiliary input. The mixture proof here verifies it after conditioning on the full radii. We use a noisy open edge, since revealing the exact continuous input may give infinite information.
* Pietro Caputo, Zongchen Chen and Daniel Parisi, [Factorizations of relative entropy using stochastic localization](https://arxiv.org/pdf/2503.19419), proof of Theorem 2.2 around (3.24)–(3.25) and Lemma 4.1. Their integrated covariance estimate uses small interaction or subcritical component bounds and auxiliary tilts. Neither a uniform bound under arbitrary tilts nor that interaction assumption is available from the Wilson observation above.

[Finite checks](external45.py) address the small-channel comparison, gauge averaging, rare-star exponent, radial and Gaussian identities, and a hidden control. They give no asymptotic proof. **Next step.** The [large-volume obstruction](elcheck45.md) prevents a volume-uniform estimate of this kind. On restricted volumes, for example polynomial volumes, and for the flat-neutral orbit, test whether the large eigenvalues of $K_t$ integrated up to $\beta_m$ stay below $\log m+O(1)$ outside probability $o(1/m)$. First isolate $t_0<t\le(\log m)/48$, where the full covariance pays order $\log m$ from the initially invisible gauge fluctuations. One concrete test is to bound the sum of off-diagonal star blocks in operator norm after integrating the vertex rotations, keeping all neighboring observations. The single-star projection in §2 only controls individual diagonal blocks. The trace bound (5) alone does not provide that operator bound. A full-space result also requires any other surviving sector and a nontrivial total matching.
