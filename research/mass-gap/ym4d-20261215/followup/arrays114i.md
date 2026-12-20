# DA114i. Dense arrays, including rare summands, beyond the comparison box

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [RR114i (1)–(2)](rare114i.md) 1c3c5fe11 with [HW114i (1)](window114i.md) 67e399b90. Compare the conditional characteristic calculation for action under susceptibility saturation in [NC20](matching20.md). Independent verification open.

## 1. Uniform estimates at many radii

Take any translation-invariant infinite-volume Wilson SU(2) Gibbs law as in HW114i at each $\beta$. Let the integer $L\to\infty$ satisfy
$$
           \sqrt\beta/(L^4\log^2(2L))\to\infty.
$$
Fix $2<q<4$ throughout. For a cube of radius $k\ge1$ and the sigma field $\mathcal E_R$ of links with both endpoints on or outside the concentric cube of radius $R\ge k$, one has, for every centered real reading $F$ of the inner cube,
$$
         \|E(F\mid\mathcal E_R)\|_2
             \le C_q\left(\frac{k}{\min(R,L)}\right)^q\|F\|_2.   \tag{1}
$$
The estimate allows arbitrary raw link readings, without an amplitude cap. Constants below can depend on $q$.

Indeed, across radius $l$ to $Dl$, the centered operator norm is bounded by the square root of the likelihood variance, by Cauchy against the product marginal. Fix an integer $D$ so large that the square root bound in RR114i (2) is strictly less than $D^{-q}$. Then the one-step norm is at most $D^{-q}$ uniformly for $l_0\le l\le L$ at sufficiently large cutoff. Otherwise extract violating radii tending to infinity and apply HW114i along that sequence with **fixed** $D$. Increase $l_0$ as needed. Start at $\max(l_0,k)$, absorbing bounded initial scales in the constant. Each conditional mean is supported on the new surface by the Gibbs rule. The fields $\mathcal E_R$ are nested, so the contractions multiply until the last complete step inside $\min(R,L)$. This proves (1) including larger $R$ by monotonicity. There is also a fixed $D_4$ with likelihood fourth norm bounded across $k$ to $D_4 k$ for all $k\le L$. Use RR114i (1) for diverging radii and LR114i (1) for bounded ones.

Let $k=o(L)$ and $P=L/k$. Consider a finite set of sites $i$ with centers $x_i$ on the spatial and temporal lattice, mutually at least $k$ apart in maximum norm. Bounded multiplicities in these neighborhoods also work, with changed constants. Use arbitrary centered readings $F_i$ supported in their cubes of radius $k$, with $\|F_i\|_2\le1$. Write $d_{ij}=|x_i-x_j|_\infty/k$. Applying (1) at both ends gives
$$
 |E F_i F_j|\le C\big[(1+d_{ij})^{-2q}+P^{-2q}\big],\qquad
 \left\|\sum_i a_i F_i\right\|_2\le C\big(\|a\|_2+P^{-q}\|a\|_1\big).
                                                                    \tag{2}
$$
For distant pairs condition on the exterior of two disjoint cubes of radii $\lfloor |x_i-x_j|_\infty/3\rfloor$. The interiors are then independent with the same surface conditional means. Nearby pairs use Cauchy. Sum the first kernel by the four-dimensional packing count, since $2q>4$. The proof allows different raw bounds by absorbing them in $a_i$. The same statements hold for supports of radius $C_0 k$ with fixed $C_0$, by changing the packing constant. The second term of (2) is kept even at enormous separation. No clustering at fixed coupling has been assumed.

## 2. A common exterior and no loss proportional to the number of sites

Consider arrays with real coefficients, $S=\sum_i a_i F_i$, with
$$
                  \|a\|_2=O(1),\qquad \|a\|_1=o(P^q).              \tag{3}
$$
If $\mathcal Z$ observes only links with both endpoints at distances $\ge g k$ from **every** center, $g\to\infty$, then
$$
                    \|E(S\mid\mathcal Z)\|_2=o(1).                \tag{4}
$$
A pointwise sum of (1) would require $g$ to grow fast enough to absorb $\|a\|_1$. The following estimate avoids that restriction.

Let $M_i(h)=E(F_i\mid\mathcal E_{hk}(x_i))$. For $1\le H\le P$,
$$
       \left\|\sum_i a_i M_i(H)\right\|_2
          \le C\big(H^{2-q}\|a\|_2+P^{-q}\|a\|_1\big).             \tag{5}
$$
Use integer radii or integer multiples $H$. Telescope from $H$ in factors of two until the last scale $h\in(P/2,P]$. A difference $M_i(h)-M_i(2h)$ is supported in radius $2hk$, has second norm $\le C h^{-q}$ and has zero conditional mean given the exterior of that cube. Thus two of these differences are exactly orthogonal for centers more than $4hk$ apart. Cauchy and the row count $C h^4$ give a cost $C h^{2-q}\|a\|_2$ in norm for that scale. Sum the geometric series. Use triangle and (1) on the last surface. This proves (5). Condition (5) further with $H\le\min(g,P)$ tending to infinity to obtain (4). Both (2) and (5) apply to **every** deterministic subarray.

