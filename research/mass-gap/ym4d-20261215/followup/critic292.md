# CR292. Bounding the covariance carried by small observations

30 December 2026 UTC. Working proof on [AV291 §3](altern291.md) and [MC290 §4](critic290.md). [Finite checks](critic292.py). Same lineage. No independent review or empirical input.

## 1. An estimate summed over all links

Take the actual stationary isotropic Wilson SU(2) pair in [AV291 §1](altern291.md), with both spatial halves, integrated temporal links, true Perron vector and divisor. Keep its common frame, $D=(X+Y)/2$, $T=4\beta$, $\beta\ge1$, any periodic spatial cube of side at least four. For each link $e$ take an independent uniform $W_e$ in $[0,1]$ and independent four-dimensional standard Brownian motion $B_e$, all independent of the pair. At $0\le t\le T$ use
$$
 a=\min(t,1,T-t),\qquad s_e=t+aW_e,\qquad w_e=1+a'W_e,\qquad
 b_e=a(1-W_e),\qquad y_e=s_eD_e+B_e(s_e).
$$
Read the clocks as well as the observations. Speeds are nonnegative, and the residual crossing on each link is $\beta-s_e/4\ge0$. The posterior likelihood relative to the pair is proportional to $\exp\sum_e(y_e\cdot D_e-s_e|D_e|^2/2)$. Earlier displays add no information by the Brownian bridge. At $T$ the display divided by $T$ is exactly the channel of MC290, so no time randomization remains at the endpoint.

For any bounded real $u(D)$ fixed before drawing the clocks, let
$$
 V(t)=E\operatorname{Var}(u\mid W,y),\qquad c_e=\operatorname{Cov}(u,D_e\mid W,y),
 \qquad I(t)=\sum_e E w_e |c_e|^2=-V'(t).
$$
For almost every $t$ and every deterministic $h\ge0$,
$$
 \boxed{\qquad
 \sum_e E w_e\,1_{\{|y_e-z_e|\le h\sqrt{b_e}\}} |c_e|^2
      \le 6 h^2 I(t).
 \qquad}                                                        \tag{1}
$$
Each center $z_e$ may use all the clocks and all observations except $y_e$. With centers zero this pays for the union of all erased boundaries for which every counted link meets the indicated threshold, counting a link just once. The family of boundaries may be chosen after seeing the observations. In contrast to a maximum of posterior covariance norms in [AV291 (8)](altern291.md), (1) pairs the posterior with the same input on every record. It has no spatial volume cost. It controls neither multiplicities of overlapping cuts nor links outside the displayed balls. The proof only needs $|D_e|\le1$.

A second choice permits a fixed observation radius throughout $1\le t\le T$. Use independent unit exponential $W_e$, $a=\min(t,1)$, $b_e=a$ and the same formulas for $s_e,w_e,y_e$. Then (1) holds with $5$ in place of $6$. This version can give negative residual crossings. Its final display is more informative than the exact one, so $V(T)\le\delta=E\operatorname{Var}(u\mid D+N/\sqrt T)$ by the bridge, with $N$ standard normal. It gives no fixed-radius estimate on the original synchronous posteriors.

## 2. Proof

Fix a link and condition on the other clocks and their displays. They do not use its independent clock. Write $s=s_e>0$, $y=y_e$, $d=D_e$. Let $\pi_s$ be the density of $y$, and let $g,m,C$ be the posterior mean of $u$, mean of $d$, and covariance of $d$ given $y$ in this conditional experiment. Put $c=\nabla g$, $L(s)=E|c|^2$. A posterior mean is the ratio of two solutions of the backward heat equation, with denominator $F=E\exp(y\cdot d-s|d|^2/2)$ under the conditional prior. Thus
$$
 c=\operatorname{Cov}(u,d\mid y),\quad
 \nabla m=C,\quad {\cal A}g=0,\quad {\cal A}c=-Cc,\qquad
 {\cal A}=\partial_s+\tfrac12\Delta_y+m\cdot\nabla_y .
$$
Differentiation of expectation applies $\cal A$ inside it since $\pi_s$ is $F$ times the centered Gaussian density of variance $s$. Hence
$$
 \frac{d}{ds} E g^2=L(s),\qquad
 L'(s)=E\|\nabla c\|_{\rm HS}^2-2E c^\top Cc .                    \tag{2}
$$
The first identity gives $-V'=I$ by the chain rule. Bounded support and bounded $u$ control the posterior derivatives by finite moments, and Gaussian tails justify the integrations at positive $s$. At zero use continuity after scaling the noise. Clock speeds have finite mean, so $V$ is absolutely continuous at each finite cutoff.

