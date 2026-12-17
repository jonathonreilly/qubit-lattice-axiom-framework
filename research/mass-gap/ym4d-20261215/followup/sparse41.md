# SP41. Observe the sites of the test, plus a remote collar

17 December 2026 UTC. Lead41, explicitly selected OpenAI GPT-6.3 Astra at max. Same-lineage exploratory argument, conditional on [LS41](last41.md), in particular its quantitative (4) and all its [QC41](curl41.md) inputs. No empirical premise or independent review.

The actual two-string test in LS41 need not condition on the full exterior at the separation scale. In a three-dimensional packing the **square** of the distant four-dimensional Green kernel is summable. One can reveal the other raw patches, with an additional full exterior only much farther away. This improves the exponent of the small return in the typical likelihood bound from $11/4$ to $19/8$. It also isolates a weaker sufficient hypothesis for excluding additional stationary states.

## 1. The finite modification

Use the normalized stationary transfer, signs, laws $P,Q$, predictors and statistic of LS41 §1 for the ordinary four-dimensional isotropic SU(2) Wilson law. Let $h$ be the side of the physical probe box in lattice units. The two placements over the same spatial site are a pair. For a sign at site $i$, observe all raw links read in **both** patches at each $j\ne i$, and also all links avoiding the concentric cube of side
$$
                        R_*=64 D^2 h .
$$
Assume $R_*<n/8$, with $D$ sufficiently large. Round with bounded changes. For each target use the center of its own spacetime patch. Let $B_i^*$ be the mean of that sign given this record and $v_*$ an upper bound on both sets of mean squares. It is equally valid for LS41 (1) to use
$$
                        \mu\le v_*+\sqrt{8 I/N}.                   \tag{1}
$$
The record for either target contains all raw supports for both preceding strings. The private coins remain independent. Thus the same tower property and exponential estimate apply. The entire record here is contained in the ordinary exterior used in LS41 at separation $D$, so the best bound on the new squares can only be smaller. In particular **LS41 (2)** including zero holds with this weaker premise at $0<\xi<1/2$. One may also drop the remote exterior entirely for (1) and (2), eliminating this last restriction. It is useful for the local, high-probability estimate below.

## 2. A sum of energies for disconnected observations

Under LS41 (3), with $A,M$ as there and $h\asymp m$, take $D^2=o(A)$. Then
$$
           v_*\le C D^{-8}+C(D^2/A+M^{-.07}).                     \tag{2}
$$
First integrate the unobserved links in the side-$R_*$ cube, keeping the observed raw patch links fixed. By the same finite plaquette conditional calculation as in LS41 §2, $B_i^*$ is a bounded gauge-invariant function of the inner observed patches and an exterior collar, all in side $R_*+O(h)$. In detail, in the ratio of conditional integrals, plaquettes not meeting an integrated link cancel. Any link read outside is within a fixed lattice distance of the boundary. This also covers patches that cross the boundary. One can enlarge the observed set for this function to the full intersecting patches and collar. The Perron passage uses finite windows containing the recorded links in this expression, followed by conditional convergence. Thus the symmetric comparison LS41 (4) has error at most $e=C(D^2/A+M^{-.07})$ on the **union** of this reading and the target.

In [RL40 §§2–3](relative40.md) let $B$ now comprise the intersecting patches at other spatial sites plus the collar. Use the open one-form energy on the side-$M$ cube $Q$, and let $H$ be the energy-orthogonal complement of the kernel of restriction to $B$. For $u\in H$ of unit energy and $x$ in the doubled target patch we claim
$$
 |u(x)|^2\le C h^{-2}D^{-4},\qquad
 |\nabla u(x)|^2\le C h^{-4}D^{-6}.                               \tag{3}
$$
Here gradients are unscaled edge differences. To see this, pair $u$ with the Green column of $G_1$ at $x$, or its source difference. We may replace the dual vector by **any** vector agreeing with it on $B$. Multiply the column by the maximum of the following cutoffs.

* A cutoff equal to one on the collar, supported on a concentric annulus at distances comparable to $R_*$ and with gradient bounded by $C/R_*$.
* For each included patch a cutoff equal to one there, supported in its triple, with gradient bounded by $C/h$.

