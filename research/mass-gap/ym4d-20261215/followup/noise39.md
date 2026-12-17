# NS39. A sharp magnetic witness in the smoothed time-zero span

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, noise39 with lead39 and an adversarial reading by nscritic39. Working argument on the supplied pure Wilson measure, conditional on [PC39](paths39.md) and [the sharp-row estimates SR39](row39.md). No independent review.

Use the PA37 range $c m^3\le\beta=\lambda^2\le m^{20}$ with fixed $c>0$, even tori of minimum period $\gg m$ in the sense of diverging ratio, or the Perron law obtained by taking infinite time first at each spatial cutoff. Fix a smooth compactly supported real spatial bump and $f_x=m^{-1}\varphi(x/m)$ on 12-faces at time zero. Write $F_x=\lambda\operatorname{Im}U_x$ in its own base frame. For deterministic common-root paths $P$ as in PC39 put $X^P=\sum f_x\operatorname{Ad}_{P_x}F_x$. Every bounded continuous radial function of $X^P$ lies asymptotically in the closed span of fixed polynomials in [TH37 §1](theta37.md) readings on fixed physical support. The means of a countable list of binary signs suffice for the generators. This is an assertion for the enlarged testing family. It does not identify the law of the PA37 packet.

## A row bound for rough coefficients

We need $\|X^P\|_2=O(1)$ for the smooth bump and $\|X^P-X^Q\|_2=o(1)$ uniformly in permitted paths, from the sharp-row estimates. We also use, with fixed logarithmic powers suppressed in the error, for deterministic scalar weights on the same box,
$$
 \left\|\sum_x w_x\operatorname{Ad}_{P_x}F_x\right\|_2
 \le C\|w\|_{\ell^2}+O_{\log}(m^{.941})\|w\|_\infty.                 \tag{1}
$$
Indeed for $|w|\le m^{-1}$ in PC39's frozen-Hessian path change take $u\asymp m^{.72}$, $b=m^{.88}/\lambda$. Then $M\lesssim\sqrt u\|w\|_2\lesssim m^{.86}$, since $K_u*K_u\le C(1+r)^{-2}$ supported at $r\le Cu$ sums to $O(u)$ on a three-dimensional plane. The curl term becomes $b\|w\|_2$, and the total error is bounded up to logs by
$$
 b\sqrt m+b^2M+bM/\sqrt\lambda+\sqrt m M/\lambda+
 m^2 b(u^{-2}+\lambda^{-1})=O(m^{-.059}).
$$
Replace paths by the time-odd pair of [AN34 §3](scalar34.md) taking direction 1 as time. On each two-dimensional row the lower and upper spatial paths compare by a bounded number of strips. By AN34 (6), valid since $m\le C_c\lambda^{2/3}$, the difference term in (5) there is bounded by $C\sqrt m\|w_{\rm row}\|_1/\lambda\le C_c\|w_{\rm row}\|_2$. Those local strip proofs use [H17.3](heat17.md) and the open segment only. Thus AN34 (7) gives the first term of (1). Rescale the path error. Fixed-size matrix weights follow entrywise.

## Independent face and path noises

From the single TH37 observation add independent-of-observation jointly Gaussian corrections with covariance $(4I_4-\mathbf1\mathbf1^t)m/\beta$ per real coordinate. Given the field, the four arrays are independent with entries $U_e+\theta G_e$, $\theta^2=4m/\beta$. Use two arrays per vector estimate $Y$, one for paths, one for faces. Each array reuses one draw per link throughout.

Put the padded bump inside $r+[0,M)^3$ for dyadic $M\asymp m$. Use all grids with corner $r-\delta$, $\delta$ uniform in $\{0,\ldots,M-1\}^3$, side $2M$. Join a common lower root $r-(M,M,M)$ to that corner by a monotone coordinate trunk and follow the [W11](signed11.md) dyadic tree. These paths $P^\delta$ have distinct edges along each path and a common prefix to the lower corner of any shared cell. Write $D_x^\delta$ for the product of normalized noisy adjoint rotations on this path divided by $s^{|P_x^\delta|}$ with $s=s_{1/\theta^2}=1-O(\theta^2)$ from TH37 §4. Then $\|D\|_{op}\le2$ for large $m$. Each product of length $l$ has conditional mean its exact rotation and expected squared Frobenius error $3(s^{-2l}-1)\le C l\theta^2$.

On the other array form the raw quaternion plaquette $\widetilde U_x$ using conjugation on reversed links. Define
$$
 D_x=\mathbb E_\delta D_x^\delta,\qquad
 Y=\lambda\sum_x f_xD_x\operatorname{Im}\widetilde U_x,\qquad
 \mathbb E[Y\mid U]=\bar X=\mathbb E_\delta X^{P^\delta}.
$$
The last identity uses multilinearity on distinct face links and the split arrays. The grid average is inside $Y$, **before clipping**. Its mean differs from $X^P$ by $o(1)$ in second norm at the common root. A different original root can be connected by a deterministic trunk, leaving the target radius unchanged.

For the error using exact faces and noisy paths, Jensen reduces to one grid. Gauge its tree and trunk to identity. In this frame $D_x^\delta\operatorname{Ad}_{P_x^\delta}^{-1}-I$ jointly have a law independent of the Wilson sample, by Gaussian rotation invariance. Apply (1) conditional on these noise matrices to the weights $f_x$ times their entries. The expected squared coefficient norm costs $C m\theta^2\sum f_x^2=O(1)$ and the supremum term costs $O_{\log}(m^{-.059})$ in norm. This needs no independence between grids.

