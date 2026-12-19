# PC71. A Wilson path comparison on a full magnetic plane

19 December 2026 UTC. Input 71567b8a8. OpenAI Codex, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [PL70](plane70.md), [OS40](oneside40.md), [AT43](thin43.md) and the specified local estimates. Independent verification open.

Use ordinary four-dimensional isotropic periodic Wilson SU(2), action $\lambda^2\sum(1-\operatorname{Re}U_p)$ in probability Haar with half trace, $\lambda=\sqrt\beta\to\infty$. Write $\lesssim$ allowing fixed powers of $J=\log(2\lambda)$. For any fixed $0<\epsilon<1/5$ take
$$
             \lambda^{79/100}\le m\le\lambda^{1-\epsilon}.          \tag{1}
$$
Use a fixed $O(m)$ lift, all periods even and larger than a sufficiently large fixed multiple of $m$. On one coordinate hyperplane let $|w_x|\le C/m$ at marked positive faces based at $x$, with bounded multiplicities. Use two deterministic path lists $P,Q$ to those bases as in PL70, with common root, finitely many families each having a common trunk, monotone continuations with bounded terminal steps, $O(J)$ runs and length $O(m)$. Monotonicity is coordinatewise with either sign allowed. Then for $F_x^P=\lambda\operatorname{Ad}_{P_x}\operatorname{Im}U_x$,
$$
              \boxed{\ \left\|\sum_x w_x(F_x^P-F_x^Q)\right\|_1
                                  =o(1).\ }                        \tag{2}
$$
The estimate is uniform at fixed geometric constants. The exponent $79/100$ ensures the inner patches fit. The target here is the upper end of the range.

## 1. Input scales

Use dyadic
$$
 R\asymp c\lambda^{3/4},\qquad u\asymp c'\sqrt\lambda,\qquad
 l\asymp\sqrt\lambda,\qquad K_a(v)=(1+|v|)^{-3}1_{|v|\le C a}.
$$
All large and small fixed constants are chosen for the indicated inclusions. At every required fixed moment order, loops of the stated complexity of side $j\le Cm$ have scaled chord cost $\lesssim j^{1/2+\eta}$, with $\eta=\epsilon/10$. Use AT43 (1) as extended to unequal even periods in [CS43 §3](seed43.md). It requires $4b$ below the shortest period for the long side $b$, and $b\le\beta$. The third direction for the excursion can be any remaining axis. The endpoint displacement uses only the corresponding even transfer circle and the finite iteration exchanges the displacement axis with the excursion axis. No equality of periods or limit of their ratios is needed. Take fixed iteration index with $1/(2k+2)<\eta$ and failure power larger than the required moment order, using the trivial chord bound on failure. Sort signed runs by rectangular swaps preserving order on each axis. All maximal intermediate displacements fit by the fixed margin. For sides $\le C\lambda^{2/3}$ use [SR40 (1)](surface40.md) for the sharper $\lesssim\sqrt j$ through every needed fixed multiple of logarithmic moment order.

Use PL70 (3) at each $x$ with the centered unrestricted singleton of radius $R$, same tree for all colors. Thus a scalar entry of the sum in (2) equals
$$
 \mathcal D a+\sum_{x,\alpha} w_x
         \big(c_{x\alpha} A^x_\alpha+D^x_\alpha c_{x\alpha}/\lambda\big),
 \qquad a=\sum_{x,\alpha} w_x c_{x\alpha}d^x_\alpha .               \tag{3}
