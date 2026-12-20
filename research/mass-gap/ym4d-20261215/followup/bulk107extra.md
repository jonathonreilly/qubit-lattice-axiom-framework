# BG107a. Joint tails with shrinking plaquette thresholds

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Working extension of [BG107 §§1–4](bulk107.md) on its ordinary isotropic Wilson law with the same pins, cubes and notation. Independent verification open. The exponent $a$ below is local to the tail estimate and is unrelated to lattice spacing.

### Exponential tails with no independent-shell assumption

The same fixed-boundary argument gives an exponential version of (1). For $x\ge0$,
$$
 \Pr\{H_m>C[(m/R)^\alpha(1+R^4/\beta)+x/\beta]\mid\text{pins}\}
                  \le 2e^{-x}.                                    \tag{8}
$$
Here $m^4/\beta$ is absorbed in the displayed term. We give the starting estimate as well, so only the **surface** part of CHM58 is needed.

For the full taper put $D_r=C rY_r$, and for a thin taper $L=\lfloor\delta r\rfloor$, $r\ge2/\delta$, put $D_r=C\delta r Y_r+C\delta^{-3}$ as in §3. In the latter the constants multiplying $\delta$ are absolute. In either case the same two partition bounds, including the surface term when passing from $H$ to $H_r$, give
$$
 E[e^{\beta H_r/2}\mid\text{outside}]\le e^{(\beta D_r+C r^4)/2}.
$$
Here $Y_r$ is absorbed since $\delta r\ge2$. For each choice set $U_r=(H_r-D_r-Cr^4/\beta)_+$. The inequality $e^{t_+}\le 1+e^t$ gives $E e^{\beta U_r/2}\le2$, also conditional on the distant pins. For $\bar U_n=n^{-1}\sum_{n<r\le2n}U_r$ the same bound follows by convexity. The variables need not be independent.

First we prove $E e^{\beta V_n/4}\le2$ for $V_n=(H_n-A(1+n^4/\beta))_+$ and an absolute $A$, with a pin-free radius $12n$. Use induction on $n$. For large $n$ cover all faces in the radius-$2n$ cube by at most $J$ cubes of radius $l=\lfloor n/100\rfloor$ centered inside it, where $J$ is absolute. A coordinate grid of mesh $l$ starting at the lower corner works by assigning the lower corner of each face to the preceding grid point in each coordinate. All radius-$12l$ enlargements are clear of pins. Averaging the thin bound gives pointwise
$$
 H_n\le C\delta\sum_{i=1}^J H_l^{(i)}+C\delta^{-3}+C n^4/\beta+\bar U_n .
$$
Use $\sum_{n<r\le2n} Y_r\le H_{2n}$ and repeat boxes to pad the list if needed. Choose $\tau=C\delta J\le1/4$, then $A$ large enough to absorb the deterministic terms and to cover all bounded sizes below the taper and grid thresholds by the crude face count. Thus $V_n\le (\tau/J)\sum_i V_l^{(i)}+\bar U_n$. Apply convexity with weights $\tau/J$ on the boxes and $1-\tau$ on $\bar U_n/(1-\tau)$. The former exponential moments are bounded by induction under the given pins, the latter by $1/[4(1-\tau)]\le1/2$. This proves the starting estimate.

Now average the full taper using $\sum_{m<r\le2m}Y_r\le H_{2m}-H_m$. Pointwise,
$$
 H_m\le \theta H_{2m}+C m^4/\beta+\bar U_m,
 \qquad 1/2<\theta<1 .
$$
Iterate to $l=2^k m\le R<2l$ and put $\alpha=-\log_2\theta$. The deterministic terms including $\theta^k A(1+l^4/\beta)$ sum to at most $C(m/R)^\alpha(1+R^4/\beta)$ by the geometric series. The remaining error $\theta^k V_l+\sum_{i<k}\theta^i\bar U_{2^i m}$ has exponential moment at argument $(1-\theta)\beta/4$ at most two by convexity, padding the geometric weights by a zero variable. This proves (8).