## 3. Nonlinear readings without a square-tail assumption

Suppose also $\max_i|a_i|\to0$. For every fixed real $t$,
$$
            \|E(e^{itS}\mid\mathcal Z)-E e^{itS}\|_2\to0 .         \tag{6}
$$
All subsequential laws of $S$ are infinitely divisible. With uniformly integrable $F_i^2$ the characteristic function differs from $\exp(-t^2 E S^2/2)$ by $o(1)$. Thus one obtains a conditional Gaussian limit whenever the variances converge in this case. For any fixed finite list use these assertions on linear combinations (group readings at a common center by the sum of absolute coefficients). Equation (6) also holds for bounded continuous functions of the list in place of the character. In particular with positive-time supports separated from their reflections by a distance whose ratio to $k$ diverges, bounded continuous functions of these sums have vanishing centered reflected norm.

**Divide into cubes.** First keep a large fixed integer $H>D_4+2$, then a much larger fixed integer $B>10H$. Use a grid of boxes of side $Bk$, retaining centers at distance at least $2Hk$ from all their walls. A shift exists for which the lost squared coefficient sum is $O(H/B)$ by averaging over the grid offsets. By (2),(3) the discarded sum has norm $O(\sqrt{H/B})+o(1)$. Keep only occupied boxes. Condition on the common exterior $\mathcal W$ formed by keeping links with neither endpoint strictly inside one of these boxes. For fixed $B$ and large cutoff it includes $\mathcal Z$, since every occupied box contains a center. Conditionally the block sums $S_b$ in the retained array are independent by the Gibbs rule. Their conditional laws depend only on their own walls. Put
$$
 m_b=E(S_b\mid\mathcal W),\qquad
 Z_b=E(e^{it S_b}-1-it S_b\mid\mathcal W),\qquad
 z_b=it m_b+Z_b.
$$
The product of $1+z_b$ is the conditional characteristic function. The two bounds
$$
           \Big\|\sum_b m_b\Big\|_2\le C H^{2-q}+o(1),
          \qquad \sum_b E|m_b|^2\le C H^{4-2q}+o(1)               \tag{7}
$$
follow from (5) on the retained set and then on each block, conditioning further on $\mathcal W$. In the summed squares use $\sum_b\|a_b\|_1^2\le\|a\|_1^2$ for the separate subvectors $a_b$. These constants are independent of $B$.

**Retain the large jumps.** Write $c_b^2=\sum_{i\in b}a_i^2$. The number of centers in one box is bounded in terms of $B$. For fixed $B$,
$$
           \|Z_b\|_2\le C_{t,B} c_b^{3/2}.                        \tag{8}
$$
Indeed $|e^{iu}-1-iu|\le C|u|^{3/2}$. Bound the resulting power of the sum by a constant times the sum of the powers. Each $E(|F_i|^{3/2}\mid\mathcal W)$ is bounded in second norm. First condition on its own exterior at $D_4 k$, then use contraction. Against that exterior test any unit second-norm function. Hölder with likelihood exponent four and product exponent $4/3$ uses only $E|F_i|^2\le1$ and the exterior test's $4/3$ norm. This proves (8) even for exceedingly rare values of a summand.

It follows that $\sum_b E|Z_b|^2=o_B(1)$, meaning convergence as cutoff grows with $B,H$ held fixed, since $\max c_b\to0$. Also
$$
                  \left\|\sum_b(Z_b-E Z_b)\right\|_2=o_B(1).
$$
These variables are localized to the individual walls. Apply (2) with enlarged supports, separately to the real and imaginary parts, using (8). The second coefficient norm tends to zero, and $P^{-q}\sum_b c_b^{3/2}\le P^{-q}(\max_b c_b)^{1/2}\|a\|_1=o(1)$.

Use $|1+z_b|\le1$, $\operatorname{Re}z_b\le0$ and $|e^{z_b}-1-z_b|\le |z_b|^2/2$. Telescoping products, (7),(8) and the last estimate bound the first norm of the difference from the deterministic number
$$
                 \exp\left(\sum_b(E e^{itS_b}-1)\right)            \tag{9}
$$
by $C_t H^{2-q}+o_B(1)$, including the linear term by (7). Conditioning further and restoring the discarded centers add at most $C_t\sqrt{H/B}+o(1)$. Take cutoff first, then $B$ large compared with $H$, then $H$ large. This proves (6), by boundedness upgrading first to second norm. For bounded continuous functions use tightness by (2) and approximation on a compact cube by trigonometric polynomials with bounded global supremum (continuous cutoff, periodic extension and Fejér means).

**Which limits are possible.** Formula (9) is the characteristic function of a sum of independent compound Poisson variables with rate one and jump distributions $\mathcal L(S_b)$. Their total variance is $\sum_b E S_b^2=O(1)$ uniformly by (2),(3) applied to the separate blocks. For each positive integer $n$ divide the rates by $n$. Along a subsequence with a limit for $S$, let $H,B$ grow sufficiently slowly by diagonal choice on a countable dense set of frequencies. The root laws are tight by the same variance bound, so a further subsequential limit has $n$-fold convolution equal to the given limit, by continuity and characteristic function uniqueness. This proves infinite divisibility without requiring convergence of the variances.

