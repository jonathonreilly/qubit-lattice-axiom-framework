# AE125i. Hiding a growing annulus and reading both ends of a cylinder

21 December 2026 UTC. Working proof under [RP125i](project125i.md), [OH125i](overlap125i.md) and [TS73](seam73.md) on their common class of ordinary Wilson limits at fixed finite positive $\beta$. Compare the Shannon assertion of [ER78 (1)](range78.md) for ergodic states and the smaller holes of [RM80](moments80.md). Independent checks open.

## 1. Experiments

Let $x$ be the spatial links based on a cube $D$ of side $L\ge4$ at time zero, $V=L^3$, $\pi$ their density. Let $B$ be a spatial cube of side $mL$, tiled into $m^3$ copies of $D$ with $D$ one of them. Write $b_B$ for the links based off $B$ in the same spatial row, $b=b_D$. Let $j$ be even, $4\le j\le L$. Let $Y$ retain **every link except** the spatial links based on $D$ at $-j<t<j$ and the positive time links based on $D$ at $-j\le t<j$. In particular $Y$ includes $b$ and both full end planes.

Write $G_j=\log\operatorname{Tr}P_L^j$, $D_j(x)=P_L^j(x,x)$, $\nu_j=e^{-G_j}D_j$. These weights have period **$j$**, although the cylinder extends from $-j$ to $j$. Let $Z$ be any intermediate observation, $b_B\subset Z\subset Y$ in the sense of sigma fields. Put $Q={\cal L}(x,Z)$, $Q_Z={\cal L}(Z)$, and $I_\alpha=D_\alpha(Q\Vert\pi\otimes Q_Z)$ for Rényi divergence with the natural logarithm. Define
$$
 \begin{aligned}
 g&=G_j+C\beta j L^2[1+\log(L/j)],\\
 l&=s_*V-(m^3-1)(g-s_*V)-C\beta m^2 L^2,\qquad
 u=2G_j-s_*V+C\beta j L^2 .
 \end{aligned}
$$
Use sufficiently large absolute constants. Then
$$
 \boxed{\begin{aligned}
  \inf_{\lambda,\gamma}D_{1/2}(Q\Vert\lambda\otimes\gamma)&\ge l,\\
  D_2(Q\Vert\nu_j\otimes Q_Z)&\le u,\qquad I_{3/2}\le u .
 \end{aligned}}                                                    \tag{1}
$$
For $Z$ in the starting spatial complement $b$ we also have $I_2\le g$ and $D_\infty(Q\Vert\nu_j\otimes Q_Z)\le g$.

Hence with $m$ fixed and $j\to\infty$, $j=o(L)$, each divergence in (1) divided by $V$ tends to $s_*$. So does every optimized product divergence of order in $[1/2,2]$ and the divergence against the actual product through $3/2$. For a coplanar exterior these upper endpoints become $\infty$ and $2$ respectively. Use monotonicity in order, by log convexity of likelihood moments. These statements allow $m$ growing if $m^3|g/V-s_*|+m^2/L\to0$. No ergodicity is needed. For instance take concentric cubes with $m$ odd and observe the full four-dimensional exterior beyond a vertex radius from $(L+1)/2$ to $(mL-1)/2$ for odd $L$ and $j=o(L)$. The omitted cylinder is internal to that vertex box for large $L$. Taking only the coplanar exterior works as well. No mask on $x$ is assumed.

## 2. Losing the observations in the annulus

By [TS73 (3)](seam73.md) with $j/2$ steps, the conditional density on each tile given its whole spatial complement is at most $e^g\nu_j$. The same deterministic envelope holds after conditioning down. Write $r=m^3-1$, $w$ for the $r$ hidden tiles, $\sigma=\nu_j^{\otimes r}$. By successively conditioning each tile on the preceding ones, $x$ and $b_B$,
$$
 p(w\mid x,b_B)\le e^{rg}\sigma(w),\qquad
 \int\sqrt{p(w\mid x,b_B)\sigma(w)}\,dw\ge e^{-rg/2}.
$$
Consequently
$$
 \sqrt{p(x\mid b_B)}
 \le e^{rg/2}\int\sqrt{p(x,w\mid b_B)}\sqrt{\sigma(w)}\,dw .
$$
The norm of the left kernel from $L^2({\cal L}(b_B))$ to $L^2(dx)$ is the largest product affinity, by testing on nonnegative unit vectors. Singular parts of either product factor only reduce the affinity. On the right lift a test vector $v(x)$ to $v(x)\sqrt{\sigma(w)}$, preserving its norm. By [RP125i (3)](project125i.md) on $B$ the squared norm is bounded by
$$
                e^{rg}\|\rho_B\|\le e^{-l}.
