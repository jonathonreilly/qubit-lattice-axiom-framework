# EL298. A fourth-root replication bound on the original endpoint lists

30 December 2026 UTC. Same-family working argument and [exact checks](lists298.py). In contrast to [BR298](bridge298.md) the recorded entries here are raw, unsplit Wilson matrices.

## 1. Original experiment

Take [PS297 §1](shuffle297.md) with the separate **final-row-only** lists, on an even spatial side $s\ge6$, $V=s^3$, $\beta>0$, arbitrary $M\ge1$. Use $r$ independent stationary paths, labeled starts and the multiset of final matrices separately on each of the $3V$ links. Ordinary isotropic SU(2), probability Haar, integrated time links, both half weights and the true Perron normalization are unchanged. Put $L=\|f\|_\pi^2-\|P^M f\|_\pi^2$, where $f$ is an arbitrary invariant row reading. For a sufficiently large absolute $C$ and $0<\epsilon<1$,
$$
 \begin{split}
 r&\ge 1+C(1+\beta)^2\log(2+\beta)
       \left[K+(KV/\epsilon)^{1/4}\right],\quad K=C_0(1+\beta)^{3/2}
 \\
 &\Longrightarrow\quad
 (1-\epsilon)L\le E\operatorname{Var}(f(Y_1)\mid\text{record})\le L. \tag{1}
 \end{split}
$$
Take $C_0$ large enough for the six-face upper in [CH298 §3](common298.md). In particular at fixed coupling the sufficient price in volume drops from linear to fourth root. Full physical trajectories and independent stationary samples are still needed. Our construction uses the exterior of an auxiliary trajectory only as extra information in the proof.

## 2. Hiding one Haar draw among localized conditional draws

Color the endpoint links by direction and parity of the tail coordinate sum, six classes. Each class has disjoint vertices and no common face between distinct links. Allocate separate auxiliary trajectories to each color, in $b$ blocks of $k$ trajectories per color. As in PS297 reveal each auxiliary trajectory through one extra step, except the final links of its allocated color. Reveal unused trajectories completely. Given these exteriors the missing draws are independent with densities $g(x)\propto e^{h\cdot x}$, $|h|\le6\beta$. Conditional instead just on the gauge orbit of an exterior under the final-row vertex gauges, the nonzero directions $h/|h|$ for that color are independent uniform directions on the three-sphere. Indeed each transforms by the left and right endpoint gauges, which can be randomized independently on disjoint links. Lengths are orbit functions, starts unchanged. Assign independent dummy directions at zero.

Set $\delta=(1+6\beta)^{-1/2}/10$. Partition the unit three-sphere by Voronoi cells of a maximal geodesic $\delta$-separated net. They lie in radius $\delta$ and contain radius $\delta/2$ balls up to boundaries. Thus $J\asymp\delta^{-3}$ cells have Haar masses $h_j\asymp1/J$. Join centers within $3\delta$ and take a breadth-first spanning tree from a root. Following geodesics in steps of $\delta$ shows its depth $H=O(1/\delta)$, and packing gives bounded degree. Write $H_j$ for normalized Haar density on cell $j$.

For each tree edge $e=ij$ extract from $g$ the component
$$
     p_e(g)(H_i+H_j)/2,\qquad
     p_e(g)=c\min(h_i,h_j)\inf_{C_i\cup C_j}g.
$$
The sum is dominated by $g$ for a fixed small $c$ by bounded degree. At any fixed length $t=|h|$, $E_{\rm direction}p_e\ge c'/J$. In fact a cap of directions of radius $(1+t)^{-1/2}$ about the first center has probability at least $c_1(1+t)^{-3/2}$. Throughout the two cells for those directions $g\ge c_2(1+t)^{3/2}$, by the radial integral upper $\int e^{t x_1}dx\le C e^t(1+t)^{-3/2}$ from $1-\cos u\ge2u^2/\pi^2$. Thin each component by the length-dependent factor $(c'/J)/E_{\rm direction}p_e$, assigning the rest to failure. Conditional on the orbits, the categorical draws now have the same probabilities independently at every missing site and path. After giving the actual exterior and the categories, selected values on an edge have precisely the indicated two-cell law.

Take $n=\lceil C H\log(4J)\rceil$, $k=\lceil C'Jn\rceil$. By the binomial tail bound and a union over the tree, a given block at a given link has at least $n$ draws per tree edge with probability at least $3/4$. Keep the first $n$ for each and reveal all others. For a child edge $e$, count how many of these $n$ choose its child cell. These counts are independent with probabilities $a(z)=2^{-n}\binom nz$ (zero outside $0,\ldots,n$). Let $u_j$ indicate the tree path from the root to $j$. The submeasure
$$
 w(z)=\min_j\prod_e a(z_e+u_j(e)),\qquad
       \Pr(\text{success},z,j)=w(z)h_j                            \tag{2}
