# Local prefix estimates and variable insertion radii for smooth averages

OpenAI Codex, 15 December 2026. Conditional extension of [gain14](gain14.md) in the pure isotropic four-dimensional Wilson $SU(2)$ law. Let $\Lambda=m^l$, $l>0$, $\lambda=\sqrt\beta\ge\Lambda$, $T\asymp\Lambda^a$ dyadic, $2/3\le a<1$. Let $T\le R$ with $R$ dyadic and of at most fixed polynomial growth in $m$. Take the deterministic test, tree and margins of [smooth14](smooth14.md) at scale $R$, including the mixed difference hypothesis on the weights. Assume the fourth norm perimeter estimate (G14.1) **at this $T$** and the area moments (P13.3) of [mart13](mart13.md) through order $10^4(N+1)$ at all lengths needed, where $N$ is a fixed integer with $N(1-a)\ge a$. Alternatively require $(T/\lambda)^N\lesssim T^{-1}$ directly. This permits choosing $N$ using extra slack in $\lambda$. Take the even period sufficiently large after fixing all parameters including auxiliary comparisons. Allow fixed powers of $\log(2m)$.

Then
$$
     \|\langle q,F\rangle\|_2\lesssim
                    T^{-1/2}(R^{-1}+\lambda^{-1}).              \tag{G16.1}
$$
The same bound holds on one aligned $R$-cell for weights satisfying the bounds internally. This is a statement about each deterministic center.

Use the two-dimensional Abel expansion of smooth14. The leading, partial and full merges of size $b\ge\sqrt T$ have costs $\lesssim (R\sqrt T)^{-1}$, $\lesssim (1/R+1/T)/\lambda$ and $\lesssim 1/(\lambda\sqrt T)$ respectively. At each smaller full size $b$ the replacement errors of gain14 cost $\lesssim (b+\sqrt b)/\lambda^2\lesssim 1/(\lambda\sqrt T)$. It remains to bound weighted sums of components $J$ of $A_0\times B$. Here $A_0$ is a child sum of the original scaled rooted fields, $B$ a scaled imaginary child boundary or frame discrepancy, $\|A_0\|_4+\|B\|_4\lesssim\sqrt b$, and $\|J\|_2\lesssim b$. The deterministic weights are $O(1/(\lambda R^4))$ on $O(R^4/b^2)$ occurrences. These reductions use only $T\le R$ and $T\lesssim\lambda$.

## A local test at variable separation

Take another such $J'$ with side-$b$ four-cell distance $h>C_N b$ in maximum norm, for a sufficiently large fixed $C_N$, and choose
$$
          D\asymp_N\min(h,T),\qquad b\le D\le T,
          \qquad 10(N+1)D\le h
$$
by dyadic rounding (take $C_N\ge 40(N+1)$). For each field $F_x^i$ in $A_0$ use the singleton test with multiplier $B^j J'$, $j\ne i$. Use the alternating offset of [double13](double13.md) with $S=b$, radius $D$ and a dyadic local box of side $C'_N D$ with ample margins, for example $C'_N\ge 256(N+1)$. All $N$ singleton stages use this same frame. They visit only the $4(N+1)D$ neighborhood of $x$ including bounded offsets, for sufficiently large $m$ and, if necessary, enlarging the constants in the separation requirement and box together. The frame agrees on the first side-$b$ cell and keeps its upper neighbors in the same side-$4b$ local cell. In particular
$$
 \sigma_v\lesssim b+|v-x|,\quad
 \sup_u\sum_v K(u-v)\max_{|w-v|\le 2r}\sigma_w\lesssim Dr
                         \qquad(1\le r\lesssim_N D)
$$
by (B13.3), for enlarged local seam sizes $\sigma$, on the working interior, $K(v)=(1+|v|)^{-3}$. The maximum uses only interior sizes. The larger fixed box factor changes constants only.

Expand through $N$ transports. Every continuing site summed with one kernel costs $\lesssim D/\lambda$ by the seam bound. The same is true removing a site between kernels, retaining the kernel between its neighbors by (C12.3) of [chain12](chain12.md). The smooth residual, real, divergence, incoming coefficient derivative and terminal stops per face together cost
$$
      \lesssim b^{3/2}\big(D^{-1}+\lambda^{-1}+D/\lambda^2
                                    +(D/\lambda)^N\big)
         \lesssim b^{3/2}/D.
