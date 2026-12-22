# RC155i. Action tails after resampling a partially observed Wilson row

22 December 2026 UTC. OpenAI Codex. Working proof using [CF155i](fold155i.md) and [BG107a (8)](bulk107extra.md). This concerns the **second** completion under a pin on the **first**. Compare [AD109a (3)–(5)](exterior109.md), which needed a translation average and a spatial gauge error. No average over the sites or input states is used here.

## 1. Two copies and the allowed cuts

Use the ordinary stationary cylinder of [TP153i §1](tube153i.md). First draw the full path $A$. Read a record $S$ on row zero. Draw a fresh whole path $B$ from the stationary law given $S$, conditionally independent of $A$ given $S$. In the estimates one may now condition on $A_D$, an arbitrary spatial row at time $D$. In particular $B$ is **not** sampled with that pin. Throughout, the Wilson local action is $\beta H$, with the convention of CF.

The following class of records suffices. Pin specified raw spatial links. Partition the remaining links into disjoint groups. In a group of $k$ links use known left and right translations by functions of the pinned links, then retain the $k-1$ relative coordinates to the first translated link, all taken on the same side in that group. Singletons are allowed. There remains one common Haar coordinate per group before weighting. Changing it moves each link by precisely the chord of that change. One can also leave links wholly unobserved as separate singletons. In a local conditional integral retain all pins and replace one or more **whole** free coordinates. Product Haar is the reference, by invariance applied after fixing the raw pins. The slab specification given the rest then multiplies this reference by just the incident Wilson weights. This follows by disintegration on a finite time interval around the changes, with its end rows fixed.

For large $\beta$ set $R=\lceil8\beta^{1/4}\rceil$, $U=\lceil\beta^{1/3}\rceil$, $D=100U$. Assume side $s>300U$. Center cubes at sites $z$ of row zero. Write $H_n^B(z)$ for the unscaled action on the closed four-cube of radius $n$, and similarly for $A$ and for the boundary sums $Y_n$. Call $l$ admissible at $z$ if

* all edges of the equatorial rim are raw pins, and
* each group that meets the row disk off its rim lies wholly in the disk off its rim. Here the edges off the rim are those in the disk with at least one endpoint strictly inside the spatial cube.

Fix an integer $1\le m\le R$. For each center used require at least $b n$ admissible radii $n<l\le2n$ for every $n=2^i m<U$, with $b>0$ fixed. We allow larger $m$ to skip small scales. For a finite list $\mathcal Z$ let each spatial ball of radius $m$ meet at most $K_0$ centers, counting multiplicities. There are $0<a<1$, $c,C>0$ depending at most on $b,K_0$ and the cubical inputs such that, with $L=(R/m)^3$,
$$
 \boxed{\displaystyle
 E\left[\exp\!\left({c\beta\over L}\sum_{z\in\mathcal Z}H_m^B(z)\right)
                  \,\middle|\, A_D\right]
 \le \exp\!\left({C\beta\over L}(m/R)^a|\mathcal Z|\right).}          \tag{1}
$$
The same estimate holds with $B$ replaced by $A$ without any cut hypothesis. The conditional inequalities can be read almost surely, uniformly in the pin. A disk need not be determined by the retained links. Its values in the competitor will be those of the first path.

## 2. Relative exponential cost at one cut

Fix $A$, and condition in $B$ on the surface and outside the cube of admissible radius $l$, always keeping $S$. Every incident face of a free interior edge stays in the cube. CF applies with $A$ and this actual surface of $B$. Its trial row has precisely the required relative links, since each prescribed translation is fixed and no free group straddles the cut. Write $F_l$ for either right side of CF (1) or (2) including its constants.

With a sufficiently large absolute $C$ put
$$
 Z_l=\big[H_l^B-2 F_l-C(l^4+l^3\log\beta)/\beta\big]_+ .
$$
For either choice, at radii where it applies,
$$
                 E[e^{\beta Z_l/2}\mid A,\ B\text{ exterior}]\le2.     \tag{2}
$$
We give the dimension count since the entire disk can be retained. Gauge the strictly interior vertices away from time zero along vertical edges toward zero, fixing the surface and disk pointwise. Conditional on the forest variables the other free edges off the disk are still product Haar before weighting, by invariance. Gauge the trial by its own forest. Let $k$ be the number of remaining free edges off the disk and $p\le C l^3$ the number of common row coordinates. For a lower bound use chord caps of radius $\beta^{-1/2}$ in the $k+p$ variables. Their mass is at least $(c\beta^{-3/2})^{k+p}$. All original row links then change by at most this radius, even within a large group. By the squared triangle inequality the trial action becomes at most $2 F_l+C l^4/\beta$.

