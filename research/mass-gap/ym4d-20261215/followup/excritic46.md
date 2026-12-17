# XC46. Conditional directions and the price of random precision

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, excritic46. Same-family adversarial research on [TF46](tensor46.md) and [EX46](external46.md) at the [round input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/ad926229e4293bb7aefe485c945b394c352513da). No independent standing, empirical assumption or physical gap conclusion.

**Results.** The largest $r$ directions chosen after observing a slice exterior cost at most order $\sqrt{r+R}$ in TF46, by opposite rotations of the *central* links. This also applies after a sequential search of the exterior. In EX46 the full integrated drift criterion is sufficient with a sharper constant. Its specific fixed tail mass can reject a gapped signal spread over many links, even though it passes that same signal on one link. A variable tail mass repairs this comparison. A separate choice controls the extra terminal conditioning uniformly for actual Wilson inputs.

## 1. A conditional improvement at the original crossing

Use the pure isotropic four-dimensional Wilson SU(2) law, probability Haar, half trace, even spatial period $n\ge4$, stationary time first, $\beta\ge1$. In the notation of [SG34](score34.md), [OD43B](odcheck43.md) and TF46 §1 write $P$ for the true Perron transform, $M$ for the spatial half weight and $Y,X,Z$ for the stationary triple. For a nonempty set $J$ condition on $e=X_{J^c}$. In the frame $X_i e_a$ for imaginary quaternion units $e_a$, write $D$ for the derivatives on $J$. Take real $f\in L^2(\pi)$ and
$$
 L=f(Y)-f(Z),\quad d_e=E_e L^2/2,\quad
 w_e=L^2/(2d_e),\quad H_e=E_e w_e\log w_e,\quad
 K_e=E_e[(D Pf)(D Pf)^*].
$$
The zero case follows by constancy and we take $H_e=0$ there. For almost every exterior, simultaneously for all real symmetric $B$,
$$
 |\operatorname{tr}(B K_e)|
 \le C\beta d_e \sqrt{\|B\|_{\rm HS}^2+H_e\|B\|_{\rm op}^2}.        \tag{1}
$$
Infinite entropy is allowed, with the zero matrix trivial. Since $H_e\le2(R_e-1)$, this improves TF46 (1) at large rarity. OD43B (4) already gives the analogous dependence for a **fixed** frame matrix before the exterior is revealed. Its one-crossing argument uses identical amplitudes at both ends, which conditioning on just the central exterior does not preserve.

### Opposite rotations

Set $U_{ia}=\beta\langle X_i e_a,Y_i-Z_i\rangle$. Uniformly in $e$,
$$
                        E_e e^{t\cdot U}\le e^{9\beta |t|^2}.       \tag{2}
$$
Indeed, put $h=M\psi$ and $A(x)=\int e^{\beta x\cdot y}h(y)\,dy$. After fixing $e$, integrate $x_J$ against Haar in what follows. The normalizer of the conditional triple, up to constants, is $\int M(x)^2 A(x)^2 dx_J$, since the two row denominators cancel the two copies of $A$ in the stationary density. Identify $t_i$ with an imaginary quaternion and put
$$
 q_i=(1+t_i)/\sqrt{1+|t_i|^2},\qquad x_\pm=xq^{\pm1},
$$
using identity outside $J$. The tilt changes $\beta x_i$ in the two exponents to $\beta\sqrt{1+|t_i|^2}(x_\pm)_i$. Reducing their lengths to $\beta$ costs at most $e^{\beta |t|^2}$ for the product. Along $x q^s$ the absolute second derivative of $\log M$ is at most $8\beta |t|^2$. A plaquette costs at most $\beta/2$ times the squared sum of its four speeds, each speed is $\arctan |t_i|\le|t_i|$, and each link occurs four times. Therefore
$$
 M(x)^2 \le e^{8\beta |t|^2} M(x_+) M(x_-).
