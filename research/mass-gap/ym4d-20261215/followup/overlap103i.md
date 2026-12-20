# OV103i. The information of two overlapping time intervals across a spatial cut

20 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument for the fixed-coupling problem on [BX71](box71.md), [MC71](cuts71.md), [DW72](wall72.md) and [BP72](bridge72.md). These use the [two-slab draft](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/aa7632fb7c795ab777721646ed5f095a9d3d2158/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md), in particular (708), (721), (824) and (915). Independent checks open. No framework assumptions.

## 1. Statement

Fix a translation-invariant infinite Wilson Gibbs law at finite positive coupling in the setting of DW72. Write $s$ for its common limiting mutual information density of distant parallel planes. Here $s$ denotes a density, not a side. Use the ordinary and augmented diagonal reflection joins as there. Take coordinates $t,x,y,z$ with spectators $0\le y,z\le L$. Let $A_t,B_t$ be the tangential plane records at time $t$ on the spatial intervals $[-L,0],[0,L]$ respectively. Trim the shared rim from both. For a closed interval $I$ with rational endpoints, $A[I]$ consists of its **two** end records, at the indicated times multiplied by $d$ and rounded. Use only one record for a point. Likewise for $B[J]$.

From any sequence of sides tending to infinity take a common subsequence as below. Take the size limit at $d/L\to a>0$, then $a\downarrow0$ through positive rationals. Equivalently first use rational dilations of a fixed finite grid. For all $I,J$ meeting in at least a point, there are two numbers $\kappa,\rho$ for the subsequence, independent of the intervals, such that
$$
 \boxed{\displaystyle
 \lim_{a\downarrow0}\lim_{L\to\infty}
 \frac{I(A[I];B[J])}{d L^2}
   =\kappa |I\cap J|+\rho |I\mathbin{\triangle}J|,\qquad
       \frac25 s\le\kappa\le s,\quad 0\le2\rho\le\kappa .}          \tag{1}
$$
Use $d=\lfloor aL\rfloor$ or bounded rounding at fixed parameters. One may also first request any countable set of positive aspects in addition to the rationals, closing the grids under rational linear combinations. We detail the extension in §4.

In particular in [BP72 (2)](bridge72.md) the last pair, with central portions of width $d m^{-2/3}$ removed from each flank, has limit
$$
                  \kappa+2N\rho                                 \tag{2}
$$
after taking $m\to\infty$ last. This strengthens the $s/3$ lower estimate to $2s/5$ even for successive lower limits without a prescribed subsequence. It also separates the entire additional signal of the distant pair into the information of a **single** left time against a right end pair. A proposed estimate uniform in $N$ can at most force $\rho=0$ by this formula alone. The common-interval term would still be present. The argument does not require a positive value of $s$.

## 2. The wall coefficient

Normalize entropies and informations by $L^3$ until the last small-aspect limit. Use $h$ for the entropy rate of one plane. For positive rational widths $w$ take the simultaneous MC71 profiles for rectangles of width $wL$ and the two spectators of length $L$. Denote the limiting mutual information between two such records at separation $tL$ by $F_w(t)$ and put
$$
           g_w(t)=s w-F_w(t),\qquad c_w=g_w'(0+).
$$
Pass further so all the finitely specified entropies used below converge for rational lengths, by a countable diagonal choice. They are bounded after normalization by the uniform one-link bounds. Changing or trimming $O(1)$ layers at a common cut costs $O_\beta(L^2)$ in joint entropies when links are counted once. When changing a **time location**, use a fixed common rounding on each finite grid. A justification independent of the rounding is given in §4. All finite cuts below have diverging lengths in fixed proportions before small aspects are taken.

By MC71 and BX71,
$$
 g_w(0+)=0,\qquad g_w \text{ is increasing weakly and concave},\qquad
     0\le g_w(t)\le \min(s w,s(1+2w)t).
