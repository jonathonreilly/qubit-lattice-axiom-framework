# Testing a smooth residual against itself at a larger cutoff

OpenAI Codex derivative worker, 15 December 2026. Separate working estimate in the seeded four-dimensional isotropic $SU(2)$ Wilson model of [seed14](seed14.md). This does not rely on the tuned coupling conclusion. It uses the rectangle and smooth estimates as inputs at shorter relative gains. We exploit the fact that the derivative of a smooth multiplier has **two** useful estimates, uniform at individual faces and stronger after weighting the faces.

## Claim and setup

Let $\Lambda\to\infty$, $\lambda=\sqrt\beta\ge\Lambda$, $M$ dyadic comparable to $\Lambda^{8/9}$, and $\Lambda^{3/4}\le R\le M$. Use the ordinary periodic law under (J9.1), taking the even period sufficiently large after all other parameters. Take (P13.3) of [mart13](mart13.md) through order 4096 at lengths including all working patches and auxiliary comparisons. Use the dyadic tree of [signed11](signed11.md) inside a box of side $C M$ with ample margins for 20 singleton steps of radius $M$, all fixed enlargements below and auxiliary tests. A test on a smaller aligned box of size $O(R)$ can use an ancestor with these margins. Its paths acquire a common prefix, preserving the norm of each full vector sum pointwise. For component estimates the joint distribution on the smaller box is unchanged, since it is invariant under global conjugation in either frame and its orbit averages agree.

For deterministic real weights on one face orientation, supported in a box of radius $R$, assume $|q|\le C R^{-4}$, $|\nabla q|\le C R^{-5}$. No mixed differences of $q$ are needed. For any fixed component of the rooted field put
$$
       Q=\sum_z q(z) F_z,\qquad h=\|Q\|_2.
$$
Then, allowing fixed powers of $\log(2\Lambda)$ in $\lesssim$,
$$
                           h\lesssim\Lambda^{-11/9}.              \tag{J14.1}
$$
This applies componentwise with fixed finite sums. We prove the bound assuming $h\ge\Lambda^{-11/9}$, since otherwise it holds directly. The multiplier throughout is the original $Q$, except where a derivative hits it. Each radius-$M$ singleton residual has second norm $\lesssim \Lambda^{-1/3}/M$ by the shortcut of [gain14](gain14.md) since $2/3<8/9<11/12$. These auxiliary weights **do** have the mixed differences by [smooth14](smooth14.md). No improved estimate at $R$ is used as an input.

## Derivative estimates for the multiplier

Use $K(v)=(1+|v|)^{-3}$, seam sizes $s_y$ and paths in [chain12](chain12.md). Every fixed-depth continuing transport in Hölder can be summed with a kernel at cost $d=M/\lambda\lesssim\Lambda^{-1/9}$ by $\sup K*s\lesssim M$. The same bound collapses a site between two kernels. Multiplication by $Q$ costs $h$ if no derivative hits it, reserving second norm for $Q$ and using higher fixed moments for all transports. An additional residual stopped at such a term may instead require a fourth norm. We address this separately below.

By (W13.3) of [wick13](wick13.md), rescaled to a packet of side $R$ with an additional $R^{-2}$ normalization, the descendant sums $S_q(u)$ satisfy
$$
  \sup_y\sum_u K(y-u)\|S_q(u)\|_2\lesssim 1/R,\qquad
  \sum_u\|S_q(u)\|_2\lesssim 1+M/R .
$$
Only support, first differences, $M\lesssim R^2$ and area estimates are used. At any singleton in the original tree the direct insertion on $Q$, including the prefactor $1/\lambda$, costs $\lesssim R^{-4}(1+d)$ in second norm by separating the curl with logarithmic first norm from transport errors summed with $K s/\lambda$. Its frame term costs $\lesssim 1/(\lambda R)$ by the first descendant bound. Under the assumption on $h$,
$$
     h^{-1}\left(R^{-4}+(\lambda R)^{-1}\right)
                  \lesssim \Lambda^{-19/36},                     \tag{J14.2}
$$
where $11/9-1-3/4=-19/36$. This bound is enough in auxiliary calculations.

For the main expansion tested against $q$ the frame derivative costs much less after summation. With $j$ continuing factors, collapse all $j$ against the final kernel to $u$ at cost $\lesssim d^j$. The remaining incoming weight satisfies $\sup_u\sum_z|q(z)| K(z-u)\lesssim R^{-3}$ by the kernel sum on a ball. Hence the overall derivative cost at this depth is
$$
       \lesssim d^j\left(R^{-4}(1+d)+
                      R^{-3}(1+M/R)/\lambda\right)\lesssim R^{-4}.
                                                                    \tag{J14.3}
$$
Using only (J14.2) here would give insufficient decay.

## Signed transport and cube stops with multiplier $Q$

First, uniformly in the tested sites $z$, apply the singleton expansion of [der14](der14.md) with multiplier $Q$, cutoff $M$ and six transport factors, stopping absolutely at the end. Residuals cost $\lesssim h/M$ by the unrefined fourth norm (P13.5). The real and differentiated coefficient stops together cost $\lesssim h M/\lambda^2$ by the reserve after (M12.5) of [mixed12](mixed12.md) as in (D14.3). That reserve is uniform in $z$ and requires no packet-centered seam offset. The derivatives on $Q$ cost (J14.2) times $h$. Thus
$$
   |\mathbb E[Q F_z]|\lesssim
        h(M^{-1}+M/\lambda^2+d^6+\Lambda^{-19/36})
                      \lesssim h\Lambda^{-19/36}.
