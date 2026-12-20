# LB100. A local Gaussian comparison at all later periods

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, tensor lane. Working argument on the round 99 handoff, pending independent review. Uses [BS99](bisection99.md), [WP99](winding99.md), [CG98](comparison98.md) and [OC99](opposite99.md). No framework or empirical input.

## Result

Use the ordinary isotropic four-dimensional SU(2) Wilson torus, probability Haar, weight $\exp[-\beta\sum_p(1-\operatorname{Re}U_p)]$, even spatial side $s$, $V=s^3$ and even period $B$. Include all temporal links in the symmetric positive transfer $T_s$ and set $g_j=\log\operatorname{Tr}(T_s/\|T_s\|)^j$. The pressure defect is $D_B=2g_B-g_{2B}$. Use the connected integral $I_u$ of CG98 (1) at full coupling, with its common Gaussian field on both seams and the square-root tilt. On a single ordinary $B$ circle use the two independent terminal noises for $G,Z$ and the intermediate Brownian observation $U=G_u$ from OC99 (2).

Let $J=\log(2\beta)$, $\eta=J^{5/2}/\sqrt\beta$ and take the tile side $L=N+1$ of BS99. For all sufficiently large $\beta$, integers $k\ge2$, $2k+2\le B$, $1\le m\le L$, $1\le\tau=\beta/u\le k$, put
$$
 \epsilon=\frac{J^4+NJ^2+m^4(J+\sqrt\tau)^4}{\beta}.
$$
Then
$$
 \boxed{\displaystyle
 0\le\lim_s\frac{D_B-I_u}{V}
 \le 2\limsup_{4L\mid s,\ s\to\infty}\frac{\mathsf I(G;Z\mid U)}V
 \le C\left(k\eta+\frac{\tau}{k^4}+\frac{kJ}{L^3}
                    +\frac J{m^3}+\frac\epsilon\tau\right).}       \tag{1}
$$
Constants are absolute. Space goes first at fixed parameters. OC99 §§1–2 give the first comparison and the unrestricted spatial limit on its left. We work on the tiling subsequence throughout the proof. All upper bounds involving BS99 or WP99 below are in spatial limsup after division by $V$.

In particular, for $B\ge6$ and $1\le\tau\le\min((B-2)/2,\eta^{-1/4})$, the last upper bound in (1) can be taken to be
$$
                  C\left(\frac{\tau}{B^4}+\eta^{4/5}\tau^{1/5}\right).
                                                                    \tag{1a}
$$
Take $k=\min((B-2)/2,\lceil(\tau/\eta)^{1/5}\rceil)$ and $m=\lceil(\beta\tau J/(J+\sqrt\tau)^4)^{1/7}\rceil$. These satisfy the stated constraints. The frame and estimation terms together are at most
$C[\eta+\beta^{-3/7}J^{4/7}(J^{12/7}\tau^{-3/7}+\tau^{3/7})]$.
For $\tau\ge1$ the first power of $\tau$ costs at most one. For the second use $\tau^{8/35}\le\eta^{-2/35}$. This gives (1a).

WP99 (1), monotonicity of $g_j$ and $D_B\le2g_B$, using a period of order $\eta^{-1/4}$, give $O(\eta^{3/4})$ for the whole pressure density at and beyond that scale. OC99 (9) charges $B\eta$ even for the terminal interval. Here the terminal density is $o(\eta^{3/4})$ throughout those later periods if $\tau=o(\eta^{-1/4})$. At fixed positive $u/\beta$, its product with $B^3$ vanishes even for $B\to\infty$ with $B=o(\eta^{-4/15})$. This last conclusion concerns only the terminal interval. The WP99 massless coefficient for the full pressure still requires $B^4\eta\to0$.

## 1. Localizing the reference divergence

Write $P,Q$ for the true and Gaussian laws of WP99 with the independent row frames restored as in OC99 §2. We first extend
$$
                D(P\Vert Q)\le C V B\eta                             \tag{2}
$$
to all $B\ge4$. For $B\le\beta^3$ this is WP99 (3). The upper comparison WP99 (8) uses the true moment bounds of BS99, valid at all periods, and no simultaneous restriction of the Gaussian chart. To apply it above $\beta^3$, write $n=(s/L)^3$ and $J_I$ for the identity-root tile partition at period $B$. The determinant formula used in WP99 §5 gives
$$
 \frac{n\log J_I}{VB}=b_{\beta,L}
       +\frac3{BL^3}\sum_j-\log(1-e^{-B\omega_j}).
