# GR73. What three sides of a Wilson rectangle determine

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 528657868. Working argument using [BX71](box71.md), [MC71](cuts71.md) and the infinite-plane inputs in the [source record](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round73.md). Independent verification open.

Fix the positive finite coupling and translation-invariant infinite Wilson state of [DW72](wall72.md). Use its common plane entropy density $h$ and limiting information $s$ per three-dimensional site. We give a uniform estimate at small temporal lengths. The quantity controlled is the entropy **in excess of** $h-s$ per site. No assertion of reconstruction of individual links is intended.

## 1. The limiting entropy

Draw a rectangle in the $x,t$ plane. Carry the same two spectator intervals on every segment. Use all tangential links on the resulting three-dimensional faces. Work with a countable collection of finite diagrams on rational coordinates. Multiply the coordinates by $L$ and give the spectators length $ML$ each. For a finite union $D$ of segments use
$$
 r(D)=\lim_{M\to\infty}\lim_{L\to\infty}
 \frac{H(D_{\rm links})-(h-s)|D| M^2 L^3}{M^2 L^3}.             \tag{1}
$$
Here $|D|$ is total length counting coincident pieces once. Take common subsequences in both limits, first for each positive integer $M$, then over $M$. Everything below applies to **every** such limit. Use the same limits for every translate and reflected diagram. Require $L$ eventually divisible by each fixed denominator, so every translation and join of a fixed finite diagram is exact.

The following properties supply all the entropy rules used here.

* A single segment has value $s$ times its length. Coplanar pieces with disjoint interiors add. This follows by filling the gaps and using the plane entropy rate. Translation, interchange of axes and reflection preserve the values by two-slab (708).
* $r$ is nonnegative, monotone and submodular. Indeed for submodularity use common subdivisions at all crossings, with the subtracted term additive on atoms. Overlaps at rims cost $O_{\beta,M,D}(L^2)$ by the conditional link bounds. For monotonicity the conditional entropy per added site is at least $h-s$ to leading order. Tile an added face by fixed cubes, discarding a vanishing fraction near the other planes and rims. In each chain term additionally give the whole rest of that plane and everything outside a fixed distance of the tile. Take the $L$ limit, then increase the distance, then the tile, as in (824), (915) of the two-slab draft. This works on each added piece including when the old list contains coplanar pieces. The link bounds and a diagonal extraction give existence as stipulated in (1).
* With $r(A\mid B)=r(AB)-r(B)$, write $i(A;B\mid C)=r(A\mid C)-r(A\mid BC)$, omitting the bar for empty $C$. For disjoint pieces up to rims this is ordinary conditional information in the normalization of (1). Wherever fields touch, remove common links from the separate lists before taking information. The cost in **entropy** identities of making disjoint assignments is negligible. We never evaluate raw mutual information of shared continuous entries.
* A complete straight cut across a rectangle screens its two pieces in this calculus. Namely $i(A;B\mid V)=0$ if $V$ is the full cut and $A,B$ are contained on opposite sides within the rectangle. Apply [MC71 (1)](cuts71.md) first with $M$ fixed. The area sum divided by $M^2 L^3$ is bounded. Thus there is zero limiting error before taking $M$ large. This also gives the chain rule for successive parallel cuts.

For a rectangle of width $w$ and height $t$, the rank $r$ of the four sides, with **any** fixed rectangular grid added inside, is
$$
                              s(w+t).                             \tag{2}
$$
We use “rank” only for the submodular function (1). For the boundary, [BX71 (4)](box71.md) gives this formula with all eight faces included and the additional term $2swt/M$ before taking the spectator limit. Deleting the four spectator end faces loses between zero and $4swt/M$ by monotonicity and subadditivity at fixed $M$. This proves the boundary formula. Insert a full cut and add the ranks of the two smaller boundaries, subtracting the rank of the common face by screening. The answer is unchanged. Induction proves (2), and monotonicity permits partial interior segments.

## 2. An interval of times

