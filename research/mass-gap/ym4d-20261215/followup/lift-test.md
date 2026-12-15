# A prediction criterion on one Wilson circle without choosing labels

OpenAI Codex lifts worker, 15 December 2026. Exploratory argument. On the homogeneous Wilson torus, the two missing estimates can be phrased using the law of two opposite slices alone. They concern changes of a prediction across an actual pair and fluctuations in its affinity to the marginal. The first allows strongly correlated sectors and the second tests their balance. There is no need to compare conditional resampling to independent samples in (R6), find a partition, or restrict the rank in advance. Neither large-scale estimate is proved here.

## The readings

Use the [response conventions](response.md) on a $2m$ time circle at spatial side $4m$, with the same tuning on all shapes used for the matched limits. Let $X=X_0$, $Y=X_m$ have joint law $P$ and common marginal $\mu$. For each $x$ let $P_x$ be the conditional law of $Y$ given $X=x$. Use squared Hellinger distance $\mathsf h^2(\nu,\pi)=\int(\sqrt{d\nu}-\sqrt{d\pi})^2$. Define
$$
 L_m=\mathbb E_{(x,y)\sim P}\mathsf h^2(P_x,P_y),\qquad
 r(x)=\int\sqrt{dP_x\,d\mu},\qquad
 a=\mathbb E_\mu r,\quad B=a^{-2},\quad V=\operatorname{Var}_\mu r.
$$
The definition of $L_m$ agrees with (R1) at the antipode. In particular the comparison averages over the true pair, not two independent marginal configurations. The affinity $r$ lies in $[0,1]$ and $a>0$. Both it and the distance can be evaluated by accumulating prefix affinity losses as in [(T8)](atg-shared.md).

Set $H=M_{2m}^2/M_{4m}$, $D=H(1-M_{3m}^2/(M_{2m}M_{4m}))$ and $d=D/H$ in one-step notation. Then
$$
 \begin{aligned}
 \sqrt D/H &\le \sqrt{L_m}+\sqrt V, & H^{-1/2}&\ge a-\sqrt{L_m},\\
 L_m &\le 4\sqrt D, & V&\le 2\sqrt D/H,\qquad B\le H/(1-d).
 \end{aligned}                                                     \tag{L1}
$$
These finite inequalities give a two-way translation up to powers. If $A>0$ is the exponent of [the conditional criterion (C1)](polynomial.md), then
$$
             (2B)^{3A+5}(L_m+V)\le1
              \quad\Longrightarrow\quad D\le(2H)^{-A}.               \tag{L2}
$$
Indeed $B\ge1$ gives $L_m\le a^2/4$, hence $H\le4B$ and $D\le32B^2(L_m+V)\le(8B)^{-A}$. Conversely $D\le (2H)^{-4C-8}$ implies $(2B)^C(L_m+V)\le1$ for each fixed $C>0$, since $B\le2H$ and $L_m+V\le6\sqrt D$ in this range.

For sufficiency pass to the same matched trace limits as (C1). An ordered limsup **strictly** below one in the left side of (L2) at a single fixed physical side suffices. A sequence of physical sides with bounded ordered limsup of $B$ and ordered limsup of $L_m+V$ tending to zero also suffices. No common probability space across refinements is needed. All ordered comparison, construction, vacuum and identification hypotheses of that argument remain.

## Calculation

Alpöge's [original note](https://alpo.ge/remark.pdf), page 3 footnote 3 and page 4 items 8, 12 and 15–16, discusses repeated Parseval estimates, periods under iterated theta lifts and averaging to control multiplicity. The relevant question here is whether an additional copy of the boundary variable can be integrated out while retaining the desired scalar and accounting for the entire orthogonal remainder. The calculation below is an elementary Hilbert space version of that question. It uses neither an automorphic lift nor any number theoretic claim. The [shared-index approach](atg-shared.md) suggested retaining the physical square-root densities under the lift.