$$
Here $\mathcal D$ is the adjoint of the scaled left derivative $\partial=X_{\rm left}/\lambda$ in the true law, $D^x_\alpha$ a raw generator with field $d^x_\alpha$ (scalar potential bounded by $C K_R$ times a transported color), $A^x_\alpha$ the singleton residual and $c$ the difference of rotations to the two paths tested against that color, **without** multiplication by $\lambda$. Put $b=m^{1/2+\eta}/\lambda$. At fixed moment orders $\|c\|\lesssim b$ and the scaled gradient costs $O_{\log}(\sqrt m/\lambda)$ pointwise. A residual known in second norm can always be used through $2+C/J$ at the same cost up to logs by interpolation with its polynomial deterministic bound. In particular one can use a residual in first-norm products with a fixed-order factor and a logarithmic-order factor by Hölder. No logarithmic-order extension of AT43 is used.

## 2. Divergence and product derivative

Let $W_x$ sum the absolute weights at a site. By the plane support, for $a_0\le C m$,
$$
 \|W\|_{\ell^1}\le C m^2,\quad
 \|W\|_{\ell^2}\le C\sqrt m,\quad
 \|K_{a_0}*W\|_\infty\lesssim 1/m,\quad
 \|K_{a_0}*W\|_{\ell^2}\lesssim\sqrt{m a_0}.
$$
Indeed sum $K_{a_0}$ on one layer and count the layers in the support. In [H37 (8)](heat37.md) the counting second norm of entrywise fourth norms of $a$ costs $\lesssim b\sqrt{mR}$ and the scaled gradient costs $\lesssim m\sqrt R/\lambda$ in Hilbert–Schmidt second norm. Thus the one-link bracket and the final holonomy discrepancy in the Hessian cost together
$$
           \lesssim b m^{3/2}R/\lambda^2+b^2 m R/\lambda.
$$
The transported curl costs $\lesssim b(\sqrt m+\sqrt{mR}\,R^{1/2+\eta}/\lambda)$ in norm by summing the four insertions in each summand's own inner tree. Its ordinary curl kernel has logarithmic first norm. The mismatch uses the loop input at $R$ in fourth norm together with $c$ in fourth norm.

In the reversed gradient product, two outer derivatives cost $\lesssim m^2/\lambda^2$ by H37 (10) as in PL70 §2. Two inner derivatives cost $\lesssim b^2m^2R/\lambda^2$ by the full gradient estimate restricted to those terms. For one of each save the length of the output-dependent inner path. The inner entry at $(y,z)$ costs in second norm
$$
       \lesssim (b/\lambda)\sum_x W_x K_R(y-x) L_{xy}(z)
