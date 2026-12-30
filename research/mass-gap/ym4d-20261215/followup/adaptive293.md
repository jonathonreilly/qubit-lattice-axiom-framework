# AE293. Replacing the infinite exterior at relative cost independent of the number of operations

30 December 2026 UTC. Working argument. [Finite tests](adaptive293.py). Same family only. No empirical premise.

## 1. A finite record for every test on a segment

Take the ordinary stationary Wilson SU(2) cylinder in [FE293 §1](finite293.md), in particular $s\ge8$, $\beta>0$, isotropic action, temporal Haar, both half actions, actual top normalization and stationary time first. Fix a finite segment $I=[0,b-1]$, integer $b\ge1$. Keep the spatial rows and intervening temporal links in its Hilbert space. Let $V$ embed this space isometrically into path $L^2$. Erase a deterministic set $D$ of spatial columns sharing no spatial plaquette. Denote by $E$ the full infinite exterior, including all temporal links, and by $D_E$ the projection onto this record. Define
$$
                    C=V^*D_E V .
$$
In a sequence of these compressed operations the exterior beyond $I$ is freshly filled conditional on $I$ at each step. The columns may change with the step. This convention matters.

For every positive integer $a$ there is a **single random finite record** $W$ of the exterior, independent of the choice of test. It retains the exterior on $I$, then observes finite extensions of the local fields and temporal rails of each deleted column. It never reads a link of any deleted column. For fixed independent seeds $\theta$ let $D_\theta$ be prediction given the resulting transcript, including all values queried. Write $\widehat C=V^*(E_\theta D_\theta)V$. These are positive self-adjoint contractions. In quadratic form order,
$$
 \boxed{\qquad 0\le C-\widehat C\le (I-C)/a .\qquad}                 \tag{1}
$$
For large enough $\beta$, on [IC106 §2](tensor106.md)'s coherent-bond estimate, the largest extension $R_e$ on either side for **one** deleted column satisfies
$$
 \Pr(R_e>h)\le C_0 a e^{-c h}\qquad(h\ge C_0\log(2+\beta)).          \tag{2}
$$
Constants are absolute. The mean extension per column is $O(\log(2+\beta)+\log(1+a))$, uniformly in $b$ and spatial volume. For a bound on the maximum over $n$ columns add $O(\log(1+n))$. Thus there is no deterministic common cutoff in (1). The tail bound is in the original stationary law. All relative error bounds below hold even for tests on arbitrarily rare events. The work of evaluating the conditional laws is not estimated.

**Products.** For any finite list on the same $I$, write $G=C_k\cdots C_1$, $\widehat G=\widehat C_k\cdots\widehat C_1$, using independent seed sets between steps, and $d_G(v)=\|v\|^2-\operatorname{Re}\langle v,Gv\rangle$. Then
$$
 \boxed{\qquad |d_G(v)-d_{\widehat G}(v)|
 \le \frac{2}{a}\sqrt{d_G(v)d_{\widehat G}(v)}.\qquad}             \tag{3}
$$
No restriction on the order, the number of operations or the wait used to prepare $v$. Either both losses vanish or their ratio in either direction is at most $(\sqrt{1+a^{-2}}+1/a)^2$. This allows \(a=\lceil\sqrt M\rceil\) with relative error $O(M^{-1/2})$ on *each entire list*.

Indeed telescope the products. Pair the $j$th difference against $x_j=C_{j+1}\cdots C_k v$ and $y_j=\widehat C_{j-1}\cdots\widehat C_1v$. Positivity and (1) bound its absolute value by
$$
 a^{-1}\langle x_j,(I-C_j)x_j\rangle^{1/2}
          \langle y_j,(I-\widehat C_j)y_j\rangle^{1/2}.
$$
Use $I-C_j\le I-C_j^2$ and its hatted analogue. The sums of the two squared factors telescope to bounds $\|v\|^2-\|G^*v\|^2$ and $\|v\|^2-\|\widehat Gv\|^2$, at most twice their respective real losses. Cauchy proves (3). Identical operations on segment space can be inserted in both products at no comparison cost if they are positive contractions.

## 2. Exact sampling by increasing lower bounds

Given $E$, the erased paths are independent inhomogeneous chains as in [FE293 §2](finite293.md). At each fixed cutoff the infinite conditional specification is unique. Positive one-step kernels in transported frames have log cross ratio at most $4\beta$, so [FE293 §3](finite293.md) makes all fixed finite marginals converge uniformly over distant pins. The product statement follows by first working on finite intervals with pins and then removing them at fixed finite side. The actual exterior may correlate all columns.

