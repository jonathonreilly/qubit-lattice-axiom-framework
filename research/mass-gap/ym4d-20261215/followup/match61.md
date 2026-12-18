# MA61. A gradient estimate on nested Wilson surfaces

18 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-match61. Same-lineage working argument from [7bb4d96c](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/7bb4d96cd373f38924c84354b012206c55768bab) and [MA60](match60.md). No framework or empirical input. No independent or formal verification.

An exact Wilson estimate sends a prediction across $J$ nested cubical cuts to an additive function of the successive layers. Its squared gradient, divided by its squared norm when the prediction persists, costs order $\beta/J^2$ with **no area, amplitude or rarity factor**. A lower on rare truncations at a single width would make a normalized signal visible to bounded products. A separate Poincaré lower on the additive functions gives a physical edge on the entire buffered raw second-norm completion, including the invariant-space test. Neither implication needs a last crossing or selects a phase. The two lower estimates at growing $\beta$ remain open.

## 1. Actual Wilson predictors

Use any infinite-volume ordinary isotropic four-dimensional SU(2) Wilson Gibbs law $P$ at $\beta>0$, probability Haar and plaquette exponent $\beta\operatorname{ReTr}(U_p)/2$. Identify a link with a unit quaternion and differentiate in the round unit-sphere metric. Write $\mathcal E(H)=E_P\sum_e |\nabla_e H|^2$, counting each unoriented link once.

Let $C_0$ be a closed axis-aligned lattice cube of positive integer width, $C_j$ its enlargement by $j$ in each direction on each face. Take a bounded real gauge-invariant $f$ of all links of $C_0$. The bound can depend arbitrarily on the cutoff. Set $p_0=f$, $p_j=E[f\mid S_j]$ for the tangential surface links $S_j$ of $C_j$, and $Q_j=E p_j^2$. As in MA60 §1 the surface separates the interior from the exterior. In particular $Q_j$ decreases. Do not center unless specified.

For $1\le j\le J$ take all plaquettes having both a link of $C_{j-1}$ and a link outside that link set. Each has exactly one link of $C_{j-1}$. Indeed a varying coordinate leaving the cube puts both vertices at its outer end outside, so the only possible inner link is the opposite one. These mixed plaquette lists are disjoint in $j$. Orient the inner link $u$ and the other three-link path $v$ between its endpoints alike. The exponent is $\beta u\cdot v$. For each listed plaquette, add the display
$$
             Z_p=\sqrt\beta(u+v)+\xi_p,
$$
with independent standard real four-dimensional Gaussians independent of the field. Denote the $j$th list of displays by $Z_j^*$. In the augmented density the mixed factor times the Gaussian density is proportional to
$$
       \exp(-|Z_p|^2/2-\beta+\sqrt\beta Z_p\cdot u+\sqrt\beta Z_p\cdot v).
$$
Consequently $Z_j^*$ alone separates all the inner links from the remaining ones. Given it, the posterior of the inner cube uses just its internal plaquettes and the linear fields $\sqrt\beta Z_p\cdot u$, against product Haar. This follows by first fixing the exterior in the finite Gibbs specification, then canceling the exterior factors in the normalized posterior. The other displays can be integrated away. In order, $f,Z_1^*,S_1,Z_2^*,S_2,\dots,Z_J^*,S_J$ form a Markov chain since each indicated separator splits the two remaining lists, with any shared links at a surface fixed.

Define
$$
    F_j=E[f\mid Z_j^*],\qquad g_j=E[F_j\mid U],\qquad
    G=\sum_{j=1}^J w_j g_j,\qquad W_j=\sum_{i=1}^j w_i,\quad W_0=0
$$
for deterministic nonnegative weights and the entire ordinary link field $U$. Each $g_j$ is a smooth function of only the mixed plaquettes' links, by Gaussian convolution of the bounded predictor. Gauge rotations on the two endpoints act by a common orthogonal map on $u,v,Z_p$. The inner change of variables and Gaussian invariance give gauge invariance of $g_j$. No Gaussian is added to the Wilson action after integrating the displays.

**Finite inequality.** With $D_j=W_j^2-W_{j-1}^2$,
$$
 \boxed{\quad E G^2\ge\sum_{j=1}^J D_j Q_j,\qquad
        \mathcal E(G)\le6\beta\sum_{j=1}^J w_j^2(Q_{j-1}-Q_j).\quad}       \tag{1}
