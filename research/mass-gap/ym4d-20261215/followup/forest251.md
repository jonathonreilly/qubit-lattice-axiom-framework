# FP251. A pressure bound for entire forests, long cycles and sparse residual tests

28 December 2026 UTC. Use [CW251](crit251.md) and [GH250](gauge250.md), including their joint limit, **fixed** $K$, $b\sim m$ and $R=O(\log m)$. Use the spatial prior made by [AR250 §§2–4](all250.md) with zero time fields and all faces good. It is invariant under vertex gauges. Indeed at each corner rotate its quaternion variables by the endpoint frames of the open path they represent. Both Gaussian identities are equivariant since multiplication composes the endpoint actions, their dot products are invariant and the second split uses the orthogonal map defined by the first. The zero Gaussian has probability zero. Norm cutoffs, spherical anchors and exits commute with these rotations.

## 1. Actual pressure bounds

The block test may read an arbitrary deterministic set of direction entries, jointly and after binning. The estimates in this note allow nonsymmetric events as well. Regard the selected entries as a spatial multigraph, **forgetting time but retaining multiplicities**. Repeated uses of one entry count just once. Apply any fixed sequence of these deletions.

* Remove a leaf and its incident edge.
* Delete a path of $l\ge C_K\beta\log m$ edges whose distinct internal vertices have degree two at deletion. The path has distinct vertices except that the two ends may agree. In that case keep the base vertex. Choose the constant also depending on the fixed polynomial side bound.

If nothing remains, let $p$ be the probability of the test on **independent Haar directions**, using the actual bins. For every even $k\ge4$, uniformly in the set and in the event, with $D_k$ as in CW251,
$$
 e^{-o(1)}p\le D_k(A)^{1/k}\le e^{o(1)}p .                           \tag{1}
$$
The analogous estimate holds for $A^c$, including null events. Thus the smaller root is at most $1/2+o(1)$. This includes every spanning tree of $V-1$ entries taken at arbitrary times within the block and all $s^2$ parallel length-$s$ winding circles jointly. A union of distinct full spanning trees at different times need not pass the deletion rule.

If entries remain, define $\phi(U)$ on their **unbinned** block by applying one common Haar vertex gauge to these entries and filling all deleted ones by independent Haar, then taking the probability of $A$, with all the indicated bins. A fixed interval $[p_-,p_+]$ containing every $\phi$ gives the lower in (1) with $p_-$ and upper with $p_+$. No large $k$ is needed. In particular a uniformly disfavored side costs a fixed amount per mark. For a changing favored side see §4.

There is also a bound for arbitrary readings with a small remaining core. Assume [LL247](local247.md) with its inputs, $k/(\beta N)\to\infty$ and that **all remaining edges are at one time**. Enlarge the remaining set by all edges of every incident spatial plaquette. Suppose the enlarged set has vanishing cost in LL247 (1), or [OR247 (1)](orbit247.md) with its placement hypotheses and inputs. In particular the enlarged set may fit in $o(B^7/\sqrt{\log B})$ separated fixed-size boxes as there, $B=\lfloor\beta^{1/29}\rfloor$. Then for the very same test
$$
 D_k(A)^{1/k}\le p_A+o(1),\qquad D_k(A^c)^{1/k}\le 1-p_A+o(1)       \tag{2}
$$
for a common $p_A$ specified below. This is additive. In particular the same split upper $1/2+o(1)$ holds. All errors here are uniform over the tests at the given size and placement costs.

## 2. A conditional product bound

Set $T=K\beta$ in this section. Given all original rows, independently draw the good spatial face triples and anchors at each row by AR250. The conditional triple draws at a row are independent across faces with their own good restrictions. Given this whole record, direction entries are independent. For an entry with original link $x$, just before the exit the field is some $h$ with $|h|\le T/2$. By Bayes applied to [SN249 (4)–(5)](noise249.md) its posterior density against Haar is within absolute factors of the normalized weight
$$
                  \exp(Tu\cdot x-|Tu-h|).
$$
The same estimates below hold after arbitrary fixed left and right rotations or inversion.

Let $v=(Tu-h)/|Tu-h|$. This change of unit vector is uniformly bi-Lipschitz. Indeed $|Tu-h|\ge T/2$ and its inverse is $u=(h+t v)/T$, $t=-h\cdot v+\sqrt{T^2-|h|^2+(h\cdot v)^2}$, with uniformly bounded derivative after division by $T$. The log weight is $h\cdot x-|Tu-h||v-x|^2/2$. Integrating Gaussian upper and lower bounds about the inverse image of $x$ shows the normalized density is at most $C T^{3/2}$ and minorizes $c$ times normalized Haar on a translated angle ball of radius $T^{-1/2}$.

