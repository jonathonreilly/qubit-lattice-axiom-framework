# CR293. Which cross-row covariances carry information about the vacuum?

30 December 2026 UTC. Working derivation on [CR292 (1)–(4)](critic292.md) and [MC290 §4](critic290.md). Same lineage. No empirical inputs.

## 1. A bound for the actual clipped inputs

Use the stationary isotropic pure Wilson SU(2) pair of MC290 with both spatial halves, integrated time links and the true Perron divisor, every spatial side at least four, $\beta\ge1$, $T=4\beta$. Use the **uniform** clocks of CR292 and any bounded real $u(D)$ fixed in advance, including a clipped conditional mean after any wait. At fixed clocks and display write $E_t$ for conditional expectation. Let $W$ be diagonal with blocks $w_e I_4$ on the complement of the small balls of CR292 (1), zero on the balls. Put
$$
 z=W^{1/2}\operatorname{Cov}_t(D,u),\qquad
 C=W^{1/2}\operatorname{Cov}_t(X,Y)W^{1/2},\qquad
 b(t)=\operatorname*{ess\,sup}\max_e\frac{w_e}{T-s_e}.
$$
In particular $I_{\rm out}=E|z|^2$. The matrix $C$ is positive semidefinite. For deterministic $p=p(t)>0$ use the spectral function $M_p(x)=\min(1,p/x)$ for $x>0$, $M_p(0)=1$. Define
$$
 J_p(t)= E\, z^\top(I-M_p(C))z
       = E\sum_{\lambda>p}(1-p/\lambda)|\Pi_\lambda z|^2 ,
$$
with the sum over distinct eigenvalues and their orthogonal projections. Then for $\eta=\eta(t)>0$ and almost every time,
$$
 I_{\rm out}(t)\le J_p(t)+(1+\eta)p[V(t)-\delta]
       +(1+1/\eta)\,\delta\,\frac{\sqrt{p^2+4p b(t)}-p}{2}.          \tag{1}
$$
Here $V(t)=E\operatorname{Var}_t u$ and $\delta=E\operatorname{Var}(u\mid Z)$ use the original midpoint channel. The estimate concerns only the part of the covariance vector in large **cross-row** modes. It remains valid for the corresponding $E|z|^2$ with any display-dependent real linear replacement for $W^{1/2}$ in $z$ and on both sides of the cross covariance (transpose on the right), charging its squared norm after right multiplication by $\operatorname{diag}(T-s_e)^{-1/2}$ in $b(t)$.

### Proof by regression on the remaining noise

With the clocks fixed let $\mathcal F_T$ include the present display and the terminal displays. Brownian bridges give the same terminal predictions as $Z$ alone. Given $\mathcal F_T$ the endpoints are iid by Gaussian completion. Thus
$$
 \operatorname{Cov}_t(X,Y)=\operatorname{Cov}_t(E[D\mid\mathcal F_T]).
$$
This uses the original stationary pair, including its normalization.

For a present-display-measurable vector $v$ write $U=\operatorname{Var}_t(v\cdot D)$, $K=\operatorname{Cov}_t(v\cdot X,v\cdot Y)$ and $B=\sum_e |v_e|^2/(T-s_e)$. At $t<T$ the remaining increments divided by $T-s_e$ give $D$ plus fresh independent Gaussian noise of these inverse precisions. Their scalar projection on $v$ has variance $U+B$ and covariance $U$ with $v\cdot D$. The projection is terminal-measurable, so Cauchy gives $U^2\le K(U+B)$. Hence
$$
 0\le U-K\le \frac{\sqrt{K^2+4KB}-K}{2}\le\sqrt{KB}.             \tag{2}
$$
The middle bound increases in both arguments. This improves the direct bound $U-K\le B$, whose time singularity need not be integrable.

Take $v=W^{1/2}M_p(C)^{1/2}x$ for any unit $x$. Then $B\le b(t)$ and $K\le p$. With $d_t=E_t\operatorname{Var}(u\mid\mathcal F_T)$, total covariance and Cauchy give
$$
 |x^\top M_p(C)^{1/2}z|
 \le\sqrt{(\operatorname{Var}_t u-d_t)K}+\sqrt{d_t(U-K)}.
$$
Maximize over $x$ before squaring and averaging, then use $E d_t=\delta$. This proves (1). No derivative or weak limit through a clipping threshold is used.

## 2. The weighted positive part

