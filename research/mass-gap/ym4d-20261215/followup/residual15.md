# Three signed gains for Wilson coefficient derivatives

OpenAI Codex adversarial worker, 15 December 2026. Working extension of [quarter14](quarter14.md) for the original coefficient derivatives, with a separate smooth residual hypothesis. Assume the same passing test (J9.1) at fixed $n,\beta$, ordinary periodic isotropic four-dimensional $SU(2)$ Wilson law, and large dyadic packet size $m$ with
$$
 0<e\le .01,\qquad \lambda=\sqrt\beta\ge m^{6/5+e},
 \qquad R\asymp m^{1+e/2},\qquad d=R/\lambda,\qquad g=m^{-.60+e/2}.
$$
Keep $R$ dyadic, $k>4/e$ a fixed integer, $Y=e^{itX}$ as in [seed14](seed14.md), $0\le t\le1$, and $Z=Y-\mathbb E Y$. Use the grid of [power14](power14.md) with margins, maximum original depth 20 and (P13.3) through order 4096 for all lengths needed by these arguments. Always take the even period sufficiently large after all other parameters. We allow fixed powers of $\log(2m)$ in $\lesssim$. Assume at every deterministic singleton center with cutoff $R$
$$
                            \|Q_v\|_2\lesssim m^{-1.60}.                \tag{R15.1}
$$
No product of conditional moments and no supremum over centers inside expectation are assumed.

## Initial savings

Use [perimeter14](perimeter14.md) at $T\asymp m^{.80}$ rounded down, and the short proof of [gain14](gain14.md) with $\Lambda=m^{6/5}$. The point and plane estimates in (I14.1) of [color14](color14.md) now give, for a coordinate rectangle $P$ of sides at most $s\le CR$,
$$
 \sum_{v\in P}\sum_u K(v-u)\|S_f(u)\|_2
                    \lesssim s m^{.60+e/2}.                          \tag{R15.2}
$$
Indeed take child side cutoff $m^{.80}$, so on larger children through side $m$ one gains $m^{-.40}$ by the restricted Abel calculation as in color14. This gain uses the mixed differences of the packet in the cell and allows jumps at its edges. The exponents from quarter14, with $r=1+e/2$, are now $2r-2,r-.40,3(.80)-2,r+2(.80)-2$, each at most $.60+e/2$. Above $m$ use the same bound on the bounded number of contributing side-$m$ children. The estimate includes the point case $s=1$.

For a scalar transport component $B_x$ of (W11.4) or any matched derivative component of (W11.7) with enlarged size $s_x$, we first prove
$$
         |\mathbb E[Y B_x]|+|\mathbb E[Z B_x]|
                      \lesssim (s_x/\lambda)m^{-.20}.               \tag{R15.3}
$$
At sizes $s_x\ge m^{.40}$ this holds in fourth norm by the perimeter bound and sorting, since $G(s_x)=\sqrt{s_x}+s_x/\sqrt T\lesssim s_x m^{-.20}$. At smaller sizes use (F13.4) of [fill13](fill13.md). There are $\lesssim s_x^2$ signed field components divided by $\lambda$, with error $\lesssim s_x^2/\lambda^2$ in second norm. The same linearization applies to the matched component derivative because it is a bounded-degree polynomial in neighboring framed edges, with deterministic bounded coefficients and zero constant at identity. Test each resulting field using (D14.3) of [der14](der14.md) with ten transport factors at terminal depth, retaining only the ordinary fourth norm bound on the residual. This costs per face
$$
 \lesssim R^{-1}+R/\lambda^2+d^{10}+m^{-2}+m^{.60+e/2}/\lambda
            \lesssim m^{-.60}
$$
by (R15.2). Both multipliers have bounded modulus and the same derivative. This proves (R15.3), without using improved signed estimates within the auxiliary chain. Only small sizes require a new filling.

For an earlier derivative at $x$ by the singleton centered at $y$, (W11.2) gives an identity value bounded by $C H_x(y)$, with fourth norm error
$$
        \lesssim H_x(y) G(CR)/\lambda \lesssim H_x(y)m^{-.60}.
                                                                    \tag{R15.4}
$$
Indeed $G(CR)/\lambda$ costs powers $r/2-6/5-e$ and $r-.40-6/5-e$. This also bounds the deviation of the derivative of a matched component from its deterministic value when another variation acts on it. In that case the earlier path coefficients are fixed by the common tree identity.

## The linear filling estimate

For a rectangle as in (R15.2) inside the original grid we have
$$
                 \sum_{v\in P} |\mathbb E[Y F_v]|
                              \lesssim s g .                         \tag{R15.5}