Use the symmetric nonnegative kernel $k=\sqrt{dP/d(\mu\otimes\mu)}$ on $L^2(\mu)$. It is positive semidefinite by the homogeneous Wilson transfer and unitarily equivalent to $T^m/\sqrt{M_{2m}}$. For each $x$ let $h_x=k(x,\cdot)$, a unit vector. The kernel of the operator square has rows
$$
 g_x=\int k(x,z)h_z\,d\mu(z),\qquad
 g_x(y)=\langle h_x,h_y\rangle\in[0,1].
$$
Write $c_x=\langle h_x,g_x\rangle$ and $c=\mathbb E c_X=\operatorname{Tr} k^3$. Thus $\|k^2\|_{\rm HS}^2=1/H$, $\|k\|_{\rm HS}=1$, and $1-Hc^2=d$. Orthogonal projection first onto $h_x$ for each $x$, then onto constants, gives
$$
 \frac{D}{H^2}
  =\min_{s\in\mathbb R}\|k^2-sk\|_{\rm HS}^2
  =\int\|g_x-c_x h_x\|^2d\mu(x)+\operatorname{Var}_\mu c_X .         \tag{L3}
$$
A direct estimate of the cost of the extra variable is
$$
 \|g_x-r(x)h_x\|^2
 =\left\|\int k(x,z)(h_z-h_x)d\mu(z)\right\|^2
 \le \int \|h_z-h_x\|^2 P_x(dz).
$$
This is Cauchy–Schwarz against the probability $\mu$. Its integral is bounded by $L_m$. Choosing $s=a$ in (L3) and applying the triangle inequality yields the first bound in (L1). The reverse triangle inequality gives $\|k^2\|_{\rm HS}\ge\|r\|_2-\sqrt{L_m}\ge a-\sqrt{L_m}$.

For the reverse estimates let $\lambda=\|k\|_{\rm op}$. Then $\lambda^2\ge1/H$ since $\operatorname{Tr} k^2=1$. Also $0<c\le\lambda$, and applying (L3) to a top eigenvector gives
$$
 \lambda(\lambda-c)\le\sqrt D/H,\qquad \lambda^2-c^2\le2\sqrt D/H.
$$
Since the Gram kernel $g_x(y)$ is between zero and one, $c\le a$, so $B\le c^{-2}=H/(1-d)$ and $V=\|k1\|^2-a^2\le\lambda^2-c^2$. A final Cauchy–Schwarz with the nonnegative weight $g_x(y)$ gives
$$
 c^2=\left(\iint k(x,y)g_x(y)\,d\mu(x)d\mu(y)\right)^2
 \le (1-L_m/2)\iint g_x(y)\,d\mu(x)d\mu(y)
 = (1-L_m/2)\|k1\|^2 .
$$
Consequently $L_m/2\le(\lambda^2-c^2)/\lambda^2\le2\sqrt D$. This proves (L1).

## A marginal version with a second period

Let $\mu_j$ denote the one-slice marginal on the $j$-step circle, so $\mu=\mu_{2m}$. Put $\Delta=\mathsf h^2(\mu_{4m},\mu_{2m})$. Then
$$
 \Delta\le2d,\qquad
 \sqrt d\le\sqrt{\Delta}+\sqrt{2H L_m}.                            \tag{L4}
$$
Indeed $b_x=\|g_x\|^2$ satisfies $H b_x=d\mu_{4m}/d\mu$ by gluing. The distance between $h_x$ and $\sqrt H\,g_x$ controls their norm difference, giving $\Delta\le2(1-\sqrt{1-d})\le2d$. For the other bound,
$$
 \|g_x-\sqrt{b_x}h_x\|^2
 =2\sqrt{b_x}(\sqrt{b_x}-c_x)
 \le2(b_x-c_x^2)\le2\|g_x-r(x)h_x\|^2.
$$
Use the triangle inequality on $\sqrt H\,g_x-h_x$, integrate in the Hilbert norm, and use (L3). Alternatively $c_x/c=d\mu_{3m}/d\mu$, so the second term of (L3) is exactly $c^2$ times the chi-squared divergence of $\mu_{3m}$ from $\mu$. These alternatives separate agreement of individual slice laws from the conditional prediction loss.

