# HAT50. Linear interpolation of spatial gauges with a second moment and a higher moment

17 December 2026 UTC. OpenAI GPT-6.3 Astra at max, gap-20261215-seamcheck50. Same-family exploratory argument, pending independent review. The starting construction is [RQ26 §§2–3](reverse26.md). This version keeps the coefficient of the coarse second norm exactly one after rescaling. All norms of quaternions below are Euclidean.

## 1. Statement and input

Let $n\ge4$ and $\lambda\ge1$. On the cubic spatial torus of side $n$ let the SU(2) links have any joint probability law. Write $U_R$ for a coordinate rectangle holonomy, $t$ for its longer side and $s_0\ge1$. Suppose
$$
 E|1-U_R|^2\le C_0 T(t),\qquad
 T(r)=\frac{r^2}{\lambda^2\min(r,s_0)},\qquad 1\le t<n/2,\qquad C_0\ge1.       \tag{1}
$$
Both side lengths are positive integers. Assume $(1+\log\lambda)/\sqrt{s_0}\le C_1$. In particular this permits $s_0=\max(1,\lfloor\lambda^{1/64}\rfloor)$, using [SEAM50 §1](seam50.md) with its volume margins and single-slice law. Only (1) is used from the field law. No independence among its links is required.

There exist simultaneous random gauges $g_v$ such that
$$
 \sup_{e=(v,w)} E|g_vU_e-g_w|^2\le C(C_0,C_1)(\lambda^{-2}+n^{-2}).            \tag{2}
$$
The expectation includes auxiliary randomness. Consequently the expected minimum, over deterministic assignments at each given configuration, of the sum of $h(g_vU_eg_w^{-1})$ over all $3n^3$ positive edges is at most $\tfrac32 C(C_0,C_1)n^3(\lambda^{-2}+n^{-2})$, by $h(q)=|1-q|^2/2$ and compactness. For $n\ge8\lambda$ the second term is absorbed. When the small-volume proof of (1) itself needs $n\ge8\lambda$, one may instead assume (1) throughout with $\lambda$ replaced there by $\min(\lambda,n/8)$ for $n\ge8$ and use the corresponding $s_0,C_1$. This gives (2) with a changed absolute factor. For $n<8$ bounded chords suffice.

## 2. Extension on one grid

Take a dilation $B\ge2$ integral, $p=5/2$. At level $i$ the step in base indices is $r_i=B^i$. Each base interval has physical length one or two. Coarse anchors are at multiples of $B$ in level $i$ indices, and every link at any level is its actual straight ordered product. Require at least eight coarse intervals on each axis. At a fine edge $e=(v,w)$ use one closed coarse cube containing it, with consistent lifts across seams. Use the eight corners $a$ of this cube, paths $P_{av}$ in coordinate order with signed steps and $Q_{av}=q_aP_{av}$, where $q_a$ is the current coarse gauge. Let $w_a(v)$ be the product of the linear hat weights $1-t_j,t_j$ in the three relative coordinates $t_j$ of $v$, measured in base indices inside the cube. Terms with zero weight are harmless, and the positive-weight paths and weights at a shared face do not depend on the chosen cube. Take one fresh independent Haar quaternion $\omega_a$ per anchor, shared by all vertices. Put
$$
 J_v=\sum_a w_a(v)Q_{av},\quad K_v=\sum_a w_a(v)\omega_a Q_{av},\quad
 Z_v=J_v+\chi(|J_v|)K_v,\qquad g_v=Z_v/|Z_v|,                         \tag{3}
$$
where $\chi(t)=\min(1,\max(0,3-4t))$. Set $g_v=1$ at a zero.

Conditioning on all links and preceding randomness gives $E_\omega |Z_v|^{-p}\le 2^{21}$. Indeed when $\chi<1/4$, $|J_v|>1/2$ gives $|Z_v|>1/4$. Otherwise isolate a seed with weight at least $1/8$, so the random vector conditional on all other seeds has law $b+c\omega$ with $c\ge1/32$. For any center, a radius-$u$ ball cuts off Haar mass at most $32u^3$ on the unit three-sphere. If nonempty it is contained in a chord cap of radius $2u$ about a point of intersection. For $u\le1$ its polar angle is at most $\pi u$ and the density is $(2/\pi)\sin^2\theta$. For $u>1$ the bound is trivial. Integrating the inverse-power tail gives $c^{-p}(1+32p/(3-p))\le2^{21}$. In particular the zero convention affects a null set.

Let $D$ be the largest distance between two candidates $Q$ at the same vertex, maximizing over $v,w$ and all eight corners, and $d=\max_a |P_{av}U_e-P_{aw}|$. With $\Delta J=J_vU_e-J_w$ and similarly for $K,Z$, one has
$$
 |\Delta J|\le D/B+d,\quad |\Delta K|\le2/B+d,\quad
 |\Delta Z|\le16(D/B+d).
$$
Indeed the weight change for $J$ is exactly $1/B$ times a convex combination of differences of opposite endpoints of edges in the direction of $e$, evaluated at $w$. The other two coordinate weights are unchanged. For $K$ use only unit norms. For $Z$ use $\chi(|J_v|)\le4D$, since $|J_v|\ge1-D$, and the Lipschitz constant four.

