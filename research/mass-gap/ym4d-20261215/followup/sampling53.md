# SP53. Sampling the full Wilson prediction integral

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, read53a. Same-family exploratory follow-up to [tensor53, TN53 §§1–5 at 940e694b](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/940e694b0d9c7e0465fef5390db5fa695cbeb90e/research/mass-gap/ym4d-20261215/followup/tensor53.md), after the [round search](../../../../.claude/science/physics-loops/ym4d-gap-20261215/prior/round53.md). TN53 gives the two projections, the spectral polynomial, the signed estimator and the one-link angular estimate. We collect equal powers before sampling, then integrate even the infinite precision range with bounded **expected** numbers of endpoint draws. This estimates the quantity in the proposed test conditional on exact samplers. The required upper on it is open.

## 1. An exact polynomial and its sampling price

Take [TN53 §1](tensor53.md) unchanged. Ordinary four-dimensional isotropic pure Wilson SU(2), half trace, probability Haar, even spatial side $n\ge4$, $N=3n^3$, $\beta\ge1$, $j\ge3$, full vertex projection, stationary time first. Use the raw transfer with its own Perron normalization and the [CR52 §1](critic52.md) tilt at $\tau=0$ divided by $B_j$. Use $W=\sqrt\beta(X_0+\widehat X)$ with its private completion. Take $Z$ from TN53, including the [HC53](hostile53.md) option, always with $Y-W-Z$ and the true tilted $(W,Y)$ marginal. In particular the old exterior target is discarded and replaced independently given $W$.

Draw $D_u=uY+B_u=d$ at precision $u>0$ with independent standard Brownian noise. At that same $u,d$ use
$$
 f=E[Y\mid W,d]-E[Y\mid d],\qquad K:\ W\longrightarrow Z\longrightarrow W'
$$
with fresh conditional draws, including the likelihood of $d$ in the second draw. The stationary law of this kernel is $W\mid d$. For a real polynomial $F$ and interval $H$ the target is
$$
 \mathcal T_H(F)=\tfrac12\int_H E_{D_u}\langle f,F(K)f\rangle_{W\mid d}\,du .
$$
By TN53 (1)–(3) this gives its $C_m$ when $H=(0,\infty)$ and $F=F_m$, and its $D_k^*$ for $F(x)=x^k$. It is finite since the integral for $F=1$ is mutual information.

Write $F=\sum_r a_r x^r$ and $L_F=\sum_r |a_r|>0$. For $m\ge1$,
$$
 F_m(x)=\frac{U_{m-1}(\sqrt x)^2}{m^2},\qquad
 L_{F_m}=|F_m(-1)|=
 \frac{((1+\sqrt2)^m-(1-\sqrt2)^m)^2}{8m^2}.                    \tag{1}
$$
Indeed the Chebyshev polynomials of the second kind satisfy $U_0=1$, $U_1(t)=2t$, $U_{q+1}=2tU_q-U_{q-1}$. The sine addition formula gives $U_{m-1}(\cos\theta)=\sin(m\theta)/\sin\theta$. The square is even and the roots before squaring are the cosines at $\ell\pi/m$, $1\le\ell<m$. Thus the degree $m-1$ polynomial in $x$ has nonnegative roots and alternating coefficients. Evaluating the recurrence at $t=i$ gives (1).

Assume the exact samplers of TN53 §5, including the observation and initial conditional state. Independently select $r$ with probability $|a_r|/L_F$. Sample $u$ with positive density $p$ on $H$, obtain $d$ and a stationary chain of $r$ full redraws. At both ends estimate $f$ with
$$
 X=Y_{W,d}-Y_d
$$
using independent draws from the indicated conditionals, fresh even if the states agree. Allow $M(u)$ independent repetitions per end, averaged as $\bar X$. The trial is
$$
 S=\frac{L_F\operatorname{sign}(a_r)}{2p(u)}
                 \bar X_0\cdot\bar X_r',                            \tag{2}
$$
where the prime requires separate randomness even at $r=0$. Conditioning on the states gives the two means. Averaging the chain, degree and precision gives $E S=\mathcal T_H(F)$ whenever integrable, as proved below. Reusing an endpoint draw at zero steps adds its conditional variance to the inner product.

