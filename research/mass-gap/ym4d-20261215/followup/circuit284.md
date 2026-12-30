# CI284. A rare collapsing level invisible to graphs of short circuits

30 December 2026 UTC. Working obstruction on the comparison class of [FW284 §4](winding284.md). [Finite controls](circuit284.py). Same family, no independent verification or empirical input.

## 1. The distinction

Take either geometry and $m,M,B,b,k,W$ of FW284. There exist two sequences of strictly positive symmetric stochastic matrices $R_+,R_-$ of equal order, positive semidefinite with simple top one, and $\log Z_{2b}=o(W)$, where $Z_j=\operatorname{Tr}R^j$. Use counting measure. Draw independent vertex labels from the normalized $B$-diagonal. On any finite directed multigraph read the entries
$$
 R^{l_e}(X_{u_e},X_{v_e}),\qquad
 1\le l_e\le h/2,\qquad \max_C\sum_{e\in C} l_e\le h,\quad
 h=\lfloor\lfloor M/4\rfloor/100\rfloor .                              \tag{1}
$$
Take all simple cycles of the underlying **undirected multigraph**, including loops and parallel pairs, with empty maximum zero. The entire joint law is identical for both signs for all sufficiently large $m$. The short diagonal is constant and identical. This covers arbitrary forests, and for length $b$ every graph of circumference at most $h/b$, without an edge count limit. The auxiliary labels themselves are hidden. Yet
$$
 Z_M^+=1+o(1),\qquad Z_M^-=2+o(1),\qquad
 p_3^+\to1-\log2,\qquad p_3^-\to3-4\log2.                              \tag{2}
$$
Here $p_3$ is the first-closure probability of FW284 (11) for these matrices alone with any $n\ge e^{\epsilon W}$ for fixed $\epsilon>0$. The limits straddle $3/10$.

## 2. Walks and the common refresh