Apply the four-dimensional Hardy inequality to each component of $c\sqrt{\pi_s}$, with arbitrary center $z$. It follows by expanding the squared norm of $\nabla f+(y-z)f/|y-z|^2$ and integrating the cross term, with inner boundary vanishing like radius squared. Since $\Delta\log\pi_s=\operatorname{tr}C-4/s$,
$$
 E\frac{|c|^2}{|y-z|^2}\le
 \int\|\nabla(c\sqrt{\pi_s})\|_{\rm HS}^2
 = E\left[\|\nabla c\|_{\rm HS}^2-
 \left(\tfrac12\Delta\log\pi_s+\tfrac14|\nabla\log\pi_s|^2\right)|c|^2\right]
 \le L'(s)+(2+2/s)L(s).                                          \tag{3}
$$
Here $C\preceq I$ by the signal bound. Multiply (3) by $h^2 w b$ to majorize the required ball term. For the uniform clock integrate $s$ from $t$ to $t+a$ against $ds/a$. In the $L'$ term the upper boundary vanishes and the lower is nonpositive. With $W=(s-t)/a$,
$$
 \partial_s(wb)=a'(1-W)-w\ge-2w,\qquad b\le\min(1,s).
$$
This costs $2+4=6$. For the exponential clock use density $p=e^{-W}/a$ on $s\ge t$. Now $\partial_s(wbp)\ge-wp$ since $a'\ge0$, and the upper boundary vanishes by exponential decay. This costs $1+4=5$. Removing the conditioning and summing proves (1).

## 3. The remaining inequality for the ordinary tilts

Use either clock, let $C_*=6$ or $5$ respectively, and fix $h(t)$ with $\alpha(t)=C_* h(t)^2\le1/2$. Denote by $I_{\rm out}$ the sum for the complement of the balls in (1). For deterministic nonnegative integrable $k(t)$ set $H(t)=\int_0^t k(v)\,dv$. Then
$$
 \operatorname{Var}u\le e^{H(T)}\delta+
 \int_0^T e^{H(t)}
 \left[\frac{I_{\rm out}(t)}{1-\alpha(t)}-k(t)V(t)\right]_+dt.      \tag{4}
$$
Indeed $I\le I_{\rm out}/(1-\alpha)$, so integrate $-(e^H V)'$. One concrete choice on [UV235 §1](outside235.md) is $h=1/10$ on $[T-1,T]$ and zero elsewhere, with $k(t)=(\log m)/[T(1-\alpha(t))]$. This gives $H(T)=\log m+O(1)$ since $T\asymp\log m$. A nonzero threshold over the entire interval is also possible with $h(t)=1/[10(1+T-t)]$.

For every $\epsilon>0$, seek $e^{H(T)}\le C_\epsilon m$ and the integral in (4) at most $\epsilon\|u\|_\infty^2$ for every bounded real invariant input at sufficiently large $m$ and every sufficiently large side at that mesh. This gives [MC290 (6)](critic290.md) with $\kappa_\epsilon=1/C_\epsilon$. In MC290's stationary time, spatial limit then refinement order, its total match with uniformly integrable squares, constants and convergence of all required translated Grams including zero gives a simple physical vacuum. A common $C$ gives physical edge at least $2/C$. The integral bound and that nontrivial total match remain open. It is also sufficient to test (4) only on the clipped conditional means in MC290 §4, uniformly in the needed waits, with the same constants. The clocks cannot be chosen using the input's observed realization.

## 4. A common clock and controls

With one clock for every link, the second formula in (2) holds for the full $c,C$ and Hessian. To bound the sum of the diagonal Hessian blocks by $L'+O(L)$ one would then need
$$
 2E c^\top Cc-\sum_{e\ne f}E\|\nabla_f c_e\|_{\rm HS}^2
     \le O(1) L,\qquad L=E|c|^2 .                                 \tag{5}
$$
This fails even at fixed positive times for compact signals with a shared sign. Take $n$ copies $D_e=(S,0,0,0)$ of one fair sign, $u=S$. At common time $s$ write $z=\sum_e y_{e,1}$ and $v=\operatorname{sech}^2 z$. The posterior mean is $\tanh z$. Thus $L=nE v^2$, the quadratic term before its factor two is $n^2 E v^3$, and the sum over distinct links is $4n(n-1) E[(1-v)v^2]$. The density of $z$ is proportional to $e^{-z^2/(2ns)}\cosh z$. Uniformly on $s\ge1$, $E v^3/E v^2\to3/4$ by dominated convergence and the ratio of integrals of $\operatorname{sech}^5$ and $\operatorname{sech}^3$, obtained by integration by parts. The ratio of the left of (5) to $L$ is therefore $(1/2+o(1))n$ even after any common positive weighting of these times. This refutes that absorption step. A Wilson-specific argument on a restricted family remains possible. Section 5 tests the unrestricted synchronous statement. Applying the global operator norm instead confronts AV291 §5 in the actual model.