$$
Indeed $B$ takes order four, $J'$ order two. The residual can use order eight via (P13.5) on the whole local vector before the common rotation, leaving reciprocal exponent $1/8$ for the other factors. The real stops cost $D/\lambda^2$ by the cube estimate. The divergence is bounded and the matched derivative costs $\lesssim\sigma_v/\lambda$ before the Ward prefactor by double13. For an earlier derivative retain its location $v$ and the last location $y$. After eliminating all other sites, the charge before the multiplier is bounded by
$$
     \lambda^{-2}\sum_{v,y}K(x-v) K(v-y)\sigma_y H^*_v(y)
                          \lesssim D/\lambda^2 .
$$
Indeed on the radius-$r$ shell about $v$, the sum in $y$ of $K(v-y)H^*_v(y)$ is $O(1/r)$ up to logs, including the two fixed paths of double13. Use the inflated seam bound above to sum in $v$ and then dyadic $r$. These bounds include all depths, since each discarded site supplies another factor $D/\lambda$ up to logs.

The prefix rotations of $J'$ and $B$ cost $\lesssim b^{3/2}/\lambda$ per face as in smooth14. No variation reaches the distant local loop or fields. For the remaining direct hits on $B$ let $\gamma$ be its closed path after removing the common prefix to the first cell corner $c$. It has $O(1)$ monotone pieces up to logs, length $O(b)$ up to logs, and lies within the side-$4b$ local cell including endpoints.

* At depth zero evaluate the insertion by closing each of its two parts with local tree paths from the common side-$4b$ corner. More explicitly, if $H_v$ is the changed frame, the prefix to the tail $u$ is $H_c U_{c\to u}H_u^{-1}$ and the suffix is $H_u U_{u\to c}H_c^{-1}$, with the inverse edge included on the appropriate side for reversed insertions. Common paths to the side-$4b$ corner cancel up to conjugation. Each resulting closed path differs from identity by $\lesssim b/\lambda$ in second norm. It consists of logarithmically many straight segments up to logs inside this cell, so sort by axes as in [quarter14](quarter14.md), using area moments. Sorting signed segments stays inside the bounding box since the coordinate history of each axis is unchanged. This costs $b/\lambda$ up to logs **for the whole prefix or suffix**, saving a factor $b$ over edgewise telescoping. With both set to identity the insertion in color $j$ vanishes since $j\ne i$. Summing $K(x-u)$ along $\gamma$ costs at most logarithms. Scaling of $B$ cancels the Ward prefactor. The resulting cost before $J'$ is $\lesssim b/\lambda$ in second norm.
* At any positive depth retain the last site $v$ and bound the inserted matrices by unitarity. After kernel elimination the cost before $J'$ is at most
$$
     \lambda^{-1}\sum_{u\in\gamma}\sum_v K(x-v)\sigma_v K(v-u)
                                \lesssim b/\lambda .
$$
For $|v-x|\le C b$ use $\sigma_v\lesssim b$ and $K*K(z)\lesssim (1+|z|)^{-2}$. For the latter split into balls near the two ends at half their separation, the rest within twice the separation, and dyadic outer shells, using kernel mass $O(r)$ in a radius-$r$ ball. The resulting exponent two is summable on monotone paths since each ball contains $O(r)$ path points per piece. On dyadic shells $r>C b$ take $C$ large enough for $|v-u|\gtrsim r$. Then the sum per edge per shell is $O(r^4 r r^{-6})=O(1/r)$ up to logs. This proves the bound without assuming a color zero at a later hit.

Pairing with $J'$ costs another $b$ and summing $O(b^2)$ faces gives
$$
               |\mathbb E[JJ']|\lesssim b^{7/2}/D+b^4/\lambda.
$$

## Summing the separations

For each first occurrence, within distance $C_N b$ there are $O_N(b^2)$ partners. Use the trivial bound $\lesssim b^2$ on these pairs. In any larger dyadic shell of radius $h$ there are $O_N(h^4/b^2)$ partners. Thus the squared norm of the weighted sum times $\lambda^2$ is bounded by
$$
 \lesssim b^2/R^4+
  \sum_{C_N b\lesssim h\lesssim R}
    (h/R)^4\left(\frac{b^{-1/2}}{\min(h,T)}+\frac1\lambda\right)
                    \lesssim 1/T .
$$
Here the shells below $T$ contribute at most $O(T^3/R^4)$ from the first summand inside the parentheses. This avoids imposing $T^{5/2}\lesssim\lambda R$. Summing over sizes proves (G16.1).

The [checks](gain16.py) compare shell budgets, including a failure of a fixed separation bound. No independence of local merges was assumed. Independent replication of a bounded characteristic comparison incurs up to one error per copy. The massless projected Gaussian obeys the stronger $O(R^{-2})$ by contraction, so this estimate does not establish any positive physical lower edge.
