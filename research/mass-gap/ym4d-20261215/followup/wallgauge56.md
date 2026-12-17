# WG56. Spreading the last vertical link of a Wilson box

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, blockcrit56. Same-family working argument for [the wall reduction](wall56.md), using [XS56 §§2–3](swap56.md), [RC55 §3](rare55.md) and [the round prior](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md). No framework axioms, empirical input, independent review or formal verification.

In the isotropic Wilson SU(2) setting and notation of [the wall reduction](wall56.md), keep $b\ge2$, $\beta\ge2$, the original $s$ and $L\ge4s$. Let $d$ be the supremum in [SW56 (1)](wall56.md). A bound with a lower power of $b$ is
$$
 d\le e^{-L}+\exp\{-L\exp(-C_* b^5)\}                                  \tag{1}
$$
with $C_*=580000000$ and the same thermal exception price $e^{-L}$. Use the single action test specified below for the reference pins. One can take the better of the two deterministic upper bounds at fixed parameters, since the same action test suffices. In particular one may use $b^5=o(\log j)$ in the example in SW56 §6. There is no change to the actual wall factors or any inference of a gap from (1) alone.

## 1. A row in frames fixed by its wall

Write $S(U)$ for the sum of all spatial $h_p=1-\operatorname{Re}U_p$ in the closed spatial box $[0,b]^3$, including wall faces, with half trace and unit quaternion chord. Use the axial coordinates of the wall argument. Every strict vertical column has its first $b-1$ links equal to one. For each wall fix an axial configuration $B$ minimizing $S$ among such rows with that wall. Compactness suffices. All arguments below are pointwise for a fixed wall. The final failure event uses only the original kernels, so no choice of measurable minimizers across walls is needed.

There are gauges $g(U;r)$ equal to one on the boundary, using a **single** independent Haar quaternion $r$ for the entire row, such that
$$
     E_r \sum_e |U_e^g-B_e|^2\le 1000 b^2 S(U) .                            \tag{2}
$$
Sum over nonwall spatial edges, including the original tree edges. The gauge depends on $U$ only through its last vertical links. In particular the same $r,B$ can be used in (2) for both paths.

For the construction, first find frames $m$ on **all** vertices such that $\widehat B_e=m_i B_e m_j^{-1}$ on $e=(i,j)$ satisfies
$$
          \sum_e |1-\widehat B_e|^2 \le 6b(b+1) S(B) .                     \tag{3}
$$
This auxiliary sum includes the wall. Take a horizontal plane of smallest $xy$ action, at most $S(B)/(b+1)$. Set all its $y$ links and the $x$ links at $y=0$ to one by frames on the plane. Extend up and down by setting all $z$ links to one. This is a tree. For a rectangle the chord of its product from one is at most the sum of the face chords, by cancelling internal links with parallel transport and using the triangle inequality. The squared bound is twice the area times the sum of $h_p$. Thus the planar edge sum costs at most $b(b+1)$ times that plane's action, summing $2y$ over heights. Each horizontal edge elsewhere differs from its copy in the plane by a squared chord at most $2b$ times its vertical strip action. Squaring the sum with the planar chord and adding over heights gives (3). These frames only choose coordinates. They are never applied to the wall variables in the integral.

At column $i=(x,y)$ and height $k<b$ let $T_i^U(k)$ be the upward product to the top. Set
$$
 F_i=T_i^B(k)T_i^U(k)^{-1},\qquad A_i=m_i(k)F_i m_i(k)^{-1}.
$$
Both are independent of $k<b$. On the sides $F_i=1$, and in strict columns $m_i(k)$ is constant through height $b-1$ by the axial choice for $B$. Comparing the $xz$ rectangles of width $x$ and full height from the side at $x=0$ gives
$$
            \sum_i |F_i-1|^2\le 2b^3 [S(U)+S(B)] .                        \tag{4}
$$
Indeed only one edge of their boundaries can differ. Its squared difference costs $4xb$ times the two action sums in that rectangle. Sum over $1\le x<b$ separately for each $y$.

For any horizontal edge $e=(i,j)$ at height $1\le k<b$, denote the combined $U,B$ action in the associated full vertical strip of width one by $D_e$. Comparing the lower strips from height zero and the upper strips up to height $b$ gives
$$
       |U_e-B_e|^2\le4kD_e,\qquad
       |F_i U_e-B_e F_j|^2\le4(b-k)D_e .                                      \tag{5}
$$
The lower side products agree. In the upper strip $U_e T_j^U(k)$ differs from $T_i^U(k)U_e(b)$ by at most the sum of its face chords, and similarly for $B$ with the very same top edge. Multiply the first comparison on the left by $F_i$ to get (5). In particular
$$
 |A_i-A_j|\le |F_i U_e-B_e F_j|+|U_e-B_e|+2|1-\widehat B_e|.