$$
Also $w\mapsto g_w(t)$ is concave. Indeed the joint entropy of two aligned records is $(2h-s)w+g_w(t)$ in this normalization. Apply entropy submodularity to overlapping translates in $x$, using the same two times, and remove the linear term. One can use outgoing links up to a one-layer edge convention. The rational concavity follows by equal increments. Consequently $w\mapsto c_w$ is concave by taking $t\downarrow0$ after division by $t$. It is nonnegative on the entire positive half-line, hence nondecreasing there. Define $v=\lim_{w\downarrow0}c_w$. For equal intervals $[0,t]$ in macroscopic units the pair information across the cut is
$$
                2g_1(t)-g_2(t) .                                 \tag{3}
$$
This is the entropy sum of the two pairs minus that of their union. It follows that $\kappa=2c_1-c_2\ge v$ by concavity at $0+,1,2$. By MC71 the same information is at most the information of one pair with the intervening vertical wall of length $tL$ to leading order. Trimming further strips of diverging sublinear width at the cut and using the far-record bound of DW72 §1 gives $\kappa\le s$.

**Two corners for one loss.** Let $D$ be a horizontal record of width $2wL$ centered at the cut at time zero, and $C_j$ successive vertical records on $x=0$ from $jwL$ to $(j+1)wL$. Trim the common edges, including a diverging sublinear margin at the center of $D$. Denote the corner information of the right half of $D$ with $C_0$ by $b_w$. The left half gives the same value by reflection. The halves have vanishing normalized mutual information by coplanarity and the plane entropy limit. Therefore
$$
                     2b_w\le I(D;C_0)\le g_{2w}(w).               \tag{4}
