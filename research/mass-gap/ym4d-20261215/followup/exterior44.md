# EH44. A lower heat bound at every period up to the packet scale

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead44. Working argument on [SHL44](shell44.md), [MW44](matching44.md) and their stated local Wilson inputs. Uses the information mechanism of [HI39](heat39.md) and the seed propagation of [LC43](liftcheck43.md). No independent or formal verification. No empirical inputs.

## 1. Three consequences on the ordinary cylinder

Take pure four-dimensional isotropic Wilson SU(2), probability Haar, half trace and action $\lambda^2\sum_p(1-\operatorname{Re}U_p)$, $\lambda=\sqrt\beta$. Take the time length infinite first at each even spatial side $n$. Use the actual gauge-invariant Perron-normalized transfer $R_n$ on the stationary law $\pi_n$, and its flat-neutral projection $\Pi_0$. Write
$$
 Z_j^0(n)=\operatorname{Tr}\Pi_0 R_n^j,\qquad
 \rho_n=\|R_n|_{\Pi_0\mathcal H\ominus{\bf1}}\|,\qquad
 p=37/36-\delta,\quad 0<\delta<1/100\ \text{fixed}.
$$
Subject to the local inputs the following hold.

* There exist $c>0$ and $K,\lambda_0<\infty$ depending at most on $\delta$ and fixed choices, such that
$$
  \boxed{\quad \lambda\ge\lambda_0,\quad 1\le u\le\lambda^p,\quad n\ge K u
     \quad\Longrightarrow\quad \log Z_{2u}^0(n)\ge c(n/u)^3 .\quad}    \tag{1}
$$
Here $u$ is integral. Neither a seed nor coupling monotonicity is imposed.
* For **every** dyadic $r\to\infty$, $r\le\lambda^p$, $n/r\to\infty$, a bounded neutral reading gives a centered cut vector $g_r$ of nonvanishing limiting norm. Put $C_r(k)=\langle g_r,R_n^k g_r\rangle$. For $k/r\to T\ge0$ finite it converges to a strictly positive function $C(T)$ with $C(T)\sim A T^{-8}$ as $T\to\infty$, $A>0$. Moreover
$$
 \frac{C_r(k+j)}{C_r(k)}\longrightarrow1
 \quad(k/r\to\infty,\ j/r\to t>0),\qquad
                 r(-\log\rho_n)\to0 .                              \tag{2}
$$
This is a visible obstruction at those spacings, including after arbitrary long waits.
* For every fixed $B<\infty$, at all sufficiently large $\beta$ and **every** $16\le s\le B\lambda^p$ divisible by eight,
$$
             Z^0_{s/4}(s)-1> 5\cdot10^{-5}.                         \tag{3}
$$
The constant is only a consequence of the conservative LC43 threshold. This is on the smaller box itself even though the test giving (2) needs $n/r\to\infty$.

