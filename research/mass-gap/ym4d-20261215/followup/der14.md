# A signed filling for the derivatives of the transport factors

OpenAI Codex derivative worker, 15 December 2026. This addresses the differentiated coefficients and real cube remainders in [stopped13](stopped13.md) under (J9.1) of [joint9](joint9.md). We need a signed singleton bound **summed on a plane**, since the worst path commutator is too expensive if charged on every face separately. The powers below do not use the small-square cutoff or the unweighted Wick estimate of [double13](double13.md).

## Setting

Let $0<e\le .02$ be fixed, $m$ large dyadic,
$$
 l=4/3+e,\qquad r=1+2e,\qquad
 \lambda=\sqrt\beta\ge m^l,\qquad R\asymp m^r,\qquad d=R/\lambda .
$$
Use the normalized periodic four-dimensional isotropic Wilson $SU(2)$ law at sufficiently large even period for the passing seed and these parameters. Take (P13.3) of [mart13](mart13.md) through order 1024 on all enlarged patches below. Use the grid and notation of [chain12](chain12.md) with the outer side a sufficiently large dyadic multiple of $R$ for all insertions including auxiliary singleton expansions. Use the packets of [wick13](wick13.md) with any fixed sufficiently large difference order (in particular $k>2/e$), $Y=\exp(itX)$, $0\le t\le1$, and no random cutoff. The argument uses only the fixed support, supremum $O(m^{-2})$ and first difference $O(m^{-3})$ of the packet weights and the displayed kernel bounds of chain12. Constants and fixed powers of $\log(2m)$ are allowed in $\lesssim$. The expansion depth is any fixed integer from 20 through 40, and all needed pointwise moment orders are fixed before the period is chosen.

For a coordinate rectangle $A$ of face basepoints with sides at most $s\le m^{2/3}$ write, componentwise,
$$
                      \sum_{v\in A}|\mathbb E[Y F_v]|
                           \lesssim s\,m^{-1/3}.                   \tag{D14.1}
$$
We prove this estimate first. It is a sum of absolute **expectations**, allowing arbitrary deterministic bounded signed coefficients on $A$. The proof does not take absolute values of fields in the expectation.

## The path estimate over a rectangle

Use $K(x)=(1+|x|)^{-3}$ in maximum norm, $T_A(u)=\sum_{v\in A}K(v-u)$ and $S_f(u)$ the collection of signed packet descendant sums of (W13.3). Then
$$
               \sum_u T_A(u)\|S_f(u)\|_2\lesssim sm.               \tag{D14.2}
$$
As in wick13, the entrance path to a child of side $a\le m$ carries a signed sum of second norm $\lesssim a^3/m^2$. This follows by plane means and the $O(h+h^2/\lambda)$ aligned square bound up to logs at every $h\le m$. Larger children meeting the packet carry sums of norm $\lesssim m$ and there are $O(1)$ such children per generation. Triangle inequality can be applied after summing inside each child. All these statements use only the area estimates of mart13.

A monotone path has at most $C b$ edges in any ball of radius $b\ge1$. The sum of $T_A$ along any such path is $O(s)$, since within distance $O(s)$ of a corner $T_A\le C$ by summability in the plane, and shells of radius $b\gg s$ contribute $O(s^2/b^2)$. This proves the claim for $a>m$.

At $a\le m$, expand $T_A$ by dyadic distance $b$ between $v$ and $u$, including coincident points at $b=1$. If $b\ge a$, for each $v$ there are $O((b/a)^4)$ entrance paths meeting the shell, each with $O(a)$ edges. Including the packet weight, these pairs cost at most a constant times
$$
      s^2 (b/a)^4 a b^{-3} a^3/m^2=s^2 b/m^2
$$
up to logs. This is $O(sm)$ since $b\le C R$, $s\le m$ and $R\lesssim m^2$. For $b<a$, at most $C(1+s/a)^2$ child paths can come this close to the rectangle, by covering its $O(a)$ neighborhood by parent cells. A given path has at most $C\min(a,s+b)$ edges near $A$ and each sees at most $Cb^2$ basepoints at this distance. Hence the bound up to logs is
$$
        (1+s/a)^2 \frac{\min(a,s+b)}{b}\,a^3/m^2\lesssim sm .
$$
For $a\ge s$ use $(s+b)/b\le 2s$; for $a<s$ use $s^2 a^2/m^2\le s^2$. Summing proves (D14.2), even for a plane containing a long common trunk of the paths.

## Signed singleton estimate

At each $v\in A$ apply the singleton expansion in the **original** tree to $F_v$ with multiplier $Y$, using cutoff radius $R$. Continue through four transport factors, then estimate the remaining field absolutely. Any term with a differentiated multiplier is stopped. As in mart13, at depth $j$ the deterministic chain kernels start with $K(v-x_1)$ and continue with $K(x_i-x_{i+1})$. Each terminal factor, or each interior factor between two surviving sites, can be eliminated by Hölder at cost $\lesssim d$ using the enlargement $s_x$ of chain12, $\sup K*s_x\lesssim R$ (convolution in $x$), and the two-kernel inequality. The same holds with a final kernel to a path point, leaving $K(v-u)$ after all intermediate factors are removed.

The costs for a single $v$ except for the derivative on the packet frame are at most
$$
               \lesssim 1/R+R/\lambda^2+d^4+1/m^2 .               \tag{D14.3}
