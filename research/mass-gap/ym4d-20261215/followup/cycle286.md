# CY286. A simple-cycle count and the cost of leaving short cycles in the graph

30 December 2026 UTC. Working consequence of [SG286 §§1–4](graph286.md) using the plant comparison in [FW284 §§2–3](winding284.md). [Finite checks](cycle286.py). Same family. No empirical input or independent review.

## 1. The whole list of counts

Use SG286's two geometries for the ordinary isotropic four-dimensional Wilson SU(2) transfer with probability Haar, both spatial half actions and temporal links integrated. Write $R=T/\|T\|$, $Z_t=\operatorname{Tr}R^t$, $M=bk$, $W=s^3/b^3$, $N=\log n\asymp W$. Keep the same sampling, cutting, normalization and splitting. Use the **same** simple bipartite graph $G$ obtained by independent Bernoulli rounding of the split rectangular matrix $A$ at probabilities $d A_{ij}$. Allow
$$
             d\ge1,\qquad k\log d=o(W).
$$
This includes polynomial $d$ of SG286 (1). For smaller $d$ use the construction up through rounding, without requiring a degree bound or an approximation of the individual levels after rounding. On a failure of the construction use the empty graph. An existing graph with larger parameter can be thinned by independent edge retention at the ratio of the new parameter to the old.

Put $h_0=2\lceil4B/b\rceil$. At every even $h$ from $h_0$ to $2k$ let $C_h$ count **unoriented simple** cycles of length $h$ with no distinguished start. For some $c>0$ the joint law satisfies
$$
 \boxed{\quad
 d_{\mathrm{TV}}\left(\mathcal L((C_h)_h),
       \bigotimes_h \operatorname{Poisson}\left(\frac{d^h}{h}Z_{bh}\right)
              \right)\le e^{-cW} .\quad}                                  \tag{1}
$$
With probability $1-e^{-\Omega(W)}$ each of these cycles is disjoint in vertices from **every other** simple cycle of length at most $2k$. No corresponding claim is made for two short cycles below $h_0$.

In particular if $d^k/k\to\infty$ then
$$
                 k C_k/d^k=(1+o_{\Pr}(1))Z_M .                           \tag{2}