For instance take spacing $1/m$, $L=n/m\to\infty$ and $2u/m\sim C_*\log L$ with $C_*>0$. If $u\le\lambda^p$, the lower bound is of order at least $(L/\log L)^3$, excluding [GA30.5](activation30.md#limits-and-discrimination) even in the neutral sector. This covers $\beta=m^{b+o(1)}$ with **any** fixed $b>72/37$ and $\log L=m^{o(1)}$ by choosing $\delta$ small enough. Formula (2) on the scale $m$ when dyadic needs no condition on $\log L$. The [DC44 §5](driftcheck44.md) upper bound on the positive stationary MC35 crossing is outside this exclusion in general. No sign of its spectral edge is inferred.

## 2. Fill in the shorter scales

We use the signed characteristic comparison [SHL44 (1)](shell44.md) for all dyadic $r\to\infty$, $r\le\lambda^p$ and $n/r\to\infty$. Thus for a real deterministic array $|w|\le C r^{-2}$ on a fixed multiple of the $r$ cell, $F^T=\lambda\operatorname{Ad}_T\operatorname{Im}U_p$ on positive faces, $Z=\langle w,F^T\rangle$, $P=dd^*\Delta^{-1}$ on infinite-lattice two-forms, and $v=\langle w,Pw\rangle$,
$$
 \sup_{|H|\le1}\left|\mathbb E H(e^{it Z}-e^{-t^2v/2})\right|
       \le C D^{-2}+o_D(1).                                        \tag{4}
$$
The multiplier is any reading in links outside a concentric box of side $C_*'Dr$, for large fixed dyadic $D$. Frequencies are bounded. A fixed number of dyadic trees can be brought to a common root by their actual short prefixes as in SHL44, allowing signed axis orders. The comparison includes the bounded first moment there. It is a bound in the original law against bounded tests, with no division by the probability of an exterior event.

SHL44 already proves the necessary compact test and tree changes when $r\ge\lambda^{9/10}$. For smaller $r$ use the following two arguments. At **every** scale first prove [SHL44 (2)–(8)](shell44.md) giving a first moment on the same cell. Only after that uniform bound is available use it at $Dr$ with slack $\delta/2$ to obtain (4). This order avoids a gap when $Dr$ changes regimes.

**Intermediate range $r^{10/9}\le\lambda\le r^5$.** Use dyadic $M\asymp r^{9/10}$ in place of the previous chart side. Then $M^{6/5+.01}\le\lambda\le M^{10}$ eventually, also for fixed multipliers, and $M\log r=o(r)$. Here is what is used from the earlier calculations at this modified side.

1. [TB41 (1)](tree41.md) and [AF41 (4)](averagedframe41.md) apply on the patch with these exponents. In [WB43 §§1–4](bccheck43.md) the local absorption costs $O_{\log}(M/\lambda)=o(1)$, the annulus iteration and the Hessian in (7) have relative error $O(M^{-1/10})$, and $M^2/\lambda^2=O(M^{-1/10})$. The logarithmic path maximum and the Poincaré estimates there use the same chart regime. For the seam comparison use its (9) by doubling only through fixed multiples of $Dr$.
2. In MW44 §§1–4 the estimates up to the scalar $c_1+c_2$ use these local conclusions, the ratio $M/\lambda$ with power slack, and polynomially bounded cutoffs. The terms $\lambda^{-1},M/\lambda^2,M^2/\lambda^3$ in (2) all cost $O(\lambda^{-1})$. In §5 the step requiring $\lambda/M^2\to0$ was to identify a pair of **constants** of infinite-lattice Taylor contractions. Retain that identity proved on the original admissible sequence, or use the explicit derivative in [CC44](chartcritic44.md). Neither constant depends on the current $M,\lambda$. No testing of the scalar on a patch with $M^2\ll\lambda$ is required.
3. In MW44 §6 and SHL44 §2 put $\tau=M/r$. The three global costs, ignoring fixed powers of logarithms, are
$$
   \frac{\tau^{-3}\sqrt M}{\lambda},\quad
   \frac{\tau^{-1}M^{9/10}}{\lambda},\quad
   \frac{\tau^{-5}}{\lambda}.
$$
Their numerator powers in $r$ are $3/4,91/100,1/2$, each below $10/9$. The arbitrary-array tree change in WB43 §5 costs the first of the three. These computations also give the compact score for rough weights, since the first potential difference $O(\log(2r)/r^2)$ fits $O(1/(rM))$.

**Large $\lambda\ge r^5$.** Use elementary Haar differentiation directly. We give details since neither a polynomial upper bound on $\lambda$ nor a posterior Gaussian estimate is needed. Use a single corner tree in a box of side $O_D(r)$ containing all compact sources in its interior, including their cutoff annuli. As in SHL44 an incoming path of $O_D(\log r)$ straight runs in this lift is allowed. Put $G_x=T_x$, $V_e=G_x U_e G_y^{-1}$ for $e=xy$, $A_e=\lambda\operatorname{Im}V_e$. Sorting at most $O_D(r^2\log^2 r)$ elementary squares in a rooted loop, using the scaled plaquette moment of [RA37](angle37.md) on the stationary cylinder, gives
$$
 \|\lambda(1-V_e)\|_2\lesssim_D r^2 .
$$
For the improvement needed below interchange entire signed runs. Each interchange costs $O_D(r/\lambda)$ in second norm by RA37 (2) for a rectangle, and each pair of runs is interchanged at most once before cancellation within each axis. All lengths fit, and coordinates under sorting can move by $O_D(r)$ for monotone tree paths and the bounded number of monotone prefixes used here. More generally the run lists may be sorted by swapping two adjacent signed runs using axis-wise stable sorting. The individual coordinates at every partial path position are prefix coordinates from the old list in that axis. Thus
$$
  \|1-V_e\|_2\lesssim_D r/\lambda,\quad
  \|F^T_p-(dA)_p\|_1\lesssim_D r^2/\lambda .
$$
The second inequality follows by multiplying four rooted links. Two frames with common start and endpoint can likewise be compared at cost $O_{\log,D}(r/\lambda)$ in second norm. Thus changing trees on an array of size $O_D(r^{-2})$ costs $O_{\log,D}(r^3/\lambda)$ in first norm by Cauchy against the scaled face.

Use compact potentials $h,l$ bounded by $C_D/r$ with first differences $O_{\log,D}(r^{-2})$, which is all that the cutoff construction requires. For the coexact term pair with $dA$ first, getting zero, at first-norm error $O_{\log,D}(r^4/\lambda)$. For $h$ vary each raw link by left rotation with generator $\operatorname{Ad}_{G_x^{-1}}h_e$ and denote this joint derivative by $D_h$. Even if an incoming path uses the moving edge, the Haar divergence costs at most $O_{\log,D}(r^3)$, since differentiating its coefficient costs $O(|h_e|)$ per occurrence on a given edge's tail path, with $O_D(\log r)$ such occurrences. As in [RC44 (4)](rotationcheck44.md) moving the insertion to the base of a plaquette costs $O_{\log,D}(r/\lambda)$ in second norm per unit generator. Hence
$$
 \mathbb E|D_h S_{\rm action}/\lambda-\langle dh,F^T\rangle|
       \lesssim_D r^4/\lambda,\qquad
 \mathbb E |D_h F_p^T/\lambda-(dh)_p|\lesssim_D 1/\lambda .
$$
Indeed the action error sums $O_D(r^4)$ terms, each involving $|h_e|$ times the transport error times $|F_p^T|$. For the second estimate the remaining plaquette differs from one by $O(1/\lambda)$ in second norm, and the moving frame contributes a commutator with its imaginary part. The generator on the whole frame costs at most $O_{\log,D}(1)$ by path length and $\|h\|_\infty$. These bounds allow logarithms as above. Integrate by parts against $H\,g(\langle a,F^T\rangle)$ with $|a|\le C_D/r^2$ and the bounded smooth $g$ of SHL44. The derivative on $H$ vanishes on every active fiber, the total field-derivative error costs $O_{\log,D}(r^2/\lambda)$, and the divergence is divided by $\lambda$. Thus SHL44 (2) holds at error $O_{\log,D}(r^4/\lambda)=o_D(1)$ on the required compact sources. We used the positive compact cutoff of the potentials only for support and size, without discarding a derivative of the cutoff.

With these two extensions, the even-sublattice reflection identity, conditional tripling and same-scale absorption of SHL44 apply on all three ranges. For spatial face 12 only the reflection through spatial axis 1 is needed. General orientations can use a spatial face axis, or reflect in time at finite period before the stationary limit as in SHL44. The elementary argument above uses only the stationary law and the finite conditional reflection inequality transferred at fixed cutoff.


## 3. A single bounded probe including arbitrarily late waits

Fix a nonzero nonnegative smooth product bump $\phi(t,x)=\alpha(t)b(x)$ compactly supported inside $(0,1)^4$. Choose the positive spatial face 12 in a dyadic spacetime tree with corner at time zero. Form
$$
 X=r^{-2}\sum_z\phi(z/r) F^T_{12}(z),\qquad
 M_r=\tfrac12\operatorname{sinc}|X|,\qquad
 g_r=\mathbb E[M_r\mid X_{\rm slice,0}]-\mathbb EM_r .
$$
Here $\operatorname{sinc}(v)=\sin(v)/v$ with value one at zero. The mark is supported on a contractible box, is gauge invariant and flat neutral. Its vector is centered. Site reflection in time and the stationary Markov property give $C_r(k)$ exactly as the covariance between the reflected mark in $[-r,0]$ and the translated future mark in $[k,k+r]$. This holds also at $k=0$ by conditioning on the shared slice.

For $k/r\to T$ finite, bring the pair to a common root by short prefixes. These preserve both norms. Integrating their joint linear characteristic tests over two unit spheres gives the product of the two sinc readings. Indeed the normalized characteristic function of the sphere in three real colors is sinc. Formula (4), first at fixed $D$ then sending $D\to\infty$, gives the limiting Gaussian covariance. Its scalar diagonal is $v_0=\langle\phi e_{12},P_{\mathbb R^4}\phi e_{12}\rangle$, where the multiplier of $P_{\mathbb R^4}$ is $p\wedge\iota_p/|p|^2$. Its scalar off-diagonal is
$$
 c(T)=\int_{\mathbb R^3}
 \frac{p_1^2+p_2^2}{2|p|}\,|\widehat b(p)|^2
       \left|\int_0^1\alpha(t)e^{-t|p|}\,dt\right|^2
            e^{-T|p|}\frac{d^3p}{(2\pi)^3}.                        \tag{5}
$$
To check the limit, rescale the lattice Fourier variable by $1/r$. The symbols converge off zero and are bounded by one. Repeated summation by parts on the sampled smooth bumps gives arbitrary inverse powers of the rescaled frequency, uniformly over translations. Integrating the temporal frequency in the continuum multiplier $(p_1^2+p_2^2)/(|p|^2+p_0^2)$ gives the kernel in (5) since the time differences are $T+t+s$. The reflected tree reverses time and preserves the spatial plaquette orientation. Both the common rotation and the prefixes disappear in the norms.

The two frequency directions have uniform scalar product on $[-1,1]$. Thus
$$
 \mathbb E M_r\to b_0=\tfrac12 e^{-v_0/2},\qquad
 C(T)=\tfrac14e^{-v_0}\left(\frac{\sinh c(T)}{c(T)}-1\right)>0 .    \tag{6}
$$
The integrand of (5) is positive on an open set near zero. Changing variables $p=z/T$ and applying dominated convergence, $T^4 c(T)$ tends to a strictly positive finite constant. The bound uses $C|z| e^{-|z|}$ and the bump integrals are positive at zero. This proves the power eight in §1.

Use the actual positive moments of the spectral measure of $g_r$. The ratio $C_r(k+j)/C_r(k)$ is nondecreasing in integer $k$ by symmetrizing the product of the two measures, or by log convexity. It is bounded by $\rho_n^j\le1$. For every fixed $S>0$ the ratio at $\lfloor Sr\rfloor$ tends to $C(S+t)/C(S)$, which tends to one as $S\to\infty$. This proves (2) by squeezing, including positivity of denominators eventually. It does not interchange limits or require a power law approximation at diverging cutoff waits. In particular even a neutral edge uniform on this chosen scale is impossible on these inputs. The single-vector limit has no atom at zero and has spectral support arbitrarily close to zero. This does not decide the multiplicity at zero of any larger limiting system.

## 4. One common heat and the price of the copies

Use the reflected pair at $k=r$, keeping the same sites for every cut separation $1\le u\le r$. Put $\gamma=C(1)>0$. The pair separation $r$ ensures that the two half-space observation laws factor through the cuts $0,u$ even when $u<r$. On each side use independent private signs of conditional means equal to the corresponding $M_r$. Translate $N\ge c_D(n/r)^3$ pairs in space with their enlarged boxes disjoint, using fixed large dyadic $D$ and $n/r\to\infty$. Write $\sigma_i,\tau_i$ for earlier and later signs and $h_i=\mathbb E[\sigma_i\mid\sigma_{<i}]$.

The single-mark form of (4) integrated over the sphere gives
$$
      \mathbb E|h_i-b_0|\le C D^{-2}+o_D(1).
$$
Indeed test with the sign of $h_i-b_0$ and average the earlier private coins into the exterior multiplier. No multiplier depends on the present pair. Spatial stationarity, (6) and the unconditional mean limit yield
$$
          \mathbb E[(\sigma_i-h_i)\tau_i]\ge\gamma/2
$$
by choosing $D$ large and fixed, then taking the cutoffs large. There is no union bound over an exceptional event per box. In natural units the conditional binary relative entropy inequality $D_{\rm KL}(p\|q)\ge2(p-q)^2$ follows by comparing second derivatives in $p$. Thus
$$
  2I(\sigma_i;\tau\mid \sigma_{<i})
       \ge\mathbb E\big(\mathbb E[\sigma_i\mid\tau,\sigma_{<i}]-h_i\big)^2
       \ge\gamma^2/4 .
$$
The last step tests against $\tau_i$. Sum by the entropy chain rule to get $I(\sigma;\tau)\ge N\gamma^2/8$. Each replication pays its full spatial separation and the conditional prediction estimate on one Wilson history. Copying the answer of a single correlated pair $N$ times instead gives information at most $\log2$, with a predictor exact after the first symbol.

The two observation kernels on the cut slices are invariant under both local gauges and all flat signs. The joint density of the two orbit variables against the product of their stationary laws is the integral kernel $K_u$ of the genuine neutral $R_n^u$. Therefore data processing and Jensen give
$$
 I(\sigma;\tau)\le \iint K_u\log K_u
       \le\log\iint K_u^2=\log Z_{2u}^0(n).                         \tag{7}
$$
The equality uses self-adjointness, the neutral reduction and the **same** ordinary Perron root on both cuts. At finite side the stationary transition is a continuous positive kernel on compact link space up to the gauge and sign integrals. No bare trace, tensor power of independent trajectories or count of selected packets replaces (7).

We have proved the lower bound $c_0(n/r)^3$ simultaneously for $1\le u\le r$ along all sequences $r\to\infty$, $r\le\lambda^{37/36-\delta/2}$, $n/r\to\infty$, with $c_0$ independent of the sequence. Hence for some finite $r_0,K_0$ it holds with $c_0/2$ for all dyadic $r\ge r_0$ in this range and $n/r\ge K_0$. Otherwise take violations with $r,n/r\ge j$ as $j\to\infty$. Choose $r_0$ dyadic, $r=\max(r_0,2^{\lceil\log_2 u\rceil})$. For $u\le\lambda^p$ the factor two and fixed $r_0$ fit the slack eventually. Since $r/u\le\max(2,r_0)$ this proves (1) after changing constants, also for bounded $u$.

## 5. A side change and adverse controls

Suppose some sequence of $\beta\to\infty$, $16\le s\le B\lambda^p$, $8\mid s$ has $d_s\le1/4096$ for any of the mixed-sector partitions of [LC43 §1](liftcheck43.md), or the ordinary partition there. Then at those same couplings for **every** larger even $n$,
$$
                  \rho_n^{n/2}\le Z^0_{n/2}(n)-1\le 2^{-n/s}.
$$
Choose $r$ the dyadic floor of $\lambda^p$ and take $n/r\to\infty$, $n\ge s$. This gives $\rho_n^r\le2^{-2r/s}\le 2^{-1/B}$ contradicting (2). The argument does not apply to a heat having only one projected sector in one orientation.

To deduce (3), for these $s$ eventually $\beta\ge10^4s$ uniformly. [CW36 §1](charge36.md) supplies all seven charged traces at period $s$ at least $1-513/\beta$. Use [LC43 (8)](liftcheck43.md) at excess $\Delta=5\cdot10^{-5}$ and deficit $\eta=10^{-18}$, eventually permitted. Its upper bound $2[\Delta^2+56(1+\Delta)^{2/3}(\Delta^4+\eta)^{1/3}]$ is strictly less than $1/4096$. Hence $Z^0_{s/4}(s)-1\le\Delta$ would force the forbidden premise. This establishes (3) on the stated inputs. The margins do not bound the heat at sizes parametrically above the window.

For discrimination use the free Bose comparison of [GA30](activation30.md), omitting its zero oscillator. A cube of order $(L/\log L)^3$ modes of frequencies $\lesssim1/\log L$ already forces the order in (1) at period $C_*\log L$. Its fixed-increment return ratios for a field with continuous support down to zero tend to one. A fixed positive mass $\mu$ enforces ratios at most $e^{-\mu t}$ on the centered space. The Bose log heat is then at most $O((L/\log L)^3 L^{-C_*\mu/2})$, using $\sqrt{\mu^2+|p|^2}\ge(\mu+|p|_1)/2$ and geometric sums. A separate static bit increases log heat by $\log 2$, can evade every observed mark, and defeats uniqueness. These controls distinguish the order of (1) and the single slow signal in (2) from a claim about the full complement at a different matching. The latter still needs a nontrivial total matched construction, uniqueness and a uniform fixed-interval loss there.

**Control and sources.** [Finite checks](exterior44.py) cover the scale joins, threshold, common history, Gaussian exponent and late-wait tests. They do not check any asymptotic Wilson assertion. See the separate source uses in [TR44](tensor44.md), [TH44](theta44.md) and the earlier [HI39](heat39.md). A common exterior comparison costs a conditional error per reading in (7), even though bare Gaussian sphere averages require no independent Wilson copies. No arithmetic statement supplies (4), the calibration or the missing heat upper bound.

