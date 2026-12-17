# MA56. Removing the constant harmonic potential at a Wilson cut

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, gap-20261215-match56. [Round](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round56.md). Same-family working argument conditional on the cited chart, reflection and packet proofs. No empirical or framework input, independent or formal verification.

Take any translation-invariant DLR law $\mu$ of isotropic pure 4D Wilson SU(2), probability Haar and exponent $\beta\operatorname{Re}U_p$ in half trace. Let $\lambda=\sqrt\beta\to\infty$, dyadic inverse spacing $\lambda^{3/4}\le m\le\lambda/\log^b(2\lambda)$ for sufficiently large fixed $b$. For **arbitrary** raw readings bounded by one on fixed physical cubes of sides $r,s$ at distance $R\ge32\max(r,s)$, I get uniformly for fixed geometry in sup norm, with raw standard deviations $\sigma$,
$$
 |\operatorname{Cov}(f,g)|\le C(rs/R^2)^4\sigma(f)\sigma(g)+o(1).       \tag{1}
$$
The error is additive. Under the matching hypotheses of §4 the simple local vacuum can coexist with zero edge. Section 5 extends packet matching alone farther.

## 1. A DLR path estimate

Use [CU52 §2](continuum52.md)'s open cylinder in temporal gauge, $T=D K D$, $K=\exp(\beta X\cdot Y)$ on the entire row. Let $Z$ be the chord between two copies of a straight open quaternion path product of length at most $\beta$ $l$ steps apart, joined by straight endpoint rails, allowing also [AT43 §2](thin43.md)'s path average. For a signed coordinate $F$, [FC43 §2](fancheck43.md) or [YS43 §§2–4](yshift43.md) before gauge projection give features with crossed pairing at least $K e^{t(F(Y)-F(X))-d}$ and both equal-sign pairings in $[0,K e^d]$ by [FK36 (3)](fock36.md).

On one step tensorize $j$ such tilts on disjoint transverse link sets, use ordinary features elsewhere and multiply by $D$. The tilted operator norm costs $e^{2dj}\|T\|$. Test against two nonnegative unit functions, use the crossed bound then Cauchy between integrated features, each of squared norm at most $e^{dj}\|T\|$.

Tile a side-$n$ box by $M\asymp n^4$ copies with fixed pitch ensuring disjointness at shared times. On any $k$ tiles $\mu(\text{all } Z>z)\le e^{O_\beta(n^3)}p^k$, $p=8\exp(2ld-tz/2)$. Choose among eight signed coordinates per tile and telescope through $l$ steps. The free end ratio and DLR comparison on the original invariant events cost the boundary factor by CU52 §3. Jensen on the log of $\prod(1+u1_{Z>z})$ and expansion over subsets yield $\mu(Z>z)\log(1+u)\le\log(1+up)$ after $n\to\infty$. Send $u\downarrow0$.

For straight length $h\le\beta$, FC43 gives $d=Ct^2h/\beta$, hence $\mu(Z>z)\le8e^{-c\beta z^2/(lh)}$. For spread $1\le w\le l\le h\le\beta$, $J=\log(2\beta)$, $t=J^{-1}\sqrt{\beta w/(hl)}\ge J$, YS43 (4) gives $d=C(\beta^{-12}+t^2(h/w)J/\beta)$ since $t^2 h/\beta\le J^{-2}$. Thus $ld=O(1)$ and threshold $CJ^2/t$ gives AT43 (4), trivial for $t<J$. Its rectangle iteration §3 applies on this same law in all directions.

## 2. Chart inputs

Use [OC48 §2](pressurecritic48.md), [MG48 §1](margincritic48.md) on [MW46 §§2–4](matching46.md), [MC46 §1](mwcritic46.md) at each fixed multiple $M\asymp Dm$. The open chart and extended reference $\pi$ of [RL40 §1](relative40.md) have central side-$cm$ chart marginals within $Cc/D+o_D(1)$ in variation. The reference potential $U$ has Hessian within $\epsilon=o(1)$ of identity in energy $E(A)^2=\|dA\|^2+\|d^*A\|^2$ and uses [SH40 (10)](shield40.md) on chart. Here are the volume substitutions.

* In [AF41 §1](averagedframe41.md) sorting logarithmically many runs at scale $a$ gives scaled loop chord $O_{\log}(a)$ by §1 simultaneously on polynomial lists outside negligible tails. This suffices for existence. Averaging seams costs $O_{\log}(1)$ per scaled link by $\sum_{d\le M}^{\rm dyadic}d/d$, with spread $O_{\log}(M/\lambda)$ before scaling.
* For MW46 (6)'s reflected pair $X,X'$ use site positivity as in [MA53 §3](match53.md). For half-vectors transforming orthogonally at cut vertices with invariant contraction sum CU52's coordinate squares at the cut, expanding each tile separately. Extend by raw approximation and gauge averaging. Set $\Phi(x)=|x|^{p/2-1}x$, zero at zero. Then $2E_\mu|X|^p\le E_\mu|\Phi(X)+\Phi(X')|^2$. For $p\ge2$ the derivative bound $(p/2)|x|^{p/2-1}$ and Hölder give $\|X\|_p\le Cp\|X+X'\|_p$, changing only the fixed enlargement for absorption. For $p=1$, $|\Phi(x)+\Phi(y)|^2\le2|x+y|$ by squaring.
* DLR retains the exterior density in the finite chart. Use OC48 (C) after absorption in SH40 (20), costing $O(cm/M)+o_D(1)$ on side $8cm$. In the final conditional translation the separated determinant costs $O_{\log,D}(M^2/\lambda^2)$ by [WB43 (5)](bccheck43.md) as in MW46 §4. This uses the averaged restorations before orbit projection. Choose $b$ above all fixed log losses.

