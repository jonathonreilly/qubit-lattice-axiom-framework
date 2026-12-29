# FV260. Fluctuations at every intermediate Wilson seam

29 December 2026 UTC. Working proof for [PS259](seam259.md) and [TP260](paired260.md) on ordinary four-dimensional isotropic Wilson SU(2), probability Haar, both spatial half weights, time links integrated at ordinary endpoints. Keep the **same** outgoing links in both terms of the intermediate action. Put $V=s^3$, $a=1+b$, $d(z)=1+b\min(z,1-z)$ for $0\le z\le1$. Take $b\ge2$, $s\ge4$, $h\ge4$ even. With the notation $F,Y$ of PS259,
$$
 F''(z)=\operatorname{Var}_z Y\ \ge\ c V b^2/d(z)^2,\qquad
 \int_0^1\sqrt{F''(z)}\,dz\asymp\sqrt V\log a .                   \tag{1}
$$
The comparison constants are absolute, independent even of aspect. This yields a sharp improvement on equal-step stratification for independent draws, still without a bound of the required size on the **signed** integral. [Finite controls](fluctuation260.py) test the geometry and sampling algebra.

## 1. The rotations that survive conditioning

For $0\le z\le1/2$, call $P$ the strong wiring, $Q$ weak. Let $U$ be the sum of the weak plaquette half traces on the three changed terminal layers, $U_0$ the corresponding strong sum. Then $Y=b(U-U_0)$. Fix the strong coefficient $b(1-z)$ and all other terms, and vary **only** the weak coefficient $w$ in $\exp(wU)$, eventually setting $w=bz$.

Augment the field by independent Haar gauge transformations at the $3V$ vertices of the three changed incoming rows. Use the strong geometry to transform all links. One exact way to define the augmented law is to draw the underlying field with the weak term omitted, adjoin Haar rotations and weight by $\exp(wU)$ evaluated on the transformed field, then normalize. The transformed field has the required law by gauge invariance of the other terms. The strong sum is constant on each orbit.

The pairs of strong and weak destinations of the three changed terminal layers are $(1,2),(3,1),(2,3)$ in the four-run labels of PS259. For a spatial edge $u\to v$ and such a pair $(i,j)$ the transformed wrong face is the real quaternion part of
$$
       L_e T_v k_{i,v}^{-1} k_{j,v} X_{j,e}^{-1}
                k_{j,u}^{-1} k_{i,u} T_u^{-1},                       \tag{2}
$$
where $L_e$ is the lower link, $T$ the supplying time links, $X$ the first-row links and $k$ the new rotations. There is no lower-row transformation since $h\ge4$. In particular **each** vertex variable occurs in twelve terms. Holding all other variables fixed, their sum is $B_i\cdot k_i$ in four real coordinates, now indexing vertices by $i$. Each coefficient summand has norm one. Put $\rho_i=|B_i|\le12$.

Color the vertex variables with at most $37$ colors, separating those in any one term since each vertex has at most $12\cdot3$ neighbors. Conditional on the field before the transformations and on rotations off one color, the remaining rotations are independent. The conditional variance of $B_i\cdot k_i$ is at least $c\rho_i^2/(1+w\rho_i)^2$ by the single quaternion calculation of [MP259 §2](price259.md). In detail the coordinate $t$ along $B_i$ has density proportional to $\sqrt{1-t^2}e^{w\rho_i t}$, and $(1+w\rho_i)(1-t)$ places uniformly positive mass in each of $[1/8,1/4]$ and $[1/2,3/4]$ by the rescaling there. Zero field is trivial. Thus total variance, summed over colors, gives
$$
 \operatorname{Var}_w(U-U_0),\ \operatorname{Var}_w U
     \ \ge\ \frac{c}{(1+w)^2}\sum_i E_w\rho_i^2.                      \tag{3}
$$
The two variances are bounded separately. The second is the derivative of $E_w U$ with the strong coefficient fixed.

