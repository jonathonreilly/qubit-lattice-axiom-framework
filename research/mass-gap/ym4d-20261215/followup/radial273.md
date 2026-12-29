# RA273. A radial overlap on one Wilson circle and a pressure control with many weak means

29 December 2026 UTC. Same-family working derivation. Use [CW272 §1](window272.md), [PC272 (2)–(3)](critique272.md) and [WC272 (E)](outside272.md). No empirical or phase input. The sufficiency test below concerns the actual ordinary Wilson circle. The counterexample in §3 concerns a class of concentration and entropy estimates only. [Exact finite controls](radial273.py) test the two auxiliary cuts and the second-moment correction. No independent verification.

## 1. Scalar comparison through the critical scale

Take the prescribed [UV235 §1](outside235.md) trajectory, $8\mid M$, $M/m\to A_0\in(0,\infty)$, $s=2M$, $V=s^3$, $d=M/2$, $\beta\asymp\log m$. Keep all $3V$ temporal faces on the first crossing, $H_e=\beta|X_e-U_e|^2/2$, $b_e=4-2H_e/\beta$, $U^0=(H_e-E H_e)_e$, and $U^d$ the corresponding centered array at the opposite crossing. Here superscripts denote centered action arrays, distinct from the spatial row $U$. Use the ordinary thermal law with all spatial halves and temporal integrations and the actual Perron normalization. Put $W=E_\beta$, $\rho_t=(|D_{t,e}|)_e$, $G_q=\sqrt q\,U^0+Z$ with independent standard real noises. For sufficiently small $t\ge0$, with $q_\pm=t^2(1\pm C_0t)^2/(2\beta^2)$ and absolute $C_0$ sufficiently large,
$$
 I(G_{q_-};W)-C Vt^4/\beta^2
 \le I(\rho_t;W)\le
 I(G_{q_+};W)+C Vt^4/\beta^2.                                      \tag{1}
$$
Together with [AF272](flat272.md) this covers the entire first strip through $t=K V^{-1/4}$ at every fixed $K$, up to vanishing additive errors and the indicated amplitude changes.

For the replacement of one edge condition on all other hybrid outputs and use the resulting prior. With $b=b_e$, $f_w,f$ and $d_1=E[b|w]-Eb$ as in WC272, put $h_w=E[4-b|w]+E[4-b]$. All conditional expectations here use that prior. For either scalar or radial observation,
$$
 \Delta=f_w-f=t d_1 F+t^2(E[b^2|w]-Eb^2)G+O_{L^4}(t^3 h_w).
$$
Indeed subtract the value at $b=4$ before averaging the Taylor remainder. The $b$ derivative of that remainder is uniformly $O_{L^4}(t^3)$, by differentiating the paired cosh series in PC272 for $0\le b\le4$, or the scalar translated Gaussian. More explicitly the radial series is $e^{-tb/2}\sum_{j\ge0}(tb)^j E[(z\cdot v)^{2j}]/(2j)!$ for a uniform unit direction $v$. Up to the required derivatives, terms on a compact $tb$ interval are dominated by polynomials in $|z|$ times $C\exp(C|z|)$. The second-moment difference is at most $8h_w$. As $E_0 FG=0$, the entropy integration of WC272 now gives
$$
          D(f_w\Vert f)=t^2 d_1^2/16+O(t^3 d_1^2+t^4 h_w^2).
$$
Here $\|\Delta\|_4\le C(t|d_1|+t^2h_w)$ controls the denominator correction, using the same inverse likelihood bounds as there. Vary the scalar amplitude by $1\pm C_0t$ to absorb the cubic price. Upon averaging, Jensen gives $E h_w^2\le4 E(4-b)^2=O(\beta^{-2})$ by PC272 (3) at zero precision. This is unconditional, so arbitrary hybrid posteriors are allowed. The chain rule sums the errors. Centering and negating the scalar observations yields (1). In particular no pointwise posterior bound on a hybrid record was used.

## 2. A one-circle criterion without an entropy price for the remote display

Set $S=U^0\cdot U^d$ and $K(q)=\log E e^{q S}$. Then
$$
 I(G_q;W)\le K(q),\qquad
 K(q)=q\,E S+\int_0^q(q-v)\operatorname{Var}_v(S)\,dv,\qquad
 E S=\sum_e E|E[U^0_e|\mathcal B]|^2.                              \tag{2}
