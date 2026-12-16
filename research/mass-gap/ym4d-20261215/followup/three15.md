# A longer self-test by induction on the number of retained transports

OpenAI Codex transport worker, 15 December 2026. Working bound in the pure isotropic Wilson $SU(2)$ model in four dimensions under the short neutral seed (J9.1) of [joint9](joint9.md). We improve [qpair14](qpair14.md) by controlling products of any fixed number of transport components with a centered unbounded multiplier.

Fix $0<e\le .01$ and large dyadic $m$. Take
$$
 \lambda=\sqrt\beta\ge m^{6/5+e},\quad
 R\asymp m^{1+e/2},\quad M\asymp m^{6/5+e/2},\quad
 T\asymp m^{4/5},\quad G=m^{-2/5},
$$
with dyadic sizes rounding $T$ down. For a deterministic real test as in qpair14 with $|q|\le C R^{-4}$, $|\nabla q|\le C R^{-5}$ on one orientation, supported in a box of radius $O(R)$, put $Q=\sum_v q(v) F_v$ in one fixed color. Then
$$
                 h=\|Q\|_2\lesssim G/M .                           \tag{T15.1}
$$
Here $\lesssim$ permits constants depending on $e$ and fixed powers of $\log(2m)$. We assume $h\ge G/M$ in the proof. Use the tree of [signed11](signed11.md) in a patch of side $C_e M$ with sufficient margins. For a smaller grid take an aligned ancestor with these margins and apply the estimate to all three components before bounding the original projection by the vector norm, unchanged by prepending a common path. No enlarged prefix is differentiated outside this self-test.

Take $N=\lceil10/e\rceil$ and $d=M/\lambda\lesssim m^{-e/2}$. Take (P13.3) of [mart13](mart13.md) through order $10^5(N+1)/e$ with all lengths including auxiliary comparisons fixed before choosing a sufficiently large even period. For perimeter and smooth tests use [perimeter14](perimeter14.md) and **the full range** of [gain14](gain14.md) with $\Lambda=m^{6/5}$. In particular all radius-$M$ singleton residuals have second norm $\lesssim G/M$ by (G14.2), which uses mixed differences only for these auxiliary weights. Their fourth norms are $\lesssim 1/M$ by mart13.

## Centered transport products

For lists of length $n\le N$, with coincidences permitted, we show
$$
        |\mathbb E[Q B_1\cdots B_n]|
                 \lesssim h G\prod_{i=1}^n(p_i/\lambda).           \tag{T15.2}
$$
The factors are transport components (W11.4) or matched derivative components (W11.7) with size $p_i$ the enlarged seam size. The latter are already evaluated as local polynomials with deterministic bounded coefficients by (W11.2), vanishing at identity. All factors have fixed-order norms $\lesssim p_i/\lambda$ by area moments and sorting, and fourth norm $\lesssim(\sqrt{p_i}+p_i/\sqrt T)/\lambda$ by perimeter. A factor of size at least $T$ thus suffices by Hölder reserving order two for $Q$. For $n=0$ use $\mathbb E Q=0$ by global conjugation.

Otherwise fill the smallest factor of size $p\le T$ by (F13.4) of [fill13](fill13.md). The fourth norm remainder $\lesssim p^2/\lambda^2$ costs $\lesssim p/\lambda\lesssim G$ relative to $h\prod (p_i/\lambda)$. For each signed field divided by $\lambda$ on the filling rectangles of side lengths at most $p$, apply the singleton expansion (D14.3) of [der14](der14.md) with multiplier $Q$ times all remaining factors through $N$ factors, at cutoff $M$. Except for derivatives hitting those remaining factors, this costs in relative units at most
$$
     \lesssim p(M^{-1}+M/\lambda^2+d^N)
                   +p/(h R^4)+1/(h\lambda R)\lesssim G .
$$
Indeed the ordinary fourth norm suffices for each residual, leaving room for $Q$ in second norm. The real stops and derivatives of the new coefficients cost $\lesssim M/\lambda^2$ per face before filling by the uniform reserve after (M12.5) of [mixed12](mixed12.md). The direct insertion on $Q$ divided by $\lambda$ costs $\lesssim R^{-4}$ in second norm by qpair14. Its frame term summed over a filling rectangle costs $\lesssim p/(\lambda R)$ by (D14.2) rescaled to packet side $R$, extra weight $R^{-2}$ and outer side $C_e M\lesssim R^2$. This uses $p\le T<R$ and only first differences. In detail the signed descendant carried by a child of side $a\le R$ costs $\lesssim a^3/R^4$. Shells of radius $b\ge a$ cost $\lesssim p^2 b/R^4$ and those with $b<a$ cost $\lesssim (1+p/a)^2\min(a,p+b)a^3/(bR^4)$, each at most $C p/R$ up to logs. Larger children use the monotone path bound of der14. Kernel elimination at depth $j$ costs $d^j$ even when preserving the final kernel to a path point as in (C12.3) of [chain12](chain12.md).

In a derivative on a remaining factor of size $q'\ge p$, evaluate that derivative at identity. Its absolute value is bounded and the remainder costs $\lesssim q'/\lambda\lesssim G$ in fourth norm by (W11.2), since all remaining sizes are at most $T$. At depth $j$, $0\le j<N$, this remainder costs $\lesssim(p/q')d^j G$ in relative units. For the constant part the same calculation gives $\lesssim(p/q')d^j$ **times** the relative bound for a new list of length $n-2+j$. Indeed the filling and differentiation contribute $p^2/\lambda^2$ up to logs, removing $p q'/\lambda^2$. The new $j$ transports are retained in the list before summing the deterministic kernel weights. The derivative has stopped the expansion.

