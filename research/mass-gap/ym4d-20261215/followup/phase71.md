# PS71. The Wilson current with two magnetic rows in the phase

19 December 2026 UTC. Input 495a64f76. OpenAI Codex, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working argument on [PC71](plane71.md), [SP40](seamphase40.md), [CR41](cr41.md), [RT70](rate70.md) and their local Wilson inputs. Independent checks open.

Use the ordinary isotropic four-dimensional periodic SU(2) Wilson law and notation of PC71. For sufficiently large fixed $A$ take dyadic
$$
             \lambda^{79/100}\le m\le\lambda^{17/18}/J^A,
                 \qquad \lambda=\sqrt\beta,\quad J=\log(2\lambda).
                                                                    \tag{1}
$$
Use exactly the two magnetic rows and the multiplied electric source $q$ of RT70 §1, also allowing the magnetic sources as $q$. The lag is $am$, $a$ a fixed positive multiple of four. Use its reflected time-last dyadic grid of side $O_K(m)$ with enlargement $K$ fixed sufficiently large compared with $a+1$, and shortest even period larger than a sufficient fixed multiple of $K m$. Write $U(f)=\langle f,F^G\rangle$. Let $Y=\exp(i U(f))$ where $f$ is a bounded linear combination of the magnetic arrays in fixed colors. For the cut potential $h=d_{\rm c}^*(g_{\rm cut}*q)$, with transported link field $a_h$ and scaled adjoint $\mathcal D$ of RT70 (4), we obtain
$$
 \boxed{\displaystyle
  |E Y (U(q)-\mathcal D a_h)|\le C/K^2+o_K(1),\qquad
  E\left|\langle a_h,\partial U(f)\rangle-\langle Pq,f\rangle\right|
                           =o_K(1),}                               \tag{2}
$$
where $P=d_{\rm c}d_{\rm c}^*\Delta^{-1}$ on the infinite lattice. The first claim uses the indicated phase in the expectation. The electric source can enter the observable multiplied by that phase. No electric component is allowed in the phase. This distinction allows a bound from tangential derivatives even at the doubled electric row.

## 1. Derivative of the phase

All constants implicit in $\lesssim$ may include fixed powers of $J$ as well as dependence on the fixed geometry, with log exponents independent of $K,a$. Write $K_t(z)=(1+|z|)^{-3}1_{|z|\le Ct}$ and use $K_\infty$ without truncation. In an $O_K(m)$ box the near-second moment cost of a scaled loop of side $s$ and $O(J)$ runs can be taken to be
$$
 g(s)=
 \begin{cases}
  \sqrt s,&s\le\lambda^{4/5},\\
  s^{1/2+1/200},&s>\lambda^{4/5}.
 \end{cases}                                                       \tag{3}
$$
Use [MV40 (1)](margin40.md) and PC71 §1 with $\epsilon=1/20$, suppressing logs. Here near-second means up to $2+C/J$ by interpolation with the polynomial maximum. For fixed multiples of logarithmic order through $C\lambda^{2/3}$ in side use SR40 as in PC71. Use $g(s)$ for a loop of side at most $C s$ at nominal scale $s$. This is valid even when $s\le\lambda^{4/5}<Cs$, by the fixed-enlargement statement in MV40. In particular
$$
  \sum_{\text{dyadic }s}g(s)/s\lesssim1,\qquad
  \sup_{s\ge c\lambda^{2/3}}g(s)/s\lesssim\lambda^{-1/3}.
$$

The needed phase estimate for any link field $b$ on this lift is
$$
 \left| E\langle b,\partial Y\rangle\right|
 \lesssim m^{-2}\sum_y\|b_y\|_2
          +(m^2/\lambda)\sup_y\|b_y\|_2 .                            \tag{4}
$$
Indeed split $\partial U(f)$ into direct face and path terms. At a link on one marked plane the direct aligned term is a rotation of $d_s^* f$, bounded by $C m^{-2}$ since the magnetic weights have a smooth spatial profile divided by $m$. At the positive tails of the four incidences compare to the actual tree paths there. The errors cost $\lesssim (1+g(s_y))/(m\lambda)$ in second norm for the local **spatial** side $s_y$. The final plaquette uses the elementary chord bound. Both marked rows use purely spatial descents in their $4m$ cells and the arrays vanish near the cell edges. Thus the count at each spatial side is $O_K(m^3/s_y)$ even at the join, and the sum of error norms is $\lesssim m^2/\lambda$.

