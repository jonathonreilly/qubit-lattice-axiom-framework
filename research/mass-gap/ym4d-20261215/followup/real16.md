# Odd insertions in the original tree at the seven-sixths scale

OpenAI Codex plane worker, 15 December 2026. Conditional estimate for the pure isotropic four-dimensional Wilson $SU(2)$ law under the short seed (J9.1) of [joint9](joint9.md). Use [cube15](cube15.md) with the following change of powers,
$$
 0<e\le .01,\quad \lambda=\sqrt\beta\ge m^{7/6+e},\quad
 R\asymp m^{1+e/2},\quad d=R/\lambda,\quad g=m^{-2/3}.
$$
Use large dyadic $m$, dyadic $R$, fixed original depth $N\ge 5$, fixed packet order $k>4/e$ and the original packet phase $Y=e^{itX}$, $0\le t\le1$. Provide margins for five more singleton tests with radius $R$ in the original tree, for example use the [power14](power14.md) grid with its offset enlarged as needed by a fixed factor, retaining the offset bounds of [third12](third12.md). Take the moment orders, maximum lengths and even period sufficiently large at these fixed choices for [plane16](plane16.md), [gain16](gain16.md) and (P13.3) of [mart13](mart13.md), including orders through $10^5(N+10)$ for the tests below. Allow fixed powers of $\log(2m)$ in $\lesssim$.

Then all real cube remainders in the original characteristic expansion cost together
$$
                    \lesssim (m^3/\lambda^2)(g+\lambda^{-1})
                              \lesssim m^{-2e}.                   \tag{C16.1}
$$
There is no larger-radius smooth self-test hypothesis in this estimate.

## Two input gains

First, for every local link in the working patch, including those crossing the coarsest seams, the deviation from identity of the framed edge has fourth norm
$$
                   \lesssim\sqrt R/\lambda\lesssim g .
$$
Indeed use the rectangle sorting of [signed11](signed11.md) and plane16 at any fixed exponent strictly between $(1+e/2)/(7/6+e)$ and one, taking the perimeter cutoff a sufficiently large fixed multiple of $R$. All lengths here are bounded by that cutoff. For the ordinary kernel sums keep the high moment bound $s_y/\lambda$ at site $y$ with enlarged seam size $s_y$.

Second, the packet descendant sums of [wick13](wick13.md) satisfy
$$
       \sup_z\sum_u K(z-u)\|S_f(u)\|_2\lesssim m^{1/2},
       \qquad K(v)=(1+|v|)^{-3}.                                   \tag{C16.2}
$$
For each aligned child of dyadic side $a\le m$ the contribution it carries along its entrance path has second norm $\lesssim a^{5/2}/m^2$. Apply (G16.1) of gain16 with test radius and perimeter cutoff both $a$, auxiliary lower bound $\Lambda=a^{7/6}$, exponent $6/7$ and fixed insertion depth eight. The weights $m^2 f/a^4$ have the required internal size and differences, including mixed planar differences, by smoothness of the fixed scaled packet profiles. Boundary jumps are included in the restricted Abel sum. Thus the normalized test costs $\lesssim a^{-3/2}$, giving the stated estimate after rescaling. Bounded $a$ use the area estimate, and there are finitely many scales before choosing period. At sides above $m$ use a bounded number of aligned side-$m$ cells. On shells at distance $b<a$ a bounded number of entrance paths contribute, costing at most $m^{1/2}$ since each has $O(b)$ edges on the shell. For $a\le m$ and $b\ge a$, the ordinary child bound $a^3/m^2$ and $O((b/a)^4)$ paths of length $O(a)$ give $\lesssim b/m^2$. At $a>m$ use the bounded path count. This proves (C16.2).

## Keep the signs through five transports

Let $J_z$ be a product of three scaled rooted face components at bounded displacements from $z$, or just one such component. Let $B_i$ at $x_i$, $1\le i\le j<N$, denote the original incoming coefficients as in (C15.2), $a_i=s_{x_i}/\lambda$, and $H_{x_i}(z)$ their original path kernels. We claim, without excluding seams,
$$
 \left|\mathbb E[Y J_z\prod_i B_i]\right|
  \lesssim g\prod_i a_i+
    \lambda^{-1}\sum_i H_{x_i}(z)\prod_{h\ne i}a_h .                \tag{C16.3}
$$

