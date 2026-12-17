# BT43. Growing the number of rectangle estimates

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, bootcheck43. Same-family exploratory reading of [AT43](thin43.md) and [YS43](yshift43.md), with a quantitative extension. Credit to spread43 for the narrow path construction and a concurrent observation on growing the iteration. The input is the ordinary finite Wilson law of [FC43](fancheck43.md). The conclusion for the physical transfer uses [FW43](fan43.md). No independent or formal verification.

## 1. Rates and scope

Write $L=\log(2\beta)$, $r=\sqrt L$. On a periodic $n^3\times u$ lattice, $4\le n\le\beta^2$ even, $u\ge4$ arbitrary, for all sufficiently large $\beta$ the following holds simultaneously for all spatial coordinate rectangles on **one fixed time slice**, with probability at least $1-Ce^{-cL^2}$. If the shorter side is $l$ and the longer $b$, with $1\le l\le b\le\min(n/4,\beta)$, then the unit quaternion holonomy satisfies
$$
              |1-W|\le e^{3r}\sqrt{b/\beta}.                       \tag{1}
$$
The same holds in the stationary slice law $\pi$. In particular the estimate has constants independent of $u$. This upper bound can exceed the diameter.

On the ordinary isotropic pure Wilson SU(2) theory, as $n,\beta\to\infty$ with $n$ even and
$$
                     n\le\beta^2 e^{-10\sqrt{\log(2\beta)}},        \tag{2}
$$
the seven distinct nonzero flat charges have the trial space and all-wait estimates of FW43 (10), without any assumption on the normalized heat. Here use
$$
 \begin{aligned}
 w&=\lfloor\min(n/8,\beta e^{-8r})\rfloor,\qquad p=\lceil r\rceil,\\
 D&=\exp\big[C(n/w)4^p p^4\log(2w)/\beta\big]-1,\qquad d=2304D/n .
 \end{aligned}                                                       \tag{3}
$$
Thus $D\log n=o(1)$ and $\liminf Z_{n/2}\ge8$. Every fixed window $n\le\beta^{2-\epsilon}$ with $0<\epsilon<1$ eventually lies inside (2). In those fixed windows one may also use the fixed orders and corresponding loss in AT43 (2). This gives neither the endpoint $n\asymp\beta^2$ nor a lower mass bound in the local neutral sector.

## 2. One event for all iteration counts

Use probability Haar and the action $\beta\sum_f(1-\operatorname{Re}U_f)$ with half trace. Take the following two simultaneous inequalities for all placements and spatial orientations on the selected slice, including the two possible assignments of axes at a tie,
$$
 \begin{aligned}
 |1-W|&\le C L^3 \sqrt{bl/\beta},\\
 |Y_l-Y_0|&\le C L^3 \sqrt{bl/(s\beta)}\qquad(1\le s\le l).
 \end{aligned}                                                       \tag{4}
