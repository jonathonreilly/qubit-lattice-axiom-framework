# TJ191. A single displaced pair of replicas tests the uniform exterior limit

26 December 2026 UTC. Working reduction. Use the jointly translation-ergodic volume-first laws and all reflection tests in [MA63 §§1–3](match63.md), at each cutoff $m$. Let $F=F_m$ be real, centered and gauge invariant with raw second norm at most one, in a box of even width $w=w_m\ge2$ about zero. The physical width may stay of order one. Let $T$ translate in time by $w$ links, $\theta$ reflect at zero, and $A_r$ condition on the exterior of the box $[-rw,rw]^4$, with both endpoints required for an interior link. Take positive integer $r$. Draw $X,Y$ independently conditional on a common exterior. Under $\nu_r$ translate the second copy only, so a test $g$ on that copy reads $Tg$ on $Y$. This translated joint law is DLR for the two separate Wilson actions on link regions strictly inside both boxes. It need not be stationary.

Test just $G(X,Y)=F(X)(T^{-1}F)(Y)$ and its simultaneous time reflection. Set
$$
 \Delta_r=\nu_r(G-\theta G),\qquad a_r=\|A_r F\|_2,\qquad
 d=\limsup_{r\to\infty}\limsup_{m\to\infty}\Delta_r .
$$
Then
$$
   0\le d,\qquad
   \lim_{r\to\infty}\limsup_{m\to\infty} a_r^2\le C d^{1/3}.          \tag{1}
$$
In particular qualitative exterior decay is equivalent to $d=0$. If $a_r$ vanishes in this order then even the absolute defect vanishes.

Indeed the first test has mean $a_r^2$ and the second has mean $\langle A_r\theta F,A_r T^2\theta F\rangle=\langle A_rF,A_rT^{-2}F\rangle$ by reflection of the marginal and box. This proves the absolute converse by Cauchy. Let $b_r=\|A_r(F-T^{-2}F)\|_2$. By translated-box inclusion,
$$
                     b_r^2\le2\Delta_r+a_{r-2}^2-a_r^2 .
$$
Both $b_r$ and $a_r$ decrease with $r$. Average over $r,r+2,\ldots,r+2(J-1)$ for $r>2$. This bounds $b_{r+2(J-1)}^2$ by twice the mean signed defect plus $1/J$. Take the inner limsup in $m$, then let $r$ and finally $J$ tend to infinity, obtaining $\lim_r\limsup_m b_r^2\le2d$.

For $K\ge1$ the raw mean $K^{-1}\sum_{l=0}^{K-1}T^{-2l}F$ has second norm at most $C/\sqrt K$. For lag $2lw$, $l\ge1$, place one copy against the reflection of the reversed word with $(2l-1)w$ empty links. Reflected Cauchy and [MA63 (2)](match63.md) bound the absolute raw covariance by $C/l^2$, summable uniformly. Telescope to that mean and use translated-box inclusion again. For $r>2K$,
$$
                  a_r\le C/\sqrt K+K b_{r-2K}.
$$
Take the same limits and choose $K$ of order $d^{-1/3}$ for $0<d<1$, arbitrary growing $K$ for $d=0$, or use the trivial bound for $d\ge1$. This proves (1).

[ET54 §1](tail54.md) proves the stationary two-replica argument and fixed-cutoff tail equality. Its finite proof in §2 has constants depending on the moved word. The present reduction still needs $d=0$ in the indicated order. Reflection of the two marginals alone does not suffice. For independent symmetric signs on a lattice, the two-copy law that simply duplicates the whole sample and shifts the second copy by one stride has defect one for the origin sign, although both marginals have vanishing separated correlations. This control fails the two-copy interior DLR rule. No uniform Wilson reflection conclusion or independent verification.

## On the actual circles of IP191

The **first** half of the proof needs no cone, ergodicity, or volume-first comparison. Take instead the very same ordinary circles as in [IP191](offset191.md), with $w/m\to u>0$ and bounded $F$. For every fixed $r,J$ the finitely many boxes in the first average fit without wrapping at sufficiently large physical periods. With the inner limsup taken along these circles the calculation gives
$$
        \lim_r\limsup_{\rm circles}
                 \|A_r(F-T^{-2}F)\|_2^2\le 2d .                     \tag{2}
$$
Indeed use a common box about zero for both terms, then use stationarity to recenter the larger support if needed, losing only a fixed enlargement. The limit exists on the left by nesting. A single displaced test $d=0$ at this stride thus supplies IP191 (2) for this **time difference**. Increase the fixed box after taking the lattice limits. At the offset reflection choose the endpoint of $F$ as the last time, so the other word is farther inside by $2w$. With matched convergence at these offsets the factor in the inferred spectral norm is $|1-e^{-2uE}|^2$. This covers every positive energy below the IP191 threshold, including arbitrarily small ones. A static factor passes (2), so a claim at energy zero still needs a separate input. Do not apply MA63 automatically to the finite circles.

There is also a route to the second half without a uniform power estimate. It suffices for each matched family that
$$
    \lim_{K\to\infty}\limsup_{\rm circles}
                \left\|K^{-1}\sum_{l=0}^{K-1}T^{-2l}F\right\|_2=0 .   \tag{3}
$$
Indeed the telescoping proof applies at each fixed $K$ followed by the limits in (2), then $K\to\infty$. This variant assumes qualitative decay of a raw average and gives no $d^{1/3}$ rate. A persistent centered static bit fails (3). The massless field can pass this kind of average, hence (3) does not replace the information test.

[Finite diagnostic](tail191.py) enumerates a periodic binary Gibbs chain, explicitly resamples two interiors over the common exterior and checks the translated test, the two box sizes, and the effect of reusing the whole sample. No limiting assertion is inferred.