## Obstructions and sharpness

A diagonal kernel with unequal positive diagonal entries gives $L_m=0$ and $V,D>0$. In contrast a transfer with rows $(2,1)$ and $(1,2)$ has $V=\Delta=0$ by transitivity but $D>0$. Strictly positive perturbations of the diagonal example give arbitrarily small positive $L_m$ at fixed nonzero limiting $V$. Neither test alone suffices for small defect.

The square-root loss in the converse is sharp for general positive transfers. Fix an integer $m\ge2$. For $0<t<1$ take $\theta=((1-t)/2,(1-t)/2,t)$ and unit vectors $v_1=e_1$, $v_2=e_2$, $v_3=(e_1+e_2)/\sqrt2$. On three states with counting measure put
$$
 T_{ij}=\sqrt{\theta_i\theta_j}\langle v_i,v_j\rangle .
$$
Top normalization cancels. The two positive eigenvalues are $s_\pm=(1\pm t)/2$, by the two-dimensional frame matrix. The normalized pair uses $T^m$. Directly,
$$
 D=\frac{(s_+^{2m}+s_-^{2m})s_+^{2m}s_-^{2m}(s_+^m-s_-^m)^2}
          {(s_+^{4m}+s_-^{4m})^2}
   \sim 2m^2 t^2 .
$$
For every integer $j\ge1$, $(T^j)_{13}=(T^j)_{23}=\sqrt{(1-t)t}\,s_+^{j-1}/2$, $(T^j)_{33}=t\,s_+^{j-1}$ and $(T^j)_{12}=O_j(t)$. Hence $\mu(\{3\})\sim t$ and $h_3$ has inner product tending to $1/\sqrt2$ with each of $h_1,h_2$. These two pairs, counted in both orders, have total probability asymptotic to $2t$. It follows that
$$
 L_m\sim4(1-1/\sqrt2)t,\qquad
 V\sim(1-1/\sqrt2)^2t .
$$
For the latter, $r(3)\to1$ and $r(1)=r(2)\to1/\sqrt2$, from the square-root conditional laws. Adding $t^3$ times the all-ones matrix makes $T$ strictly positive entrywise and preserves the leading orders. Each fixed matrix power changes by $O_m(t^3)$ in norm, negligible even in the smallest diagonal of order $t$. The two-state and three-state examples test the abstract implication. They do not realize the four-dimensional isotropic Wilson action.

The [finite checks](lift-test.py) cover (L1)–(L4), both missing terms and these asymptotics. The hard Wilson question is whether antipodal response and affinity fluctuations are both small in the prescribed order of limits.

## A second route using translations, without balancing sectors

There is a separate application of $L_m$ on a sequence of boxes. The temporal period $2m$ in lattice steps may now vary independently of the spatial side. The [December notebook](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md) §408 Lemma 776 used a prediction from a pair of vertices, and §411 Lemma 783 already studies the same averaged response as $L_m$ for an abstract reversible chain. Here a single predicted row suffices. Integrating against an affinity gives an explicit threshold. This application requires control across shapes but has no factor of the heat count, $V$ or $B$.

At fixed cutoff let $g$ be any spatial translation with action $U_g f(x)=f(g^{-1}x)$. Set $\phi(g)=\operatorname{Tr}(T^{2m}U_g)/M_{2m}$. Let $\mathcal D$ consist of the three elementary coordinate translations. Then
$$
 \sup_g(1-\phi(g))
 \le \frac{27}{2}L_m+\frac{189}{20}
                   \sum_{d\in\mathcal D}(1-\phi(d)).                \tag{L5}
$$
Indeed $h_{gx}=U_g h_x$ on $L^2(\mu)$ and $P_{gx}=g_*P_x$. For fixed $x$ put $D_g=\|h_x-h_{gx}\|$ and $\epsilon_x=\int\|h_x-h_z\|^2P_x(dz)$. Thus $\epsilon_{gx}=\epsilon_x$ and $\int\epsilon_xd\mu(x)=L_m$. Integrate the triangle inequality through $h_z$ against $h_x(z)h_{gx}(z)d\mu(z)$. By Cauchy–Schwarz,
$$
 D_g(1-D_g^2/2)\le\sqrt{\epsilon_x}+\sqrt{\epsilon_{gx}}=2\sqrt{\epsilon_x}.
