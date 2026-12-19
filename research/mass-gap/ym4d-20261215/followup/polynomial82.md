# PO82. A uniform exterior estimate for polynomial Wilson readings

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof. Compare [CU52 §§2–3](continuum52.md), [ET54 §2](tail54.md), [QR54](exterior54.md), [AP80](adjacent80.md). The first-difference proof below uses just the Wilson Gibbs rule and translations. The undifferenced estimate uses [TR78 (5)](trace78.md) in the ergodic components. Independent verification open.

## 1. Statements

Use the stationary isotropic four-dimensional pure SU(2) Wilson law at $\beta\ge1$, weight $\exp(\beta\sum_p L_p)$ with $L_p$ the plaquette half trace and probability Haar on links. Write $\mathcal I$ for joint translation invariants and $Y_R$ for all links except those internal to the vertex box $[-R,R]^4$. Fix a real polynomial $f$ in quaternion entries of a fixed finite set of links tangent to a coordinate hyperplane through zero, invariant under vertex gauges. Write $F$ for its reading and $\tau$ for one step normal to this hyperplane. For $R$ large enough to enclose the support, with constants depending only on the polynomial and its placement,
$$
 \boxed{\quad E|E(F-\tau F\mid Y_R)|^2\le C_f/R.\quad}                 \tag{1}
$$
For one spatial plaquette $F=L_p$ at the origin we obtain, with absolute $C$,
$$
 \boxed{\quad E|E(F\mid Y_R)-E(F\mid\mathcal I)|^2
                \le C\sqrt{\log(eR)/R}.\quad}                         \tag{2}
$$
This applies also to a fixed polynomial on any fixed planar loop, with its own constant. For a fixed hyperplane polynomial with only one available normal the corresponding right side is $C_f R^{-1/3}$. The estimates are uniform over $\beta\ge1$ in lattice units for these fixed marks. They do not cover a sequence of loops of increasing lattice diameter or the log densities of a whole slice.

## 2. A finite polynomial on one side of a crossing

For $q$ active links, $x,y\in(S^3)^q$, put $C(x,y)=e^{\beta x\cdot y}$. The real feature vector indexed by multi-indices of $4q$ coordinates is
$$
 \phi(x)_a=\frac{\beta^{|a|/2}x^a}{\sqrt{a!}},\qquad
 \langle\phi(x),\phi(y)\rangle=C(x,y).
$$
For a real polynomial $g$ there is a vector $\psi_g(y)$ such that
$$
 \begin{split}
 \langle\phi(x),\psi_g(y)\rangle &= C(x,y)g(x),\\
 \langle\psi_g(x),\psi_g(y)\rangle &=
     C(x,y)\sum_a\frac{\partial^a g(x)\partial^a g(y)}{a!\,\beta^{|a|}} .
 \end{split}                                                         \tag{3}
$$
Indeed set $\psi_g(y)=g(\beta^{-1}\partial_y)\phi(y)$ in the ambient Euclidean variables. The factorial series and all fixed derivatives converge in norm on compact sets. The first formula is differentiation of the exponential. Apply the operator on the other argument and expand by Leibniz for the second. No bounded multiplier on the entire feature space is assumed.

Let $d\ge1$ bound the degree of $f$. There are constants $c_0,c_1,C_f>0$ such that for $M=\max(1,\lfloor c_0\beta\rfloor)$, $|t|\le c_1\beta$,
$$
 g(x)=(1+t f(x)/M)^M>0,\quad
 |\log g(x)-tf(x)|\le C_f t^2/\beta,\quad
 \sum_a\frac{|\partial^a g(x)/g(x)|^2}{a!\,\beta^{|a|}}
       \le e^{C_f t^2/\beta}.                                         \tag{4}
$$
Choose $c_1$ small after $c_0$ so $|tf/M|\le1/2$. Taylor's inequality gives the log bound since $M\ge c_0\beta/2$. To prove the last bound expand
$$
 \frac{g(x+z)}{g(x)}
   =\left(1+\frac{t}{M+t f(x)}[f(x+z)-f(x)]\right)^M .
$$
The sum of absolute coefficients of the bracketed polynomial is bounded by a constant and it has no constant term. Thus at degree $1\le k\le dM$ the sum of absolute coefficients of the ratio is bounded by
$C^k\sum_{l=1}^k |t|^l/l!$, with $C$ independent of $c_0,c_1$. In the squared norm in (4) the weight on a squared Taylor coefficient is $a!\beta^{-k}\le k!\beta^{-k}$. By Cauchy the nonconstant part is at most
$$
 \sum_{k=1}^{dM} A^k k!\beta^{-k}
                    \sum_{l=1}^k |t|^{2l}/(l!)^2,\qquad A=2C^2 .
$$
For $M\ge2$, $k!/l!\le(dM)^{k-l}$. Choose $A d c_0\le1/2$. Sum first in $k\ge l$ for the upper bound $2(e^{A t^2/\beta}-1)$. For $M=1$ use the finite sum with $k\le d$ and $\beta\ge1$ to bound it by $C_f(e^{A t^2/\beta}-1)$. Enlarge the exponent to get (4).

