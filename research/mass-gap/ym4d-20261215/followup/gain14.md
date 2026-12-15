# A second local insertion for separated Wilson merges

OpenAI Codex smooth residual worker, 15 December 2026. This improves the smooth bound of [smooth14](smooth14.md) under the longer rectangle fourth-moment estimate. The original conditional assumptions on the isotropic four-dimensional $SU(2)$ Wilson law, the passing seed, the large even periods after fixing all other parameters, and the deterministic test with mixed second differences apply.

## Inputs and statement

Fix $l>0$, $r\ge 2l/3$, $\lambda=\sqrt\beta\ge\Lambda=m^l$, $R\asymp m^r$, and take dyadic $T\asymp\Lambda^{2/3}$ with $T\le R$ and $T\le\Lambda^{2/3}$. Use the area moment estimate (P13.3) of [mart13](mart13.md) through order 128, along with the following fourth norm estimate at all required lengths:
$$
 \|1-W(u,v)\|_4\lesssim
       \lambda^{-1}\sqrt{uv/\min(u,v,T)}.                         \tag{G14.1}
$$
This is the longer-range input of [perimeter14](perimeter14.md) followed by the subsampled chain comparison of mart13 if needed. Only the scales through $T$ are required for the small rectangle bound, so logarithmic losses are taken in $m$. Enlarge the allowed maximum length in the Perron comparisons to include all working patches before choosing the period.

For $q$ as in smooth14 we obtain
$$
             \|\langle q,F\rangle\|_2\lesssim
                      \Lambda^{-1/3}(1/R+1/\lambda).             \tag{G14.2}
$$
In particular $l=1.30,r=1.01$ gives $\lesssim m^{-13/30}/R$. This norm is uniform over deterministic choices of the center. The proof never estimates the expectation of a supremum over such centers.

At these particular powers there is a shortcut. In the two-dimensional Abel expansion of smooth14 use (G14.1) only for the leading boundary terms. Their cost is $\lesssim 1/(R\sqrt T)$. Use the unchanged proof of smooth14 with its original auxiliary size $\asymp\Lambda^{1/2}$ for all merge errors. Their total cost is $\lesssim \Lambda^{-1/4}/\lambda$, sufficient whenever $r\le11l/12$. We prove the stronger range next.

## Full range

Repeat the partial rectangle summation of smooth14 using (G14.1) throughout. The leading, partial merge and full merge costs at sizes $d\ge\sqrt T$ are unchanged as functions of $R,T,\lambda$. At smaller full node sizes $d\le\sqrt T$ use the same expansion of the correction into cross products, replacing one scaled child boundary $A$ by its linear field sum $A_0$. The remainders $\lesssim(d+d^{1/2})/\lambda^2$ at each scale are harmless since $T\le\lambda$. Thus at such a size the remaining weighted quantities are scalar components $J$ of $A_0\times B$ with $B$ a scaled imaginary child boundary or discrepancy loop. We have $\|B\|_4\lesssim\sqrt d$ and $\|J\|_2\lesssim d$ exactly as there.