For the face error expand by nonempty subsets of the four noisy links. Different subsets of physical links are orthogonal conditionally on the field and path array, by centering a link in their symmetric difference. Subsets of size at least two cost in mean square $C\lambda^2\theta^4\sum f_x^2=O(1)$ by bounded incidence and Gaussian moments. For the singleton on a positive link $e$ write $G_eU_e^{-1}=a+v$ with $v$ imaginary. In the face word the inserted term is
$$
 (a+\epsilon_{xe}\operatorname{Ad}_{L_{xe}}v)U_x,
$$
where $L_{xe}$ goes around the face from base to positive tail, through the reversed edge for a negative occurrence, and $\epsilon$ is the orientation sign. Replacing the final $U_x$ by one costs at most $C\lambda^2\theta^2\sum f_x^2/\lambda^2$ in mean square by H17.3. The remaining coefficients at the two incident 12-faces $x,x'$ subtract. We claim
$$
 \|D_x\operatorname{Ad}_{L_{xe}}-D_{x'}\operatorname{Ad}_{L_{x'e}}\|_2\le C/m .
$$
Indeed the smallest shared cell has dyadic side $d$ with probability $O(1/d)$ by counting shifts modulo $d/2$. Cancel the common noisy prefix at bounded norm cost. The two suffixes have length $O(d)$, hence cost $C\theta\sqrt d$ in second norm to reset to their exact values. The resulting loop costs $O_{\log}((\sqrt d+d^2m^{-1.12})/\lambda)$ by PC39 (2). Average these norms with weights $O(1/d)$ as in [W10.7](ward10.md). The noise sum is $O(\theta)$ **without logs**, the loop sum $O_{\log}(1/\lambda)$. Averaging squared suffix errors first would lose a logarithm. Since $|f_x-f_{x'}|\le C/m^2$, extending by zero, singleton errors cost $C\lambda^2\theta^2 m^3m^{-4}=O(1)$. Thus $\mathbb E\operatorname{Var}(Y\mid U)=O(1)$ and, with the smooth row bound, $\mathbb E|Y|^2=O(1)$.

## Alternative derivation of the smooth row bound

The variance calculation itself needs only (1) and local moments. One can recover the smooth row bound and time continuity without assuming either. In the Perron setting only, give the four arrays a common noise $G_0/\lambda$ and residual covariance $(4mI_4-\mathbf1\mathbf1^t)/\beta$. Conditional on $U$, the normalized array sum has correlation $1/\sqrt m$ with $G_0$, the remaining orthogonal modes zero. Integrating the residuals therefore costs at most $1/m$ times the conditional variance of $Y$ by [TH37 §1](theta37.md). Apply [TH36 (1)](theta36.md) componentwise to this residual-averaged estimator on the **unprojected** temporal-gauge transfer. Truncation at each fixed cutoff and convergence in second norm suffice for its $I-R$ inequality. Consequently
$$
 \mathbb E|\bar X(U_j)-\bar X(U_0)|^2\le Cj/m
$$
in open temporal gauge by $I-R^j\le j(I-R)$. Averaging over $m$ successive times costs bounded second norm by PC39 (1) on spacetime weights $f_x/m$, using the temporal root trunk and then averaging over grids. This bounds $\bar X$ and hence $X^P$ in second norm. A smooth average on width $\epsilon m$ instead costs $O(\sqrt\epsilon)$ in the difference. At each fixed width the common-path comparison of PC39 and [WM39 (3)](critical39.md) apply. The time-zero magnetic multiplier is integrable in temporal frequency at fixed spatial momentum, giving $(p_1^2+p_2^2)/(2|p|)$ after that integration. Spatial smoothness allows dominated convergence as $\epsilon\downarrow0$. This route supplies convergence in law for fixed lists, sufficient for bounded radial functions.

## Scalar extraction

Clip $Y$ by radial projection $T_R$ to the ball of radius $R$. Pair two independent copies given $U$, using the four arrays above and separate full grid averages. The scalar
$$
 A_R=\mathbb E[T_R(Y_1)\cdot T_R(Y_2)/R^2\mid U]
 =|\mathbb E[T_R(Y)\mid U]|^2/R^2
$$
is one TH37 reading. Integrate the Gaussian corrections into the bounded raw function. Gauge covariance holds at the common root and all paths lie in a contractible spatial box. For $B_R=\mathbb E[T_R(Y)\mid U]$,
$\mathbb E|B_R-X^P|\le C/R+o(1)$.
For any bounded continuous $h$, tightness and uniform continuity on compacts give $h(R\sqrt{A_R})-h(|X^P|)\to0$ in second norm taking $m$ first then $R$. For each fixed integer $R$ approximate $h(R\sqrt t)$ uniformly on $[0,1]$ by polynomials. Their coefficients and degree are fixed before cutoff limits. Contraction preserves the norm approximation at all nonnegative waits, with no relative error conclusion at small denominators.

Consequently on the sharp-row Maxwell input the radial sinc witness belongs to this translated TH37 completion along a joint Gram subsequence containing the countable readings. A positive mass replacement would change the limit spectrum despite the same extraction argument. No inference extends to a list omitting the constructed readings. Prior route search used W10, W11, TH36, TH37, PA37, open repository PRs for Wilson Gaussian smoothing and arXiv terms for SU(2) gauge-link estimation and dyadic path averaging. No external estimate is imported. [Diagnostic](noise39.py) and [log](NOISE39.txt) check splitting, seams and noise powers.
