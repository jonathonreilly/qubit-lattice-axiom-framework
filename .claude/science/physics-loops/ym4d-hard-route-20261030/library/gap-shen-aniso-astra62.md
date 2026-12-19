# Repo search

Row 2106, author research at `8a2a9e4e2`. No target-specific prior file. The arXiv number, title, “semi-strong” (in the title) and “replica switching” gave no hit on `origin/main` (`8b11ae2bb95e`), `pr/10114`, `pr/10133`, `pr/10134` or `pr/10141`. Paired orientations, tree integration, two-replica connections, weak-plaquette chains and mixed-plaquette marks gave these related hits.

- Main's `research/mass-gap/library/prior/gap-fullread-2.md` gives Piazza–Shen's volume-uniform 2D periodic log-Sobolev inequality. In `docs/GAUGE_WILSON_FULL_CUBE_PHYSICAL_TRANSFER_GEOMETRY_BOUNDED_THEOREM_NOTE_2026-09-07.md`, seven $SU(3)$ tree integrals equal one. On all five refs `docs/GAUGE_VACUUM_PLAQUETTE_TRANSFER_OPERATOR_CHARACTER_RECURRENCE_NOTE.md` marks a kernel factor by source differentiation. None bounds a replica mark.
- Under `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/` on PRs 10114 and 10133, `COVARIANT_SOFT_BACKGROUND_ASTRA.md` (CB4) leaves $3L^4+1$ free links per block. `MASS_GAP_LOCAL_BLOCK_ASTRA.md` (5)–(11) gives a positive one-step loop correlation at each $\beta>0$. [Prior search](prior/repo-search-2026-11-08.md)
- Row 2104 identifies Shen's theorem. Row 2080 already bounds $k$ mixed marks by $(1-e^{-4v})^k$, uses $2^{27}(1-e^{-4v})<1$, and bounds the full cubic defect in (3) for $0\le v\le2^{-30}$, $D\ge64$, $q\ge2$, $z_h\le1/16$ in that row's notation. Its isotropic integral (9) is open. Row 2072 (9) gives $\Phi_\gamma(4n;256)\le1/8+2^{-55}$ for $H_\gamma(n)\le1/8$, $n\gamma\le2^{-19}$, with (13)–(15) at larger sides. A related incidence-path sum fails at isotropy. [2104](gap-neutral-lit-luna.md) · [2080](gap-phi-engine-astra62.md) · [2072](gap-exit-astra62.md) · [Cut covariance](gap-band-cut-covariance-astra62.md)
- Rows 2096–2097, checked in 2099 and 2101, give a sum below $31/200$ on one electric cut at $4/5$. We reuse their link averaging. Row 2076 restricts stiffness to nonsinglets. Rows 2098, 2100 and 2102 locate the neutral return, vacuum subtraction and conditional electric failure. [2097](gap-ecut-rank-astra62.md) · [2076, §0b S2](gap-crux-skeleton-combined.md) · [2098](gap-ecut-time-astra62.md) · [2100](gap-neutral-seed-astra62.md) · [2102](gap-ecut-multicut-astra62.md)
- The [outline index](sa-index/README.md), chunk files and [obligations](sa-index/obligations.md) give no switching criterion. Ethan Sussman and Levent Alpoge, with Claude and Codex, give polynomial clustering with spectrum down to zero in `YM4_sketch_500.tex` 588–599. Their `theorem_0_complete_account_raw_III.tex` 108223–108269 gives reflected decay under a cumulant or spectral hypothesis (supplied revision `31a47c543775`). Balaban's papers supply renormalization group inputs elsewhere. No competing owner was found. [Balaban sources](lit-balaban.md) · [Open registry](open-registry.md)

## Falsifier fixed before calculation

Use the lane's $\beta$ multiplying $X=\operatorname{Re}\operatorname{Tr}U_p/2$. Shen's parameter $t=N^2\beta_r$ equals this $\beta$ for $SU(2)$. In particular $\beta=1/2$ here means $\beta_r=1/8$ in (1.1). Pair 12 and 34. Test his actual event $S\subseteq R$ from (2.4), first for one mixed square $S=\{r\}$ with free edges. Also test the free unit four-cell if a box must have positive extent in all four axes. Use $\beta=1/4,2/5,1/2$, in that order.

