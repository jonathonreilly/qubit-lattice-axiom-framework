# CQ111. A finite Wilson calibration, a moving local limit and a test of the last low mode

20 December 2026 UTC. Working argument with [IR111i §§2,5](return111i.md), [PV109 §§1–3](phase109.md), [RM111](match111.md) and [CR111 (5)](critic111.md). Independent verification open. No empirical running or framework premise. We distinguish a diagonal limit of ordinary tori from an infinite-volume-first limit. This constructs a moving system of bounded smoothed readings. Its identification with continuum Yang–Mills fields, including full rotation covariance, is open.

## 1. The test

Use the original four-dimensional isotropic pure SU(2) Wilson action $\beta\sum_p(1-\operatorname{ReTr} U_p/2)$ and probability Haar. Take dyadic $m\to\infty$, spacing $1/m$, $s=m^{12}$, $S=s/m$. The large power is for the finite comparison in §2. Denote the ordinary $s^4$ periodic probability by $P$. In §3 we choose a coupling $\beta_m$ at this finite size with
$$
              \tfrac14\log m<\beta_m\le m^{300}.
$$
There is a fixed $\delta\in(0,1/8)$ and a real bounded smoothed gauge-invariant reading $F_m$ in one fixed physical box strictly in positive time, $|F_m|\le1$, such that
$$
 D_m=(\theta F_m)(\tau_{4m}F_m-\tau_{8m}F_m),\qquad
                     E_P D_m\ge \delta/2 .                         \tag{1}
$$
Here $\theta$ is reflection at zero with the appropriate link inversions and $\tau$ is forward time translation. Under the short-distance Wilson comparison of §2, **no heat bound** is used in (1). The resulting subsequential system in §4 is nonstatic. A physical gap in that system is a separate matter.

Use the **same coupling and spatial side** for the following single test. Write $R$ for the full Wilson transfer including both half spatial weights and temporal integrations, divided by its actual top $\lambda_s$. Let $B$ be even with $B/m\sim C_*\log S$ and set
$$
 L=\tfrac14\log(2/\delta),\qquad C_* L=4 .
$$
The sufficient estimate is
$$
  \boxed{\qquad
  P_B=\frac{\operatorname{Tr}R^{2B}}{(\operatorname{Tr}R^B)^2}
                         \ \ge\ \tfrac12-O(S^{-2}).\qquad}         \tag{2}
$$
It suffices on an infinite subsequence. **This estimate is unproved.** Use the phase and extension inputs of RM111, including existence at each coupling of a stationary Gibbs mixture with those component properties. Then (2) implies all of the following on the indicated subsequence.

* $r_1^s\to0$, where $1=r_0>r_1\ge r_2\ge\ldots$ are all eigenvalues of $R$. The four-cube law on the strict interior of the half-side cell agrees in total variation up to $o(1)$ with every stationary Gibbs restriction, uniformly. This includes whole joint records.
* The local limit in §4 therefore matches the infinite-volume-first construction at those couplings. The vacuum is simple and the spectrum on its orthogonal complement is bounded below by $3/C_*$. In particular for each fixed physical increment $D>0$ the norm ratio is at most $e^{-3D/C_*}$ after every wait on nonzero survivors in that completion. The moving reading makes the complement nonempty.
* The band and vacuum arguments apply to every matched bounded local family with fixed widths and positive buffer, including whole products, without selecting directions by their strength in (1). They extend to a larger completion when such tests are total there. The estimate is not a fixed-time norm bound on all disappearing cutoff vectors.

## 2. Two endpoints for bounded observations

Choose a spatial unit box and the time interval $[1/8,9/8]$ in physical units. On the links of this lattice box let $G$ be the indicator that all its plaquettes have nonnegative half trace. The indicator belongs **only to the reading**. Never condition the Wilson measure on $G$. For every real gauge-invariant Borel $|f|\le1$ on the box, take $F$ to be the average of translates of $Gf$ over lattice displacements in $[0,\lfloor \xi m\rfloor]^4$ for a fixed small $0<\xi<1/4$. Its translation modulus in supremum norm is at most $C|z|_1/(\xi m)$ at displacement $z$. Use $D(F)$ as in (1). In the half-side cell translate this whole product to fit in a cell of even width $w=32m$ with margins. Average over $J^3$ spatial placements at stride $w$ with $J=\lfloor s/(2w)\rfloor$. Take the mean of its sixteen reflected images as in PV109 (5), denoting the result by $Y(F)$. Thus $|Y|\le2$ and $E_PY=E_PD(F)$, with no independence of placements.