Thus the squared weight for the degree choice is $L_{F_m}^2\sim(17+12\sqrt2)^m/(64m^4)$ in place of the reflection bound $81^{m-1}$ in TN53 §5. Depth is at most $m-1$. Among single-power choices with coefficients realized by weights $a_r/q_r$ this squared-weight minimum follows from $\sum a_r^2/q_r\ge L_F^2$ by Cauchy. This is no lower bound for the trial variance. For $x^k$ use $k$ redraws with weight one.

## 2. A fixed number of endpoint draws on a finite interval

At fixed $u$ either target draw paired with $d$ has the true joint marginal, by stationarity. Hence
$$
 E\|X\|^4\le C N^2/(1+u)^2 .
$$
Use $\|Y\|^2=N$ and also subtract $d/u$ from both draws, since $E\|Y-d/u\|^4=4N(4N+2)/u^2$ by the normal fourth moment. These expectations average over $d$. If $E\|\bar X\|^4\le C N^2 g(u)^2$, Cauchy at the two endpoints gives
$$
 E S^2\le C N^2 L_F^2 \int_H g(u)^2/p(u)\,du .                     \tag{3}
$$
The two states can be arbitrarily correlated. On $H=[b,T]$, $0\le b<T<\infty$, use $M=1$ and $p(u)$ proportional to $g(u)=1/(1+u)$. This gives $C N^2 L_F^2\log^2((1+T)/(1+b))$ in (3). TN53 (4) supplies its original truncation bound for that application.

## 3. Full range with the same conditional samplers

Put $R=24\beta$. At every $u\ge R$ we have
$$
 E\|f\|^4\le C N^2\beta^2/u^4 .                                    \tag{4}
$$
Here the **original** Wilson expansion is used for the marginal only. In TN53 §3 the conditional field $h$ at a target link $y=Y_e$ has norm at most $6\beta$ before observation. Both projected arcs have positive length, the Perron factors cancel, and the private draw introduces no further field given the actual pair. With $t=h\cdot y$, $q=|\nabla t|^2=|h|^2-t^2$ on the unit three-sphere, integrate the divergences of $e^t\nabla t$ and $e^t q\nabla t$ against Haar. Since $\Delta t=-3t$,
$$
 E q=3E t,\qquad E q^2=5E(tq)\le15|h|^2
$$
conditionally on the other variables before observation. The second identity uses $\nabla q=-2t\nabla t$.

Let $v=d_e/|d_e|$ away from the null event of zero denominator. Given the rest and $d$, the spherical mean $m_e$ has field $h+d_e$. On $|B_{u,e}|\le u/4$, this field has projection at least $u/2$ on $v$. Its mean differs from its direction by $O(1/u)$ by the polar integral in TN53 §3. The transverse field is bounded by $\sqrt q+C\beta |B_{u,e}|/u$ using $|v-y|\le C|B_{u,e}|/u$. Thus
$$
 |m_e-v|\le C(1+\sqrt q+\beta |B_{u,e}|/u)/u .
$$
Take fourth moments using the identities above and $E|B_{u,e}|^4=24u^2$. The exceptional event contributes $O(e^{-cu})$ by the Gaussian tail and bounded means. This gives $E|m_e-v|^4\le C\beta^2/u^4$. Project $m_e-v$ onto $(W,d)$ and onto $d$, and subtract. Jensen bounds the fourth moment of the difference $f_e$ by the same order. Use $\|f\|^4\le N\sum_e|f_e|^4$ to get (4).

Choose $M=\lceil u/R\rceil$ for $u>0$. Given $W,d$ the centered repetitions $\xi=X-f$ are independent and mean zero. In the fourth power of the norm of their sum only four equal indices or two pairs survive. Cauchy bounds each surviving expectation by the conditional fourth moment, so
$$
 E\|\bar X-f\|^4\le C M^{-2}E\|\xi\|^4
                 \le C M^{-2}N^2/(1+u)^2 .
$$
Combine (4) and §2. For $H=(0,\infty)$ take
$$
 (g(u),\rho(u))=
 \begin{cases}
 ((1+u)^{-1},(1+u)^{-1}), &0<u\le R,\\
 (R/u^2,R^{3/2}/u^{5/2}), &u>R ,
 \end{cases}
 \qquad p=\rho/\big(\log(1+R)+2/3\big).
$$
Then $\int g^2/\rho=\log(1+R)+2$ and $\int M\rho\le\log(1+R)+2/3+2$. This proves
$$
 \boxed{\ E M=O(1),\qquad E S^2\le C N^2 L_F^2(1+\log\beta)^2.\ }     \tag{5}