Compare Noga Alon and Yuval Roichman, [Random Cayley Graphs and Expanders, §3.1, Theorem 2 and Proposition 3](https://web.math.princeton.edu/~nalon/PDFS/exp1.pdf#page=7), on simultaneous character bounds for random generators and counting abelian words. We give all estimates here, needing also equality of local displacement constraints across different orders.

Set $d=\lfloor M/4\rfloor$, $N=16d$, $a=2^d$, $c=2^{\lfloor d/2\rfloor}$, $Q=a+c$. On each cyclic group of order $q=Q,a,c$ choose generators $g_1,\ldots,g_N$ with
$$
 \max_{\chi\ne1} N^{-1}\sum_j\Re\chi(g_j)\le1/2,\qquad
 \sum_j w_jg_j\ne0\quad(0<\|w\|_1\le h,\ w\in\mathbb Z^N).              \tag{3}
$$
For independent uniform choices each real part for a fixed nontrivial character has mean zero in $[-1,1]$, so its exponential moment at $t$ is at most $\cosh t\le e^{t^2/2}$ by convexity and the series. Use $t=1/2$ and a union bound for failure at most $q e^{-N/8}$. For each forbidden relation, fix all generators except one with nonzero coefficient. At most $h$ solutions remain by the cyclic congruence. Counting absolute values then signs, the union costs at most
$$
 \frac hq\,2^h {N+h\choose h}\le \frac hq (2e(N+h)/h)^h=o(1).
$$
The last power has log below $0.1d$ eventually, while $\log q\ge\lfloor d/2\rfloor\log2$.

With translations $T_g$ take
$$
 P_q=\tfrac12 I+(4N)^{-1}\sum_j(T_{g_j}+T_{-g_j}),\qquad
 P_+=P_Q,\quad P_-=P_a\oplus P_c .
$$
Characters diagonalize each block with all nonconstant eigenvalues in $[0,3/4]$. Put $\alpha=1-M^{-2}$ and let $\Pi_Q$ be the **global** uniform projection, with all entries $1/Q$. Both walks are doubly stochastic, so
$$
 R=\alpha P+(1-\alpha)\Pi_Q,\qquad
 R^l=\alpha^l P^l+(1-\alpha^l)\Pi_Q .                                 \tag{4}
$$
The baseline between different components is exactly the baseline within either one. Besides the constant, the minus case has the single contrast of the components at eigenvalue $\alpha$, of physical energy $-m\log\alpha\to0$. Its centered indicator can use the smaller component of stationary mass $c/Q$. All other contributions to $M$-heat on either sign total at most $Q(3/4)^M=o(1)$. Also $\log Z_{2b}\le\log Q=o(W)$.

## 3. Exact matching including shared vertices

In each block a walk of length $l\le h/2$ has an integer displacement $w$ obtained by adding steps $0,\pm e_j$ before taking the group image. Different such displacements cannot coincide in that block by (3). Their probabilities depend only on $N,l,w$. The diagonal at $B=o(h)$ agrees everywhere by (4), so proposal labels are independent uniform.

Specify one displacement on each of any subset of observed edges. This requires the endpoints on each specified edge to belong to the same block with that difference. In each connected component of the specified graph, ignoring directions, choose a root and propagate along a spanning tree. Each additional edge is consistent exactly if the signed displacement sum around its fundamental cycle is zero as an integer vector. Indeed its norm is at most $h$ by (1), inherited by every subgraph, so (3) applies. In the consistent case there are $Q$ choices of root and all other labels are forced, even on the split side since the root fixes the block. Thus the probability agrees for every partial specification. By inclusion and exclusion it still agrees if remaining edges must have **no** reachable displacement. These include all cross-block pairs. Formula (4) gives (1), with the same baseline even on those pairs.

This includes the uniforms, clocks and all absences at specified times. It covers adaptive choices based only on previous readings and independent randomness, with a finite number of queries and every possible transcript satisfying (1). Fix the randomness and partition by transcripts, each specifying readings on a fixed graph. If testing label equalities, include each such test as a chord of length zero imposing displacement zero, with inequalities handled by subtraction. Check (1) on the augmented graph. A chord can close an arbitrarily long tree path. Expectations of finite sums of separate admissible tests agree even if their union violates (1). A joint observation of all those tests need not agree.

## 4. First closure and Wilson products

For the matrices alone the score in FW284 is $Q R^b\le Q=e^{o(W)}$ and its row sum against uniform probability is one. Thus FW284 §§2–3 apply without clipping, $A=Q,H=1$, $\log k=o(W)$ and $AH/n\le e^{-\epsilon W}Q$. In the winner representation adding spectral weights of total mass $v$ to a list of mass $Z$ changes any winding probability by at most $v/Z$. Couple the old uniforms and geometric draw. The probability an extra weight wins is at most $v E S\le v/Z$ by the old survival bound $e^{-Zz}$. For one and two unit weights the even probabilities are respectively
$$
       \int_0^1\frac{z}{1+z}\,dz,\qquad
       2\int_0^1(1-z)\frac{z}{1+z}\,dz .
$$
The second formula also gives the limit with second weight $\alpha^M\to1$ by bounded convergence in the winner representation, since the limiting tie has probability zero. This proves (2).

Tensor either sign with Wilson as in FW284 §4. Equality in (1) persists conditional on the Wilson rows, since the factors multiply with identical short normalizations. The plus case preserves the original $p_3$ up to $o(1)$ by the preceding coupling with $v/Z=Z_M^+-1$. In the minus case the two weights $1,\alpha^M$ alone bound $S$ above by the minimum of their clocks. Since the conditional even probability is at most $S/(1+S)$, this gives $\limsup p_3^{\rm product,-}\le3-4\log2$.

On the second geometry take $t=\lceil L\rceil$ copies of either auxiliary transfer in tensor product. Equality of (1) persists by independence. Now $t\log Q=O(LM)=o(W)$ and $tQ(3/4)^M=o(1)$ since $\log L=o(M)$. Thus the plus log heat tends to zero while the minus log heat is $(\log2+o(1))L$, failing FW284 (9) for every fixed $\delta<1$ even after adjoining Wilson.

**Decision.** All joint score laws in (1) together cannot decide either test on these comparison classes. Retain the dependence on the full no-earlier-cycle event or use additional Wilson structure. No obstruction to observing the entire graph or to a proof for pure Wilson is asserted.