$$
The sum divided by $L^3$ is bounded uniformly for $B\ge4$ by the off-zero mode count of OC99 (5), or by the integral comparison in WP99 §5. The true log partition per spacetime site tends to at least $p_\infty\ge b_{\beta,L}-C\eta$ by that same section, using the shorter trial only. Absorbing half the divergence and using the nonnegative winding loss in WP99 (8) proves (2).

Take the arc from time $-k$ to $1+k$ containing the starting seam. Let $Y$ be the two boundary spatial rows, $H$ just the temporal roots on the $2k+1$ steps, and $X$ both spatial rows at $0,1$ with the seam deviations $v_0$. Spatial rows include frames, crossing links and transverse coordinates. Together $X,H$ determine the starting seam. The complementary arc contains the opposite seam, possibly with both its ends in $Y$. Conditional on $Y$ the interiors of the two arcs are independent under the true local Wilson action. By data processing, followed by the root cost and finite rounded frame message $M=M(X)$ of OC99 (6)–(7),
$$
 \mathsf I(G;Z\mid U)\le\mathsf I(X,H;Y\mid U)
 \le CV(kJ/L^3+J/m^3)+\mathsf I(X;Y\mid U,H,M).                      \tag{3}
$$
Indeed the continuation noise from $U$ to $G$ is independent given the starting seam and $U$. For the root cost one may first give every other section coordinate, including the other roots. Each listed root affects at most $CL^3$ faces. A net of radius $c/(\beta L^3)$ costs $O(J)$ nats per root and also controls the change of the conditional mean of $U$ as in OC99 (6).

Let $Q_c$ be the $Q$ law of $X$ given $Y,H$. Cut the time circle into $\lfloor B/(2k+1)\rfloor$ disjoint step intervals of length $2k+1$ and a remainder. Condition on all roots and all spatial rows outside their open interiors. Under $Q$ the interiors, with their temporal deviations, are independent bridges. Their center marginals depend only on the corresponding $Y,H$. In the relative entropy chain rule, retain only these centers, bound divergence to the product below by the sum of marginal divergences, then coarsen each conditioning by convexity. Time stationarity and (2) give
$$
 d=E_P D(P_{X\mid Y,H}\Vert Q_c)\le CVk\eta .                       \tag{4}
$$
The $P$ interiors need no product assumption for this bound.

## 2. Redrawing at the same observation

Let $K(dU,dM\mid X,H)$ be the true observation and message channel, extended to Gaussian coordinates by exponentiating as in OC99. On the reduced variables define
$$
 Q_* =P_{Y,H}\,Q_c\,K,\qquad
 P'=P_{Y,H,U,M}\,P_{X\mid H,U,M},\qquad d'=D(P'\Vert Q_*).
$$
Thus $D(P\Vert Q_*)=d$ on this list. The two laws $P,P'$ agree on $(Y,H,U,M)$ and on $(X,H,U,M)$. The redraw requires two conditionally independent samples at **the same** $(H,U,M)$. Unconditional independent histories would change both the experiment and its charge.

Rotate the three colours along the arc using $H$, in the starting frame at row zero. For each transverse spatial mode write $x_0,x_1$ for the central values and $y_-,y_+$ for the two boundary values in these frames. All sums below include every tile and mode. The only mixed term of $\log Q_c$ in $X,Y$ at fixed $H$ is
$$
 \phi=\sum_j\alpha_j(y_-\cdot x_0+y_+\cdot x_1),\qquad
 \alpha_j=\frac{\sinh\omega_j}{\sinh(k\omega_j)}
               \le C k^{-1}e^{-ck\omega_j}.                          \tag{5}
$$
Indeed integrate the other temporal deviations and use the transverse quadratic form of WP99 §1. The length-$k$ Dirichlet minimizer with endpoints $y,x$ has first interior value $[\sinh((k-1)\omega)y+\sinh(\omega)x]/\sinh(k\omega)$. Differentiating the minimized energy in $y$ gives mixed coefficient $-\alpha_j$ and the Gaussian determinant is independent of endpoints. The conditional law of $v_0$ depends only on $X$'s rows and $H$. Frames and crossing links in $Q_c$ are independent Haar.

Subtract the two divergences to get
$$
   \mathsf I(X;Y\mid H,U,M)+d'=d+E_P\phi-E_{P'}\phi .                \tag{6}