At $\beta\le\tfrac14\log m$, select $\ge c m^4$ disjoint plaquettes in the unit box with a private edge each, all private edges separated so that no face contains two. Condition on all other links. The selected edges are independent and each density against Haar is at least $e^{-12\beta}$ from the six incident faces. Half of Haar gives negative trace on the corresponding plaquette. Therefore
$$
 P(G=1)\le\exp(-c m^4 e^{-12\beta}),\qquad
 \sup_f E_P|Y(F)|\le2 P(G=1)\to0 .                               \tag{3}
$$

At $\beta=m^{300}$ choose $f$ as in IR111i §5 with a smooth nonnegative bump of positive integral supported in a small subbox of the stated box, of side less than $1/8$, using the tree just on this subbox. The factors with the gate dropped differ in first norm by $o(1)$ by the single-face bound used in IR111i §2 and a union bound over $O(m^4)$ faces. Here are details of the finite version and concentration needed at this endpoint.

For each pair in $D(F)$ one box is reflected and the other is shifted forward. The two local trees move with their boxes. Even at the smallest delay these small boxes have a separation greater than ten times their side. They fit with margins in a common patch of radius $O(r)$, $r=\lceil\beta^{1/36}\rceil$, since $m\ll r\ll s$. In the argument of IR111i §2 steps 1–3, retain the exterior of this patch. On the good exteriors the conditional chart truncation and Gaussian parameter comparison cost $o(1)$ in total variation, uniformly on the retained central ball, including normalization. More explicitly, the exterior exceptions have probability $O(e^{-cu})$, $u=K\beta^{1/70}$, the two omitted conditional tails there cost $O(e^{-cu})$ on good exteriors, and the density errors on the retained chart and ball are $O(\beta^{-1/120})$. One may also average the conditional chart loss before estimating it. The comparison Gaussian marginal on the two boxes is independent of the exterior, since the mean and covariance errors have already been charged. Thus an extra multiplier of absolute value at most one on the exterior changes the comparison to the Gaussian moment **times the mean of that multiplier**, with the same vanishing absolute error. This uses conditioning before the chart integrations, not an inference from convergence of the unconditional two-box law. The bounds are uniform over the shifts used here, with fixed box dimensions and a common larger patch. The local functions discard the patch root frames. Restoring the gates costs $o(1)$ also against such a multiplier.

In the Gaussian calculation on the torus the momentum mesh after scaling is $2\pi m/s\to0$. The multiplier of IR111i §5 is bounded, and the sampled smooth transforms decay faster than every power by lattice summation by parts. The zero mode and an arbitrarily small neighborhood cost $O((\varepsilon+m/s)^4)$ in the covariance at radius $\varepsilon$. Away from there the Riemann sums converge uniformly over bounded physical shifts by uniform continuity on compact sets and the summable tails. Thus at zero smoothing the mean difference tends to
$$
 d_*=[(1+2V)^2-4c(4)^2]^{-3/2}
                 -[(1+2V)^2-4c(8)^2]^{-3/2}>0,                    \tag{4}
$$
where $V,c$ are the explicit integrals in IR111i §5. Indeed the Fourier–Laplace transform is nonzero near the origin, so $c(4)>c(8)>0$. With two displacements of size at most $\xi$ the limits depend continuously on the displacements, by the same integrals. Choose $\xi$ small enough that the mean after smoothing is eventually at least $d_*/2$.

For one image of the average, pairs of translated product boxes at distance $O(r)$ account for $O((r/s+w/s)^3)$ of the ordered pairs. For every other pair use the exterior multiplier just proved, dividing the other product by two. Their covariance is $o(1)$ uniformly. This bounds the variance of each image by $o(1)$ and the same follows for the average of the sixteen images by convexity. Hence for any fixed $0<\delta<\min(10^{-6},d_*/8)$ the displayed choice gives $P(Y\ge2\delta)\to1$.

## 3. Calibration and the hidden level

Fix these $\xi,\delta$. Take $\Phi$ equal to zero up to $\delta$, linear up to value one at $2\delta$, and one thereafter. Fix $0<\epsilon<\min(2^{-20},\delta/100)$. At each finite size choose the **first** $\beta\in[0,m^{300}]$ at which
$$
                         \sup_f E_P\Phi(Y(F))=1-\epsilon .           \tag{5}