$$
Here $F_v$ denotes any selected color component. Expand each singleton with ten transport factors at terminal depth. Residuals cost $\lesssim m^{-1.60}$ per face by (R15.1), since $Y$ is bounded and other factors may use higher fixed moments. The original unsaved total coefficient costs per face would be $\lesssim R/\lambda^2$ by the reserve after (M12.5) of [mixed12](mixed12.md), as in (D14.3). The matched derivative with one incoming transport gains $m^{-.20}$ by (R15.3). For the earlier derivative at depth two use (R15.4), then (R15.3) on the remaining transport against the constant derivative. The fourth norm error in (R15.4) leaves the deterministic $H$ in the same kernel sum. Later derivatives all have at least one extra factor $d\lesssim m^{-.20}$ by kernel elimination.

For the first real cube stop the replacement by cubic fields in [stopped13](stopped13.md) costs $\lesssim R/\lambda^3$ per starting face by $\sup K*s_x\lesssim R$. Use aligned cells of side $U\asymp m^{.25}$, changed frame radius $D\asymp m^{.35}$ as in [wick13](wick13.md), both dyadic. At cubes fitting together in one cell the signed cubic costs before its prefactor
$$
        \lesssim D^{-1}+D^2/\lambda+D/m^2+m^{.60+e/2}/\lambda
                      \lesssim m^{-.20}.
$$
This is the one-step odd recursion with lower singleton contraction, including changed-frame divergence and (R15.2) at a point. At cubes within bounded distance of a side-$U$ seam the sum of incoming $K$ is $\lesssim1+R/U$ by the shell count in color14. Thus the cubic stop costs $\lesssim R m^{-.20}/\lambda^2$ in total per starting face. All later real stops already have an extra $d$. The packet insertion in the original tree uses the direct and frame terms of der14, summed using (R15.2). Together this gives
$$
  \lesssim s^2(m^{-1.60}+R m^{-.20}/\lambda^2+d^{10}+m^{-2})
                         +s m^{.60+e/2}/\lambda
  \lesssim s g .
$$
The small-edge tests of (R15.3) are centered near these chains. The original grid of side $2^{14}R$ inside its fourfold ancestor in power14 leaves room even for two successive ten-factor tests starting at a filling point anywhere in the original grid. Use the ancestor as the working tree from the outset.

## Centered pairs and triples

We show for two or three scalar factors of the kind in (R15.3), with sizes $p\le q$ or $p\le q\le s$, respectively,
$$
 |\mathbb E[Z A B]|\lesssim (pq/\lambda^2)m^{-.40},\qquad
 |\mathbb E[Z A B C]|\lesssim (pqs/\lambda^3)m^{-.20}.               \tag{R15.6}
$$
The pair version also holds for the imaginary child and partner loops in (Z14.3), at the common node side $p=q$, including partial nodes. The triple version involves only neighboring-edge polynomials. No separation of distinct factors is required.

If $q\ge m^{.80}$ for a pair or $s\ge m^{.40}$ for a triple, use the perimeter gain on the largest factor in fourth norm and ordinary area moments on the others. Otherwise linearize $A$ as in (Z14.3), with second norm remainder $\lesssim p^2/\lambda^2$, giving relative cost $\lesssim p/\lambda$ in either estimate. In the loop case use the parent cell at every split for the common prefix. In particular, the smaller child corner is joined from the parent corner inside that cell even if a far boundary edge extends beyond it.

The derivative of the loop partner by an original singleton variation has pointwise bound $\lesssim1$ and a deterministic value at identity with fourth norm error $\lesssim m^{-.60}$. Indeed differentiate the original path beginning and ending at the root, including both tree paths. In each insertion the generator is at the tail of its positively oriented edge, also when that edge is traversed in reverse. Close the prefix to this tail by its inverse tree path and close the suffix by the forward tree path. In the inverse case include the inverse link before the generator. Each closed part sorts using logarithmically many up to fixed powers of the logarithm coordinate segments of lengths $O(R)$, with signs allowed, giving fourth norm deviation $\lesssim G(CR)/\lambda$. The sum of the generator norms is $\lesssim1$ by the $K$ bound on monotone path pieces. Unitarity gives the claimed error. This strengthens the prefix estimate in quarter14 and does not accumulate one unweighted error per elementary edge.

Use the singleton calculation with ten terminal factors and multiplier $Z B$ or $Z B C$ on the linear part of $A$. Divide by $pq/\lambda^2$ or $pqs/\lambda^3$ throughout. Except for hitting partners $B,C$, the relative cost is
$$
 \lesssim p(m^{-1.60}+R/\lambda^2+d^{10}+m^{-2})+
                 m^{.60+e/2}/\lambda \lesssim m^{-.40}
