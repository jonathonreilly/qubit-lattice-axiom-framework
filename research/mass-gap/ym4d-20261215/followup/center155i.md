# TC155i. Excluding low energies after true conditional centering

22 December 2026 UTC. OpenAI Codex. Working proof of the unbuffered relative-link test in [OE154i §4](oneend154i.md) for the placements below. The inputs are [RC155i (1)](replica155i.md), the rotation estimate of [WL154i §§1–2](load154i.md) and the single-row density bounds of OE §3. In particular no independent review of the common geometric inputs is claimed.

## 1. Scope

Use the stationary Wilson row with law $\mu$, true normalized transition $P$ and $E=-\log P$ as in [TP153i §1](tube153i.md), with the null space assigned infinite energy. Use the two transverse squares per box, the dyadic transports, polar products $W_j$ and separated parallel boxes of [TU153i §1](uniform153i.md). Write $\mathbf W=(W_j)_{1\le j\le N}$. Retain on row zero

* every transverse link,
* all longitudinal links outside the two squares per box enlarged by a transverse margin $H$ along their $J$ sections, and
* **all** internal relative coordinates in the squares as in [TR153i §1](relative153i.md), either handedness per section.

Call the record $S$. The longitudinal halo links are free. One may omit some or all of the relative coordinates in each section, retaining any partition into relative groups as in RC. The common rotation throughout the square must preserve all its groups, so use one handedness throughout that section.

Take large $\beta$, dyadic $w\to\infty$, $w^4\le\beta$, $s\ge4(J+4w)$. Let $R,U,D,a$ be from RC, $m=4w$, and take
$$
 d=(m/R)^a,\quad H=\left\lfloor{w\over8\max(1,d\log(2w))}\right\rfloor,
 \quad r={J\over\beta w^2}\to0,\quad rH\to\infty,\quad\log(2N)=o(rH).
$$
Use the RC cut condition at the centers from WL §2, at time zero on the two anchor lines at positions $0,w,\ldots,\lfloor J/w\rfloor w$. It suffices to check the cuts **before** fixing $H$, using the maximum margin $w/8$. This determines $b$ and then $a$. The packing constant is absolute by box separation. These conditions include a single loop, and arrays at fixed positive packing fraction as follows.

For example, for a common transverse translation of anchor pairs $(0,0),(w,0)$ modulo $64w$ in each transverse direction, take $64w\mid s$ and the TU separation including margins. All unpinned coordinates lie within transverse maximum distance $3w$ of the grid of first anchors. For a center on either line, radii with distance $>4w$ from $64w\mathbb Z$ work. For $n=4w,8w,16w,32w$ there are at least $n/2$ such radii in $(n,2n]$ for large $w$, and for larger dyadic multiples count complete periods. For a longitudinal end cut only transverse edges are tangential at the end, and all longitudinal edges in one section use the same two longitudinal planes. A transverse cut misses entire free squares with margins. This verifies both RC requirements. For one loop use every $l>4w$ in the required range, with $U\ll J$. For fixed $\epsilon>0$ and $w\le\beta^{1/4-\epsilon}$ one eventually has $H=\lfloor w/8\rfloor$. At the dyadic floor of $\beta^{1/4}$ take for instance $J=\lfloor\beta^{4/3}\rfloor$ and any fitting polynomial count with the cuts.

For any fixed $0<\eta<3$ put $L_y=\mathbf1_{[0,y]}(E)$, $y=(3-\eta)r$. For sufficiently large sizes and **all** square-integrable $G=G(S,\mathbf W)$ in the true row law,
$$
 \boxed{\displaystyle
 \|L_y(G-E[G\mid S])\|_2
   \le e^{-c\eta^3rH}\|G-E[G\mid S]\|_2 .}                           \tag{1}
$$
Here and below $E[\cdot]$ denotes expectation. Equivalently, uniformly for all unit $v=L_y v$,
$$
 \|E[v\mid S,\mathbf W]-E[v\mid S]\|_2\le e^{-c\eta^3rH}.             \tag{2}
$$
These projections are nested, so taking adjoints gives the equivalence. Unlike the use of Haar subtraction alone, (2) involves no amplification of the prediction already in $S$.

## 2. The squared prediction on the same record

Set $q=\lfloor\rho H\rfloor$ for small fixed $\rho>0$. In either copy use the exterior $\mathcal F_q$ of WL including the TR relative configurations throughout the intervening rows. This contains $S$ and the future row at $q$. Use the same deterministic axes and additional relative data for the exterior even if some are omitted from $S$. Write $k$ for the conditional density of $\mathbf W$ given this exterior, and $k_S$ for the density given $S$, both against product probability Haar. Set
$$
                  T(k)=\int{(k-1)^2\over k}=\int k^{-1}-1 .
$$
In the two-path experiment of RC we claim, for $C=A,B$ denoting the copy,
$$
       E[T(k(\mathcal F_q^C))\mid A_D]
                 \le C_1 N e^{-2(3-C_2\sqrt\rho)rq}
                                +e^{-c_1 w^3 J} =:\Delta.           \tag{3}