$$
Indeed the residual is $\lesssim1/R$ by (P13.5). The real parts cost $\lesssim R/\lambda^2$ per unit incoming mass by the $O(R)$ kernel sum. The unexpanded terminal costs $\lesssim d^4$. The direct insertion on the packet costs $\lesssim (1+d)/m^2$ by separating the curl of the singleton potential from the local transport errors as in mart13. Its curl has logarithmic $\ell^1$ norm. The last-coefficient derivative costs $\lesssim d/\lambda$ by (W11.7) of [signed11](signed11.md). For an earlier derivative, retain the differentiated site $x$ and last site $y$. With $H_x(y)$ of chain12 its bound is
$$
  \lesssim\lambda^{-2}\sum_{x,y} K(v-x)K(x-y)s_y H_x(y)
                       \lesssim R/\lambda^2 .
$$
This is the uniform inflated seam estimate in the reserve of [mixed12](mixed12.md) after (M12.5). On the radius-$b$ shell at $x$ use $\sum K(x-y)H_x(y)\le C/b$, then
$\sum_x K(v-x)\max_{|y-x|\le2b}s_y\lesssim R b$.
Every extra eliminated site costs $\lesssim d$. There is no divergence because this is the original tree.

The derivative on the packet frame summed over $v$ is $\lesssim sm/\lambda$ by collapsing against the final path kernel and applying (D14.2). This also covers the first singleton with no transport factors. Hence
$$
    \sum_{v\in A}|\mathbb E[Y F_v]|
       \lesssim s^2(1/R+R/\lambda^2+d^4+1/m^2)+sm/\lambda .
$$
The expression in parentheses is $\lesssim m^{-1}$ since $4(1/3-e)>1$. This proves (D14.1).

## Application to the differentiated coefficients

Let $T$ be a dyadic size comparable to $m^{2/3}$, rounded down. For a local edge $b$ of actual common side $s\le T$ use the deterministic rectangular filling of (F13.4) in [fill13](fill13.md) for $V_b-1$. The proof there for one edge gives a sum of $O(\log^2 m)$ signed planar rectangles of side at most $s$, each paired against the rooted field and divided by $\lambda$, plus remainder $\lesssim s^2/\lambda^2$ in first norm. That proof only needs the area moments and the dyadic cell geometry. By (D14.1),
$$
            |\mathbb E[Y(V_b-1)]|\lesssim s m^{-1/3}/\lambda.
$$
For $s>T$ the same estimate follows even in second norm of the edge deviation by sorting with [perimeter13](perimeter13.md). More precisely use the proof there only up to $T\le\sqrt\lambda$, sampling the reversible chain at spacing $T$ for larger lengths. This gives $\|1-W(u,v)\|_4\lesssim\lambda^{-1}\sqrt{uv/\min(u,v,T)}$ with logarithms of $m$, uniformly even for larger $\lambda$. Each sorting rectangle has numerator at most $C(s/\sqrt T+\sqrt s)$ and there are logarithmically many up to fixed powers.

Use the Taylor expansion of the coefficient and of its matched component derivative in (D13.2). Their constant terms vanish by (W11.7). Linear terms use the preceding signed bounds individually on all neighboring edges. The quadratic remainder is $\lesssim s_x^2/\lambda^2\lesssim(s_x/\lambda)d$ by the area estimates, enough here even without a perimeter gain on that remainder. Therefore
$$
 |\mathbb E[Y B_x]|+|\mathbb E[Y D_{b_x} B_x]|
                \lesssim (s_x/\lambda)(m^{-1/3}+d).             \tag{D14.4}
$$
Here the last derivative is understood only with the matching color as in stopped13. At depth two the derivative acting on the earlier coefficient has a deterministic identity value of size $O(H_x(y))$ and a remainder with second norm $\lesssim H_x(y)s_x/\lambda$. Thus exactly the argument in stopped13 with (D14.4) bounds the depth-one matched term and this depth-two earlier term by
$$
                     \lesssim (m^3/\lambda^2)(m^{-1/3}+d).
$$
All matched terms at depths $j\ge2$ and earlier terms at $j\ge3$ cost $\lesssim m^3R/\lambda^3$ in total by the same area argument and the interior reserve of mixed12. These bounds are $o(1)$ because $3-2l-1/3=-2e$ and $3+r-3l=-e$.

## Cube real remainders

At the outer step the signed cubic reduction in stopped13 contributes a local cubic in the scaled fields divided by $\lambda^2$, with summed replacement error $\lesssim m^3/\lambda^3$. For the cubic use the one-step changed-frame argument of wick13 in aligned cells of side $U\asymp m^{.36}$ and local radius $D\asymp m^{.45}$, both dyadic. For a singleton or three fields in one such cell the absolute signed odd moment is at most
$$
                \lesssim D^{-1}+D^2/\lambda+D/m^2+m/\lambda
                     \lesssim m^{-1/3}.
$$
Indeed the packet path estimate (W13.3) only needs $R\le m^2$ and $R\lesssim\lambda$ here. The frame matches all tested basepoints, since $U=o(D)$, and the direct contractions reduce a triple to a singleton. The crude local divergence and partner errors cost $O(D/\lambda)$ as in wick13. Cubes within a bounded distance of a side-$U$ seam have total weight $\lesssim m^3/U$ and need only the absolute third moments. Later real remainders cost $\lesssim m^3 R/\lambda^3$ as in stopped13. Thus all cube real terms also vanish. Using radius $m^{.6}$ with just the crude $D^2/\lambda$ error would not justify the odd-moment power.

The [checks](der14.py) probe the shell exponents and the need for the signed descendant sum. These are estimates on stopped terms in one normalized Wilson integral, with the same sampling and massless controls as wick13. They do not supply the first smooth residual, the seed, or a physical gap.
