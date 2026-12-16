# Centering two transport factors in a single Wilson law

OpenAI Codex derivative worker, 15 December 2026. Working extension of [der14](der14.md). We estimate **all coefficient derivatives and cube real remainders** of the original signed expansion at
$$
       \lambda=\sqrt\beta\ge m^{1.30},\quad R\asymp m^{1.01},
       \quad d=R/\lambda.
$$
Use the same seeded periodic four-dimensional isotropic $SU(2)$ model as [seed14](seed14.md), the same two packet profiles with fixed difference order $k>200$, depth 20, all moments (P13.3) through 4096, and even period sufficiently large after fixing the parameters. Allow fixed powers of $\log(2m)$ in $\lesssim$. Use the same grid with margins as seed14, of side $O(R)$. We use (G14.2) of [gain14](gain14.md) with $\Lambda=m^{1.30}$ and (A14.1) of [perimeter14](perimeter14.md) at $T\asymp m^{13/15}$ rounded down dyadically. Only the shortcut in gain14 is needed since $1.01<11(1.30)/12$.

## Signed singleton on every filling plane

For a rectangle $A$ of face basepoints with sides at most $s\le C R$, and the notation of (D14.2), we first show
$$
 \sum_u T_A(u)\|S_f(u)\|_2\lesssim s m^{.81},\qquad
 \sup_v\sum_u K(v-u)\|S_f(u)\|_2\lesssim m^{.70}.               \tag{I14.1}
$$
For each child four-cell of side $m^{.90}\le a\le m$ the signed packet contribution has second norm $\lesssim (a^3/m^2)m^{-13/30}$. Apply the proof of (G14.2) at scale $a\ge\Lambda^{2/3}$ to the packet restricted to this cell and multiplied by $m^2/a^4$. For this application the bounds on the first and mixed differences are needed only inside the cell. The rectangle expansion in smooth14 includes the boundary jumps explicitly. The fixed smooth packet has mixed differences $O(m^{-4})$, by the same finite difference formula as for its first differences. Above $m$ cover the packet support by a bounded number of side-$m$ cells. At $a<m^{.90}$ use the ordinary (W13.3) bound $a^3/m^2$.

In (D14.2) the part with $a>m$ now costs $\lesssim sm^{17/30}$. For $a\le m$, shells $b\ge a$ cost $\lesssim s^2R/m^2$ in total, admissible even without the improved cell estimate. At $b<a$ and $a\ge s$ the cost divided by $s$ is $\lesssim a^3/m^2$ with the above gain for large $a$, giving $\lesssim m^{.70}$. At $b<a$ and $a<s$ it is $\lesssim s a^2/m^2$, at most $O(m^{.81})$ for small $a$, and $O(m^{1.01-13/30})$ with the gain for large $a$. For $s=1$ this last case is empty. This proves (I14.1).

Use (D14.3) with six transport factors, cutoff $R$ and no field-dependent restriction. At **every** residual stop retain (G14.2) on the residual in second norm, using higher fixed moments for the transport factors. By the kernel elimination and the frame estimate (I14.1),
$$
 \sum_{v\in A}|\mathbb E[Y F_v]|
 \lesssim s^2\big(m^{-13/30}/R+R/\lambda^2+d^6+m^{-2}\big)
                  +s m^{.81}/\lambda
 \lesssim s m^{-13/30}.                                           \tag{I14.2}
$$
The auxiliary singleton uses no improved derivative estimate in this argument.

## A centered product of two small coefficients

Write $Z=Y-\mathbb E Y$. Consider any two scalar transport coefficient components $A_v,B_y$ of (W11.4) or matched component derivatives (W11.7), with enlarged local seam sizes $1\le p\le q\le m^{.32}$ respectively. Each is a polynomial of bounded degree and bounded coefficients in the local framed edges, vanishing at identity. We claim, also for coincident sites,
$$
          |\mathbb E[Z A_v B_y]|\lesssim
                     (p q/\lambda^2)m^{-.15}.                     \tag{I14.3}