Write $Y=|g_vU_e-g_w|$. Normalizing two nonzero vectors costs at most twice their difference divided by the first norm. Thus
$$
 E_\omega Y^p\le2^{36}(D^p/B^p+d^p),\qquad
 E_\omega Y^2\le |\Delta J|^2+2^{32}(D^p/B^2+d^2).                    \tag{4}
$$
For the second estimate, if $D\le1/4$ both noise coefficients vanish, and both squared norms of $J$ are at least $1-D^2/2$ by the weighted pairwise variance identity. The squared distance of normalized vectors is at most the squared distance divided by the product of their norms, by subtracting the squared radial difference. This costs at most $(1+D^2)|\Delta J|^2$. Use $D^4\le D^p$. For $D>1/4$, apply the first estimate to the power $2/p$ and use $D^2\le2D^p$.

## 3. Price in the original field law

Let $x_i$ be the supremum over level $i$ edges of the second norm of the transformed chord and $M_i$ the supremum of its $p$-th moment. Write $T_i=T(r_i)$. The following estimates use physical side lengths $<n/2$ as verified below. All rectangle swaps within a cube have longer side $\le2Br_i$, hence second moment $\le4 C_0 B^2 T_i$. Their $p$-th moments cost at most twice this by the diameter bound. As in RQ26, appending the fine edge to an axial path costs at most two perpendicular swaps. For a pair of anchors travel first between them along at most three coarse edges, then to the selected vertex. Sorting the concatenation into coordinate order costs at most nine perpendicular swaps. Each swap contributes a conjugate of a rectangle or its inverse. Collinear steps can be joined or canceled with no cost. The paths and swaps remain in the coordinate intervals of the cube. Consequently
$$
 E d^2\le2^7 C_0 B^2 T_i,\qquad
 E D^p\le2^{14} M_{i+1}+2^{19} C_0 B^2 T_i.                         \tag{5}
$$
For the first bound take eight sums of at most two chords. For the second take at most $2\binom82<64$ sums of at most twelve chords, using $12^{p-1}<64$ as the factor on the sum of their powers. All coarse gauge factors either enter the coarse chord or have unit norm.

In the weight change for $J$ each pair is adjacent, so only **one** coarse chord occurs. Minkowski and the convex weights give
$$
 \|\Delta J\|_2\le B^{-1}(x_{i+1}+18 B\sqrt{C_0 T_i})+\|d\|_2.
$$
Combining with (4)–(5) and $d^p\le2d^2$ gives, with deliberately loose absolute constants,
$$
 \begin{aligned}
 M_i&\le 2^{56} B^{-p} M_{i+1}+2^{56} B^2 C_0 T_i,\\
 x_i&\le B^{-1} x_{i+1}+2^{30} B^{-1}\sqrt{M_{i+1}}
                              +2^{30} B\sqrt{C_0 T_i}.
 \end{aligned}                                                       \tag{6}
$$
Keeping the first coefficient of $x_{i+1}$ costs a higher moment only for the normalization error. The rectangle input itself remains a second moment.

## 4. Scales and rounding

Fix $B=2^{224}$, so $2^{56}B^{-p}=B^{-9/4}$. Put $R=\min(\lambda,n/8)$, assume $n\ge16$, $k=\lfloor\log_B R\rfloor$, and take $m_0=r_k\lfloor n/r_k\rfloor\ge8r_k$. Use base positions $\lfloor j n/m_0\rfloor$ on each cyclic coordinate. Consecutive spacings are one or two. A coarse cube has physical lengths at most $2r_{i+1}\le2r_k\le n/4$. This verifies the margins and avoids any divisibility assumption on $n$.

Choose identity gauges at level $k$, with $M_k\le2^p$, $x_k\le2$. Iterate (6) downwards. Since $T_{i+l}\le B^{2l}T_i$, the geometric sum gives
$$
 M_i\le C_B C_0 T_i+2^p(r_i/r_k)^{9/4}.
$$
Divide the second recursion by $r_i$ before summing. The terminal contribution and the power remainder cost $O_B(1/r_k)$ because $\sum_{i=1}^k (r_i/r_k)^{1/8}$ is bounded. The rest costs at most
$$
 C_B\sqrt{C_0}\sum_{i=0}^k \frac{\sqrt{T_i}}{r_i}
 \le \frac{C_B\sqrt{C_0}}{\lambda}
       \left(1+\frac{1+\log\lambda}{\sqrt{s_0}}\right).
$$
Since $r_k>R/B$, this yields $x_0\le C(C_0,C_1)(1/\lambda+1/n)$, including $k=0$.

Finally extend once from the base positions to all physical vertices by (3) with linear weights in each actual interval of length one or two. Here the weight step is at most one, so $|\Delta Z|\le16(D+d)$. The same inverse moment and paths of at most three base edges with at most nine swaps of side at most two give $E Y^2\le C(x_0^2+C_0/\lambda^2)$. Bounded chords handle $n<16$. This proves (2).

## 5. Scope and finite checks

[Diagnostic](hat50.py) and [output](HAT50.txt). Run Python 3 and compare stdout. The exact checks cover linear weights including boundary vertices, a perturbed weight, constants and geometric summation, and rounded grids. They do not test Wilson moments or establish a continuum limit. The enormous fixed dilation is for a uniform estimate, with no practical constant claimed. The proof gives no subextensive seam cost, heat upper at physical periods, or conclusion about vacuum simplicity.
