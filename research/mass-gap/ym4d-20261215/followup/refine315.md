# RT315. Keep all three rooted products in the triangle

31 December 2026 UTC. Same-family working proof with [exact controls](refine315.py), using [TT315 §§1–4](tensor315.md) and its ordinary Wilson geometry, sampling law and physical inputs. All opposite row pairs are reused exactly as there. No empirical input or independent verification.

For distinct $i,j,k$ put $A_i=W_{ij}W_{ik}$ and similarly at the other two roots. Use the same raw half-period table, with
$$
    B=\min(1,A_i,A_j,A_k),\qquad
    S=\min\{(A_i+A_j+A_k)/3,\ 3B\},\qquad u=ES .
$$
For the original triangle mean $t$ and assignment success $p$ in TT315,
$$
  t\le u\le\operatorname{Tr} K^6,\qquad
  \boxed{\quad u^2/p^3\le Z_{4b}/Z_{2b}^2 .\quad}                    \tag{1}
$$
Indeed $F_{ij}F_{jk}F_{ki}\le B\le S$ pointwise, and each $A_i$ has mean $\operatorname{Tr} K^6$. Use TT315 (1)'s Cauchy argument with $K=T^{b/2}/\sqrt{\operatorname{Tr}T^b}$. Thus $u^2\ge(79/100)p^3$ suffices on the same $s=4b$ boxes with even $b$ and $b/m$ tending to a fixed positive constant. The Wilson inequality and interacting identification are open.

The sampling costs of TT315 (2)–(3) still apply, with absolute constants changed. For two triples sharing one index,
$$
 E\,S_{123}S_{145}\le 9E W_{32}W_{21}W_{14}W_{45}
    =9\operatorname{Tr}K^{10}\le9p^{5/2}.
$$
Under the five independent row-pair densities $K(x_i,z_i)^2$, the denominators cancel both diagonal copies at interior vertices of this path and one at each endpoint. The remaining ten entries form one alternating cycle. For two shared indices,
$$
 E\,S_{123}S_{124}\le9E W_{13}W_{23}W_{14}W_{24}=9p^2 .
$$
Here every diagonal cancels and there are two separate four-cycles, one using $x_1,x_2,z_3,z_4$ and one using $x_3,x_4,z_1,z_2$. For identical triples $E S^2\le3u\le3p^{3/2}$. Thus no independence between incident assignments is needed. A log error at most $\xi$ per raw entry gives log error at most $8\xi$ in $S$ since positive sums and minima preserve multiplicative envelopes. The normalized score then costs $28\xi$ with exact draws.

If $1/h\le W_{ij}\le h$ on all three edges, $h\ge1$ and $h^2\le3$, the maximum rooted product is at most three and at most three times the minimum, since each pair of products shares one factor. Thus $S$ equals the arithmetic mean on that triangle. For the TT315 control with raw diagonal $11$ and off diagonal $9$, one may use $h=121/81$. Here $u=\operatorname{Tr} K^6$ exactly, $u^2/p^3>999/1000$ while $t^2/p^3<3/4$. This is a transfer control only. Any fixed larger cap in place of three preserves the argument, with its square in the two overlap bounds. Letting the cap diverge loses this uniform cost estimate. Compare TT315 §3 for the lower-cost obstruction, which still applies by the squeeze in (1).

## Direct fourth moment lower bound with ordinary row pairs

The same table can pass even when the exact sixth moment misses the threshold. On $r\ge2$ independent ordinary pairs, for each simple path $P$ on a subset of their labels put $w(P)=\prod_{ij\in P}W_{ij}$ over its edges. Include singletons with product one. Let $A$ be the arithmetic mean of products on paths visiting all $r$ labels once, $B_*=\min_P w(P)$ on **all** these subsets and $S_r=\min(A,M B_*)$ for fixed $M\ge1$. Then
$$
           E S_r\le \operatorname{Tr}K^{2r},\qquad
   \frac{E S_4}{p^2}\le \frac{Z_{4b}}{Z_{2b}^2}.                         \tag{2}
$$
Each spanning path has the first trace as its expectation by the cancellation used above. In particular $E S_r\le p^{r/2}$. At fixed $r,M$, the sample bound (3) of TT315 extends to the empirical mean normalized by $p^{r/2}$. For $1\le j<r$ common indices in two tuples, use a path through the entire first tuple ending at a shared vertex. From that vertex append a path through the $r-j$ new vertices of the second tuple. Each tuple score is bounded by $M$ times its selected path product. Thus the joint expectation is at most $M^2\operatorname{Tr}K^{2(2r-j)}\le M^2 p^{r-j/2}$. For $j=r$ use $S_r^2\le M S_r$. Counting overlaps proves the variance bound with $r$ terms. TT315's pilot still works, with $O_{r,M}(n^r)$ arithmetic at fixed sample size $n$. This is a lower bound from one midpoint per pin and has no unbiasedness assertion.

For raw two-state diagonal $15$ and off diagonal $4$, the nontrivial half-period eigenratio is $v=11/19$. The exact sixth-moment bound gives $(1+v^6)^2/(1+v^4)^3<79/100$, so every test in (1) fails. With $M=48$, the second left side in (2) exceeds $793/1000$ by the accompanying rational sum over $4^4$ lists of pairs and $24$ path orders. With $M=24$ it falls below $79/100$. The constant affects the sampling cost. This separates the tests on positive transfers only.

## Loss of the path bound on the OT315 product

In [OT315](one315.md) put $L=V\delta^2$. For $r=3,4$ and any cap $M=e^{o(L)}$ the clipped rule in RT315 gives $E S_r/p^{r/2}\to0$, also for the first triangle rule. Indeed $S_r\le\min(A,M)\le M^{1-\theta}\sum_P w(P)^\theta$ over the fixed spanning paths, $0<\theta<1$. In one coordinate $\log w(P)$ has mean $-4(r-1)\delta^2+O(\delta^3)$ and variance $(6r-8)\delta^2+O(\delta^3)$. The distinct oriented cross monomials give $2(r-1)$ and the diagonal terms contribute two endpoint squares and $r-2$ squares of two. Finite Taylor expansion and independence give
$$
 \log E w(P)^\theta=[-4(r-1)\theta+(3r-4)\theta^2]L+o(L).
$$
Taking $\theta=3/4$ gives coefficients $-51/16$ and $-9/2$, strictly below $-r$. Compare $p^{r/2}=\exp(-rL+o(L))$. The exact fourth ratio tends to one.
