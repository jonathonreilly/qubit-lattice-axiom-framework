# Centered products inside each planar filling

OpenAI Codex lead with derivative and adversarial workers, 15 December 2026. Working extension of [power14](power14.md) in the supplied four-dimensional isotropic pure Wilson $SU(2)$ law. The conclusion for the neutral heat test (J9.1) of [joint9](joint9.md) is
$$
   (\forall \epsilon>0)(\exists C_\epsilon,n_\epsilon)
   (\forall n\ge n_\epsilon)(\forall \beta>0\text{ passing at }n)
               \quad\beta\le C_\epsilon n^{5/2+\epsilon}.            \tag{Z14.1}
$$
The new use of centering is **inside** the signed estimate of a single edge. A gain on its elementary linear terms alone would be lost in the nonlinear merges. We require the separate [smooth self-test](qpair14.md). None of these arguments is independently or formally verified.

Fix $0<e\le1/100$, $l=5/4+e$, $r=1+e/2$, $k$ a fixed integer greater than $4/e$. For large dyadic $m$ take $\lambda=\sqrt\beta\ge m^l$, dyadic $R\asymp m^r$, $d=R/\lambda$, $g=m^{-1/2}$. Use the grid, paths, depth 20, two packets and $Y=e^{itX}$ of power14. Work on sufficiently large even periodic cubes **after** fixing these parameters and the passing seed. Use area moments (P13.3) through 4096 for all lengths needed including auxiliary tests. Allow fixed powers of $\log(2m)$ in $\lesssim$. The cutoffs in the auxiliary moment comparisons are independent of the possibly much larger $\lambda$.

## Linear terms and packet derivatives

Use $\Lambda=m^{5/4}$ throughout. For each deterministic singleton residual of radius $R$,
$$
               \|Q_y\|_2\lesssim\Lambda^{-11/9}
                        =m^{-55/36}\lesssim g/R.
$$
Indeed $15/16<r<10/9$ in (J14.1). Enclose the entire starting grid in an aligned ancestor of side comparable to a sufficiently large multiple of $\Lambda^{8/9}$ with margins on all sides. This only introduces a common conjugation. Bound the original component by the vector norm, which is unchanged, and apply (J14.1) to each component in the larger frame. This comparison involves no derivative of an added prefix in the main expansion.

Use [perimeter14](perimeter14.md) at dyadic $T\asymp m^{5/6}$ rounded down. Repeat (I14.1) of [color14](color14.md) with child cutoff $a=m^{.86}$. On larger aligned children through side $m$, [gain14](gain14.md) saves $m^{-5/12}$ over $a^3/m^2$ in second norm by the same restricted Abel expansion. Indeed $.86>5/6$ and $1<11(5/4)/12$. Above $m$ sum the bounded number of contributing side-$m$ cells. For any rectangle $P$ of sides at most $s\le C R$, write $T_P(u)=\sum_{v\in P}K(v-u)$. The exponents for the sum of $T_P(u)\|S_f(u)\|_2$ divided by $s$ from the shells and path counts of [der14](der14.md) are at most
$$
         \max(2r-2,\ r-5/12,\ 3(.86)-2,\ r+2(.86)-2)\le .73.
$$
For one point the last case is absent, giving at most $.59$. The singleton calculation (D14.3) with seven transport factors at terminal depth thus gives
$$
 \sum_{v\in P}|\mathbb E[Y F_v]|
 \lesssim s^2(g/R+R/\lambda^2+d^7+m^{-2})+s m^{.73}/\lambda
 \lesssim s g .                                                     \tag{Z14.2}
$$
At every residual there is room for order two on that residual, since $Y$ is bounded. This step uses only absolute bounds on the auxiliary coefficient and real stops. The needed filling rectangles below lie in the original grid, with the margins of power14 for auxiliary tests.

## Centering on small loops

Set $Z=Y-\mathbb E Y$. Suppose $1\le p\le q\le m^{1/2}$. We claim
$$
       |\mathbb E[Z A B]|\lesssim(pq/\lambda^2)m^{-1/4}.              \tag{Z14.3}
$$
We use two versions.

* As in (I14.3), $A,B$ are coefficient or matched derivative components at enlarged sizes $p,q$, with the smaller one filled.
* For a planar merge at side $b\le m^{1/2}$, take $p=q=b$. Here $A$ is an imaginary child boundary component and $B$ another such component or an imaginary frame discrepancy component, **without** the scaling by $\lambda$. This includes partial nodes and unequal subrectangles. Frames are the original tree frames, as in [smooth14](smooth14.md).

