# ED227. A local Wilson test on the exterior seen by the loss

27 December 2026 UTC. Working proof on the same ordinary four-dimensional pure SU(2) tori as [KB190](critic190.md), probability Haar, $H_p=\beta(1-\operatorname{Tr}U_p/2)$, $\beta\ge2$. The purpose is to exclude some possible bad pins in the conditional box test **after** selecting a slow direction and weighting by its actual heat-bath loss. No assumption about the classical gap, Perron overlaps or typicality of the selected vector.

## 1. The weighted law and the estimate

Let $\mu$ be the Wilson law, $h_i$ the complement of conditional expectation off link $i$, $H=\sum_i h_i$, $g_i=h_i f$, $D=\sum_i\|g_i\|_2^2>0$. Use any possibly complex $f$ with $\|Hf\|^2\le sD$, $0<s\le1$. Allow volumes arbitrarily large compared with $R$, with all periods at least $16R+8$. Sample $i,z$ and the field with law
$$
       \frac1D\, a(i-z)\, |g_i|^2\,d\mu,\qquad
       a(j)=\frac{\prod_{\nu=1}^4 \sin[\pi(j_\nu-R+1)/(4R+1)]}
                         {\text{sum of this numerator on the core}}          \tag{1}
$$
on bases $j\in\{R,\ldots,5R-1\}^4$, zero elsewhere. Use the base of the link in all translations. These are the normalized weights in [PC227](alternate227.md). In particular the likelihood of the **index** $i$ is $\|h_i f\|^2/D$ even when $D$ is very small.

Test an event $A$ on links with bases in a cube of side $\ell\ge2$, placed at any fixed displacement $u$ from $z$. It can use exterior links exclusively. Suppose on ordinary periodic four-cubes of side $L$ divisible by eight the probability of its simultaneous occurrence on any $j$ disjoint translates of the support cube is at most $p^j$ with the same $0<p\le1$ at every order $j$ up to the packing size. Take $8\ell\le L\le R/4$. Then for every $v>0$ the probability in (1) obeys
$$
 \boxed{\quad
 \Pr_*(A_{z+u})\le
 \frac{\log(1+(e^v-1)p)+ C\beta\ell^4/L}{v}
     + C L/R + C e^{C\beta L^3}(L/R)^2 .\quad}                        \tag{2}
$$
The estimate is uniform in the displacement, volume and $f$. The same upper holds for the mean fraction over **any deterministic list** of the displacements. At fixed $\beta,\ell$, taking $R\to\infty$ first at each $L$, then $L\to\infty$, then $v\downarrow0$, gives $\limsup\Pr_*(A_{z+u})\le p$ when the same $p$ works for all large $L$. Equivalently these auxiliary parameters may be chosen before selecting a single sufficiently large finite $R$. The law is weighted by the loss, not by $|f|^2$.

## 2. Replacing a distant or nearby observation tile

First note the volume-free bound
$$
 \sum_{i,j}\|h_jg_i\|^2\le C D .                                    \tag{3}
$$
For distinct links not on a common face the projections commute by the conditional factorization, so $\|h_j h_i f\|^2=\langle h_i f,h_j f\rangle$. Sum the inner products over all pairs to get $\|Hf\|^2$. For the removed pairs (including equality), bound both the modulus of the inner product and the squared product norm by the sum of the two squared residual norms. There are at most 19 choices per link. This proves (3) even without a separation gain.

Write $B$ for all links based in a side-$L$ cube and $P_B$ for expectation given the complement. Uniformly over all pins,
$$
 \|(I-P_B)g\|^2\le e^{C\beta L^3}\sum_{j\in B}\|h_jg\|^2.             \tag{4}
$$
Here is a direct comparison. At fixed exterior take two iid conditional samples $x,y$ and change $x$ to $y$ one link at a time in lexicographic order of bases, ordering ties by orientation. Before step $j$ the two complementary mixed fields have a density ratio against two independent fields bounded by $e^{C\beta L^3}$ in both directions. Indeed the exchange preserves product Haar and only faces meeting both changed and unchanged links of $B$ matter. They meet a constant-width neighborhood of the current coordinate slice or its end cuts and number $O(L^3)$. To be explicit, order first by the first base coordinate. Apart from its current and two neighboring layers, a face cannot meet both classes since its bases differ by at most one. Fixed exterior factors on unchanged or wholly changed internal lists cancel in the two-copy ratio. After domination by the product law on the two mixed coordinates, the incoming link value is an independent marginal conditional on the first field. This independence is used only under the dominating law. Its density relative to the target one-link conditional is at most $e^{24\beta}$ by the six incident faces. Hence the expected squared jump of $g$ is at most $2e^{C\beta L^3+24\beta}\|h_jg\|^2$ in the conditional norm. Cauchy along the at most $4L^4$ steps and the two-sample variance identity prove (4). The polynomial factor is absorbed.

Place a tile $B_z$ of size $L$ at $z+u$ with its corner there. For a fixed $i,j$, $\sum_{z:j\in B_z}a(i-z)\le C(L/R)^4$ by the maximum of the normalized sine weight. Consequently
$$
 D^{-1}\sum_{i,z}a(i-z)\|(I-P_{B_z})g_i\|^2
                       \le C e^{C\beta L^3}(L/R)^4 .
