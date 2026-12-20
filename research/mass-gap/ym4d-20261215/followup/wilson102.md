# WS102. The contribution from earlier omissions on the Wilson seam

20 December 2026 UTC. OpenAI GPT-6.3 Astra max. Same-family working argument pending independent review. No framework premise or empirical input.

Use the ordinary isotropic pure SU(2) Wilson circle, half trace, probability Haar, fixed $\beta>0$, even side $s\ge8$, $V=s^3$, $N=3V$, even period $B=2d\ge6$. Use [SD101](locality101.md) with the full normalized transfer, $h_b=\log\operatorname{Tr}(T/\|T\|)^b$, $\Delta=h_{B-1}-h_B$ and $\Lambda=\min\{\beta N,\sqrt{3\beta N\Delta},2\sqrt{N\Delta}+2\Delta\}$. The starting and opposite transported row sums are $A,H$. The readings are $U_w=wA+W_w$, $G=U_\beta$, $Z=\beta H+\widetilde W_\beta$ with independent standard Brownian motions independent of the Wilson history. Fix $0\le u\le\beta$.

Keep each opposite link independently with probability $1-p$, giving the retained set $E$ and $M=(E,Z_E)$. Use original precision throughout the omission experiment. Write
$$
 F(p)=I(G;Z\mid U_u,M),\qquad \mathcal C_w=(U_w,M),\qquad
 a_w=\mathbb E[A\mid U_w,Z],\quad b_w=\mathbb E[H_E\mid U_w,Z,E].
$$
The following covariances are conditional on $\mathcal C_w$,
$$
 K_w=\operatorname{Cov}(b_w),\qquad D_w=\operatorname{Cov}(a_w),\qquad
 J_w=\operatorname{Cov}(b_w,a_w).