$$
Also $E G=W_J E f$ and $E|G|\le W_J E|f|$. To see the first inequality, $E[g_j\mid S_j]=p_j$, hence $E g_j^2\ge Q_j$. For $i<j$, conditional independence of the displays given $U$ and then the separator at $Z_j^*$ give
$$
                E g_i g_j=E F_i F_j=E F_j^2\ge Q_j.
$$
This calculation needs the same input $f$ at every cut.

For the gradient, differentiate each convolution in its mean. Its derivative vector is $E_\xi[\xi F_j]$ on that list, at fixed $U$. Bessel's inequality on the independent Gaussian coordinates bounds its squared length by $\operatorname{Var}(F_j\mid U)$. The derivative of the **whole list of means** has squared operator norm at most $24\beta$. The squared speed for each mean is at most $4\beta$ times the sum of squared speeds of its four links, by quaternion isometries and Cauchy. Each link is in at most six listed plaquettes over all radii together. Finally
$$
   E\operatorname{Var}(F_j\mid U)
     \le E\big|F_j-(p_{j-1}+p_j)/2\big|^2=(Q_{j-1}-Q_j)/4.
$$
Indeed $p_{j-1}-F_j$ and $F_j-p_j$ are orthogonal by the separating display. This proves (1). For example $w_j=1/J$ gives $E G^2\ge Q_J$ and $\mathcal E(G)\le6\beta(Q_0-Q_J)/J^2$. The surface gradients can overlap, so merely adding their separate upper bounds without the common derivative estimate would need justification.

## 2. From an ordinary lower to the entire edge

Use inverse spacing $m\to\infty$. Fix $s>0$ and choose the single list of weights
$$
      a=s^2/m^2,\qquad w_{j+1}^2=1+aW_j^2,\qquad w_{j+1}>0 .         \tag{2}
$$
If $E f=0$ and the following lower holds on this $G$, then
$$
       \mathcal E(G)\ge 6\beta a E G^2
                 \quad\Longrightarrow\quad
           w_{J+1}^2 Q_J\le Q_0 .                                  \tag{3}
$$
Indeed $w_{j+1}^2-w_j^2=aD_j$, so (1) telescopes after summation by parts. More generally the error is additive. If $\mathcal E(G)/(6\beta)\ge a E G^2-\epsilon$, the right side becomes $Q_0+\epsilon$. Thus it suffices to test the displayed sums themselves, without a lower for general smooth functions. At $J/m\to T<\infty$, $w_{J+1}\to\cosh(sT)$. In fact $x_j=sW_j/m$ satisfies the forward Euler scheme with step $s/m$ for $x'=\sqrt{1+x^2}$ from zero. The exact solution is $\sinh$. The right side is 1-Lipschitz, and iterating the local $O_T(m^{-2})$ error through $O_T(m)$ steps proves convergence.

Take the volume-first translation and reflection positive laws and normalized positive transfer $R[1]=[1]$ of [MA57 §§1–3](match57.md), without its crossing assumptions. For every fixed $T$ in an unbounded list, ask for the lower in (3) up to $\epsilon=o(1)$ at $J=\lfloor Tm\rfloor$, on centered unit raw inputs in cubes of any fixed bounded physical width. The cutoff threshold can depend on that width and $T$. A real future reading fits in such a cube on the future side. Its reflected partner across gap $J+1$ belongs to the exterior. Conditional Cauchy therefore gives
$$
        0\le\langle[f],R^{J+1}[f]\rangle
             \le \sqrt{Q_0 Q_J}\le \operatorname{sech}(sT)+o(1)
                                                                  \tag{4}
$$
for raw units. Truncation and recentering at fixed cutoff extend (4) to arbitrary raw units, given the uniform test on bounded inputs. The positive spectral representation gives the same limit for the adjacent rounding, since $x^J(1-x)\le1/(J+1)$ on $[0,1]$.

Pass at fixed $T$ on the common buffered translated Grams of MA57 §3. Existence of their strongly continuous completion uses the stated axial and momentum bounds, or must be provided separately. For any centered generator of raw norm at most $B$ the limiting squared weight in $[0,E]$ is at most $B^2 e^{TE}\operatorname{sech}(sT)$, zero for $E<s$ on sending $T$ through the list. Density removes the restriction to individual generators. The constant spans the kernel, and the norm of the physical semigroup on the whole orthogonal complement is at most $e^{-s\tau}$ at every increment $\tau>0$, also on normalized states after arbitrary waits. This gives no assertion for extra sectors outside this completion.

