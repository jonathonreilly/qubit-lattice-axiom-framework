# DW136. A larger range of slow Wilson windings

21 December 2026 UTC. Working argument on [BT43](bootcheck43.md), [YS43](yshift43.md), [AT43](thin43.md) and [FW43](fan43.md). Use the same ordinary isotropic four-dimensional SU(2) Wilson action with probability Haar, half trace, even periodic spatial side $n$, and the full gauge-projected transfer divided by its own Perron value. Put $L=\log(2\beta)$.

For $\beta,n\to\infty$ with
$$
                      n=o(\beta^2/L^7) ,                              \tag{1}
$$
all seven nontrivial electric characters have the trial-space and arbitrary-wait conclusions of FW43 (10) with loss $d=o(1/n)$. In particular $\liminf\operatorname{Tr}R^{n/2}\ge8$. This strengthens BT43 (2), which requires $n\le\beta^2 e^{-10\sqrt L}$. These are finite-box, spatially winding directions. Neither survival in a local phase nor a slow neutral level follows.

## 1. Narrow averages with polynomial tails

First take any fourth period $u\ge4$, with $4\le n\le\beta^2$. Fix one time slice. For any fixed $q>0$, with probability at least $1-O_q(\beta^{-q})$ the following holds simultaneously on that slice for every choice of spatial axes $x,y,z$, placement, $1\le l\le b\le\min(\beta,n/4)$, and dyadic $1\le s\le\min(l,b/2)$. Let $Y$ be the exact narrow average of [AT43 §2](thin43.md) along $x$ of length $b$ spreading in $z$ with largest height scale $D=s$. Compare transports at $y=0,l$ by ordinary straight $y$ rails at the two endpoints. Then
$$
                  |Y_l-Y_0|\le C_q L\sqrt{bl/(s\beta)}.             \tag{2}
$$
For $s=1$ use the straight product, also allowed at $b=1$.

Here and below differences of open paths include the specified endpoint identifications. For (2) use [YS43 §§3–4](yshift43.md) with $t=c\sqrt{\beta s/(bl)}$ for a small absolute $c>0$. If $t<L$ the result is trivial by the diameter. Otherwise $J=\lceil A(t+L)\rceil=O(t)$. For each coordinate the differentiated Taylor contraction there costs
$$
 d\le C\{\beta^{-12}+(t^2/\beta)(\log(2s)+b/s)\exp(Ct^2 b/\beta)\}
   \le C'\{\beta^{-12}+c^2(1+\log(2s))/l\}.
$$
Indeed the path length is $O(b)$, the expected intersection of two paths is at most $C(\log(2s)+b/s)$ by AT43 (3), and $t^2b/\beta=c^2s/l\le c^2$. Keep this sharper intersection bound until here. Since $s\le l$, take $c$ small so $d<1/2$. Thus $ld\le C L$. The same closure in YS43 §4 gives the exponential moments of each signed coordinate increment at most $C\beta^3 e^{Cld}$. Markov at a sufficiently large multiple of $L/t$ gives any prescribed inverse power before the polynomial union bound. The constants are uniform in $u$, which need not be included in that union. These inequalities pass to the stationary slice at each fixed $\beta,n$ by continuity and the Perron limit.

## 2. A transverse square

On this event the chord of **every** spatial rectangle of longer side $b\le\min(\beta,n/4)$ obeys
$$
                    |1-W|\le C_q' L^2\sqrt{b/\beta}.               \tag{3}
$$
Let $P$ be the largest ratio of a rectangle chord to $\sqrt{b/\beta}$ on the slice, with the same size limit. Fix the long side along $x$ and denote its straight product based at transverse position $(y,z)$ by $A(y,z)$. To bring it to a base $(y_0,z_0)$ use a path along $y$ then $z$ on each endpoint plane, going out on the left and back on the right. All such comparisons preserve the quaternion norm. Changing the order at offsets of size at most $r$ costs at most $2P\sqrt{r/\beta}$ by the two endpoint rectangles, provided $r$ is in range.

Consider the line average of $A(y,z)$ over $s$ consecutive values of $z$, brought along $z$ to the first. For $2s\le b$ this differs from $Y$ at the first site by at most $C P\sqrt{s/\beta}$. Indeed couple the straight raised path with the same terminal height $h_s$, uniform on $0,\ldots,s-1$ in AT43. Their entire central runs on $[s,b-s]$ coincide. At either end compare both paths to the straight base joined vertically at column $s$ from that end. For the raised path this costs one rectangle of sides at most $s$. For the spread end, drop each horizontal run to the base and return, so adjacent vertical factors combine by retracing. At dyadic distance $d<s$ at most two pieces have length $\le d$ and height $\le2d$, so the sum of the square roots of their longer sides is $O(\sqrt s)$. This proves the line comparison without charging a rectangle of length $b$.

Let $Q_s$ be the average over the $s$ by $s$ transverse square with a given first site, using the ordered endpoint transports above. Compare this average to the one with first site shifted forward $s$ in $y$, using the straight rails at the first site. The initial $y$ stretches concatenate, so each of the $s$ line averages in $z$ is compared by (2) with $l=s$ and the two line errors. The total difference is at most
$$
                 C_q L\sqrt{b/\beta}+C P\sqrt{s/\beta}.             \tag{4}
$$
For a shift in $z$, reverse the order of the two endpoint transports first. This costs two endpoint comparisons on each square and proves (4) with a larger constant. The same bound with an absolute factor holds for $|Q_{2s}-Q_s|$ when $2s\le b$. Split into four subsquares. The displacement to a subsquare followed by its own endpoint transports agrees with the original prescription up to interchanging a $z$ segment of length at most $s$ with a $y$ segment of length at most $s$ on each end. Charge these two rectangles. Compare the diagonally displaced square by two successive shifts using their concatenated rails.