The latter normalized ball contracts each nontrivial Fourier matrix by at least $c/T$ in deficit. At identity its scalar multiplier in dimension $j\ge2$ is the ball average of $\sin(j\theta)/(j\sin\theta)$. For small $\theta$ the absolute ratio is bounded by $1-c\min\{(j\theta)^2,1\}$. Indeed for $j\theta\le1$ use the average of $\cos((j-1-2a)\theta)$ over $0\le a<j$, positive with mean squared frequency $(j^2-1)/3$. For $j\theta\ge1$ use $\sup_{y\ge1}|\sin y|/y<1$ and $\theta/\sin\theta\to1$. The outer half of the ball has fixed positive mass. Translation adds a unitary. The posterior therefore has norm at most $1-c/T$ on all these matrices by the minorization.

Consequently the product of $l\ge2$ distinct entries, after any such fixed rotations, has density within
$$
                    \xi_l=C T^{3/2}\exp[-c(l-2)/T]                   \tag{3}
$$
of one in supremum. Keep the first and last densities in second norm, each at most $C T^{3/4}$. Apply the intervening $l-2$ convolutions on the mean-zero space by Peter–Weyl, then Cauchy. In particular the sum of these errors for all deleted paths in a block is $o(1)$ by the choice of length, since at most $(2R+1)N$ entries occur.

Apply one Haar vertex frame to the whole observed block after any fixed rotations of each entry. For a leaf its frame gives one independent Haar edge conditional on all other frames and entries. For a path hold the endpoint frames fixed. Conditional on the original path entries, the internal frames give independent Haar values on the first $l-1$ transformed edges, oriented along the path, by successive changes of variables. Their full ordered product is fixed by the path and endpoint frames. By (3) this product in turn has density $1\pm\xi_l$ against Haar conditional on everything retained, including the endpoint frames. This works also for a cycle, whose product is conjugated. Thus replacing the whole path by independent Haar costs at most these factors on every nonnegative test. Iterate in the chosen order. Original entries conditional on the auxiliary record were independent, and each comparison removes the path before the next comparison. The accumulated log cost is $o(1)$ per block.

## 3. Independent orientations at the marked blocks

Use the exact capped unprojected circle first. Average its integral over independent vertex gauges $g_j$ at each row, rotating directions as well as original links. Factor out each projected temporal bond as in GH250 §1. The remaining density on the gauges is the product of the normalized $p_j(g_j^{-1}g_{j+1})$ of that section. The spatial weights have canceled in these factors. In particular $p_j$ uses **only original rows**, so the posterior sampling of §2 conditional on those rows is unchanged. In each gap there are $b-2R$ increments. Integrate out the intermediate gauges. By GH250 (2) and absolute Fourier inversion the resulting density between the bordering frames lies between $1-\zeta$ and $1+\zeta$ uniformly, where
$$
 \zeta=\left(\frac{1+z}{(1-z)^3}\right)^V-1=o(1),
                    \qquad z=e^{-c(b-2R)/\beta}.
$$
Replace all gap densities by one in both numerator and denominator. This costs at most $k\log[(1+\zeta)/(1-\zeta)]$ in the log ratio. Conditional on the original rows there is now an independent Haar starting frame per marked block, followed by the normalized increments inside that block. With these internal increments fixed, every transformed entry is a fixed left and right rotation followed by that single common starting frame. Apply §2 to each block. When a core remains, its conditional average lies in the specified interval regardless of the fixed rotations. Restore the gaps, take roots and use the pointwise comparison in CW251 §4 to pass to the finite-range direction law. This proves (1) and its interval version.

## 4. Changing preferences and sparse cores

For the rest take $k/(\beta N)\to\infty$. Let $w_A$ denote the norm of the marked operator in CW251 §3. The upper trace bound there works also without reversal symmetry since $|\operatorname{Tr}W_A^k|\le w_A^{k-2}\operatorname{Tr}W_A^*W_A$ by Hilbert–Schmidt Cauchy, and the last trace is at most $\operatorname{Tr}M^{2b}$ by kernel domination. Thus
$$
                       D_k(A)^{1/k}\le w_A+o(1)                        \tag{4}
$$
uniformly since $x^{1-2/k}-x\to0$ uniformly on $[0,1]$. Equality up to $o(1)$ holds under reversal symmetry, including for unbinned events, by the lower trace bound. Replace the capped transfer by the true unprojected one, attaching the **same normalized posterior** to every row. In Haar representation each marked kernel changes by factors between $e^{-b\varepsilon}$ and $e^{b\varepsilon}$ from the spatial weights and the two Perron roots. Use nonnegative kernel domination for the norms. Let $P$ denote the true unprojected stationary Markov transfer.