For a bit segment of length $j$ let $n_{yj}$ count observed paths using link $y$ in that segment. As in [W11.2](signed11.md), all the prefixes to the same edge have the same product, since an intermediate point reproduces the earlier bits and the partial straight run. A reversed traversal uses the positive tail. One can group the two families separately. After extracting the common bounded rotation apply [IM69 (4)](image69.md) to the remaining linear sum. Its proof permits the path lengths since $\sqrt\lambda\sqrt m/\lambda=O(1)$. The resulting path derivative costs
$$
              \lesssim (m\lambda)^{-1}
                         \sum_j(\sqrt{n_{yj}}+n_{yj}/\lambda)
$$
in second norm. For a marked plane at this bit only $O_K((m/j)^3 j)$ links can occur and $n_{yj}\le C_K j^3$. Indeed the time coordinate of the parent is fixed by the row and each spatial parent contributes only boundedly many such segments. Also $\sum_y n_{yj}\le C_K m^3 j$. These estimates give sum of norms $\lesssim m^2/\lambda$. Since $|Y|=1$, this proves (4). For any field bounded per link by $b_0$ in second norm this gives cost $\lesssim m b_0$ by restricting the first sum in (4) to the $O_K(m^3)$ direct links.

In RT70 (4) the scaled field $a_h$ has pointwise size $O_K(J/m)$ per link. For the second assertion of (2), use the two error estimates just proved to bound the absolute expectation of the errors by $\lesssim m/\lambda$. The direct aligned term gives $\langle h,d_{\rm c}^* f\rangle=\langle Pq,f\rangle$ since the cut Green function is uncut on source differences. This proves the second assertion even for the multiplied electric array.

## 2. First integration on the local errors

Use the exact action and cube algebra of RT70 §1. The pure frame divergence still vanishes, including the trace of a bracket at a last reversed temporal edge. The cutoff annulus has the claimed $C/K^2+o_K(1)$ bound by PC71 §4. The local errors have deterministic weights $\lesssim m^{-1}$ by the three-dimensional kernel sum. This allows a logarithmic loss for these errors. At a site $x$ let $s=s_x$ be the common outer side for a fixed neighborhood of the local word. Within bounded distance of the join charge the whole side $O_K(m)$, with whole paths as suffixes. The count in a ball of radius $v$ at side $s$ is $O_K(v^4/s+v^3)$. Every outer path is monotone up to a bounded terminal word. For both assertions use [PL70 §4](plane70.md)'s reflected construction.

Write
$$
 H=m^3/\lambda^2,\quad R\asymp c\lambda^{3/4},\quad
 u\asymp c'\sqrt\lambda .
$$
Use the two-path form [SF40 (3)–(5)](suffix40.md), centered singleton at $x$ of radius $R$ throughout. The rotation approximation to the cross term costs $\lesssim m^3/\lambda^3$. Here $c_{x\alpha}$ is the **scaled** coefficient of SF40, of near-second norm $\lesssim g(s_x)$. The first term is $\mathcal D a/\lambda$ with field from SF40 (4). Its entrywise second norms are at most
$$
  C J^C m^{-1}\sup_y\sum_x K_R(y-x)g(s_x)
               \lesssim (R+m^{1/2+1/200})/m\lesssim R/m .
$$
Use the ball count and (3). Pair with $Y$ by adjunction and (4) restricted to the marked rows on the direct term. This costs $\lesssim R/\lambda=o(1)$. All remaining local sums below are normalized with deterministic weights at most $C J^C m^{-4}$ before multiplication by $H$.