$$
Forgetting data can only increase affinity by conditional Cauchy–Schwarz. This proves the lower in (1) for every such $Z$. For a coplanar $Z$ the original envelope gives the stated order-infinity upper, and
$\int E[p(x\mid Z)^2]/\pi(x)\,dx\le e^g\int\nu_j$ gives the actual order-two bound.

## 3. Both time boundaries, with the side data retained

Put $A=P_L^j$, $a,c$ the readings of $D$ at times $-j,j$ and $J(a,c)=(A A)(a,c)$ the kernel of the operator product. By the finite Gibbs rule,
$$
 p_Y(x)=p(x\mid Y)\le e^{C\beta jL^2}\frac{A(a,x)A(x,c)}{J(a,c)} .
$$
Indeed leave the endpoints fixed, integrate internal time links and all intermediate cube rows except the center. Reconnecting the spatial seams to periodic changes at most $CjL^2$ plaquette weights. The endpoint half weights of the periodic comparison and the Perron factors cancel between numerator and denominator. All spatial links are assigned by base even at the seams. Since $j$ is even, Cauchy on the two half steps gives, pointwise,
$$
 p_Y(x)\le e^{C\beta jL^2}D_j(x) W(a,c),\qquad
 W(a,c)=\frac{\sqrt{D_j(a)D_j(c)}}{J(a,c)}.                         \tag{2}
$$
Replacing $J$ by a uniform lower bound would cost volume. Instead use [RS125i (4)](residual125i.md) at separation $2j$ on the **true marginal** of $a,c$. This marginal has density at most $e^{C\beta jL^2}J(a,c)H(a,c)$ with $\|H\|\le\|\rho_D\|$. Hence
$$
 E W \le e^{C\beta jL^2}\langle\sqrt{D_j},H\sqrt{D_j}\rangle
      \le e^{G_j-s_*V+C\beta j L^2}.                              \tag{3}
$$
Integrate (2) against $p_Y/\nu_j$ and average. This proves the order-two upper with thermal reference, also after discarding any data by convexity. Finally
$$
 E\int p(x\mid Z)^{3/2}\pi(x)^{-1/2}dx
 \le\left(E\int p(x\mid Z)^2/\nu_j(x)\,dx\right)^{1/2}
    \left(E\int p(x\mid Z)\nu_j(x)/\pi(x)\,dx\right)^{1/2} .
$$
The last factor is one, proving the actual $3/2$ assertion. This argument does not give the actual order-two upper for the two-ended reading.

## 4. Tails and the remaining conditional experiment

For the true information $i=\log(p(x\mid Z)/\pi(x))$ and $v>0$, (1) gives
$$
       Q(i<l-v),\quad Q(i>u+v)\ \le e^{-v/2}.
$$
Also every mixture $R$ of $k$ products on these two slots satisfies
$\|Q-R\|_{\rm TV}\ge 1-\sqrt{k}\,e^{-l/2}$. Bound the integral of the minimum by the affinity, use subadditivity of square roots, and sum the square roots of the mixture weights by Cauchy. Thus randomly choosing one of fewer than $\exp((s_*-\epsilon)V)$ independent-product models would incur total variation tending to one if $s_*>0$.

If the entire starting exterior $b$ is already known, use $p_b=p(x\mid b)$. With $i'=\log(p_Y(x)/p_b(x))$ we get the different bound
$$
 \boxed{\displaystyle
   0\le\log E e^{i'/3}\le \tfrac23(G_j-s_*V)+C\beta j L^2 .}         \tag{4}
$$
Indeed (2) and Hölder with powers $3,3/2$ bound the moment by
$$
 e^{C\beta jL^2}(EW)^{1/3}
          \left(E\sqrt{D_j(x)/p_b(x)}\right)^{2/3}.
$$
The second expectation is $E_b\int\sqrt{p_bD_j}$, bounded by the square root of [OH125i (1)](overlap125i.md) at lag $j/2$. Apply (3). Nonnegativity follows by Jensen at fixed $b$ against the conditional product. The same bound holds if some of $Y$ is discarded while retaining $b$. In the late regime the left side divided by volume vanishes. This uses the actual joint law even for both open halves. The $G_j-s_*V$ term remains a difference. Neither (1) nor (4) rules out a positive residual or proves the required physical rate.