$$

## 2. An interpolation with an integrable singularity

For $0\le v\le1$ use principal quaternion powers and put
$$
 H_v(A)=r^v(r^{-1}A)^v.
$$
At the null cut choose any fixed branch, defining $H_v(1)=1$ throughout. The endpoints are $1,A$. For fixed $A,D$ and $v,v+w$ in the interval,
$$
 \begin{aligned}
 E_r|H_v(A)-H_v(D)|^2&\le(\pi^2/2) |A-D|^2,\\
 E_r|H_{v+w}(A)-H_v(A)|^2&\le(\pi^4/6) w^2 |A-1|^2.
 \end{aligned}                                                        \tag{6}
$$
Indeed, in polar coordinates $x=\cos t+u\sin t$ the radial and angular length elements are $dt$ and $\sin t\,|du|$. For $x\mapsto x^v$ the derivative norm is at most $1/\sin t$, since both $v$ and $\sin(vt)$ are at most one. For the principal log it is at most $t/\sin t$. Their squared bounds have Haar means $2$ and $2\pi^2/3$ by the density $2\sin^2 t/\pi$. Integrate the derivative on a shortest constant-speed arc after left translation by $r^{-1}$. Almost surely the arc avoids the cut because the possible exceptional translators lie on a curve. Cauchy and Haar invariance bound the mean squared image chord by the corresponding mean times squared arc length, which costs at most $\pi^2/4$ times squared chord. This proves the first estimate. For the second, the derivative of $e^{vX}e^{vY}$ in $v$ has norm $|X+Y|$ where $X=\log r$, $Y=\log(r^{-1}A)$. Use the log estimate on the arc from $A$ to $1$.

At height $k<b$ use $g_i(k)=m_i(k)^{-1} H_{k/b}(A_i)m_i(k)$, and set $g_i(b)=1$. We use $U^g_e=g_i U_e g_j^{-1}$. The side and bottom gauges are one. For a strict column the vertical squared discrepancies from $B$ are precisely the squared increments in (6) at mesh $1/b$, including the final increment since $F_i U_{i,\rm top}=B_{i,\rm top}$. Thus their expected sum is at most $\pi^4 |1-F_i|^2/(6b)$ per column. For a horizontal edge as in (5),
$$
 |U_e^g-B_e|\le |U_e-B_e|+|H_{k/b}(A_i)-H_{k/b}(A_j)|+2|1-\widehat B_e|.
$$
Put $\sigma=b\sqrt{S(U)+S(B)}$. The two discrepancies in (5) each have edge $\ell^2$ norm at most $\sqrt2\,\sigma$, summing $4k$ or $4(b-k)$ over $1\le k<b$ per strip. By (3) and $S(B)\le S(U)$ the norm of $1-\widehat B$ is at most $3\sigma/\sqrt2$. Hence the norm of $A_i-A_j$ over the horizontal edges is at most $5\sqrt2\,\sigma$. By (6) and the triangle inequality in the joint edge and seed norm, the horizontal cost in (2) is at most $(4\sqrt2+5\pi)^2\sigma^2$. The vertical cost is at most $(\pi^4/3)\sigma^2$ by (4). Their sum gives (2), since $2[(4\sqrt2+5\pi)^2+\pi^4/3]<1000$.

The fixed choice $r=1$ does not satisfy the uniform first comparison in (6). Two quaternions approaching $-1$ on opposite axes have square roots approaching opposite points.

## 3. Use the new coordinates only for the order calculation

Let $M_i$ be the sum of the mixed actions on nonwall spatial edges from time $i$ to $i+1$. Use $C=1000b^3$, and choose reference pins with conditional interior law $Q$ satisfying
$$
 \log E_Q \exp\left(\frac{\beta}{12}\sum_{i=1}^{L-1}(S_i+M_i)\right)\le CL.    \tag{7}
$$
The wall argument obtains such pins except at thermal price $e^{-L}$ by [RC55 §3](rare55.md) and Markov. This is a single test. By Jensen the corresponding paired action moment at $\beta/24$ under $Q\otimes Q$ has the same log bound. The deterministic axial reconstruction in [the wall argument (2)](wall56.md) then supplies its original moment with $\lambda=1/(2000b^3)$, since $32/2000<1/24$ and the last spatial pin is shared.

Consider the two independent paths for any two choices of pins. Write
$$
   D=\sum_{t=s+1}^{L-s}(S_t+S'_t+M_{t-1}+M'_{t-1}).
$$
This only reads the core $[s,L-s]$. Under either final order
$$
       \Pr\{\beta D>24(3C+10)L\}\le e^{-L}.                               \tag{8}