$$
For all sufficiently large $m$ this exists by §2. The supremum is continuous because its functions are uniformly continuous in $\beta$ with common modulus bounded by the total variation change of the finite Wilson law. The allowed functions are the same for every coupling, even though the witness at the upper endpoint may use that endpoint's parameters. No monotonicity or attainment is needed. Take an $o(1)$-maximizer $F_m$. Equation (5) gives $P(Y\le\delta)\le\epsilon+o(1)$, so (1) follows from $E_P Y\ge\delta-(2+\delta)(\epsilon+o(1))$. This is a population definition. It gives neither efficient optimization nor a measured running.

Now assume (2). By $P_B\le1/\operatorname{Tr}R^B$ the trace is at most $2+O(S^{-2})$. For $G_s(v)=\log\operatorname{Tr}R^v$ and $d=\log\lambda_s-s^3p$ with the infinite-volume pressure $p$ in the same normalization, PE55 gives
$$
       A=G_s(s)+sd\le15\log(2+o(1)),\qquad md=O(S^{-1}).
$$
Use PV109 (4)–(6) on $D_m$ with its two free parameters both one. For any allowed component $i$, $P$ gives probability at least $e^{-A-1}(1-e^{-1})>2^{-20}$ eventually to $|Y-E_iD_m|\le C/J$. The bound is uniform since $|D_m|\le2$. Consequently
$$
                          E_iD_m>\delta/2                         \tag{6}
$$
eventually in every such component. In fact the lower limit is at least $\delta$. One cannot infer (6) just by replacing a periodic mean by a phase mean.

Suppose along a further subsequence that $r_1^s\ge c_0>0$. For $y=r_1^B$ this gives $1-y=O(B/s)$. Put $z=r_2^B$, $\tau=\sum_{k\ge2} r_k^B$, $T=1+y+\tau$. From (2) and $\sum_{k\ge2}r_k^{2B}\le z\tau$,
$$
         \tau^2+2(1+y-z)\tau\le(1-y)^2+O(S^{-2})T^2 .
$$
Thus $\tau=O(S^{-2}\log^2 S)$. For any $E<5/C_*$ there are at most $2+\tau e^{E B/m}=o(S^3)$ levels through $E$. By RM111 (4)–(7) the integrated weight of every compact positive filter strictly below $5/C_*$ tends to zero on the **infinite-volume** readings $F_m$ before matching. The multiplier for (6) is $e^{-4E}-e^{-8E}$ on the physical generator, with total spectral mass at most one. It vanishes at zero and infinity. By approximation from compact subintervals the limiting upper on (6) after phase integration is at most $e^{-20/C_*}<\delta/2$. This contradiction proves $r_1^s\to0$. Unlike a test assuming two visible phases, this argument also excludes an unseen mode with $r_1^s$ bounded away from zero.

Now $\operatorname{Tr}R^{s/2}-1\le r_1^{s/2-B}(T-1)=o(1)$. Hence $A\to0$ by PE55, and [PV109 (3a)](phase109.md) gives the joint total variation assertion. Taking $E<3/C_*$ and using $T$ itself for the count proves the positive-edge estimate by RM111. For the vacuum, PV109 (2) or (4a) and [MI107 (2)](mixtures107.md) leave only the constant. These last two applications require the totality specified next.

There is a quantitative strengthening. Fix $1/2<p_0<1$. If $1-y\le K S^{-p_0}$ on a subsequence, the same expansion gives $\tau=O_K(S^{-2p_0})$. The exclusion through every $E<(3+2p_0)/C_*$ contradicts (6) because $(3+2p_0)/C_*>L$. Thus
$$
  S^{p_0}(1-r_1^B)\to\infty,\qquad
  A\le C\exp(-c S^{1-p_0}/\log S).                                \tag{7}
$$
Indeed apply $y^{s/(2B)-1}$ in the trace bound above. PV109 (3a) then gives the same form of variation bound, with a smaller $c$. The argument does not need the layer recursion of CY110. The weaker error $O(S^{-2p_0})$ in (2) suffices for this particular $p_0$. In the other direction, for $3/C_*>L$ the bounded trace itself would contradict (6). Fixing $C_* L=4$ leaves room between the two inequalities. For instance the required width allows a buffer just $1/8$ and the elementary necessary condition $\delta\le\exp(-(4+2/8)3/C_*)$ is then satisfied. These checks do not establish simultaneous attainability in Wilson theory.