For a column look at the pair of spins at the ends of $I$, a single spin for $b=1$. For $h\ge1$ and any two pins $x,y$ at times $-h,b-1+h$ use the **normalized** marginal density $p_h(z;x,y)$ of this end pair against normalized Haar on one or two spheres. It is computed from just the exterior in the indicated interval. Put
$$
       l_0=0,\qquad l_h(z)=\inf_{x,y}p_h(z;x,y),\qquad
       d_h=\int l_h(z)\,dz .
$$
Compactness and continuity give measurability. A more distant pair induces a mixture of the nearer laws, hence $l_h$ increases. Uniform pin forgetting gives $l_h\uparrow p_\infty$ (the given-exterior density), $d_h\uparrow1$. For example at $h$ a multiple of four the log-ratio oscillation between end-pair densities is at most $2H\tau^{h/4-1}$ from the two incoming messages of FE293 (1). The common interior kernel cancels and the estimate does not depend on $b$.

With a uniform random variable stop the first time $U\le d_h$. Draw the pair from density $(l_h-l_{h-1})/(d_h-d_{h-1})$ using independent randomness, skipping zero increments. Fill the interior of $I$ by its exact conditional chain given the two spins and fields. This last step is empty for $b\le2$. No unobserved exterior enters. The draw has the required distribution by summing the increments. This is a two-sided continuous-state version of the lower probabilities and successive differences of Francis Comets, Roberto Fernández and Pablo Ferrari, [§2 (2.4)–(2.5), §6 (6.1)–(6.4)](https://webspace.science.uu.nl/~ferna107/papers/comferfer02.pdf#page=4). Their one-sided construction partitions a uniform interval for each countable symbol. We use neither their regeneration hypotheses nor a claim of perfect sampling for the interacting Wilson field itself.

Take independent coins across the columns and make $a$ conditionally independent copies of the hidden segment given **one** exterior. The transcript consists of the seeds and the union of all queried exterior observations. It is finite almost surely at each finite side. For fixed seeds each fresh query is determined by earlier observations. In particular every transcript is exterior-measurable at fixed seeds. On a test $v$ compare its actual value $F=Vv$ with the average of its values on the $a$ constructed segments. Given $E$, the original and simulated values are iid, with all retained links fixed. The squared error averaged over path and coins is
$$
              (1+1/a) E\operatorname{Var}(F\mid E).
$$
Optimal prediction at each fixed seed does at least as well. This gives (1), with the other inequality by inclusion of sigma fields. Reusing a single draw $a$ times incurs the factor two in this calculation even when $a$ grows. This calculation concerns sampling noise **conditional on the same exterior**. It does not reduce the variance of the common conditional mean.

## 3. Time cost of the additional observations

Here is the dependence on the Wilson dynamics in (2). For fixed exterior data let $\Delta_h$ be the maximum total variation distance between the pinned end-pair laws in §2. Their normalized densities have log Lipschitz constant $O(\beta)$ in the at most six real tangent coordinates. Indeed the derivative of the log integral is a tilted mean of derivatives of the local staples and two bonds per tested site, including the single bond between sites when $b=2$. A ball of radius $1/\beta$ around a maximum gives the uniform density upper $C\beta^d$ in dimension $d=3$ or $6$ at $\beta\ge1$. Thus differences have Lipschitz constant $C\beta^{d+1}$. A ball of radius proportional to their maximum absolute difference divided by this bound shows that
$$
              1-d_h\le C\beta^d\Delta_h^{1/(d+1)} .                 \tag{4}
$$
In detail, an absolute difference $u$ at its maximum persists at least at $u/2$ on that ball, giving $c u^{d+1}/\beta^{d(d+1)}\le2\Delta_h$. Compare one fixed density to the infimum. This avoids summing a pairwise TV error over a continuum of possible pins.

Set $B=2\lceil 2\log(5\beta)/\log(5/4)\rceil+2$ as in IC106. On each arm outside $I$ and strictly inside the pins use $k=\lfloor(h-1)/(2B)\rfloor$ disjoint blocks of $2B$ sites. A block is good if all fields have norm at least $96/25$ and successive unit directions differ by at most $1/5$ in transported frames. Each good block contains at least $B$ bonds with the full required $B$-site neighborhood. By IC106 each has centered conditional norm at most $2/5$ under arbitrary continuation laws on the two sides. The neighborhoods may overlap. It is the Markov property of the chain, not independence of the tests of goodness, that multiplies the norms of the successive transitions.

If at least half the blocks on each arm are good, then
$$
                     \Delta_h\le 2(2/5)^{kB/2}.
$$
Fix the right pin and compare two choices of left pin. Mix the two normalized chains with equal probabilities. This only changes a left boundary weight and preserves the Markov property with separate ends. For the fair sign distinguishing the two choices, the norm of its prediction at the segment is at most $(2/5)^{kB/2}$ by composition. The first absolute moment of that prediction equals the total variation distance. Reverse the chain for the other arm and use the triangle inequality. This argument uses IC106 on the full mixture in each comparison.

Each failed block forces some spatial staple face or internal temporal face with cost $h_p>1/1250$ as in [IC106 §3](tensor106.md). There are at most $10B$ possible witnesses and prescribed witnesses in different blocks are distinct. For $j$ such witnesses [TM138 (1)](tails138.md) at $1/4$ bounds their joint probability by $(2e^{-\beta/5000})^j$ on the stationary cylinder. Union over choices and over $j=\lceil k/2\rceil$ failed blocks bounds the exceptional probability by $2\cdot 2^k(20B e^{-\beta/5000})^{\lceil k/2\rceil}$ for $k\ge1$. For sufficiently large $\beta$ and $h\ge C_0\log(2+\beta)$ this and (4) on good arms are at most $C e^{-ch}$ after enlarging $C_0$. Since the one-copy conditional stopping tail is $1-d_h$, a union over copies proves (2).

The bound does not hold here as a uniform exponential estimate over **all** given exteriors. For every exterior the separate FE293 bound gives
$$
                  1-d_{4j}\le \min(1,2H\tau^{j-1}).
$$
Consequently even under an arbitrary tilt of the exterior, with fresh independent simulation seeds, the per-column mean extension is $O(1+(1-\tau)^{-1}\log(2aH))$. This is below $\sqrt M$ for polynomial $a$ on the logarithmic running in FE293. No conditioning on having stopped early is permitted in (1).

## 4. The fixed-interval test

Take $b=M$, $\ell=\lceil\log(2+\beta)\rceil$, and any centered invariant unit $v$ including one normalized after any wait. Set
$$
 \epsilon=1-\langle v,P^M v\rangle,\quad u=P^M v,\qquad
 g=M^{-1}\sum_{t=0}^{M-1}u(X_t).
$$
By [SD209b §3 (5)](schedules209b.md), given its two-interval estimate, the whole-exterior cost on $g$ for any separated columns is at most $C_1\ell^2\epsilon/M^2$, at sufficiently large $\beta$ with absolute $C_1$. This use of the common time average is essential. At a single row that proof gives only $C\ell\epsilon/M$. Since $g$ is on the retained segment, (1) now gives for the genuine finite-record calculations
$$
 \boxed{\quad d_{\widehat G}(v(X_0))\le
       \left(\sqrt8+\sqrt{2C_1(1+1/a)k}\;\ell/M\right)^2\epsilon.\quad}       \tag{5}
$$
Indeed $\|v(X_0)-g\|^2\le4\epsilon$ by positive spectral powers and stationarity. Use the triangle inequality for the square root of the real loss, and $d_{\widehat G}(g)\le 2\sum_i\langle g,(I-\widehat C_i)g\rangle$ by Cauchy and telescoping as in [RS290 §2](sources290.md). One common $a$ and one common segment suffice irrespective of the column lists. Independent random lists can be averaged, with fresh transcripts at each step. Equation (3) also transfers a lower bound in either direction, even when comparing very small losses.

In particular try a probability distribution on color classes covering all spatial links, making fresh choices from it each step. A sufficient result is **some** $A,\eta,C_2>0$ at $M/m\to A$, for all fine cutoffs and all $s\ge2M$, with the expected real loss in (5) at least $\eta$ on every centered invariant unit at $k\le C_2 M^2/\ell^2$. Then $\epsilon$ is bounded below by a positive constant. Since $1-\|P^M v\|^2\ge\epsilon$, this gives the physical interval loss including arbitrary waits. A total matched construction with convergence of means and all required translated Grams in the stationary time, spatial limit then refinement order of [MC290 §4](critic290.md) remains separate. The estimate on all centered units would pass on that construction by density. This argument does not identify such a construction.

## 5. Test on a gapped field and a massless family

Here is a comparison for the **actual redraw test** of §4 with the same number of operations. Use a different stationary two-column Gaussian model. Let $U_t=\rho U_{t-1}+\xi_t$ be stationary with iid standard normal innovations, $0<\rho<1$. Let $B_t$ be iid centered normals of variance $\ell^2$, independent of this process. The observed columns are $x_t=(U_t+B_t)/\sqrt2$ and $y_t=(U_t-B_t)/\sqrt2$. This is a positive reversible row chain (Hermite levels $\rho^j$ on $U$ and zero on nonconstant $B$ factors). In each step choose just $x$ or just $y$ with equal probability and retain at least its values on $I$, at most its whole history. Include any independently seeded transcript of that one column between those bounds. Compress to $I$ as in §1. Neither the Wilson specification nor the compact sampler of §2 is presumed for these Gaussian comparisons.

**Gapped.** With $\rho=e^{-g_0/m}$, fixed $g_0>0$, and $\ell=\lceil\log(2+\beta)\rceil$ on UV235, the expected loss is bounded below on *every* centered unit at $k=\lceil M^2/\ell^2\rceil$. Indeed put $d(\theta)=1+\rho^2-2\rho\cos\theta$. The $U$ covariance has Fourier multiplier $1/d$ by the geometric moving average. The ratio of the cross spectrum of the two columns to their common spectrum is
$$
               r(\theta)=\frac{1-\ell^2d(\theta)}{1+\ell^2 d(\theta)} .
$$
Thus the centered maximal correlation of the complete histories is at most $r_*=\sup_\theta|r(\theta)|$. For linear tests this follows by Fourier Cauchy. For any two finite sets of times whiten the Gaussian vectors and take a singular value decomposition of their cross matrix. This gives independent standard normal pairs with correlations bounded by $r_*$ in modulus, plus unmatched normals. Products of normalized Hermite polynomials are an orthonormal basis. Their cross correlations are products of the corresponding powers by expanding the Gaussian generating functions. Every nonconstant degree has norm at most $r_*$. Approximate general tests by finite histories.

The centered norm of the mean of the two full conditional projections is at most $(1+r_*)/2$. Indeed the map adding one element from each of the two closed subspaces has norm squared at most $1+r_*$ by the correlation bound, and its product with its adjoint is the sum of projections. Compression and decreasing either record can only lower this mean in form order. Since $d$ ranges from $(1-\rho)^2$ to $(1+\rho)^2$,
$$
  1-r_*\ \ge\ c_{g_0}\min(\ell^2/m^2,\ell^{-2})
           = c_{g_0}\ell^2/m^2
$$
eventually. The independent choices therefore give expected loss at least $1-\exp(-c_{g_0}k\ell^2/(2m^2))$ on each centered unit.

**Collapsing energy.** Set $v_t=\sqrt{1-\rho^2}\,U_t$ and $\bar v=M^{-1}\sum_{t\in I}v_t$. From the retained $x$ values predict $\bar v$ by their average times $\sqrt{2(1-\rho^2)}$, or use $y$ instead. The error variance is $(1-\rho^2)\ell^2/M$. As $\|v_0-\bar v\|^2\le 2M(1-\rho)$, the same projection calculation yields
$$
 d_{\widehat G}(v_0)\le
  \left(2\sqrt{M(1-\rho)}+\sqrt{2k(1-\rho^2)\ell^2/M}\right)^2.
$$
This tends to zero for every permitted list when $\rho=e^{-1/m^2}$ and $k=O(M^2/\ell^2)$. The normalized direction is unchanged by any earlier wait. It also tends to zero in the first nonzero mode $\rho=\exp[-2\pi/(mL_{\rm phys})]$ of independent such fields at massless frequencies $2\pi|j|/L_{\rm phys}$ as $L_{\rm phys}\to\infty$, with finite momentum sets at each cutoff and the zero oscillator removed. Retain the same column across modes. The passive modes do not interfere with the predictor. At the logarithmic physical heat period this family also fails [GA30.5](activation30.md#limits-and-discrimination) when its momentum set contains the cube there, by the same Bose product. A static or arbitrarily rare sign retained in every record has zero redraw loss regardless of the column estimates.

**Decision.** The missing input is now motion of the *same* signal under alternating, spatially complementary finite records. A positive lower at $k=O(M^2/\ell^2)$ would discriminate the Gaussian models above. Test the norm of the average of the finite-record operators on the common time average $g$ before estimating interactions by absolute values. The latter failed for entire columns in [CO210b](colors210b.md). Neither a count of queries nor exponential conditional forgetting in one column excludes a redundant label. No Wilson lower, nontrivial interacting total match, vacuum uniqueness or physical edge has been obtained.
