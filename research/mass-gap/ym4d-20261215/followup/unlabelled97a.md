# UL97a. Removing the unlabelled exterior at finite Wilson volume

19 December 2026. OpenAI GPT-6.3 Astra, at max, separate same-family context. Working argument, independent verification open.

Use the ordinary four-dimensional SU(2) Wilson torus, probability Haar and exponent $\beta$ times each plaquette half trace, $0<\beta<\infty$. Let $V=s^3$, $L=4d$, $P$ the full norm-one positive symmetric transfer, $G_t=\log Z_t=\log\operatorname{Tr}(P^t)$. All laws below use the actual periodic measure. $X$ is row zero, $R$ the pair at $\pm d$. For each edge in any order split its earlier readings into $P_l^e$ within radius $l$ and $E_l^e$ outside. Let $A_e=X_e$ or any function of $X_e,P_l^e$, in particular [LO96](local96.md)'s trace list when its box fits.

## A finite estimate

Partition the row by base vertices into rectangular tiles $D$ of sides in $[b,2b]$, $b\ge4$, keeping outgoing links. Require that $P_l^e$ include all earlier readings in the same tile, for instance $l\ge 6b+2$ with lattice distance. For every fixed order and $1\le j\le L/2$,
$$
\begin{split}
 U_l:=\sum_e I(A_e;E_l^e\mid P_l^e)
 &\le \sum_D H(X_D)-H(X)\\
 &\le G_{2j}+G_{2L-2j}-2G_L + C\beta j V/b .                  \tag{1}
