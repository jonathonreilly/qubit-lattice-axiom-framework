# RC214. All decoys are Wilson histories

26 December 2026 UTC. Working result on the true normalized transfer of [PL214](lists214.md). With independent Wilson histories the common label produces an **exact** comparison to the heat in the standard representation of a symmetric group. A second argument bounds the price of conditioning on selected lists. The local alphabet is a permutation at each link. The necessary contraction of the surviving label information is open.

## 1. A loss and a heat comparison

Use the isotropic four-dimensional Wilson SU(2) stationary passage of $b\ge3$ bonds on the periodic spatial cube of side $s\ge4$, probability Haar, action $\beta\sum_p(1-\operatorname{Tr}U_p/2)$, $\beta>0$. The row transfer $P$ uses both spatial half weights, time links, true Perron division and ground-state conjugation. Write $K$ for the kernel of $P^b$ on gauge orbits against the stationary probability $\pi$.

Take $N\ge2$ **independent** passages. At each of the $M=(4b-3)s^3$ temporal and interior spatial links give the unordered list of their $N$ values, called $B$ collectively. Leave the two spatial end rows unlisted. All order information is erased separately at every link. The posterior on the assignments has a permutation at each listed link, with weights given by the product of the $N$ open Wilson laws, integrated over unlisted variables. Any prior factors from uniform permutations are common to all assignments. In particular the interior assignment rows are Markov given $B$, after summing the temporal permutations within each step and integrating the end rows. Conditional independence across time uses the **whole** permutation row.

Let $R$ be the law of these lists with just the first passage replaced by independent Haar entries. Given $B$, let $U_B$ be conditional expectation between the first and last interior assignment rows, in their conditional probability spaces, for the model with **all** passages Wilson. Use its restriction to the following subspace on each side. Given a function $F$ invariant under permutations of labels $2,\ldots,N$, write $F_i$ for the translate distinguishing label $i$. Take the span of
$$
               \sum_i d_i F_i,\qquad d=(1,-1,0,\ldots,0)/\sqrt2 .
$$
Denote the operator norm of this restriction by $q_B$, its Hilbert–Schmidt norm by $H_B$. With $q=\|P^b\|_{\mathbf1^\perp}$, $H^2=\operatorname{Tr}_c P^{2b}$, set $\ell=\lceil\sqrt{1+\beta}\rceil$. There are absolute constants $C,C_0$ such that for $N\ge C_0\ell^8$ one may put
$$
       \sigma^2=\exp\{C M\ell^3(\ell^5/N)^4\}-1.
$$
Then
$$
 \boxed{\qquad H^2\ \le\
 (1+\sigma^2)\left(\frac{N}{N-1}\right)^2 E_R H_B^2,\qquad
 H_B^2\ \le\ \frac{\|U_B\|_{\mathrm{HS},c}^2}{N-1} .\qquad}         \tag{1}
$$
There is **no additive term in centered heat**. For $z_B>0$ the conditional endpoint marginal laws are those in §2. The reference in (1) concerns only which lists to average. The conditional expectation on these lists is always computed with the Wilson weights of **all** copies.

If a list event $E$ of probability $\theta>0$ under the actual $N$ Wilson histories has $q_B\le q_*<1$ and $\sqrt\theta>4\sigma$, then
$$
       \boxed{\quad 1-q\ \ge\
   \left(\frac{\sqrt\theta-4\sigma}{\sqrt\theta+4\sigma}\right)^2(1-q_*) .\quad} \tag{2}
