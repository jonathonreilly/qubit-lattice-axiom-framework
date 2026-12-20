# AD109a. Removing the extra bit by pricing the retained row

20 December 2026 UTC. Working argument on [AD109 (3)–(8)](array109.md), [RH108 §2](hole108.md) and the surface estimates there. Same pure isotropic Wilson SU(2) model, normalizations, order of limits and same-family status. Independent verification open.

## 1. Result and placement

Take $\beta$ sufficiently large, $n\ge C\beta^{1/4}$, $R=\lfloor\beta^{1/5}\rfloor$, $1\le m\le R/100$. Take any nonempty selection of $K$ closed cubes $b+[0,m]^3$ with $b$ on the grid of spacing $16m$, $16m\mid n$. Uniformly translate the whole list together. Retain only $S$, the row outside the deleted links, as in AD109. Neither a success bit nor neighboring rows are retained. The **spacing need not be $R$**. For one cube no divisibility is needed. There exist absolute $0<\alpha<1$ and $c,C>0$ such that, for $0<T\le c/m^2$ and all row tests,
$$
 \boxed{\quad
 \overline{E\operatorname{Var}(f\mid S)}
 \le C e^{C(\beta m^2T+Km^3)}d(f)+
       \frac{C K}{T}\Big(\frac mR\Big)^\alpha
                  (\|f\|^2+\beta^{5/4}d(f)).\quad}                 \tag{1}
$$
A translation character needs no average. This uses a possibly different $\alpha$ from BG107. The near-linear range in $K$ for fixed $m$ and $\log j\asymp\beta$ in AD109 (2) still needs its bit or tail premise.

For $aj\to D>0,\ a\downarrow0,\ an\to\infty$, $\beta\to\infty$ and $\liminf\log j/\beta>0$, the relative error vanishes on every fixed band $P\ge e^{-H/j}$ whenever
$$
                         K m^2(m/R)^\alpha=o(1).                 \tag{2}
$$
Indeed use $m^2T=\sqrt{K m^2(m/R)^\alpha}$, and $Km^3=o(\beta)$ follows since $m(R/m)^\alpha\le R$. In particular a single solid cube can grow as $\lfloor\beta^u\rfloor$ for any $0<u<\alpha/[5(2+\alpha)]$. Arbitrary normalized waits on that band are covered, and there is no uniform integrability requirement. The estimate applies to the slowest centered eigenmode in a spatial character even if its initial overlap is arbitrarily small. A mask contained in an allowed deletion costs no more by projection. Although the grid can have a positive deleted fraction, (2) does **not** permit so many holes on these physical scales.

## 2. Keeping the conditional exterior visible

Write $B,C_T,c_S$ as in AD109. Let $p=\Pr(C_T=1\mid S)$, $q=1-p$. Use $c_S$ when $p\ge1/2$ and zero otherwise. At $p\ge1/2$,
$$
 q|c_S|^2
 \le 4q E[|f|^2\mid S]+4E[C_T |f-c_S|^2\mid S].
$$
For $p<1/2$ the error of zero is at most $2q E[|f|^2\mid S]$. For $p\ge1/2$ the full squared error on bit failure is bounded by $2E[(1-C_T)|f|^2\mid S]+2q|c_S|^2$. The first term integrated and averaged costs at most $4\overline{E[|f|^2 B]}/T$, since failure implies $\Pr(B>T\mid X)>1/2$. This is at most $C Km^3(\|f\|^2+\beta^{5/4}d(f))/(\beta T)$ by AD109 (8). It is absorbed at the scale of (1) since $m^3/\beta\le(m/R)^\alpha$. Thus for gauge invariant $f$ it remains by AD109 (7) to charge $E[|f|^2 q]$. Since $q\le2E[B\mid S]/T$, the new estimate needed is
$$
       \overline{E[|f|^2 E(B\mid S)]}
       \le C K (m/R)^\alpha(\|f\|^2+\beta^{5/4}d(f)).             \tag{3}
$$
The inner conditional expectation is essential. A bound for $\overline{E[|f|^2 B]}$ alone would not suffice. For general tests project onto row invariants as in AD109.

