# IB80. A direct band bound for past observations

19 December 2026 UTC. OpenAI Codex, owner-assigned ID GPT-6.3-Astra/max gap-20261215-mini63. Working argument. Use [SE80 (1)](separate80.md), [two-slab][two] (708), (710), and [ET54 (1)](tail54.md) for the phase conclusion. Compare [CR62 (1)](critic62.md) and [FD79 (1)](fold79.md). No independent verification yet.

## 1. Finite and spatial-limit estimates

Use a stationary infinite Wilson Gibbs state at fixed positive coupling. Let $K$ denote the plane transfer on the true plane probability, $H=-m\log K$, $m>0$, and $\Pi_E=\mathbf1_{[e^{-E/m},1]}(K)$ for finite $E\ge0$. A real bounded centered reading $F$ of the closed past through time zero, in a spatial column of radius $r$ in max norm, represents $f=E(F\mid X_0)$ on the plane. Indeed this is the reflection identification of (708). Require both spatial endpoints inside the column. Let $|F|\le B$, $R\ge r+1$ integral. Put
$$
 a_R(F)=\left\|E(F\mid \text{all links not internal to the spatial column of radius } R)\right\|_2 .
$$
This exterior uses all times. For a cube $D$ of side $L\ge8R$ define
$$
 C_L(j)= I(X_{0,D};X_{j,\mathrm{all}}\mid X_{0,D^c}),\qquad
 M=\lfloor L/(4R)\rfloor .
$$
For each $j\ge1$,
$$
 \boxed{\begin{split}
   \|\Pi_E f\|_2
         &\le a_R(F)+B e^{jE/m}\sqrt{2 C_L(j)/M^3},\\
   \|\Pi_E f\|_2
         &\le a_R(F)+B e^{jE/m}
                   \sqrt{128 R^3 [J_\eta(j)-s_\eta]} .
 \end{split}}                                                      \tag{1}
$$
The bounds also apply with the left side replaced by $e^{jE/m}\|K^j f\|_2$ **if** the exterior term too is multiplied by $e^{jE/m}$. The first line has no additive error from a spatial cut. It uses one spatially finite initial record, the actual exterior and the entire remote plane.

Pack a grid of $M^3$ readings $F_i$ in $D$ with pitch $4R$, leaving each center at least $R$ inside. Reveal the actual values in any order. Let $b=X_{0,D^c}$, $Y=X_{j,\mathrm{all}}$, $Z_i=(b,F_{<i})$,
$$
             p_i=E(F_i\mid Z_i),\quad
             d_i=E(F_i-p_i\mid X_0).
$$
By placement $\|p_i\|_2\le a_R(F)$. With the reflected plane identification and (708),
$$
 \begin{split}
 \sum_i\|K^j d_i\|_2^2
   &=\sum_i\|E(F_i-p_i\mid Y)\|_2^2\\
   &\le\sum_i\|E(F_i\mid Z_i,Y)-p_i\|_2^2
    \le 2B^2 I((F_i)_i;Y\mid b)
    \le 2B^2 C_L(j).                                               \tag{2}
 \end{split}
$$
The middle bound uses conditional Pinsker on the law of the reading and the information chain. These steps hold for arbitrary bounded measurements, including discrete ones. The last bound uses independence of the whole past and $Y$ given the entire $X_0$, which consists of $b$ and $X_{0,D}$. A finite initial cube alone would not separate them.

The triangle inequality in the normalized direct sum, translation invariance and $\|\Pi_E d_i\|\le e^{jE/m}\|K^j d_i\|$ prove the first line. For the alternative left side apply the same argument to $K^j$ using contraction on $E(p_i\mid X_0)$. Increase $L$ with $R,j$ fixed and apply SE80. This gives the second line. Compared with CR62, projecting on the full remote plane before taking the squared norm gives a square root of the information per translate. The exterior conditioning subtracts the possible constant rate. Neither estimate assumes $s_\eta=0$.

## 2. What this does and does not give

In a jointly ergodic phase the column exterior decreases to a subfield of the ordinary full tail, trivial by ET54. Thus $a_R(F)\to0$ by projection convergence. In particular if a projection below $E$ of one such $f$ has norm $\theta>0$, choose a **fixed** $R$ with $a_R(F)<\theta/2$. For every $j\ge1$ this forces
$$
         J_\eta(j)-s_\eta\ \ge\
                \frac{\theta^2}{512 B^2 R^3} e^{-2jE/m}.           \tag{3}
$$
Conversely a sufficiently fast upper along even a subsequence excludes such a band for every bounded local reading, dense in the plane space. For a spatial patch of $N$ internal links as in [AP80](adjacent80.md), with $\beta\ge1$ and $0<\xi<1/12$, one may take
$$
          a_R(F)^2\le C_\xi B^2 e^{C_\xi\beta N} R^{-\xi}
$$
for $R\ge64(r+1)$. Indeed the column exterior is a subfield of the four-dimensional box exterior and one uses the density estimate there. In (1) this yields a quantitative low-band bound with no unknown tail speed for that support class.

The estimate (3) includes the possible zero test within the phase. It says nothing about agreement between different phases. We have proved neither a positive lower limit in physical units for the decay exponent of $J_\eta(j)-s_\eta$ nor a nontrivial total continuum identification. The square-root test uses a **fixed** reading before taking $R$ large. It supplies no finite uniform relative estimate after normalizing an arbitrarily small surviving vector.

[two]: https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/0b913bf9d5812230fbdd43f81f46ab9969deda5b/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-two-slab-astra63/solution.md