$$
They measure changes when the already missing readings are filled from the actual posterior. All three vanish with an intact seam. Set $\alpha=2\Phi(-2\sqrt\beta)$ for the standard normal cdf. Then
$$
 \begin{split}
  2F(p)&=\int_u^\beta\mathbb E\operatorname{tr}D_w\,dw,\\
 \sqrt{2\alpha(1-p) F'(p)}
 &\le 2\sqrt{\Lambda}+
    \left(\beta\int_u^\beta\mathbb E\|J_w\|_{\rm HS}^2\,dw\right)^{1/2},\\
 \|J_w\|_{\rm HS}^2&\le \|K_w\|_{\rm op}\operatorname{tr}D_w .
 \end{split}                                                       \tag{1}
$$
Define $\chi(p)$ to be the average of $\|K_w\|_{\rm op}$ weighted by $\operatorname{tr}D_w$ over $w$ and the experiment, set to zero if $F(p)=0$. For $p<1$,
$$
 \begin{split}
 (1-p)F'(p)&\le 4\Lambda/\alpha+(2\beta/\alpha)\chi(p)F(p),\\
 F(p)&\le (4\Lambda/\alpha)\log(1/(1-p))
    \exp\!\left(\frac{2\beta}{\alpha}\int_0^p\frac{\chi(r)}{1-r}\,dr\right).
 \end{split}                                                       \tag{2}
$$
One may replace $\chi$ by the smaller $\int_u^\beta\mathbb E\|J_w\|_{\rm HS}^2\,dw/(2F(p))$ with the same convention. There is no factor $1/p$ at the intact end.

## Proof on the masked law

For a fixed mask, differentiating the Gaussian information in the starting precision as in [ES100 §2](entropy100.md) and subtracting the two experiments with $Z$ and with $M$ gives the first line of (1). Indeed the bridge from $G$ to $U_u$ is independent of $Z,M$ given $G$, and $\mathbb E[a_w\mid\mathcal C_w]=\mathbb E[A\mid\mathcal C_w]$.

Differentiate the finite mask polynomial, marking the pivotal link on the retained side. The exact identity is
$$
 (1-p)F'(p)=
 \mathbb E_E \sum_{e\in E} I(G;Z_e\mid U_u,Z_{E\setminus\{e\}},E),
$$
where the information in each summand uses that fixed $E$. Apply the same starting derivative to each term. This costs half the integral of the mean conditional variance (trace for vectors) of $\mathbb E[A\mid\mathcal C_w]$ on deleting $e$ from $\mathcal C_w$. Given $U_w$ and the other retained readings, $Z_e$ is a mixture of Gaussians of covariance $\beta I_4$ with means of length at most $2\beta$. Thus the one-link Poincaré inequality in SD101 after (4) applies with constant $\beta/\alpha$, also with any earlier mask. In brief, each two components overlap by at least $\alpha$, so the mean-to-sample-to-mean operator contracts oscillation by $1-\alpha$. Positivity, self-adjointness and iteration on bounded centered tests bound its centered norm by $1-\alpha$. Total variance and Gaussian Poincaré give the stated constant. The derivative of the predictor in the retained observation coordinates is the transpose of $\operatorname{Cov}(H_E,A\mid\mathcal C_w)$ by the Gaussian likelihood. Consequently
$$
 2\alpha(1-p)F'(p)\le
 \beta\int_u^\beta\mathbb E\|\operatorname{Cov}(H_E,A\mid\mathcal C_w)\|_{\rm HS}^2\,dw .
$$
Total covariance splits the matrix into $J_w$ and the conditional average of $\operatorname{Cov}(H_E,A\mid U_w,Z,E)$. By Jensen, restriction to retained rows and SD101 (1), the latter costs at most $4\Lambda$ in this squared integral including $\beta$. The triangle inequality gives the second line of (1). For each scalar component of $a_w$, test its covariance column against its own unit direction and apply conditional Cauchy. Summing proves the last line. Squaring using $(x+y)^2\le2x^2+2y^2$ and using $F(0)=0$ proves (2) by an integrating factor. No cluster exterior has been supplied.

## A local Wilson bound, with its coupling restriction

If $\rho=18\tanh\beta<1$, then for every mask, $0\le w\le\beta$ and all readings one may take
$$
              \|K_w\|_{\rm op}\le \frac{2}{1-\rho}.                 \tag{3}
$$
In this range (2) propagates through every fixed $p<1$. This is a statement about the actual masked posterior in a strong-coupling regime.

To see (3), set the temporal links joining each observed pair of rows to the identity by a gauge transformation on the second row of each pair. For fixed joining links this changes the second spatial row to the transported row and translates the adjacent temporal links by Haar invariance. The two pairs are disjoint and the unused joining variables now integrate to one. Use the frame of the first row on each seam. Independent common frames have the same law by gauge invariance. Conditioning on a retained sum at precision $t$ adds a linear field on each member of its pair and replaces their temporal dot-product coupling $\beta$ by $\beta-t$. This follows by expanding $-t|x+y|^2/2$. Here $t=w$ at the starting seam, $\beta$ on the retained opposite links and zero on omissions. All interactions of two or more remaining variables thus have coefficients of magnitude at most $\beta$, each link occurs in at most six faces, and each face contains at most four links. The unbounded observation fields are unary.

Let $P$ be uniform random single-link heat bath on the $m$ remaining links at fixed conditioning. Changing link $j$ changes the log density for link $i\ne j$ by a function of oscillation at most $4\beta n_{ij}$ where $n_{ij}$ counts shared faces. The conditional variation distance is at most $C_{ij}=n_{ij}\tanh\beta$. Indeed a likelihood ratio with range ratio at most $e^h$ and mean one has variation at most $\tanh(h/4)$ by maximizing on the two endpoints, and $\tanh(nx)\le n\tanh x$. Set $C_{ii}=0$. The matrix is symmetric with row sums at most $\rho$. Writing $\delta_i f$ for the oscillation under changing just $i$, direct comparison of the updates gives
$$
 \delta(Pf)\le[(1-1/m)I+C/m]\delta f .
$$
The Euclidean norm contracts by $1-(1-\rho)/m$, hence $P^k f$ tends uniformly to the mean for bounded $f$ at fixed size. Telescoping $\langle f,P^k f\rangle$ and bounding each single-link conditional covariance by a quarter of the product of oscillations gives
$$
 \operatorname{Var} f\le\frac1{4m}\sum_{k\ge0}\|\delta f\|_2\|\delta(P^k f)\|_2
 \le\frac{\|\delta f\|_2^2}{4(1-\rho)} .
$$
For $f=v\cdot H_E$ each link of the two rows contributes oscillation at most $2|v_e|$, whence $\|\delta f\|_2^2\le8\|v\|_2^2$. Finally $K_w\preceq\operatorname{Cov}(H_E\mid\mathcal C_w)$ by total covariance. This proves (3). The contraction estimate breaks down at $\rho\ge1$ and does not imply failure of (2) there.

## What precision averaging controls

For this paragraph alone replace $Z_E$ by a reading at precision $t$ of $H_E$ and retain precision $\beta$ on the missing coordinates used in the full predictor. Keep $w$ fixed. Write $K_{w,t}$ for the corresponding $K_w$ and $P_{w,t}$ for $\operatorname{Cov}(H_E\mid U_w,E,Z_{t,E})$. For fixed masks,
$$
 \int_0^\infty \mathbb E\operatorname{tr}K_{w,t}^2\,dt
 \le\int_0^\infty \mathbb E\operatorname{tr}P_{w,t}^2\,dt
 \le4|E|,\qquad
 \int_u^\beta\mathbb E\operatorname{tr}D_w^2\,dw\le4N.                \tag{4}
$$
Indeed $0\preceq K_{w,t}\preceq P_{w,t}$, so the trace comparison holds by eigenvalue monotonicity. The posterior mean of $H_E$ in the retained Brownian channel has diffusion coefficient $P_{w,t}$. Integrate its squared variation from zero to any terminal time and use $\mathbb E|H_E|^2\le4|E|$ as in SD101 (1). The other inequality follows the same way for $A$ in the starting channel with $M$ as side data. These are unweighted trace estimates. The predictions in (1) can concentrate where the covariance is large.

In fact (4) together with the temporal law and an exponentially small $\Lambda/V$ cannot give even a bounded integral of $\chi$ through every fixed $p<1$. Use the **different, nonlocal** spatial weight of [NL99 (3)–(4)](control99.md), keeping its fixed $\beta$ and taking $u=0$. The derivations through (2) and (4) apply there as well. SD101 (1) uses the temporal crossing and gauge-invariant positive row multipliers. It requires no local spatial estimate. NL99 gives $h_B/V=r/64+O(e^{-cB})+o_s(1)$ and $\Lambda/V\le C e^{-c'B}+o_s(1)$ in that order. For the normalization, at fixed large even $B$ apply NL99 (4) at $B$ and $B-2$, and use the same bound at an even period of order $n^2$, $n=V/64$. The positive product trial bounds $\|T\|$ below by the product normalization, while the long trace bounds their log ratio by $O(1/n)$. Use $\Delta\le h_{B-2}-h_B$.

By [ES100 (1)](entropy100.md) and the Gaussian capacity of the retained readings,
$$
 F(p)\ge h_B-2\beta N(1-p).
$$
Fix $p_*<1$ with $6\beta(1-p_*)<r/256$. Then $\liminf_s F(p_*)/V\ge r/128$ for large even $B$ on the NL99 sizes. Consequently (2) forces
$$
 \liminf_s\int_0^{p_*}\chi(p)\,\frac{dp}{1-p}\ \ge c_\beta B-O_\beta(1)              \tag{5}
$$
for this example, even with the smaller cross-covariance ratio in (2). Here constants may depend on the fixed example. This separates the required weighted estimate from the precision integrals (4) at positive density. The example does not address the local Wilson weight.

## Allowing rare large responses

The uniform bound on $\chi$ can be relaxed. Suppose $u<\beta$. At each $p$ put
$$
 R_w=\|J_w\|_{\rm HS}^2/\operatorname{tr}D_w,\qquad
 M_\theta(p)=(\beta-u)^{-1}\int_u^\beta\mathbb E e^{\theta R_w}\,dw,\qquad
 f=\frac{F}{2N(\beta-u)},\quad \eta=\frac{2\Lambda}{\alpha N(\beta-u)} ,
$$
with zero ratio for zero denominator and fixed $\theta>0$. One can replace $R_w$ in the moment by $\|K_w\|_{\rm op}$. Write $x=-\log(1-p)$ and $c=1+2\beta/(\alpha\theta)$. For $0<\eta\le1$,
$$
 \log(f(p)+\eta)
 \le e^{-cx}\log\eta+
 c\int_0^x e^{-c(x-z)}\big[2+\log M_\theta(1-e^{-z})\big]\,dz .       \tag{6}
$$
Indeed $0\le d_w=\operatorname{tr}D_w/(4N)\le1$ since $|A|^2\le4N$. Its mean under the uniform $w$ experiment is $f$. By Jensen under the density $d_w/f$, the smaller ratio in (2) is at most $\theta^{-1}\log(M_\theta/f)$ when $f>0$. Thus $df/dx\le\eta+(c-1)f\log(M_\theta/f)$ by continuity of the product at zero. For $y=f+\eta\le2$, monotonicity of $v\log(e^2 M_\theta/v)$ up to $v=2$ gives $d\log y/dx\le c(2+\log M_\theta-\log y)$. Integrate to obtain (6). If $\eta=0$ the result $F=0$ already follows from (2) at finite size.

Consequently at fixed $\beta,u$ a bounded integral of $\log M_\theta(p)$ against $dp/(1-p)$ through every fixed $p_0<1$ suffices. Even $o(\log(1/\eta))$ on each such interval suffices in limits with $\eta\to0$. NL99 and (6) instead force this integral to grow at least linearly in $B$ through $p_*$ for each fixed $\theta>0$, in the same limits as (5).

Here is a separate Gaussian control showing why the weighting matters. Let $S$ be a fair sign, $A=S$, $H=(S,\ldots,S)$ on $2m$ positions, $\beta=1$, and retain a fixed $m$ positions. This tests the posterior formulas only. Given $U_w,Z_E$ the posterior mean of $S$ is $\tanh L$ where $L=U_w+\sum_{i\in E} Z_i$. Let $D$ be the conditional variance of the full posterior mean $a_w$. Then $K_w=D\mathbf 1\mathbf 1^\top$, $J_w=D\mathbf 1$, $R_w=mD$. Uniformly over $0\le w\le1$,
$$
 0\le\operatorname{sech}^2 L-D\le4\Phi(-\sqrt m),\qquad
 \mathbb E D^2\asymp\mathbb E D\asymp m^{-1/2}e^{-m/2}.             \tag{7}
$$
Indeed the difference is the full posterior mean square error conditional on the retained data. Predicting by the sign of the missing sum alone gives the upper. For $v=m+w$ the density of $L$ is $(2\pi v)^{-1/2}e^{-v/2-l^2/(2v)}\cosh l$. Integrate against $\operatorname{sech}^2 l$ for the upper on $\mathbb E D$, and use $|l|\le1$ for the lower on $\mathbb E D^2$ at large $m$. Every fixed positive integral moment of $R_w$ tends to zero, whereas the average weighted by $D$ grows proportionally to $m$. But $\mathbb E e^{\theta R_w}$ stays bounded for $\theta<1/2$ by the chord bound $e^{\theta mD}\le1+D(e^{\theta m}-1)$. This distinguishes (6) from demanding a bounded weighted average. The rare sign ambiguity has no positive density consequence.

## Remaining test and limits

On the supplied Wilson action at fixed $\beta$, $\Lambda/V\to0$ in the order space first then even period by SD101. For example a bounded integral in (2) on each $[0,p_0]$, $p_0<1$, would give $F(p_0)/V\to0$. Then $I(G;Z\mid U_u)\le F(p_0)+2\beta N(1-p_0)$, so send $p_0\uparrow1$ last. At $u=0$ this would remove the residual by ES100 (1). The needed weighted control at general coupling is open.

At $a\downarrow0$, $L=as\to\infty$, $aB\sim C_*\log L$, [GA30](activation30.md) still needs $h_B\le L^{\delta+o(1)}$ with $\delta<1$ and the separate hypotheses on nontrivial matching, density and reconstruction. A single level of energy $E$ contributes $\log(1+e^{-aBE})$ in a two-state model and its normalized return is $e^{-ajE}$ over an increment $j$ after any earlier wait. At $E=g>0$ the log heat is $L^{-C_*g+o(1)}$, while $E=L^{-2}$ gives bounded log heat and unit limiting return at every fixed physical increment. Free massless Bose modes with $0<|2\pi k/L|\le1/(aB)$ already cost order $(L/(aB))^3$ or more in log heat. Thus vanishing density does not decide the physical rate, total matching or vacuum uniqueness.

[Exact finite checks](wilson102.py) and [output](WILSON102.txt) use the Python standard library with assertions on. Run python3 -B -W error wilson102.py. The tests split a discrete exponential-family score by total covariance, differentiate a mask polynomial independently, count actual four-dimensional face incidences after fixing two joining layers, and compare weighted and unweighted rank-one responses. Dropping either covariance term or using the intact derivative fails. The tests do not establish continuum estimates or the general-coupling input to (2) or (6).