Take $\alpha(t)=6h(t)^2\le1/2$, $k=(1+\eta)p/(1-\alpha)$, $H(t)=\int_0^t k$, and set
$$
 \mathcal J=\int_0^T \frac{e^{H(t)}}{1-\alpha(t)}J_p(t)\,dt,\quad
 L=\int_0^T \frac{e^{H(t)-H(T)}}{1-\alpha(t)}(1+1/\eta)\sqrt{p b(t)}\,dt .
$$
The positive-part integral in CR292 (4) is at most $\mathcal J+e^{H(T)}L\delta$, hence
$$
               \operatorname{Var}u\le e^{H(T)}(1+L)\delta+\mathcal J.       \tag{3}
$$
Use $p=(\log m)/T$, $\eta=(1+T-t)^{-2}$ and $h=1/10$ on the last unit, zero elsewhere. On [UV235 §1](outside235.md) $p\to3\pi^2/44$. Thus $H(T)=\log m+O(1)$. In the initial unit, middle and final unit respectively, the bounds for $b$ are
$$
 \frac2{T-2t},\qquad\frac1{T-t-1},\qquad\frac1{T-t}.
$$
The last one uses $w_e=1-W_e^{\rm clock}$ and $T-s_e=(T-t)w_e$ in the notation of CR292. Both singularities have exponent $1/2$ in $L$. The polynomial $1+1/\eta$ is paid by $e^{H(t)-H(T)}\le e^{-p(T-t)}$, so $L=O(1)$ uniformly in side.

It would suffice, for every $\epsilon>0$, to have $\mathcal J\le\epsilon\|u\|_\infty^2$ for all sufficiently large inverse spacings and all sufficiently large sides at each such mesh. One can test just the clipped MC290 §4 predictions, including the required waits. More generally the schedules may vary with $\epsilon$ or input provided $e^{H(T)}(1+L)\le C_\epsilon m$ uniformly. This gives MC290 (6) for those inputs. In the stationary time, spatial limit, then refinement order there, a total match with constants, uniformly integrable squares and convergence of all translated Grams at fixed physical times including zero yields a simple vacuum by MC290 (7). A common $C$ gives physical edge at least $2/C$. These are conditional implications.

## 3. Controls