For fixed $a>0$ compress the two outside arguments to the spectral band $[e^{-a/m},1]$ of $P$. The error in norm is at most $2 e^{-ad/m}$ since an empty interval of length $d=b/2-R$ remains at each end and the middle operator is dominated in kernel by $P^{2R}$. Every vector in this band is invariant under the vertex gauges by GH250 §1 for large $m$. For two real units $f_i$ therein write $g_i=P^d f_i/\|P^d f_i\|$. After removing the factor $\prod_i \|P^d f_i\|$, the bilinear test is $E[1_A g_1(X_{-R})g_2(X_R)]$. Its absolute value is bounded by half the sum of the two marked second moments. Replacing each square by $g_i(X_\tau)^2$ for any $|\tau|\le R$ costs $O(\sqrt{aR/m})$ by Cauchy and the spectral displacement estimate.

This tilted stationary path is invariant under a common time-independent Haar vertex gauge. Apply §2, without any intervening frame changes. We have obtained
$$
 w_A\le \sup_g E[g(X_\tau)^2\phi(U)]
             +2e^{-ad/m}+o_a(1),                                   \tag{5}
$$
where the supremum is over real units of this band and $U$ denotes the unbinned retained directions. The same reasoning works for the complement with $1-\phi$.

If the retained entries lie at $\tau$, averaging $\phi$ against their posterior produces a gauge-invariant $[0,1]$-valued function of the **enlarged set** at $X_\tau$ alone. Indeed the good face triples are independently conditioned given the row. Only incident triples affect a requested entry, and the subsequent anchors and exits are per link. Integrating unrelated normalized posteriors costs one. Let $p_A$ be its true stationary expectation. The squared-tilt comparison in LL247 §1 or OR247 bounds the change under $g^2$ by $C_a$ times the square root of the specified cost by Hellinger Cauchy. First take the joint limit at fixed $a$, then $a\to\infty$ in (5). This proves (2), also when $p_A$ tends to zero.

## 5. If the favored side changes, it must survive on the core

Take any fixed $0<\gamma<1/2$. If both roots tend to one then the same holds for the two disjoint events
$$
 C_+=\{\min(\phi(U),\phi(U^{\rm rev}))>1-\gamma\},\qquad
 C_-=\{\max(\phi(U),\phi(U^{\rm rev}))<\gamma\}.                   \tag{6}
$$
Here use the original time slots of the core in the block and their reflections. These events can use continuous directions. Each root is measured against the same normalized law as $D_k$.

Indeed (4) forces both norms to approach one. For either test take real near-maximizing unit inputs for its true unprojected marked kernel, in stationary representation. Both satisfy $\|P^d f_i\|\to1$ by the middle norm bound. Their mass outside any one fixed band above tends to zero since $d/m\to1/2$ and the norm there is reduced by at least $1-e^{-ad/m}$. Project onto this band and normalize, changing the bilinear test by $o(1)$. Both marked squares in the argument of (5) must tend to one at $\tau=0$. Take either corresponding $g_i=g$. Hence under density $g(X_0)^2$ the favored conditional probability, $\phi$ or $1-\phi$, tends to one in mean. Time reflection preserves this density and the full process. Markov's inequality and the union bound give probability tending to one for the corresponding event of (6).

Moreover $\langle g,(I-P^b)g\rangle=o(1)$ since $1-x^b\le2(1-x^{2d})$ on $[0,1]$ and $\|P^d f_i\|\to1$. Thus in the expectation of the indicator one may replace $g(X_0)^2$ by $g(X_{-b/2})g(X_{b/2})$ with $o(1)$ error by Cauchy. This gives marked norm tending to one, also after restoring the cap. The two events are reversal invariant, so the lower trace estimate proves the claim. The two units may differ. A static residual fair bit choosing a side with conditional probability $1-o(1/k)$ gives both roots tending to one even though the unconditional preferences are equal. This comparison changes the dynamics.

**Decision.** Retire the fully deletable graphs and, on the stated inputs, those with the indicated small one-time cores as witnesses at the tested period. A dense network of short cycles remains. In particular two readings of a single edge at different times form a multigraph cycle of length two, even though each individual time is a forest. Their relative orientation survives the common gauge average. [TP251](temporal251.md) treats some such repetitions using the conditional time increments. The Fourier estimate concerns the **directions** conditioned on the original rows and the splitting data. Compare the distinct [LS234 (1)](strings234.md) for Wilson path products under a squared update loss. Searches of main for “Wilson spanning forest directions” and “Wilson Haar long cycles” and of open PRs for “Wilson spanning forest” returned no matching statement. Same-model exploratory proof and [finite controls](forest251.py). No unselected vacuum, interacting match or general edge is inferred.