For a gapped and a collapsing control take $b$ copies of $D_e=(r S,0,0,0)$ with $0<r\le1$. The observation followed by posterior resampling has centered eigenvalue $1-\delta$, where for $u=S$ and $x=b r^2 T$,
$$
 \delta=\frac{e^{-x/2}}{\sqrt{2\pi x}}\int_{\mathbb R}e^{-z^2/(2x)}
                       \operatorname{sech} z\,dz .
$$
On the UV235 running take $b=2$, $x=2\log m-\log\log m$, so $r\le1$ eventually. Then $m\delta\to\sqrt{\pi}/2$ by dominated convergence. With the uniform clocks and the last-unit choice of $h$, $k=I/[(1-\alpha)V]$ for the sign works simultaneously for every function of this two-point signal. Indeed $I/V\le 2br^2$, the integral defect is zero and $H(T)=\log(1/\delta)+O(1)$. With $b=3,r=1$ one has $m\delta\to0$, so no budgets in §3 with arbitrarily small defects can work. The centered eigenvalue survives normalization at any finite wait in both examples. They test the posterior chain, without identifying it with the Wilson transfer. A single added slow mode can also be invisible to [GA30.5](activation30.md) since its log heat costs at most $\log 2$. None of (1)–(5) supplies the Wilson log heat upper.

## 5. A synchronous fixed-radius estimate fails on the actual Wilson law

On any one of the finite stationary Wilson pairs above, use exactly the original [AV291 (6)](altern291.md) synchronous observations $Y_s=sD+B_s$. Write $g_s=E[u\mid Y_s]$ as a function of the observation. For every $0<r<S\le T$ and $h>0$,
$$
 \sup_u
 \frac{\int_r^S E[1_{\{|Y_s|<h\}}|\nabla g_s(Y_s)|^2]\,ds}
      {\int_r^S E|\nabla g_s(Y_s)|^2\,ds}=1 .                         \tag{6}
$$
The supremum is over centered gauge-invariant $u(D)$, $|u|\le1$, with nonzero denominator. This is the norm of the **whole** observation in the indicator, thus covering every cut at once. The same equality holds with any common time weight bounded above and bounded below by positive constants near $S$ and bounded nonnegative elsewhere. This rules out a uniform relative saving at a fixed radius from synchronously averaging over a finite last interval. It allows arbitrarily small absolute losses and leaves both the tapered radius and the restricted family in §3 open.

First the range of the terminal posterior means for bounded inputs is dense in observation $L^2$. Indeed let $\pi_s(y)=\gamma_s(y) F_s(y)$ be the observation density in the full dimension, with $\gamma_s$ centered Gaussian of covariance $sI$ and $F_s$ as in §2. If $f$ is orthogonal to the range, then
$$
       \int f(y)e^{y\cdot d}\gamma_S(y)\,dy=0
       \quad\text{for almost every } d\text{ in the law of }D.
$$
The pair has strictly positive density relative to the two product Haars, and the image of two unit three-spheres under averaging contains the unit ball. Thus the support includes an open set in the full dimension. The integral defines an entire function of $d$ by Gaussian tails and $F_S\ge\exp(-Sn/2)$, $n$ the number of links, from $ED=0$ by gauge symmetry. It vanishes on an open real set by continuity. Apply the one-variable identity theorem in each coordinate, then Fourier uniqueness at imaginary arguments to get $f=0$. Averaging the bounded inputs over simultaneous vertex gauge transformations gives density on the invariant subspace since the observation map intertwines the actions.

For any terminal $f$ write $g_s^f(y)=E[f(Y_S)\mid Y_s=y]$, so
$$
 g_s^f(y)=\frac{\gamma_{S-s}*(F_S f)(y)}{F_s(y)},\qquad
 \int_r^S E|\nabla g_s^f|^2ds=\|f\|_{\pi_S}^2-\|g_r^f\|_{\pi_r}^2 .    \tag{7}
$$
The first formula follows by conditioning on $D$ and completing the exponent of the Gaussian increment. For $f=g_S$ the bridge gives $g_s^f=g_s$, and (2) yields the second formula. By density the gradients extend continuously in space-time $L^2$ to all terminal inputs. On compact sets with $s<S$ the convolution and its derivatives converge by Gaussian Cauchy–Schwarz, identifying this extension.

Take $f_\epsilon=1_{\{|y|<\epsilon\}}/\sqrt{\pi_S(\{|y|<\epsilon\})}$, $0<\epsilon<h/2$, with $\pi_S$ here also denoting probability. These are invariant. Writing $p=4n$, we have $\|F_S f_\epsilon\|_{L^1(dy)}=O(\epsilon^{p/2})$ since the densities are continuous and positive at zero. Thus $\|g_r^{f_\epsilon}\|_\infty=O(\epsilon^{p/2})$. For $|y|\ge h$, $\tau=S-s>0$ the distance from the numerator support before convolution is at least $h/2$. The Gaussian and its derivative give
$$
 |\nabla g_s^{f_\epsilon}(y)|
 \le C\epsilon^{p/2}(\tau^{-p/2}+\tau^{-(p+1)/2})e^{-h^2/(16\tau)} .