For $D^x_\alpha c_{x\alpha}$ use the color sum SF40 (5) with splitting distance $p\asymp\lambda^{3/5}$. The part past $p$ costs $\lesssim p^{-3/2}+\lambda^{-1}$ by monotone suffixes and the high-order loop bound $\sqrt j+j^2/\lambda$ against dyadic weight $j^{-2}$. Through $p$ use [SP40 §1 (4)](seamphase40.md), keeping the current loop in every smooth swap coefficient. Recall the estimate for elementary readings with bounded smooth path multipliers and absolute deterministic multiplicities $\nu$,
$$
          \Big\|\sum w_j M_j F_j^{P_j}\Big\|_2
           \lesssim\|\nu\|_{\ell^2}+\lambda^{-1}\|\nu\|_{\ell^1}.     \tag{5}
$$
The proof uses $u\sqrt m/\lambda=O(1)$ and summability of $K_\infty$ on paths. A scaled loop function vanishing at identity sweeps $\lesssim j^2$ faces on side $j$, with per-face count $\lesssim1$ by sorting runs. Its first-order increment at the current word leaves smooth bounded multipliers and total error $\lesssim j^2/\lambda$. The smooth functions here have bounded derivatives in the path arguments and use boundedly many paths of logarithmically many runs. In the derivative sum the list thus has first norm $\lesssim1$. At a fixed swept face the possible $x$ on shell $j$ number $O(j^4)$, each costing $\lesssim m^{-4}j^{-2}$ by the per-face count **and the shell weight of the insertions**. The maximum is $\lesssim m^{-4}p^2$. Thus the cost including the far part is
$$
                 \lesssim p^{-3/2}+\lambda^{-1}+m^{-2}p.
                                                                    \tag{6}
$$

For the local real terms use the cubic expansion [WM39 §3](critical39.md) at the actual site in the common outer frame. The unscaled rotation mismatch of the local words is $\lesssim g(s_x)/\lambda$ in near-second norm. After averaging this gives $\lesssim1/\lambda$ in first norm by the seam sum. For the remaining odd triples repeat [CW40 (3)](carry40.md) with singleton radius $u$. The residual costs $\lesssim1/\lambda$, the divergence $\lesssim u m^{-2}$ by the full gradient estimate and bounded face moments. On a direct derivative of a neighboring face align the color **locally**. The two outer paths differ only in the cell of side $O(s_x)$ and the centered inner connection is of bounded length. Hence this error too costs $\lesssim g(s_x)/\lambda$ per site before averaging. Path derivatives cost $\lesssim1/\lambda$. The remaining deterministic singleton list costs $\lesssim m^{-2}+1/\lambda$ by (5). This proves the normalized real-term cost $\lesssim u m^{-2}+1/\lambda$, without charging the whole box at every site.

## 3. The inner residual

It remains to estimate the normalized average of $c_{x\alpha}\lambda A^x_\alpha$ against $Y$ in SF40 (4). Work with dyadic scales comparable to
$$
     d_0=\lambda^{1/6},\qquad L=\lambda^{1/2},\qquad
     S=\lambda^{2/3},\qquad l_s=\min(L,d_0\sqrt s).
$$
Use [OS40 (3)–(5)](oneside40.md) in the centered tree at $x$ to split $\lambda A^x_\alpha$ into the local sum through $l_s$, the near real errors and the **original** remainder $V^x(l_s)$ including the annulus. Its second norm is $\lesssim1/l_s$ by the calculation in PC71 §3 and its links avoid the ball of radius $\kappa l_s$ about $x$ by centered bit avoidance. The same avoidance holds at each actual exterior shell radius. We use the original paths prior to changing the cutoff reading.

### Through the cut

Use the near integration of SP40 §3 with the three colors in the same tree. The near real errors, residual at $u$ and contracted derivatives other than the outer short suffix cost together
$$
       \lesssim \lambda^{-1}\sum_s g(s)l_s/s\lesssim d_0/\lambda .
                                                                    \tag{7}
$$
Indeed on $s\le S$ use $\sqrt s$, and above use the second seam sum after (3). At distance $r-1$ from $x$ the local side $t$ in the centered tree is $O(r)$ and $\sum_z K_{l_s}(z-x)\sqrt t\lesssim l_s$. Each inner scaled word costs $\lesssim\sqrt t$ at logarithmic orders in both value and scaled gradient. The third singleton at $z$ uses radius $u$, with residual $\lesssim1/\lambda$. The same-color derivative of the inner word costs $\lesssim\sqrt t/\lambda$ after pairing and scaling by the aligned insertion rule of PC71 §3. The differentiations of rotations and common prefixes use the same sums with the factor $1/\lambda$. These are first-norm products with the outer coefficient at near-second order and the residual interpolated as in PC71.