$$
All norms up to order 32 of each factor are bounded by its assigned size divided by $\lambda$, up to logs, by the area estimates. For a variation $b_z$ of [signed11](signed11.md) in the original frame at radius $R$, $D_{b_z}B_y$ is bounded by a constant, and differs from a deterministic value by $\lesssim q/\lambda$ in second norm, by (W11.2).

The first factor has an elementary filling with $O(p^2)$ terms of size $F_z/\lambda$ times deterministic bounded coefficients, allowing logs, and second norm remainder $\lesssim p^2/\lambda^2$, by (F13.4) of [fill13](fill13.md) applied to the polynomial. The remainder after pairing with $Z B_y$ costs at most $\lesssim p/\lambda$ relative to $pq/\lambda^2$.

Test each resulting $F_z$ in the original tree with multiplier $Z B_y$, cutoff $R$ and two transport factors before stopping absolutely. Apart from derivatives on $B_y$, (D14.3) and (I14.1) give cost per face at most
$$
        \lesssim(q/\lambda)(R^{-1}+R/\lambda^2+d^2+m^{-2}
                                       +m^{.70}/\lambda).
$$
Here $D Z=D Y$ for each variation and the frame estimate leaves room for the higher moments of $B_y$ and the transports. When the first derivative hits $B_y$ its deterministic value at identity disappears since $\mathbb E Z=0$. The cost is $\lesssim q/\lambda^2$. At the next step take the derivative absolutely, costing $\lesssim d/\lambda$. After summing the filling the relative costs are at most
$$
            \lesssim p(m^{-.58}+1/\lambda)+(p/q)d .
$$
This proves (I14.3). Choosing the smaller factor for the filling matters for the last term.

## Signed linearization at large seams

For a single framed edge $V_b$ of actual common side $s\le C R$,
$$
                  |\mathbb E[Y(V_b-1)]|
                       \lesssim (s/\lambda)m^{-.41}.              \tag{I14.4}
$$
For $s\le T$, in the linearization of (F13.4) use (I14.2) for all linear terms. The remainder $\lesssim s^2/\lambda^2$ costs at most $m^{-13/30}$ relative to $s/\lambda$. For $s>T$ apply (A14.1) directly. Sorting gives
$$
           \|1-V_b\|_4\lesssim (\sqrt{s}+s/\sqrt T)/\lambda
$$
on either range, yielding the desired gain at $s>T$. Taylor expansion as in der14, using this same bound on quadratic errors, now gives
$$
    |\mathbb E[Y B_x]|+|\mathbb E[Y D_{b_x} B_x]|
               \lesssim (s_x/\lambda)m^{-.41}                      \tag{I14.5}
$$
for all sites in the original chain, with the matched color in the second term.

## Coefficient stops

At depth one use (I14.5) on the matched derivative. At depth two when differentiating the earlier coefficient, as in [stopped13](stopped13.md), replace $D_{b_y} B_x$ by its deterministic value at identity of size $O(H_x(y))$. Its remainder costs $\lesssim H_x(y)m^{-.41}$ in second norm, by (W11.2) and the preceding fourth norm on each neighboring link. Use the second norm on $B_y$ against this remainder and (I14.5) against the constant. The combined cost by (C12.5) is $\lesssim (m^3/\lambda^2)m^{-.41}$.

The matched stop at depth two and earlier stops at depth three would cost $\lesssim m^3 R/\lambda^3$ at ordinary moments. Before taking any absolute values, replace $Y$ in these stops by $Z$. Indeed at fixed sites and orientations, separately for each signed word choice and each derivative position, sum over **all internal color indices**. The resulting expression without $Y$ is linear in one external color. It is invariant under simultaneous rotation of that color and conjugation of every link. To see this, each continuing coefficient is a linear map on the previous color, intertwining these simultaneous rotations by (W11.4). The last singleton derivative contracts the final vector index with the variation color by summing over an orthonormal basis. Equation (W11.2) is covariant for this operation and the lattice potential kernels are scalar on color. This argument uses the full contraction even for a derivative on a previous map. Hence the expectation without $Y$ is an invariant linear functional on the three-dimensional rotation representation, identically zero. A single summand with fixed internal basis indices need not have this property.