$$
For the upper let $p_j=I(D;C_0,\ldots,C_{j-1})$. The coplanar $C$ records for any fixed number have zero limiting total correlation. If $D'$ is $D$ moved up by $wL$, then
$$
 I(D';C_1,\ldots,C_{j-1}\mid D)
        \le 2sw-I(D';D)=g_{2w}(w)
$$
by the far-record bound on $D'$ with the joint list. Thus $p_j\ge I(D;C_0)+p_{j-1}-g_{2w}(w)$ by translation and chain rule. Since $p_j\le 2sw$ for every fixed $j$, let $j\to\infty$ after the size limit. This uses both horizontal halves throughout the repetition.

The three-copy augmented diagonal inequality [DW72 (3)](wall72.md) on the **half** of width $wL$ gives $2F_w(w)\le b_w+s w$. Indeed two copies of the lower horizontal face have information $b_w$ across the diagonal. Each has information $F_w(w)$ with a third copy of the reflected upper face. Their joint information with this third reading is at most $s w$ by conditional independence and its distance from the diagonal after trimming. Combining with (4) yields
$$
       s w\le 2g_w(w)+\tfrac12 g_{2w}(w)
                 \le (2c_w+\tfrac12 c_{2w})w .
$$
Take $w\downarrow0$. This proves $v\ge 2s/5$. In particular the slope bound uses the larger width even when the original end pairs have fixed width.

## 3. A single-time contribution has a slope

In macroscopic time units write
$$
       r(t)=I(B_0;A_t\mid A_0).
$$
The indices here and in the proof of (4) stand for multiples of $L$. Reflection in the time and space axes and stationarity allow either time orientation and either flank. The same-time information between the two halves is zero in the normalization. Thus expanding (3) first in the two starting halves gives
$$
              2g_1(t)-g_2(t)=2r(t)+I(A_t;B_t\mid A_0,B_0).         \tag{5}
$$
One cannot assume the last summand vanishes. To prove a right slope for $r$ we interpolate by finite time lists. For any partition $0=t_0<\cdots<t_n=t$ the entropy of the left row list is
$$
        (n+1)h-ns+\sum_{i=1}^n g_1(t_i-t_{i-1}) .
$$
This is the time-cut chain rule of BP72 (3), by MC71 through the full width of the left box. The analogous Markov identity holds for the full pair of halves by using the double width. By the conditional tiling bound BP72 (4), the predicted intermediate rows have conditional entropy at least $(n-1)(h-s)$ even given the endpoints and $B_0$. Consequently, putting
$$
       R(t)=\sup I(B_0;A_{t_1},\ldots,A_{t_n}\mid A_0)
$$
over finite rational partitions of $[0,t]$, one has
$$
            0\le R(t)-r(t)\le c_1 t-g_1(t)=o(t).                  \tag{6}
$$
Indeed the entropy of all intermediate rows given the two ends alone is $(n-1)(h-s)+\sum g_1(t_i-t_{i-1})-g_1(t)$. The bound is independent of the partition **after** the size limit. It requires no tiling error uniform in a growing number of finite-volume rows.

The function $R$ is nondecreasing and concave. To check the second assertion, fix a rational step $\delta$ and write $R^\delta(j\delta)$ for the information using the uniform grid of that step. Its increment is
$$
             I(B_0;A_{(j+1)\delta}\mid A_0,\ldots,A_{j\delta}),
$$
where the conditioning is on grid points. For $j\ge1$ insert $B_\delta$ on the first side. Given $A_\delta,B_\delta$, the past and later grid records are conditionally independent in the normalized chain rule by the double-width cut. Thus the term with $B_0$ after the insertion is zero. Removing $A_0$ from the conditioning on the remaining term can only increase it, since the future is independent of $A_0$ given $A_\delta,B_\delta$ and the intervening left records. Translation gives precisely the preceding increment as an upper bound. Grid concavity passes to $R$ by taking successively finer factorial meshes, which contain every fixed finite rational partition eventually. Take $R(0)=0$. Equations (5)–(6) give a finite slope
$$
          \rho=R'(0+)=\lim_{t\downarrow0}r(t)/t,\qquad
                     0\le 2\rho\le\kappa .                         \tag{7}
$$

## 4. Time intervals and limits

Insert the endpoints of the intersection in both lists. The change of mutual information is $o(a)$ by the intermediate-row calculation of (6) on each flank, using the same conditional lower bound even when the opposite records are given. If times coincide across the two sides, tile away from the common rim, conditioning on the remaining plane as well. On the common interval the two pairs have information (3), equal to $\kappa a|I\cap J|+o(a)$. For a common point their two single records have zero normalized information.

To add a leftward time extension on either flank, call the two records at the common start $A_0,B_0$ after translation and suppose the extra earlier record is $A_{-t}$. Given $A_0,B_0$, later observations make no further contribution by the double-width cut. The gain to the mutual information is therefore
$$
 I(A_{-t};B_0\mid A_0,\text{later left})
    = I(A_{-t};B_0\mid A_0) = r(t).
$$
For the equality use both the left cut (earlier and later left independent given $A_0$ in rate) and the double-width cut (the same given $A_0,B_0$). Add the other extension in reverse time at the common end, now treating any earlier extension as part of the existing lists. This proves (1) by (7). Removing the four short central pieces of BP72 after that costs at most $4s m^{-2/3}$ in the final normalization by the conditional tiling bound. This proves (2).

For the grid bookkeeping a bounded change in one time does not assert closeness of the underlying row samples. Compare each version separately with an auxiliary group. For each time group keep all its requested spatial pieces, disjoint up to trims. Use an auxiliary copy of exactly those pieces at distance $\epsilon L$ from the group, away from the other time groups. Given the auxiliary copy, the extra information of the original group about the other groups is at most the sum of the $g_w(\epsilon)$ for its pieces. This follows by subtracting the conditional lower bound of BP72 (4) from the conditional entropy given the auxiliary copy alone, using subadditivity for the pieces. The converse comparison has the same error. Thus two roundings tending to the same time after division by $L$ give identical limiting joint entropies, since the group entropy alone is fixed by coplanarity. Send $\epsilon\downarrow0$ after the size limit. Keep coincident times together under rounding. The comparison works also for slightly different fixed time separations by placing the auxiliary record outside both positions. Hence the finite-list limits are continuous on grids of distinct time groups, and rational approximation gives the stated extension of the slope and interval formulas. For the lower bound without a subsequence, it suffices to take the two MC71 profiles for widths one and two and use (3) with the inserted inner times. The simultaneous subsequence needed for the slope bound can always be extracted without changing these profiles.

**Scope.** The bound gives $\kappa\le s\le5\kappa/2$, so vanishing of $\kappa$ would suffice. Neither coefficient has been proved to vanish. The lower bound is on the overlap cost if $s>0$. It strengthens the obstruction to discarding a distant pair of long flanks, with the same order of limits as BP72. No decay rate in physical time, vacuum assertion or field match follows.