$$
Individual trials have unbounded possible batch size. No additional sampling of the original expanded path given the endpoint and $d$ is required. **With stronger access**, one may instead sample the original expanded path conditional on $W,d$ and independently conditional on $d$, and evaluate all the conditional spherical means. At $u>R$ use their difference for $X$. The preceding fourth-moment proof then applies directly to $X$. One repetition and $p$ proportional to $g$ on the whole range give (5) since $\int g=\log(1+R)+1$.

## 4. A smaller bound when little information is present

Put $I=I(W;Y)$, $H_\beta=1+\log\beta$. With the **ordinary** conditional samplers use $p=g/\int g$ from §3 on the full range, now with $M=\lceil(u/R)^{3/4}\rceil$. The expected number per endpoint is bounded since $\int_R^\infty (u/R)^{3/4}g(u)\,du=4$. Then
$$
 \boxed{\qquad E S^2\le C L_F^2\, N H_\beta(I+H_\beta).\qquad}       \tag{6}
$$
Neither $I$ nor any rare-event probability enters the sampling rule. This also recovers (5) in order since $I=\tfrac12\int E\|f\|^2\,du\le C N H_\beta$ by §§2–3. Two estimates give the improvement.

**Mean.** Write $a=\|f\|^2$. At fixed $u$,
$$
 E[(a-CN g(u))_+^2]\le C N g(u)^2,\qquad
 E a^2\le C N g(u) E a + C N g(u)^2 .                              \tag{7}
$$
For the second inequality use $a^2\le 2ba+4(a-b)_+^2$ for $b\ge0$. For the first, if $a\le2(E[A\mid W,d]+E[A\mid d])$ for a nonnegative $A$, it suffices to prove the first bound for $A$, by convexity with an enlarged threshold. For $u\le1$ use boundedness. For $1<u\le R$ take $A=\|Y-d/u\|^2$, of mean $4N/u$ and variance $8N/u^2$.

At $u>R$ use $A=\sum_e |m_e-v_e|^2$ from §3. Indeed each conditional expectation projects the vector of spherical means onto the corresponding target prediction, and $v$ cancels. Partition links into the six colors of [PO52 §1](posterior52.md). For one color condition on the seams, the private construction, all other integer links including the other colors of $Y$, **before** adding observation noise. Within that color the $Y_e$ are conditionally independent since no spatial face contains two, and their fields are fixed. The noises are independent as well. Each summand $|m_e-v_e|^2$ in this color depends only on its field and its own noisy coordinate. The fourth-moment proof in §3 is uniform given those fixed fields. Hence the conditional mean of the color sum is at most $CN g(u)$, and its conditional variance at most $CN g(u)^2$. This proves the positive-part bound for that color. Sum the six excesses and use Cauchy. Independence across colors is unnecessary. This proves (7) for the true marginal, with no such product assumption on the posterior redraw chain.

**Covariances.** For $B$ either $W$ or constant, let $C_B$ denote the conditional covariance of $Y$ given $B,d$, and $h_B(u)=E\operatorname{Tr} C_B$. Then
$$
 h_B(u)\le C N/(1+u),\qquad -h'_B(u)=E\|C_B\|_{\rm HS}^2 .
$$
Compare with predictions $0,d/u$. For the identity use the conditional likelihood $l$ against the forward Gaussian from TN53 §1. It and its spatial derivatives solve the backward heat equation. The product rule gives
$(\partial_u+\Delta/2)(|\nabla l|^2/l)=l\|\nabla^2\log l\|_{\rm HS}^2$.
Integrating against the forward normal gives the derivative of the squared prediction norm in expectation. The Hessian is $C_B$ and the unconditional second moment of $Y$ is constant. Bounded inputs justify differentiation on compact positive intervals. This is the same heat calculation as [OS53 (2)](outside53.md) with the input and target interchanged.

Consequently
$$
 \int_0^\infty\frac{E\|C_B\|_{\rm HS}^2}{M^2 g}\,du\le C N H_\beta .
$$
Indeed the weight is $1+u$ up to $R$, and at most $\sqrt{Ru}$ thereafter. Integrating $-h'_B$ by parts on the two intervals gives $O(N H_\beta)$ and $O(N)$ respectively.