For an earlier derivative at depth three take its constant part again. The remainder gains a factor $d$ by the area estimate with higher moments, retaining $H$ as in stopped13. In the remaining centered terms there are two vanishing factors, including a matched derivative when it occurs. Use (I14.3) if both sites have size at most $m^{.32}$. Otherwise the larger factor gains $m^{-.16}$ over its area estimate by the fourth norm in (I14.4)'s proof, since $\sqrt{s}+s/\sqrt T\lesssim s m^{-.16}$ at these sizes. This argument bounds all neighboring edges by the same increasing function evaluated at the enlarged size. Thus (C12.5) with the reserve of [mixed12](mixed12.md) after (M12.5) gives $\lesssim (m^3R/\lambda^3)m^{-.15}$ in total. All subsequent coefficient stops cost $\lesssim m^3 R^2/\lambda^4$ by the ordinary elimination in stopped13. The three exponents are at most $-.01,-.04,-.18$, respectively.

## Real cube stops

At the outer step and the first singleton use the signed cubic reduction in stopped13. At a cube based near $z$ it leaves a local cubic divided by $\lambda^2$ and an error $\lesssim s_z/\lambda^3$ in second norm, by the same telescoping with higher fixed moments. At the outer step this replacement costs $\lesssim m^3/\lambda^3$. At the first singleton, with earlier site $x$, it costs $\lesssim m^3R/\lambda^4$ by $\sum w s\lesssim m^3$ and $\sup K*s\lesssim R$.

Take aligned cells of size $U\asymp m^{.42}$ and changed-frame radius $D\asymp m^{.435}$ as in [wick13](wick13.md), rounded dyadically. For a product $J_z$ of three field components at bounded offsets lying together in one such cell,
$$
 |\mathbb E[Y J_z]|\lesssim m^{-.41},\qquad
 |\mathbb E[Y B_x J_z]|\lesssim
        (s_x/\lambda)m^{-.41}+H_x(z)/\lambda .
$$
In fact apply the single-step odd moment argument there to the triple and then to a singleton left by a direct contraction. All terms except a derivative on $B_x$ cost at most
$$
          \lesssim D^{-1}+D^2/\lambda+D/m^2+m^{.70}/\lambda
                     \lesssim m^{-.41}
$$
with the additional factor $s_x/\lambda$ when $B_x$ is present. This includes the changed-frame divergence $O(D/\lambda)$. The improved packet term follows from (I14.1), valid even with the random rotation at each path point, by summing each common descendant contribution before taking its norm. The corresponding second norm leaves room for the extra coefficient and remaining fields by Hölder. For the derivative of $B_x$ itself only the absolute bound $C H_x(z)$ is needed. Each original path or local edge insertion has generator norm at most the singleton kernel there, irrespective of the changed frame. A bounded shift of the singleton site only changes this upper bound by a constant.

The $H$ term costs $\lesssim m^3/\lambda^3$, because $\sum_z K(x-z)H_x(z)\lesssim 1$ by the path shell bound of mixed12. The other terms cost $\lesssim (m^3/\lambda^2)(1+d)m^{-.41}$. At sites $z$ within bounded distance of a side-$U$ seam use absolute moments. On such sites $\sum w(z)\lesssim m^3/U$ and $\sup_x\sum K(x-z)\lesssim 1+R/U$ by counting $O(b^3+b^4/U)$ sites in a ball of radius $b$ and summing shells. Thus seam exceptions cost $\lesssim (m^3/\lambda^2)(1+d)/U$. The real parts at depth two or later cost $\lesssim m^3R^2/\lambda^4$ by the ordinary estimates. All costs tend to zero.

The [rational checks](color14.py) include two failures when the color centering or the extra derivative charge is mishandled. No independent sample is used for $Z$. The subtraction uses a deterministic expectation in the same normalized law. Replacing one transport factor by an independent draw would erase the very product being estimated. The conclusions apply to these stops only, and do not give a physical mass bound.