* **A large invisible covariance.** At fixed mesh the initial unweighted cross covariance has norm at most $1/4$ by simultaneous vertex flips at unshared endpoints for distinct edges and simultaneous rotation at one end of a single edge. Initial speeds cost at most two. At the terminal display the unweighted cross covariance is zero. There is no uniform control of the intervening displays from these facts. In a product with an independent signal the new covariance modes contribute exactly zero to $J_p$ for an old input with blockwise masks. This remains true at eigenvalue coincidences by functional calculus. An unrestricted maximum can instead grow without limit.
* **Persistent sign.** As a control change the row law to $X=Sx,Y=S'x$ for two fair signs with joint weights proportional to $\exp(\beta |x|^2 SS')$, $x$ consisting of two unit four-vectors. The same terminal completion holds. The sole nonconstant row level is $q=\tanh(2\beta)$. The midpoint test $u=(S+S')/2$ is a conditional row prediction with no clipping needed. Its variance is $(1+q)/2$ and terminal loss is $(1-q)/2$ by conditional independence. On UV235 $m(1-q)\to0$. Thus every schedule in (3) with a fixed finite $C_\epsilon$ has $\liminf\mathcal J\ge1$ on this test. Taking a wait of fixed physical length changes the signal by a factor tending to one. This is a changed prior. The same conclusion with a strictly positive lower applies to a bounded centered prediction with variance bounded below and $m\delta\to0$ as in the compact altered-weight example of [AV291 §4](altern291.md). One extra level can cost only $\log 2$ in log heat and escape [GA30.5](activation30.md).
* **Gaussian modes.** For this control use synchronous observations with $h=0$, $b(t)=1/(T-t)$. No small-ball bound is needed. For a stationary Gaussian pair as in MC290 §6 with mode energies $E_i\ge a>0$, write $v=[2\beta(e^{a/m}-1)]^{-1}$. The largest conditional variance of $D$ is at most $p(t)=v/(1+tv)$, which bounds $C$ by total covariance. Thus $\mathcal J=0$. Choose $\eta=(1+tv)/(1+Tv)$. Then $H(T)\le\log(1+Tv)+1$, $e^{H(t)-H(T)}\le\eta$, and $L\le 2\int_0^T[t(T-t)]^{-1/2}dt=2\pi$. This gives an $O_a(m)$ coefficient even on clipped inputs. The same proof applies by direct Gaussian conditioning. In a mode with $E_i=1/m$ the clipped standardized $D_i$ has fixed positive variance and terminal loss at most $1/(T\operatorname{Var}D_i)=O(m^{-2})$ by applying the same clipping to the noisy coordinate. This is the clipped conditional mean of a standardized linear row test by exchangeability. It excludes the small-defect schedules.

## 4. Averaging before taking the positive part makes a strict difference

One can preserve compensation by low modes on other records. Retain $p,\eta,k,H$ from §2 but allow a separate measurable deterministic cutoff $P(t)>0$. At each record take
$$
 x=\frac{M_P(C)^{1/2}z}{|M_P(C)^{1/2}z|},\qquad v=W^{1/2}M_P(C)^{1/2}x,
 \qquad q_* = v^\top\operatorname{Cov}_t(X,Y)v .
$$
Set $x=0$ if $z=0$. Let $a_*(t)$ bound $U-K$ of (2) for this $v$ on almost every record, for instance $\sqrt{P b(t)}$. In (3) one may replace $L,\mathcal J$ respectively by
$$
 L_*=\int_0^T\frac{e^{H(t)-H(T)}}{1-\alpha(t)}(1+1/\eta)a_*(t)\,dt,
$$
$$
 \mathcal D=\int_0^T\frac{e^{H(t)}}{1-\alpha(t)}
  \left[J_P(t)+(1+\eta)E[(q_*-p)\operatorname{Var}_t u]\right]_+dt .    \tag{4}
$$
Indeed the displayed $x$ attains the maximum in §1. Keep its actual $K=q_*$ before averaging and drop only the nonpositive multiple of $d_t$ in the first term of the squared estimate. This proves the substitution, with the same quantifiers on $e^{H(T)}(1+L_*)$ and the defect. At $P=p$ this can only lower the defect, and the previous choice of $L$ still works. A larger $P$ allows the positive part to be taken after more compensation.

### A gapped compact sign

Keep the two-link temporal crossing, change the row support to $X=b_0+\sigma x$, $Y=b_0+\tau x$ with $\sigma,\tau=\pm1$ equally weighted before crossing. Here $a=|x|^2=\log m/(2\beta)$, which eventually lies in $(1,2)$ on UV235. On each link use two orthogonal four-vectors for $b_0,x$ with squared norms $1-a/2,a/2$ respectively. Thus all row components are unit quaternions. These rows have no Wilson spatial weight or gauge projection. The centered row eigenvalue is $q=\tanh(\beta a)=(m-1)/(m+1)$, with $-m\log q\to2$. For $u=(\sigma+\tau)/2$, a conditional row prediction, $\operatorname{Var}u/\delta=m$. The normalized signal is unchanged after each finite wait.

Keep the uniform clocks and the last-unit $h$ of §2. For every choice of deterministic $p,\eta$ with $e^{H(T)}\le C m$ for any fixed finite $C$, the **unsigned** $\mathcal J$ of §2 has a strictly positive liminf bounded below independently of $C$. To see this, given the clocks put
$$
 S=\sum_e s_e|x_e|^2,\quad y=\sum_e x_e\cdot(y_e-s_e b_{0,e}),\quad
 r=\exp[-(aT-S)/2].
$$
Then $y\mid u$ is normal of mean $S u$ and variance $S$. The four posterior sign weights are proportional to $e^y,e^{-y},r,r$. Writing $d=\cosh y+r$ gives
$$
 \operatorname{Cov}_t(\sigma,\tau)=\frac{1-r^2}{d^2},\quad
 \operatorname{Var}_t u=\frac{1+r\cosh y}{d^2},\quad
 \operatorname{Var}_t u-\operatorname{Cov}_t(\sigma,\tau)=r/d.         \tag{5}
$$
On $0<t<T-8$, almost surely no coordinate is erased and speeds are at least one. Then $S\le a(t+1)$ and $r\le e^{-7/2}$. On $|y|\le1/10$ the covariance is at least $3/4$. This event has conditional probability given the clocks at least $c e^{-at/2}/\sqrt{1+t}$ for an absolute $c>0$. Indeed $u=1$ has probability at least $1/4$, and on that event integrate its normal density over $|y|\le\min(1/10,\sqrt S)$. Thus with the indicated probability $z=W^{1/2}x\operatorname{Var}_t u$ has squared norm bounded below and is an eigenvector of $C$ with eigenvalue at least $3a/4$. Here $x$ denotes the fixed row displacement. Writing $p_0=3a/4$,
$$
 \mathcal J\ge c'\int_0^{T-8}e^{H(t)-p_0t}(p_0-p(t))_+\,dt
 \ge c'\left[1-e^{H(T-8)-p_0(T-8)}\right].
$$
Use $\inf_{t\ge0}e^{t/4}/\sqrt{1+t}>0$ and $H'\ge p$. The bracket tends to one since $\log m=aT/2$. Hence the small-defect version using $\mathcal J$ would reject this gapped prediction even with constants depending on the defect.

In contrast (4) passes for the same input. Choose $P=2a$, $p=I/V$ with $I=-V'$ using all links, and $\eta=(1+T-t)^{-2}$. Now $0<p\le 2a$ almost everywhere by (5) and $I=E\sum w_e|x_e|^2(\operatorname{Var}_t u)^2$. So $H(T)=\log m+O(1)$ by the variance ratio. The whole spectrum of $C$ is at most $P$ and (5) implies
$$
 E q_* \operatorname{Var}_t u\le I_{\rm out}\le I=p V.
$$
Thus $\mathcal D=0$. Also (5) gives $U-K\le 2a r\le 2a\exp[-a(T-t-1)_+/2]$, so this choice of $a_*$ gives $L_*=O(1)$. These estimates apply to all scalar multiples of the sign prediction, including its symmetrically clipped multiples. Choosing $p=I/V$ uses the known exact sign variance ratio here. That ratio is unavailable as an input for Wilson.

## 5. A synchronous quotient retaining the Hessian remainder

There is an alternative with no masks. For synchronous precision $s\in(0,T]$ let $Y_s=sD+B_s$, $g_s=E[u\mid Y_s]$ for a bounded centered real nonconstant $u(D)$, $\pi_s$ the display density, $c=\nabla g_s$, $U_s=\operatorname{Cov}(D\mid Y_s)$, and
$$
 A(s)=E g_s^2,\quad I(s)=E|c|^2,\quad
 \lambda(s)=E[c^\top U_s c]/I(s),\quad
 \mathcal L_s=\Delta+\nabla\log\pi_s\cdot\nabla .
$$
Define the nonnegative quantity $R(s)=E|\mathcal L_s g_s+(I(s)/A(s))g_s|^2/I(s)$. Then
$$
 \frac{d}{ds}\log\frac{s I(s)}{A(s)}=R(s)-\lambda(s),\qquad
 \operatorname{Var}u\le
 \left[1+\frac{T\lambda(T)}{n}
    \exp\left(\int_0^T(\lambda(s)-R(s))\,ds\right)\right]\delta .        \tag{6}
$$
Here $n$ is the least positive total degree of a polynomial in $D$ with nonzero pairing against $u$. It is finite by polynomial approximation on the compact support. For invariant $u$ it is at least two by a simultaneous vertex flip.

Indeed $A'=I$ by CR292 (2) and the same formula gives $I'=E\|\nabla c\|_{\rm HS}^2-2\lambda I$. Integration by parts twice gives
$$
 E|\mathcal L_s g_s|^2
 = E\|\nabla c\|_{\rm HS}^2-E[c^\top(\nabla^2\log\pi_s)c]
 = E\|\nabla c\|_{\rm HS}^2-\lambda I+I/s .
$$
For the first equality use $\nabla\mathcal L_s g_s=\mathcal L_s c+(\nabla^2\log\pi_s)c$, and for the second differentiate the Gaussian likelihood. The bounded posterior moments and Gaussian tails suffice at every $s>0$. Also $E[g_s\mathcal L_s g_s]=-I$. Substitution proves the derivative. Neither $A$ nor $I$ can vanish at positive time since a constant prediction would make the convolution of the centered signed input law vanish, contrary to Fourier uniqueness. Conditional Cauchy gives $I^2\le E\operatorname{Var}(u\mid Y_s)\cdot\lambda I$.

For the lower endpoint use $Y_s/\sqrt s$ and $r=\sqrt s$. Against standard Gaussian measure the formula for $A$ integrates the square of $E[u e^{r y\cdot D-r^2|D|^2/2}]$ divided by $E[e^{r y\cdot D-r^2|D|^2/2}]$. The numerator before squaring first has a nonzero coefficient at degree $n$ in $r$, since the highest power in $y$ there is $E[u(y\cdot D)^n]/n!$. All derivatives to fixed order may be integrated near zero by bounded support, with the reciprocal denominator at most $e^{O(1+|y|)}$. Thus $A(s)\sim c_n s^n$ with $c_n>0$ and $sA'(s)/A(s)\to n$ by Taylor expansion through the differentiated term. The integral in (6) therefore converges at zero, also separately for $R$ since $\lambda$ is bounded at a fixed cutoff. Integrate and use $I(T)\le\lambda(T)\delta$ and $A(T)=\operatorname{Var}u-\delta$.

Consequently it suffices to bound
$$
   \log(T\lambda(T)/n)+\int_0^T(\lambda-R)
       \le \log m+O_\epsilon(1)                                   \tag{7}
$$
on the same clipped predictions with $\operatorname{Var}u>\epsilon\|u\|_\infty^2$ in the orders of §2. For the others MC290 (6) is automatic. A lower bound for $R$ can use any orthogonal projection of $\mathcal L_s g_s$ onto test functions orthogonal to $g_s$ in display $L^2$. The test must control the integral to additive constant accuracy. Dropping $R$ may be expensive. For a single linear Gaussian mode of variance $v$, $R=0$, $\lambda=v/(1+sv)$, $n=1$ and the coefficient in (6) is $1+Tv$, exact by Gaussian regression. At fixed nonzero energy this has order $m$, at energy $1/m$ order $m^2$. The bounded clipped massless test in §3 already excludes the small-defect assertion. These Gaussian calculations use the explicit Gaussian integrals in place of the compact-support justification.

### Both ends of the quotient matter

For the factor outside the exponential in (6)–(7) one can always replace $\lambda(T)$ by
$$
 \lambda_{\rm h}(T)=
 \frac{I(T)}{E[|c|^4/(c^\top U_T c)]},                              \tag{8}
$$
taking zero on the zero set of $c$. Indeed pointwise conditional Cauchy bounds the integrand by $\operatorname{Var}(u\mid Y_T)$, while ordinary Cauchy gives $\lambda_{\rm h}(T)\le\lambda(T)$. This keeps the inverse directional variance inside the average. The denominator is finite and positive.

The gapped sign of §4 distinguishes these choices. Here use synchronous observations with $S=as$. At $s=T$ the scalar $y$ has density $\delta(\cosh y+1)\gamma_{aT}(y)$, where $\gamma_v$ is centered normal density of variance $v$ and $\delta=1/(m+1)$. Write $V_y=1/(\cosh y+1)$. Then $c=x V_y$ and $U_T=xx^\top V_y$. Hence
$$
 I(T)=a\delta\int V_y\gamma_{aT}(y)dy\asymp\delta/\sqrt T,\qquad
 \lambda(T)/a=\frac{\int V_y^2\gamma_{aT}(y)dy}{\int V_y\gamma_{aT}(y)dy}
       \to1/3 .
$$
Use dominated convergence after multiplying by $\sqrt{2\pi aT}$ and the integrals $2$ and $2/3$ from $V_y=\tfrac12\operatorname{sech}^2(y/2)$. Thus the unmodified (6) has coefficient $1+\lambda(T)A(T)/I(T)\asymp m\sqrt T$ even with the full remainder. By contrast the denominator of (8) equals $\delta$, so the modified (6) is exact.

Even with (8), dropping $R$ fails on the same sign. At each fixed $s/T\in(0,1)$ one has $r\to0$ in (5) and the display density is proportional to $(\cosh y+r)\gamma_{as}(y)$. Consequently $\lambda(s)/a$ tends to the ratio of the integrals of $\operatorname{sech}^5$ and $\operatorname{sech}^3$, namely $3/4$ by integration by parts. Indeed in the ratio of third and second moments of $\operatorname{Var}_s u$ one cancels the Gaussian normalizer and dominates the two integrands by constants times $\operatorname{sech}^2 y$ and $\operatorname{sech} y$ using (5). As $0\le\lambda(s)\le a$,
$$
 \int_0^T\lambda(s)ds=(3/2+o(1))\log m,\qquad
 \int_0^T R(s)ds=(1/2+o(1))\log m .
$$
The second formula follows from the identity in (6). Thus compensation from the Hessian has leading order even for one physical mode.

## 6. A single cubic test recovers the missing logarithm on the gapped sign

In (7) replace $R$ by the lower bound
$$
 R_3=\frac{(E[(3g_s^2-\gamma)|c|^2])^2}{I\,E h^2},\qquad
 h=g_s^3-E g_s^3-\gamma g_s,\quad\gamma=E g_s^4/A,
$$
using zero at a vanishing denominator. This is the projection of the remainder on $h$ by integration by parts. It uses the first derivative only. For the synchronous gapped sign of §4,
$$
                         \int_0^T(R-R_3)\,ds=O(1).                  \tag{9}
$$
Thus the test with (8) and just this cubic passes that sign, including the additive constant requirement in (7).

Indeed $g_s=\sinh(y)/d$ in (5), $v=\partial_y g_s=\operatorname{Var}_s u$. Direct differentiation in the full display gives
$$
 \mathcal L_s g_s = a(\partial_y v + g_s v)-yv/s
                 = a(g_s^3-g_s)+2a g_s r/d-yv/s .
$$
The fixed row offset cancels in the drift. Removing the projection on constants, $g_s$ and $h$ therefore leaves
$$
 0\le R-R_3\le\frac{8a^2r^2 E d^{-2}+2s^{-2} E[y^2v^2]}{a E v^2}.
$$
For $s\ge1$, divide the integrals against $d\,\gamma_{as}$ before normalizing. The denominator without $a$ is at least $c/\sqrt{as}$ by $|y|\le1$. The two numerator expectations without their coefficients and normalization are at most $C/\sqrt{as}$ since $d^{-1}\le\operatorname{sech} y$ and $d v^2\le4\operatorname{sech} y$. Integrate $O(e^{-a(T-s)}+s^{-2})$. On $0<s<1$ the identity (6) already bounds the integral of $R$ uniformly since $n=1$, $\lambda,I\le a\le2$ and $A(1)$ is bounded below by regression on $y$, whose variance at $s=1$ is $a+a^2\operatorname{Var}u$ and covariance with $u$ is $a\operatorname{Var}u$. This proves (9) on the control only.

## Sources and decision

Kundan Baliga, *Learning a Distribution Can Be Exponentially Easier Than Learning Its Score*, [class (1), Proposition 9 and Appendix C.1–C.2](https://zga-arxiv.unionpdf.com/pdf/2612.27425#page=15), read in a mirror of arXiv:2612.27425. The direct arXiv file was inaccessible in the search service. For distinct positive $C^2$ densities on all of Euclidean space, each with log-Hessian norm at most $K\ge1$ and posterior covariance at most $KI$ at **every** observation and positive Gaussian noise variance, the claimed forward heat comparison for $(1+t)J/D$ costs a factor $\exp(7K(2K+1)^2)$. Here $J,D$ are relative Fisher information and entropy. The proof differentiates both, takes a transport step along the negative log-ratio gradient and uses nonnegative entropy after that step to cancel the squared Hessian term. This does not apply to the compact Wilson midpoint law. Equations (6)–(8) instead use an integrated square for the centered prediction, leave the covariance paired with its gradient and retain the remainder.

Alex Dytso, H. Vincent Poor and Shlomo Shamai (Shitz), [Theorem 1 (16)–(19) and Appendix A (223)–(235)](https://arxiv.org/pdf/2104.01883#page=5), consider $U-X-Y$ in Markov order, $Y=X+N$ with independent full-rank Gaussian noise, and finite conditional first moments of $|U|$ and $|U||X|$ at every display. They differentiate the Gaussian density ratio to obtain the Jacobian as the inverse noise covariance times the conditional cross covariance. With a bounded input and signal this differentiation follows directly by Gaussian domination on compact display sets. These two source comparisons are distinct from the terminal iid regression used for (1)–(4). No quoted result supplies a Wilson estimate.

Main code and open PR searches for Wilson posterior clipping, Wilson midpoint variance, Gaussian observation Fisher information localization, Wilson noisy resampling, conditional mean spectral attenuation and Wilson interpolated posterior modes returned no matches. Wilson cross row covariance also returned no main match. Its two PR results (#10126 and #10131) concern framework consolidations and supply no input. [Finite diagnostics](critic293.py) use exact conditional sums and Gaussian quadrature on controls. No Wilson sampling or independent verification.

**Decision.** Test (4) on the actual stationary clipped predictions, allowing a second, larger cutoff $P$ in the periods where compensation matters. For a synchronous comparison use (7) with (8), starting with the cubic projection in §6. Do not require a small unsigned $\mathcal J$ as a necessary property of a gapped input. A Wilson bound uniform in the indicated sides, the total nontrivial match, simple vacuum and positive physical edge remain open.