$$
For any tile reading between zero and one we may replace $|g_i|^2$ by $|P_{B_z}g_i|^2$ at the cost of the last term of (2), using Cauchy on the difference of squares. The replacement has total mass at most one and is measurable off the tile. This avoids a factor involving the inverse probability of the selected state.

## 3. An entropy cost for boundary faces only

Place $N\ge c (L/\ell)^4$ disjoint translates of the event inside the tile with a one-site margin, and let $J$ count successes. The expectation of $J/N$ under (1) differs from $\Pr_*(A_{z+u})$ by at most $CL/R$. For each translate shift the **summation variable** $z$, keeping $i$ and the field fixed. The $\ell^1$ change of $a$ per unit displacement is at most $C/R$ by the one-dimensional sine variation and the product rule. This step uses the full range of centers, even when the original test is on a thin wall.

Under the ordinary side-$L$ periodic law expansion over subsets gives $E e^{vJ}\le(1+(e^v-1)p)^N$. The conditional tile law for any exterior has density relative to that torus bounded by $e^{C\beta L^3}$, since only seam faces change and normalization at most doubles the cost. Jensen gives the first term of (2) for the conditional mean of $J/N$, uniformly in the exterior. Use the replacement of §2 only on this bounded reading. This proves (2). There is no need to multiply the error of the replacement by $e^{vN}$.

## 4. Actual Wilson pin exclusions

For a prescribed set of $k$ distinct plaquettes in the support cube, the test $\sum H_p\ge kD_0$ permits
$$
 p=\min(1,\exp[-k(\theta D_0-C_\theta)]),\qquad 0<\theta<1,            \tag{5}
$$
by [ST227 (2)](tilt227.md) on the **union**, applying exponential Markov once. For a family of $b$ alternative sets of the same size use $b$ times the expression inside the minimum. Count all $b^j$ choices on $j$ translated cubes. For instance, with face adjacency by a shared edge the degree is at most 20. A connected set of $k$ faces containing a specified face has at most $20^{2(k-1)}$ possibilities by tree traversal. Set $\ell=2k+5$ and fix $D_0$ sufficiently large. Even on the exterior selected by (1), the limiting probability that a prescribed root belongs to such a connected set with mean action at least $D_0$ is at most $e^{-ck}$ at each fixed $k,\beta$. For deleting pins use only the subsets consisting entirely of faces whose links are exterior, bounded above by the unrestricted family. This controls a fraction of roots. No claim about the absence of exceptional roots on a growing wall follows.

There is a direct test using pins alone. Take a boundary edge of the box on vertices $z+\{0,\ldots,6R\}^4$ with two exterior staples along distinct outward normals. Let $U_1,U_2$ denote the two exterior paths of length three, oriented like the edge. Their discrepancy satisfies
$$
 \frac\beta2|U_1-U_2|^2\le 4\sum_{p\in D}H_p                           \tag{6}
$$
for the four **other** faces of the elementary cube spanned by those normals and the edge. These faces use no internal link. Replace the two incident squares by the complementary four squares with the same boundary, sweeping the path and using the bi-invariant chord triangle inequality, then square. Thus $|U_1-U_2|\ge d>0$ permits (5) with $k=4,D_0=\beta d^2/32$. In particular a cancelled pair requires a large discrepancy. This covers the pair cancellations in [CL190 §1](collar190.md) and along the prescribed edge of [CH190 §1](chain190.md).

Fix $d,\eta,\epsilon>0$. For **any** deterministically specified list of these pairs on the box, the (1)-probability that a fraction at least $\eta$ have discrepancy at least $d$ is below $\epsilon$ for all large $\beta$ and
$$
                         R\ge e^{C_{d,\eta,\epsilon}\beta}.             \tag{7}
$$
Indeed in (2) use $p\le e^{-c_d\beta}$, $v=c_d\beta/2$, the fixed small support and then a fixed $L$ large enough to reduce the boundary term below $\eta\epsilon/4$. Increase the constant in (7) for the final two errors and use Markov on the fraction. A fixed finite menu of lists works by a union bound. This permits deleting e.g. coherent cancellation along a prescribed macroscopic edge in the low-state test. At $\beta_m\asymp\log m$ it permits a sufficiently large fixed polynomial side in $m$, since the volume limit at each cutoff comes first. It does not give the same bound at $R\asymp m$.

**What remains.** In PC227 it suffices to prove the core estimate on pins outside the deleted events, choosing combined loss probability below $1/2$ and $R$ large enough also for its localization error. More generally keep any further exceptional pins only within the remaining probability budget in (1). The proof does not exclude a single movable defect, a nearly flat but slowly changing large loop, or an unobserved scalar mode in a smooth bulk. The massive nearest-neighbor Gaussian of mass $M/m>0$ and its massless version with constant mode removed both have simultaneous subcritical action tails for bounded local gradient lists by the contraction of gradient times inverse square root of precision. Their limiting physical edges differ as in ST227 §5. This is a control on the action input only. A claim that these tails settle the box estimate would need additional dynamics.

**Decision.** Test the weighted interior loss on pins with the above exclusions, first including smooth boundary holonomy and then allowing sparse exceptional patches. Test any proposed estimate also on a massless Gaussian with Dirichlet pins, where slow interior waves survive. Do not require a uniform gap for all boundary degrees of freedom. The uniform interior estimate, nontrivial total matching, uniqueness and physical gap remain open. [Finite tests](exterior227.py). Same-family argument with separate-context criticism and a parallel suggestion of the lexicographic comparison. No independent or formal verification.
