# LT125. Simultaneous transport over long Wilson rectangles

21 December 2026 UTC. Same-family working argument. This extends [ST125](strip125.md) to multiple steps with the internal gauge links integrated. It bounds holonomy motion. It gives no upper on the common information of the two records.

## 1. Finite estimate

Use ST125's ordinary four-dimensional isotropic Wilson SU(2) torus at $\beta\ge1$, probability Haar, in a direction of even period $p$. Fix $k$ rectangles. Each has a row path of at most $b$ links swept across at most $d$ consecutive steps, $1\le d\le p$. Both side transports use the actual links in the transfer direction. The row path can bend. At each step no underlying row link occurs twice among the active paths, including within one path. The arcs may together cover the circle. Write $D_i$ for the chord from identity of the resulting closed path product. For $0<\eta\le2$,
$$
 \boxed{\ \Pr_{\rm ord}(D_i\ge\eta\ \text{for all }i)
 \le \exp\left[k\left(C+C b\eta+C\frac{d}{p}\log(2+\beta)
                           -c\frac{\beta\eta^2}{db}\right)\right].\ }     \tag{1}
$$
Here $c,C$ are absolute. In particular for $\eta\le1/b$ the additional cost beyond constants in the exponent per path is $O((d/p)\log(2+\beta))$. This does not replace the $d$ in the denominator of the gain by one. Applying the displacement triangle separately at each step would instead demand resolution $\eta/d$.

## 2. Removing only the necessary gauges

Let $\bar R$ have crossing kernel $K(x,y)=\exp(-\beta |x-y|^2/2)$ between the two row tuples, multiplied by the two spatial half-weights and divided by the actual top of the **physical** transfer. It is positive semidefinite by the Gaussian Fourier representation and commutes with row vertex gauges. The true normalized transfer is $R=\bar R P$ for the full gauge average $P$. At step $i$ let $P_i$ average independent gauges except that gauges at endpoints of the active row paths are fixed to identity. Denote their number of active paths by $j_i$. Use $P_i=P$ on an unused step.

First suppose there is a common unused step. The law of the closed path chords is unchanged by imposing these restrictions on the crossing gauges. Indeed fix arbitrary crossing links off the common blank step. Successive row gauge changes on the cut-open circle make all those links identity, preserving row Haar, all plaquette costs and closed path chords. The blank step still has full Haar by left and right invariance. Thus the integrated quantities are independent of the fixed links. In the partial average all active endpoint transports equal identity, so each chord is the distance between the two path products in their row frames. Also $\operatorname{Tr}\prod_i\bar R P_i=\operatorname{Tr}R^p$. This uses the blank step. It would be incorrect to erase the last holonomy for free.

There is a one-crossing comparison
$$
 \|\bar R P_i\|_p\ \le\
       \exp(C j_i\log(2+\beta)/p)\ \|R\|_p .                         \tag{2}
$$
To see this, its $p$th power before taking the bound is $\operatorname{Tr}[(\bar R P_i)\bar R^{p-1}]$ by commutation and idempotence. For fixed other gauges, restricting each of at most $2j_i$ omitted vertices to a Haar ball of radius $(2+\beta)^{-1}$ about identity costs at most $(C(2+\beta)^3)^{2j_i}$ in reciprocal mass. The log weight changes by at most $Cj_i$, by the six incident row edges per vertex and unit link lengths. Hence $\bar R P_i\le e^{Cj_i\log(2+\beta)}R$ entrywise. Integrate against the nonnegative kernel of $\bar R^{p-1}$. This pays only once per $p$th power.

## 3. One tilted step

For each rectangle prescribe a real unit vector $u$ in four quaternion coordinates and $F(x)=u\cdot P_n(x)$ where $P_n$ is its ordered row path product with inverse links conjugated. On step $i$ set $V_i=a\sum F$ over its active list with the same direction throughout each rectangle. For $0\le a\le c_1\beta/b$,
$$
 \|e^{V_i}\bar R e^{-V_i}P_i\|_p
 \le \exp[C j_i(a^2 b/\beta+a b^2/\beta)]\,\|\bar R P_i\|_p .        \tag{3}
$$

Use the notation $V=\sum |x_l-y_l|^2$ on one path and $d_l$ of ST125 §2. The expansion of $1-d_1^{-1}\cdots d_n^{-1}$ as a sum of imaginary parts gives
$$
 F(x)-F(y)\le \sum_{l=1}^n v(x)\cdot\operatorname{Im}d_l+nV,
 \qquad v(x)\cdot h = u\cdot(hP_n(x))\quad(h\text{ imaginary}).
$$
Indeed the ordered product of the inverses equals $P_n(y)P_n(x)^{-1}$, and the real and higher-order terms cost at most $nV/2$ by ST125. Thus $|v(x)|\le1$. This choice retains the direction of the *same* scalar endpoint difference on every step.

On marked coordinates let $\beta'=\beta-4ab$, $t=a/\beta'$, leaving all others at $\beta$. Use the shift
$$
 (Tx)_l=\exp(-t\operatorname{Ad}_{P_{l-1}(x)}^{-1}v(x))x_l