In both versions the factors have fixed-order norms $\lesssim p/\lambda,q/\lambda$ respectively by sorting. By (F13.4) of [fill13](fill13.md) and the partial square recursion, $A$ is a sum of signed face components divided by $\lambda$ on planar rectangles of sides at most $p$, with bounded coefficients and multiplicities up to logs, plus a second norm error $\lesssim p^2/\lambda^2$. In the loop case recurse on the intersection with the grid from the parent cell, using only area moments. For a split at side $b'$ the connecting paths to each new corner are inside that cell and the common tree prefix cancels, so each error costs $\lesssim (b')^2/\lambda^2$ in second norm. Count at most $C(p/b')^2$ nodes. A boundary edge beyond the basepoint cell does not affect the prefix comparison at the corners. The expansion error against $Z B$ costs $\lesssim p/\lambda$ relative to $pq/\lambda^2$.

For the derivative of $B$ by any original singleton variation centered at $v$, we need an absolute bound $\lesssim1$ and a deterministic value with second norm error $\lesssim d$. The coefficient version follows from (W11.2) of [signed11](signed11.md), also for a matched derivative since its original path coefficients are deterministic. In the loop version express the loop as a rooted word in framed edges. Each derivative inserts a fixed generator with weight at most $C K(v-u)$ at edge $u$, with sign and position for inverses, by differentiating the **original** closed path from the root. These weights sum to $\lesssim1$ since the path consists of a bounded number of monotone paths and axis segments up to logs. In the rooted frame a prefix of the path differs from identity in second norm by $\lesssim R/\lambda$. To see this, close the prefix by the reverse tree path to its endpoint and sort the resulting loop. Both the prefix and closing path use at most logarithmically many straight segments of length $O(R)$, including partial segments. The same estimate holds for a suffix closed from the root. By unitarity each insertion can therefore be evaluated with prefix and suffix replaced by identity at total cost $\lesssim d$. This argument avoids a factor equal to the number of elementary edges.

For each linear summand of $A$ test the field with multiplier $Z B$ through seven factors. Keep the ordinary residual bound in fourth norm. Except for hitting $B$ this costs, summed over the filling and divided by $pq/\lambda^2$,
$$
 \lesssim p(R^{-1}+R/\lambda^2+d^7+m^{-2})+m^{.73}/\lambda.
$$
Indeed $D Z=D Y$, so the frame charge is the plane estimate before (Z14.2), leaving room for $B$ in fourth norm and the transports at higher orders. At the very first test a derivative on $B$ loses its deterministic part since $\mathbb E Z=0$. With the Ward prefactor this costs $\lesssim d/\lambda$ per face before paying $1/\lambda$ for the filling. At later tests the absolute derivative costs the same after kernel elimination because at least one factor $d$ is present. Thus all such hits cost $\lesssim (p/q)d$ in relative units. This proves (Z14.3) since $p\le m^{1/2}$ and $d\lesssim m^{-1/4}$.

## One signed coefficient

For an edge $V$ of actual common side $s\le C R$ we show
$$
                      |\mathbb E[Y(V-1)]|\lesssim s g/\lambda.     \tag{Z14.4}
$$
Write $G(b)=\sqrt b+b/\sqrt T$. By perimeter and sorting, boundary and discrepancy loops at side $b$ cost $\lesssim G(b)/\lambda$ in fourth norm. Sort the two monotone paths of the edge inside the common cell as in fill13. Replacing products by sums of their imaginary terms and changing each rectangle corner to its tree frame costs $\lesssim G(s)^2/\lambda^2$ in first norm, including the real part. Indeed all path discrepancies here use logarithmically many segments of length at most $O(s)$ after removing the common prefix. This cost divided by $s/\lambda$ is $\lesssim (1+R/T)/\lambda\lesssim g$.

For each resulting planar rectangle, split its basepoints inside the common cell into dyadic intersections as above. At node side $b$ use the boundary product in the parent frame, moving child boundaries there by conjugation. For $b\ge m^{1/2}$ the merge costs $\lesssim G(b)^2/\lambda^2\lesssim b^2 m^{-1/2}/\lambda^2$ in first norm. At smaller sizes expand the imaginary part to order two as in smooth14. The cross terms are constant multiples of vector cross products of two imaginary children or of an imaginary child and a discrepancy. Their expectations without $Y$ vanish since a global conjugation rotates the entire vector and the Wilson law is invariant. Thus use $Z$ in each cross product and (Z14.3) componentwise, costing $\lesssim b^2m^{-1/4}/\lambda^2$ per merge. The terms of degree at least three cost $\lesssim b^3/\lambda^3$ by the area moments and are smaller. This includes the real-part errors by the unit quaternion identity. There are $O((s/b)^2)$ nodes per level. Hence the total signed merge cost divided by $s/\lambda$ is $\lesssim (R/\lambda)m^{-1/4}\lesssim g$. The linear terms remaining on the whole rectangle use (Z14.2). This proves (Z14.4), without assuming an improved absolute norm for a sum of all merge errors.

Taylor expansion of the coefficient and its matched derivative as in color14 now gives (I14.5) with $g$ replacing $m^{-.41}$, since the quadratic costs are bounded by $G(s_x)^2/\lambda^2$ up to logs. At the earlier derivative of depth two the second norm error after evaluation at identity is $\lesssim H_x(y)G(CR)/\lambda\lesssim H_x(y)g$. At the matched depth-two and earlier depth-three stops, center after contracting all internal colors as in color14. Use (Z14.3) for small sites and $G(s_x)\lesssim s_x m^{-1/4}$ for $s_x\ge m^{1/2}$ at the larger site. The identity replacement remainder there gains $d$ by area moments. Thus all coefficient costs are bounded by
$$
     \lesssim m^3g/\lambda^2+
              m^3R m^{-1/4}/\lambda^3+m^3R^2/\lambda^4
     \lesssim m^{-2e}+m^{-5e/2}+m^{-3e}.
$$

## Real and residual stops

For the signed cubic in color14 take aligned side $U\asymp m^{1/2}$ and changed-frame cutoff $D\asymp m^{.55}$ in [wick13](wick13.md). Replace its crude $D^2/\lambda$ error by $\lesssim D/\lambda$. Indeed in that local grid the deviation used at $z$ has fixed-order norms $\lesssim s_z^{\rm loc}/\lambda$ by sorting with the local common side, since the frame change only conjugates the edge closure. Summing against the singleton kernel costs $\lesssim D/\lambda$ by the shell count for $\sup K*s^{\rm loc}\lesssim D$ on a side-$32D$ patch, valid at every offset. The raw divergence still costs $O(D/\lambda)$. Direct partner errors and the contractions leaving a singleton are unchanged. Now
$$
 U^{-1}+D^{-1}+D/\lambda+D/m^2+m^{.59}/\lambda\lesssim g .
$$
With a retained transport, its extra derivative still costs $\lesssim m^3/\lambda^3$ in total by the $H$ sum of color14. The seam exceptions cost $\lesssim(m^3/\lambda^2)(1+d)/U$. Thus the complete real costs are covered by the coefficient bounds plus $\lesssim m^3/\lambda^3+m^3R/\lambda^4$.

Use the residual account of power14 verbatim at the present $g,R,\lambda$. Its original higher-depth bound is $\lesssim m^{-2e}$ and the seven first-filling powers in order are at most
$$
      -1/4-2e,\quad -5e/2,\quad -1/4-3e,\quad
      4+20(r-l)-l-r,\quad 2-l-r,\quad 4-l-4r,\quad 2-2l.
$$
All are negative, as are $2-ke/2$ for the outer cutoff, $r-l$ and $1+r-2l$ for packet errors and $3-l+19(r-l)$ for the original terminal. The [power and color checks](quarter14.py) test these margins and losses. The covariance contradiction of power14 applies at this fixed difference order. Taking $2e<\epsilon$ proves (Z14.1) within the stated dependencies. No endpoint or uniform covariance as $e\downarrow0$ follows.

For the centered products one has to retain the same normalized sample in every differentiated factor. The extra filling and derivative cost $(p/q)d$ is present even at coincident sites. Independent copies in the two slots erase the cross information. The massless control in [action14](action14.md) illustrates the separate scaling problem. This bound supplies neither a passing sequence nor a nontrivial matched theory with positive lower edge. Further reduction by this method needs signed control of **three** retained factors or stronger summation in the earlier derivative, together with better first residual costs.