## 3. Shells that miss all deleted links

Center a spacetime cube at one selected base $b$ in row zero. Use $H_l,Y_l$ from BG107 for full and surface action before multiplication by $\beta$. For integers $s\ge 8m$ with the radius-$2s$ cube embedded, take the radii $s<r\le2s$ satisfying
$$
                       {\rm dist}(r,16m\mathbb Z)>m .
$$
There are at least $c_1 s$ such integers. Each complete period of $16m$ discards $2m+1$ residues and a remaining interval discards at most $2m+1$. On a single cube without a grid one may instead use every radius. The equator of each such surface contains only retained links, since some signed coordinate is exactly $r$. There can be many other holes **inside**. They are free on the row and can be filled together.

Let $A_{2s}(S)$ be the minimum sum of squared distances from identity of retained spatial links of this row in the radius-$2s$ cube over common vertex gauges. Use one minimizing gauge at this scale, extended arbitrarily. The minimum is continuous for a fixed mask by compactness. Write $A(r)$ for the part on the equatorial surface, so $\sum_r A(r)\le A_{2s}$. For
$$
                         H^S_s=E[H_s\mid S]
$$
the following two inequalities hold, with $\theta<1$ absolute and any sufficiently small fixed $\delta>0$, at radii above a corresponding absolute threshold:
$$
 \begin{split}
 H^S_s&\le\theta H^S_{2s}+C(A_{2s}+s^4\log\beta/\beta),\\
 H^S_s&\le C_2\delta H^S_{2s}+C_\delta+C(A_{2s}+s^4\log\beta/\beta).
 \end{split}                                                       \tag{4}
$$
Here $C_2$ is independent of $\delta$.

Indeed fix the surface and exterior in addition to $S$. Temporarily replace the equatorial surface links by identity. The new surface action is $\le C(Y_r+A(r))$ by bounded incidence. The hemisphere gauge and taper of RH108 §2 fill the new surface with the entire interior row equal to identity at costs bounded respectively by
$$
 C r(Y_r+A(r)),\qquad C\delta r(Y_r+A(r))+C\delta^{-3}.
$$
Restore all retained row links including the equatorial ones, leaving the row holes free at their trial values. This costs at most twice the displayed bound plus $C A_{2s}$ by the plaquette chord inequality. This is an admissible competitor at the **original** pins. The gauge was a coordinate choice, and the exterior surfaces in the actual law are unchanged.

At most $C r^4$ free edges remain. A product of balls of radius $1/\beta$ around this competitor has Haar mass $\ge e^{-Cr^4\log\beta}$ and increases action by at most $Cr^4/\beta$. The Gibbs conditional expectation of $H_r$ is thus at most the trial cost plus $C r^4\log\beta/\beta$, by Jensen on $e^{\beta H_r}$ using probability Haar (surface constants cancel). Interior free edges have no incident face outside the closed cube. Average the inequalities over the allowed radii and the actual exterior given $S$. Use $\sum_rY_r\le H_{2s}-H_s$ and $\sum_r A(r)\le A_{2s}$ with the same minimizing gauge. Move the $H^S_s$ term to the left in the full inequality. This proves (4). There is no conditioning on a guessed low-action completion of the other holes.

## 4. Translation average and iteration

For each placement choose the coordinate-path tree gauge on the **actual full row** in the radius-$2s$ cube, starting at its lower corner and taking steps in coordinate order. For one edge compare its endpoint paths by moving the extra step past the suffix. At most $C s$ unit squares occur. Its squared chord in that gauge is bounded by $C s$ times their summed costs, by triangle and Cauchy. This candidate bounds the minimum on retained edges even though the tree used the missing edges. Apply the individual translated face estimate AD109 (8) to the prescribed squares of each strip. With $W=\|f\|^2+\beta^{5/4}d(f)$ one obtains
$$
                  \overline{E[|f|^2 A_{2s}]}\le C s^5 W/\beta.     \tag{5}