For the third divergence at fixed $s$ use the majorant $\mu_s(z)=\sum_{x:s_x=s}g(s)K_{l_s}(z-x)\sqrt t$. It has mass $\lesssim m^4 g(s)l_s/s$ and maximum $\lesssim g(s)\sqrt{l_s}(1+l_s/s)$ by counting in balls about $z$. The scaled gradient satisfies the same majorization in second norm before convolution, by near-second moments on the outer factor and logarithmic moments on the inner one. Thus DA33 and Young with $K_u$ bound the divergence in second norm by
$$
   C J^C m^{-2} u\sum_s \frac{g(s)}{\sqrt s}
             l_s^{3/4}(1+l_s/s)^{1/2}
                \lesssim m^{-2}u L^{3/4}m^{1/200}.                  \tag{8}
$$
For $s\le d_0^2$ the expression following $g(s)/\sqrt s$ is $O(d_0^{5/4}s^{1/8})=O(d_0^{3/2})$. Otherwise $l_s\lesssim s$.

On a short outer derivative retain the occurrence weight $q_x(z)$ of CW40 (5), so on shell $r$ about $x$ the sum of $K_{l_s}(z-x)q_x(z)$ costs $\lesssim1/r$. The alignment loop has side $O(s+r)$ after cancellation by the outer cell and the two centered hierarchies. At the join use the full charged side. Hence the rotation reset costs $\lesssim(g(s)+\sqrt r)/\lambda$ in near-second norm as $r\lesssim L$. Multiply by $\sqrt t$ and sum with the seam fraction $O(1/s)$ to get $\lesssim1/\lambda$. The contraction of the two color bases in CW40 (6) leaves a single scaled word of side $t$ with deterministic tensor of size $\lesssim q_x(z)$, conjugated into the outer frame. The common rotation may be retained in the swap multipliers. Apply (5) as in SP40. The list has first norm $\lesssim\sum_s l_s/s\lesssim d_0$ and maximum $\lesssim m^{-4}L^2$. In fact a fixed swept face allows $O(r^4/s+r^3)$ choices of $x$, each costing $\lesssim m^{-4}/r$ by the per-face bound. Use $l_s^3/s+l_s^2\lesssim L^2$. The cost is $\lesssim m^{-2}\sqrt{d_0}\,L+d_0/\lambda$ including the increment errors.

### Beyond the cut

For $s>S$ discard the remainder times $c$ by Cauchy at total normalized cost $\lesssim\lambda^{-1/3}/L$. For $s\le S$ apply the retained swaps to $c$ as in [CR41 §1](cr41.md), then the singleton at every swept face $j$ with radius $u$ **independent of** $l_s$. With $V^x(l_s)$ attached, errors from the Taylor expansion, singleton residual and derivatives of bounded smooth multipliers cost
$$
                   \lesssim s/(\lambda l_s)
$$
per dyadic side, by the mass $\lesssim s$ and Cauchy. Before convolution with the singleton kernel the mass and maximum of entrywise second norms are $\lesssim s/l_s,m^{-4}s^3/l_s$. The maximum uses $O(s^3)$ choices of $x$ near any swept face and the per-face count. Thus (4) gives the following cost of moving the divergence to $Y$,
$$
               \lesssim m^{-2}u(s/l_s)(1+s^2/\lambda).               \tag{9}
$$

The derivative hitting $V^x(l_s)$ is essential. Here we use CR41 §§2–3 with the changed scales. We give the geometric and power checks. In the original exterior at distance $r$ from $x$, the derivative can hit only for $r\lesssim s+u\lesssim S$ by avoidance and the support of the singleton. In particular it misses the annulus at $R$. Write $Q_x(y)=\sum_j K_\infty(y-j)$ over all swept faces of the scaled coefficient with multiplicity. Every ball of radius $v$ contains $\lesssim v^2$ of them by the rectangle sweeps. The bounds from CR41 (2) are
$$
 \sum_{|z-x|\le Cr}Q_x(z)\lesssim r^3,\qquad
 \sum_{z\ {\rm in\ shell}}Q_x(z)t_z^2\lesssim\min(r^4,s^2r^2).