There is a single-width version. Test (3) at just $J=\lfloor T_0m\rfloor$, $T_0>0$, on all the indicated cube sizes with the same $s$. Start the next test at $C_J$ with the normalized $p_J$ if nonzero. Its next predictor is the original $p_{2J}$ after restoring the normalization. Iterate any fixed number of times before taking the cutoff limit. This suffices for edge $\log\cosh(sT_0)/T_0$ and simplicity. No bound at physical widths growing with the cutoff is needed. This route bypasses the heat estimate of [GA30](activation30.md), whose upper is a separate open problem.

## 3. Nontrivial bounded products from a rare lower

Assume only a centered raw unit witness $f$ in a future cube of width $O(m)$ with reflected pairing at gap $m$ at least $q-o(1)$, $0<q<1$. It need not maximize. It can be made bounded separately at each cutoff with $o(1)$ error in raw norm. Use $J=m-1$ and (2) with a **separate** $s_r$ such that $z=\operatorname{sech}(s_r)<q$.

The following is sufficient. For all sequences of bounded raw unit inputs $h$ on events of probabilities $p\to0$ in the same cube, form $G$ from $h$ and
$$
     H=(|G|-W_J p^{1/4})_+,\qquad
     \frac{\mathcal E(H)}{6\beta}\ge (s_r/m)^2 E H^2-o(1).          \tag{5}
$$
Here $h$ need not be centered. This is a small-set lower on the **ordinary** marginal. Indeed $P(H>0)\le p^{1/4}$ by the first moment in §1. One stronger test is a Rayleigh lower $6\beta s_r^2/m^2$ for all Lipschitz gauge invariants supported on sufficiently small probability events in the layer union. Positive-part derivatives in (5) are almost everywhere derivatives, equivalently obtained by Lipschitz approximation.

By raw contraction $\|G\|_2\le W_J=O(m)$, and $\|H-|G|\|_2\le W_Jp^{1/4}$. Thus (5) and $\mathcal E(G)\ge\mathcal E(H)$ give (3) with $o(1)$ error even without centering. Hence $Q_J(h)\le z^2+o(1)$, and the uncentered reflected pairing of $h$ at gap $m$ is at most $z+o(1)$ by (4)'s finite Cauchy step.

Discard $f\mathbf1_{|f|>B}$ and center both pieces. The discarded raw norm before centering is at most one and its support probability at most $B^{-2}$. Whenever nonzero normalize it before using (5). Its centered reflected pairing has iterated upper limit at most $z$, since subtracting the mean removes a square. Otherwise a diagonal sequence $B\to\infty$ and cutoffs tending to infinity contradicts the rare bound. The triangle inequality in the positive reflected form at gap $m$ now gives
$$
  \liminf_{B\to\infty}\liminf_{\rm cutoff}
    \langle[f_B],R^m[f_B]\rangle\ge (\sqrt q-\sqrt z)^2>0,\qquad
    f_B=f\mathbf1_{|f|\le B}-E[f\mathbf1_{|f|\le B}].              \tag{6}
$$
Fix one large $B$, shift by $\lceil m/2\rceil$ into the future and use the small forward spacetime average of MA57 §3. The buffer controls high energies, and the cited cone controls spatial momentum on each bounded energy band. Thus the average loses arbitrarily little reflected norm while its raw translates have a deterministic modulus from the boundary fraction. Diagonal extraction of bounded products gives a nontrivial continuous local system, with simplicity and an edge if §2 holds there. At $q=1/64$, $s_r=5$ suffices, i.e. the stronger small-set threshold is $150\beta/m^2$. Requiring this same constant for **all** inputs at this width would contradict the initial signal by (4). The ordinary lower may have a much smaller constant.

## 4. A bounded test with one ordinary starting field

Here is a sufficient lower using just escape probabilities under a local reversible diffusion, with no infinitesimal-time limit. Sample $U$ from $P$. Freeze the links outside $C_{J+m}$. Starting at $U$, evolve the remaining links by the finite-dimensional Langevin diffusion with generator
$$
        L=\Delta-\nabla V\cdot\nabla,\qquad
        V=-\beta\sum_{p\ \mathrm{touching\ a\ free\ link}} \operatorname{ReTr}(U_p)/2.