$$
Thus polynomial replication suffices for the selection cost and tiny overlaps are not discarded. In (1), $2b\sim C_*m\log L$, $L=s/m$, it suffices to keep $\sigma$ bounded, e.g. $N\ge C_2(\ell^8+M^{1/4}\ell^{23/4})$. [AV214 (5)](anova214.md) improves this sufficient width to $C_3(\ell^5\log(2\ell)+M^{1/4}\ell^{11/4})$. The target is $E_R H_B^2\le L^{-\gamma+o(1)}$ for a common $\gamma>0$ as $L\to\infty$ at every sufficiently large inverse spacing $m$, then refinement. A single signal of physical energy $L^{-2}$ contradicts that estimate by (1). The free massless oscillator cube of [GA30](activation30.md#limits-and-discrimination) contradicts even the sublinear log-heat target. At $b\asymp m$, (2) covers every centered state after every wait provided the factor stays positive uniformly.

## 2. Price for inserting one path

Here is the estimate used in both comparisons. Allow the $N-1$ background histories to be any independent mixture in the following sense. For each history choose the unconditioned stationary passage, the bridge given any fixed pair of **gauge orbits** of its two spatial ends, or product Haar. Fix these choices. Compare inserting one further stationary or orbit-pinned Wilson history with inserting a product Haar history and revealing only the unordered interior lists in either case. For the respective laws $Q_1,Q_0$,
$$
                 \chi^2(Q_1\Vert Q_0)\le\sigma^2 .                \tag{3}
$$
The estimate is uniform over the orbits, even if they have tiny prior probability. It also holds under averaging the choices with common weights by Cauchy. We prove it below. For comparison [UR136](period136.md) used a common raw prefix and a much smaller number of copies. Its obstruction remains in its stated regime.

First derive (1)–(2). Write $X_i,Y_i$ for the end orbits. Define $a_B(x),c_B(y)$ as the densities against $R$ of the list law given $X_1=x$ or given $Y_1=y$. By (3) and averaging,
$$
        E_R a_B(x)^2,\ E_R c_B(y)^2\le 1+\sigma^2 .
$$
Let $z_B$ be the list density of all Wilson copies against $R$. Conditional on the lists the endpoint marginals of one label are $a_B/z_B,c_B/z_B$ against $\pi$. Define the signed kernel $G_B$ against $\pi^2$ to be $z_B$ times the difference between the conditional joint laws of $(X_1,Y_1)$ and $(X_1,Y_2)$. These densities exist at fixed parameters by positivity and integration of the unlisted rows. Then
$$
                  E_R G_B=K-1
$$
exactly by independence before conditioning. The conditional pairing with $G_B/z_B$ is the pairing of $(f(X_1)-f(X_2))/\sqrt2$ with the analogous output difference, by exchangeability. The conditional second moment of the first difference is at most
$$
       \frac{N}{N-1}\int |f|^2 (a_B/z_B)\,d\pi ,
$$
by expanding the expected square of the sum of all $N$ readings. The differences factor through the internal rows by the Markov property, with the projections preserving the indicated label subspaces. Consequently
$$
  \int \frac{|G_B|^2}{a_B c_B}\,d\pi^2
                 \le (N/(N-1))^2 H_B^2 .
$$
Indeed the left side is the squared Hilbert–Schmidt norm in the two conditional single-label marginal spaces. Pointwise Cauchy with $E_R(a_B c_B)\le1+\sigma^2$ proves the first inequality of (1). For any two families $F_i,F'_j$ as above, their inner products are constant on the diagonal and constant off it by symmetry. Thus every unit vector $d$ of sum zero gives an isometric copy of the same subspace, orthogonal copies for orthogonal vectors. The same calculation for the two-row pairing gives identical restrictions since permutation-equivariant conditional expectations preserve the families. This realizes $N-1$ copies inside the centered operator and proves the second inequality.

For (2), by (3) the square roots of probabilities of any event change by at most $\sigma$ under one insertion, by the reverse triangle inequality for the $L^2$ norms of the square roots of densities on that event. To fix two endpoint pairs in the actual law, replace those histories by Haar one at a time and then insert two fixed-orbit bridges one at a time. Hence the conditional event probability given **both** pairs lies in $[(\sqrt\theta-4\sigma)^2,(\sqrt\theta+4\sigma)^2]$. At each selected $B$ the two endpoint differences $F,G$ satisfy
$$
 E[|F-G|^2\mid B]\ge (1-q_*) E[|F|^2+|G|^2\mid B]
$$
by the same factorization. Average with the indicator of $E$ and apply the two uniform probabilities. Before selection, for centered $f,g$, independence gives $E|F-G|^2=\int |f(x)-g(y)|^2 K(x,y)\,d\pi^2$ and $E(|F|^2+|G|^2)=\|f\|^2+\|g\|^2$. Taking the infimum gives (2).

## 3. A local estimate with polynomial coupling cost

Color the listed edges in a bounded number of colors so edges in the same color neither touch at a vertex nor share a plaquette. Greedy coloring suffices. Reserve disjoint groups of at least $cN$ background histories for the colors, for $N$ above a fixed constant. Enlarge the experiment by revealing the background entries, including endpoint representatives, **except** for each history's assigned color. At every listed link keep the values in the reserved group together with the inserted value as one anonymous list. The enlarged data determine the original lists. This only increases chi-square by conditional Jensen. Under either law the revealed background has the same distribution, independent of the insertion.

Given this reveal, all unrevealed background entries are independent. At a link they have densities $q_i(u)\propto\exp(v_i\cdot u)$ on $S^3$, $|v_i|\le6\beta$, allowing $v_i=0$. Under the Haar insertion the channels at distinct links factor. Let $T_e h$ be conditional expectation of a centered function of the Haar insertion at link $e$ given its anonymous list and the fixed reveal. Write $t_e$ for its operator norm on centered functions. We claim
$$
             E\prod_{e\in S} t_e^2\ \le\ (C\ell^5/N)^{|S|}          \tag{4}
$$
for every subset. This is an **average** over the reveal, not a pointwise lower on staple sizes.

Take a maximal $1/\ell$-separated net on $S^3$ in geodesic distance and its Voronoi cells, with ties resolved measurably. Their volumes are comparable to $\ell^{-3}$ by the inner and outer balls. Connect cells whose centers lie within $5/\ell$, giving bounded degree, and use as regions $D$ single cells and adjacent pairs. Partition each kind into boundedly many families of disjoint regions. Put
$$
       a_i(D)=|D|\inf_D q_i,\qquad |D|=\text{Haar probability}.
$$
For functions supported in $D$ with integral zero there, reveal whether the insertion belongs to $D$. In the affirmative case split each background density at that link into a uniform-on-$D$ component of probability $a_i(D)$ and the residual. Reveal the residual draws separately and keep the $k$ successful draws anonymous with the insertion. Conditional on the successes the latter $k+1$ samples are iid uniform on $D$, and the posterior mean is their sample average. In the negative case the tested function vanishes. Thus the squared norm on this subspace is at most
$$
 E[1/(k+1)] =\int_0^1\prod_i[1-a_i(D)(1-t)]\,dt
                \le \min(1,1/\textstyle\sum_i a_i(D)).
$$
This holds also on direct sums over a disjoint family with the maximum bound, by revealing the region of the insertion first. The augmentation can depend on the family. The comparison is always to the same original $T_e$.

For completeness the sum of local subspaces costs at most $C\ell^2$ in squared norm. Let $P_D$ project onto functions supported and centered on $D$. For all centered $h$,
$$
              \sum_D\|P_D h\|^2\ge c\ell^{-2}\|h\|^2 .              \tag{5}
$$
Take two independent Haar points and connect them by their shortest geodesic, divided into $k=\lceil\pi\ell\rceil$ equal steps. Consecutive cell centers in the sequence are equal or adjacent. Each sampled point along the geodesic has Haar law by invariance, hence each ordered cell transition has probability at most $C\ell^{-3}$. Telescope differences of cell averages and apply squared Cauchy. The variance of the cell averages is at most $C k^2\ell^{-3}$ times the sum of squared adjacent differences. The pair projections dominate this sum times $c\ell^{-3}$ by the cell volumes. The single-cell projections account for the remaining variance. This proves (5). With $L=\sum_D P_D$, write $h=\sum_D P_D L^{-1}h$ on the centered space. The sum of squared norms is $\langle h,L^{-1}h\rangle\le C\ell^2\|h\|^2$. Group into the bounded disjoint families and use Cauchy. It follows that $t_e^2\le C\ell^5/N$ whenever $\sum_i a_i(D)\ge cN\ell^{-3}$ for all regions at that edge.

To average this bound, apply independent Haar vertex rotations to each complete background history before forming the reveal. Its law is unchanged, also for each orbit-pinned history. With the original histories fixed, the staple directions of nonzero magnitude are now uniform and independent over the reserved slots **and all listed edges**. This uses disjoint vertices within each color and disjoint histories across colors. Staple magnitudes remain fixed. For $k=1+|v_i|$, integration in the polar angle gives $\int e^{v_i\cdot u}du\le C e^{|v_i|} k^{-3/2}$ by $1-\cos t\ge 2t^2/\pi^2$. With probability $\ge c k^{-3/2}$ the random direction lies within $k^{-1/2}$ of a given point in $D$. Since $\operatorname{diam} D\le C/\ell\le C'/\sqrt k$, then $\inf_D q_i\ge c k^{3/2}$. The constant density case is immediate. Hence $E a_i(D)\ge c|D|$. For independent $[0,1]$ terms with this mean lower, the probability that their sum is below $c' N\ell^{-3}$ is at most $e^{-c'' N/\ell^3}$, by applying Markov to its negative exponential and the chord bound for $e^{-x}$ on $[0,1]$. Union over $O(\ell^3)$ regions and use $t_e\le1$ on failure. For $N\ge C_0\ell^8$ the resulting bound is at most $C\ell^5/N$. The deterministic local upper uses only the rotated directions at the indicated link, giving (4) by independence before integrating the fixed histories.

## 4. Applying the product estimate

Expand the density $w$ of the inserted Wilson history in the orthogonal components $w_S$ of PL214 §1, against product Haar. Conditional on the reveal, the output likelihood is the image of $w$ under the product of the channels $T_e$ extended to fix constants. Different supports stay orthogonal and the squared norm of the nonconstant part is at most
$$
                \sum_{S\ne\varnothing}\|w_S\|_2^2 \prod_{e\in S} t_e^2 .
$$
We can improve the marginal bound of PL214. A spanning forest of $S$ has independent Haar law by gauge invariance, since vertex transformations act transitively on its link configurations. Given the forest, the density of each remaining link still has upper bound $A=C(1+\beta)^{3/2}$ by integrating the full one-link conditionals. Every surviving connected component of $k$ edges has a cycle and at least four vertices. The marginal density bound, hence squared norm bound, costs at most $A^{k-3}$ per such component. This multiplication requires no independence between components. Average using (4) and sum the unordered component families as in PL214. The exponent in the bound for one plus the divergence is at most
$$
          M\sum_{k\ge4} A^{k-3}(C\ell^5/N)^k
              \le C' M \ell^3(\ell^5/N)^4 ,
$$
proving (3).

As a separate consequence, the total variation distance of the true list law from independent Haar lists is at most $N\sigma/2$ by replacing whole passages successively and applying Cauchy in (3). At fixed coupling this tends to zero if $N/\sqrt M\to\infty$. At this larger width a fixed-probability selection may be sought even under **independent Haar** lists, while computing the actual Wilson assignment operator on the lists. The single-path detection threshold of PL214 is a different statement.

## 5. Meaning of the remaining norm

In a fixed interior row choose a canonical ordering of its unordered set of complete spatial configurations, for instance by the entries at one link, almost surely distinct. Call this ordered set the shape. The assignment consists of that shape and a permutation of the $N$ path labels. Conditional on the whole shape sequence, the initial permutation is uniform and consecutive relative permutations are independent with weights from the temporal Wilson steps after summing temporal assignments. Indeed each step is invariant under a common relabeling of both ends, and the boundary weights after integrating the exterior are invariant as well. In the distinguished-label subspace the relative permutations act by their $N$-dimensional permutation matrices on the zero-sum space. Thus each given shape path has an ordered product of doubly stochastic mean permutation matrices. To recover the actual operator one must average products over the **intervening shapes conditional on the two boundary shapes** with the actual boundary-shape transition probabilities. This retains the spatial matching of slots within a row. Disclosing the entire shape path can cost a large amount of information.

Conditional sampling of one bounded squared entry uses the same lists and two independent posterior histories, including all assignments. For a real pairing of two tests bounded by one, the product of two independent estimates is bounded by one. With independent conditional pairs, $\lceil1/(\eta^2\xi)\rceil$ suffice for additive tolerance $\eta$ and failure probability $\xi$. Estimating an outer mean requires independently refreshed lists with the correct law. This offers no tractable procedure for summing $(N!)^M$ assignments or estimating the whole heat with a few tests. A shape path retaining a copy identifier perfectly can have norm one despite complete marginal anonymity at every row.


**Why disclosing all shapes can fail.** Take two copies of $d$ independent stationary symmetric signs with one-step correlation $r\in(0,1)$. Observe their unordered pairs separately by coordinate at all $t+1$ rows under consideration. Assignments remain independent across coordinates. A coordinate showing opposite signs at both ends of one step has assignment-sign correlation $2r/(1+r^2)$ there, by squaring the aligned and crossed transition weights. A coincident pair anywhere breaks the transmission on that coordinate. The open assignment chain has free boundaries. Hence the norm on label differences between the outer observed rows is at most $(2r/(1+r^2))^t$ for **every** display, by the product basis of sign monomials. This example concerns the comparison of those observed rows themselves.

Now also disclose the two complete sign rows unordered at **each** time. Under the true labeling put
$
 D_j=\sum_{a=1}^d(X_{1a}-X_{2a})(Y_{1a}-Y_{2a})
$
for successive rows. The straight versus crossed log odds equal $(\operatorname{atanh} r)D_j$. Each summand lies in $[-4,4]$, has mean $2r$, and at this step the summands are independent. Hence $D_j\ge rd$ simultaneously except on probability $t e^{-r^2 d/32}$ by Hoeffding. Only the absolute value is needed, independent of the ordering convention. Given the complete shapes the remaining swap signs have independent increments, so their end correlation in modulus is the product of $|\tanh((\operatorname{atanh} r)D_j/2)|$. On this event it is at least $1-2t e^{-rd\operatorname{atanh}r}$. Thus even a product with a fixed positive edge can appear almost static on typical disclosed shapes. This falsifies the use of fully disclosed shape contraction as a necessary intermediate target.

**Decision.** Test the standard representation after *integrating* intervening shapes, particularly on independently shifted spatial walls. A bound on all other representations is unnecessary. Do not infer contraction from marginal anonymity or from a separate one-step average. The real-copy comparison removes a change of background law from the posterior and the additive thermal error, but does not prove the absolute upper or the construction. [Finite checks](copies214.py) exercise the likelihood expansion, the standard multiplicity and the copy constraint. No independent or formal verification is claimed.