$$
This applies even at any fixed $d>1$. If $d=k^{1/k}$, the count itself has Poisson law of mean $Z_M$ up to the error in (1). Thus on side $2M$ the condition $\liminf\Pr(C_k=0)>e^{-10/9}$ at this choice of $d$ would imply [OR263 (1)](orbit263.md). No such probability bound follows from (1). On the second geometry (2) gives a direct test of [GA30.5](activation30.md#limits-and-discrimination) using relative error. Additive accuracy in the probability of zero can be useless there.

## 2. Weighted closed walks before rounding

Condition on the construction through the split, on the good events of SG286 §§2–3 of probability $1-e^{-\Omega(W)}$. Let $F'$ be the symmetric dilation of $A$, with off-diagonal blocks $A,A^*$. It has norm one, row sums at most $2\sqrt2$, and maximum entry $e^{-\Omega(W)}$ in the sense of an upper bound. For every integer $j\ge1$,
$$
                  \max_{x,y}(F'^j)_{xy}\le e^{-c_1 W}.                    \tag{3}
$$
For $j\ge2$ use the squared row norm bound by the maximum entry times the row sum, then Cauchy and contraction between the two end rows.

For every even $j$ with $h_0/2\le j\le2k$,
$$
                    \operatorname{Tr}F'^j=2 Z_{bj}+O(e^{-c_2 W}).         \tag{4}
$$
Indeed SG286 (4) holds for each such trace of $Q^j$ by the same single-cut proof since $bj\ge4B$, $\log k=o(W)$, and the required return length in [EX283 §4](exterior283.md) is $2(B+H)+b$ with $H$ from PA283. The good event for the omitted set is common. The ordered singular values of $A$ differ by at most $e^{-\Omega(W)}$ from $l_i=\sigma_i(Q)$ by the isometric split, normalization and SG286 (5)–(6). At $l_i\ge\tau=e^{-4N/j}$ the $j$th powers have exponentially small relative error since $j\to\infty$ uniformly, $\log j=o(W)$. Their sum for $Q$ is at most $Z_B=e^{o(W)}$. Below $\tau$ their sum for $Q$ is at most
$$
       \tau^{j-2\lfloor j/4\rfloor} Z_B
$$
by domination of the shorter even trace, $2b\lfloor j/4\rfloor\ge B$. For $A$ the corresponding sum is at most $24n(1+o(1))\tau^j$. Both are exponentially small. Each singular value occurs twice in the even trace of the dilation, giving (4).

At length $h$ of (1), discard closed walks with a repeated vertex in the $h$ positions before closure. For a specified pair of positions separated by $a$, $0<a<h$, their total weight is
$$
               \sum_x(F'^a)_{xx}(F'^{h-a})_{xx}.
$$
Odd $a$ gives zero by bipartiteness. Bound the shorter factor by (3) and sum the other by (4). The entire loss, even after $h^2$ choices, is $e^{-\Omega(W)}$. The surviving walks each use $h$ distinct edges and give $2h$ oriented rooted walks per cycle. Conditional on the split, their contribution gives
$$
              \mathbb E[C_h\mid A]=d^h Z_{bh}/h+O(e^{-c_3W}).             \tag{5}
$$
Here $d^{2k}=e^{o(W)}$, so even the absolute error is small. In particular the sum of these expectations is $e^{o(W)}$.

## 3. Intersections, including earlier short cycles

Condition further on the presence of one possible simple cycle in (1). Any **distinct** simple cycle of length at most $2k$ meeting it uses $r\ge1$ fresh paths between planted vertices. An excursion returning to its sole point of contact counts as one such path with equal ends. A new edge between two planted vertices counts as one too. Cut at each visit to the plant, allowing zero planted steps between successive fresh paths. If all edges were planted the unoriented cycle would be the original.

List cyclically the ordered endpoints and length of each fresh path, allowing at most $(C k^3)^r$ choices including a direction for each intervening planted segment. The latter is then determined since it cannot make a full turn. For a valid tuple of paths all their unplanted edges are distinct, so their conditional probability is the product of the edge probabilities. Extend the **sum of those products** to all walks of the indicated lengths. This gives at most $d^a(F'^a)_{xy}$ per fresh path of length $a$ from $x$ to $y$. This extension makes no independence assertion for a walk using a repeated edge. Since the sum of the lengths is at most $2k$, the conditional expected number of meeting cycles is at most
$$
                   d^{2k}\sum_{r\ge1}(C k^3e^{-c_1 W})^r
                    \le e^{-c_4W}.                                    \tag{6}
$$
Multiplying by the sum in (5) proves the disjointness assertion.

For the joint law apply the independent replacement argument of FW284 §3 to the indicators of cycles in (1), taking other cycles meeting them as neighbors. Indeed each indicator is independent of the full collection off its neighborhood. When replacing one coordinate by an independent copy, subtract the test with that coordinate set to zero and temporarily delete all its neighbors. The replacement difference then vanishes in expectation. Restoring neighbors costs at most a constant times the sums of joint probabilities and products of probabilities on ordered neighboring pairs for tests bounded by one. For distinct cycles the products are at most the joint probabilities because the edge events only require presences. Thus (5)–(6) pay both sums. The sum of squared individual probabilities is also exponentially small since each requires at least one edge of probability $\le d\max A_{ij}$. Replace the independent indicators by independent Poisson variables with their own means at cost at most twice that sum by comparing zero, one and multiple points. Group by length and couple the means using (5). Averaging over the construction proves (1). Equation (2) follows by the Poisson variance and $Z_M\ge1$.

## 4. Exact extraction after testing the short cycles

For each requested $h$ delete simultaneously every edge lying on any cycle of length at most $h/2$ in the original graph. Call the resulting graph $G_h$. One may test each edge by the shortest path between its endpoints with that edge removed. Use the zero-one Hashimoto matrix $U_h$ on directed copies of the remaining edges, allowing $(x,y)$ to be followed by $(y,z)$ exactly for $z\ne x$.

Compare Carles Marín's 2026 [proof of trace_hashimoto_pow](https://karlesmarin.github.io/blueprints/lean/Formalizations/Combinatorics/SimpleGraph/Ihara/NbWalkCount.html). The proof identifies the operator with the relation matrix on directed edges and sums the diagonal walk counts. Here expanding the trace gives closed walks with no immediate reversal, including across the last and first steps. A repeated vertex would give a closed subwalk of positive length at most $h/2$ with no internal reversal. A shortest positive closed interval inside that subwalk has distinct vertices except at its ends, length at least three, hence is a cycle. This contradicts the deletion rule. Consequently $\operatorname{Tr}U_h^h$ is exactly $2h$ times the number of simple $h$-cycles remaining. No formal verification is assumed.

By (6) with (5), with probability $1-e^{-\Omega(W)}$ the deletion loses **none** of the requested cycles, simultaneously with each length using its own rule. Thus
$$
        \boxed{\quad C_h=\frac{\operatorname{Tr}U_h^h}{2h},\qquad
          \frac{\operatorname{Tr}U_k^k}{2 d^k}=(1+o_{\Pr}(1)) Z_M
           \quad\text{for the second estimate if }d^k/k\to\infty .\quad}  \tag{7}
$$
The extraction uses polynomially many graph operations in $n,k$. Integer matrix powers have entries with $O(k\log(2n))$ bits by walk counting on a simple graph with at most $24n$ vertices. This does not change the exponential width or price exact real sampling and score evaluation. The filtered matrix uses only the graph. The earlier level estimate SG286 (1) applies to the original graph at its stated degrees. No stability of its individual singular values under this deletion is needed.

## 5. The unfiltered nonbacktracking trace can fail on ordinary Wilson

Keep $d$ polynomial in $k,N$, for instance the degree range of SG286 (1) with a fixed polynomial upper bound. Write $U$ for the original Hashimoto matrix. On sequences with an appropriate fixed even divisor of $k$,
$$
 \log\frac{\operatorname{Tr}U^k}{2d^k}\ \ge\ c_5 V/B^3,\qquad
                        \log Z_M=o(V/B^3)                               \tag{8}
$$
with probability tending to one. The reason is repeated traversal of a single shorter cycle, with no reversal.

For this comparison use two short-period inputs,
$$
 \log Z_{bh_0}\sim\frac{\pi^2 V}{15(bh_0)^3},\qquad
                    \log Z_{t'}=o(V/B^3),\qquad B\ll t'\ll M.
$$
For $v<1/176$ they follow from [EX283 (1)](exterior283.md) alone with larger auxiliary exponents $4v<u'<v'<1/44$, taking $t'=2\lfloor\beta^{u'}\rfloor$. Indeed $bh_0\sim 8B$ and $B\sim\beta^{4v}$. For all SG286 exponents one may instead use [SQ160i §5, proof of (7)](pressure160i.md) with [AX158i (6)](extend158i.md), taking $t'=2\lfloor\beta^{1/4}\rfloor$. For $t=bh_0,t'$ the corner size there is $\lceil t(\log\beta)^3\rceil\ll s$ and $\beta\ge t^{2+\epsilon'}$ for some fixed $\epsilon'>0$. The bound for $\log Z_t$ itself is $6V I(t)+O(V\log\beta/\lceil t(\log\beta)^3\rceil^3)$ with $t^3 I(t)\to\pi^2/90$. This use concerns the heat in that proof, separately from its ratio $A$. Monotonicity now gives the second assertion of (8).

To see the obstruction already with a **fixed** divisor, take an even integer $r\ge4$ so large that $c_1 r>2\limsup N/W$ for (3). Require $r\mid k$. Such a sequence can be taken on either geometry, for example with $b=1$ and rounding $M$ to a multiple of $r$ (on the first geometry set $s=2M$). For the split weighted dilation write $m_j(x)=(F'^j)_{xx}$, $T_r=\operatorname{Tr}F'^r$. Then
$$
                     T_r\ge\operatorname{Tr}F'^{h_0}
                                  \ge\exp(c_6 V/B^3)
$$
by even powers of a contraction, (4) and the short lower input. For any even $2\le a\le r-2$ interpolate the diagonal spectral moments between $2$ and $r$ at both exponents to obtain
$$
 m_a(x)m_{r-a}(x)
       \le m_2(x)^{r/(r-2)}m_r(x)^{(r-4)/(r-2)} .
$$
At $r=4$ use just $m_2(x)^2$. By (3) and Hölder the relative mass of all walks with a repeated vertex is at most
$$
              r^2 e^{-c_1 W r/(r-2)}
                       (24n/T_r)^{2/(r-2)}=e^{-\Omega(W)} .
$$
Thus $\mu_r=\mathbb E[C_r\mid A]=(1+o(1))d^r T_r/(2r)$. This mean may be very large. Apply (6) conditional on any planted $r$-cycle, where its proof still holds with the same upper on length. Only intersecting distinct pairs can have nonzero covariance. Hence $\operatorname{Var}(C_r\mid A)\le\mu_r(1+e^{-\Omega(W)})$, giving relative concentration.

Each $r$-cycle traversed $k/r$ times contributes $2r$ to the unfiltered trace. Therefore
$$
          \frac{\operatorname{Tr}U^k}{2d^k}
              \ge\frac{r C_r}{d^k}
              =(1+o_{\Pr}(1))\frac{d^{r-k} T_r}{2}.
$$
Both geometries have $k\log d=O(k\log N)=o(V/B^3)$ since $N\asymp s^3/b^3$, $s\ge2M$ eventually and $B$ is a fixed power of $\beta$ up to rounding. This proves (8). It makes no claim of failure for every arithmetic choice of $k$.

**Decision.** At polynomial degree, compare the Wilson heat to (7) using the same graph that tests the entire spectral list in SG286. Keep the deletion even when immediate reversals are forbidden. The Poisson law identifies the missing mean. It supplies no physical upper on that mean. A second level near one adds to the trace regardless of its overlap with local readings. The Wilson upper, nontrivial interacting total match, simple vacuum, physical edge and general-group result remain open.