For the upper integral at $\beta/2$ keep $k$ independent Haar plaquettes conditional on the **entire** disk. In either half enumerate the free horizontal edges in order away from zero. Use the vertical face immediately toward zero, containing one new horizontal edge. Vertical links there are fixed by the forest or the surface. In the last layer the free vertical edges leading to the end face are assigned the vertical square toward the preceding spatial neighbor in the first direction, in increasing first coordinate. Its other vertical edge is known or on the side, and its horizontal edges are known. These are distinct new faces in both halves. For $l=1$ the last-layer rule still works. Successive changes of one Haar variable to a face product are triangular. Thus the upper integral is at most $(C\beta^{-3/2})^k$ by the one-link radial integral. The same bounds use $H_l$ including its fixed faces in both integrals. Divide, then use $e^{x_+}\le1+e^x$ to obtain (2). All comparisons use a feasible filling pointwise. No choice of a random gauge depending measurably on the pins is needed.

## 3. The two scale recursions

Take the arithmetic mean of the $Z_l$ over the admissible radii in $(n,2n]$, denoted by $V_n$ with the choice of taper understood. Surface sums at these radii charge disjoint squares outside the inner cube. In particular $\sum_l Y_l(B)\le H_{2n}^B-H_n^B$. The average of the first volume term costs at most $C H_{2n}^A$. Write $e_n=(n^4+n^3\log\beta)/\beta$. The full taper and moving the term in $H_n^B$ to the left give, pointwise,
$$
 H_n^B\le\theta H_{2n}^B+C(H_{2n}^A+e_n)+V_n,\qquad 0<\theta<1.    \tag{3}
$$
For $n\ge R$, use the thin taper for a fixed sufficiently small $\delta$ depending on $b$. It gives
$$
 H_n^B\le 2^{-24} H_{2n}^B+C(H_{2n}^A+e_n+1)+V_n.                 \tag{4}
$$
Indeed the coefficient before choice is at most $C_b\delta$. The additive constant absorbs the resulting $\delta^{-3}$. The thickness condition holds for all sufficiently large $\beta$.

Let $n_i=2^i m$, stop at the first $n_k\ge U$, and let $j$ be first with $n_j\ge R$. Put $w_i=\theta^{\min(i,j)}2^{-24(i-j)_+}$. Iteration uses (3) before $j$, then (4). The terminal term $Cw_k U^4$ is $O(\theta^j)$, since $U^4(R/U)^{24}=O(1)$ and $H_{n_k}^B\le C U^4$.

## 4. Summing many centers without independence of the two paths

For $n=n_i$, $i<k$, set $M_n=\max(L,(n/m)^3)$ and
$$
 d_n=\begin{cases}
        (n/R)^{\alpha},&n<R,\\
        (n/R)^4,&n\ge R,
      \end{cases}
$$
where $0<\alpha<1$ is from BG107a (8). For $X_n=H_{2n}^A$ or $V_n$, uniformly in $A_D$,
$$
 E\left[\exp\!\left({c_1\beta\over M_n}\sum_{\mathcal Z}X_n\right)
                    \,\middle|\,A_D\right]
 \le \exp\!\left({C_1\beta\over M_n} d_n|\mathcal Z|\right).          \tag{5}
$$
For $V_n$ color the centers in at most $C M_n$ colors so the radius-$2n$ cubes in each color have distance at least two. This follows by spatial packing at scale $m$. Given $A$, (2) holds even conditional on everything beyond the radius-$2n$ cube of $B$ including its surface, by the tower rule. Jensen averages over $l$. For several centers of one color the moments multiply as **bounds** by successively conditioning off the cubes. Each $V_n$ uses only $B$ in its cube and $A$ at the same center. The raw pins are fixed given $A$. Only the individual $l$ cuts have to be admissible. Independence across the radius-$2n$ cubes is unnecessary. Then average over $A$ given its pin. Use Hölder across colors. Here $\beta d_n$ is bounded below.

For $H_{2n}^A$ take buffer parameter $\max(R,2n)$ in BG107a (8). The resulting threshold is $C d_n$, including $R/2\le n<R$, and the needed neighborhood misses the pin. Its exponential tail gives the individual moment at $c_1\beta$. Color at distance $30\max(R,2n)+2$, using at most $C M_n$ colors. This pays for separation at scale $R$ even for $n\ll R$. Within a color apply BG107a conditional on the distant exterior, then Hölder across colors.

Finally $\sum_{i<k} w_i M_{n_i}\le C L$ and
$$
 \sum_{i<k}w_i(d_{n_i}+e_{n_i}+\mathbf1_{i\ge j})+w_k U^4
                      \le C (m/R)^a                                \tag{6}
$$
for any fixed $0<a<\min(\alpha,-\log_2\theta)$, reducing $a$ once if necessary. Indeed $e_n\le C n/R$ below $R$ and $e_n\le C(n/R)^4$ above it. The late geometric sum absorbs powers three and four. Apply conditional Hölder to the iterated sum using weights proportional to $w_i M_{n_i}$ for each random term, decreasing $c$ in (1). The logarithmic costs sum by (6), giving (1). For the first path alone apply the same coloring to BG107a at $m$. This proof never conditions the first path on its record when invoking the unpinned estimate.

No assertion is made about an arbitrary coarsening of $S$ or the supremum over its values. The bound transfers rare-event control through a second completion and a distant tilt. Neither a vacuum nor a spectral estimate for functions of $S$ itself follows.