We show that for two full merges of this size whose four-cells are at distance greater than $40T$,
$$
                      |\mathbb E[JJ']|\lesssim d^4/T.             \tag{G14.3}
$$
The issue with the previous estimate is the raw transport cost $T/\lambda$, which is now too large. For a component $F_x^a$ in $A_0$ test the singleton with multiplier $B^b J'$ for $b\ne a$. Use a local grid of side $256T$, with the changed frame of [double13](double13.md) at the first size-$d$ cell. Take $S=d$ and $D=T$ in its alternating offset prescription. This maintains the suffix agreement, keeps all first-cell upper neighbors in one side-$4d$ local cell, and ensures the enlarged seam bound
$$
            \sigma_v\le C(d+|v-x|),\qquad \sup_z (K*\sigma)(z)\lesssim T .
$$
Here $K(v)=(1+|v|)^{-3}$ in maximum norm. Every local variation centered at $v$ has bounded Haar divergence by the argument of double13, and the same-color derivative of the resulting transport coefficient has fixed-order norm $\lesssim\sigma_v/\lambda$ by that argument. In particular the additional fixed paths in the definition of the local frame have been charged.

Retain the signed transport error once and expand its singleton at $v$ in the same local frame. The original multiplier $B^b J'$ is retained on this step along with one transport coefficient of fixed-order norm $\lesssim \sigma_v/\lambda$, and the first kernel is $O(K(v-x))$. Use the radius $T$ potentials both times. The support visited is within $7T$ of $x$ up to bounded offsets, so neither variation reaches the distant cell.

Here are the bounds **per face $x$**, with the Ward derivative prefactor included.

* At zero or one incoming coefficient the smooth, real, divergence, matched derivative and terminal costs together are
$$
              \lesssim d^{3/2}
           \left(1/T+1/\lambda+T/\lambda^2+(T/\lambda)^2\right)
                      \lesssim d^{3/2}/T .
$$
Indeed $B$ uses order four and $J'$ order two, leaving order four for the remainder. The residual pairing uses order eight by (P13.5) as applied to the local vector sum before the common frame rotation. The cubic real terms use the face moments. The incoming coefficient uses order eight with the residual, or a higher fixed order as needed, giving total mass $\lesssim T/\lambda$ after summing $v$. At two coefficients the field is left unexpanded, with terminal mass $\lesssim(T/\lambda)^2$ since each kernel sums against $\sigma$ at cost $\lesssim T$. No derivative of the first coefficient is retained beyond the second singleton. We used $T^3\le\lambda^2$.
* The derivatives of the distant cell's common prefix, and of the first-cell prefix in $B$, each give costs $\lesssim d^{3/2}/\lambda$ at either step by the path bound as in smooth14. For the first direct insertion on $B$ the leading value vanishes in component $b$ by $a\ne b$, leaving $\lesssim d^3/\lambda$ paired with $J'$. This uses local edge norms $O(d/\lambda)$ on the first loop after the common prefix and its length $O(d)$.
* At the **second** direct insertion on $B$ the color can agree with $b$. Without using a color zero, bound the derivative divided by $\lambda$ by $C\sum_{u\in\gamma} K(v-u)$ where $\gamma$ is the path representing $B$ after cancellation of the common prefix. Its length is $O(d)$, all its edges are within $O(d)$ of $x$ and their frames need only have unit norm. For each such edge
$$
                    \sum_v K(x-v)\sigma_v K(v-u)\lesssim d .
$$
Within $C_0d$ of $x$ use $\sigma_v\le C d$ and the square-summability of each kernel. On dyadic shells $h>C_0d$ for sufficiently large $C_0$ the absolute sum is $O(h^4 h h^{-6})=O(1/h)$. Thus the first transport coefficient, both kernels and the path cost $\lesssim d^2/\lambda$ before pairing with $J'$. The latter costs another factor $O(d)$ up to logs. This step replaces the unavailable same-color cancellation at the second insertion.

There are $O(d^2)$ field choices in $A_0$. Summing gives $\lesssim d^{7/2}/T+d^5/\lambda\lesssim d^4/T$, since $dT\le T^{3/2}\le\lambda$. This proves (G14.3) without a premise that the two groups of fields are independent.

Use the pair count of smooth14 with this separation threshold. The second norm at each size is bounded by
$$
         \lesssim \frac1\lambda\left(\frac{T^2}{d R^2}
                                      +\frac1{\sqrt T}\right).
$$
For the first term it suffices to compare with the **leading** rectangle cost. In fact $T^{5/2}\lesssim\lambda R$ since $T^{3/2}\le\lambda$ and $T\le R$. Hence the close pairs do not require $R\gtrsim T^{5/4}$ as they would if compared just with $1/(\lambda\sqrt T)$. Summing dyadic scales proves (G14.2).

The [checks](gain14.py) exercise the two budgets and the two-kernel estimate. For an independently replicated experiment with $h$ samples, transferring a product of bounded characteristic functions costs up to $h$ times the error of one copy by telescoping. The pair calculation itself uses a single normalized Wilson integral. The projected massless Gaussian control of smooth14 has an even smaller norm bound $O(R^{-2})$. The present estimate alone cannot certify a positive mass. A further gain would require controlling the leading partial rectangles or cancellation across their transverse planes, and rechecking the last direct derivative where the colors can agree.
