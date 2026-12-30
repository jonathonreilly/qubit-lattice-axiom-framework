# CP286. One deletion for every Wilson count and the entire spectral list

30 December 2026 UTC. Working refinement of [CY286 §§1–4](cycle286.md) and [SG286 §§1–5](graph286.md). Same model family. [Finite checks](common286.py). No empirical inputs.

## 1. A common graph

Keep CY286's ordinary isotropic Wilson normalization and both geometries. Use its single random graph $G$ with $d\ge1$, $k\log d=o(W)$ and $h_0=2\lceil4B/b\rceil$. Delete simultaneously all edges on original simple cycles of length **strictly below** $h_0$, obtaining $G_*$. Use the directed-edge matrix $U_*$ of CY286 §4 on this one graph. With probability $1-e^{-\Omega(W)}$,
$$
 \boxed{\quad \operatorname{Tr} U_*^j
      =\sum_{\substack{h\mid j\\h\ge h_0}}2h C_h
        \quad(1\le j\le2k) .\quad}                                        \tag{1}
$$
Here $C_h$ counts simple unoriented cycles of the **original** graph, zero at odd lengths. Successive subtraction of the contributions from proper divisors gives the entire vector in CY286 (1). It uses one deletion rule and polynomially many operations in $n,k$. In particular the weighted singular values of the original real matrix are no longer needed once the graph has been drawn.

Moreover, the subgraph formed from **all** edges on original simple cycles of length at most $2k$ has maximum degree bounded by a fixed constant with probability $1-e^{-\Omega(W)}$. In SG286's range $d\ge k^4N^3$, writing $\widetilde G$ for the graph after deleting any subset of these edges, with the same vertex set, we therefore have with probability tending to one
$$
 \sup_{\widetilde G}\ \sup_i\,
 \left|\left(\frac{\sigma_i(\widetilde G)}{\sigma_0(\widetilde G)}\right)^k
            -\left(\frac{\sigma_i(G)}{\sigma_0(G)}\right)^k\right|
                 =O(k/d).                                                \tag{2}
$$
Use rectangular adjacency matrices and pad the lists by zeros. Thus the **same** $G_*$ gives both the uniform individual spectral accuracy of SG286 (1) and the physical heat estimates of CY286 (2) by (1).

## 2. Distant cycles and integer subtraction

Condition on the good split matrix of CY286 §2. Call cycles of lengths $h_0$ through $2k$ controlled. With exponentially high probability any two distinct controlled cycles have graph distance greater than $2k$. Indeed CY286 already excludes intersection. Conditional on the presence of two specified disjoint cycles, a shortest path of length $a$ between them uses no planted edges. Its weighted count at fixed endpoints is at most $d^a(F'^a)_{xy}$ by extending the sum over all walks, as in CY286 (6). Here $F'$ is the split symmetric dilation. Thus distances at most $2k$ cost at most $(2k)^3 d^{2k} e^{-c_1W}$ by CY286 (3). The sum of probabilities of ordered disjoint planted pairs is at most the square of the sum in CY286 (5), by independence. This costs only $e^{o(W)}$. No control of the total number of cycles shorter than $h_0$ enters.

By CY286 (6), with the same probability every controlled cycle survives the deletion. Every positive-length cyclically nonbacktracking closed walk in $G_*$ of length at most $2k$ has connected edge support of minimum degree at least two. A leaf would force an immediate reversal, possibly at the starting point. This support contains a simple cycle, necessarily controlled. A second such cycle would be within distance $2k$ in $G$, which was excluded. A connected graph with exactly one cycle and no leaves is that cycle, by removing attached trees. Consequently the walk runs around a single cycle an integral number of times. There are exactly $2h$ choices of first directed edge, even for multiple traversals. The trace interpretation in CY286 §4 proves (1).

## 3. Bounded deleted degree even among short cycles

Fix a vertex $x$ and count ordered lists of $p$ simple cycles of length at most $2k$ through $x$, each using an edge incident to $x$ that was absent from the preceding cycles. Here $p$ is a fixed positive integer to be chosen. Treat $x$ alone as the first plant, extending the plant after each cycle. At all stages the current plant has at most $1+2pk$ vertices.

Given the presence of the planted edges, the next cycle must use a fresh path with both ends in the plant. A single fresh excursion from $x$ back to $x$ is allowed. Read the cycle starting at $x$ and specify its length, each visit to a planted vertex including its label, and which steps use old edges. This costs at most $(C_p k)^{Ck}$ descriptions, since unplanted vertices need only a placeholder. Between visits, each fresh path of length $a$ again costs at most $d^a e^{-c_1W}$ by CY286 (3), extending only a sum of products from distinct new edges. Specified old steps cost one. There is at least one fresh path, so the conditional expected number of choices for the next cycle is at most
$$
                  (C_p k)^{Ck} d^{2k} e^{-c_1W}\le e^{-c_1W/2}
$$
eventually, since $k\log k=o(W)$ and $p$ is fixed. Induction on prescribed planted lists bounds the expected count by $e^{-pc_1W/2}$. Only the presence of those edges was conditioned upon.

If the union of all these short-cycle edges has degree greater than $2(p-1)$ at $x$, one can choose $p$ cycles successively since each uses just two incident edges. Choose $p$ with $pc_1/2>\limsup N/W$, where $N=\log n$. Union over at most $24n$ vertices proves the degree assertion. It is uniform over subsets of deleted edges.

The removed rectangular matrix now has bounded operator norm by its row and column sums. Each singular value therefore changes by $O(1)$. At the indicated degrees $\sigma_0(G)=(1+o(1))d$ with probability tending to one by the centered norm comparison in SG286 (7), so the normalized singular values change by $O(1/d)$. The derivative of the $k$th power on $[0,1]$ is at most $k$. This proves (2).

**Control and decision.** Deleting instead through length $2k$ preserves (2) while killing every positive Hashimoto trace through $2k$. On the other hand at the polynomial degrees of SG286 the ordinary adjacency trace still suffers its lower bound there, since only $O(n)$ edges have been removed from $\Omega(nd)$. Keep a common deletion below $h_0$ and subtract all proper divisor contributions if the same graph is to determine the heat by (1). The individual spectral comparison alone cannot justify this substitution. No Wilson upper, matched construction, simple vacuum or physical edge follows.