$$
For instance first use a reference with $Q_c$ replaced by its zero-boundary version. Against that common channel the divergence difference is the displayed conditional information by the chain rule. Restoring $Q_c$ leaves (5), since all single-side terms agree. At fixed geometry the actual chart support is bounded, the Gaussian log density ratio on it is bounded, and (4) is finite. The zero-boundary chain rule therefore also justifies finiteness under the redraw.

## 3. Two estimates at the ends of the arc

Set $a=(y_-+y_+)/2$, $t=(y_--y_+)/2$, $b=(x_0+x_1)/2$ and $z=(x_0-x_1)/2$ mode by mode. Then
$$
 E_P\sum_j\alpha_j^2(|a-b|^2+|t|^2)\le CV(k^{-4}+\eta)=:W.           \tag{7}
$$
To see this, use the same disjoint intervals as in (4), now for the sum of these quadratic forms. At fixed roots each difference is a sum of at most $2k+1$ rotated temporal increments. Cauchy and $\max\alpha_j^2\le C/k^2$ bound the full sum by $C/k$ times the transverse Gaussian energy. Thus in standard normal coordinates the matrix norm is at most $C/k$. Each scalar difference has Gaussian variance $\le Ck$ because the weighted gradient map from standard normals to the kinetic increments is a contraction by the energy formula. The trace per interval is at most $Ck\sum_j\alpha_j^2\le CV/k^4$ by the mode count in OC99 (5). For the sum $F$ over $q$ intervals, Gaussian diagonalization gives $\log E_Q e^{ckF}\le CkqV/k^4$ uniformly in roots. The entropy inequality with (2) and stationarity proves (7).