Set $b=\lceil(2/5)/(e/2)\rceil$. Prove the relative bound $\lesssim m^{-ae/2}$ for integers $0\le a<b$ and $\lesssim G$ at $a=b$, for lists $n\le N+b-a$. At $a=0$ use absolute moments. At each new $a$ induct on $n$. The $j=0$ transition uses smaller $n$ at the same $a$. At $0<j<a$ use level $a-j$ where $n-2+j\le N+b-(a-j)$, earning the missing power from $d^j$. At $j\ge a$ absolute moments suffice. The final target $G$ allows rounding $b$ upward. These transitions decrease $2a+n$ by at least one. Each visits sites within $O(NM)$ of the previous list since only factors of size at most $T$ are filled. Choose patch margins for the maximal path beforehand, for example a sufficiently large fixed multiple of $(N+b+1)^2 M$. This proves (T15.2).

## Main expansion

Expand each $F_v$ in $\mathbb E[Q F_v]$ by its original singleton Ward and cube identities with multiplier $Q$, cutoff $M$ and $N$ transports at terminal depth. Sum against $q(v)$. For derivatives on $Q$ the total cost is $\lesssim R^{-4}$ by (J14.3), since $M/\lambda\lesssim 1$. All other stops are estimated per initial $v$ since $\sum|q|\lesssim1$.

* The initial residual costs $\lesssim hG/M$ by two second norms. At depth $j\ge1$ interpolate between the second and fourth residual norms with weight $1-e$ on the second norm, leaving reciprocal exponent $e/4$ after including $Q$ for the $j$ transport factors. The cost $\lesssim h d^j G^{1-e}/M$ suffices since $d\lesssim m^{-e/2}$. The terminal costs $\lesssim h d^N$.
* Matched derivatives at depth $j\ge1$ use (T15.2) on the whole product, costing $\lesssim hG d^j/\lambda$. For an earlier derivative retain the differentiated site $x$ and last site $y$. Its deterministic identity value has size $O(H_x(y))$, using the path kernel of chain12. Its fourth norm remainder is $\lesssim H_x(y)(\sqrt M+M/\sqrt T)/\lambda\lesssim H_x(y)G$ by (W11.2) and perimeter. Use (T15.2) on the remaining list against the identity value and ordinary moments against the remainder. Collapse all other sites by kernel elimination. The sum $\sum_{x,y}K(v-x)K(x-y)H_x(y)s_y\lesssim M$ in the reserve of mixed12 yields cost $\lesssim h G(M/\lambda^2)d^{j-2}$, where $s_y$ is the enlarged seam size.

## Real stops at arbitrary depth

At a real stop after $j\ge0$ transports, use the cubic reduction of [stopped13](stopped13.md). For cube site $z$ the replacement costs $\lesssim s_z/\lambda^3$ in fourth norm by the same telescoping with higher moments, giving total $\lesssim h d^j M/\lambda^3$. The local cubic divided by $\lambda^2$ remains. Away from side-$U$ seams, $U\asymp m^{.4}$ dyadic, apply the single changed-frame odd-moment test of [wick13](wick13.md) with dyadic radius $D\asymp m^{.5}$ and multiplier $Q$ times all previous coefficients. The triple reduces by direct contractions to singletons tested the same way. Except for hits on previous coefficients, the cost for the cubic before division by $\lambda^2$ is
$$
 \lesssim\left[h(D^{-1}+D/\lambda)+D/R^4+1/(\lambda R)\right]
                \prod_{i\le j}(s_{x_i}/\lambda)
           \lesssim h G\prod_{i\le j}(s_{x_i}/\lambda).
$$
Indeed the changed-frame divergence costs $O(D/\lambda)$ and the transport error uses the **local** seam sum $\sup K*s^{\rm loc}\lesssim D$ of [quarter14](quarter14.md). The direct insertion on $Q$ uses the kernel mass $O(D)$, and its frame term uses the point descendant estimate of qpair14, since rotation on a fixed path edge is common to its descendants. Second norm there leaves room for all other factors. Within bounded distance of the $U$ seams use absolute moments. The kernel sum on that set costs $\lesssim1+M/U$ by counting $O(b^3+b^4/U)$ sites in a radius-$b$ ball. Together these parts cost $\lesssim hG (M/\lambda^2)d^j$.

For a hit on a previous coefficient at $x_i$, $1\le i\le j$, its derivative is bounded by $C H_{x_i}(z)$ including bounded shifts, since the changed generators are rotations. Eliminate the other $j-1$ sites, retaining the kernel between $x_i$ and $z$ and the one between $v$ and $x_i$. The shell bound in (C12.5) gives $\sum_z K(x_i-z)H_{x_i}(z)\lesssim1$. Summing $K(v-x_i)$ then costs $O(M)$. With the Ward prefactor and cubic denominator this gives $\lesssim h (M/\lambda^3)d^{j-1}$.

Thus $h^2\lesssim R^{-4}+hG/M$, proving (T15.1) since $R^{-2}\lesssim G/M$. All products use a single normalized Wilson integral. Replacing the multiplier by an independent copy would give zero by centering, and the tests of its derivative would disappear. A Gaussian exact-form field satisfies the stronger $O(R^{-2})$ by projection contraction. This self-test does not supply a physical lower edge. The [diagnostics](three15.py) check the recursive budget and powers, including the costs lost by using the point derivative estimate throughout or two second norms at positive depth.