$$
on each active path and on no other coordinates. Call the new Gaussian $K'$. For $|v|\le1$ the expansion of this exponential at zero has norm error at most $t^2/2$ after the linear term. Thus, per path, the log ratio of the shifted to the original Gaussian is bounded below by
$$
 (\beta-\beta')V/2+a\sum_l v(x)\cdot\operatorname{Im}d_l
      -n\beta't^2/2 \ \ge\ a(F(x)-F(y))-C a^2 b/\beta .
$$
Consequently the tilted kernel is bounded entrywise by the shifted one times $e^{Cj_i a^2 b/\beta}$, also after gauge averaging. The potentials commute with $P_i$. The shift is equivariant for these same gauges because the start and end are fixed, and the prefix transforms only by the inverse gauge at its current vertex. The unshifted and shifted row tuple transforms are taken in the original link orientation after undoing any conjugations.

Let $M$ be multiplication by the spatial half-weight divided by the square root of the physical Perron value. Factor the shifted kernel with those weights as $U_T U_1^*$ by Gaussian Fourier integration, so $U_T U_T^*$ has kernel $M(x)K'(Tx,Ty)M(y)$ and $U_1 U_1^*$ uses no shifts. The mixed operator commutes with $P_i$ by equivariance and gauge-invariant distances, so its right projection is its compression. Schatten Hölder bounds that norm by
$$
 \|P_i U_T U_T^* P_i\|_p^{1/2}
 \|P_i U_1 U_1^* P_i\|_p^{1/2}.
$$
All kernel comparisons by entries here are on nonnegative kernels, including after averaging. They bound even Schatten norms by expanding $\operatorname{Tr}(B^*B)^{p/2}$, without requiring the tilted kernel to be symmetric.

On each path $|Tx-Ty|_{\rm path}\ge (1-3bt)|x-y|_{\rm path}$. The extra $bt$ beyond ST125 comes from $|v(x)-v(y)|\le\sqrt b\,|x-y|_{\rm path}$ repeated on at most $b$ links. The exponential of imaginary quaternions is 1-Lipschitz in chord distance by integrating its derivative. Both square kernels before compression are therefore entrywise bounded by the unshifted one at parameter $\beta'(1-3bt)^2$ on the marked coordinates. In positive operator order this last kernel with weights is at most $\exp(C j_i a b^2/\beta)\bar R$, by comparison of Gaussian densities in at most $4bj_i$ real frequency coordinates. Take $c_1$ small enough that all ratios are bounded away from zero. Compression preserves the order. Monotonicity of eigenvalues on positive operators and (2) give (3), with the factor of (2) only charged when comparing to $R$.

## 4. The common trace

Multiply the tilted kernels in circle order. The observed exponent on each path telescopes from its first row to its last since its direction never changes and its endpoints are fixed in every intervening gauge average. Hölder, (2)–(3) and $\sum j_i\le kd$ bound the moment divided by the actual trace by
$$
 \exp\{Ckd(a^2 b/\beta+a b^2/\beta+\log(2+\beta)/p)\}.
$$
For each large chord one of eight signed coordinate directions gives an endpoint difference at least $\eta/2$. Sum over $8^k$ choices and use $a=c_2\beta\eta/(db)$ for a sufficiently small fixed $c_2$. This proves (1) with a common unused step.

In general split each arc longer than $p/2$ into two pieces of length at most $p/2$. The chord for the whole arc is at most the sum for its pieces by isometry of the endpoint transports. On the event in (1), select one piece per path with chord at least $\eta/2$, costing at most $2^k$ choices. For each fixed choice take a step meeting the fewest selected pieces. By averaging it meets at most $k/2$. Discard those tests and use the common unused step estimate on the remaining pieces, retaining at least $k/2$ and increasing absolute constants in (1). This also covers full turns. The cut depends on the assignment, with no union cost in $p$.

For the [NW124](neutral124.md) neutral law on a single seam-free band fitting in a half-circle, apply its (2) once to the entire event. For replicas sharing one record, Cauchy on each assignment as in ST125 still applies to the marginal joint bounds. If $d$ is a fixed fraction of the actual period $p$, a sufficient condition for inverse powers of $\beta$ per simultaneous path at $\eta\le1/b$ is $\beta\eta^2/(db)\ge C_A\log(2+\beta)$. For $d\asymp m\log S$ and $\eta$ of order $b^{-2}$ this demands $\beta\gtrsim m b^5\log S\log(2+\beta)$. [MP112 (2)](match112.md) does not give it. At allowed logarithmic running even a fixed path length is beyond this use of (1). Small motion would also be consistent with static information. Retire pointwise accumulation as a sufficient route to heat unless paired with a separate bound on the weight of common signals. [Finite diagnostics](transport125.py) check the direction, omitted vertices and multiple time steps. No thermal upper, arbitrary-wait contraction or matching claim follows.