$$
Here $F_s$ is bounded below and $|\nabla\log F_s|\le\sqrt n$. Constants may depend on the fixed cutoff. Hence the integrated squared gradient outside the ball tends to zero, while (7) gives total tending to one. The same smoothing estimate at any fixed earlier time puts the loss in an arbitrarily short terminal interval. Approximate these terminal targets by bounded invariant posterior means with $L^2$ error tending to zero. Formula (7) on differences preserves the two gradient estimates. Finally center the inputs and scale to unit supremum bound. This preserves the ratio, without any lower bound on the signal after scaling. This proves (6).

## 6. A synchronous endpoint estimate for the actual row inputs

For the unrandomized terminal observation and $u(D)=E[f(X)\mid D]$ with bounded real $f$, there is a positive result at that instant. Write $I_{\rm syn}(T)=E|\nabla g_T|^2$. Then for $0\le h\le1$,
$$
          \sum_e E1_{\{|Y_{T,e}|\le h\}}|\nabla_e g_T|^2
               \le 7h^4 I_{\rm syn}(T).                            \tag{8}
$$
In particular this works for the bounded MC290 §4 row predictions before clipping their conditional means. It does not require a lower on their norms.

Indeed write $b(X)$ for the stationary one-row factor of AV291. By Gaussian completion at $T$ the original crossing disappears and the two rows are iid conditionally on $Y_T=y$. Thus
$$
 F(y)=\int b(X)e^{y\cdot X/2}dX,\quad
 g_T=F_f/F,\quad \pi_T\propto\gamma_T F^2,
$$
where $F_f$ inserts $f(X)$. This $F$ is a single-row integral. Fix the other observed links and write all derivatives in $y_e$. Since $|X_e|=1$, $\Delta F=F/4$ and $\Delta F_f=F_f/4$. Therefore $\Delta g_T+2\nabla\log F\cdot\nabla g_T=0$. Differentiating and putting $w=F\nabla g_T$ gives
$$
 \Delta w=(I/4-2\nabla^2\log F)w,\qquad
 \nabla^2\log F=\operatorname{Cov}(X_e\mid y)/4\preceq I/4.
$$
Hence $\Delta |w|^2\ge-|w|^2/2$. In five dimensions $e^{v/\sqrt2}|w(y_e)|^2$ is subharmonic, with $v$ the fifth coordinate. Use its unit-ball average at $(y_e,0)$. For $|y_e|\le h$ every integrated link argument has norm at most two. Multiplying by the four-dimensional Gaussian density at $y_e$ and comparing it with that at the integrated argument costs at most $e^{2/T}$. Bound the fifth-coordinate length by two, then integrate over $|y_e|\le h$. With $v_j$ the unit $j$-ball volume, the resulting factor is $2(v_4/v_5)e^{1/\sqrt2+2/T}h^4\le 7h^4$ since $2v_4/v_5=15/8$ and $T\ge4$. Sum over links to prove (8). The factorization used here is only at the endpoint. The estimate does not cover arbitrary nonlinear clipping of $u$ or the integrated synchronous loss.

## Sources and decision

[FT291 §4](finite291.md) suppresses a small boundary tilt by its center flip for a fixed invariant reading. Here independent times pay for a sum over all small observations, even in the absence of a flip. Brice Huang, Sidhanth Mohanty, Amit Rajaraman and David X. Wu, [§6, Lemma 6.10 and proof](https://arxiv.org/pdf/2411.09075#page=29), use posterior variance and a stopped covariance norm. Dongning Guo, Yihong Wu, Shlomo Shamai and Sergio Verdú, [Proposition 9, (64)–(65), Appendix E (183)–(186)](https://arxiv.org/pdf/1004.3332#page=10), give the scalar mean-square error derivatives, including conditioning to reduce to zero signal-to-noise ratio. Equations (2)–(3) above derive the needed vector identities directly for a separate bounded observable. Searches in main and open PRs for Wilson posterior gauge erasure, Yang Mills stochastic localization and Wilson posterior observation returned no matches. The controls test the calculus, time averaging, synchronous concentration under a Gaussian prior and the terminal identity for a finite spherical law, with no Wilson sampling.

**Decision.** Use the uniform clocks to keep nonnegative residual crossings. Try to bound the complementary sum in (4) for the clipped MC290 inputs by exploiting the actual off-link observations. The fixed-radius version needs control also of negative residual crossings. Avoid the global maximum and the uniform absorption (5).