## 3. Many marks with separate coefficients

In the direction of $\tau$ use a finite cylinder with periodic spatial rows and open time. Gauge away the time links successively from the initial row. This preserves product Haar and the readings on every row by gauge invariance. The transfer has kernel $T(x,y)=D(x)C_{\rm all}(x,y)D(y)$ with $D$ the exponential of half of the spatial action and $C_{\rm all}$ the crossing exponential for the whole row. It is $V^*V$ where the columns of $V$ are $D(x)\phi_{\rm all}(x)$.

On a step choose disjoint translates of the active links with real coefficients $t_b$ in (4). Replace their factors in the columns of the **second** copy of $V$ by $\psi_{g_b}(y_b)/g_b(y_b)$. Call the resulting map $W$. Tensoring (3) gives the positive kernel
$$
   (V^* W)(x,y)=T(x,y)\prod_b g_b(x_b)/g_b(y_b).
$$
By Cauchy in (3) and (4), the absolute kernel of $W^*W$ is bounded by $T(x,y)\exp(C_f\sum_b t_b^2/\beta)$. Kernel domination against absolute functions then bounds its norm. As $\|V\|^2=\|T\|$, the transfer with the actual multiplier $\exp(\sum_b t_b[f(x_b)-f(y_b)])$ has norm at most
$$
                 \|T\|\exp(C_f\textstyle\sum_b t_b^2/\beta) .         \tag{5}
$$
Indeed its kernel is positive and the log comparison in (4) pays for both ends. In particular the cost is quadratic even with different signs at different sites. Leaving the two end multipliers separate and taking their suprema would instead cost order $\sum_b |t_b|$.

Tile a box of side $n=\lfloor R/2\rfloor$ by interior translates $G_b$ of $F-\tau F$ with fixed pitch sufficient for disjointness on each step. There are $m\ge c_f R^4$ translates for large $R$. Let $Z$ be all links outside the internal links of this box. Given $Z$, for any coefficients in range,
$$
  \log E[\exp(\textstyle\sum_b t_b G_b)\mid Z]
        \le C_f\beta R^3+(C_f/\beta)\sum_b t_b^2 .                    \tag{6}
$$
To see this, remove the boundary plaquettes and put periodic spatial boundaries on the free cylinder, adding unused links with probability Haar. Only $O(R^3)$ bounded action terms change, both in the integral and in its normalization. All marks avoid the seam. On the cylinder multiply (5) in time, using the endpoint vectors $D$. For $h$ steps the unmarked integral is $\langle D,T^hD\rangle\ge\|T\|^h\langle D,v\rangle^2$ for the positive unit top eigenfunction $v$, since $T\ge0$ in operator order. The kernel ratio bounds $\max v/\min v\le e^{C\beta R^3}$ by the eigenfunction equation, and $D$ has the same type of bound. Hence $\|D\|^2/\langle D,v\rangle^2\le e^{C'\beta R^3}$. This proves (6) with no spatial-volume term accumulated at every step.

Now choose $t_b=c\beta E(G_b\mid Z)$, fixed in the conditional integral. This is allowed by boundedness and sufficiently small $c=c(f)>0$. Conditional Jensen in (6) gives $\sum_b |E(G_b\mid Z)|^2\le C_f R^3$ by absorption. Each radius-$R$ box about the translated origin contains the tiled box, hence each such exterior is contained in $Z$. Project down, average over the $m$ placements and use stationarity to prove (1), covering smaller radii by boundedness.

## 4. Two independent directions of translation

First work in a jointly ergodic component. A plaquette has two perpendicular coordinate normals. For $1\le H\le R/8$ take the square average $\bar F$ of its translates by $i,j=0,\ldots,H-1$ along those normals. Use the same $Y_R$ for all translates. By (1) and exterior inclusion with radius $\lfloor R/2\rfloor$, telescoping along both axes gives
$$
 E|E(F-\bar F\mid Y_R)|^2\le C H^2/R .
$$
For distinct translates the covariance is at most $C/(1+\max(|\Delta i|,|\Delta j|))^2$ in absolute value. Use the larger displacement as the time separation in TR78 (5). A tangential shift commutes with the positive plane transfer, so Cauchy on the two half powers bounds the pairing by the ordinary centered return. The two locations need not fit in one small cube. Summing by square shells gives $\operatorname{Var}\bar F\le C\log(eH)/H^2$. Project and take $H$ of order $(R\log(eR))^{1/4}$ to prove (2). With one normal the average has variance at most $C_f/H$ and one takes $H$ of order $R^{1/3}$.

The ergodic components retain the Gibbs rule and $\mathcal I$ is represented on each $Y_R$ by translating cylinder approximants outside the box, as in TR78 §3. The constants above are uniform over components, so disintegration gives the stated mixture bounds. This does not eliminate an invariant random mean. A decaying power for one fixed unscaled loop also gives no uniform lower edge of the transfer spectrum.
