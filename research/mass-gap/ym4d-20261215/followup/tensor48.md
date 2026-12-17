# TS48. A single Gaussian read of the odd neutral circle

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor48. Same-family exploration on the [round input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/1442c56c61e969bf48dd42a8d426f6962e0afde6). Two estimates. First the log heat admits a conditional-information comparison ending **exactly at** precision $\beta$. Second, the contribution of small local fields at equal precision has a logarithmic volume price in place of the link count in [XC46 (8)](excritic46.md). The drift on ordinary fields remains open.

## 1. Keep the stationary crossing and change its two-end weight

Use [TG47 §1](tensor47.md) on isotropic pure four-dimensional Wilson SU(2), probability Haar, half trace, stationary time first, even spatial side $n\ge4$, $N=3n^3$, $\beta\ge2$. The raw pair $V=(X,X')$ has probability $q\propto h(X)h(X')\exp(\beta X\cdot X')$ relative to two Haar slices. Here $h=M\psi$ with the spatial half weight and unit Perron vector. The marginals are $\pi=\psi^2 dx$. Write $P$ for the raw Perron transition, $R$ for its flat-neutral physical restriction extended by zero and $L_s$ for the kernel of $R^s$ relative to $\pi$. Include the vacuum in $H_i=\operatorname{Tr}R^i$, $h_i=\log H_i$. At $j=2s+1$, $s\ge1$, use
$$
 f_y(x)=L_s(x,y),\qquad
 dQ(V,y)=\frac{f_y(X)f_y(X')}{H_j}\,dq(V)d\pi(y).
$$
This is one raw seam with the projected long arc. Indeed $R^s P R^s=R^j$. The two-end marginal density relative to $q$ is $L_{2s}(X,X')/H_j$ and each of the three slice marginals has density $d_j/H_j$ relative to $\pi$, with $d_i(x)=L_i(x,x)$. For $X$ this follows by integrating $P(X,dX')L_{2s}(X',X)$.

Under either law observe $O_t=tS+W_t$ with $S=X+X'$ and independent standard Brownian motion in $4N$ dimensions. Write $Y=y$ for the third slice. Define
$$
 B(t)=I_Q(V;Y\mid O_t),\quad
 \widehat B(t)=\int D_{\rm KL}(Q(dV\mid O_t,Y)\Vert q(dV\mid O_t))\,dQ(O_t,Y).
$$
In particular $\widehat B-B$ is the mean posterior divergence of the two pair laws. For either $A=B$ or $\widehat B$,
$$
 \boxed{\quad h_j\le B(0)-B(\beta)\le A(0)-A(\beta),\qquad
 A(\beta)\le2(h_{j-1}-h_j),\qquad B(0)\le2h_s-h_j.\quad}             \tag{1}
$$

**Endpoint.** At $t=\beta$ the likelihood contains $-\beta|S|^2/2$, cancelling the mixed term of $q$ because each slice has squared norm $N$. Given $w=O_\beta$, the reference endpoints are independent with common law $\mu_w(dx)\propto h(x)e^{w\cdot x}dx$. Put $g_y(w)=\mu_w f_y$ and $\nu=q_{O_\beta}$. The density of $(w,y)$ under $Q$ relative to $\nu\pi$ is $g_y(w)^2/H_j$, and $g$ integrates to one in either variable against the reference. Its squared-law affinity with the product of its marginals is at most $H_j^{-1/2}$ by Cauchy applied under $g\,d\nu\,d\pi$ to the two square-root marginal densities. Hence $I_Q(O_\beta;Y)\ge h_j$ by Jensen. Conditional independence of the noise given $V$ gives $B(0)-B(\beta)=I_Q(O_\beta;Y)$. The extra divergence in $\widehat B$ decreases by data processing.

Given $w,y$, the two tilted endpoints are independent with identical density $f_y/g_y$ against $\mu_w$. Thus
$$
 \widehat B(\beta)=2E_Q\log\frac{f_Y(X)}{g_Y(w)}
 \le 2\log E_Q\frac{f_Y(X)}{g_Y(w)}
 =2\log(H_{2s}/H_j).
$$
Indeed integrating $X'$ cancels $g_Y$ and leaves the integral of $f_Y(X)^2$. This compares two true normalized heats without an extrapolation beyond $\beta$.

**Rarity.** In the formula for $B(0)$ use $f_y(x)^2\le d_s(x)d_s(y)$ by spectral Cauchy. Also $E_Q\log L_{2s}(X,X')\ge E_Q\log d_j(X)$ by projecting the pair divergence onto its first slice. Therefore
$$
 B(0)=h_j+E_Q\log\frac{f_Y(X)f_Y(X')}{L_{2s}(X,X')d_j(Y)}
 \le h_j+2 E_Q\log(d_s(X)/d_j(X))\le 2h_s-h_j.
$$
The upper bound applies to $B$. On a two-state chain with masses $(1-p,p)$, centered eigenvalue $r\to1$ and fixed $j$, $Q_X$ assigns the rare state mass $[p+(1-p)r^j]/H_j\to1/2$ as $p\to0$. Hence $\widehat B(0)-B(0)$ can diverge even when $B(0)\le\log2$.

**Price.** Let $\mu$ be $Q_V$ for $B$ and $q$ for $\widehat B$. Set
$$
 D_e(t)=\tfrac12 E_Q|E_Q[S_e\mid O_t,Y]-E_\mu[S_e\mid O_t]|^2,\quad
 D=\sum_eD_e,\qquad K=\int_0^\beta D(t)/A(t)\,dt .
$$
By the entropy chain rule $A(0)-A(t)$ is the mean output divergence from $\mu$ with input $Q_{V|Y}$. The output likelihood ratio is a martingale under the reference. Its diffusion coefficient is the ratio times the displayed posterior mean difference by differentiation of the Gaussian likelihood. The innovation $dO_t-E_\mu[S\mid O_t]dt$ has zero conditional drift and identity quadratic variation. Itô on $u\log u$ gives $-A'=D$. The finite-cutoff likelihood ratios are bounded above and away from zero. For $H_j>1$ finite-precision posteriors are equivalent to their priors, so $B(t)>0$. Consequently
$$
 \boxed{\quad h_j\le h_{j-1}\frac{2(e^K-1)}{2e^K-1}
            \le h_{j-1}\exp[-1/(2e^K-1)].\quad}                      \tag{2}
$$
At $H_j=1$ the heat target is automatic.

**The initial interval on both priors.** Through $c\min(1,\beta/\sqrt N)$ the contribution to $K$ is at most $\log2$. For $\widehat B$ use [GC47 (1)](tgcritic47.md). Each tilt $f_y(X)f_y(X')$ is simultaneously gauge invariant and $O_t$ can be formed by adding two independent endpoint reads at precision $2t$ and halving.

For $B$, GC47's orbit and clipping proof applies to $\mu=Q_V$ if its exponential moment estimate holds there. Indeed $\mu$ is simultaneously invariant and the tilt relative to $\mu$ simply divides the previous tilt by $L_{2s}(X,X')$, up to a $y$-dependent scalar. For any subset $D$ of the spatial faces of $X$ or the temporal faces of the seam in **one** orientation, write $h_p=1-\operatorname{Re}U_p$. We have
$$
 E_\mu\exp((\beta/2)\textstyle\sum_{p\in D}h_p)
 \le 8 E_{\rm ordinary\ circle}\exp((\beta/2)\textstyle\sum_{p\in D}h_p)
 \le 8e^{C|D|}.
$$
In fact in physical Haar coordinates let $T$ be the unnormalized gauge-projected transfer, and $\Pi_0$ the neutral projector. For spatial faces the numerator before normalization is the trace pairing of a positive multiplier with $\Pi_0 T^j$. For temporal faces it is the trace pairing of $\Pi_0 T^{j-1}$ with the modified crossing having the selected couplings halved. That crossing is positive by the inner-product exponential expansion and projection, since the simultaneous gauge symmetry survives at varying couplings. In both cases deleting $\Pi_0$ increases the numerator weakly. The denominator loses at most eight since $\Pi_0$ averages the eight flat twists, each twisted trace nonnegative by the positive kernel. The last inequality is the layer Hölder argument of GC47 and [H17.3](heat17.md), valid also at odd period. For nonempty $D$ absorb the eight into $C$ and for empty $D$ use one. Thus the mixed-orientation Hölder and product expansion of GC47 yield $E_\mu e^{\lambda\sum h_p^2}\le e^{C\lambda N/\beta^2}$ for $0\le\lambda\le c\beta$. This proves the needed input without controlling the possibly divergent pair divergence.

## 2. Small local fields without extra observations

The following bound uses only $|S_e|\le2$ and independent four-dimensional Gaussian noises. Give each $e$ at most $b$ neighboring indices, possibly including itself. Flag its summand when some neighboring $i$ has
$$
 |O_{t,i}|>2t+u\sqrt t,\qquad\text{or, for }t\ge1,\quad |O_{t,i}|\le d
$$
with $u\ge1$, $0<d\le1/2$. Let $D_{\rm flag}$ include the indicator **inside** the expectation. For any integer $k\ge1$, $a_k=e^8\,8^{k+1}/(k+1)!$,
$$
 D_{\rm flag}(t)\le C b(dk)^4D(t)
       +C b N(e^{-c u^2}+(dk)^4 a_k^2) A(t).                       \tag{3}
$$
All constants are absolute. This is a relative bound at every precision with the reference chosen in §1.

**Proof.** Fix $y$ and the other observed fields. Compare the two posterior laws $p_z,q_z$ of $V$ given also $O_{t,i}=z$, using respectively $Q_{V|y}$ and $\mu$ as prior. Let $m(z)$ be the conditional density of $z$ under the first law and $J(z)=m(z)D_{\rm KL}(p_z\Vert q_z)$. This is a density of the remaining cost. To see how it changes under translation use a common integrating measure on $V$ and the two unnormalized likelihood densities $a_z,b_z$ of $(V,z)$ given the exterior under the two priors. Then
$$
 J(z)=\inf_{\lambda>0}\int
 [a_z\log(a_z/(\lambda b_z))+\lambda b_z-a_z].
$$
The minimizer equalizes masses. The integrand is nonnegative and scales linearly if both densities are multiplied by the same function. On the outer tail move $z$ inward by $u\sqrt t/2$ on its ray. Every Gaussian likelihood increases by at least $e^{3u^2/8}$, since the drift length is at most $2t$, and the Jacobian price is at most eight. Pinsker bounds the local squared mean difference times $m$ by $8J$. This proves the outer contribution after summation.

On the cube $C_0=[-1,1]^4$ and $t\ge1$, both $J(z)$ and $m(z)$ are comparable to their values at zero by the same likelihood-ratio argument. Use the two posterior probabilities $p_0,q_0$ there. The difference of the $S_e$ means at $z$ has numerator
$$
 G(z)=\int(S_e(v)-S_e(v'))\exp(z\cdot(S_i(v)+S_i(v')))
                               dp_0(v)dq_0(v')
$$
and denominator the product of two exponential averages, bounded above and below on $C_0$. Subtract $q_0$ from $p_0$ in the numerator by antisymmetry. Truncating the exponential through degree $k$ now gives a polynomial $P_k$ with
$$
 \sup_{C_0}|G-P_k|\le 8a_k\|p_0-q_0\|_{\rm TV}.
$$
The subtraction keeps the error small even on an extremely weak signal.

For any such polynomial,
$\sup_{[-1/2,1/2]^4}|P_k|^2\le C k^4\int_{C_0}|P_k|^2$.
Indeed multiply $P_k(\cos\theta_i)$ by $\prod_i\sin\theta_i$, apply Fourier Cauchy on at most $(2k+3)^4$ frequencies, and change variables in the squared integral. The induced weight $\prod_i\sqrt{1-z_i^2}$ is bounded by one. On the smaller cube the sine product is bounded below. Apply the estimate componentwise. The integral over $|z|\le d$ of the squared mean difference times $m(z)$ is therefore at most
$$
 C(dk)^4\left[\int_{C_0} m(z)|E_{p_z} S_e-E_{q_z} S_e|^2\,dz
                 +a_k^2\int_{C_0}J(z)\,dz\right]
$$
by Pinsker at zero. Average with the true exterior and $y$, then sum the incidences. This proves (3).

For fixed $b$, take $\ell=\log(2+\beta N)$, $k=\lceil C\ell/\log(2+\ell)\rceil$, $d=\ell^{-3/2}$ and $u=C\sqrt\ell$ with a sufficiently large absolute $C$. The factorial gives $\beta N a_k^2=o(1)$, and the same holds for the tail term. Thus for $K_{\rm ord}=\int_0^\beta(D-D_{\rm flag})/A$,
$$
             K\le(1+O_b(\ell^{-2}))K_{\rm ord}+o(1).                 \tag{4}
$$
No random rates, restriction $\log N=o(\beta)$ or observation of a link beyond $\beta$ is needed. The allowed small radius still shrinks with volume. A constant radius does not follow.

## 3. Two targets and controls

On [MC35 §4](matching35.md) keep $m=1/a$ dyadic, $L=n/m$, $n/m^2\to\infty$ and the calibrated $\beta_m$ fixed across periods. If $K_{\rm ord}\le\log m+C_0$ on a fixed positive fraction of the odd steps up to even $j_*/m\sim C_*\log L$, (4) gives $K\le\log m+C_0+o(1)$ on them. Multiply (2), paying no increase at even steps. With $h_2\le C N\log(2+\beta)$ from TG47 and polynomial $\beta_m$ this gives $h_{j_*}\le L^{6-cC_*+o(1)}$, $c>0$ depending on the fraction and $C_0$. A sufficiently large feasible $C_*$ would give $H_{j_*}\to1$. No such ordinary-field bound is proved.

There is also a direct application to every real centered flat-neutral unit vector $v$. Under $q$ take $F=(v(X)+v(X'))/2$, $A(t)=E_q\operatorname{Var}(F\mid O_t)$, $D_e=E_q|\operatorname{Cov}(F,S_e\mid O_t)|^2$. The same (3) holds by applying the two-prior divergence proof with density $1+\epsilon F$ against $q$ and dividing by $\epsilon^2/2$ at zero. Bounded truncations followed by $L^2$ convergence suffice. The endpoint iid identity of [EL45 (1)](external45.md) gives
$$
 e^K=(1+\langle v,Rv\rangle)/(1-\langle v,Rv\rangle).
$$
Under bounded $H_{j_*}$, every additional matched invariant from [LW47](long47.md) and [VS47](visible47.md) therefore requires $K_{\rm ord}\ge(c-o(1))L^{4/3}/\log L$ for **every** centered unit combination in the indicated visible subspace, since $1-R\le1-R^{j_*}$. The visibility bound $\|v\|_1\ge\eta$ is retained. This does not exclude that subspace. Pointwise Pinsker or conditional Cauchy alone costs $O(N\beta)$, too large even for this weaker test.

**Simultaneous price.** For an orthonormal basis of any finite centered neutral subspace $U$ of dimension $a>0$, stack these readings into a column $F$ and put $M(t)=E_q\operatorname{Cov}(F\mid O_t)$. The drift matrix $G=-M'$ sums the expectations of $C_e C_e^\top$ for $C_e=\operatorname{Cov}(F,S_e\mid O_t)$, by polarization. Let $G_{\rm ord}$ retain only unflagged summands inside the expectations. With $R_U$ the compression of $R$, $M(0)=(I+R_U)/2$ and $M(\beta)=(I-R_U)/2>0$ by strict Perron simplicity. Thus
$$
 \frac1a\log\frac{\det(I+R_U)}{\det(I-R_U)}
 =\int_0^\beta\frac{\operatorname{Tr}(M^{-1}G)}a\,dt
 \le (1+O_b(\ell^{-2}))\int_0^\beta
          \frac{\operatorname{Tr}(M^{-1}G_{\rm ord})}a\,dt+o(1).
$$
Indeed (3) holds in quadratic form order for every basis combination, so one may conjugate by $M^{-1/2}$ and divide the trace by $a$ **before** integration. No simultaneous eigenbasis or uniform condition number is presumed. Every subspace inside the centered LW47 window pays at least $(c-o(1))L^{4/3}/\log L$ per dimension. On a larger test space the mean can conceal one expensive direction, so the one-dimensional tests still matter.

**Sign.** On the fair sign pair of GC47, $r=\tanh\beta=e^{-E/m}$, $k_0=r^s\le1/2$, one has $B(0)\le Ck_0^2$ by the squared deviation of the joint density against $q\pi$. At the terminal field the reference sign has mean $a$, with $E_\nu(1-a^2)=1-r$. Given $w$ the two values of $Y$ have probabilities proportional to $(1+k_0a y)^2$, both bounded below. The conditional $X$ densities relative to the reference are $1+k_0 y(X-a)/(1+k_0 ay)$, in $[1/3,3]$. The curvature of $x\log x$ on this interval bounds $I_Q(X;Y\mid w)$ below by a constant times the integrated variance of these densities, hence by $c k_0^2(1-a^2)$. The field density relative to $\nu$ stays bounded below. Thus $e^K\le C/(1-r)$ for $B$, passing the late gapped sign that fails TG47 (7).

**Gaussian modes.** For a standardized stationary normal pair of correlation $r=e^{-E/m}$, take crossing coefficient $\beta=r/(1-r^2)$ and $a_0=r^{2s}$, $z=ra_0$. The same endpoint comparison gives
$$
 2B(0)=\log\frac{(1+a_0)(1+z)}{(1-a_0)(1-z)},\qquad
 2B(\beta)=\log\left(1+\frac{2a_0(1-r)}{(1-a_0)(1+z)}\right).
$$
Indeed the two length-$s$ Gaussian density ratios give conditional variance $(1-a_0)/(1+a_0)$ of $Y$ given $V$ and marginal variance $(1+z)/(1-z)$ by the diagonal length-$j$ ratio. At the terminal read the reference endpoints have conditional variance $1-r$. Integrating each ratio yields a Gaussian ratio of correlation $\sqrt z$ with the standardized read, so $Y$ then has conditional variance $(1-z)/(1+z)$. Taking variance ratios proves the formulas. For $a_0\le1/2$, $B(\beta)/B(0)\asymp1-r$. A massive gas $E=\sqrt{M^2+|p|^2}$, $M>0$, passes the late ratio. A massless gas $E=|p|$ on $p\in(2\pi/L)\mathbb Z^3\setminus\{0\}$ violates bounded heat by $\log H_{j_*}\gtrsim(L/\log L)^3$ from the modes $|p|\le m/j_*$. Use independent finite products first, rescaling fields to common crossing coefficient if needed. Each full independent copy adds its $B$ and its log heat, and the ratio is weighted by the initial information. A single weak overlap can disappear in a short-time average. Reusing one conditional endpoint replaces the seam normalization $H_j$ by $H_{j-1}$. [Exact rational controls](tensor48.py) with [output](TENSOR48.txt) test this, unequal stationary weights, the Gaussian identities and a waited tiny overlap and a numerator whose first nonzero derivative has order seven. These are comparison laws, not Wilson limits.

## 4. Proof locations and limits

Direct targeted reads of OpenAI math at d8a83e95, via the original GitHub repository, no mirror. The [Euclidean copying observation](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L285-L295) preserves a value on the convex hull. Here copying one endpoint actually changes the norm. The [arithmetic degree sectors](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L7426-L7477) keep signed columns grouped by color. The [simultaneous comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9216-L9299) counts at most $(nD+1)^{ks}$ degree blocks after a fixed truncation, then traps the degree per copy between two perturbed slopes. In (3) the replacement is a four-coordinate frequency count with a signed remainder **before** summing the errors. The [adelic normalization](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L8289-L8325) requires total error control for growing rows. The [Dedekind precision blocks](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L7436-L7484) use fresh circuits and sum the digit losses. The [simultaneous determinant lower bound](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L9332-L9349) requires isometries spanning each matrix unit with bounded coefficient cost. For the real determinant above, quadratic form control on every combination permits direct differentiation. No such symmetry of a Wilson eigenspace is assumed.

Compared Caputo, Chen and Parisi, [Lemma 3.2, (3.9)–(3.10)](https://arxiv.org/pdf/2503.19419#page=12). Their likelihood entropy calculation precedes the all-tilt covariance step. The calculation here uses the actual tilted differences and leaves their bound open. Reused [sources47](sources47.md), EL45, [EX46](external46.md), XC46, [EX47](external47.md), [XC47](excritic47.md), TG47 and GC47. Default-branch and open-PR searches for Wilson Gaussian posterior entropy, spectral gap subspace and Glauber conductance returned no direct estimate. Same-family work only. No calibrated heat bound, continuum identification, empirical inference or independent verification.