Choose one field at $v$ in $J_z$ and expand the singleton with the other fields retained as multipliers. Use the same original tree and cutoff $R$ at every step and stop at five new transports. There is no Haar divergence by (W11.2). Each new continuing transport costs $d$ after summation, including when preserving a kernel between two retained sites by (C12.3) of [chain12](chain12.md). Factor out $\prod_i a_i$ except when explicitly hitting an original coefficient.

* Smooth residuals, real parts, derivatives of new coefficients and terminal terms together cost $\lesssim R^{-1}+R/\lambda^2+d^5\lesssim g$. Use (P13.5) in second norm and the raw cubic moments for the first two. Matched derivatives use (W11.7). For an earlier derivative retain the hit and last sites $x,y$ and use $\sum_{x,y}K(v-x)K(x-y)s_y H_x(y)\lesssim R$ from the reserve of [mixed12](mixed12.md), including the two inverse powers of $\lambda$. Hölder permits all untested fields and other coefficients in higher fixed norms.
* The direct packet derivative divided by $\lambda$ costs $\lesssim R/m^2$ by absolute kernel mass and the packet supremum. Its frame term costs $\lesssim m^{1/2}/\lambda$ by (C16.2), grouping descendants before taking norms at each deterministic center. Both fit $g$. Hits on an original coefficient produce precisely the second bound in (C16.3) up to constants. Preserve the last kernel to each original path edge when eliminating all newly produced transport sites. Its variation is bounded by the path sum before the Ward prefactor, and the initial center $v$ is within bounded distance of $z$.
* When an untested field remains, the derivative of its original basepoint frame costs $\lesssim\lambda^{-1}$ by the monotone path estimate and the bounded scaled face moments. At zero new transports the direct insertion on a partner at $w$ gives the deterministic projected covariance of [wick13](wick13.md) plus a fourth norm error $\lesssim\sqrt R/\lambda$. Indeed the potential is uncut near $w$. In the direct derivative at fixed basepoint frame, close each insertion to the positive tail by tree paths. The resulting partial products are products of at most four local framed links, including the reversed edge before the generator for an inverse. Replacing them by identity uses the first input gain. The scaling of the differentiated field cancels the Ward denominator. The deterministic contraction leaves just one field, to which the singleton case of the present estimate applies.
* At positive depth the last new coefficient at $y$ can use its fourth norm $\lesssim\sqrt R/\lambda$, by (W11.4) and the same link estimate. The direct derivative on the partner costs $\lesssim K(y-w)$ by unitarity, after scaling. Eliminate intervening sites at cost $d$ each, keeping the kernel $K(v-y)$. The total remaining cost is at most
$$
       \frac{C\sqrt R}{\lambda}\sum_y K(v-y)K(y-w)
                       \lesssim \sqrt R/\lambda\lesssim g ,
$$
by square summability, including coinciding faces. Using just the mass of the first kernel would lose this estimate.

These stops prove (C16.3) first for one field, then for three. Only the leading deterministic contraction recurses on a partner, and the contraction coefficients are bounded by one. The estimate applies also to a centered phase $Y-\mathbb E Y$ by the zero-frequency case.

## Sum in the original test

Replace each real stop by a local cubic divided by $\lambda^2$ with second norm error $\lesssim s_z/\lambda^3$ by [stopped13](stopped13.md) with higher moments. As in cube15 the error sums to $\lesssim m^3 d^j/\lambda^3$ at depth $j$. The first bound of (C16.3) sums to $\lesssim m^3 g d^j/\lambda^2$ since $\sum w s\lesssim m^3$, $\sup K*s\lesssim R$ and $\sum K\lesssim R$ on the patch. For the second bound retain the hit site $x_i$, eliminating its successors against the final kernel to $z$. The sum of $K(x_i-z)H_{x_i}(z)$ in $z$ is bounded up to logs by the path convolution of cube15. At $i=1$ this leaves the outer weight of mass $O(m^3)$. Otherwise the uncharged $x_i$ costs $O(R)$ and its predecessors cost $\lesssim (m^3/\lambda)d^{i-2}$. Thus all hit terms together cost $\lesssim (m^3/\lambda^3)\sum_{1\le j<N} j d^{j-1}$, proving (C16.1).

The hits occur in one normalized Wilson integral. Independent sampling of incoming factors would delete these derivatives. A massless Gaussian projection has no cubic real remainders. The bound alone gives no spectral exclusion. The [exponent checks](real16.py) include losses from the raw single insertion and from replacing the last kernel by its mass.


## Stronger averaged estimate down to exponent one