All supports are interior to $Q$. For derivative order $k=0,1$ at the source, [SH40 §2](shield40.md) bounds the column by $C d^{-2-k}$ and its edge differences by $C d^{-3-k}$ at distance comparable to $d$. The squared energy of the modified column is at most
$$
       C\left(R_*^{-2-2k}+\sum_j h^2 d_j^{-4-2k}\right),            \tag{4}
$$
where $d_j$ is the distance of the patch center from the target. Indeed the energy there is a sum of squared component differences. The maximum cutoff and its differences are bounded in square by the respective sums of squares. Each patch costs $C h^4(d_j^{-6-2k}+h^{-2} d_j^{-4-2k})$, and the annulus uses the same computation at size $R_*$. Coincident or overlapping time copies do not require disjointness.

In a dyadic shell of distance $d\gtrsim Dh$, the number is at most $C(d/(Dh))^3$, by spatial packing with at most two time copies. Hence (4) is bounded by $C h^{-2-2k}D^{-4-2k}$, proving (3). Counting four-dimensional patch centers at every radius would lose this summation at $k=0$.

Take the target cutoff operator $T u=\chi u$ from RL40, supported on the doubled patch. For each component, the bounds in (3) are on **squared dual norms**, hence also on the sums of the corresponding squares over an energy-orthonormal basis of $H$. The cutoff difference costs $C/h$. Consequently
$$
       \|T\|_{\rm HS}^2\le C h^4(h^{-4}D^{-6}+h^{-4}D^{-4})
                         \le C D^{-4}.
$$
The common-color projection in RL40 (3) bounds the normalized correlation by $C(D^{-4}+M^{-.07})$. This step requires the scalar gauge-invariant reading. For $x=\mathbb E(B_i^*)^2$ use the tower identity with the target sign and transfer the two tests, product and squares as in LS41. This gives $x\le C(D^{-4}+M^{-.07})\sqrt{x+Ce}+Ce$, proving (2). The placement list is arbitrary subject to the separation. No product approximation of its joint law has been used.

## 3. Consequences for the slowest signals

In LS41 §3, choose $D\asymp C_0\mu^{-1/8}$ with $C_0$ large, $N\asymp(L/D)^3$. For $u=O(m\log L)$ and $\mu=L^{-o(1)}$, $D^2=o(A)$. Replace $B_i$ there by $B_i^*$ and $D+\log L$ in (7) by $D^2+\log L$. That estimate uses only the size of the local supports and the count at distance $O(M)$, unchanged here. For cylinders delayed far from their cuts use the intermediate chart in LS41 §3 and replace the same term by $D^2/A+A^{-1/2}$. The frozen martingale argument (8) applies without change. Thus the same event $S\ge\mu/2$ is typical under $P$, with product probability at most $\exp(-N\mu^2/32)$. Under the true laws both log likelihoods of LS41 (9) are at least
$$
                            c L^3\mu^{19/8}                        \tag{5}
$$
with probability tending to one. The same mixture test works by taking the mesh term at this new size. Its rejection cost per prefix and its independent-replica accounting are unchanged. The exterior conditioning in this proof is a bound on the predictors. The **implemented statistic** still uses just the true left marginal predictors. Its law does not require independent fields for different sites.

For example if a logarithmic wait has $\mu\asymp(\log L)^{-8}$ the exponent in (5) has denominator $(\log L)^{19}$ instead of $(\log L)^{22}$. No such rate of cutoff matching is assumed. The rescaled test on a different word may still give more information. Under QC41 every surviving centered buffered local word forces the cost $L^{3-o(1)}$ at such waits, incompatible with every strict subcubic power upper bound. A massive match only constrains the limiting ratio, without a uniform prediction on cutoff logarithmic waits. For a static common bit, the other sparse sites can still predict the bit to arbitrary accuracy. Indeed for independent signs conditional on a fair bit, with conditional means $\pm b$, the squared prediction of a new sign tends to $b^2$ by averaging the preceding signs. A constant information budget does not imply small predictions. An unobserved factor can evade both tests unless the matched family is total.

The next estimate is on the **sparse** history at a nontrivial interacting matching. Even an exponent much smaller than eight suffices in LS41 (2) with a complementary information bound and a common total family. Neither is proved there. This uses the common spatial list and distinct private coins from [ET41](et41.md) and [LS41](last41.md), with no arithmetic conclusion imported. See the [finite checks](sparse41.py) and [output](SPARSE41.txt).