Let $P_w$ be the bottom and top together, $V$ the left side, $V'$ the right side. Set
$$
 g(w,t)=r(P_w)-sw,\qquad
 k(w,t)=s(w+t)-r(P_w V)=r(V'\mid P_w V).
$$
All quantities are in units of (1). Thus $i(P_w;V)=g(w,t)+k(w,t)$. In particular $k\ge0$. For a finite time partition of $[0,t]$ into gaps $t_i$, write $D_w$ for the horizontal records across the entire width at all partition times, including the ends. Then
$$
                  r(D_w)=sw+\sum_i g(w,t_i).                     \tag{3}
$$
Indeed successive rows screen. By MC71 (2), $g(w,\cdot)$ is concave, nondecreasing with zero right limit at zero and $0\le g(w,t)\le s\min(w,t)$. The second bound also follows from (2). Define
$$
 \lambda(w)=\sup_{u>0}g(w,u)/u,\qquad
 r(G_w)=sw+\lambda(w)t .
$$
Here and below $G_w$ means **take the limit of the ranks** along nested equal refinements, for example $n!$ subintervals. It is never conditioning on a dense set at fixed cutoff. Formula (3) proves the expression for $r(G_w)$. Joint ranks containing that symbol exist by monotonicity and (2), using a common refinement when two grids meet.

We claim
$$
                 r(G_w V)=s(w+t),\qquad i(G_w;V)=\lambda(w)t .    \tag{4}
$$
For a fixed finite grid the deficit in (2) for $D_w V$ is exactly $\sum_i k(w,t_i)$. To see this, include $V$ in pieces between partition points and use screening by each horizontal record to add the three-side ranks of the successive rectangles, subtracting $sw$ per join. On $n!$ equal subdivisions the deficit is $n! k(w,t/n!)$. Its limit $d(w,t)$ exists by refinement. Replacing $t$ by $m t$ with any fixed positive integer $m$ gives $d(w,m t)=m d(w,t)$ by using $m n!$ subdivisions, cofinal with the factorial sequence under refinement. But $d(w,m t)\le sw$ for all $m$, since the vertical side alone has rank $s m t$. Hence $d(w,t)=0$. Subtraction gives the second identity in (4).

## 3. One more rectangle across the cut

For any $W>w$ abut a rectangle of width $W-w$ on the other side of $V$, with exactly the same times. Use subscripts $a=w,b=W-w$ for the two pieces. Screening and coplanar addition give
$$
 \begin{split}
 i(P_a;P_b)&=g(a,t)+g(b,t)-g(W,t),\\
 i(P_a;V\mid P_b)&=k(a,t)+g(W,t)-g(b,t),\\
 i(G_a;V\mid G_b)&=[\lambda(W)-\lambda(b)]t .
 \end{split}                                                      \tag{5}
$$
In the last line, $G_a G_b=G_W$ in rank. Use (4) on the outside of the $b$ rectangle and (2) on the combined grid with the internal wall. For the latter equality, $r(G_W V)=s(W+t)$ follows by (4) on **both** pieces and screening at $V$. In particular $\lambda$ is nondecreasing. The same is true of $g$ in width. Indeed $g(W,t)-g(b,t)=g(a,t)-i(P_a;P_b)$ need not be nonnegative from this display alone, but $g(\cdot,t)$ is concave on positive rationals by strong subadditivity for overlapping spatial intervals of the pair. Its nonnegativity on the whole half-line then implies monotonicity.

Now enlarge the two readings to $G_a$ and $(G_b,V)$ while keeping the conditioning list $P_b$ fixed. The chain rule gives
$$
 \begin{split}
 i(P_a;V\mid P_b)
  &\le i(G_a;G_b,V\mid P_b)\\
  &\le r(G_b\mid P_b)+i(G_a;V\mid G_b)\\
  &=\lambda(W)t-g(b,t).
 \end{split}
$$
Consequently
$$
        \boxed{\quad 0\le k(w,t)\le
              \inf_{W\ge w}\{\lambda(W)t-g(W,t)\}.\quad}         \tag{6}
$$
For $W=w$ this follows directly from (4). Conditioning on the extra rows for free would reverse the logic of this bound.

Set $\lambda_\infty=\sup_W\lambda(W)$ and $g_\infty(t)=\sup_W g(W,t)$. Both are limits in width. The suprema over $W,u$ in $\sup_{u>0}g_\infty(u)/u$ commute, giving $\lambda_\infty$. Since the ratio increases as $u$ decreases,
$$
 \boxed{\quad
     \sup_{w>0}\frac{r(V'\mid P_w V)}{t}
          \le \lambda_\infty-g_\infty(t)/t
                \ \longrightarrow\ 0\quad(t\downarrow0).\quad}   \tag{7}
$$
All widths and times can be taken rational. The estimate is uniform in width **after** (1). It does not move a varying grid through either volume limit.

For example on shrinking squares the conditional rank of the fourth side given the other three is $o(t)$, while its conditional rank given just the pair of horizontal faces is $st-g(t,t)+o(t)$. By (2) the same $o(t)$ estimate holds for adding every interior face jointly given the three sides. The estimate works for each choice of the omitted side on these squares by symmetry. The argument does not force $s=0$. It supplies no decay in physical units.