$$
No measurability of this candidate from $S$ is needed. The minimum it bounds is measurable from $S$.

Put $h_s=\overline{E[|f|^2 H^S_s]}$. Start at $s_0=C_3m$ for a large fixed integer $C_3$ above all thresholds, so the target cube, collar and touching temporal faces are covered. If $s_0>R$, use the same thin iteration starting at $s_0\le C_3R$ below, with constants enlarged. Otherwise let $l$ be the first dyadic multiple of $s_0$ at least $R$. In either case $l\asymp R$. Choose $\delta$ so $C_2\delta\le 2^{-24}$. Apply the thin recurrence starting at $l$ up to the first dyadic multiple at least $\beta^{1/4}$, enlarging the side constant in the statement. At step $i$ the terms besides the next $h$ cost at most $C W(1+2^{5i})$ by (5) and $l^4\log\beta/\beta=O(1)$. Their sum after the factors $2^{-24i}$ is bounded by $CW$. The terminal bound $C\beta W$ is multiplied by $O((l/\beta^{1/4})^{24})$, which is bounded even after the factor $\beta$. Thus $h_l\le C W$.

Increase $\theta$ if necessary so $\alpha=-\log_2\theta\in(0,1)$. In the full recurrence from $s_0$ to $l$, the errors are at most $C W[(s/l)^5+(s/l)^4]$ at scale $s$. The geometric sums give
$$
                         h_{s_0}\le C W(m/R)^\alpha .
$$
If $s_0>R$ take $l=s_0$ and absorb the fixed ratio. Summing over the $K$ bases gives (3), hence (1).

## 5. Pack a positive density inside a growing region

In the second term of (1) **replace $K(m/R)^\alpha$ by**
$$
                              \sum_a (L_a/R)^\alpha                 \tag{6}
$$
for any prescribed cover by spacetime cubes centered at grid bases in row zero, with $C_3m\le L_a\le R$, containing between them every face charged in $B$. The cover translates with the mask. Indeed $B\le\sum_a H_{L_a}$, and the same recurrence starts at $L_a$ even if it contains many deleted cubes. The equatorial avoidance and single-gauge estimate still hold. The comparison in AD109 §5 uses $m^2$ for every small cube, not the square of the covering radius. The separate weighted bit-failure term in §2 is absorbed with the cover as well. The disjoint cubes carry at least $cKm^3$ spatial faces in row zero, so $Km^3\le C\sum_a L_a^3$ and $Km^3/\beta\le C\sum_a(L_a/R)^\alpha$. The $Km^3$ in the first exponent remains. Thus (2) can be replaced by $m^2\sum_a(L_a/R)^\alpha=o(1)$ and $Km^3=o(\beta)$.

In particular fix $m$. Take all grid cubes with collars inside a single region of radius $L=o(R)$, $L\to\infty$, around a grid base. Include their temporal faces in the cover. This gives $K\asymp (L/m)^3$ with vanishing residual, a positive fraction **inside that region**. One can reach order $\beta^{3/5}/u^3$ cubes for any $u\to\infty$ with $u=o(\beta^{1/5})$, by choosing $L=\lfloor R/u\rfloor$. For growing $m$ keep the extra factor $m^2$ in the criterion. In this single-cluster corollary the grid and divisibility can both be omitted. Any locations with disjoint one-step collars strictly inside the radius-$L$ cube work, since every larger concentric shell then has intact equator. The size $L$ is microscopic in physical units on the stated running.

## 6. Decision and failure case

This removes the bit over (2) without requiring that different cavities have independent conditional laws on the single row. Neither (4) nor (5) counters a delocalized low-frequency mode. For example [BP109 (12)](bochner109.md) gives a size-independent simultaneous comparison even on a full checkerboard for a scalar field with collapsing physical rate. Next try to charge only the change of the conditional means at the steps where adjacent predictions actually differ. The cover price (6) still grows with the number of separated patches at radius $R$. [Small checks](exterior109.py) and [output](EXTERIOR109.txt) test the grid, path and recurrence counts. They do not establish the gauge estimates or a spectrum.