For the desired separation $l\le b$ fix an absolute large $K\ge2$. If $l<K$ use (2) with $s=1$. Otherwise stop at the largest dyadic $T\le l/K$. Telescope (4) from $Q_1$ to $Q_T$ at both ends. Compare the two $Q_T$ directly across $l$ in $y$ using (2) with $s=T$. Their $y$ rails again concatenate, so only the small line errors enter. This gives
$$
 |1-W|\le C_q(L^2+L\sqrt{2K})\sqrt{b/\beta}
                 +C P\sqrt{T/\beta}
$$
by the geometric sum in $\sqrt s$. The coefficient of $P$ after division is at most $C/\sqrt K$. Choose $K$ to make it at most one half and take the maximum. This proves (3). Splitting the long displacement into $K$ separate shorter displacements would spoil the absorption.

## 3. Normalizing the winding without an exponential coefficient cost

Use the partition of [FW43 §§2,5](fan43.md) with
$$
          w=\lfloor\min(n/8,c_0\beta/L^4)\rfloor,\qquad
          p=\lceil 4 L\rceil .
$$
On each block of length $a\in[w,2w]$ use the full spread of [SP43 §3](spread43.md), with exact average $Y$. By (3) at $q=4$ and the geometric run sum [BT43 (5)](bootcheck43.md), every path is within $C L^2\sqrt{2w/\beta}$ of the straight product. Fix $c_0>0$ so this is at most $1/2$. In particular $1-|Y|^2\le1/4$ simultaneously on all blocks. Put
$$
 U=Y\sum_{h=0}^{p-1}c_h(1-|Y|^2)^h,\qquad c_h=4^{-h}\binom{2h}{h}.
$$
It has $|U|\le1$ everywhere and error at most $4^{-p}$ from the normalized $Y$ on the event by FW43 §2. The product errors on that event are $O(n4^{-p})=o(1)$ and the exceptional probability is $o(1)$. Use the same straight fallback for the unit version at zero.

For the ambient polynomial extension of FW43 the following bound is deterministic at all unit links,
$$
      \sum_{\alpha\ne0}\frac{\beta^{-|\alpha|}}{\alpha!}
                  |\partial^\alpha U|^2\le C p\log(2w)/\beta.        \tag{5}
$$
For first derivatives the radial map on $Y$ has operator norm $O(\sqrt p)$. Indeed the tangential multiplier is at most $\sum_{h<p} c_h\le C\sqrt p$, by the binomial recurrence $c_h=(1-1/(2h))c_{h-1}$. For radius $r$ the radial derivative of $r\sum c_h(1-r^2)^h$ equals $(2p-1)c_{p-1}(1-r^2)^{p-1}$ by that same recurrence. For each coordinate on link $e$ the derivative of $Y$ is bounded by its inclusion probability. Use SP43 (4).

For ordered derivatives of order $j\ge2$ keep **undifferentiated** $1-|Y|^2$ factors intact, of norm at most one. Each differentiated factor uses $-Y\bar Y$. For a fixed $h$, assign the $j$ labeled derivatives to the $2h+1$ slots, at most $(2p)^j$ assignments. For a fixed assignment the touched slots use independent path expansions. An assigned coordinate must occur on that slot's path and every surviving differentiated product has norm at most one. Pair two such assignments at possibly different $h$ using independent expansions. At the first labeled derivative the expected number of shared coordinate options is at most $C\log(2w)$ by SP43 (4). At the other $j-1$ positions use the deterministic $Cw$ bound from the path length. This permits repeated labels of the same coordinate, without any independence assumption between positions. Pay $(\sum c_h)^2\le Cp$ and divide by $j!$ for the ordered lists. The contribution is at most
$$
 C p\log(2w)\sum_{j\ge2}\frac{(C p^2)^j w^{j-1}}{\beta^j j!}
 \le C' p^5 w\log(2w)/\beta^2 .
$$
Here $p^2 w/\beta=O(1)$ and $p^4 w/\beta=O(1)$, proving (5).

Disjoint block multiplication now gives the nonempty derivative bound
$$
 D=\exp\{C(n/w)p\log(2w)/\beta\}-1,\qquad D\log n=o(1)
$$
by (1). All other hypotheses of [FW43 §§4–6](fan43.md) are unchanged. Namely the spread uses one transverse direction, leaves the other free for disjoint translates, respects reflected reversal and the center sign, and the unit comparisons hold in the stationary slice. Apply the two-transverse-direction estimate there, the reflected product norm floor and (10) with $d=2304D/n$. This proves the claim.

At $n=2M$, $M/m\to A>0$, a successful full [ST134 (3)](stopped134.md) therefore requires $\beta_m^2=O(m\log^7(2\beta_m))$, by taking a subsequence otherwise. On the polynomial upper growth of [MP112 (2)](match112.md) this implies $\beta_m=O(\sqrt m\log^{7/2}m)$, so the three original seed costs of [CP110 (3a)](period110.md) are negligible there. In the excluded regime (1), the ordinary clipped sum itself is at least $(1-1/\sqrt8)/6-o(1)$ by ST134 (1). The exponent in (1) leaves the scale $n\asymp\beta^2$ open. A next target is the actual transverse displacement of a spread winding at larger widths, beyond the straight-product comparison.

The [finite diagnostic](critic136.py) tests endpoint order, narrow path rerouting, dyadic averaging and the polynomial derivative. It is no sample of the Wilson limit. The prior searches are those of FW43 and BT43. Additional default-branch and open-PR searches for Wilson winding transverse dyadic rectangle and Wilson path holonomy perimeter smearing returned no matches. A targeted literature search on weak-coupling Wilson rectangles and Polyakov lines supplied no additional input.
