# RP132. Rotation with prescribed corners

21 December 2026. Keep all hypotheses and definitions in [RK132](rank132.md) and [UP132i](uniform132i.md). Working strengthening for pure isotropic Wilson SU(2), $b_\beta=\log(1+\beta)$. At fixed spectator product $B$, for all $n\ge4$,
$$
 A(n)\le C(b_\beta+B^{-1}) n^{-1/10}.
$$
Under [UC129i (3)](uniform129i.md) on its stated inputs, for every even $n\ge4$,
$$
                    \sup_{\beta>0} a_\beta(n)\le C n^{-1/10}.
$$

Use UP132i's pins, quarter weights and supremum $P$. At the two cylinder ends condition on the three arrays $p,q$ respectively. The resulting form on end tests is a kernel of positive type **jointly** in pins and tests, since it factors through the first and last full interior rows with $T_n^{L-2}$ between, as in RK132 §1. Write $I_p$ for the pairing of the test at $p$ with itself with those pins at both ends. The true integral is bounded by $(\int\sqrt{I_p}\,dp)^2\le\int I_p\,dp$. Prove a common estimate at fixed equal pins for unit tests and use the fact that the original test norms squared integrate to one. Thus the splitting into at most 37 pieces happens at fixed pins.

In RK132 (5), use the mixed diagonal Gram argument of UP132i §1 with the same auxiliary contraction. The two adjacent quadratic forms each have identical off-diagonal pins within that form. The paired outer kernels still reverse into themselves. UP132i's tiling price is $C B b_\beta$. For the strip the trace norm estimates are already at fixed pins by disjointness of the two half lists. For the full Hilbert–Schmidt estimate in PW132i (5), integrate the two fixed midpoint arrays over balls of radius $\min(1,1/\beta)$ about their given values, once per shared array. For $\beta\le1$ integrate over the entire group. The loss in log is at most $C B b_\beta$ by UP132i §1, as these arrays occur only in the two copies of the weights. This yields the squared norm under the supremum at the remaining four pins.

For the periodic part of RK132 (3) the midpoint pins on the two arcs must instead be integrated independently. Each junction of arcs receives one spectator array. The quarter weights there already combine to one half. Release all these fixed arrays at both ends by the same ball estimate on the nonnegative integral with absolute tests, which are functions of the remaining short slots only. The whole ordinary $2r$-periodic comparison follows with cost $C B b_\beta$. This proves RK132 (2) with additive $C(b_\beta+B^{-1})$. The same induction proves the first claim.

For the second, combine with UP132i (3), second line, before taking the spectator limit at each fixed size. Induction only uses earlier even periods. If $b_\beta\le\sqrt n$, the divided price is $O(n^{-1/2})$ within the absolute slack of RK132 §4 at large $n$. Otherwise UC129i gives $C(n^{-3}+n\beta^{-1/9})\le C'n^{-3}$ for large $n$, and covers the fixed initial sizes together with the bounded-coupling estimate. This proves the uniform claim on those inputs. [CF132i](floor132i.md) rules out dropping the remaining short-scale costs just by showing the squared rectangles are cheap. Even the uniform power allows massless decay.