$$
Cauchy on the two translated copies of $MA$ and Haar invariance prove (2). This keeps all the unknown endpoint dependence. Translating $A$ without paying for $M$ would fail even for $M=e^{\beta x_0}, A=e^{-\beta x_0}$ on one quaternion, since the resulting integral at angle $\theta$ is $E_{\rm Haar}e^{2\beta(1-\cos\theta)x_0}>1$ for $0<\theta<\pi$.

Averaging (2) at $t=\sqrt{2s}B^*G$ with independent standard normal $G$ gives
$$
 \log E_e e^{s|BU|^2}\le-\tfrac12\log\det(I-36\beta s BB^*)
 \le 36\beta s\|B\|_{\rm HS}^2
$$
at $s=1/(72\beta\|B\|_{\rm op}^2)$ for $B\ne0$. Jensen against $w_e$ applied to $e^{s|BU|^2}/w_e$ gives
$$
 E_e w_e |BU|^2\le36\beta\|B\|_{\rm HS}^2+72\beta H_e\|B\|_{\rm op}^2. \tag{3}
$$

### The weighted divergence

At fixed $e,Y,Z$ the law $\mu$ of $X_J$ has density proportional to $M^2(x)e^{\beta x\cdot(Y+Z)}$. Write $V$ for the tangent field with frame coefficients $BU$, and $\delta_\mu$ for adjoint divergence. Row differentiation gives $D Pf=E[LU\mid X]/2$. Integrate by parts over the central links alone to get
$$
 \operatorname{tr}(B K_e)=\tfrac12 E_e[L r\,\delta_\mu V],
 \qquad r=Pf(X)-(f(Y)+f(Z))/2,\qquad E_e r^2=d_e/2 .
$$
Here the subtracted term is constant in this integration, and the variance identity uses conditional iid neighbors. The squared left side is at most $(d_e^2/4) E_e w_e|\delta_\mu V|^2$. The weight is itself constant on this central integration. By OD43B (2),
$$
 E_\mu|\delta_\mu V|^2\le E_\mu\big[\|\nabla V\|_{\rm HS}^2+(2+18\beta)|V|^2\big].
$$
This follows by moving one covariant derivative through divergence, giving the trace of the square of the derivative matrix bounded by its squared Hilbert–Schmidt norm, Ricci $2I$, and minus the log Hessian bounded by $18\beta I$ from the preceding incidence count and two temporal terms. The derivative matrix of the coefficient vector $U$ is block diagonal of operator norm at most $2\beta$ by quaternion multiplication. Differentiating the frame at fixed coefficients costs at most $3|BU|^2$ in squared norm, by projecting the ambient derivative onto the tangent space. Thus
$$
 \|\nabla V\|_{\rm HS}^2\le8\beta^2\|B\|_{\rm HS}^2+6|BU|^2 .
$$
No conditional concentration of the ambient radial displacement is needed. Insert (3) to obtain (1). All differentiations use smooth compact kernels at a fixed cutoff. The endpoint integrals for square-integrable readings are finite by the positive continuous stationary density.

### Scope after selection and waiting

The set $J$ can itself consist of the links left unrevealed by any finite search that chooses the next link or stops from the values already seen and independent randomness. Condition on the search seed. For each finite ordered list the event of that list and stop depends only on the revealed links. Disintegration therefore leaves the same conditional law. An empty remainder contributes zero. This excludes finding large derivatives by looking first at the unrevealed values.

Let $d=E d_e$, $H=E[w\log w]$ with $w=L^2/(2d)$. For $d>0$, $E d_e H_e\le dH$ by entropy decomposition, the difference being $E[d_e\log(d_e/d)]$. Choose the rank-$r$ spectral projection at each exterior and apply Cauchy, padding with zeros. Then
$$
 E\sum_{i\le r}\lambda_i^\downarrow(K_e)\le C\beta d\sqrt{r+H}.      \tag{4}