The all-box test requires $\mathbb P(S\subseteq R)\le q^{|S|}$ for all prescribed mixed $S$. If $D$ bounds the exponential growth of chains counted in §§4–5, the printed rate requires $Dq\le1/2$. Any positive rate from the same geometric sum requires $Dq<1$. Test both the printed constant and a sharpened count. For a check independent of upper-count slack use the growth of directed chains of mixed squares in a single plane. A rigorous lower bound on the singleton probability above the requisite $q$ is a failure. A loose upper bound above $q$ is inconclusive. Stop the isotropic attack on failure at $1/2$.

For the endpoint report, fix the following sharpening now. Count rooted face sets by a plane tree, and count translations by the side lengths of the two box shapes. For the joint mark law, use eight classes (four mixed orientations and two transverse parities) and integrate a single link of each selected face. Give the last coupling of these estimates and the last coupling of the exact one-square test separately.

## What Shen proves

**CITED.** Hao Shen, arXiv:2611.39042v1, §§1–7, pp. 1–21. The full PDF was read through arXiv. Its text was saved in a fresh scratch directory after the shell download failed at DNS. Shen specifies a “finite rectangular box” with “free boundary conditions.” Write $w_p=\operatorname{Tr}U_p/N$, $W_p=Nw_p$, and let $d(p,p')$ be the minimum vertex-to-vertex $\ell^1$ distance. The covariance conjugates its second argument. Each square occurs once. Its Wilson factor is $\exp(t_p\operatorname{Re}w_p)$, $t_p=N^2\beta_p$. Theorem 1.2 states, “The estimate is uniform in $\Lambda$ and all the couplings”. [Shen, version 1](https://arxiv.org/pdf/2611.39042v1#page=1)

| Theorem | Hypothesis and conclusion |
|---|---|
| 1.1 | $d=3$, $N\ge2$, all couplings nonnegative, $\beta_{12}<\infty$, $\max(t_{13},t_{23})\le b_*$. For all $p,p'$ and all free rectangles, $\lvert\operatorname{Cov}(W_p,W_{p'})\rvert\le CN^2\,2^{-d(p,p')/2}$ with absolute $b_*,C>0$. |
| 1.2 | $d\ge4$, $N\ge2$. After a permutation, the $\lfloor d/2\rfloor$ couplings $\beta_{2a-1,2a}$ can be any finite nonnegative values. Each remaining $t_r\le b_*(d)$. The same inequality holds with $C_d$. The constants depend only on dimension. In both theorems one may conjugate one trace or take the real part of each. |
| 1.3 | $d=3$. For a minimum vertex $(i,j,k)$ use $\beta_A$ on 12, $\beta_B$ on 13 for $i$ even and $\beta_b$ otherwise, $\beta_C$ on 23 for $j+k$ even and $\beta_c$ otherwise. For finite nonnegative couplings, $N\ge2$ and $N^2\max(\beta_b,\beta_c)\le\delta$, the bound is $CN^2 e^{-m d(p,p')}$ for absolute $\delta,C,m>0$, with the same trace variants. Exhaustions have a common local limit satisfying the bound. |
| 6.1 | Under 1.1 or 1.2 at fixed couplings and $N$, there is a unique DLR Gibbs measure. On every rectangular exhaustion the finite-edge marginals converge in total variation, for free boundary and uniformly over fixed exterior data. The limiting covariance obeys the corresponding bound with the same constants. |

**CITED.** Shen draws two independent Wilson fields. Conditional on them he marks mixed face $r$ independently with probability $1-\exp[-t_r(2+X_r^1+X_r^2)]$. Equation (2.4) bounds this by $q=1-e^{-4\max_{r\,\mathrm{mixed}} t_r}$ and gives $\mathbb P(S\subseteq R)\le q^{|S|}$. Conditional on the marks, the paired planes have disjoint edge sets. The exterior dual-tree integral (3.2) gives a scalar for each replica. These scalars cancel. Intersect coordinate hulls of the vertex-connected components of $R\cup\{p,p'\}$. Switching on a disconnected component gives $\lvert\operatorname{Cov}(w_p,w_{p'})\rvert\le2\mathbb P(p\leftrightarrow p')$ with no smallness condition. [Shen, §§2–3 and 5](https://arxiv.org/pdf/2611.39042v1#page=5)

For a chain containing $\ell$ faces, $d(p,p')\le2\ell$ and at least $\ell-2$ specified faces are marked. Its probability is at most $q^{\ell-2}$. Put $B=\binom d2$. Shen uses
$$
 D_d=2(16B)^2(3^d B)^2,\qquad q_*=(2D_d)^{-1},\qquad
 b_*(d)=-\tfrac14\log(1-q_*),\qquad C_d=4q_*^{-2}.
$$
The factors come from ordered compositions, the depth-first walk on faces, and translations of the next anchor. In three dimensions $D_3=2\cdot48^2\cdot81^2$. In four, $D_4=2\cdot96^2\cdot486^2$. The condition $D_d q\le1/2$ gives the geometric tail in (4.2). The printed isotropic Wilson endpoint is exactly $b_*(4)$ in lane units. Section 6 uses the same $D_d q_* =1/2$ for the boundary chain in (6.4). For an observable supported on edges in the boundaries of the faces of a connected set $K$, (6.4) bounds the change of its mean by $2\lVert F\rVert_\infty[c_d L^d(1-\delta_0)^L+q_*^{-|K|}\sum_{\ell\ge L/4}2^{-\ell}]$. Here $c_d$ bounds the number of layer components in units of $L^d$, and $\delta_0=e^{-4\max_a t_{2a-1,2a}}>0$ at fixed paired couplings. Section 7 instead uses (7.1), a dimension-three count $D^\ell$ with an unspecified absolute $D$, span at most $15\ell$, and $1-e^{-4\delta}\le1/(2D)$. The same sum permits $m=(\log 2)/15$. Ring integration (7.2)–(7.3) needs no smallness of $\beta_A,\beta_B,\beta_C$. [Shen, §§4–7](https://arxiv.org/pdf/2611.39042v1#page=10)

## Smallest-box result

**PROVED.** Let $r$ be the 13 square in the free rectangle with vertex counts $(2,1,2,1)$. This is the smallest support of a mark in (2.4). With $X=\operatorname{Tr}U/2$ define
$$
 F(t)=\int_{SU(2)} e^{tX}\,dH
     =\sum_{k\ge0}\frac{(t^2/4)^k}{k!(k+1)!}.
$$
The product of three fixed links and one Haar link is Haar. In one replica $X$ thus has density proportional to $e^{\beta X}$ times its Haar law. Under Haar, $X$ is the first coordinate of the uniform unit three-sphere. Its density is $2\sqrt{1-x^2}/\pi$ on $[-1,1]$. Integration by parts gives $m_{2k}/m_{2k-2}=(2k-1)/(2k+2)$ for its even moments, with $m_0=1$. Expansion of the exponential gives $F$ above. Erasing the Wilson factor in both replicas gives the **exact** singleton probability
$$
 p_1(\beta)=\mathbb P(r\in R)=1-\frac{e^{-2\beta}}{F(\beta)^2}. \tag{1}
$$
This tests the joint-mark estimate used *before* summing paths. It needs no pair of observed faces.

**PROVED.** The obstruction also holds on $[0,1]^4\cap\mathbb Z^4$, with all 24 faces at the stated coupling. Write $Z_{-r}$ for its partition function with only $r$ erased. The exact mark law gives $p_4=1-e^{-2\beta}(Z_{-r}/Z)^2$. The one-square Haar factor bounds this probability from below. One link of the four-cell also bounds it from above.
$$
 p_1(\beta)\ \le\ p_4(\beta)\ \le 1-e^{-2\beta}\left(\frac{F(2\beta)}{F(3\beta)}\right)^2. \tag{2}
$$

For the lower bound slice the four-cell perpendicular to one direction of $r$. Gauge the links across the two slices to the identity. Their endpoints form disjoint pairs. With the crossing links fixed this gauge change is a left or right Haar translation on each slice link, so integration over the crossing links gives one. The two three-cube slices have identical positive weights $a(u),a(v)$. Identify each $SU(2)$ link with a real unit quaternion. For corresponding slice links $u_e,v_e$ the crossing face has normalized trace $u_e\cdot v_e$. The kernel $K(u,v)=e^{\beta u\cdot v}$ is the inner product of the tensors $h(u)=\bigoplus_{j\ge0}\sqrt{\beta^j/j!}\,u^{\otimes j}$ and $h(v)$. The mean $\bar h=\int h\,dH$ has $\langle h(u),\bar h\rangle=\|\bar h\|^2=F(\beta)$. Thus $K-F(\beta)$ is also an inner product, of $h-\bar h$. In $Z-F(\beta)Z_{-r}$ use this centered kernel at $r$ and the original kernel on each other crossing face. The product is a tensor inner product. Integrating against the two identical slice weights gives a squared norm. This proves $Z/Z_{-r}\ge F(\beta)$.

For the upper bound condition a Wilson replica on every link but one edge of $r$. This edge belongs to three faces. Let $u$ be its unit staple from $r$ and $s$ the sum of the other two staples, oriented so the action uses their quaternion dot products. Integrating out the edge gives the conditional mean of $e^{-\beta X_r}$ as $F(\beta |s|)/F(\beta |s+u|)$. The function $\log F$ is convex (its second derivative is a variance), and $F$ increases on the positive axis. Since $|s|\le2$, this mean is at least $F(2\beta)/F(3\beta)$. Average in each independent replica to obtain (2).

| Lane $\beta$ | Actual one-square probability from (1) | Hand lower bound, also for the full four-cell |
|---|---|---|
| $1/4$ | $1-e^{-1/2}/F(1/4)^2$ | $>5/13>1/3$ |
| $2/5$ | $1-e^{-4/5}/F(2/5)^2$ | $>28/53>1/2$ |
| $1/2$ | $1-e^{-1}/F(1/2)^2$ | $>3/5>1/2$ |

The last column follows directly from $F\ge1$ and $e^x>1+x+x^2/2$ for $x>0$. At the three arguments $x=2\beta$ this polynomial is $13/8$, $53/25$ and $5/2$.

**PROVED.** There is a lower bound on *any* constant $D$ in Shen's count, even allowing a fixed prefactor. In a 13 plane start at one square. Let the lower vertex of the next square advance by one in direction 1 and by $-1,0$ or $1$ in direction 3. Each new square shares a vertex with its predecessor. There are $3^{\ell-1}$ different sets of $\ell$ squares, recovered from their ordered columns. They are admissible one-component chains. One can prescribe just the internal squares as marks and choose the first and last as observations. The event of exactly those marks has positive probability at finite $\beta>0$. Even with a fixed last square some endpoint receives at least $3^{\ell-1}/(2\ell-1)$ chains. All fit in free boxes of increasing size, including boxes of positive extent in every direction. Taking $\ell$-th roots gives $D\ge3$. Thus $Dq\le1/2$ requires $q\le1/6$, and $Dq<1$ requires $q<1/3$. Equation (1), or (2), violates both tests at **each** requested coupling. This uses a lower bound on the actual mark probability. Changing its upper estimate or improving the upper count cannot rescue the prescribed-set geometric sum at $1/2$.

## Where the sharpened sum stops

**PROVED.** The number of candidate chains of total size $\ell$ from a fixed observed square is at most $1554^{\ell-1}$, uniformly in the box. The count allows all six face orientations, including the two observations.

1. Each vertex belongs to at most 24 squares. At the four vertices of one square the incidence count is at most 96, by embedding in the infinite lattice. There, remove the four counts of the square itself. At each of its four edges five other squares were counted twice. Thus the number of distinct neighbours is at most 72. A rooted connected set of $s$ squares has a spanning tree. Order the children by a fixed lattice order. There are at most $4^{s-1}$ plane tree shapes, each encoded by a traversal of $2(s-1)$ up or down steps, and each new node has at most 72 positions. With the root located and oriented there are at most $288^{s-1}$ possible sets.
2. Fix the shapes of consecutive components, with sizes $s,u$ and coordinate spans $a_i,b_i$. The number of integral translations for which their closed boxes intersect is at most $\prod_{i=1}^4(1+a_i+b_i)$. The sum of the spans of a connected set is at most twice its size. The product of four positive integers of fixed sum is largest when the entries differ by at most one, as is seen by moving one unit from a larger entry to a smaller one. At $s+u=2$ the maximum for total sum at most $4+2(s+u)$ is 16. Each extra unit of sum raises the maximum by at most $3/2$, since the smallest entry of an extremizer is then at least two. There are six choices for the orientation of the next anchor. Hence a transition costs at most $96(9/4)^{s+u-2}$.
3. For $k$ components, each $s_i-1$ occurs in at most two transition exponents. The contribution for fixed sizes is at most $96^{k-1}[288(9/4)^2]^{\ell-k}=96^{k-1}1458^{\ell-k}$. Sum over the $\binom{\ell-1}{k-1}$ ordered compositions and then over $k$. This gives the asserted count.

**PROVED.** Write $\mu_h(dx)=e^{hx}\,\mu_0(dx)/F(h)$ for the tilted Haar coordinate law above. With $X,Y$ independent under $\mu_{6t}$, put
$$
 q_8(t)=\left(\mathbb E_{(X,Y)\sim\mu_{6t}^{\otimes2}}
             \big[(1-e^{-t(2+X+Y)})^8\big]\right)^{1/8}.                       \tag{3}
$$
For every finite free box, at all six couplings equal to $t$ in lane units,
$$
             \mathbb P(S\subseteq R)\le q_8(t)^{|S|}.
$$

To see this, use the conditional-link integration of row 2097 on the mark itself. Write each mixed orientation as $ij$, $i\in\{1,2\}$, $j\in\{3,4\}$. For a square with lower vertex $x$, choose its positive $i$ edge at $x$. Its class is $(ij,\sum_{h\ne i}x_h\bmod2)$. Within a class the chosen edges are distinct. No action face contains two of them, since the two parallel $i$ edges of a face have opposite transverse parities. Condition on the other links in both replicas. The chosen links are independent. In each replica a chosen quaternion has density proportional to $e^{v\cdot g}$ with $|v|\le6t$, the sum of the at most six staples. The normalized trace of its selected square is $u\cdot g$ for a fixed unit vector $u$.

Given $|v|$, the upper tail of $u\cdot g$ is largest for $v$ parallel to $u$ in the same direction. Indeed each superlevel set of the tilt is a spherical cap. Its intersection with a cap about $u$ has measure at most the smaller cap measure, attained when their centres agree. Integrate the superlevels and divide by $F(|v|)$. Increasing the aligned tilt increases every upper tail, since the likelihood ratio is increasing in the coordinate. This last fact follows from the nonnegative covariance of two increasing functions of one variable, obtained by taking two independent copies. Thus the conditional eighth moment of one mark probability is bounded by (3) to the eighth power. It is increasing in both replica coordinates. In the product of mark probabilities apply Hölder with exponent eight to the eight classes. Within each class the conditional eighth moments multiply. This gives the stated bound, with the original Wilson law in the expectation. The mark already has a positive, gauge-invariant scalar part on one square. The spin projection used for an electric insertion in row 2097 cannot remove that part.

**PROVED.** For $0<\tau<1$, denote by $b_8(\tau)$ the unique positive root of equation (4).
$$
 \sum_{j=0}^{8}(-1)^j\binom8j e^{-2jt}F((6-j)t)^2
            =\tau^8 F(6t)^2.                                            \tag{4}
$$
This is the binomial expansion of (3). The mark probability increases strictly with $t$ at fixed coordinates except at $X=Y=-1$, a null set. The tilted laws also increase in stochastic order. Continuity follows by integration on a compact set. At zero $q_8=0$, and it tends to one since even the untilted expectation tends to one. These facts establish existence, uniqueness and the side of the endpoint that passes. For comparison, let $b_1(\tau)$ solve $2t+2\log F(t)=-\log(1-\tau)$. Equation (1) proves that this is the exact endpoint for the single square. If the count is kept at its published value, the single-square endpoint for that rate is $b_1((2D_4)^{-1})$.

| Requirement | Largest coupling for the uniform estimates above | Largest coupling for the exact single-square test alone |
|---|---|---|
| Shen's rate $(\log 2)/2$ | $b_8(1/3108)$, endpoint included | $b_1(1/3108)$, endpoint included |
| Any positive rate from this sum | $b_8(1/1554)$, supremum, strict | $b_1(1/1554)$, supremum, strict |

Indeed the geometric ratio is $1554\,q_8(t)$. For a ratio below one the rate obtained from $d(p,p')\le2\ell$ is $-\tfrac12\log(1554\,q_8(t))$. At equality with $1/2$ this gives Shen's stated rate. The directed chains and (1) also give absolute **ceilings** $b_1(1/6)$ for that rate and $b_1(1/3)$ for any positive rate under the uniform per-mark, total-size sum. Optimality of the upper count 1554 and the eight-class majorant is open.

**PROVED, hand enclosures.** For $X,Y$ now under Haar, let $A=(\mathbb E[(2+X+Y)^8])^{1/8}$. The even moments of $X+Y$ at orders $0,2,4,6,8$ are $1,1/2,5/8,35/32,147/64$ by independence and the recurrence above. Hence $A^8=126515/64$. For $0<t<2/3$,
$$
 \frac{t A}{1+4t}\le q_8(t)\le\frac{t A}{1-3t/2}.
$$
For the lower bound use stochastic increase over Haar and $1-e^{-z}\ge z/(1+z)$ with $z=t(2+X+Y)\le4t$. For the upper bound use $1-e^{-z}\le z$. The joint tilted density relative to Haar is at most $e^{12t}$, giving $e^{3t/2}$ after the eighth root. The geometric series bounds this by $1/(1-3t/2)$. In particular
$$
 \frac1{8100}< b_8(1/3108)<\frac1{7900},\qquad
 \frac1{4100}< b_8(1/1554)<\frac1{3900}.                              \tag{5}
$$
For the comparisons use $51/20<A<13/5$. The fourth powers of the two rational bounds are below 43 and above 45, respectively, while $43^2<126515/64<45^2$. Substitute into the previous display. These intervals suffice to compare both endpoints with the lane's $123/250$.

For the convention that requires four nonzero side lengths, (2) also brackets the actual unit four-cell endpoint. Write $L=-\log(1-\tau)$. Since $1\le F(t)\le e^{t^2/8}$ by its series, the endpoint is in
$$
 \left[\frac{2L}{2+\sqrt{4+9L}},\ b_1(\tau)\right],\qquad
 \tau\in\{1/3108,1/1554\}.                                              \tag{6}
$$
In detail, $-\log(1-p_4)\le2t+9t^2/4$ by (2). For uniqueness write $g=t+\log Z-\log Z_{-r}$. Then $p_4=1-e^{-2g}$, $g'(0)=1$, and $g''\ge-23^2$ since the erased action sums 23 traces in $[-1,1]$ and the full variance is nonnegative. Thus $p_4$ increases through the crossing before $1/1000$. For every $t\ge1/1000$, (2) gives $p_4\ge1-e^{-2t}\ge1/501>1/1554$. This also rules out a later return below threshold.

## Replay and precision

**ARGUED, digits pending kernel replay.** The fraction calculation gave the narrower intervals below. Equations (1)–(4) and bounds (5)–(6) have the hand proofs above.

| $\beta$ | $p_1$, outward rounded | $p_4$, from both sides of (2) |
|---|---|---|
| $1/4$ | $[0.402860,0.402861]$ | $[0.402860,0.438328]$ |
| $2/5$ | $[0.568232,0.568233]$ | $[0.568232,0.629123]$ |
| $1/2$ | $[0.654297,0.654298]$ | $[0.654297,0.725653]$ |

| Threshold $\tau$ | $b_8(\tau)$ | $b_1(\tau)$ |
|---|---|---|
| $1/3108$ | $(0.000124612,0.000124613)$ | $(0.000160897,0.000160898)$ |
| $1/1554$ | $(0.000249248,0.000249249)$ | $(0.000321840,0.000321841)$ |
| $1/6$ (counting ceiling) | — | $(0.090145181,0.090145182)$ |
| $1/3$ (counting ceiling) | — | $(0.197843767,0.197843768)$ |

The two script modes, `falsifier` and `endpoints`, each ran in under one second with one BLAS thread. The shell declined the priority change on the first run. The program uses rational Taylor sums and bounds each positive remainder by its first term times a geometric sum. It keeps signed binomial terms apart when bounding (4). A separate integer Horner replay with outward rounding agreed on all twelve intervals. [Fraction calculation](../ym4d-shen-aniso/mark_bounds.py) · [Run log](../ym4d-shen-aniso/replay.txt)

The Lean file specifies the finite integer comparisons for those twelve brackets and the constants in (5). It works at scale $10^{60}$. After term 36, each successive term ratio is below $1/2$ for every argument in the file. Thus the remaining series divided by its first term lies in $[1,2]$, and backward Horner steps enclose each exact value. The analytic reduction is the written proof. The intended computational trusted base is Lean 4.36.0, `Init` and kernel reduction by `decide +kernel`. The local shell could not find Lean. Kernel replay of these digits is pending. This research note grants no scientific status. [Lean source](../ym4d-shen-aniso/ShenMarks.lean)

The binding step is Shen's demand for a single $q$ small enough to pay for all prescribed chains. Equation (2.4) remains valid with its original, larger $q$. The true connection probability at long distance and the neutral spectrum remain open at $1/2$. The wide-family strong endpoint is still $123/250$ (rows 2016–2017). The weak endpoint is existential above $2^{2800}$ (rows 1464 and 1467). [Strong endpoint check](gap-crux-carbon3-check-a-astra62.md) · [Band and neutral sector](gap-crux-skeleton-combined.md)

RESULT: KILLED by the rule at $\beta=1/2$. The actual singleton mark already exceeds $3/5$ on the free unit four-cell. Shen's prescribed-mark chain threshold is refuted there. The sharpened uniform sum reaches $b_8(1/3108)$ for his rate, and has supremum $b_8(1/1554)$ for any positive rate. The Clay mass gap remains open.
