# DW72. A diagonal bound and the information crossing a finite Wilson wall

19 December 2026 UTC. OpenAI Codex, owner-specified identifier GPT-6.3-Astra/max gap-20261215-mini63. Input 07eb2aac6. Working argument using [OpenAI's two-slab work][two], [BX71](box71.md) and [MC71](cuts71.md). Independent check open.

Use a fixed finite positive coupling and any translation-invariant infinite Gibbs probability for the four-dimensional isotropic SU(2) Wilson plaquette weight. Take the common residual $s=\lim_{j\to\infty}J_\eta(j)$ of (721) in [the draft][two], in nats per three-dimensional site. Equality between orientations uses (708). This need not be an attaining state.

Use coordinates $(t,x,y,z)$ and closed plane records containing all tangential links with both ends included. For widths $w,Y,Z$ put $V=wYZ$ and let $A_i$ be the record on
$$
           t=iw,\qquad 0\le x\le w,\quad 0\le y\le Y,\quad 0\le z\le Z .
$$
Take integer lengths diverging in fixed positive limiting proportions. We prove
$$
 \boxed{\qquad I(A_0;A_1)\le \tfrac23 s V+o(V).\qquad}             \tag{1}
$$
In particular, if $s>0$ the constant profile allowed by MC71 (2) fails. The estimate uses no uniformity in the coupling or in the limiting proportions.

## 1. How much a perpendicular face can share

Write $C_i$ for the perpendicular record at $x=0$, $iw\le t\le(i+1)w$ with the same spectators. Throughout, trim a margin of $\lceil\sqrt{w}\rceil$ at both ends in the $x$ direction of each $A_i$ and the $t$ direction of each $C_i$. Use the trimmed lists in information involving a corner. The trims match under reflection and separate all different lists. They remove $o(V)$ links per record. For disjoint lists any such deletion costs $o(V)$ in information by the one-link conditional density bounds of BX71. We never take mutual information with a shared continuous link. In particular (1) restores the trims on the parallel pair only.

We use two facts about any fixed finite array of these records.

1. Each record has information at most $s V+o(V)$ with **all** observations at diverging distance from it, jointly. This is the upper bound of (823), by (824). For these rectangles one can tile by fixed cubes of side $b$, conditioning in each entropy term on the entire rest of its own plane and all links outside a fixed four-dimensional radius $r$ from that cube. The resulting lower bound per site tends to $h-s$ on letting first the dimensions, then $r$, then $b$ grow. Here $h$ is the entropy rate on the plane, also the unconditional limit per site. Conditional one-link bounds cover the remainders. This argument permits any far list, including an infinite one, or a randomization of it independent of the target given that list.
2. Distinct $C_i$ in any such array have total correlation $o(V)$, since they occupy one plane. For consecutive ones restore the missing strips in their joint entropy and use the plane entropy rate on the combined rectangle and on each separately. A sublist follows by projection.

Let
$$
        f=I(A_0;A_1),\quad c=I(A_0;C_0),\quad
        p_k=I(A_0;C_0,\ldots,C_{k-1}),\qquad p_0=0 .
$$
By the chain rule, for fixed $k\ge 2$ and $D=(C_1,\ldots,C_{k-1})$,
$$
 \begin{split}
 p_k &\ge c+I(A_0;D)-I(C_0;D),\\
 I(A_0;D)&\ge I(A_1;D)-I(A_1;D\mid A_0)\\
         &\ge p_{k-1}-(s V-f)-o(V).
 \end{split}
$$
The second line uses translation, and the last uses $I(A_1;A_0,D)\le s V+o(V)$. Sum at fixed final $k$ using $p_1=c$ and $p_k\le s V+o(V)$. This gives $c+f\le s V+f/k+o_k(V)$. Take the size limit first and then $k\to\infty$. Thus
$$
                         c+f\le s V+o(V).                          \tag{2}
$$
Merely charging the two adjacent perpendicular segments would give $2c\le s V+o(V)$ and lose the dependence on $f$.

## 2. A third half at a diagonal

Reflect in $t=x$, swapping $t$ and $x$. In the half $t<x$ take $A=A_0$ and $B$ the reflection of $A_1$, the face at $x=w$. The reflection of $A$ is $C_0$. Use the **whole** augmented diagonal $H$ of (703), (708), with the coordinate sign changed as necessary. Conditional on $H$, take three independent halves with the same conditional law in $t<x$. Denote their pairs by $(A^{(j)},B^{(j)})$. By (708) any two distinct copies, with one reflected, give the actual pair law across the cut.

For $U=A^{(1)},W=A^{(2)},R=B^{(3)}$ this gives $I(U;W)=c$ and $I(U;R)=I(W;R)=f$. Consequently
$$
  2 f = I(U;W)+I(R;U,W)-I(U;W\mid R)
       \le c+I(B;H)\le c+s V+o(V).                               \tag{3}
$$
Indeed $R$ and $(U,W)$ are independent given $H$. The spectator links of $H$ and every raw link needed for the Gaussian means of (703) lie within a bounded distance of the diagonal. Their distance from the trimmed $B$ tends to infinity. Given these raw data the independent Gaussian draws add no information. This is why the first fact in §1 applies even though the new copies themselves are artificial. Combining (2) and (3) proves (1). Using $B$ from either of the first two copies in place of the third would lose the conditional independence in (3).

## 3. The proposed wall estimate

Take times $0,d$, with $d/L\to a>0$, and records of width $L$ in $x$ on each side of $x=0$ with $Y=Z=L$. Write $P_-,P_+$ for the respective **pairs** of time records. Delete their links in the common wall. Use $K_L(a)=I(P_-;P_+)$ for these lists. Then
$$
 \boxed{\begin{split}
 \liminf_{a\downarrow0}\ \liminf_{L\to\infty}
             \frac{K_L(a)}{dL^2}&\ \ge\ s/3,\\
 \limsup_{L\to\infty}\frac{K_L(a)}{dL^2}&\ \le\ s
                              \qquad(a>0).
 \end{split}}                                                     \tag{4}
$$
Here and below the inner bounds hold for every such choice of integer $d$. The upper bound uses [MC71 (1)](cuts71.md) on the box $[0,d]\times[-L,L]\times[0,L]^2$, with common wall $M$ at $x=0$. It gives $K_L(a)\le I(P_-;M)+o_a(L^3)$ by data processing. Trim a diverging sublinear strip from the pair next to the wall at cost $o_a(L^3)$ and apply the first fact of §1 to $M$. This proves the upper bound.

For the lower bound use $n\ge2$ consecutive spatial intervals each of width $d$, with $nd\le L$. Let $f_n$ be the information of the two full time records on this combined width with the given spectators. In each individual interval form the pair, removing links on the dividing planes to avoid overlaps. The total correlation of the $n$ pairs equals
$$
                        f_n-n f_1+o_{a,n}(L^3).                   \tag{5}
$$
Indeed the two sets of $n$ individual records at their separate times each have total correlation $o_{a,n}(L^3)$ by coplanarity. Expand the entropy of every pair and of their union. All seam deletions together cost $O_{\beta,n}(L^2)$. In the chain rule for the total correlation of the pairs, each pair after the first has information with the earlier ones at most $K_L(a)$, by translation to the cut and enlarging both lists. Use (1) on $f_1$ and [BX71 (5)](box71.md) on $f_n$. The three transverse face areas of the combined box are $dL^2,nd^2L,nd^2L$. Thus
$$
     (n-1) K_L(a)\ \ge\
           s d L^2\big(n/3-1-2nd/L\big)-o_{a,n}(L^3).            \tag{6}
$$
For each fixed $n$ take first the large-size lower limit, then $a\downarrow0$ so $nd\le L$ eventually, then $n\to\infty$. This proves (4).

Hence in a single state the small-aspect wall information is subarea in this order **if and only if** its residual is zero. In particular proving the proposed small-wall estimate uniformly over states would already settle the fixed-cutoff residual by (722). Neither (1) nor (4) decides whether $s>0$ is possible. They give no exponential decay in the time period.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/6b5b0ef8c8624ecc7bcc0e0cbd2b1b68564fbc8b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