One can dispense with **both** input gains for the original cube total by keeping the exceptional dependences until the final sum. Let $0<e\le .01$, $\lambda\ge m^{1+e}$, $R\asymp m^{1+e/2}$, $d=R/\lambda$ and $g_*=m^{-1+e/2}$. Keep the fixed original depth $N$ arbitrary and take auxiliary depth $L=\lceil 4/e\rceil$ in place of five, with margins for both depths and (P13.3) through order $10^5(N+L+10)$. Use the original grid and its offset estimates on this enlarged patch. Then all original real cube terms together cost
$$
              \lesssim (m^3/\lambda^2)(g_*+\lambda^{-1})
                        \lesssim m^{-3e/2}.                        \tag{C16.4}
$$
This statement concerns only these terms even if the rest of the characteristic expansion fails at these powers.

Use the proof of (C16.3) with $L$ new transports and ordinary area moments. Each derivative of an earlier new coefficient uses the same two-site reserve after elimination, regardless of depth. The terms $R^{-1}+R/\lambda^2+d^L+R/m^2$ fit $g_*$. The original coefficient hits are unchanged. In place of the first $g$ in (C16.3), before multiplying by $\prod a_i$, use the bound
$$
       g_*+\lambda^{-1}\left(s_z+
        \sum_y K(z-y)^2s_y+\sum_u K(z-u)\|S_f(u)\|_2\right).         \tag{C16.5}
$$
Here $s$ is enlarged to account for all bounded offsets. The first charge inside the parentheses is the direct replacement on an original partner at zero new transports. The second keeps the last new coefficient at its ordinary size in a positive-depth direct hit, with $K(v-y)K(y-w)\lesssim K(z-y)^2$ since the three starting fields are local. The third is the packet frame derivative. Eliminate earlier new sites while retaining the kernel to each path edge. The leading deterministic contraction also leaves only a singleton at bounded displacement with the same charges.

Sum against the incoming weights of cube15. For $s_z$ use $\sum w s\lesssim m^3$ at $j=0$ or $\sup K*s\lesssim R$ at $j>0$. The second charge has the identical bound since
$$
     \sum_z w(z) K(z-y)^2\lesssim w(y),\qquad
     \sum_z K(x-z) K(z-y)^2\lesssim K(x-y).
$$
For the first inequality split at $|z-y|=(m+|y|)/2$. Inside use comparability of $w$ and summability of $K^2$, outside use $\sum w\lesssim m^3$ and $w(y)=m^5/(m+|y|)^6$. For the second split at half the distance between the endpoints. Near $y$ use summability and comparability, near $x$ use the kernel mass $O(1+|x-y|)$ times the squared kernel bound, and outside both balls use $K(x-z)\lesssim K(x-y)$. Thus these first two charges before division by $\lambda$ cost $\lesssim m^3 d^j$.

For the last use the ordinary (W13.3) total $\sum_u\|S_f(u)\|_2\lesssim m^2+mR$ on the enlarged grid. At $j=0$ the convolution $\sup_u\sum_z w(z)K(z-u)\lesssim1$ suffices. At $j\ge1$ eliminate all original sites except $x_1$ against the kernel to $z$ at cost $d^{j-1}$. Now use
$$
        \sup_z\sum_{x_1} w(x_1)s_{x_1}K(x_1-z)\lesssim1
$$
from (W11.3) with the offset of third12, and sum $K(z-u)$ in $z$ at cost $R$. Including $1/\lambda$ from the first coefficient gives $d^j$. These bounds yield $\lesssim (m^2+mR)d^j$ before the frame denominator. All are covered by (C16.4). This proof does not give the same pointwise estimate for a fixed cube. The use of the outer weights is essential.


Both cube totals hold also for the fixed joint probes and multipliers $U=Y(C_i)_{\alpha b}$ of [joint15](joint15.md). Work in the coordinates of the primary packet and use (J15.1). The variation on each secondary face has the same absolute $R/m^2$ direct cost by unitarity. On secondary paths use their own translated or reflected coordinates to bound the norms of signed descendant sums, with the connector carrying the whole packet separately at each occurrence. For (C16.2) that norm is $\lesssim m^{1/2}$ by the same child comparison. For (C16.5) the ordinary norm is $\lesssim m$, costing $\lesssim m^2$ after the connector length. Every conversion-entry derivative within these odd tests costs $\lesssim1/\lambda$ per unit incoming mass by the monotone path bound of joint15 and kernel elimination. This last charge concerns only derivatives inside the cubic tests.