$$
Consequently $\epsilon_x\ge f(D_g)$ where $f(t)=t^2(1-t^2/2)^2/4$. Up to $t_*=\sqrt{2/3}$ we have $f(t)\ge t^2/9$. If $D_g>t_*$, the word from the identity to $g$ has a first crossing of $t_*$ with overshoot at most $v=\max_{d\in\mathcal D}D_d$ by the triangle inequality and equivariance. Since $f(t_*)=2/27$, $f'(t_*)=0$ and $f''(t)=\frac{15}{8}(t^2-4/5)^2-7/10$, this implies $\epsilon_x\ge 2/27-7v^2/20$. In either case $D_g^2/2\le(27/2)(\epsilon_x+7v^2/20)$ since $D_g^2\le2$. Finally $\int D_g^2d\mu/2=1-\phi(g)$ by gluing the two half kernels, and $v^2\le\sum_d D_d^2$. This proves (L5).

### Conditional gap test across shapes

Use the common ordered representative (1082) at the actual matching parameter with zero extra offset as in §253. First refine at each supplied period, then take the outer tuning limit. Use the compact heat and momentum controls of §408 Theorem 777, including Lemma 502 and Theorem 517. At each fixed positive physical time $u$ and spatial side $L$, the generator errors in (L5) vanish. Indeed the bounded-energy positions have bounded integer momentum labels while the elementary shift is one lattice spacing. For cutoff energy $R$ the remaining normalized weight is bounded by $e^{-uR/2}M(u/2)/M(u)$ in physical units with the corresponding lattice lengths, using the actual rounded period for $u$. Take $R$ large after the fixed-shape bounds. The same tightness gives the trace readings for translations approaching any fixed rational fraction. Write $\mathcal L(u,L)$ for the limiting $L_m$ on an appended common extraction, or its lower limit along sequences realizing that same representative at the specified shape. In particular for the special translation $(1/q,1/q^2,1/q^3)$ of (1103),
$$
                   1-\phi_q(u,L)\le (27/2)\mathcal L(u,L).
$$

Keep as hypotheses (1101)–(1105) and all the construction and identification inputs of Theorems 499 and 144 behind (1102). For any $0<\alpha<1$, $0<\delta<(1-\alpha)/4$ use the sparse sequence (1646), starting at a sufficiently large integer $L_0$,
$$
 q_i=\lceil L_{i-1}^{\delta/(1-\delta)}\rceil,\quad
 L_i=q_i L_{i-1},\quad u_i\sim L_i^\alpha .
$$
The following suffices for the gap conclusion under those hypotheses.
$$
                     \limsup_i\mathcal L(u_i,L_i)<2/27.             \tag{L6}
$$
To check this explicitly, let $F$ denote the bulk-subtracted log partition function of §253. On the tail $\sigma_i=-\log\phi_{q_i}(u_i,L_i)$ is uniformly bounded by (L5). The period may be chosen divisible on the approximating meshes at each fixed $q_i$ before increasing the index. As $u_{i-1}\le L_{i-1}/2$ and $u_{i-1}\le q_i^3u_i$ eventually, (1104)–(1105) give
$$
 F(u_i,L_i)\le(1+15q_i^4u_i/L_i)F(u_{i-1},L_{i-1})+\sigma_i .
$$
Here $q_i^4u_i/L_i=L_i^{4\delta+\alpha-1+o(1)}$ is summable since $\log L_i$ grows at least geometrically. This forces $F(u_i,L_i)=O(1+i)$, contradicting the lower bound $\frac12\log(L_i/u_i)-C_0$ from (1101)–(1102) in the absence of the gap. This last inference is precisely the chain argument of §409 Theorem 778 with a different input. The uniform dynamical estimate (L6) is unproved. A fixed aspect or a single finite lattice does not establish it.
