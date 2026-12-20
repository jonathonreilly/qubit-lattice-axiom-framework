# GN107. Long cycles at a Wilson time crossing

20 December 2026 UTC. OpenAI Codex. Working argument, independent verification open. This estimates the individual coefficients of the temporal kernel from [OA64 §3](outside64.md) on large graphs, even with up to eight fixed temporal links. It works at arbitrarily large coupling. It will be used before the two periods are compared.

## 1. Uniform estimate

Use any even spatial torus of side $s\ge8$ and the SU(2) density $k(u)\propto \exp(\beta\operatorname{ReTr}(u)/2)$ normalized in probability Haar, $\beta\ge2$. Let $G$ be a graph of spatial lattice edges over which temporal plaquettes may be included. Specify up to eight vertices as terminals and keep their temporal links $h_v$ fixed and **distinct variables**. Identify all terminals to one root only for computing the girth and for graph bookkeeping. Count a loop as length one, parallel edges as a cycle of length two and a forest as having infinite girth. Require the resulting girth to be at least an integer
$$
                             g\ge C_0\beta\log(2+\beta).
$$
For $S\subseteq G$ write
$$
 A_S=\int\prod_{e=uv\in S}
       (k(x_e h_v y_e^{-1}h_u^{-1})-1)
                      \prod_{v\ \text{not terminal}}dh_v .
$$
Here $x,y$ are arbitrary spatial rows. In particular $\sum_{S\subseteq J} A_S$ is exactly the integrated kernel on mask $J$ with the terminals left open. For absolute constants and sufficiently large $C_0$,
$$
 \boxed{\ \sum_{\varnothing\ne S\subseteq G}
            e^{c|S|/\beta}\|A_S\|_\infty
       \le \exp\!\left(C|G|\beta e^{-c g/\beta}\right)-1.\ }             \tag{1}
$$
The supremum includes both rows and all terminal values. Here $|G|$ counts edges. A long simple path between two terminals is included even if it makes no cycle before identification.

## 2. Integrate chains first

Let $f_l=(k-1)^{*l}=k^{*l}-1$ in group convolution. For integer $l\ge1$,
$$
 \|f_l\|_1\le C e^{-c_1 l/\beta},\qquad
 \|f_l\|_\infty\le C e^{-c_1 l/\beta}
                              \max(1,\beta/l)^{3/2}.                 \tag{2}
$$
Indeed the scalar on the dimension-$d$ representation is $a_d=\int k\,\chi_d/d$ for $d\ge2$, where $\chi_d(\theta)=\sin(d\theta)/\sin\theta$. The constant scalar for $k-1$ is zero. The conjugacy-angle density before weighting is $(2/\pi)\sin^2\theta$. Thus $\|k\|_\infty\le C\beta^{3/2}$ and $[1/\sqrt{\beta},2/\sqrt{\beta}]$ has probability bounded below under $k$ by comparison with $e^{-c\beta\theta^2}$ on $[0,\pi]$. There
$$
                  |\chi_d|/d\le 1-c_2\min(d^2/\beta,1).
$$
For $d\theta\le2$ the quotient is nonnegative. Average $\cos((d-1-2j)\theta)$ for $0\le j<d$ and use $1-\cos z\ge c z^2$ on $[-2,2]$ and the mean square $(d^2-1)/3$ of the frequencies. For $d\theta>2$ use $d\sin\theta\ge4/\pi$. Elsewhere use the bound one. This gives $|a_d|\le e^{-c_3\min(d^2/\beta,1)}$.

For $l\ge2$ sum $d^2 |a_d|^l$. This bounds the supremum by character orthogonality and central convolution (the character expansion is the usual sine series after multiplication by $\sin\theta$). Up to $\sqrt\beta$ use the Gaussian sum $\sum_{d\ge2}d^2 e^{-c_3 l d^2/\beta}$. Above it use $e^{-c_3(l-2)}\sum d^2 |a_d|^2\le C e^{-c_3(l-2)}\beta^{3/2}$ by Parseval. These give (2), decreasing $c_1$ if needed. At $l=1$ use the direct bound. For the first norm also use $\|k^{*l}-1\|_1\le2$.

In a chain with internal degree two at nonterminals, reverse edges as necessary using inversion symmetry. Successive integration gives exactly $f_l(X h_{\rm end}Y^{-1} h_{\rm start}^{-1})$ with the two spatial products $X,Y$ in path order. This follows by changing the intermediate variable to the argument of the first factor and cyclically permuting the second argument by centrality. The formula also applies when the endpoints coincide. Different incidences of the bookkeeping root use their actual terminal values.

## 3. Branches, cycles and the cost of short chains

A nonterminal leaf kills the integral by Haar averaging. Consider a remaining connected component of $m$ edges **after identification**, allowing degree one only at the root. It has a cycle, hence $m\ge g$. Put $\rho=(\log g)/g$. Every subgraph with $u$ edges has cycle rank (edges minus vertices plus components) at most $C\rho u$. In the present component there are at most $C\rho m$ vertices of degree at least three.