$$
for its path counts. Sum over $z$ against the reversed outer entry, whose path count at $y$ does not depend on $z$. The sum of $K_R(z-x')L_{xy}(z)$ is log-bounded. The result is at most
$$
   C J^C(b/\lambda^2)\|K_R*W\|_\infty\sum_x W_x m
                               \lesssim b m^2/\lambda^2 .
$$
All square costs tend to zero. For instance the curl's first term is $m^{1+\eta}/\lambda$ and two inner derivatives cost at most $C J^C m^{3+2\eta}R/\lambda^4$. This proves $\|\mathcal D a\|_2=o(1)$.

For the product derivative, a varying edge in a monotone continuation at distance $h-1$ from its endpoint has suffix of length $O(h)$. Use [SF40 (5)](suffix40.md) as in PL70 §2. The bracket vanishes at alignment and costs $\lesssim h^{1/2+\eta}/\lambda$ on that suffix by centering, before the $1/\lambda$ in (3). Sum against $O(h^{-2})$ per dyadic shell. On a common trunk sum first in $x$ at cost $\lesssim1/m$ per occurrence. The total cost is $\lesssim m^2/\lambda^2+1/\lambda$.

## 3. Keep the small rotation in the third integration

Use the **original** outer terms of OS40 (3)–(5) at radius $R$ to expand $\lambda A^x_\alpha$. Keep the local sum through $l$, and place the annulus, all exterior shells and the inner real errors in the remainder. Its second norm is
$$
                 \lesssim\lambda/R^2+l^{-1}+\lambda^{-1/2}
                                +l/\lambda\lesssim\lambda^{-1/2}.
$$
This uses only the shell and cutoff estimates of OS40 §1, for which [UF71 §1](upper71.md) also gives the signed shell calculation (without clamping take ordinary descents). Thus in (3) its contribution costs $\lesssim m^2 b/\lambda^{3/2}$ by Cauchy.

For the retained sum divide $W$ by $m^2$ first. Its terms before restoring $m^2/\lambda$ have coefficient $c$ times the inner scaled word and a rotation at $z$, with weights bounded by $C m^{-2} W_x K_l(z-x)$. Write $h=1+|z-x|$ and $t=t_{xz}\le C h$ for the centered local side. The word and its scaled gradient cost $\lesssim\sqrt t$ at logarithmic orders by SR40 and suffix counting. Apply the third singleton at $z$ at radius $u$.

* Its residual costs $\lesssim b l/\lambda$ by [CT34 §6 (8)](collar34.md), Hölder and $\sum_z K_l(z-x)\sqrt t\lesssim l$ from seam counting. The derivatives of the inner word and rotations other than $c$ cost the same by the aligned same-color calculation of PL70 §3. The short suffix compares colors within $O(t)$ by centering. The common prefix retains a deviation.
* A derivative on $c$ may lose $b$. Its cost is $\lesssim 1/\lambda$ because [CW40 (5)](carry40.md) gives $\sum_{z:\,h\asymp j}K_l(z-x)\sum_{y\ {\rm on\ paths}} K_u(y-z)\lesssim1/j$ on each dyadic shell, and $\sqrt t\le C\sqrt j$. This estimate needs only linear growth of path counts in balls up to logs.
* In the divergence both the coefficient and its scaled gradient now cost $\lesssim b\sqrt t$ in second norm, using fixed fourth moments and $\sqrt m/\lambda\le b$. Apply [DA33 §1](divergence33.md) and Minkowski, convolving with the plane weights first. The cost is
$$
  \lesssim b m^{-2}\|K_u*W\|_{\ell^2}
                 \|K_l(v)\sqrt{1+|v|}\|_{\ell^1}
       \lesssim b m^{-3/2}\sqrt u\, l^{3/2}.
$$

Restoring the factor gives total cost for the residual term of (3)
$$
          \lesssim m^2 b/\lambda^{3/2}+m^2/\lambda^2+\sqrt m\, b
                        =o(1).
$$
Replacing $c$ by a unit bound in this divergence would lose the assertion. This proves (2).

## 4. Diffuse cutoff

For weights $O_K(m^{-2})$ in a fixed $O_K(m)$ box the path change is $o_K(1)$ in first norm by applying (2) on each layer after multiplying by $m$, then summing with $1/m$. In particular for the smooth annulus weights $w=\psi*q$ of [RT70 (4)](rate70.md), at enlargement $K$ the norm of the single list is at most $C/K^2+o_K(1)$ with absolute $C$. Indeed $|w|\le C m^2/(Km)^4$, with two differences bounded by $C m^2/(Km)^6$ by the smooth cut Green formula and $\|q\|_{\ell^1}\le C m^2$. Use the time-odd pairing in the first axis of each orientation, with weights $(w_t+w_{t-1})/4$ for the pair at $t,t-1$. The unmatched weights are a second difference divided by four up to sign. Their second-norm cost tends to zero by [IM69 (4)](image69.md), with first norm $O_K(1)$ and counting second norm $O_K(m^{-2})$. Its proof uses the centered singleton at $u$ and still applies since $u\sqrt m/\lambda=O(1)$. The row estimate and even-lag sign of [EP68 §3](endpoint68.md) give the absolute bound $C\|w\|_{\ell^2}\le C/K^2$ in the paired paths. Take the period margin large enough for the constant-weight test and prepend a common path to the row origin. Comparison to each of the two new path families costs $o_K(1)$ as above. The weights can depend on the chosen enlargement but all paths and weights are deterministic.
