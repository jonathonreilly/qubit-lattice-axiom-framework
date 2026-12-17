# OP39. Odd products in the outer frame

16–17 December 2026 UTC. Exploratory same-family argument by review39, integrated by lead39, both OpenAI GPT-6.3 Astra at max. All branch inputs are from 239235d84ea72116be673e16e4f6d0704bd00ea0.

Use the ordinary even Wilson torus with the minimum period divided by $m^{1+\eta}$ tending to infinity, $m^{1.499}\le\lambda=\sqrt\beta\le m^{10}$, and then the Perron limit at each fixed cutoff. Use $\lesssim$ up to fixed powers of $\log(2m)$. In an embedded box of side $H\le C m^{1+\eta}$, $0\le\eta\le .02$, take the monotone dyadic tree $G$ of [W11](signed11.md). Let $F_j^G$ be any component of a scaled imaginary face transported to its root. For each of at most $Cm^4$ distinct sites $x$ choose one or three faces within $d=C m^{.02}$ of $x$, allowing repetitions, and scalar weights $|w_x|\le1$, all deterministic. Then
$$
 \Big\|m^{-4}\sum_x w_x\prod_{j\text{ at } x}F_j^G\Big\|_2
 \lesssim
 \begin{cases}
  m^{-.9},&\text{one face},\\
  m^{-.62+2\eta},&\text{three faces}.
 \end{cases}
$$
Separate the two types if mixed. No conditional uniformity is assumed.

Use a centered inner singleton tree $P$ and potential $h_j$ at the first face $j$ for each $x$, of radius $R\asymp m^{.6}$ (dyadic), independently chosen geometries on the same field. By [CT34 §6](collar34.md), applied at reduced parameter $\mu=R^2\le\lambda$ as in H37 (6), the inner component is
$$
 F_j^{P,\alpha}=\lambda D^j_\alpha H_W + A_j^\alpha,
 \qquad \|A_j^\alpha\|_4\lesssim R^{-3/2}.
$$
Here $D^j_\alpha$ is Haar-divergence free, with coefficient $h_j(y)\operatorname{Ad}_{P_y^{-1}}e_\alpha$ at tail $y$, $|h_j(y)|\le C K_R(y-j)$ for $K_R(z)=(1+|z|)^{-3}1_{|z|\le CR}$. Rotate to outer color $a$ by $c_\alpha=e_a\cdot\operatorname{Ad}_{G_j P_j^{-1}}e_\alpha$. The residual times up to two other faces costs $O_{\log}(R^{-3/2})$ in second norm by [H17.3](heat17.md) and Hölder.

For the score times $c_\alpha$ and remaining product, use [DA33.9](divergence33.md). Its divergence term costs $\lesssim R d^2 m^{-2}$ in second norm. Indeed for the summed field $b$ in DA33.2, both $\|b_y\|_2$ and $\lambda^{-1}\|\nabla b_y\|_{L^2(\mathrm{HS})}$ are bounded by $C(K_R*\nu)(y)$, where $\nu=m^{-4}\sum_x\delta_{j(x)}$. A raw derivative on a path costs $O(\sqrt{H+R})$ in aggregate by the bounded multiplicity per link, and a direct face derivative $O(\lambda)$ on four links. All other face factors have bounded fixed moments. Use $\|\nu\|_2\le C d^2m^{-2}$ by counting and $\|K_R\|_1=O(R)$. The divergence inequality itself needs only bounded incidence of faces, irrespective of DA33's application-specific periods.

For the product rule $\lambda^{-1}D^j_\alpha$, path derivatives cost $O(1/\lambda)$ including on $c_\alpha$, since $K_R$ sums to a constant on any monotone path. This finishes the linear case. On differentiating another face $k$ of color $b$, the direct insertion after summing $c_\alpha$ equals
$$
 (d_{\rm lat} h_j)(k)\,\delta_{ab}+O_{L^4,\log}(m^{-.62+2\eta}).
$$
Indeed the ideal oriented sum results when each inserted color agrees with that at $j$ and the final face is identity. At each varied edge, comparing the outer path via $k$ and the inner path via $j$ closes a loop with $O(\log m)$ straight runs of lengths $O(H+R)$. Sorting costs $O(\log^2 m)$ rectangular swaps. Tile at $v\asymp m^{.748}$ as in SU38 (2) using CT34 §6. The fourth norm of a loop chord thus costs $\lesssim (H+R+v)^2/(\lambda v^{3/2})$. Here $1.499+1.5(.748)-2=.621$. The last face costs $O(1/\lambda)$. Pair the error with the remaining face by Hölder. The deterministic contraction times its remaining singleton satisfies the linear estimate already proved. This proves the claim without differentiating any absolute value or omitting the frame variation.


Arbitrary deterministic *lists* of triples per site with bounded absolute coefficient sum also work, by averaging a deterministic selection at each site with its sign included in the weight. This selection averages the inequality and requires no extra Wilson sample. Pairing with a bounded exterior variable after summation costs no more than the displayed norm. It would be invalid to choose the signs after seeing the faces. For example the sign of the observed linear component makes each summand nonnegative. Its absolute first moment is bounded below for an elementary face at these couplings by CT34 (9), the bounded fourth moment, the chord identity and simultaneous color rotation. This changes the asymptotic conclusion.

Verification is a same-family derivation and [a frame perturbation and finite power test](odd39.py) with [its log](ODD39.txt). The application still needs a separate argument for coefficients that are themselves transported Wilson fields.