## 4. What is matched

Take any countable collection of uniformly bounded gauge-invariant families with fixed bounded physical supports (bounds may depend on the family), including the selected $F_m$. Smooth the additional families by normalized rectangular translation averages of all fixed positive rational side lengths, and include signed lattice-axis permutations, all rational translates, constants, conjugates, finite linear combinations and products. The collection may include a countable collection of prescribed probes chosen independently of the calibration. The $F_m$ are already smoothed. Each resulting fixed word has a uniform raw translation modulus $C |z|_1/m$ for lattice translations, by telescoping. Gauge-invariant words involving the same links are evaluated jointly.

On the periodic law extract a common subsequence of moments for this countable generating algebra (use rational coefficients first). Equivalently take a subsequence in the product of the bounded coordinate ranges, testing cylinder polynomials and using uniform polynomial approximation on finite rectangles. The limit is a probability law on the countably many readings. Rounding errors for fixed rational shifts vanish by the translation bounds. Stationarity and reflection identities pass, and translations extend strongly continuously in raw second norm by density. The time-reflected space is the completion of the span of every strictly positive-time buffered word modulo zero norm, with inner product $E[(\theta f)g]$ including conjugation. This is positive since any finite list fits inside a half-period for large $m$ and the two reflected halves have the same conditional law given the two boundary rows. Spatial translations descend to strongly continuous unitaries. Include all real translates fitting the buffers by the uniform continuity and rational approximation. There is no additional sector appended to this completion.

To see the time semigroup directly, rational forward translations are symmetric in this form. For any one buffered word or finite linear combination put $c_j=\|[\tau_{jt}f]\|^2$ at rational $t>0$. Then $0\le c_j\le E|f|^2$ for every $j$ in the limit and $c_j^2\le c_{j-1}c_{j+1}$ for $j\ge1$ by reflection Cauchy and translation invariance. If $c_0=0$ then $c_1=0$ and otherwise $c_1>c_0$ would force unbounded growth. Hence the maps are contractions on the quotient, positive by halving the time. The raw translation bound extends them to a strongly continuous semigroup. By (1) this semigroup has a nonzero positive spectral part. This step applies even without (2), on the **diagonal four-cube sequence only**.

With (2), translate every fixed finite record into the same half-side cell before using the joint variation bound. The same moments then match all the stated volume-first laws and mixtures. The estimates for positive filters and the static projection in §3 apply to each whole word and finite combination. The constant and these words are total by construction. One may instead take a common free ultralimit for all such smoothed families, allowing a nonseparable space. The bounded fixed-word calculations are unchanged. Neither construction proves that a proposed independent continuum algebra is exhausted. In particular no assertion of interacting Yang–Mills identification, full Euclidean covariance or universality of the running follows from a nonzero return.

## 5. Limits, controls and decision

The calibration uses only finite Wilson integrals, with a population supremum. A gate is used so that even the most favorable gauge-invariant function cannot give a low-coupling crossing. A transition in the prevalence of that gate alone could select the scale. At the chosen $\beta_m$, (1) still requires actual motion. At the weak endpoint the response in (4) is itself gapless. The gate cannot make the heat bound follow. A massless free Bose control with the zero oscillator omitted has $\log\operatorname{Tr}R^B\gtrsim(S/\log S)^3$ by the momentum cube of [GA30](activation30.md#limits-and-discrimination), violating (2). A massive field with mass $\mu>3/C_*$ passes (2) on the usual torus, by [MC107 §4](match107x.md). The bare spectrum $(1,e^{-1/(mS^2)})$ also passes (2) yet violates (7). It lacks the simultaneous motion and spatial Gram inputs. In particular proof of (7) cannot use the two-level spectrum alone.

[Finite controls](calibrate111.py) and [output](CALIBRATE111.txt) address the gate, constants, filtered interval and rank count only. This extends the bounded packet choice of [MC35 §4](matching35.md), the variable-family choice of [MA57](match57.md) and the periodic tests of PV109. The calibration here does not assume that all correlations eventually fall below a fixed level at every cutoff. Test (2) **at (5)** next, or disprove it by a positive band strictly below $3/C_*$, using the same periods. If the latter happens, change the calibration. The main open step is the ordinary Wilson heat estimate on that joint sequence.
