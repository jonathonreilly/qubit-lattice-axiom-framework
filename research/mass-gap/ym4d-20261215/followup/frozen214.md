# FR214. Too few real copies freeze the conditional label

26 December 2026 UTC. Working argument, using [TM138 (1)](tails138.md), [UR136 §§2–3](period136.md) and the experiment of [RC214](copies214.md). This is stronger in one respect than [SH214](shapes214.md). Here **all intervening shapes are integrated out**. The range of copy numbers is smaller. This concerns the auxiliary dynamics and is not a lower bound on the physical return.

## 1. Statement

Use exactly the $N$ independent open stationary Wilson histories, the unordered interior lists $B$, and the first and last interior permutation rows of RC214 §1. Thus the supplied isotropic four-dimensional SU(2) action has weight $\exp[-\beta\sum(1-\operatorname{Tr}U_p/2)]$ against probability Haar, retaining both spatial half weights, all time links and the actual Perron normalization. Let $W=b-2$, $W\ge 4$, $2W+2\le s$. For absolute $c,C>0$, $\beta$ sufficiently large and
$$
                  2\le N\le c\sqrt{\beta/\log\beta},
$$
put $\delta=C N e^{-cW}$ with constants adjusted below. When $\sqrt\delta<1/2$, except on a set of probability at most $\sqrt\delta$ under the **actual list law**, the standard block of RC214 has at least $N-1$ singular values $\ge 1-2\sqrt\delta$. In particular
$$
        q_B\ge1-2\sqrt\delta,\qquad
        H_B^2\ge(N-1)(1-2\sqrt\delta)^2 .                            \tag{1}
$$
This is one standard block, not the sum over its $N-1$ equivalent copies in the full operator. At fixed large coupling and $2b\sim C_*m\log(s/m)$ the bound tends to exact retention as the side grows. For $b\asymp m$, $\beta\asymp\log m$, it tends to exact retention in the iterated limit. In particular a fixed conditional contraction on a set of nonvanishing actual probability fails there. The one-replacement measure $R$ in RC214 (1) is different. No comparison with $R$ in this small-width regime is presumed.

## 2. Two posterior assignments on the same lists

Call one actual labeling $A$ and draw another $A'$ independently conditional on $B$. Both have the ordinary Wilson product marginal when the lists are averaged. Look at a square of $W$ by $W$ space-time plaquettes with one fixed spatial direction, spanning time from $1$ to $b-1$. Every link of this square is listed, including the two horizontal boundary lines. Use its lower and upper edges as the two sets of $W$ anchors. Almost surely all entries at each link are distinct.

Fix original label $i$ in $A$. Call a face bad if either

* any of the $N$ plaquettes there in $A'$ has action above $D$, or
* some mixed choice of entries there from $A$, containing label $i$ but not constant in the label, has action at most $D$.

On any other face, the label in $A'$ of the entry with original label $i$ must be the same on all four edges. Indeed its plaquette in $A'$ has cost at most $D$ and any change of original label is forbidden. The identity propagates over each component of faces joined by sides.

For any $k$ specified faces the probability all are bad is at most $\eta^k$, with
$$
        \eta=C\left(\max\{N e^{-D/4},\,N^3(D/\beta)^{3/2}\}\right)^{1/8} .       \tag{2}
$$
Use a parity class with at least $k/4$ vertex-disjoint faces, then specify a subset of at least $k/8$ having the same failure type. The subset choices cost at most an absolute exponential in $k$. For the first type specify a label on each face and apply TM138 at $u=1/4$ separately in each independent posterior history **after** averaging over $B$. For the second there are at most $4N^3$ label choices per face. At one change vertex rotate the end of one label by independent Haar. This inserts one free Haar factor in the mixed plaquette, simultaneously independently on the chosen disjoint faces. The ball of chord radius $\sqrt{2D/\beta}$ has Haar probability at most $C(D/\beta)^{3/2}$. This is the UR136 estimate with no fixed prefix. No product bound across the two types was used. Take $D=16\log\beta$. Choosing $c$ small enough in the copy threshold makes $\eta$ as small as needed at large $\beta$.