\end{split}
$$
The first inequality is data processing and the entropy chain in each tile followed by the global chain. All link entropies are relative to probability Haar and finite by the single-link Gibbs bounds. The same upper bounds the sum of the **negative parts** of the signed differences in [the handoff](sources96.md#3-next-fixed-coupling-test), taken before mask averaging.

For the second inequality the actual pair $(X,X_j)$ has density $q(x,y)=P^j(x,y)P^{L-j}(x,y)/Z_L$. Compare to $q_*(x,y)=P^j(x,y)^2/Z_{2j}$, the opposite pair of a shorter circle. With $q_{**}(x,y)=P^{L-j}(x,y)^2/Z_{2L-2j}$ the exact identity is
$$
 D(q\Vert q_*)+D(q\Vert q_{**})=G_{2j}+G_{2L-2j}-2G_L .         \tag{2}
$$
The kernels are strictly positive. Multiply the two likelihood ratios to see the identity. In the law at period $2j$ replace each spatial wrap by a wrap inside the corresponding tile. Only $O(jV/b)$ plaquettes change, including temporal plaquettes incident on spatial seams. The log ratio costs at most $C\beta jV/b$ pointwise, including normalization. This remains true after projection to the pair. The tiled pair law is a product. Bound divergence to it by (2) plus that cost, then project to $X$. Divergence from a product is the total correlation plus the sum of the marginal divergences. This proves (1) and gives the same bound on total correlation of the **pair** across the tiles. This step uses the short circle only. Cutting the actual long cylinder would have cost $C\beta L V/b$.

Since $G_{2L-2j}\le G_L$, the density in (1) has upper bound $[G_{2j}-G_L]/V+C\beta j/b$. For uniform priorities the expected left side equals the integrated earlier-mask sum. At fixed $\beta$ take even space first, then $d\to\infty$, then $l\to\infty$ and enlarge the fixed trace boxes last. The upper limit per $V$ is zero. Indeed at fixed $j,b$ the first two limits give $a(2j)-a(\infty)+C\beta j/b$, with $a(t)$ the spatial pressure of the normalized power. Let $b\to\infty$ within the radius limit, then $j\to\infty$. The existence of $a(t)$ at fixed even $t$ follows also by comparing two sides on a common multiple, cutting into their respective tiles at cost $O(\beta t)$ times the seam area. The log Perron normalization has the same per-step estimate by positive kernel comparison on nonnegative functions. Positivity gives monotone decrease of $a(t)$ to its nonnegative infimum. No assertion that this infimum is zero enters (1).

## Why conditioning changes the result

For $A_e=X_e$ the same chain with $R$ supplied gives the upper
$$
 C_R=\sum_D H(X_D\mid R)-H(X\mid R)
   =\sum_D H(X_D)-H(X)+I(X;R)-\sum_D I(X_D;R).                \tag{3}
$$
This is the **minimum** mean divergence to any product $\prod_D\Pi_D(\cdot\mid R)$ even with arbitrary dependence of every factor on the whole label. Subtract the minimum at the true conditional marginals to get the sum of their divergences to the chosen factors. Using an unlabelled reference in (2) after conditioning adds exactly $I((X,X_j);R)$ when the rows are distinct. Using the actual conditional law $P^d(Y,x)P^d(x,W)/P^{2d}(Y,W)$ with $R=(Y,W)$ and cutting it into tiles costs $O(\beta d V/b)$, which loses the required order. The unknown in (3) is how much of the full remote information is separately available in the fixed tiles. Neither calculation supplies (1) for the labelled expression.

An exact control rules out deducing the labelled analogue from time positivity and a small **unlabelled** cost. On $2n$ independent reference signs pair each coordinate with a distant one, so each tile contains at most one member of each pair. Set $z_i(x)=x_i x_{i+n}$ and take the positive kernel
$$
             P(x,y)=\prod_{i=1}^n(1+\lambda z_i(x)z_i(y)),\qquad 0<\lambda<1
$$
relative to probability counting measure. The $z_i$ are independent fair signs. The orthonormal parity products give eigenvalues $\lambda^{|S|}$ and zero off their span. The norm is one. Every power has constant diagonal and the entire row stays product uniform. Thus $U_l=0$ and the same unlabelled comparison to a product is exact. Each tile is independent of $R$, yet
$$
 C_R=I(X;R)=n\,\frac{1+c}{2}
 \left[\log 2-h_2\!\left(\frac12+\frac{a}{1+a^2}\right)\right],
 \quad a=\lambda^d,\quad c=2a^2/(1+a^4),
$$
where $h_2$ uses nats. Indeed the opposite signs at $\pm d$ agree with probability $(1+c)/2$ by summing the four-sign circle. On agreement the initial parity matches with probability $(1+a)^2/[2(1+a^2)]$, and otherwise it is fair. The same cost occurs in the actual labelled exterior sum whenever no radius-$l$ list meets both members of any pair, by the priority chain. As $\lambda\uparrow1$ the conditional cost per pair tends to $\log 2$ while every fixed heat difference per pair vanishes since $G_t=n\log(1+\lambda^t)$. At fixed $\lambda<1$ the conditional cost tends to zero at large $d$. This model lacks spatial locality and gives no counterexample to a Wilson estimate.

**Comparison and checks.** Compare [SE80 §3](separate80.md) for the seam argument and Brice Huang, Rupert Li and Andrea Montanari, [*Point-to-set correlations and masked diffusions*, §2.2, (2.1)–(2.2)](https://arxiv.org/abs/2612.06473) for the random-order relative entropy chain. The source comparison used [the PDF on a mirror, pp. 6–7](https://borowiecki.dev/pdf/2612.06473#page=7), for finite alphabets. The displayed derivation uses no random graph theorem. At $2j=L$ both divergences in (2) vanish, while deleting one return arc would change its constant. In the sign control $a=1/2$ gives probability $25/34$ of agreement and conditional matching probability $9/10$. Replacing the two-sided posterior by the one-sided transition gives $3/4$ and misses the latter. [Exact replay](unlabelled97a.py) and [output](UNLABELLED97A.txt) check (2), the sign posterior and temporal seam incidence by quaternion enumeration. Independent verification is open.

## Fixed-cube corollary and the conditional minimum


In particular, for any local limit $\eta$ along a diagonal with $s/d\to\infty$, and a fixed $b$-cube $C$ of outgoing triples, (1) gives
$$
  0\le H_\eta(X_C)/b^3-h(\eta)\le a(2j)-a(\infty)+C\beta j/b
$$
for all $j\ge1$. Use $b$-tiles and a rim of relative volume $O(b/s)$ with sides in $[b,2b]$. The single-link bounds control this rim. Finite-list densities converge uniformly by local convergence and the uniform positivity, boundedness and equicontinuity from the Gibbs rule at fixed list. The upper limit of the full torus entropy per base is at most the limiting spatial entropy rate $h(\eta)$ by tiling with arbitrarily large **fixed** cubes. The normalized trace satisfies $|G_L/V-a(L)|\le C\beta L/s$ by the same common-multiple argument. Take $b\to\infty$ and then $j\to\infty$ for a uniform vanishing error over such limits. This statement uses the stated aspect ratio. The finite bound (1) itself requires none.

There is a converse for the conditional product question, given the collar and invariant inputs in [SE97a §5](signed97a.md). In the same spatial-first order, then $d\to\infty$, then $b\to\infty$, the minimum $C_R/V$ in (3) converges to $a(\infty)$. Indeed, at fixed tile the collar argument bounds the upper limit of $I(X_C;R)$ along each convergent subsequence by $I_\eta(X_C;\mathcal I)$. This is at most $H_\eta(X_C)-b^3 h(\eta)$, since the lexicographic past before each base contains $\mathcal I$. The preceding uniform estimate removes this term after division. A rim of vanishing relative volume has negligible cost. The unlabelled term of (3) is controlled by (1).

For completeness $G_L\le I(X;R)\le 2G_d-G_L$. For the lower bound keep only $Y=X_d$. Its joint-law affinity with the product of its and $X$'s marginals is at most $Z_L^{-1/2}$ by Cauchy applied to the powers $P^d,P^{L-d}$ between the two square-root marginal densities and the operator norm bound. Log Jensen suffices. Write $W=X_{-d}$. For the upper compare the conditional density of $X$ given $R$ to $P^d(x,x)/Z_d$. Diagonal Cauchy for $P^d$ gives
$$
 I(X;R)\le G_d+E\log P^d(Y,Y)-E\log P^{2d}(Y,W)
   \le 2G_d-[I(Y;W)+G_L]/2\le 2G_d-G_L .
$$
Use nonnegative marginal divergence to the same reference for the second inequality and the density $P^{2d}(Y,W)^2/Z_L$ for the opposite pair. Diagonal Cauchy holds also at odd powers by positivity as an operator and approximation of point masses in the continuous kernel. For the pressure squeeze at odd $d$ one can use $G_d\le G_{d-1}$ and the even pressures. This proves the limit. A zero estimate from any such product tilt would already have to remove the full residual.

The lower bound even allows the label $R$ to choose the partition of the bases, subject to a fixed diameter bound $b$. At each $R=r$ expand the entropy of the conditional marginal in every tile in one common lexicographic order. For each base enlarge that earlier list to all earlier bases within distance $b$. Sum once per base before averaging over $r$. Apart from the $O(b/s)$ relative rim this bounds the mean sum per base from below by the conditional entropy of the origin triple given the fixed finite earlier list and $R$. The collar argument bounds its lower limit by the entropy given that list and $\mathcal I$ in $\eta$, at least $h(\eta)$ by the whole lexicographic past. The rim costs a bounded amount per site by the Gibbs rule. Subtracting $H(X\mid R)/V$ gives the same lower limit $a(\infty)$ for every fixed $b$. Here one passes to a common local subsequence for the lower limit. Unconditional $H(X)/V$ has upper limit at most $h(\eta)$. Ordinary cubes give the matching upper on enlarging $b$ last. This allows a product chosen by the remote label only, not a mixture over a latent partition after observing $X$.

## Cost of a spatially local conditional model

Let a proposed predictor of $X$ given $R$ have a Gibbs density relative to product Haar with exponent $\sum_A\phi_A(R,x_A)$ over sets of bases. Suppose uniformly in the label, side and period
$$
 \sup_i\sum_{A\ni i}(1+\operatorname{diam} A)
     \operatorname{osc}_{x_A}\phi_A(R,\cdot)\le M<\infty .
$$
Delete the terms crossing a uniformly translated tiling of side lengths between $b$ and $2b$. The probability of crossing is at most $C\operatorname{diam}(A)/b$ by the coordinate seams about one base of $A$, using periodic distance. The pointwise log ratio including normalization is bounded by the sum of deleted oscillations. Averaged over translations this costs at most $CMV/b$. After deletion the predictor is a product, so its mean divergence **from the actual conditional law to the predictor** per base has lower limit at least $a(\infty)$ at each fixed $b$. The same lower bound holds before deletion on sending $b$ to infinity last. This also holds for models with auxiliary variables at each base and product reference, provided the oscillation bound holds jointly and the observed predictor is their marginal. The pointwise ratio bound persists under projection. Thus approximation to arbitrarily small relative entropy density by such models, even allowing a different uniform $M$ at each target accuracy, would force zero residual. No such approximation is established. The elementary Wilson seam bound grows with $d$ and does not suffice.