$$
Here $\operatorname{Var}_v$ uses the same circle reweighted by $e^{v S-K(v)}$, and $\mathcal B$ is the pair of Gaussian half-step outputs at full precision on crossings $M/4$ and $3M/4$. To verify this, place cut zero halfway between rows 0 and 1. Reflection about each of those two auxiliary crossing centers exchanges 0 and $d$ as crossing indices. By [DC271 §2](critic271.md), at each auxiliary crossing the Gaussian likelihood times its kinetic weight is the product of the two endpoint factors, with the spatial halves kept. Given both full auxiliary outputs, the two open arcs are independent and identical after reversal. In particular $U^0,U^d$ are conditionally independent copies, and $G_q$ and $W$ are conditionally independent. All new noises are independent before conditioning. Equivalently the Gaussian cuts use the nonnegative half kernel with the gauge projection absorbed in the intervening arcs. Decoupling at two ordinary rows displaced by one half-step would change the alignment.

Information with $\mathcal B$ bounds information with $W$. Compare the conditional law of $G_q$ with standard Gaussian probability. The mean divergence equals $I(G_q;\mathcal B)$ plus the marginal divergence. By Jensen it is at most the log of the averaged likelihood second moment. Multiplying two independent conditional translated Gaussian likelihoods and integrating the output gives $\exp(q U^0\cdot U^d)$ exactly. Integrate the two auxiliary outputs to restore the unmodified circle. Differentiation at finite volume proves the other identities. In fact every $E S^j$, $j\ge1$, is nonnegative, being the mean squared norm of the conditional $j$th tensor moment.

Thus $E S=o(\beta^2\sqrt V)$ and $\sup_{0\le v\le q_+}\operatorname{Var}_v(S)=o(V\beta^4)$ suffice at the critical scale, with the same integrated version allowed. The first term detects all ordinary antipodal action covariances on the diagonal. The second includes the changes of all ordered pairs under one coupled tilt. Without that second term, conditional covariance information can be lost. The upper alone gives no necessity test for the Wilson theory.

## 3. A uniform quadratic envelope on every linear tilt permits a large radial strip

Here is a test of proposed deductions from full linear concentration, spectral entropy, small marginal predictions and free first gauges. It is an auxiliary thermal experiment. In particular it does not have the Wilson spatial Gibbs rule. It has no common shift in the mean, and admits a uniform quadratic bound on **all space-time arrays** with zero linear error. It can have arbitrarily large limiting lower bounds on the radial information at $t=V^{-1/4}$.

Fix $D>0$ and take the same size and coupling schedule as above. Put
$$
        n=\lfloor \sqrt V/(D M\beta^2)\rfloor,\quad
        \delta=(2nM)^{-1/2},\qquad c=1.
$$
For large $m$, $n\to\infty$ faster than every fixed power of $\beta$, $n=o(s)$. Partition each spatial line parallel to the first axis into $\lfloor s/n\rfloor$ consecutive blocks of lengths in $[n,2n]$. Randomize by a single uniform cyclic shift of this partition, shared by all lines. For each spatial edge orientation label every block of basepoints separately with an independent fair sign. Thus a hidden state consists of the shift and $k=3s^2\lfloor s/n\rfloor$ signs. Its dimension as a discrete row space is $N=s 2^k$. Use the symmetric stochastic matrix
$$
        P=(1-m^{-2})I+m^{-2}\Pi,\qquad T=P^2
$$
where $\Pi$ refreshes a uniform state. On the ordinary $M$ circle use the state at every intervening half-step as the label for its crossing. The true Perron norm is one. The actual heat is $1+(N-1)(1-m^{-2})^{2M}$, with log $O_D(M\beta^2\sqrt V)$, below the SH170i allowance at these periods and also at $d-1,d$. Expanding the $2M$ factors, no refresh has probability $N(1-m^{-2})^{2M}/\operatorname{Tr}T^M=1-o(1)$. Given any refresh pattern, distinct cyclic segments have independent uniform states, including the case of just one whole segment.

At each crossing and edge use fresh independent fair noise $Z_e=\pm1$ and let
$$
   H_e=c+\delta X_e+a_{X_e}Z_e,\qquad a_+=1/4,\quad a_-=1/8,