For detail, strip degree-zero and degree-one vertices without changing cycle rank. In what remains start a walk on a uniform directed edge and at each step take a uniform continuation other than the immediate reversal. This law stays uniform on directed edges by counting predecessors. With $r=\lfloor g/3\rfloor$, the next $r$ steps given the initial edge are determined by the last vertex, since two distinct such paths from the head would yield a cycle of length at most $2r$. The ball has at most $9(2r+1)^3$ vertices even with the root, by considering the original starting point and the at most eight possible exits from a terminal. Thus by the entropy chain rule, with $u'$ remaining edges and degrees $d_v$,
$$
    r\,\frac{\sum_v d_v\log(d_v-1)}{2u'}\le \log(9(2r+1)^3).
$$
Skip the calculation if $u'=0$. This bounds the sum of the excesses $d_v-2$ by $C\rho u'$, and the number of nonempty components is at most $u'/g$. This proves the rank assertion. In the original connected component use $\sum_v(d_v-2)=2(\text{rank}-1)$ with at most one leaf to get the branch assertion.

Keep branch vertices and the root when present. For a pure cycle with no root keep one vertex. Compress all remaining chains, giving at most $C\rho m$ edges of lengths $l$ summing to $m$, by the degree bound (at most 48 after identification). Choose a spanning tree in this compressed multigraph by adding edges in nondecreasing length whenever they join different components. For every $x\ge1$ the number $N(x)$ of **off-tree** edges of length $\le x$ is exactly the cycle rank of the subgraph of those lengths, including the tree edges of those lengths when computing rank. Subdivision preserves rank, so
$$
            N(x)\le C\rho\,(x C\rho m),\qquad
            \sum_{\text{off tree}}\log^+(\beta/l)
                 =\int_1^\beta N(x)\frac{dx}{x}
                 \le C\beta\rho^2 m .                                 \tag{3}
$$
Bound off-tree factors by the second estimate of (2). Integrate the tree from its leaves towards the root, or towards one arbitrary remaining vertex in the unpinned component, using the first estimate of (2). This works with different fixed terminal values since no root integration is required. The component costs at most
$$
                         \exp[-c_1 m/\beta+C(\rho+\beta\rho^2)m].
$$
Charging a supremum on every short chain would introduce an extra logarithm in the girth condition.

## 4. Counting within the prescribed graph

There are at most $C|G|\exp(C\rho m)$ possible connected supports of $m$ edges with the stated degree condition. To see this first suppose all degrees are at least two. At each vertex permute the neighbors without fixed points, sending each incoming directed edge to an outgoing one. This partitions all $2m$ directed edges into closed walks with no immediate reversal, including at the join. There are at most $2m/g$ walks. They are connected by intersections at vertices since the support is connected.

Encode one initial vertex, then the walks in queue order along a spanning tree of these intersections. Start each child at a vertex of its parent, indicating the number of children starting at each visit in the concatenated lists of visits. There are $2m$ slots and at most $2m/g$ children in total, so the number of weak compositions, summed over child counts, is at most $\exp(C\rho m)$ by the binomial bound. Order children at the same visit by their order in the code. Split each walk into pieces of $r$ steps and one possible shorter final piece. The $O(m/g)$ pieces each cost at most $C g^4$ choices for length, endpoint in the current ball and a last-piece flag. The code decodes in the **given** graph because a nonreversing segment of length at most $r$ between specified endpoints is unique. If the root has degree one, first follow its unique stem up to the first branch. Encode this simple path by the same segments and start the remaining walks at that branch. Deleting the stem leaves minimum degree two. This costs at most $O(1+m/g)$ extra pieces. There are at most $2|G|$ possible initial vertices. This proves the count.

Choose $C_0$ so large that $\beta\rho$ is uniformly sufficiently small. Combining the last two sections, including the weight in (1), the sum over connected supports is bounded by $C|G|\sum_{m\ge g} e^{-c m/\beta}\le C'|G|\beta e^{-c g/\beta}$ with reduced $c>0$. Components factor before the supremum, since they share no integrated variables. Dropping mutual exclusions and exponentiating proves (1).

The entropy argument adapts [S. Ajesh Babu and Jaikumar Radhakrishnan's proof of the irregular Moore bound](https://arxiv.org/abs/1011.1058) to polynomial lattice balls. Compare [the harmonic calculation](tensor103.md) §3 and [the small-coupling component expansion](vertical103.md) §1. In the pinned #10132 construction notebook, §281 Theorem 585 uses a low-signal Gaussian second moment and a bounded-degree graph count. Here the signal can be large, the cost is uniform in the two spatial rows, and the graph must have long cycles after terminal identification. No bound is claimed on a full lattice with its elementary cycles.