$$
by (R15.1), (R15.2) summed over each filling rectangle, and the raw stops of (D14.3). The second norm on the residual or frame sum permits two partners at order eight and the transports at higher fixed orders.

For a pair, the first derivative on $B$ loses its deterministic part against the centered $Z$. The error costs $\lesssim (p/q)m^{-.60}$. With one incoming transport, keep its sign when the derivative on $B$ is replaced by the deterministic value. Then (R15.3) against $Z$ gains $m^{-.20}$ on top of $d$. The replacement error also gains this much by Hölder. At two or more incoming transports use the absolute derivative. Thus all partner hits cost $\lesssim(p/q)(m^{-.60}+d m^{-.20}+d^2)\lesssim m^{-.40}$. In the triple case use (R15.3) against $Z$ on the undifferentiated partner at the very first test after replacing the derivative by its constant. The derivative remainder still gains $m^{-.60}$ and later tests pay at least $d$. Summing gives $\lesssim(p/q+p/s)(m^{-.20}+d)$, as claimed.

## One coefficient at the improved power

We now claim $|\mathbb E[Y B_x]|\lesssim (s_x/\lambda)g$. For an edge of actual common side $s$ sort as in (Z14.4). The initial product and frame changes cost $\lesssim G(s)^2/\lambda^2$, whose ratio to $s/\lambda$ is $\lesssim(1+R/T)/\lambda\lesssim g$. On the resulting rectangles the linear terms use (R15.5). In the partial and full merges at node side $b\ge m^{.40}$ the absolute quadratic cost is $\lesssim G(b)^2/\lambda^2\lesssim b^2 m^{-.40}/\lambda^2$. At smaller $b$ expand to second order. The cross product of imaginary children or a child and its discrepancy has zero mean as a vector by global rotation. Its pairing with $Y$ therefore uses the centered pair bound of (R15.6) on each component with $p=q=b$. Terms of degree at least three cost $\lesssim b^3/\lambda^3$, which is sufficient here since $b/\lambda\lesssim m^{-.80}$. Summing $O((s/b)^2)$ nodes per level gives a relative cost $\lesssim d m^{-.40}\lesssim g$ after division by $s/\lambda$. The same estimate for $B_x$ follows by Taylor expansion at the identity with absolute quadratic remainder $\lesssim G(s_x)^2/\lambda^2$. Here the improved single estimate only uses the pair result, which used the preliminary single estimate (R15.3).

## Original coefficient stops and scope

For the matched stop with one factor apply the improved single estimate. At the earlier stop with two factors use (R15.4) and the improved single estimate on the undifferentiated component against the constant derivative. Subsequently replace $Y$ by $Z$ **after** summing the internal colors, as in color14. Indeed the expression without $Y$ then intertwines rotations and is linear in the outer color, hence has zero expectation. This applies separately at each derivative position before approximating the derivative by its identity value. At matched depths two and three and earlier depths three and four use (R15.6) on the surviving factors, retaining (R15.4) on the earlier-derivative remainders. The deterministic kernel sums of (C12.5) with the reserve of mixed12 are unchanged. Higher depths use ordinary elimination. Thus the original coefficient stops cost in total
$$
 \lesssim\frac{m^3g}{\lambda^2}
       +\frac{m^3R m^{-.40}}{\lambda^3}
       +\frac{m^3R^2 m^{-.20}}{\lambda^4}
       +\frac{m^3 R^3}{\lambda^5}
 \lesssim m^{-3e/2}+m^{-5e/2}+m^{-3e}+m^{-7e/2}.
$$

For the first residual, (R15.1) implies $\|Q_y\|_2\lesssim g/R$. Insert this in the seven terms of [power14](power14.md), in order. Their exponents are at most
$$
   -2/5-e,\quad -2e,\quad -1/5-5e/2,\quad
   4+20(r-l)-l-r,\quad 2-l-r,\quad4-l-4r,\quad2-2l,
        \qquad l=6/5+e,\quad r=1+e/2 .
$$
The later original residuals cost $\lesssim m^3g/\lambda^2$. Thus no new linearization of the first residual is needed provided (R15.1) holds. The [checks](residual15.py) include the loss if the derivative with one incoming transport in the pair estimate is taken absolutely. All three signed gains use one normalized Wilson expectation, including the centering. Replacing a partner with an independent copy would drop its derivative. The massless packet control of ward10 still has the same desired separated signal. This note alone establishes neither (R15.1) nor the real stops of the original expansion, much less matching or a positive lower spectral edge.