$$
where $X_e$ is the sign assigned by its label. These costs are positive and below two eventually. For quaternion signals choose unit rows $\exp(\pm\mathbf i\alpha_e)$ with $2\beta\sin^2\alpha_e=H_e$ and small positive angle. Randomize by fresh simultaneous Haar vertex gauges at each crossing, then use the DC271 Gaussian observations. These pairs represent the crossing geometry separately. They need not fit together as successive spatial Wilson rows. Their squared sum lengths are exactly $4-2H_e/\beta$, and spatial plaquette chords are $O(\beta^{-1/2})$ by telescoping. At every crossing conditional observation insertion on the label space is $P\operatorname{diag}(p_x(z))P$ for the normalized density given label $x$, hence positive. The **visible** output need not factor this insertion into rank one. One can include the actual intermediate label for such a factorization, but no lower bound below uses that extra information.

For any real array $u$ over all times and edges,
$$
   \log E\exp\sum u_e(H_e-c)\le C\sum u_e^2.                        \tag{3}
$$
First integrate the individual noises using $\cosh z\le e^{z^2/2}$. Given the refresh pattern and shifts, integrate each sign the same way. Each independent sign is used at most $2nM$ times, so Cauchy and $2nM\delta^2=1$ give (3). With a fixed intermediate label instead, on its own crossing the extra log price for centering at $c$ is at most $C V\delta^2$ after a quadratic bound, of order $k/M$. This is the scale of a heat log divided by the period. On the full circle $E S=(1-o(1))3V\delta^2$ by the common-label probability and independence of the fresh noises. In particular the linear criterion in (2) need not follow from (3). The subset moments of PC272 (3) also hold directly by $0<H_e\le2$.

### Both observations in the lower bound are radii

For a display $D_u$ on one edge let
$$
  L_e(u)=-\tfrac12(|D_{u,e}|^2-4-4u+2cu/\beta).
$$
Given its cost, the conditional mean is $(u/\beta)(H_e-c)$ and conditional variance $2+u(4-2H_e/\beta)$, by the four independent Gaussian components. These scalar noises are conditionally independent across edges given the costs, since lengths alone determine their law. For the opposite observation $W$ at precision $\beta$, let
$$
    B_e=L_e(\beta)^2+2L_e(\beta)-2-4\beta+2c .
$$
Given the opposite label, $E B_e=a_{X_e}^2+\delta^2$ and $\operatorname{Var}(B_e)\le C\beta^2$. Indeed the conditional mean given the cost is $(H_e-c)^2$, and the fourth centered moment of $L_e$ is $O(1+\beta^2)$ by expanding its linear and quadratic Gaussian terms. To predict $X_e$ average $B$ on the next $\ell=\lceil\beta^4\rceil$ edges of the same orientation along its basepoint line, starting at $e$, and threshold midway between the two known means. Except with probability $O(\ell/n)$ over the shift the window stays within its block. Conditional Chebyshev then costs $O(\beta^2/\ell)$. This gives predictions $\widehat X_e(W)$ of the first signs with error $o(1)$ uniformly, since a refresh has probability $o(1)$. The shifted partition is never shown to the observer.

With $t=V^{-1/4}$ use the statistic $F=\sum_e\widehat X_e(W)L_e(t)$ on the joint and product laws of first radii and opposite radii. Under the joint law
$$
         E F=(1-o(1))3V (t/\beta)\delta.
$$
The fresh first signs $Z_e$ are independent of the opposite record given the labels. Under the product law fix those predictions as arbitrary signs. The centered Gaussian-square terms in $L_e(t)$ have conditional log moment at parameter $h$ bounded by $C h^2$ for $|h|\le1/4$. Indeed the centered term, up to sign, is $(|N|^2-4)/2+\sqrt t A_e\cdot N$ with $|A_e|\le2$, so this follows by completing the square. Multiply over edges and apply (3) to the conditional means. This proves $\log E_{\rm product}\exp(h F)\le C V h^2$ on the indicated interval, uniformly in the predictions. The divergence variational inequality at $h$ a sufficiently small absolute multiple of $t\delta/\beta$ gives
$$
         I(\rho_t;(|W_e|)_e)\ge c_1 V t^2\delta^2/\beta^2
                                      \ge c_2 D                    \tag{4}
$$
eventually for every fixed $D>0$, with positive absolute $c_1,c_2$. No independence of overlapping prediction windows was needed. This example has no single spatially constant hidden shift. The linear bound (3) is consistent with the true heat entropy price of this family and vanishing cross-covariance at every specified edge pair.