$$
For the waits and increments of TF46 (4), keeping its notation $c_j,b,\rho,U_t,L_*$, this gives
$$
 \frac{\sum_{t<b} E\sum_{i\le r}\lambda_i^\downarrow(K_{e,t})}
 {\beta c_j\sqrt{r+L_*}}
 \le C_\epsilon\rho\sqrt{1+\log(1/\rho)}.                           \tag{5}
$$
Indeed on the uniform mixture of the $b$ pair laws the loss density is $U_t^2/(2\rho)$. Its entropy bounds $\sum_t d_t H_t/(\rho c_j)$ above by the same decomposition, and is at most $(2/\epsilon)\log E[(U_t^2/(2\rho))^{1+\epsilon/2}]$ by Jensen under this density. Apply Cauchy again. This is useful when $L_*$ is finite. A common strictly positive lower bound for this smaller-denominator test on a total matched centered family after every fixed physical wait would have the implication in TF46 §4. No such lower bound is shown here.

For the concrete $g=P^{2m}(1-P^m)h$ in TF46 (5) at [MC35 §4](matching35.md), $c_0=q>0$ on the actual stationary crossing, $w'=j/m$, $H_j'=1+\log m+w'$, one obtains
$$
 \frac{E\sum_{i\le r}\lambda_i^\downarrow(K_{e,0})}{\beta c_j}
 \le \frac{C_q}{m}\sqrt{r+H_j'},\qquad
 \frac{E\sum_{i\le r}\lambda_i^\downarrow(K_{e,0})}{\beta}
 \le \frac{C\sqrt{r+\log(2m+2j)}}{m(1+w')^3}.                        \tag{6}
$$
Use $H\le\log(8/d)$ for the loss of the waited input of supremum at most two, then TF46's upper bounds on $d/c_j$ and $d$ and lower bound on $c_j$. The function $z\sqrt{r+\log(8/z)}$ increases on $0<z\le1$. These estimates hold for all sufficiently large dyadic $m$ with the prescribed margins, $n/m^2\to\infty$, without changing $\beta_m$. In particular the first ratio vanishes for $r=o(m^2)$ and $j=o(m^3)$ simultaneously, even at vanishing surviving norm. A small upper bound alone does not imply a positive loss.

## 2. Endpoint price in EX46

Write $N=3n^3$ and let $V_{\rm eq}(t)$ denote the mean conditional variance at equal precision $t$, $V_p(t)$ the rate average. Use EX46's assumptions including bounded centered $f$. At equal terminal precision the posterior endpoints are iid because $-\beta|X+Y|^2/2$ cancels the mixed term. For nonzero $f$ put $s_f=\langle f,Pf\rangle/\|f\|^2$. Thus
$$
 \frac{V_p(0)}{V_p(\beta)}\ge \frac{V_{\rm eq}(0)}{V_{\rm eq}(\beta)}
       =\frac{1+s_f}{1-s_f}.
$$
If (11) there holds with common $B$ for **all** transfer iterates, then (3) there gives $s_f\le (m e^{B+o(1)}-1)/(m e^{B+o(1)}+1)$ with uniform error. At the fixed cutoff apply this to $P^j f$ and let $j\to\infty$. The resulting Rayleigh quotients tend to the top of the spectral support, by tilting the positive measure by $x^{2j}$. Hence the lower edge in $-m\log P$ on each such support is at least $2e^{-B}+o(1)$. This improves the sufficient constant in EX46. A total centered matching with positive-time Gram convergence, nontriviality and coverage of all surviving sectors is still required. The support argument uses arbitrary waits at fixed cutoff, stronger than testing fixed physical waits after limits.

### A failure of necessity for the stated rates

Take the EX46 two-point comparison with $E=1$, $\beta=m$, $r=e^{-1/m}$, $B_0=\operatorname{arctanh}r$ and $\eta=(1-r)/2$. Repeat the same sign on $N$ links, with the two points on each link
$$
 \left(\sqrt{1-B_0/(N\beta)},\ \pm\sqrt{B_0/(N\beta)},0,0\right).
$$
Use the two configurations with equal masses and unchanged exponential crossing. Their sign interaction is still $B_0$, so the energy remains one. For the sign reading, the standardized informative terminal means are the common $F$ of EX46 times $2\sqrt{a_i B_0/N}$. Orthogonal projection onto that vector reduces the calculation exactly to the scalar formula there with rate $\bar a=N^{-1}\sum_i a_i$. This controls a single coherent signal and uses no independent copies of the sign.

With EX46's rates, $\Pr(a_i\ge2)=1/8$. For $N\to\infty$ one has $\bar a\ge17/16$ with probability tending to one by the variance bound for the count. The scalar ratio $V_a(\beta)/\eta$ is nonincreasing in $a$ by adding information. At every fixed $a>1$ it tends to zero by the bounded integrand in EX46 §5, whereas it equals one at $a=1$. Thus $V_p(\beta)=o(\eta)$ and the integrated log price exceeds $\log m$ by a quantity tending to infinity. Even the ordinary-field price does so, since EX46 (3) with its choices removes a fraction $o(1/\log m)$ of that integral. This comparison uses a singular two-configuration prior outside ordinary Wilson theory. It does not challenge the sufficiency statement or the one-link calculation.

### A tunable tail

For $0<\theta\le1/2$, $0<w\le1$ take
$$
 p(a)=2\theta a^{-3}+(1-\theta)w^{-1}{\bf1}_{[1,1+w]}(a),
 \qquad a\ge1 .
$$
Then EX46 (3) holds with $w^{-2}$ replaced by $(w\theta)^{-2}$. Indeed $2\theta x^{-2}\le xp(x)\le C w^{-1}x^{-2}$. In EX46 §3 the first charge costs $C/(w\theta)$, the dilation average costs $C/\theta$ against $p$, and the last interval in $a$ costs $C/(w\theta)$ against $xp(x)$, with the original initial factor $C/w$ in the second charge. All other steps are unchanged. With $\theta=w=\log^{-2}(2m)$ the original exceptional fraction is still $o(1/\log m)$. Now $E(\bar a-1)=\theta+(1-\theta)w/2\le3w/2$, so $\Pr(\bar a\le1+3w)\ge1/2$. EX46's scalar lower estimate on $1\le y\le2$ applies there since $w B_0=o(1)$. Hence $V_p(\beta)\asymp\eta$ uniformly in $N$ for this test.

A different choice gives an all-reading comparison on actual Wilson pairs. For **any** such rates,
$$
 0\le\log\frac{V_{\rm eq}(\beta)}{V_p(\beta)}
 \le4\beta N[\theta+(1-\theta)w/2].                                  \tag{7}
$$
For fixed rates increase one precision at a time from $\beta$. Its contribution to negative variance derivative is at most four times the current mean conditional variance, by conditional Cauchy and $|S_i|\le2$. Integrate and use Jensen on averaging the resulting exponential lower bound. For example take $\theta=w=(\beta N)^{-2}$. The extra log cost is $o(1)$ for every nonzero input, independent of waits. On sequences with $\beta\gtrsim m$, $\log N=o(\beta)$, the large-field flags $R=\sqrt{\beta/2}$ still cost a fraction $o(1/\log m)$ for bounded neighborhoods, even with this choice. One can also take $d=(\beta N)^{-10}$ for the small-ball test. This last threshold is much smaller than the star threshold in EX46. This argument does not simultaneously retain that threshold, unrestricted volumes and a uniform terminal price. The ordinary-field upper remains open.

### Direct equal-precision flags on smaller volumes

For a separate finite-volume estimate, use **only** equal precisions, retaining terminal equality. At each $t>0$ and with $b$ the incidence bound in EX46 §1, let $D_{\rm eq,flag}$ be the version of its flagged drift at these precisions. Then
$$
 D_{\rm eq,flag}(t)\le C b N (e^{-cR^2}+d^4)\, V_{\rm eq}(t),       \tag{8}
$$
with the small-ball term again omitted at $t<1$. Indeed the squared covariance of a summand is bounded pointwise by four times the posterior variance. Fix one flagging link and condition on the other observations. The variance density in its own reading is exactly EX46 (8) with $U_0=F$ and $l=t$. On the outer tail, a radial translation inward by $R\sqrt t/2$ improves every Gaussian likelihood by a factor at least $e^{3R^2/8}$ and costs at most eight in the Jacobian. The change of likelihood applies before the infimum over constants. For $t\ge1$ the same density is comparable to its average on the unit ball by the likelihood ratio there. The small ball thus costs $O(d^4)$. Sum the incidences, without any rate displacement. In particular for bounded $b$ at $\log N=o(\beta)$ the log price of deleting the outer flags $R=\sqrt{\beta/2}$ up to time $\beta$ is $o(1)$ uniformly in all waits and surviving norms. With $d=(\beta N)^{-1}$ the same holds for the inner test. The factor $N$ prevents this argument from replacing the volume-uniform fraction of EX46.

## 3. Adversarial review and checks

I found no failing step in EX46 (1)–(10), the implication from its open hypothesis (11), or TF46 (1)–(5) under their written hypotheses. For EX46 the first-hit event is measurable at the bounded stop. Given the true input, the projected future noise uses only the terminal Gaussian coordinates of the short path, even if the hit used a bridge. At correlation $1/2$ the squared kernel costs $e^{|x|^2/5}$ times an absolute constant, whose square is integrable. In the inner test the four-dimensional occupation argument gives hit probability $O(d^2)$ after averaging initial observations, and the projection square root costs $O(d)$. The initial variance density comparison uses pointwise likelihood ratios before minimizing over the constant, so arbitrarily rare inputs are allowed. The $j$-channel gain in (9) needs the continuous dilation. There is no comparison of the same flags pointwise on the equal-rate slice. For TF46 the mixed log-gradient identity retains both terms. The rectangle mass equals the expectation of the positive increment divided by four times its scale. Multiplying by the squared scale factor therefore gives between one and four times the positive squared increment. Conditional iid symmetry gives exactly $d_e$, with no factor of two. The stationary normalization in (5) agrees with [VH45 §3](visible45.md). The full-trace square-root size dependence already occurs in OD43B. The extension concerns directions chosen using the exterior.

Read EX46 and TF46 drafts with SHA-256 prefixes b9dff90e7e3414e4 and 0e2ab170fdefc818. Compared [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round46.md), [handoff](sources45.md), SG34, [OD43](outside43.md), OD43B, [EL45](external45.md), [EC45](elcheck45.md), [ER45](eccheck45.md), MC35 and VH45. Default-branch and open PR searches for Wilson gradient tilt and conditional Bochner gave no matching result beyond the October recovery PR #10172. Literature screening for SU(2) conditional concentration and transfer gradients gave no imported result. The independent Gaussian test in (3) follows the method of Daniel Hsu, Sham M. Kakade and Tong Zhang, [Theorem 1 proof (4)–(6)](https://arxiv.org/pdf/1110.2842), also used by OD43B. Compared Pierre Bizeul, Boaz Klartag and Joseph Lehec, [Lemma 3.4 and (31)–(34)](https://arxiv.org/pdf/2610.05474), for the time-averaged projection precedent in EX46. No KLS or arithmetic theorem enters.

[Finite controls](excritic46.py) and [output](EXCRITIC46.txt) test the one-quaternion conditional divergence by Haar disk quadrature, perturb the spatial weight, distinguish translated products from untranslated squares, test the spectral factor, and compare the coherent likelihood to the scalar reduction. Replayed the two source runners against their logs. These checks give no asymptotic certification. Next seek a lower bound in (5) after an adaptive search of the exterior, or a Wilson estimate of the ordinary drift through the full terminal time without charging global maxima.