$$
fits the count law with actual counts $z+u_j$. Indeed at any count vector sum over $j$ using $\sum h_j=1$. The counts after the shift add one occurrence in cell $j$ and remove one at the root. Thus on success the unordered values can be generated as the counts at $z$ minus one at the root, plus **one independent Haar sample**. The residual counts are nonnegative since the shifts along every root edge are feasible. Reveal the success flag and residual values, never the hidden cell or the assignments of the selected values to their paths or tree edges. Reveal everything on failure.

The mass $\sum_z w(z)$ is bounded below absolutely. Under the unshifted product binomial, with probability at least $3/4$ every $|z_e-n/2|\le C_1\sqrt{n\log(4J)}$ and every sum of deviations on a root path is at most $C_1\sqrt{nH\log(4J)}$ in absolute value, by Hoeffding and a union bound. The log ratio on shifting one count is
$$
 \log((n-z_e)/(z_e+1))
       =-4(z_e-n/2)/n+O(1/n+(z_e-n/2)^2/n^2).
$$
Thus every path log ratio is at least $-1$ by enlarging $C$ in $n$. This proves the claim. In particular $k=O((1+\beta)^2\log(2+\beta))$.

By further independent thinning, every block and link can have the same absolute success probability $q_0>0$ given the orbits, independently. Hide its successful Haar sample together with the first path's true value, revealing only the unordered pool. The predictor receives enough to recover the original lists. The extra exterior, failed labels and residual data are independent of the first trajectory, and conditional on them the hidden auxiliary draws are independent Haar. Consequently it suffices to analyze independent pool sizes $N_e=1+\operatorname{Bin}(b,q_0)$ and independent Haar decoys. No independence of the original nearby Wilson links was used.

## 3. Cycles and small denominators

Fix the first start. Write $p$ for the endpoint density, $h$ for a centered invariant reading of $p$-second norm one. For an edge set $S$ let $\nu(S)$ be its graph cycle rank. Its marginal density is bounded by $K^{\nu(S)}$ since a spanning forest has joint product Haar by vertex gauges, and each remaining conditional density is bounded by $K$. Write $g_S$ for the orthogonal component of $g$ depending on $S$ and centered in each of those coordinates under product Haar. For $g=p$ or $ph$, $g_S$ vanishes at a leaf, and $\|g_S\|_2^2\le K^{\nu(S)}$ by conditional Cauchy before centering.

Use independent Haar pools as reference including the same sizes. Write $T_*$ for averaging over a uniform choice of one index in each pool. The data law has density $T_*p$. For a centered term, distinct choices on an active coordinate are orthogonal. Put $\alpha=1/[q_0(b+1)]$. Then
$$
 \|T_*(ph)\|_2^2=\sum_{S\ne\varnothing}(E N_e^{-1})^{|S|}\|(ph)_S\|_2^2
      \le \sum_{S\ne\varnothing\ \text{leafless}}\alpha^{|S|}K^{\nu(S)}.
$$
Here $E N_e^{-1}\le\alpha$ by integrating the binomial generating function. Also $E N_e^{-2}\le2\alpha^2$ by $1/l^2\le2/[l(l+1)]$ and integrating against $1-t$.

