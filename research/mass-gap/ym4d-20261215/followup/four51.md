# FP51. Four signed projections with shared times

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead51. Exploratory extension of [JD50](diagonal50.md) at [b6f44613](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/b6f446139141feb77bebef609fd613b779d1f507). Same-family work. A time constraint lost to a linear dependence costs something in the enumeration of the two signed graphs. With the fourth projection this gives a high-difference estimate at the natural second-moment scale through order $\sqrt L$, then a different bound through order $L^{3/5}$. This is a Wilson estimate with an explicit heat price. There is no assertion of a physical heat upper.

## 1. Four lists

Take $v\ge1$ integer and $2v$ labels grouped into prescribed pairs. Draw independent integer variables $t_i$ per pair and $x_a,z_a$ per label, all atoms at most $C/L$ for $L\ge1$. Write $t(a)$ for the time shared by the pair containing $a$. For $H=(H_a)$ put
$$
 w(H)=\prod_a(1+\min_{b\ne a}|H_b-H_a|)^{-2}.
$$
Then
$$
 E\prod_{\epsilon=\pm1} w(t+\epsilon x)w(t+\epsilon z)
       \ \le\ C_1^v\max\{L^{-2v},(v/L)^{4v}\}.                 \tag{1}
$$
In particular the $L^{-2v}$ term cannot just be dropped. With $v=1$ and uniform independent coordinates on $L$ sites, both spatial equalities cost $L^{-2}$ and every projection ties.

Use the two-color graph of JD50 §1 separately in each coordinate. In each list retain the weights for the edges of a spanning tree in every nearest-neighbor component. The union of the two forests on one coordinate has minimum degree two counting a double edge twice. In each connected component thin it to a tree and one additional edge on a cycle using both colors. All retained weights were present at least once in the original bound. For fixed prescribed integer differences across those edges and given all times, the $2v-c$ tree differences cost $(C/L)^{2v-c}$, where $c$ counts components on this coordinate. The remaining equations around the cycles, after multiplying by color signs to eliminate the spatial differences, involve only times. Each change of color on a cycle gives a coefficient $\pm2$ at that label. Double edges give two such coefficients.

Call a component internal if it contains both labels of some prescribed time pair. Ignore the cycle equations of the $b$ internal components. On the other $c-b$ cycles there are at least two active labels per row with different time indices in that row. Each time column has at most two nonzero entries. Join rows sharing a column and mark any row with a column it alone uses. Let $k$ be the number of connected components of this row graph having no mark. The row rank is at least $c-b-k$. Indeed in a linear dependence the coefficient vanishes at any marked row, and one coefficient determines all others in a connected component. No assertion that every unmarked component costs a rank is needed.

**Counting the rank defects.** For this coordinate the number of retained colored graphs with the given $c,b,k$ is at most
$$
                        C_2^v v^{2v-c-b-k}.                       \tag{2}
$$
Here is the additional factor beyond JD50 (3). Work in its ordered component count before assigning labels. Prescribe sizes, a graph on the positions in each component, the $b$ internal components and one designated pair of positions in each such component. The last choices cost at most $C^v$ since $\prod_i d_i^2\le C^v$ for sizes summing to $2v$. With a uniform permutation of labels the induced matching on positions is uniform. The $b$ designated pairs occur with probability at most $(C/v)^b$. More generally fixing any $u\le v$ disjoint pairs costs at most $(C/v)^u$, by the product of the largest $u$ odd integers through $2v-1$.

For the $k$ unmarked components take disjoint groups of the remaining rows, of sizes $s_i\ge1$ and with $\ell_i\ge2s_i$ active positions in each group. All those positions must pair **within their own group**. Odd $\ell_i$ is impossible. For fixed groups the joint probability including the designated pairs is at most
$$
 C^v v^{-b}\prod_i(\ell_i/(2v))^{\ell_i/2}
 \ \le\ C'^v v^{-b}\prod_i(s_i/v)^{s_i}.
$$
Indeed sum at most $\prod_i\ell_i^{\ell_i/2}$ internal pairings. In the last inequality use $\ell_i/(2v)\le1$ and $\prod_i(\ell_i/(2s_i))^{s_i}\le e^{\sum_i\ell_i/2}$. The requirement of no internal pair in other components can be dropped for this upper count. The number of choices of ordered groups with given sizes is at most $\prod_i(ev/s_i)^{s_i}$. Sum ordered size lists at cost $C^v$, then divide by $k!$ because each successful unordered grouping has all $k!$ orders. This gives $C^v v^{-b-k}$ since $v^k/k!\le e^v$.

For completeness the original count before these probabilities is at most $C^v v^{2v-c}$. Sum over ordered positive component sizes $d_i\ge2$, at most $2^{2v}$ possibilities. On each set of positions a tree, an extra edge and the colors cost at most $C^{d_i}d_i^{d_i+2}$. Multiply by $(2v)!/(\prod_i d_i!)$ for labels up to order inside each component, then divide by $c!$ after summing the lists. Equivalently use uniform permutations and divide by $\prod_i d_i!$ after summing over the position choices, which are invariant as a family under relabeling positions. Use $d_i^{d_i+2}/d_i!\le C^{d_i}$ and $(2v)!/c!\le(2v)^{2v-c}$. This proves (2).