Finally the conditional second moment matrix of each averaged endpoint is
$T=f f^\top+(C_W+C_{\rm const})/M$.
Given the chain the expected squared dot product is $\operatorname{Tr}(T_0 T_r)$ by fresh endpoint randomness. By Cauchy and stationarity its average is bounded by $E\|T\|_{\rm HS}^2$. Substitute this in (2), integrate against $1/p$, and use (7), the covariance estimate and $\int E a\,du=2I$. This gives (6). A bound on $I$ is needed to turn its improvement over (5) into an advance trial count.

### How variable the work must be

The following upper and lower bounds are due to trialcrit53. For (6) use the same $p$ and take $M=1$ up to $R$, then
$$
 M=\left\lceil\sqrt{u/R}\,(1+\log(u/R))\right\rceil .
$$
Now $E M^q$ is bounded for every fixed $0<q<2$, by integrating $t^{q/2-2}(1+\log t)^q$ from one to infinity. In §4 the high-precision weight $1/(M^2g)$ is bounded by $w=u/(1+\log(u/R))^2$. Integration by parts still costs $O(N)$ because $w'\le(1+\log(u/R))^{-2}$ and $\int_R^\infty du/[u(1+\log(u/R))^2]=1$. Thus (6) stays valid.

For the ordinary independent endpoint draws in (2), **every** deterministic batch schedule $M(u)\ge1$ and precision density $p>0$ on the full range with $E S^2<\infty$ has $E M^2=\infty$. The result holds even at fixed cutoff for any nonzero coefficient list. Indeed both endpoint second moment matrices dominate $C_{\rm const}/M$ in positive semidefinite order at the same $d$. Their trace pairing in expectation is at least $h_{\rm const}^2/(4N M^2)$ by trace Cauchy. For $u\ge R$, further condition on the original rest as in §3. Each link posterior has covariance trace $1-|m_e|^2\ge c/(1+|h+d_e|)$. For a field of length $k\ge1$ the mean deficit has this lower bound by retaining angles $[1/\sqrt k,2/\sqrt k]$ in the numerator of the polar integral and using the Gaussian upper on the denominator. For smaller $k$ use compactness. On $|B_{u,e}|\le u/4$ the field is at most $3u/2$, with probability bounded below uniformly. Total variance therefore gives $h_{\rm const}\ge cN/u$ after averaging. Hence
$$
 E S^2\ge cN L_F^2\int_R^\infty \frac{du}{u^2 p(u) M(u)^2}.
$$
Multiplying the integral by $E M^2$ and applying Cauchy on truncated intervals gives a lower bound of $(\int_R^Tdu/u)^2$. This excludes a finite second moment of the batch size in this estimator class. It leaves the stronger spherical-mean sampler and different estimators open.

## 5. Scope

For absolute error $\epsilon>0$ and failure probability $0<\delta<1$, given a second moment upper $V$ above, averaging $\lceil V/(\delta\epsilon^2)\rceil$ independent full trials suffices by Chebyshev. Constants in the estimates are absolute. With spatial side $na$ and period $ja$, estimating the scaled quantity multiplies the second moment by $(j/n)^6$, so the volume factor $N^2$ in (5) becomes $9j^6$. No running time for producing exact samples or controlling approximation bias follows.

Absolute accuracy has a limitation. In the abstract control of TN53 §4 let the target equal a bit of probability $p_0\in(0,1)$ determined by both $W$ and $Z$. Every redraw preserves it. Its contribution is its full binary entropy for either polynomial because $F(1)=1$, even as that entropy tends to zero with $p_0$. Likewise for a squared return $(1-p_0)e^{-2w}+p_0 e^{-2Ew}$ with $0\le E<1$, the ratio at $w+b,w$ tends to $e^{-2Eb}$ for every fixed physical $b>0$ as $w\to\infty$, including one for a static term. Small absolute error cannot give a strict uniform ratio. This control is outside Wilson theory and does not identify a surviving matched mode.

No Wilson samples, independent check or formal verification. The next obligation is still [TN53 (6)](tensor53.md) on the matched trajectory, including directions common to the exteriors. Neither the heat inputs nor the separate vacuum test are supplied.

[Finite algebraic controls](sampling53.py) compare the coefficients to the cosine recursion and test a shared endpoint error. The calculation builds on tensor53's use of Mario Szegedy's two reflections and the Gaussian information formula of Dongning Guo, Shlomo Shamai and Sergio Verdú, with the [primary references in TN53 §6](tensor53.md). All changes of sampling measure and moment estimates above are derived here.