If $F_i^2$ are uniformly integrable, then at fixed $B$ so are $(S_b/c_b)^2$ for $c_b>0$, by the bounded count per box. Taylor expansion inside the expectation in (9) gives exponent $-t^2\sum_b E S_b^2/2+o_B(1)$ since the $S_b$ are centered and $\max c_b\to0$. To bound the remainder, split at $|S_b/c_b|=K$, use the third-order bound below and the quadratic bound above, then send $K$ to infinity. By conditional independence and (7), the retained variance differs from the sum of block variances by $O(H^{4-2q})+o(1)$. Restoring the discarded centers costs $O(\sqrt{H/B})+o(1)$ by Cauchy and (2). This gives the stated Gaussian approximation.

A non-Gaussian example uses actual Wilson links. At $N$ well-separated sites choose a plaquette and one of its edges. Conditional on the other links the half trace has a continuous strictly increasing distribution on $[-1,1]$ by the positive single-link Haar density. Its conditional cumulative probability at the observed value is a gauge-invariant uniform variable determined by this plaquette and the edge's incident staples. With disjoint neighborhoods these uniforms are independent by conditioning simultaneously off the chosen edges. Take $F_i=\sqrt N(1_{\{U_i\le1/N\}}-1/N)$ and $a_i=N^{-1/2}$, choosing fixed $k$ and $N\to\infty$ slowly enough for (3). Their sum tends to a Poisson variable of mean one minus one, by its binomial characteristic function. Its variance tends to one. Norm control alone does not force a Gaussian, even though (6) holds.

## 4. The action with its own normalization

Use the centered four-cube action of [coarse18, opening definition](coarse18.md),
$$
 a_x=\frac{\beta}{4}\sum_{p\subset\partial\operatorname{cube}(x)}
                                      (h_p-E h_p),\qquad
 A_n(f)=n^{-2}\sum_x f(x/n)a_x,
$$
where the unit four-cube has 24 squares and $f$ is smooth of compact support. At $n\to\infty$, $n\le\beta^{1/4-\epsilon}$ for any fixed $0<\epsilon<1/4$, in the above stationary infinite laws,
$$
      E A_n(f) A_n(g)\to \frac92\int f g,\qquad
      (A_n(f_j))_j\ \longrightarrow\ \text{centered Gaussian}       \tag{10}
$$
with the same covariance, also in the conditional sense of (6) with any diverging clearance in lattice units from the contributing cells. There is no finite-volume susceptibility premise. The assertion is a contact limit on this growing range. The total susceptibility obtained by summing to infinity first is not evaluated.

Indeed the variables $a_x$ have uniform moments of every fixed order by LR114i (2). Use fixed $k$ and $L=\lfloor\beta^{1/8-\delta}\rfloor$ with $\delta>0$ sufficiently small, then $q<4$ sufficiently close to four that $n^2=o(L^q)$. This verifies (3), since the coefficient second norms stay bounded. It remains to compute the variance. On every fixed list, $\beta h_p$ converges jointly to $\tfrac12\sum_{\alpha=1}^3 Y_{\alpha,p}^2$ for the infinite lattice Gaussian projection in PC114i. For detail, embed the fixed list in a slowly growing comparison cube with a fixed tree on an enclosing **fixed** subcube. PC114i gives total variation for the additive curls. Each fixed reconstructed link has tight scaled log by the fixed tree paths and fillings. Expanding those links gives the claimed limit, and the uniform moments pass products to the limit.

For one color write $P_0$ here for the infinite lattice face projection, with no boundary. Wick pairing gives limiting covariance of two scaled plaquette actions $(3/2)|(P_0)_{pp'}|^2$. At each fixed displacement the cube covariances are the corresponding averaged sums. Each face occurs in four translated unit cubes. Consequently summing the limiting cube covariance over all displacements gives
$$
             \frac32\sum_{\mu<\nu}(P_0)_{(0,\mu\nu),(0,\mu\nu)}
                     =\frac92 .
$$
The square sum of each row is its diagonal by projection. The trace per site is three since at nonzero frequency the image is the wedge of the frequency vector with its three-dimensional complement. In passing this sum to (10), the first kernel in (2) is summable, and the plateau contributes $O(n^4 L^{-2q})=o(1)$ to the covariance of the scaled sums. Fixed-displacement profile sums converge by Riemann approximation. This proves (10) and hence the nonlinear conditional assertion by §3.

At the same $n$ every array of uniformly raw second-norm bounded, centered fixed-size local readings with weights $O(n^{-2})$ in a bounded physical four-box satisfies (4),(6), even if its limiting variance differs from (10) or has no limit. With a positive buffer its centered reflected signal disappears, including after a bounded continuous readout of finitely many sums. This exclusion reaches beyond the side allowed for a single unrestricted record in HW114i. It does not exclude other normalizations, arbitrary functions of the entire array, or the much longer scales relevant to the open physical heat estimate.