$$
The pin in this statement is later than the slab. We will avoid paying time $D$ on its first term.

Indeed use the WL event $B_j$ defined by the conditional sum of **stopped** cube actions at the indicated centers exceeding $M d J/w$. Conditional Jensen and RC give for either copy and every nonempty list $I$ of distinct boxes
$$
             \Pr\left(\bigcap_{j\in I} B_j^C\ \middle|\ A_D\right)
                              \le e^{-c w^3 J |I|}.                 \tag{4}
$$
For $A$ the exterior contains $A_D$. For $B$ one uses the tower rule first with $A$ fixed. Given $A$, the law of $B$ is conditioned only on $S$, already in $\mathcal F_q^B$. Thus its conditional integral of the stopped action is unchanged. In each case replace the stopped action by the full nonnegative sum **after** Jensen. There are at most $C J|I|/w$ centers. In RC (1), $\beta d/(Lw)\ge c w^3$ since $d\ge m/R$, $R^4\asymp\beta$. Exponential Markov with $M$ sufficiently large proves (4).

On the complement of $B_j$, WL (2)–(3) and [TA153i (6)](array153i.md) give $\|k_j-1\|_\infty\le\delta=C_3 e^{-(3-C_4\sqrt\rho)rq}$. The term from the cube sum uses precisely $d H\log(2w)/w\le1/8$. On every exterior OE (6) gives $k_j\ge e^{-C_5/r}$. These are conditional on the original exterior in each path. The $k_j$ multiply there, since longitudinal links at different longitudinal steps share no plaquette and the transverse margins are separated. Therefore
$$
       T(k)\le (1+2\delta^2)^N-1+
          (1+2\delta^2)^N\sum_{\varnothing\ne I\subseteq[1,N]}
                e^{C_5|I|/r}\prod_{j\in I}\mathbf1_{B_j}.           \tag{5}
$$
Here $\int k_j^{-1}\le1+2\delta^2$ on a good exterior by the squared formula for $T$. Apply (4) to the **second** term. The binomial sum is at most $e^{-c_1 w^3 J}$ for sufficiently large sizes, since $1/r=o(H)$, $\log(2N)=o(rH)$ and $J\gg\beta w$. This proves (3).

Write $z=(P^{-q}v)(A_q)$, where the inverse is only on the band. Then $E[z\mid A_0]=v(A_0)$. For the first copy we have
$$
 E[|z|^2 T(k(\mathcal F_q^A))]
     \le e^{2qy}\big((1+2\delta^2)^N-1\big)+ e^{2Dy-c_1 w^3J}.       \tag{6}
$$
Keep $E|z|^2\le e^{2qy}$ on the deterministic term of (5). Every event in its sum depends only on the slab through time $q$ because its defining integral resamples only internal links with incident weights in the slab. Thus Jensen replaces $|z|^2$ there by $|(P^{-D}v)(A_D)|^2$ inside the expectation, by the Markov property. The far pin bound (4) applies.

Crucially the **same right side** bounds
$$
                  E[|E[v\mid S]|^2 T(k_S)].                        \tag{7}
$$
Indeed $|E[v\mid S]|^2\le E[|v(A_0)|^2\mid S]$ and convexity gives $T(k_S)\le E[T(k(\mathcal F_q^B))\mid S]$. Multiply these two nonnegative conditional bounds using the independent copies **given $S$**. The constant term in (5) now costs at most its actual value. On the remaining sum condition first on the whole $A$ path. Its conditional mean depends just on $S(A_0)$. Thus replace $|v(A_0)|^2$ by the conditional second moment of $(P^{-D}v)(A_D)$ given $A_0$, by Jensen. Restore the second-path indicators and apply (4) for $B$. This proves (7). Using (4) for $A$ alone at this step would wrongly couple the two factors to one completion.

## 3. Finish the operator estimate

Put $g=G-E[G\mid S]$, and let $h(S)=\int g(S,u)\,du$ be its Haar integral. At each cutoff the single-row lower bound makes this well defined in second norm. Pair $v$ with $g-h$ using $z$ in the first copy. At fixed exterior,
$$
     \left|\int g(S,u)(k(u)-1)\,du\right|
          \le E[|g|^2\mid\mathcal F_q]^{1/2}\sqrt{T(k)} .
$$
Cauchy after integration gives the square root of (6) times $\|g\|_2$. For the remaining pairing with $h$, true centering gives $h=\int g(S,u)(1-k_S(u))\,du$. Use the identical inequality with $k_S$ and then (7). Thus the total is bounded by twice the square root of the right side of (6) times $\|g\|_2$. Since $Dy=o(w^3J)$, take $\rho$ a sufficiently small absolute multiple of $\eta^2$ and use $\log(2N)=o(rH)$ to obtain (1).

The two conditional statements are about increments. At inverse spacing $J$, $Jr\to\infty$, so the window covers every fixed physical band on that calibration. Neither (1) nor (2) controls an invariant or a slow mode already predictable from $S$. No assertion is made about coarsenings mixing records arbitrarily, unaligned arrays without the cuts, the sum over all thermal states, or a continuum identification.