$$
Write $U'$ for the field at **algorithmic** time $t=c m^2/\beta$, $c>0$. Smooth ellipticity on the finite compact product gives the heat semigroup. Integration by parts against the Gibbs density makes $-L$ nonnegative self-adjoint with quadratic form the sum of free squared gradients. The conditional initial law is exactly this stationary density by the Gibbs property. Thus the two fields are exchangeable also after integrating the pins. The extra width $m$ is optional padding. The marks below use only free links.

For $H\ge0$ a Lipschitz mark, suppose that for every positive-probability level $A=\{H>u\}$, $u\ge0$, up to Lebesgue null levels,
$$
          P(U'\notin A\mid U\in A)\ge\alpha,\qquad 0<\alpha<1 .
$$
The probability integrates the pins. For $M=E H^2>0$, $B=E H(U)H(U')$, integrating in the level of $H^2$ and using Cauchy gives
$$
      \alpha M\le\tfrac12 E|H(U)^2-H(U')^2|\le\sqrt{M^2-B^2}.
$$
The spectral measure of $-L$ on $H$, averaged over pins **before** dividing by $M$, has mass $M$ and first moment $\mathcal E(H)$. Spectral Jensen gives $B/M\ge\exp[-t\mathcal E(H)/M]$. Consequently
$$
       \frac{\mathcal E(H)}{M}\ge
        \frac{\beta}{c m^2}\log\frac1{\sqrt{1-\alpha^2}}.             \tag{7}
$$
At $c=1/300$, $\alpha=4/5$, the coefficient $300\log(5/3)>150$ suffices for (5) at $s_r=5$. Conversely if this gradient threshold fails, a superlevel set of probability at most $p^{1/4}$ has escape below $4/5$ at that time. To test (3), use the two marks $(G-b)_+$ and $(b-G)_+$ at a median $b$. Their energies sum to $\mathcal E(G)$ and their total second moment dominates $\operatorname{Var}(G)$. Thus any common $\alpha>0$ on those levels suffices for $6s^2\le c^{-1}\log(1/\sqrt{1-\alpha^2})$. The ordinary and rare escape thresholds need not coincide.

A rate-only assumption on the auxiliary diffusion would miss the rare clause. For a comparison chain refreshing an entire finite probability space at rate $\lambda$, escape from mass $p$ is $(1-e^{-\lambda t})(1-p)$. The first nonconstant rate is always $\lambda$. Taking $\lambda t=1$ and $p\to0$ misses $4/5$ even though every event of mass at most $1/2$ meets a fixed positive escape lower. This is only a comparison of the two proposed tests.

### A discrete Wilson experiment

The diffusion in (7) can be replaced by finitely many exact single-link proposals. Let $d$ be the number of free links of $C_{J+m}$ and take $\beta\ge1$. On the stationary field make a lazy Metropolis step $K$. With probability one half do nothing. Otherwise pick a uniform free link, propose moving by geodesic length $\ell=1/\sqrt\beta$ in a uniform unit tangent direction, and accept with probability $\min(1,e^{V(U)-V(\text{proposal})})$. For this kernel,
$$
        0\le K\le I,\qquad
        \langle H,(I-K)H\rangle\le
        \frac{e^{3/4}}{12\beta d}\mathcal E(H).                    \tag{8}
$$
In fact uniform Haar position with uniform tangent is a uniformly distributed orthonormal two-frame in $\mathbb R^4$. Rotating this frame preserves its law, also with reversal of the velocity. Thus the proposal is symmetric. Metropolis gives reversibility and laziness gives positivity. For a chosen link the Dirichlet integral has factor $1/4$ times the squared difference times the smaller endpoint density against Haar and tangent measure, with the other links fixed. Along the unit-speed geodesic write $b$ for log conditional density. The six touching plaquettes give $|b''|\le6\beta$, hence at every intermediate point
$$
        b(t)\ge\min(b(0),b(\ell))-6\beta\ell^2/8.
$$
This follows by linear interpolation. Bound the squared difference by $\ell$ times the integral of squared directional derivative and replace the smaller density by at most $e^{3/4}$ times the intermediate density. Frame rotation at each intermediate time restores uniform position and tangent. The tangent average of the squared derivative is one third of the squared link gradient. Sum over the uniform choice to obtain (8).

Test the same levels after $N=\lceil d m^2/100\rceil$ such steps. The same layer integral gives $\langle H,K^N H\rangle/M\le\sqrt{1-\alpha^2}$. Spectral Jensen on $[0,1]$ and (8) imply
$$
     \frac{\mathcal E(H)}{M}\ge
         12e^{-3/4}\beta d\left[1-(1-\alpha^2)^{1/(2N)}\right].      \tag{9}
$$
The coefficient in units $\beta/m^2$ tends to $1200e^{-3/4}\log(1/\sqrt{1-\alpha^2})$, above 150 at $\alpha=4/5$. Hence the discrete version also suffices, with any strict margin in choosing the ordinary $s$. The $N$ steps cost at most $N$ local proposals conditional on one ordinary start. Together they give one draw of the exit pair. A test of these levels still requires evaluating the nested posterior integrals.

## 5. Attempts to break the test

**One actual range.** On ordinary periodic cubic tori of side at least four, $0<\beta<1/12$, all smooth functions satisfy $\mathcal E(G)\ge(2-24\beta)\operatorname{Var}(G)$. In the round metric Ricci is 2. Along a product geodesic each link or inverse has speed $l_e$ and acceleration of length $l_e^2$. Twice differentiating a plaquette bounds its absolute second derivative by $(\sum_{e\in p} l_e)^2\le4\sum_{e\in p}l_e^2$. Sum the six incidences per edge for the bound $24\beta$ on the Hessian of the negative log density $V$. For the weighted Laplacian $L=\Delta-\nabla V\cdot\nabla$, differentiating $|\nabla u|^2/2$ in a normal frame and commuting the third derivatives gives
$$
 \tfrac12 L|\nabla u|^2-\nabla u\cdot\nabla Lu
  =|\nabla^2 u|^2+(\operatorname{Ric}+\nabla^2 V)(\nabla u,\nabla u).
$$
Integration against the normalized density kills the first term on the left and turns the second into $E(Lu)^2$. Apply to a first nonconstant eigenfunction, available by compact ellipticity and connectedness, to get the claimed constant. Pass to any periodic weak limit on local smooth functions. Hence at this fixed coupling (3) holds with $a=(2-24\beta)/(6\beta)$. The recurrence gives exponential decay in lattice units since $W_1=1$ and $W_{j+1}\ge(1+\sqrt a)W_j$. This yields no nontrivial continuum scaling. At large $\beta$ the curvature argument itself fails. Vary one link only with all six incident plaquettes equal to $-1$, realized by one negative link in the identity field. The Ricci plus potential Hessian in a unit direction there is $2-6\beta$. This rules out a pointwise strictly positive curvature bound with this metric for $\beta\ge1/3$. It leaves (3) and (5) undecided.

**Discriminating controls outside Wilson.** Consider stationary Gaussian chains $X_{j+1}=rX_j+\beta^{-1/2}\xi_{j+1}$ with standard independent noises and $r=e^{-g/m}$, $g>0$. The covariance on every finite list of distinct sites has operator norm at most $1/[\beta(1-r)^2]$ by the row sum of $r^{|i-j|}/[\beta(1-r^2)]$. Linear change from standard Gaussian gives the gradient Poincaré lower $\beta(1-r)^2$ and the rare Rayleigh lower $\frac12\beta(1-r)^2\log(1/p)$ for support probability $p$. For completeness, under standard Gaussian use $P_t f(x)=E f(e^{-t}x+\sqrt{1-e^{-2t}}\xi)$. Differentiation and Gaussian integration by parts give $-\partial_t E[P_t u\log P_t u]=E[|\nabla P_t u|^2/(P_t u)]$. This is at most $e^{-2t}E(|\nabla u|^2/u)$ by conditional Cauchy. Integrate for $u=h^2+\epsilon$, send $\epsilon$ down to zero, and use Jensen on the support to get the rare bound. Expansion at $h=1+\epsilon f$ gives Poincaré. Bounded smooth approximation suffices. The normalized coordinate has physical rate $g$, and Hermite polynomials of degree $k$ have rate $kg$ by conditioning their exponential generating function.

Now take independent chains $g_k=1/k$. A normalized coordinate at a single time has scaled gradient quotient $(m^2/\beta)\mathcal E=m^2(1-r_k^2)$, tending to zero for $k/m\to\infty$. The product system is gapless. The unit sum of the normalized coordinates weighted by $2^{-k/2}$ has reflected return $\sum_k 2^{-k} e^{-T/k}$. Its fixed-increment ratio tends to one after long waits since the tilted mass above any positive rate vanishes. In contrast the single gapped coordinate has ratio $e^{-g\tau}$ at every wait. A separate rare Bernoulli chain of mass $p\downarrow0$ and refresh probability $1-e^{-g/m}$ has raw unit centered return $e^{-g}$ at gap $m$, but every uniformly bounded centered one-site return vanishes. Its normalized rare indicator has uncentered pairing $e^{-g}+(1-e^{-g})p$. It violates the needed rare upper when $z<e^{-g}$ despite its positive rate. These controls test the gradient scales or the logical inferences separately. They do not model the Wilson plaquette displays.

**Sampling and decision.** For a unit input bounded by $B$, $Q_j$ can be read by two conditionally independent completions at the same $S_j$. Their product has second moment at most $B^2$ by conditional Jensen and the unit norm. Thus $\lceil B^2/(\eta\delta^2)\rceil$ independent repetitions of the entire experiment suffice for additive accuracy $\delta$ with failure probability at most $\eta$ by Chebyshev, assuming exact draws. Reusing a pin does not average its conditional squared mean. For an event of known mass $p$ in (7), the ordinary indicator of exit divided by $p$ has second moment at most $1/p$. With independent complete draws $\lceil1/(p\eta\delta^2)\rceil$ suffice at the same accuracy. Neither count prices exact preparation or numerical diffusion error. A fully revealed rare indicator normalized by $1/\sqrt p$ has variance $1/p-1$ for that read. The Gaussian coordinates and the $J$ layers give no independent Wilson repetitions. This estimate does not certify either uniform lower.

Keep (5) for matching, and the single-width (3) on the untruncated sums for the full edge. Test the finite protocol (8)–(9) on the levels of the specified finite-cube posterior convolutions under their true Wilson marginal. A persistent normalized prediction forces the explicit low-gradient function in (1). A fixed positive deficit in the scaled inequality along normalized inputs would defeat the corresponding lower even with the allowed vanishing error. A pointwise Hessian comparison already fails at the center defect above. No growing-coupling lower, total continuum Yang–Mills field identification or statement for general gauge groups follows here.

## Search and credit

Main code queries “Wilson rare mixing”, “Wilson hypercontractivity” and “Wilson Poincare Langevin” returned no hits. Open PRs for “Wilson rare” and “Wilson Poincare” were empty. “Wilson mixing” returned [#10131](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10131) on chirality and doublers. Compared [MA59](match59.md), [CR60 §2](critic60.md), MA57 §§1–3, MA58 §4, MA60 §§1–4, TT60 §§1–3 and the distinct saved [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md) readings. No arithmetic input. Literature search included Euclidean infinite divisibility and Poincaré estimates for lattice Yang–Mills. Hao Shen, Rongchan Zhu and Xiangchan Zhu, [Lemma 4.1, (4.2)–(4.4)](https://arxiv.org/pdf/2204.12737#page=17) differentiate along invariant directions to bound the action Hessian. [Corollary 4.11, proof at (4.26)](https://arxiv.org/pdf/2204.12737#page=28) splits the covariance into an evolved product error and two decaying variances. Their derivative and support costs and strong-coupling hypotheses do not imply the growing-coupling estimates here. The finite curvature calculation above is in the unit-quaternion normalization. The nested-cut proof does not invoke a stochastic dynamics theorem. Compare the square-root dependence in David Gosset and Yichen Huang, [Theorem 1, proof (9)–(15)](https://arxiv.org/pdf/1509.06360#page=3). A product of layers of local projections preserves a separated matrix element up to a degree fixed by the separation. Their shifted Chebyshev polynomial is one at the top and small on the remaining interval. Their projector assumptions do not supply the Wilson gradient lower. Here (2) uses positive weights on actual predictions.

Run [match61.py](match61.py) with Python and SciPy. It counts mixed faces, evaluates an Ising analogue of the Gaussian separator and a six-equal-staple Wilson link by deterministic quadrature, and tests the recurrence, the escape comparison and late ratios. Quadrature diagnostics have no certified error bound. The tests do not evaluate the proposed Wilson lower bounds.