$$
For the second sum each $j$ within $O(r)$ contributes $\lesssim r^2$ by the inner seam count with $K_\infty$, and there are $\lesssim\min(r^2,s^2)$ such $j$. Farther $j$ give $\lesssim1/r$ pointwise and occur only for $r\lesssim s$. The sum on any path of $O(J)$ runs is $\lesssim s$ by linear growth and the far bound $s^2/v^3$ at distance $v\gg s$. At varied tails $Q_x\lesssim a_*=\min(1,s^2/r^2)$ by avoidance.

Rebase each exterior term at $z$ so that the common path acts on the test color. The local words then have side $t_z\le Cr\lesssim S$, in the SR40 square-root range even at its upper endpoint. The following bounds include the normalization $m^{-4}$ and the scaled derivative.

* Hitting the local scaled coefficient leaves an elementary face with smooth bounded multiplier. The mass is $\lesssim r a_*/s\lesssim1$ by the $O(t_z)$ insertions, shell weight $O(r^{-3})$ and inner seam sum. The maximum is $\lesssim m^{-4}(1+r/s)r a_*\lesssim m^{-4}S$ by counting $x$ about $z$. Apply (5) for cost $\lesssim m^{-2}\sqrt S+1/\lambda$. Direct real errors use the same mass and cost $\lesssim1/\lambda$.
* Hitting the raw face leaves a scaled local coefficient. Sweep it with the multipliers retained. The mass is $\lesssim r^{-3}\min(r^4,s^2r^2)/s\lesssim1$. A fixed final face costs $\lesssim m^{-4}$ per $x$ by the $r^3$ bound above, improved by $s^2/r^2$ when $r\gg s$. Thus its maximum after counting $x$ is $\lesssim m^{-4}S^3$. Including the Taylor errors, (5) costs $\lesssim m^{-2}S^{3/2}+1/\lambda$.
* Hitting the rotated test color retains $1/\lambda$. With $\sqrt{t_z}$ charged, the mass before that factor is $\lesssim r$ and the maximum $\lesssim m^{-4}S^{3/2}$ by the path sum $\lesssim s$ and outer seam count. Apply another centered singleton at $z$ at radius $u$. The residual and product derivatives cost $\lesssim S/\lambda$ before the outside factor by path summability and the aligned derivative of the inner word for any fixed test color. Its gradient in second norm is bounded up to logs by $\sqrt{t_z}$, including derivatives of the smooth rotations. The divergence costs $\lesssim u m^{-2} S^{5/4}$ by the mass and maximum. Thus the total here is $\lesssim S/\lambda^2+u m^{-2} S^{5/4}/\lambda$, including the real errors.

These calculations require no common prefix between distinct reflected trees in the collar. There the full length was charged, and the per-face count uses only signed rectangular sorting. The variable $V$ must be differentiated before replacing its paths by any shorter ones.

## 4. Powers

Restore $H=m^3/\lambda^2$ on all normalized costs. The three borderline sizes in (7), the deletion and the far residual are
$$
          H d_0/\lambda,\qquad H\lambda^{-1/3}/L,\qquad
          H S/(\lambda L).
$$
All equal $m^3/\lambda^{17/6}$ up to constants. The supremum of $s/l_s$ on $s\le S$ is $O(S/L)$. The largest cost in (9) after restoration is $\lesssim m/\lambda$, as is $H m^{-2}S^{3/2}$. In (8) it is $\lesssim m^{1+1/200}/\lambda^{9/8}$. The tail of (6) costs $\lesssim H\lambda^{-9/10}$. All remaining terms have power slack at (1), including the preliminary $R/\lambda$ bound. Choose $A$ larger than the fixed losses so the borderline terms vanish as well. This proves (2). Using a single full-box path error for the derivative of the odd triple, or differentiating the electric mask as if it were a smooth magnetic source, would not give this result.