$$
The second line uses the exact narrow path average of AT43 §2, with its ends joined along the original two straight rails. The first line follows outside an exception of probability $C\beta^3 e^{-cL^6}$ per rectangle by FC43 (1). The second is AT43 (4), with exception $C e^{-cL^2}$ per choice. There are at most $C n^3\beta^3$ choices. The combined failure probability is $C e^{-c' L^2}$ for large $\beta$. One never takes a union over $u$, over the paths, or over the number of iterations. All these quantities are continuous gauge-invariant scalar chords. The complement of (4) is open, so the same upper bound on failure holds as $u\to\infty$ at fixed $n,\beta$ by the Perron limit.

The displacement estimate here uses only the unnormalized average of **one** long path. In particular YS43 can be applied with an absolute constant in its derivative bound. A coordinate derivative list for a single path vanishes if a link repeats and otherwise costs at most one when all the links occur. For the average it costs at most that inclusion probability. In the paired Taylor expansion a fresh sampled path for each class on each side gives a first-position mean intersection $\sum p_e^2\le C(b/s)L$. Each further position costs at most $Cb$ without any independence between positions. The parameter $t=L^{-1}\sqrt{\beta s/(bl)}$ has $t^2b/\beta\le L^{-2}$ and $lt^2(b/s)L/\beta=1/L$. When $t<L$ the claimed threshold is trivial. Otherwise these are exactly the bounds for the Taylor series and the reflected circle in YS43. Endpoint invariance under the subgroup fixing both endpoints permits the projected return there. No constant here depends on the later normalization order $p$.

For a narrow path, split the horizontal runs at the dyadic boundaries as well as at every turn. Insert descents and ascents to the original axis as in AT43 §3. For each nonzero-height piece write $B_i$ for the larger of the horizontal length and the height. Its other side is at most $s$. If $D_0$ is the largest dyadic at most $\min(s,b/2)$, each dyadic interval $[a,2a]$ with $a\le D_0/2$ has at most two pieces per end, with horizontal length at most $a$ and height less than $2a$. Hence
$$
 \sum_i\sqrt{B_i}\le\sqrt b+4\sum_{a=1,2,4,\ldots,D_0/2}\sqrt{2a}
 \le\sqrt b+\frac{4\sqrt{D_0}}{1-1/\sqrt2}\le16\sqrt b.             \tag{5}
$$
The first term covers the middle. Empty runs and zero heights are discarded. For $b=1$ there is no detour. The geometric sum avoids a logarithm at every step.

On (4) define $P_k$ as the maximum over the rectangles of $|1-W|/(\sqrt{b/\beta}\,l^{\gamma_k})$, where $\gamma_k=1/(2k+2)$. Then $P_0\le C L^3$. Take $s=\lfloor l^{1/(1+2\gamma_k)}\rfloor$. Every excursion in (5) compares to a straight piece by a rectangle with longer side at most $b$ and shorter side at most $s$. The total chord to the straight product on **each** side is at most $16P_k\sqrt{b/\beta}\,s^{\gamma_k}$. This passes to the exact convex average. In the same temporal gauge as the second line of (4), telescope across the two comparisons and the displacement. Since $s^{\gamma_k}\le l^{\gamma_{k+1}}$ and $\sqrt{l/s}\le\sqrt2\,l^{\gamma_{k+1}}$,
$$
      P_{k+1}\le32 P_k+\sqrt2 C L^3,\qquad P_k\le C'32^k L^3 .       \tag{6}
$$
This deterministic inequality holds on the same event for every integer $k\ge0$. With $k=\lfloor r/3\rfloor$, $l^{\gamma_k}\le e^{3r/2}$ and $(\log32)/3+3/2<3$. Absorbing $C'L^3$ proves (1).

## 3. Growing the normalization order

Use the reflected block partition and single-sided support of FW43 §§2,5, taking the full-width symmetric paths of [SP43 §3](spread43.md) in each interval of length $a\in[w,2w]$. Eventually $w\to\infty$ and $2w\le\min(n/4,\beta)$. The detour on (1) is within
$$
                 H=16 e^{3r}\sqrt{2w/\beta}\le e^{-3r/4}
$$
of its straight product by (5). For the block average $Y$, $1-|Y|^2\le H^2$ by the variance identity. Use the unit version $V=Y/|Y|$ with straight fallback at zero, and the polynomial
$$
             U=Y\sum_{j=0}^{p-1}\binom{2j}{j}4^{-j}(1-|Y|^2)^j.
$$
The decreasing binomial coefficients after division by $4^j$ give $|U|\le1$ and $|U-V|\le(1-|Y|^2)^p$ even for growing $p$. Telescoping the $O(n/w)$ blocks on (1) costs $O((n/w)e^{-3L/2})=o(1)$ since $n/w\le16+2\beta e^{-2r}$. On the exception the chord costs at most two. Thus the polynomial winding and its unit version agree up to $o(1)$ in stationary second norm. The same seam sign and endpoint covariance hold for both, including the fallback. Indeed relative to the straight path each detour is a product of contractible rectangle deformations. Reflection of the prescription exchanges the two half windings with inversion.

To track all derivatives expand $|Y|^2=Y\bar Y$ in ambient coordinates. The absolute coefficient sum of the polynomial, before normalized path averages, is bounded by $\sum_{j<p}2^j<2^p$. Each word uses at most $2p$ path samples, each of length at most $Cw$ with no repeated link. For a pair of independently expanded words let $J$ count the common unoriented links. Then $J\le Cpw$ and
$$
           \mathbb E J\le (2p)^2\sum_e p_e^2\le Cp^2\log(2w)
$$
by SP43 (4), where $p_e$ is the single-path inclusion probability. The estimate applies separately to every choice of the two monomials. An ordered list of $j$ derivatives in the paired term has at most $(4J)^j$ possible coordinate choices, at most $(2p)^j$ assignments per word and unit norm per surviving assignment. Divide by $j!$ to sum over multi-indices. The paired nonempty derivative cost is at most
$$
 e^{16p^2J/\beta}-1\le C p^2J/\beta,
$$
uniformly because $p^3 w/\beta=o(1)$. Taking expectations and charging **both** coefficient sums yields
$$
       \sum_{\alpha\ne0}\frac{\beta^{-|\alpha|}}{\alpha!}
                 |\partial^\alpha U|^2
                   \le C4^p p^4\log(2w)/\beta.                     \tag{7}
$$
All samples here are expansion indices at fixed links. The path average is an exact finite sum, with no stochastic approximation error. There is no Wilson independence assumption.

Disjoint blocks and $|U|\le1$ multiply the full derivative sums, yielding $D$ of (3) for the nonempty part of the winding. Since $4^p\le4e^{r\log4}$ and $\log4<2$, its exponent times $\log n$ is $O(L^4(\beta^{-1}e^{r\log4}+e^{-(2-\log4)r}))=o(1)$. In FW43 §§4–6 the two transverse directions give a uniform $O(D\log n)$ squared error when averaging in the unused spatial direction. The one-step stationary Dirichlet form is at most $D/(2n)$ per average. The unit reflected product bound is $1/256$ for the squared norm of the triple product and hence also for every subproduct. After these comparisons the seven nonempty products of averages have squared norm at least $1/512$ eventually and normalized loss at most $d$ of (3). Flat symmetry makes their characters distinct and makes them orthogonal with every transfer power inserted. Thus for every nonzero vector in their span, wait $j\ge0$ and increment $h\ge1$ in integer steps,
$$
       \frac{\langle v,R^{j+h}v\rangle}{\langle v,R^jv\rangle}
            \ge(1-d)^h,\qquad Z_h\ge1+7(1-d)^h .
$$
Here $R$ and $Z_h$ use the actual physical Perron normalization of FW43. This last implication uses positivity and the spectral moment inequality there. Set $h=n/2$ for the asserted heat bound.

The source record is that of AT43 and its named inputs. The [finite checks](bootcheck43.py) and [output](BOOTCHECK43.txt) test geometry, coefficient and derivative accounting, and exponent margins. They are not Wilson samples or a proof of the limit.