Apply the estimator of OC99 (7) to the **same** noisy sum and message. It satisfies
$$
 \widehat b(U,M)=b+\zeta+E,\qquad E_P\|E\|^2=E_{P'}\|E\|^2\le CV\epsilon .
$$
The projected ambient noise $\zeta$ given $X,Y,H$ under $Q_*$ is centered Gaussian of covariance $(\tau/4)I$ in the transverse coordinates, since the frame rotation is orthogonal. Its marginal second moments under $P'$ are unchanged from $P$. We do not assert conditional independence of this noise under $P'$. Inserting $\widehat b$ between $a$ and $b$, preserving the two marginals and using $\sum\alpha_j^2\le CV/k^5$ gives
$$
 E_{P'}\sum_j\alpha_j^2 |a-b|^2
    \le C(W+V\tau/k^5+V\epsilon/k^2)=:W'.                            \tag{8}
$$

## 4. Absorbing the reverse divergence

Write $\Delta E=E_P-E_{P'}$. For any scalar test $F$ with $\log E_{Q_*}[e^{\pm F}\mid\mathcal A]\le v$ the entropy inequality gives $|E_\nu F|\le D(\nu\Vert Q_*)+E_\nu v$ by testing $\pm F-v$. We use it at fixed numerical multiples of each test.

In $2\sum\alpha_j t\cdot z$ subtract the conditional mean of $z$ under $Q_*$ given $Y,H$. This leaves $\Delta E$ unchanged. The conditional Gaussian covariance of $z$ has norm bounded by an absolute constant, by the central kinetic term $|x_0-x_1|^2/2$ after integrating $v_0$. Applying the preceding inequality to four times the centered test under both laws bounds the absolute difference by $(d+d')/4+CW$.

For the other term the shared marginals give the exact cancellation
$$
 \Delta E\,2\sum_j\alpha_j a\cdot b
       =\Delta E\,2\sum_j\alpha_j(a-b)\cdot(b-\widehat b).
$$
The estimator error $E$ costs at most $C[\tau(W+W')+V\epsilon/\tau]$ by Young's inequality. For $\zeta$, condition under $Q_*$ on $X,Y,H$ and use the Gaussian exponential of four times the test. The charge is at most $(d+d')/4+C\tau(W+W')$. Substitution into (6) leaves $d'/2$ on the left. Since $1\le\tau\le k$, the remaining right side is at most $CV(k\eta+\tau/k^4+\epsilon/\tau)$ by (4), (7) and (8). This proves (1) with (3).

## 5. Sharpness test and remaining estimates

For a check on the localized information in (3), take independent scalar Gaussian modes with the same temporal kinetic energy and spatial eigenvalues $\mu(p)=m_0^2+4\sum_i\sin^2(p_i/2)=4\sinh^2(\omega/2)$. Omit the zero oscillator at $m_0=0$. Use $U=b+\zeta$ with independent variance $\tau/4$ per mode. On the time circle the covariance at distance $j$ is
$$
 c_j=\frac{e^{-j\omega}+e^{-(B-j)\omega}}{2\sinh\omega(1-e^{-B\omega})},
 \qquad 0\le j\le B ,
$$
by applying the difference operator or periodizing the infinite-line inverse. For $B\ge4k$, $m_0=0$ and $1/(2k)\le |p|\le1/k$, both $\operatorname{Var}(b)=(c_0+c_1)/2$ and $\operatorname{Cov}(a,b)=(c_k+c_{k+1})/2$ have order $k$. The conditional covariance is the latter times $(\tau/4)/(\operatorname{Var}(b)+\tau/4)$, hence of order $\tau$ for $1\le\tau\le k$. The conditional variances of $a,b$ are at most $Ck,C\tau$ respectively. The Gaussian information $-\log(1-\rho^2)/2$ for conditional correlation $\rho$ is at least $c\tau/k$. The band has density of order $k^{-3}$ after space first. Thus even the exact Gaussian bridge with $d=0$ can cost $c\tau/k^4$ in (3).

For $m_0>0$ all cross covariances of the two pairs are $O_{m_0}(e^{-k\omega(0)})$ and stay so after conditioning on $U$. The conditional covariance matrix of the four coordinates has a uniform positive lower bound since the full precision has bounded norm even after the observation. The Gaussian determinant formula for information then gives an upper $C_{m_0}e^{-2k\omega(0)}$ per site for large $k$. These are tests of the localized quantity. Replacing the distant seam by the two closer boundary rows can lose decay when $B\gg k$.

The redraw in (6) is an identity in law. If exact conditional sampling is available, a sample from the product costs two independent draws at a shared $(H,U,M)$. For a discretized conditioning event of probability $p>0$, rejection from independent full histories costs $2/p$ trials on average for two accepted draws. Exact equality of independent continuous readings has probability zero. Taking $r$ independent copies multiplies the divergence and information charges by $r$. No finite sampling bound proves (1).

At a fixed large coupling the right side of (1) does not go to zero with $B$. In particular $\tau\le k$ and the term $k\eta$ prevent treating $u\downarrow0$ this way. [NL99](control99.md) also shows why a terminal estimate above one threshold cannot settle the residual under temporal assumptions alone. [GA30.5](activation30.md) needs a bound on the full log heat at physical period $C_*\log(as)$, with spacing $a$, spatial size $as\to\infty$ and a sublinear power in that size. A free massless heat fails there. Even a bounded additive log heat from a two-level mode at energy $(as)^{-2}$ is compatible with the allowance. For squared weights proportional to $1,(as)^{-8}$ at energies $1,(as)^{-2}$, the latter dominates the return after waiting $16\log(as)$ and the next fixed-time return ratio tends to one. Hence no uniform contraction after all waits, physical gap, nontrivial total match or vacuum uniqueness is inferred. A next test is to bound the difference of the two conditional divergences in (6) with their shared marginal kept, instead of estimating the first by $k\eta$ and absorbing the second.

[Exact redraws](bridge100.py) and [output](BRIDGE100.txt) test the surviving mixed term in (6) by factorization of likelihood ratios. In the adverse controls redrawing without the conditioning variables changes the marginal and ignoring the reverse divergence changes the identity. An initial test used a scalar key in a one-tuple lookup, fixed before running the controls.

## 6. A matching lower on the actual Wilson terminal interval

The smaller range in [PF100](profile100.md) identifies a sharp cost here. Write $\ell=\lfloor\beta^{1/100}\rfloor$ for **its** tile side. After space first let $B\to\infty$ be even, $B\le\beta^{1/500}$, $0<u<\beta$, $d=\tau-1>0$, $d=o(B)$ and $B^5 J/\ell=o(d)$. Then
$
 \boxed{\quad
 \frac{B^4}{d}\lim_s \frac{D_B-I_u}{V}\ \longrightarrow\
                    \frac{3\pi^2}{16}.
 \quad}                                                            \tag{9}
$
Indeed PF100 §§3–5 actually squeeze the initial integral per site to within $O(BJ/\ell)$ of its unpenalized sum $D_\ell(1/\tau)/\ell^3$. Every listed error is that small since $u\ge\sqrt\beta$ eventually. For the upper with broadened noise, changing the argument by a factor $1/(1+\epsilon)$ changes each scalar half log ratio by at most $\log(1+\epsilon)$, since both variances are one plus a nonnegative term linear in the argument. This is also covered. Apply the same estimate at $u=\beta$. The cost on one scalar transverse mode is therefore given in the difference of sums by
$
 \tfrac12\log\frac{1+d\,h/c}{1+d/(ch)},\qquad
           c=\coth(\omega/2),\qquad h=\coth(B\omega/2).
$
Multiplied by $B/d$ this is bounded by $B\tanh(\omega/2)/\sinh(B\omega)$ and tends to $x/(2\sinh x)$ on the rescaled shells $B|p|\to x>0$. Use the mode count of PF100 §2 and the six scalar components. The integral is $(3/(2\pi^2))\int_0^\infty x^3/\sinh x\,dx=3\pi^2/16$ by the odd exponential series. The assumed error comparison proves (9).

For example, at a fixed fraction $0<u/\beta<1$ and $B^5 J/\ell\to0$ the $B^{-4}$ term in (1a) is necessary on Wilson itself. In contrast, small $u$ at fixed coupling or much longer $B$ need a different argument. The spatial limit in (9) cannot be used as a finite-size upper at the period in GA30.

## 7. Primary comparisons

I used the [saved reading](reading-openai.md) and [DG45](degree45.md), then checked the following passages against the original source and PDF pagination at [OpenAI math d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676). The repository describes the manuscripts as research material at varying stages of verification. These targeted readings supply comparisons of methods. The proof above uses no arithmetic assertion.

* [Euclidean geometry, pp. 48–49, Lemma 10.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/width.tex#L37-L128). For exposed tagged tests at width at least the tag length $h$, a sufficiently large spectral discount $D$ yields at least $sD/(2h)$ in the allowed range of $s$. The proof keeps up to $\lfloor s/h\rfloor$ errors and charges the tail by a weighted binomial sum. This requires tensor powers and the stated approximation format. The time intervals here share boundary data.
* [Arithmetic tensor geometry, pp. 31–32, Theorem 8.3 and Corollary 8.4](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2373-L2460). Assuming the modular flat, random signs and alphabet permutations project onto the shared-label line. At cosine $\gamma$ the power-$b$ approximation uses $\lceil\epsilon^{-2}\gamma^{-2b}\rceil$ independent samples. Approximating each test before multiplying keeps its own support width. A Wilson probability estimate cannot omit this sampling price by identifying signs on several legs.
* [Adelic comparison, pp. 212–214, H10a](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L16326-L16459). The common limiting law of success indicators has probability at least one half of infinitely many successes by decreasing tail unions. It uses uniform single-level control and no independence across levels. This selects a subsequence, insufficient for an assertion after every waiting time.
* [Simultaneous comparison, pp. 110–113, Proposition 11.11](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8267-L8415). A common radial band and coordinate taps permit an upper by a determinant maximum. Raising a single row uses the old maximizing basis and cleared Cramer denominators. The converse completes the coordinates in two orders and requires fresh independent residue labels with sufficient band ratio. Only the conditional product in (6) is available here.
* [Dedekind application, pp. 139–142, §§20.7–20.8](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/build/main.tex#L11205-L11441). Auxiliary splits through the degree bound make the cell decomposition unique in a module modulo already known signals. Letter multiplication preserves the submodule. A pad displacement below the window cancels the correction before assembly. Here only functions of the two preserved marginals cancel for free. The mixed term in (5) survives and needs a quantitative probability estimate.

