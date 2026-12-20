# CF120. The effect of leaving one row fixed

20 December 2026 UTC. Working argument on [WW119](window119.md), [GD119](singular119.md) and [PA120](pair120.md), same model lineage. Independent check open. Use their actual pure isotropic four-dimensional Wilson SU(2) path laws with probability Haar, both spatial halves, time transports and true Perron normalization.

## A circle

In WW119 let $V,D_M$ be the initial squared norm and summed loss of PA120 (5). Write $H=G_{L-2b}-G_L$. At each prefix $F$ let the update preserve the path law conditional on $F$ and leave unchanged a complete spatial row $X_j$, with one common $1-b\le j\le b$ (indices modulo $L$). Then
$$
                         D_M\le 8H.                                  \tag{1}
$$
The update can be an arbitrarily long sequence of conditional averages or the exact redraw of the complement of that row. The same holds for [the neutral law](sources119-slow.md) with its own $G^0$ and transports throughout. In particular a scheme confined to the WW119 block leaves $X_{-1}$ unchanged when $b\ge2$. The proof uses no staple estimate or bound on the number of visits.

Use the antipode $Y=z_{L/2}$ and the function $a$ of WW119 §2. For the comparisons below let $J$ be the gauge orbit of $X_j$, also quotiented by flat center flips on the neutral law. Equivalently apply an independent uniform row gauge, and a uniform flat flip when appropriate, before observing the row. This ensures the averaged alternating kernels apply even if $X_j$ and $z_i$ are incident. Integration against a function of $J$ permits the first half-step at $X_j$ to be averaged just as in GD119 §1. The observations $J,z_i$ have offsets $j-1/2,i$ relative to $z_0$, with $0\le i<b$. Call the observation with smaller offset $A$, the other $C$, and the two offsets $l<u$. With $h=L/2$,
$$
 I(Y;C\mid A)\le a(h-u)-a(h-l),\qquad
 I(Y;A\mid C)\le a(h+l)-a(h+u).
$$
Indeed given $A,Y$ compare the segment from $A$ to $C$ toward $Y$ with the stationary segment from $A$. Its likelihood ratio is $k_{h-u}(Y,C)/k_{h-l}(Y,A)$. The mean log ratio bounds the indicated conditional information by dropping the marginal divergence against that same reference. Use the reversed arc for the second estimate. These are the alternating kernels after integrating the temporal transports. All four arguments are inside the interval in WW119 (3), so each cost is at most $H$.

For each split compare the predictions $E[\xi\mid F,z_i]$ and $E[\xi\mid F,J]$ through the prediction given both rows and the prefix. Conditional Pinsker and the chain rule on the **same** binary tree bound the weighted sum of squared differences by
$4[I(Y;C\mid A)+I(Y;A\mid C)]\le8H$.
Average in $i$ and over the private noises given the path and prefix. By Jensen the summed squared distance from $U_F$ to $E[\xi\mid F,J]$ is at most $8H$. Conditional expectation onto $J$ under $F$ is the best such approximation and is unchanged after the update by stationarity and preservation of the row. Thus the squared norm remaining dominates the squared norm of this projection, proving (1).

Consequently a **lower** $D_M\ge\eta V-A_L$ with $\eta>0$ would imply $G_L\le(8+16/\eta)H+2A_L/\eta$ by WW119 (1). The upper (1) alone yields no heat recursion. At the polynomial endpoint of [CR120 (1)](critic120.md), $D_M/V=O(1/\log S)$ even with unlimited visits under this fixed-row restriction.

## A stationary interval after any wait

Use the one-step extension of PA120 §2 and the centered unit survivor $f$, $k=\lfloor b/2\rfloor$, $q=\|P^b f\|^2$ and $U$ of GD119 (7). For any stationary update $M$ preserving $X_{-1}$,
$$
          1\ge\|U\|^2\ge\|MU\|^2\ge q^{1+3/(2b)} .                \tag{2}
$$
Indeed the upper bound follows from conditional contraction. By the endpoint predictions and the Markov law,
$$
        E[U\mid X_{-1}]=b^{-1}\sum_{i=0}^{b-1}P^{k+i+2} f(X_{-1}).
$$
Here $P^j f(X)$ means evaluation of the function $P^j f$ at $X$. On $0\le r\le1$ the mean of $r^{k+i+2}$ is at least $r^{b+3/2}$ by convexity and $k+(b-1)/2+2\le b+3/2$. Square and integrate against the spectral probability of $f$. Jensen for $x^{1+3/(2b)}$ gives (2). Thus a uniform loss fraction $\eta$ on these particular $U$ gives $q\le(1-\eta)^{2b/(2b+3)}$, irrespective of update length. Both the circle and stationary loss lower bounds remain open.

## Holding rows at spacing at most $d$

Fix one partition $0=t_0<\cdots<t_J=b$ with lengths $l_j=t_{j+1}-t_j\le d$, the same at all prefixes. Retain the physical rows at the partition points. Even a complete conditional redraw of every interior, including the time links, costs at most
$$
         D_M\le 8(d/b)^2 H,\qquad
         \|U\|^2-\|MU\|^2\le \frac{d^2}{2b^2}(1-q)                 \tag{3}
$$
in the respective circle and stationary settings. As with (1) any stationary update preserving these rows has no greater loss. At $d=1$ compare [RP120](rowpins120.md), which has a better first constant.

Indeed, conditional on the retained rows, the interiors are independent, also under the prefix on the opposite arc. This follows by factoring the path weight, with the temporal transports included separately on every bond. Therefore the conditional variance of the sum is the sum of the conditional variances of the segment sums. The full redraw loss equals the expected conditional variance. Bound each segment variance by the squared error against a predictor from its left row alone.

In the circle case use the orbit of the left row as above. In segment $j$ the offsets start at $t_j-1/2$ and end at most at $t_{j+1}-1$. Each bond prediction therefore costs in summed squared difference at most $4 B_j$, where
$$
 B_j=a(h-t_{j+1}+1)-a(h-t_j+1/2)
       +a(h+t_j-1/2)-a(h+t_{j+1}-1).
$$
Within each orientation these decreases occupy disjoint intervals, so $\sum B_j\le2H$. Jensen for the segment mean and its private noises gives total loss at most $4\sum_j(l_j/b)^2 B_j$.

For the stationary bound predict the smoothed term at offset $i=0,\ldots,l_j-1$ by $(P^{k+i+1}f)(X_{t_j})$. This is its actual conditional mean. Before smoothing the single auxiliary prediction has squared norm $\langle f,P^{2k+1}f\rangle$ by GD119 §3. Thus its smoothed residual costs at most
$$
 \langle f,P^{2k+1}(1-P^{2i+1}) f\rangle\le(2i+1)(1-q)/(2b).
$$
Use $1-r^{2i+1}\le(2i+1)(1-r)$ and $2b r^{2k+1}(1-r)\le1-r^{2b}$ by the geometric mean of $1,r,\ldots,r^{2b-1}$. Summing inside a segment and applying Cauchy costs $l_j^3(1-q)/(2b^3)$. Since $\sum l_j^3\le bd^2$, (3) follows.

Different deterministic partitions may be used in successive redraws. For a product of the orthogonal conditional averages, [PA120 §2](pair120.md) bounds the loss by four times the sum of (3) evaluated on the original predictions. For example the circle cost is at most $32H\sum_r d_r^2/b^2$ for spacings $d_r$. This last assertion charges each change of the retained rows.