## 3. A single component covers most anchors

With probability at least $1-Ce^{-c W}$ over the pair, for this label one component of good faces reaches **more than three quarters** of each anchor line. Here are details that avoid a fixed error probability at an individual anchor.

If there are at most $3W/4$ vertex-disjoint good bottom-to-top paths in the graph of faces joined by sides, there is a set of at most $3W/4$ good faces whose deletion, together with all bad faces, cuts every such path. Use unit capacity through each good face by splitting it into an input and output vertex. Give connecting arcs and boundary-source and sink arcs capacity $W+1$. Augment by integral paths until there is no residual source-to-sink path. The residual reachable set gives a cut of capacity equal to the flow, which decomposes into disjoint paths and possibly cycles. A cut through the first row has capacity at most $W$, so a minimum cut uses only split arcs.

The deleted sites contain a left-right chain joined by corners or sides. To see this, add a reachable row just below the square and an unreachable one just above. Mark the remaining sites reachable from below, and trace the internal edges between different marks, with deleted sites counted unreachable. Degrees are even in the interior, and each vertical side has an odd number of changes. Thus some component joins the sides. Along that trace the adjacent unreachable sites must be deleted, and consecutive such sites touch at least at a corner. No edge borders the added upper row since the original upper row is unreachable. Erase loops from the site chain. A resulting simple chain of length $j\ge W$ has at least $j-3W/4\ge j/4$ bad sites. Its probability after summing choices is at most
$$
                  W\sum_{j\ge W} 8^j 2^j\eta^{j/4}\le C e^{-cW}
$$
by (2) for small enough $\eta$. Apply the same argument in the other direction to obtain a good side-connected left-right crossing too. It meets every side-connected top-bottom crossing by planarity of the square grid. This proves the component claim. Union over labels gives failure at most $\delta$.

## 4. Recovering one standard representation

For each original label $i$, a single label $j$ in $A'$ now agrees on more than three quarters of the lower slots of $i$ and more than three quarters of its upper slots. These $j$ are distinct since the majority sets intersect for every pair of $i$'s. They form a permutation.

Outside a set of list probability at most $\sqrt\delta$, conditional failure for the pair is at most $\sqrt\delta$. For each such $B$ fix **one reference** $A$ with conditional failure against $A'$ at most $\sqrt\delta$, by averaging. No sample of $A'$ is used to select it. At each end match the labels in the variable $A'$ to this reference by majority of slot agreements on that anchor line. If strict majorities do not specify a permutation, use the bijection on the first anchor there. This fallback is equivariant under every relabeling of $A'$. Both end permutations are conditionally uniform by exchangeability and agree with probability at least $1-\sqrt\delta$.

For any vector $u$ of mean zero on the $N$ reference labels, take the readings $u$ of the reference labels assigned to variable labels 1 and 2, subtract and divide by $\sqrt2$. They belong to the RC214 distinguished subspace, since the first reading is invariant under permutations fixing 1. On each end this map has squared norm $\|u\|_{\ell^2}^2/(N-1)$ by uniformity. Conditional on disagreement each end permutation is still uniform by simultaneous relabeling. The two readings coincide on agreement. Hence after isometric normalization the real part of the pairing is at least $(1-2\sqrt\delta)\|u\|_{\ell^2}^2$. The singular min-max principle proves (1). This is a statement about the actual conditional operator for a given $B$, not an efficient procedure to choose the reference.

**Decision.** Even averaging the intervening spatial matchings does not rescue the small-copy scheme. Work above this threshold, for instance at [HA214 (1)](harmonic214.md)'s sufficient width, and test the posterior there. The broad intermediate range and the physical estimate remain open. A gapped independent sign process in RC214 §5 behaves quite differently on its coordinate lists. [Finite controls](frozen214.py) test the cut certificate, the majority construction and the conditional contrast normalization. No independent or formal standing.