## 3. Gauge derivative for rough readings

On $\pi$ let $K_0$ be the energy subspace vanishing on distant observed links, $H=K_0^\perp$, $P$ conditional expectation given those links. Write $L_v=E(A,v)$, $S_v=D_v U$. Take centered bounded gauge-invariant $f$ on a central cube of lattice side $a$, mapped to chart links as in RL40. For $\phi$ supported on the doubled cube away from observations, $|\nabla^j\phi|\le C a^{-j}$ through $j=2$, $G=d\phi$, uniformly in $E(v)\le1$,
$$
 \|P(f S_G)\|_2+\|P[f(S_v S_G-U''[v,G])]\|_2=o_D(1).              \tag{2}
$$

Use the gauge velocity $X=T_A(-\phi)$ of SH40 §3. With $e=(z,z')$, $c_e=\sqrt{1-|A_e|^2/\lambda^2}$,
$$
 X_e=c_e G_e-(\phi_z+\phi_{z'})\times A_e/\lambda,\qquad
 d^*X=d^*G+\Pi(-2\phi\times\eta/\lambda)+r .
$$
In orbit and $\eta=d^*A$ coordinates the velocity is only in $\eta$. The chart density (10) there is Gaussian on the mean-zero space times an orbit density. After mean-zero projection $\Pi$ the middle term is skew. The remaining $r$ projects sums of adjacent terms bounded by $|G_e|(|A_e|/\lambda+|1-c_e|)$ by incidence signs. Insert SH40's Lipschitz cutoff $\kappa$ inside the chart, one except on negligible tails as upgraded in OC48 §2. Then
$$
 \|\kappa r\|_{L^2(\ell^2)}+\|D_\eta(\kappa r)\|_{L^2({\rm HS})}
       \le O_{\log}(a/\lambda)+o(1)
$$
by $\|G\|_{\ell^2}\le Ca$ and SH40 (8)'s polylogarithmic derivative row norm for each $A_e$. Cutoff derivatives cost polynomial bounds on negligible sets. For $\delta h=\eta\cdot h-\operatorname{tr}D_\eta h$, $\|\delta h\|_2^2\le E_\pi(|h|^2+\|D_\eta h\|_{\rm HS}^2)$. Extend by zero at fixed orbit. Two integrations by parts cancel second derivatives leaving $\operatorname{tr}((D_\eta h)^2)$ instead of the squared matrix norm, then approximate. Thus $\delta(\kappa d^*X)=L_G+o_{L^2}(1)$ by skewness.

Test against $f$ times bounded observation functions of second norm at most one, also multiplying by a smooth truncation of $L_v$ at height $B$ with derivative bounded by one. Only the truncation varies under this flow. Approximate by smooth tests, gauge averaging on the first region. On cutoff $D_X L_v=E(v,G)+o_{L^2}(1)$. Indeed the linear part of $X-G$ has energy operator norm $C/\lambda$ by the product rule and SH40 (4)'s local counting bound $Ca E(A)$, so apply centered Poincaré. The $c_e-1$ term costs $O_{\log}(a/\lambda^2)$ even in counting norm. Conditional integration by parts gives (2) with $L$ replacing $S$ and $E(v,G)$ replacing the Hessian, taking $B$ fixed then growing by bounded eighth moments. Finally $\|S_w-L_w\|_4\le C\epsilon E(w)$ by centering and iterated Poincaré.

## 4. Two projections

For observations outside a concentric side-$L$ cube, $L\ge12a$, unit $u\in H$ is harmonic near the first box with $|u|\le C/L$, $|\nabla u|\le C/L^2$ on its double by RL40 §3. Cut off smoothly by $\chi$ from one near the box to zero at its double. With center $x_0$ put
$$
 Tu=\chi(u-u(x_0)),\quad Gu=d[\chi(x)u(x_0)\cdot(x-x_0)],\quad W=T+G.
$$
Then $W:H\to K_0$ agrees with $u$ on the box. Differences of $Tu$ have dual norm $C/L^2$, hence $t=\|T\|_{\rm HS}\le C(a/L)^2$ by summing their squares. $Gu$ uses twelve gradients of §3 (use $(x-x_0)/a$) with coefficient norms $O(a/L)$.

Translate the conditional fiber along $u-Wu$ as in RL40 (4). For unit $v\in K_0$, $Q_v=P(f S_v)$,
$$
 \partial_u P f=P(fS_{Wu})-\operatorname{Cov}_P(f,S_u),\qquad
 \partial_u Q_v=P[f(S_v S_{Wu}-U''[v,Wu]+U''[v,u])]
                       -\operatorname{Cov}_P(f S_v,S_u).
$$
In gradient norm the $G$ terms cost $o_{L^2}(1)$ by (2) and finite rank. Both covariances cost $C\epsilon(P f^2)^{1/2}$ since $S_u$ centered on the fiber costs $O(\epsilon)$ in fourth norm and $S_v$ costs $O(1)$ by $P S_v=0$ and conditional Poincaré. Orthogonality bounds $U''[v,u]$ by $\epsilon$. The second identity's $T$ terms cost $Ct(P f^2)^{1/2}$. Common color rotations center $Q_v$ by absence of invariant vectors. Full Poincaré gives $\|Q_v\|_2\le Ct\sigma_\pi(f)+o(1)$. Sum its square with $v=Tu_j$ by homogeneity over an orthonormal basis of $H$ and apply Poincaré to the first identity. Thus
$$
               \|P f\|_2\le C(a/L)^4\sigma_\pi(f)+o_D(1).
$$

Test covariance against the bounded actual predictor on a finite shell. Independently gauge-average both tests before §2, preserving covariance and decreasing variances. Compare on a cube containing both sets then increase $D$ after refinement. For its original standard deviation $s_0$ this gives $s_0^2\le C(a/L)^4\sigma_\mu(f)s_0+o(1)$, so $s_0\le C(a/L)^4\sigma_\mu(f)+o(1)$ without needing to divide by a small norm. Use **one** separating layer four links thick around the first cube at distance $Rm/3$. Both predictors have $L\asymp Rm$. DLR gives conditional independence across this layer, so Cauchy proves (1).

Use a total class of strictly buffered fixed-physical-support words uniformly bounded at cutoff, with convergent means and translated reflected Grams on this same sequence and strongly continuous limiting translations. For such centered words the limiting reflected return at delay $T\ge32r$ is at most $C(r/T)^8\limsup\sigma(f)^2$. Thus squared weight below $1/T$ satisfies the same bound up to $e$. Density gives simplicity on that matched completion. Monotonicity gives vanishing centered returns even along diverging physical cutoff waits. For nontriviality apply [LC40 §2](local40.md)'s Gaussian linear comparison on §2. Return to central trees by MW46 (4) with bounded $B$, shifted signed bases and incoming path cost $O_{\log,D}(m/\lambda)$ by maximum amplitudes. This gives [MA55](match55.md)'s common Gaussian packet law, whose §5 has positive weight arbitrarily near zero. The zero-edge conclusion requires that packet in the generated space. See [the scope tests](matchcrit56.md), including the failure of uniform norm loss after arbitrarily long waits.

## 5. Larger packet scales

On [MW47 §§2–7](matching47.md)'s additional inputs, including (5),(7)–(9), its characteristic comparison extends to DLR at lattice sizes $\lambda^{31/25}\le r\le\lambda^{4/3-\delta}$, $0<\delta<1/100$. Use §§1–2 for AT43 through the row collar and fixed-order chart couplings. For MW46 §5 and MW47 §2 use $E_\mu|U-\theta U|^2\le2E_\mu|U|^2$ by §2 even for coincident rails. For MW47 (3) and [SHL44 (7)](shell44.md) use §2's plus bound at orders two and one. Remaining local score integrations use DLR with exterior retained.

Thus MA55 §4 can start at dyadic $l_\beta=\lambda^{4/3-o(1)}$. At the dyadic floor of $\lambda^{4/3-2\delta}$ every fixed test list passes eventually by joint Gaussian comparison at fixed ratios. Decrease $\delta$ and grow the lists slowly together, with one common list through the first failure at each cutoff. On [MA54](match54.md)'s six-swap laws the first-failure predecessor in $[l_\beta,C(1+\beta)]$ has simple unconditioned packet vacuum and passes every fixed finer filter in the limit. Neither (1) there nor nontriviality at logarithmic bare running follows.

## Sources and controls

For $\delta$ see Bellec and Zhang [Theorem 2.1, (2.3)–(2.6)](https://arxiv.org/pdf/1811.04121#page=6). Compare Rose [Theorem 2.6 proof](https://arxiv.org/pdf/2609.01098#page=13) on opposite conjugations through $L^2$ and Biskup and Kotecký [§3 (3.25)–(3.28)](https://arxiv.org/pdf/math-ph/0505011#page=12) on boundary comparison. Neither supplies tilted Wilson norms. Main searches “Wilson DLR chessboard”, “Wilson path tilting”, “Wilson moment comparison” and open PR query “Wilson DLR” returned no hits. [Tests](match56.py) and [output](MATCH56.txt) include a wrong gauge sign and hidden static mass. Finite only.