**Joint cost.** Write $C_0,B,K$ for the sums of $c,b,k$ over the two coordinates. Conditional on the fixed pairing, graph choices are separate and (2) applies to each. The time equations themselves are **not** independent. Their joint rank is at least the larger of the two ranks, hence at least $(C_0-B-K)/2$. Solve for pivot times after fixing all others. A unique real solution allows at most one integer choice. Count the two spatial forests given the times, then sum all prescribed differences with the retained summable weights. Up to $C^v$ the total for these indices is bounded by
$$
 v^{4v-C_0-B-K} L^{-4v+C_0-(C_0-B-K)/2}
    =(v/L)^{4v}(\sqrt L/v)^{C_0+B+K}.                              \tag{3}
$$
Since $b+k\le c\le v$, the exponent $C_0+B+K$ is at most $4v$. For $v\ge\sqrt L$ use the right side directly, for smaller $v$ insert $\sqrt L$ for $v$ on the left. The number of possible indices is absorbed in $C^v$. This proves (1). It is important to charge defects in **both** signed graphs even though only half the sum of the ranks was used.

## 2. Wilson variation

Use the exact geometry of [JD50 §§1–2](diagonal50.md). Ordinary periodic four-dimensional pure isotropic Wilson SU(2), half trace, probability Haar, $\beta>0$, periods $(2n,2n,p,2n)$ in time and $x,y,z$, $n,p$ even, $2d+2<p<n$, $d$ even comparable to $m$, $L=n/m\to\infty$. Use $Q$ for that probability and $D_1=Z_n(B)^2/Z_{2n}(B)$ on $B=(2n,p,2n)$ with each heat divided by its true physical time Perron power. A real gauge-invariant mark $|F|\le1$ has link endpoints in $[0,d]\times[-d,d]^3$. Take $G$ to be its $r\times r$ plane mean in $x,z$, or either time parity part, with pitch $h=8d$, $r\asymp L$ at fixed comparison constants and $rh\le n/4$. Set $U=U_0^h$ and $a=32$. For $1\le N\le n/(4h)$,
$$
 Y=\sum_{i=0}^{N-1}|(1-U)^a U^i G|^2,\qquad
 \boxed{\quad E_Q Y^v\le D_1[C(L^{-1}+v^4/L^3)]^v,\quad v=1,2,\ldots .\quad} \tag{4}
$$
Constants may depend on support and grid ratios. At $v=\lfloor L^{3/5}\rfloor$ this bounds $Y$ by $C'L^{-3/5}$ except with probability $D_1 e^{-v}$. At $v=\lfloor\sqrt L\rfloor$ it bounds $Y$ by $C'/L$ with the corresponding price.

To apply (1) use the product $M$ of the eighth powers of $1-U_{e_0\pm e_i}^h$ for both $i=x,z$ and both signs. Translating back by the spatial parts of each term changes at most a bounded number of rows and columns. Thus $\|(1-U)^aG-MG\|_\infty\lesssim1/L$ before any refinement. Its squared error summed over times costs $O(1/L)$. Enlarge the nonnegative sum for $M$ to $\lfloor n/(4h)\rfloor$ times. As in JD50 §2 refine all three grids modulo a sufficiently large fixed integer, first using Jensen on the spatial average inside each square and then on the $v$-th power of the average over time and classes. At fixed classes every count is comparable to $L$. The power samples $v$ independent time indices and the squares sample two separate spatial labels per index. These are only sums of labels on **one** Wilson field.

In each of the four readings apply the singleton disk argument of JD50 §2, [PC47 §2](rpcritic47.md) and [SC47 (3)](scalecritic47.md). The class offsets are fixed in a reading and the projection span is at most $n/2$ levels before the bounded stencil shifts. Replace the width constant there by one covering all 32 differences. Choosing the fixed refinement large enough leaves the same padding and positive gap inequalities. For a singleton keep eight differences along the selected direction, expanding the rest. At a tied level expand all its differences and bound the common insertion. Charge the *actual* unitary closure with the same diagonal price $D_1$. Thus on this product of stencils each reading bounds the absolute expectation by $D_1 C^v w(H)^4$, with $H$ its projected list in class indices. The geometric mean gives one price and exactly the four weights in (1). Restoring the time count multiplies its right side by at most $(CL)^v$. Together with the deterministic error this gives (4).

## 3. What remains

This estimates high differences. Applying [QV50 (3)](variation50.md) with the old one-step clipping event would still balance $Lu$ against $1/u$ at $\sqrt L$. One needs a different argument for large increments. Even at the level of (4), discarding $1/L$ fails for the single independent spatial half-trace plaquette at $\beta=0$ as in JD50, with $\binom{64}{32}$ replacing $\binom{36}{18}$. Continuity at each cutoff also rules out a uniform-in-$\beta>0$ omission. The main test remains physical heat at an unchanged coupling and the slowest state after arbitrary waits. A spatially constant sign that flips with exponentially small probability can have tiny high differences while adding a limiting invariant.

[Finite test](four51.py) · [output](FOUR51.txt) · [prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round51.md). The test enumerates pairings of cycle positions, ranks and count exponents. It does not verify the Wilson disk estimates or the limiting problem. Independent and formal verification remain open.