One can always stop earlier. Taking $R'=\min(R,\max(m,\lfloor\beta^{1/4}\rfloor))$ gives the alternative threshold
$$
 C[(m/R)^\alpha+(m^4/\beta)^{\alpha/4}+m^4/\beta+x/\beta].
$$
In particular, increasing the pin distance never forces a growing error. Obtaining just $m^4/\beta$ in place of the fractional term needs additional information. The scalar profile $H_n=(n^4/\beta)^{\alpha/4}$ satisfies the starting bound and $H_n=\theta H_{2n}$ yet exceeds every fixed multiple of $n^4/\beta$ as $n^4/\beta\to0$. This tests only the two scalar recursions.

For $0<u\le2$ one may therefore choose the pin buffer in (2) of order $A_u=\lceil(C/u)^{1/\alpha}\rceil$, and require $\beta\ge C A_u^4$. Take $m=1$, $R=A_u$ in (8), enlarging the constant in $A_u$ first. One face costs at most $2e^{-c\beta u}$ conditionally on all links beyond its radius-$12A_u$ neighborhood. The separated-cube argument in §3 gives $e^{-c'\beta u d/A_u^4}$ for $d$ specified faces with these enlarged buffers, absorbing the factor two. No division by a rare endpoint mass is needed.

### No loss in the number of defects for growing buffers

In fact, fix $0<a<\alpha$ and let $A$ be the first dyadic integer at least $(C_a/u)^{1/a}$, $0<u\le2$. If $\beta\ge A^4$ and every specified face has an embedded, pin-free neighborhood of radius $100A$, then
$$
     \Pr\{h_p\ge u\text{ on all }d\text{ specified faces}\mid\text{pins}\}
                     \le e^{-c_a\beta u d}.                      \tag{9}
$$
Only the buffer and coupling thresholds deteriorate. To see this, assign each face a vertex as its center. Select centers greedily at mutual maximum distances greater than $A$, assigning every center to a selected one within distance $A$. Color the selected centers so within a color all distances exceed $60A$. Boundedly many colors suffice by packing the disjoint radius-$\lfloor A/2\rfloor$ balls near any one center. Retain the color accounting for most assigned faces. The radius-$24A$ neighborhoods there are separated, so it suffices to prove the estimate for $b$ faces assigned to one center, uniformly conditioning on all links on and outside its radius-$24A$ cube.

The starting exponential moment for $H_{2A}$ at that center implies
$$
 \Pr\{H_{2A}>C_0,\ H_{2A}\ge ub\}\le 2e^{-c\beta u b}
$$
for sufficiently large constant $C_0$, since $(2A)^4/\beta\le16$. Every assigned face is in this cube. On $H_{2A}\le C_0$ every marked center $z$ whose face has cost at least $u$ admits a dyadic $1\le r\le A/8$ with
$$
                    \bar U_r(z)>\eta H_{8r}(z).
$$
Indeed choose $\eta>0$ so $\theta 2^a+\eta 8^a<1$. Otherwise downward induction from $A,A/2,A/4$ gives $H_r(z)\le C_1(r/A)^a$ all the way to $r=1$. Use the full taper recursion with $r^4/\beta\le(r/A)^4$, increasing $C_1$ to absorb this term by the strict margin. The top three cubes are inside the radius-$2A$ cube. Now $C_1 A^{-a}<u$ by the choice of $C_a$.

Choose one such radius per face. In decreasing order retain a witness if its closed radius-$2r$ cube is disjoint from all those already retained. A discarded center is within $4r$ of some retained center of radius parameter $r$, so its entire face lies in that retained center's radius-$8r$ cube. It follows that
$$
             \sum_{\rm retained}\bar U_r(z)>\eta u b .
$$
For each **fixed** choice of retained centers and radii the exponential moments at $\beta/2$ multiply to at most $2^b$ by conditioning off the interiors of the disjoint radius-$2r$ cubes. Each $\bar U_r$ uses only that cube and its surface. There is no independence assertion for the larger radius-$8r$ cubes. Union over at most $(2+\log_2 A)^b$ choices including omission. The cost is absorbed by $e^{-\eta\beta ub/2}$ upon increasing $C_a$, since $\beta u\ge A^4u\ge C_a A^{4-a}$. This also absorbs the first tail's prefactor. Multiplication across the separated chosen color proves (9), with a changed constant. The assertion is vacuous for an empty list. The centered cube count and packing apply also on periodic directions under the stated embedding condition.

### A band estimate and an arbitrary wait

Allow a different threshold $v_p\in[u,2]$ at every specified face. In the proof of (9) maximize the total assigned threshold over colors, and replace $ub$ in a cell by its sum of thresholds. Every assignment and exponential-moment overhead uses only the minimum $u$. This gives the right side $\exp(-c_a\beta\sum_p v_p)$. For a fixed list $J$ of $d$ such faces write $\gamma=c_a\beta/2$. Thus
$$
 E\left[\exp\left(\gamma\sum_{p\in J} h_p 1_{h_p\ge u}\right)
                 \ \middle|\ \text{pins}\right]
       \le(1+2 e^{-\gamma u})^d.                                   \tag{10}
$$
Indeed expand the product of $1+(e^{\gamma h_p}-1)1_{h_p\ge u}$. Each selected factor is the sum of $(e^{\gamma u}-1)1_{h_p\ge u}$ and the integral of $\gamma e^{\gamma v}1_{h_p\ge v}$ over $[u,2]$. Apply the joint estimate before summation. This is an exponential bound even for an adaptive subsum of the nonnegative costs within a prescribed $J$. Its right side must still pay for the original $d$.

For an application take infinite stationary time first at finite spatial side $n>202A+4$, and $P$ the true Perron transition on spatial rows. Suppose a row event $B$ has conditional probability at most $p_*$ at distance $l=101A+2$ from an arbitrary initial row by (9) or (10). Thus $P^l1_B\le p_*$. Self-adjointness, stationarity and Cauchy give, for every $f$,
$$
 \|1_B P^l f\|^2\le E[1_B P^l(|f|^2)]\le p_*\|f\|^2.
$$
In particular on the entire band $[e^{-H/j},1]$ its squared restriction norm for multiplication by $1_B$ is at most $p_* e^{2lH/j}$, by inverting only on the band. For arbitrary waits $w\ge l$ and nonzero output,
$$
 \frac{\|1_B P^w f\|^2}{\|P^w f\|^2}\le
 p_*\,\frac{\|P^{w-l}f\|^2}{\|P^w f\|^2}.                           \tag{11}
$$
If the initial norm is one and $M_j=\langle f,P^jf\rangle>0$, the ratio on the right is at most $M_j^{-2l/\min(j,2w)}$ by the decreasing increments of $-\log M_t$ as in [EX107](excursions107.md). For tiny surviving norms keep the actual ratio. Neither estimate divides by the mass of the bad event.

For example connect spatial faces by a shared vertex. A connected set of $d$ faces can be listed by at most $3 n^3 C^d$ walks, since the degree is bounded and the depth-first traversal of a spanning tree needs $2(d-1)$ steps. If $B$ is the occurrence of a connected set of $d$ faces all above threshold, take $p_*=\min(1,3n^3 C^d e^{-c_a\beta u d})$. Fix $\log n\le C_*\beta$, $u=\beta^{-\nu}$, $0<\nu<a/4$. For large $\beta$ the coupling threshold holds and $d=\lceil C' \beta^\nu\rceil$ with sufficiently large constant gives $p_*\le e^{-c\beta}$. For physical tests with $j$ times spacing converging to a positive length, spacing decreasing to zero, physical volume increasing without bound and $A=o(j)$, (11) excludes localization on these clusters uniformly in the bounded physical energy band, and for arbitrary late normalized waits with $M_j$ bounded below. The argument does not exclude a mode on smooth fields, an isolated defect below the threshold, or a collective variable spread across disjoint clusters. It imposes no law for the running of the coupling.

[Finite controls](extensions107x.py) and [output](EXTENSIONS107X.txt).
