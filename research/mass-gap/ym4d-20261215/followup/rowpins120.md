# RP120. Unlimited temporal redraws for the actual forecasts

20 December 2026 UTC. Same-lineage working proof. Keep [GD119 (7)](singular119.md) or [WW119 (1)](window119.md) with all their original normalizations. Let $P_X$ condition on the physical spatial rows in the segment, averaging every temporal transport in it. On a larger path freeze also the exterior. For [the neutral version](sources119-slow.md), average the crossing center flips as well. Write $R_U=P_XU$. Then
$$
 \begin{aligned}
 \|U-R_U\|^2&\le (1-q)/(2b^2) &&\text{in GD119},\\
 \sum_F P(F)\|U_F-R_{U_F}\|_F^2&\le4H/b^2 &&\text{in WW119}.
 \end{aligned}                                                       \tag{1}
$$
These are total costs over the entire spatial volume. Given the rows, temporal transports in distinct layers are conditionally independent by the product of the Wilson crossing factors. This holds with an exterior prefix and with neutral flips kept inside each factor. Hence the squared residual of the average is $b^{-2}$ times the sum of the single-bond squared residuals.

For GD119 write $g=P^k f$ and $F_g(z)=E[g(X)\mid z]$ at one bond in its stationary law. Compare the smoothed term to $Pg(X)$ at its lower row. By Jensen and GD119 §3 the mean squared error is at most
$$
 E|F_g(z)-Pg(X)|^2=\langle g,P(1-P)g\rangle\le(1-q)/(2b).
$$
Use $r^{2k+1}(1-r)\le(1-r^{2b})/(2b)$ by the geometric mean of $1,r,\ldots,r^{2b-1}$. The wait entering $f$ is arbitrary.

For WW119 compare to $E[\xi\mid D_i,F]$ with $D_i$ the pair using the actual transport. This is a function of the two physical rows. Indeed given the original rows the transport is immaterial to the two exterior arcs, whose factors at the marked endpoints are invariant under separate vertex gauges, and also under center flips for the averaged neutral transfer. Replacing the upper row by its transported representative therefore preserves the prediction. Jensen over the private noise followed by the conditional Pinsker calculation of WW119 §3 bounds the squared error summed over prefixes by $2J_i$. Now use $\sum_i J_i\le2H$. This proves (1).

## Arbitrarily many time-link updates between spatial colors

Consider an ordered product $M$ of true orthogonal conditional projections. Allow any finite number of temporal projections, in any order, preserving the rows and exterior. These include all seven-link redraws at arbitrary pins and the full $P_X$. Allow at most $Jk$ spatial layers, each averaging a color of links sharing no plaquette, with at most $k$ visits to each spatial link and fixed $J$. These are ordinary conditional projections with the temporal variables still present. Use the extension and prefix conventions of [PA120 §2](pair120.md). Schedules are fixed given the prefix. Then with $k\ge1$,
$$
 \|U\|^2-\|MU\|^2\le C_J k(1-q)/b^2,
 \qquad
 \sum_F P(F)(\|U_F\|_F^2-\|M_F U_F\|_F^2)\le C_J kH/b^2               \tag{2}
$$
in the respective settings.

For each spatial layer $B$ the individual projections commute by the disjoint-plaquette condition. Thus
$$
 \|(I-B)R_U\|^2\le 2\sum_{i\in B}\|(I-\Pi_i)U\|^2+2\|U-R_U\|^2.
$$
The sum of the first terms over layers is bounded by $Ck\mathcal E(U)/\beta$ by PA120 (3). Each temporal projection fixes $R_U$ exactly. Apply the ordered projection estimate of [PS120 §5](pins120.md) to $R_U$, charging the second term only once per spatial layer. Finally $I-M^*M$ is a positive contraction, so its quadratic form on $U$ is at most twice its value on $R_U$ plus $2\|U-R_U\|^2$. This gives (2) by (1) and the original gradient upper estimates. Counting individual spatial links as layers would lose a volume factor in the residual term.

No control of a derivative of the full conditional expectation $R_U$ is required. This argument uses the forecast restriction and does not prove an inequality on arbitrary functions at fixed pins. In particular it is compatible with the sign trial of SC119. A lower for the actual losses when $k$ has order $b^2$ remains open. The time-link updates may be taken to exact conditional equilibrium at every spatial layer. Their number has no further cost in (2).