### Scale comparison

With $b=\log(1+\beta)$ and $p_*=0.2151298712$, choose instead
$$
     n=\lfloor s^{p_*}/b\rfloor,\qquad
     t=\beta\sqrt{Mn/V}\asymp\beta s^{-1+p_*/2}/\sqrt b .
$$
All the estimates through the first inequality of (4) still apply. In particular $n$ is superpolynomial in $\beta$, $Vt^4=o(1)$, $k\asymp V b s^{-p_*}$ and $Vt^2\delta^2/\beta^2=1/2$. Thus the order of the heat term of [BW273 (1)](bridge273.md) at bounded $K$ and zero linear error cannot be improved to a vanishing cost at this endpoint by the quadratic envelope and heat upper alone. The transfer norm analogue also holds in this example. Indeed $P\operatorname{diag}(E[\exp(\sum u_e(H_e-c))|x])P$ for one step has log norm at most $C\sum u_e^2+C V\delta^2$, by the fixed-label bound after (3) and $\|P\|=1$. The example leaves open stronger estimates based on the local Wilson couplings or on the precise structure of the Gaussian half kernel.

For a check on the time dependence in this family, replace $P$ by the uniform refresh $\Pi$. Then heat equals one and the visible strips vanish by actual independence. A separate fixed finite set of slow signs with eigenratios $e^{-1/m^2}$ contributes asymptotically $\log2$ each to the full heat log. Ratios $e^{-b/m}$, fixed $b>0$, contribute $\log(1+e^{-bA_0})$ each, small for large fixed aspect. These last comparisons keep the full positive factors if added, and say nothing about seeing them in the original radii.

## 4. Aligning the radial and angular scales

One further centering brings (1) all the way through [LA273 (4)](critic273.md). With the same $q_\pm$ after increasing $C_0$ if needed, replace $C Vt^4/\beta^2$ on **both** sides of (1) by
$$
                           C Vt^4/\beta^4 .                           \tag{5}
$$
Indeed define $h_2=E[(4-b)^2\mid w]+E[(4-b)^2]$ under the hybrid prior of §1. The exact identity
$$
 E[b^2\mid w]-Eb^2=8d_1+E[(4-b)^2\mid w]-E[(4-b)^2]
$$
bounds the second coefficient by $8|d_1|+h_2$. In the Taylor remainder subtract both the value and the first derivative term at $b=4$ before taking the difference. The second $b$ derivative of the remainder is $O_{L^4}(t^3)$ by the same differentiated series (its first possible term has degree three in $tb$). The constant cancels, and the affine term costs $O_{L^4}(t^3|d_1|)$. Thus the full remainder costs $O_{L^4}(t^3(|d_1|+h_2))$. For the scalar comparison one uses the translated Gaussian of amplitude $tb/\sqrt 8$ before common translation and sign reversal. The same derivative bounds hold. Orthogonality of $F,G$, Cauchy and the inverse likelihood estimate of §1 give
$$
 D(f_w\Vert f)=t^2 d_1^2/16+O(t^3 d_1^2+t^4 h_2^2).
$$
Average $h_2^2$ using the **fourth** unconditional moment, bounded by PC272 (3). The amplitude change absorbs $O(t^3 d_1^2)$ at each replacement, proving (5).

Put $t_*= \beta^{37/72}V^{-1/4}$, $q_*=t_*^2/(2\beta^2)=1/(2\beta^{35/36}\sqrt V)$. The error in (5) at $t=K t_*$ is $O_K(\beta^{-35/18})$. In particular, in this exact experiment
$$
 \begin{aligned}
 &J(0)-J(Kt_*)\longrightarrow0\quad\text{for every fixed }K>0\\
 &\hspace{20mm}\Longleftrightarrow\
 I(G_{D q_*};W)\longrightarrow0\quad\text{for every fixed }D>0 .    \tag{6}
 \end{aligned}
$$
One strip has mass $I(D_t;W)$, and both together cost between that and twice that by symmetry and nonnegativity of the mixed integrand. Remove the angular term by LA273 (3)–(4). The Gaussian channel is monotone by independent degradation. For either direction choose a strictly larger fixed amplitude on the assumed side to absorb the factors $(1\pm C_0t)^2$. No relative error bound on a single vanishing information, nor comparison at exactly the same amplitude without slack, is needed.