$$
For an edge with actual common side $s\le\Lambda^{2/9}$ use (F13.4) of [fill13](fill13.md) with $O(s^2)$ signed face entries and second norm remainder $\lesssim s^2/\lambda^2$, allowing logs. Relative to $h s/\lambda$ this costs $\lesssim s(\Lambda^{-19/36}+1/\lambda)\lesssim \Lambda^{-1/9}$. At larger sides use the second norm by sorting with the old perimeter bound (Q14.2) at dyadic size $\asymp\Lambda^{1/2}$. Taylor remainders for bounded local polynomials vanishing at identity cost $\lesssim h s_y^2/\lambda^2$ by fourth moments, enough since $s_y\lesssim M$. In particular for a coefficient of (W11.4) or a matched component derivative (W11.7),
$$
     |\mathbb E[Q B_y]|+|\mathbb E[Q D_{b_y}B_y]|
                 \lesssim (h s_y/\lambda)\Lambda^{-1/9}.           \tag{J14.4}
$$
Only the small edges need a new filling, so auxiliary singleton sites may be chosen within a fixed small enlargement of the main support.

For local triples with basepoints at bounded offsets in one dyadic cell of side $U\asymp\Lambda^{1/8}$ use the changed frame of wick13 with radius $D\asymp\Lambda^{1/4}$. The signed cubic moment with multiplier $Q$ is
$$
       \lesssim h(D^{-1}+D^2/\lambda)
                    +D/R^4+1/(\lambda R)\lesssim h\Lambda^{-1/9}.
$$
Indeed the single-step odd recursion and resulting singleton use second norm for $Q$, higher moments on the other factors, and charge the divergence. The direct insertion on $Q$ in the changed frame uses the kernel mass $O(D)$ without any curl gain. For its frame term the first descendant bound still applies since the rotation at a path point is common to its descendants. The last inequality uses $h\ge\Lambda^{-11/9}$.

## Main expansion and closure

Expand each $F_z$ in $\mathbb E[Q F_z]$ with original tree and radius $M$ through 20 factors as above, now summing against $q$. Use (J14.3) for the multiplier derivative. Other terms may be estimated **per starting site** since $\sum|q|\lesssim1$.

* The first residual costs $\lesssim h\Lambda^{-1/3}/M$ by two second norms. With $j\ge1$ continuing factors use the same estimate up to a small interpolation loss as follows. The residual has fourth norm $\lesssim1/M$ and second norm $\lesssim\Lambda^{-1/3}/M$. Its $12/5$ norm is $\lesssim \Lambda^{-2/9}/M$ by interpolation with weight $2/3$ on the second norm. The remaining reciprocal exponent $1/12$ after $Q$ and the residual suffices for all $j$ transports by Hölder using orders $12j$. Thus these residuals cost $\lesssim h d\Lambda^{-2/9}/M$. The terminal field costs $\lesssim h d^{20}$.
* For the matched coefficient derivative at depth one, (J14.4) gives $\lesssim h(M/\lambda^2)\Lambda^{-1/9}$ after summing the kernel. For the earlier derivative at depth two use (W11.2) to evaluate the derivative at identity with bound $C H_x(y)$ and remainder of fourth norm $\lesssim H_x(y)d$. Pair the former with (J14.4) and the latter in Hölder using the other coefficient of fourth norm $\lesssim s_y/\lambda$. The sum $\sum_{x,y}K(z-x)K(x-y)H_x(y)s_y\lesssim M$ is exactly the uniform reserve used above. This gives the same cost. All later matched and earlier stops cost $\lesssim h(M/\lambda^2)d$ by ordinary kernel elimination.
* For the first cube real stop at a site $y$ with kernel $K(z-y)$ the cubic reduction of [stopped13](stopped13.md) costs $\lesssim h s_y/\lambda^3$ in replacement error per kernel by the second norm form. Use the signed cubic above divided by $\lambda^2$ except near a side-$U$ seam, where the absolute bound $\lesssim h/\lambda^2$ suffices. On the seam the kernel sum is $\lesssim1+M/U$ by shell counting. This costs in all $\lesssim h(M/\lambda^2)\Lambda^{-1/9}$. Further real stops cost $\lesssim h(M/\lambda^2)d$.

All these terms combine to give
$$
                      h^2\lesssim R^{-4}+h\Lambda^{-11/9}.
$$
Since $R^{-2}\le\Lambda^{-3/2}$, this proves (J14.1). The argument is a second moment calculation within one normalized Wilson integral. A separate draw in the multiplier would instead compute zero by the global color symmetry. The projected massless Gaussian control obeys $h\lesssim R^{-2}$, so even the improved estimate is compatible with zero mass. The [checks](qpair14.py) cover the powers and an invalid shortcut at positive depth. A remaining loss is $M^2/\lambda^3$ from later coefficient stops. Reducing it would require additional signed product estimates with the unbounded multiplier, in addition to improving the initial residual comparison.