$$
Otherwise condition the pair on that event. Its core entropy relative to the corresponding $Q\otimes Q$ marginal is at most $(2C+9)L$ by [the wall argument (3)](wall56.md). The entropy inequality with (7) bounds its expected $\beta D$ by $24(3C+9)L$, impossible. This step still uses the old axial coordinates.

Draw independent $r_t$ at core times. For a **fixed** such sequence, transform spatial rows as above in the core, using identity gauges elsewhere. Transform each free temporal link by $V'_{t,i}=g_{t,i}V_{t,i}g_{t+1,i}^{-1}$, with the prime here denoting the changed integration coordinate. Since $s\ge2$, neither pinned row changes, including any pinned temporal links. The wall stays fixed. Keep the old axial spatial coordinates $U_t$ as row labels, evaluating the spatial links as $U_t^{g_t}$, and use the transformed temporal links as the other row labels. Conditional on spatial coordinates this change preserves product Haar. It is unnecessary to assume Haar on all the transformed spatial links. The new integrand equals the original by gauge invariance, and each crossing is still a dot product between functions of consecutive row labels. In particular $W^g_{t,e}$ is computed from $U_t^{g_t}$ and the new temporal variables of row $t$ only.

With this product reference the signed order identity of [XS56 §3](swap56.md) applies at every fixed sequence of seeds, using the raw mixture of the two final orders. Its absolute value is at most the expectation of $\prod_i |\tanh J_i|$, where
$$
    |J_{t-1}|=\tfrac{\beta}{2} |\langle\Delta W^g_{t-1},\Delta U^g_t\rangle|
      \le \beta\big(\|\Delta U^g_t\|^2+M_{t-1}+M'_{t-1}\big) .               \tag{9}
$$
Here $\Delta$ compares paths and the norm sums squared chords over edges. The inequality uses $\|W^g_{t-1}-U^g_t\|^2=2M_{t-1}$ pathwise and Cauchy. Absolute bond magnitudes are unchanged by interchanging row labels. Pull this expectation back to the original paths before averaging in the seeds. The raw mixture is now independent of the seeds and (8) applies.

For each fixed original pair, discard the factors outside $s<t\le L-s$ in the product. In (9) the **upper bound** for $|J_{t-1}|$ depends only on $r_t$, since the original mixed actions are gauge invariant. Thus the corresponding upper bounds on the factors are independent under the seed average. By concavity of $\tanh$ on the positive half-line and (2),
$$
 E_r\prod_i|\tanh J_i|\le
 \prod_{t=s+1}^{L-s}\tanh a_t,\qquad
 a_t=\beta[2000 b^2(S_t+S'_t)+M_{t-1}+M'_{t-1}].
$$
No independence of the original paths across time is required. Off the event in (8),
$$
 \sum_t a_t\le 2000 b^2\cdot24(3C+10)L\le 145000000\,b^5 L .
$$
Use concavity of $\log\tanh$ on the $L-2s\ge L/2$ factors and $-\log\tanh x\ge2e^{-2x}$ for $x>0$. The product is at most $\exp(-L\exp(-580000000\,b^5))$, also true when a factor vanishes. Adding (8) proves (1) for augmented pins, and integration gives the spatial version as in SW56. The randomization is in the proof alone. Choosing a different order-dependent gauge after conditioning on unordered pairs would not justify the identity.

## 4. Sharp spatial cost

Take the identity wall, $B=1$ and $\theta_{xy}=\sin(\pi x/b)\sin(\pi y/b)$. Start with identity horizontal links and vertical links $\exp(\mathbf i\theta_{xy}/b)$ at all heights, for a fixed imaginary unit quaternion $\mathbf i$. The action is at most $2\pi^2/b$. In fact the $xy$ faces are flat and the other faces have angles at most $\pi/b^2$ on $2b^2(b+1)$ faces. The squared chords from one of all column products sum to at least
$$
        \frac4{\pi^2}\sum_{x,y=0}^b \theta_{xy}^2=\frac{b^2}{\pi^2}.
$$
A gauge equal to one on the boundary cannot change those products. In axial coordinates all of this cost sits on the last vertical links, requiring order $b^3$ times the action in general. Under any boundary-fixed gauge the total squared vertical chords still cost at least $1/b$ of that sum by the triangle inequality and Cauchy. This forces order $b^2$ in (2), even after averaging over gauges. It does not establish optimality of (1).

[Finite diagnostics](wallgauge56.py) · [output](WALLGAUGE56.txt). These exercise noncommuting strips, frames, temporal integration coordinates, the cut and failures under altered conventions. They certify no uniform bound. Control of the remaining wall heat and nontrivial continuum matching are open.