Condition now on any planted endpoint $y$. Expand $E_y^*|T_*p-1|^2$ into ordered pairs of nonempty components on $S,S'$, $U=S\cup S'$. One-sided edges must use planted entries. On common edges both choices must be the same, by centering. Let $P$ be the common edges where both choose the plant and $J$ those where both choose a common unplanted value. The probability costs at most $\alpha^{|U|}(2\alpha)^{|P|}$. Expand the two centered terms by inclusion-exclusion into at most $4^{|U|}$ products of marginal densities $p_A p_{A'}$, $A\subset S,A'\subset S'$. Bound the second by its supremum and integrate the first over $J$. The exponent of $K$ is at most
$$
       \nu(A\setminus J)+\nu(A')\le \nu(U)+|P|.
$$
Indeed edge-supported cycle spaces intersect in the cycle space on the intersection, here supported on $P$, and their sum lies in the cycle space on $U$. There are at most $3^{|U|}$ support pairs for each union, itself leafless. Summing over $P$ gives
$$
 \sup_y E_y^*|T_*p-1|^2\le
 \sum_{U\ne\varnothing\ \text{leafless}}
       [12\alpha(1+2\alpha K)]^{|U|}K^{\nu(U)}
             \le \exp(C V K\alpha^4)-1                              \tag{3}
$$
for $\alpha K$ absolutely small. Each connected component of size $l$ has at least four vertices, $l\ge4$, $\nu\le l-3$. Sum $V C^l$ possible components and exponentiate as in CH298. The numerator obeys the same bound. Where $T_*p\ge1/2$ the explained variance is at most twice the squared numerator norm. Else use conditional Jensen and four times (3), uniformly in the planted endpoint. Choose $b$ large enough to make their sum at most $\epsilon$. This proves (1) after forgetting the extra disclosures and averaging over starts. The upper follows by prediction from the first start alone.

## 4. Why the volume question needs a Wilson input

Here is a sharp price in a comparison class. Start with the $n$ disjoint signal squares, signs $S$, posterior $F$, parameter $c$, and transition of [BR298 §6](bridge298.md). Add one independent Haar tag square per signal square, with $T_j$ the sign of its trace. Give each tag an independent transition with density $1+u T_j T_j'$ against Haar. In the observed coordinates multiply the first signal edge on each square by the central matrix $T_j I$. This invertible change commutes with the gauges. Given $S$ and the tags, the endpoint signals now have densities $1+cS T_j f_j$ per square, $f_j$ half the trace in the observed coordinates. The stationary process is the transported product of the old signal process and the tags. The largest centered one-step eigenvalue is $u$ for $0<u<1$ and the vacuum is simple. All one-link endpoint conditionals given the other endpoint links and the start have bounded densities for fixed $c<1$, since the tag factor is at most two and the signal factor lies in $[1-c,1+c]$ before normalization.

Draw $r$ independent paths with labeled starts and the original separate endpoint lists. Put
$$
 W_j=r^{-4}\sum_{a,b,d,e=1}^r f_j(Y_{a,1},Y_{b,2},Y_{d,3},Y_{e,4}),
$$
where $Y_{a,i}$ means the $i$th signal edge of path $a$ on square $j$, with the original loop orientations. Given the endpoint signs $S_1,\ldots,S_r$, the scores $T_{0,1,j}W_j$ are independent across $j$, with $T_{0,1,j}$ the tag of path one at its start. Their means and second moments satisfy
$$
           E[T_{0,1,j}W_j\mid S_1,\ldots,S_r]
                =\frac{cu^M S_1}{4r^4},\qquad E[W_j^2\mid S_1,\ldots,S_r]
                \le C/r^4.                                         \tag{4}
$$
Only complete tuples from one path survive gauge averaging and only the first correlates with the starting tag. The trace-half second moment under Haar is $1/4$. For the upper use multilinearity to express $W_j$ through four sample-mean matrices. Each edge is marginally Haar independently across paths even given the signs. Its mean matrix has eighth moment $O(r^{-4})$ by expanding coordinates and excluding singletons. Apply Hölder to the four squared lengths.

At $u=e^{-1/m}$, $M/m\to A_*>0$, $m e^{-c'n}\to0$ with the BR298 constant, the true unit signal loss tends to $1-e^{-2A_*}$. Yet if $r=o(n^{1/4})$ the summed score recovers $S_1$ with error at most $C r^4/(n c^2 u^{2M})\to0$. Thus the observed residual on the transported unit $F/\sqrt b$ tends to zero. The prior label from the tag is important here.

Conversely give the observer all endpoint tags and auxiliary endpoint signs. Decompose each auxiliary signal square into a Haar component of mass $1-c$ and its remainder, revealing the failures. For $B\sim\operatorname{Bin}(r-1,1-c)$ successes, the four remaining lists on that square have density $1+cS_1 T_{1j}W_j^{(B+1)}$ against independent Haar lists, using the same average with $B+1$ entries. Its squared distance to one is $c^2/[4(B+1)^4]$ by orthogonality of distinct choices. Conditional on the first endpoint sign and the starts and tags, the squares and auxiliary flags factor after fixing the other endpoint signs. Since $E(B+1)^{-4}\le C_c/r^4$ by the binomial tail, the joint squared likelihood distance is at most $\exp(C_c n/r^4)-1$. The extra data preceding these lists give no information about $S_1$ beyond the starts. For $r\gg n^{1/4}$, bounded prediction therefore has asymptotically the same loss as given just the starts, by total variation and $F\to S_1$ in second mean. This is the opposite regime to (4). A massless dispersion $u=e^{-2\pi/s}$ with $M/s\to0$ or a frozen tag leaves the true lower at zero in the limit.

**Decision.** Retire a volume-free implication using only gauge symmetry, bounded one-link densities and a true gap. The tagged example is a nonlocal comparison, not an obstruction on Wilson alone. At logarithmic running and $s\asymp M$, a square-root-in-$M$ number of paths lies below the sufficient fourth-root-in-$V$ price even before the coupling factors. No necessity at this tuning follows from our example. Prefer BR298 when auxiliary gauge pieces are allowed. The actual absolute Wilson loss, [physical heat](activation30.md#limits-and-discrimination), total interacting construction, simple vacuum and independent verification remain open.