### An absolute Wilson estimate and removal of all repeated edges

In the exponential of (2) separate all multi-indices in which every appearing edge occurs at least twice. Apart from the empty term **their entire contribution** at $0\le q\le D q_*$ is $O_D(\beta^{-35/18})$, without any pressure or heat input. In particular the large number of high powers on repeated individual faces cannot account for a nonvanishing cost.

To prove this, write $B_e=U^0_e U^d_e$, and use $|U^j_e|\le 2\beta$. For large $m$, $4q\beta^2\le1$. Even after taking absolute values the sum in question is at most
$$
 E\left[\prod_e (1+C q^2 B_e^2)-1\right].
$$
For any distinct set $F$ of edges, Cauchy and stationarity give
$$
 E\prod_{e\in F} B_e^2
 \le E\prod_{e\in F}|U^0_e|^4
 \le C^{|F|} E\exp\left(\tfrac12\sum_{e\in F}H_e\right)
 \le C_1^{|F|}.
$$
Use the bounded mean of $H_e$, then [PC272 (3)](critique272.md) at zero precision and parameter $1/2$. Thus the price is at most $\exp(C_2 V q^2)-1$. All remaining monomial expectations are nonnegative by the same conditional square as in (2), coordinate by coordinate. Terms with singleton edges, **including** products of such terms with repeated edges, remain. The bounded quadratic pressure control in §3 can already pay an order-one singleton cost at a smaller precision. This Wilson estimate does not by itself bound those terms or justify independent sampling of the edges.

For exact independent circle samples the no-singleton sum can be read as $\prod_e(e^{qB_e}-qB_e)-1$. Its second moment is $O_D(Vq^2)$ by applying the same argument to the square of the product and using $(e^x-x)^2\le1+C x^2$ on $[-1,1]$. An absolute error $\xi$ with failure probability at most $\zeta$ therefore costs at most $\lceil C_D Vq^2/(\xi^2\zeta)\rceil$ independent trials at $q>0$ by Chebyshev. This is an outer count only. In particular, distinct monomials evaluated on the same trajectory are not independent. No variance claim for the full exponential or sampler is implied.

There is a stronger conclusion even for the mixed terms. Define
$$
 P(q)=E\prod_e(1+qB_e)
   =1+\sum_{\varnothing\ne F}q^{|F|}
                 E\left|E\left[\prod_{e\in F} U^0_e\mid\mathcal B\right]\right|^2 ,
$$
where the last expression denotes the **mean of the square** of each conditional expectation. For any fixed $\eta>0$ and $D<\infty$, uniformly on $0\le q\le D q_*$,
$$
 \boxed{0\le\log P(q)\le K(q)\le
 \frac{\log P((1+\eta)q)}{1+\eta}+ C_\eta V q^2.}                   \tag{7}
$$
Indeed all factors stay positive. Use $\log(1+x)\ge x-Cx^2$ on $|x|\le1/2$ with $x=(1+\eta)qB_e$. Exponentiate, apply Hölder with powers $1+\eta$ and $(1+\eta)/\eta$, and use
$$
 E e^{C_\eta q^2\sum B_e^2}\le E\prod_e(1+C'_\eta q^2 B_e^2)
                    \le e^{C''_\eta V q^2}.
$$
The first inequality holds eventually since $q^2\beta^4\to0$. The second is precisely the distinct-set moment argument above. The lower bounds use conditional squares and $1+x\le e^x$.

Consequently one may remove **all** repeated-edge terms in testing whether $K(Dq_*)\to0$ for every fixed $D$. This uses slack in the amplitude and does not subtract two uncontrolled divergent moments. More quantitatively $K(q)-\log P(q)$ is bounded by the price in (7) and the change of the distinct-edge test, not simply by $O(Vq^2)$ at identical arguments. A common label that is weak at each edge can still make the very first coefficient $E S$ large. The remaining test involves conditional products on arbitrary sets of **distinct** temporal faces of one crossing. This suffices for (6) but (6) need not imply a small exponential moment.

**Decision.** Test (7) first on the one-edge coefficient $E S$, then use the whole distinct-edge sum. At the prescribed coupling these upper bounds are open, including control of changes in variance under the tilt. The larger-precision integral, total interacting match, simple vacuum and positive physical edge remain unproved.
