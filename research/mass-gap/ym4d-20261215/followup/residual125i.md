# RS125i. Exact order-two cost from the infinite pair to the ordinary circle

21 December 2026 UTC. Working proof in the torus limits of [RP125i](project125i.md) on its hypotheses and [TS73 (4)–(6)](seam73.md). No independent check. Unlike [OH125i](overlap125i.md), here both spatial exteriors are forgotten.

## 1. A difference of pressures on the actual pair

Use $x,y$ on the same spatial cube of side $L\ge4$ at times $0,j$, probability Haar, fixed finite positive $\beta$, $V=L^3$. Let $q_j$ be their true joint density in the infinite state, $\pi$ their common marginal. Write $A=P_L^j$, $G=G_{2j,L}$, and $w=e^{-G}A^2$ for the ordinary finite-torus pair at opposite points of the $2j$-circle, with **entrywise** square. For densities $p,r$ put $D_2(p\Vert r)=\log\int p^2/r$. Then
$$
 \boxed{\displaystyle
 G-S_{1/2}(\rho_D)-C\beta jL^2
 \le D_2(q_j\Vert w)
 \le G-S_\infty(\rho_D)+C\beta jL^2.}                             \tag{1}
$$
In particular at every integer $j\ge2$,
$$
         \lim_{L\to\infty}V^{-1}D_2(q_j\Vert w)=a(2j)-s_* .        \tag{2}
$$
Even for varying $2\le j=o(L)$, the difference of the two sides before taking the limit tends to zero. The entropy endpoints in (1) can differ at finite side. Their equality in rate follows from RP125i (5).

For comparison [EL79 (2)–(3)](likelihood79.md) treats the **mean** log ratio and requires ergodicity there for convergence of the log itself. The upper in (1) gives for every measurable event $E$
$$
             q_j(E)^2\le e^{G-s_* V+C\beta j L^2} w(E) .          \tag{3}
$$
It is one directional. A large value of the second moment can be carried by rare events. In particular (2) does not compute $D_2(w\Vert q_j)$.

## 2. Proof with both ends removed

Regard $C(x,b)=\sqrt{p_b(x)}$ as an operator from $L^2(\mu)$ to $L^2(dx)$, with $p_b$ the starting density given the starting exterior. Then $CC^*=\rho_D$. Use the exterior contraction $K$ of [OH125i (3)](overlap125i.md), absorbing its norm cost in $B=C_0\beta L^2$. We may take $K$ symmetric by transposing the one-step two-sided comparison on nonnegative functions and averaging before iterating. The stationary plane transfer and $P_L$ are symmetric. Let $H=CK^j C^*$, with nonnegative kernel. Integrating both exteriors in that comparison gives
$$
    e^{-jB}A(x,y)H(x,y)\le q_j(x,y)\le e^{jB}A(x,y)H(x,y).        \tag{4}
$$
There is no division by an exterior density. Since $A$ is strictly positive, $D_2(q_j\Vert w)$ differs from $G+\log\|H\|_{\rm HS}^2$ by at most $2jB$.

The upper is $\|H\|_{\rm HS}^2\le\|C\|^2\|C^*\|_{\rm HS}^2=\|\rho_D\|$. For the reverse, integration gives $1\le e^{jB}\operatorname{Tr}(A H)\le e^{jB}\|H\|_1$, where the last norm is the trace norm. The sum of the square roots of the singular values of $H$ is at most $2\|C\|_1$. Indeed $s_{2i-1}(H)\le s_i(C)^2$ by requiring the input to miss the first $i-1$ right singular vectors of $C^*$ and its image under $K^j C^*$ to miss those of $C$. These cost at most $2i-2$ conditions. Sum in pairs. The trace norm of $C$ is finite by TS73 (4), with $2\log\|C\|_1=S_{1/2}(\rho_D)$. Applying ordinary Hölder to the singular values gives
$$
 e^{-3jB}\le\|H\|_1^3
    \le\left(\sum_i\sqrt{s_i(H)}\right)^2\sum_i s_i(H)^2
    \le4e^{S_{1/2}(\rho_D)}\|H\|_{\rm HS}^2 .
$$
This proves (1) with an extra $\log4$ on the lower cost. It can also be removed. In fact $\sum_i\sqrt{s_i(H)}\le\|C\|_1$ by the product inequality. For a direct proof, the product of the largest $k$ singular values is the operator norm on the $k$-th exterior power, by applying a singular expansion to orthonormal wedge products. Submultiplication thus bounds that product for $H$ by $\prod_{i\le k}s_i(C)^2$. Taking logs gives partial-sum domination for $u_i=\log\sqrt{s_i(H)}$ by $v_i=\log s_i(C)$. For every finite prefix and real $t$, $\sum (u_i-t)_+$ is the largest partial sum of the translated list, allowing the empty sum, and similarly for $v_i$. Integrate against $e^t dt$ and increase the prefix. Zero singular values are omitted or have log $-\infty$. This yields the claimed bound without the factor two, proving (1) with absolute constants even at small coupling.

## 3. An optimized product and two likelihood tails

Let $\mathcal A(p)$ be the supremum of the Hellinger affinity of a joint law $p$ with any product of two probabilities. For $q_j$ this is the operator norm of its pointwise square root by positivity and by dropping singular mass. At fixed $j,L$,
$$
 \boxed{\quad
 s_*V-C\beta jL^2 \le -2\log\mathcal A(q_j)
 \le D_{1/2}(q_j\Vert\pi\otimes\pi)
 \le D_2(q_j\Vert\pi\otimes\pi)\le G+C\beta jL^2 .\quad}           \tag{5}
$$
Here $D_{1/2}$ is minus twice log affinity. For the first inequality integrate $\sqrt{q_j}$ against two nonnegative unit vectors $u,v$. Apply (4) and Cauchy with the same weight $u(x)v(y)$ to obtain
$$
   \left(\iint u\sqrt{q_j} v\right)^2
   \le e^{jB}\langle u,A v\rangle\langle u,Hv\rangle
   \le e^{jB}\|\rho_D\| .
$$
Use RP125i (3). The last inequality follows directly from $H(x,y)\le\sqrt{\pi(x)\pi(y)}$ by contraction. Monotonicity of Rényi divergence follows by log convexity of likelihood moments. The entire chain holds also with the full terminal row using [TS73 (7)](seam73.md) for the last bound and projection for the first. Thus every order from one half through two, even with optimization over product laws, has rate $s_*$ as $j\to\infty$, $j=o(L)$. This concerns the late limit of [FC80 (1)](cubes80.md). At fixed lag (2) has the thermal law in the denominator and does not resolve FC80 equality with the product in the denominator.

In particular, for $i=\log(q_j/(\pi\otimes\pi))$, $u>0$, under $q_j$ one has
$$
 \Pr(i\le s_*V-u)\le e^{(C\beta jL^2-u)/2},\qquad
 \Pr(i\ge G+u)\le e^{C\beta jL^2-u}.
$$
These follow by the negative half moment and positive unit moment. The same proof works for the full terminal row. Under [FR62 (7)](force62.md) a positive physical exponential rate would require both $s_*=0$ and exponential decay of (2) on the calibrated sequence. The subtraction only measures the second quantity.