For $0\le w\le1$, condition also on everything outside the at most $36$ neighboring rotations of a fixed vertex. Their law has a uniform positive lower density against product Haar since at most $36\cdot12$ summands change, each in $[-1,1]$. Under that Haar law $E\rho_i^2=12$. For different incident spatial edges, flip the central sign on the opposite vertex in the same row as $i$ on just one edge. For two terms on the same spatial edge, flip the opposite vertex in the other row of the first pair, which is absent from the second. In both cases the cross inner product changes sign. Side at least four ensures distinct neighbors. Thus $\sum_i E_w\rho_i^2\ge c V$ throughout the first unit.

At $w=0$ the mean of $U$ is zero by a single gauge sign in each term separately. Integrating (3) for $U$ gives $E_w U\ge cV$ at $w=1$ and hence at all $w\ge1$ by monotonicity. Since $\sum_i B_i\cdot k_i=4U$, Cauchy on vertices and probability gives $\sum_i E_w\rho_i^2\ge cV$ here too. Return to the original interpolation, use (3) for $U-U_0$ and multiply by $b^2$. For the other half of the interval exchange the wirings. The destination pairs reverse, preserving every count. This proves the lower in (1).

## 2. An integrated upper and a sharp sampling cost

Use [PW260 (1)](power260.md) at just three points. The common Perron power cancels, giving
$$
 \int_0^1\min(z,1-z)F''(z)\,dz
       =F(0)+F(1)-2F(1/2)\le C V\log a.                              \tag{4}
$$
This uses integration by parts and $V\ge1$. Divide the first half into $[0,1/b]$ and successive doubled intervals from $1/b$ to $1/2$, stopping the last at $1/2$. Omit zero lengths and reflect on the other half. For these $J\asymp\log a$ intervals $I$, put $D_I=\int_I F''$. Away from the two end intervals their lengths are at most $\min(z,1-z)$ throughout each. At the ends use $|Y|\le18bV$. Thus
$$
       \sum_I |I| D_I\le C V\log a .
$$
Cauchy first on each interval and then on the list proves the upper in (1) **without** a restriction on $\log a/V$. Integrating the pointwise lower proves the reverse.

Consider any finite partition into $N$ strata, one uniform point per stratum and one exact independent normalized draw at that point. Sum the scores multiplied by their stratum lengths. The resulting estimator is unbiased for $\log p_h$. The law of total variance and Cauchy give
$$
 \operatorname{Var}(\widehat L)\ \ge\ \sum_{\rm strata} |I|\int_I F''
       \ \ge\ \frac1N\left(\int_0^1\sqrt{F''}\right)^2 .
$$
For the upper, subdivide each of the $J$ original intervals into $n$ equal pieces. As in [PS259 (2)](seam259.md), the contribution of that interval is at most $|I|D_I/n+(|I|D_I)^2/(4n^2)$ by monotonicity of $F'$ and the range bound on each piece. Summing and using (4), for $0<\delta\le1$ the optimal count for mean-square error at most $\delta^2$ in this class is
$$
                   N\asymp V\log^2(1+b)/\delta^2 .                    \tag{5}
$$
Take $n=\lceil C V\log a/\delta^2\rceil$ for a sufficiently large absolute constant. The price for the equal-step scheme was of order $bV/\delta^2$. No bound is asserted here for dependent pairings, control variates or the cost of generating an exact normalized draw. Independent product systems multiply both $F$ and $F''$ by the number of copies and multiply (5) by the same number for a fixed error on the **total** log. A shared draw would give a squared factor in the variance. As in PS259, freeze any coupling mesh before fresh independent validation.

**Decision.** The pointwise lower isolates a gauge contribution in the sampling experiment, invisible in the physical row spectrum. It persists regardless of a small endpoint heat. Retire equal-step sampling for this comparison at large coupling. For a proof pursue a signed bound using the common triple coefficients of [TP260 (2)](paired260.md) and the [dyadic comparison](supplemental260.md), with the full SW259 sweep. One nearly static sign still passes an isolated endpoint comparison. This is neither the required uniform overlap nor a solution of the mass gap. See the [source record](sources260.md).
