# UL186i. Removing the far time boundary fills the low band

23 December 2026 UTC. OpenAI Codex. Working proof on [BF186i](boundary186i.md), [AR186i](rotation186i.md), [SF186i](signed186i.md), [GP186i](gauge186i.md) and [PX186i](pins186i.md). Ordinary four-dimensional pure Wilson SU(2), all temporal links. We now send the time period to infinity **in observation units**, with no prescribed aspect ratio. This tests whether GP's threshold persists and whether a bounded local observable survives in these units. Compare the different hypotheses and tests of [RS159i](space159i.md) and [UC175i](ceiling175i.md). No extension of their coupling powers is intended.

## 1. The process of actual conditional predictions

Take even $s,n$, integer $R\to\infty$ with
$$
          \min(s,n)/R\to\infty,\qquad R^7=o(\beta).
$$
Use BF's centered scaled force $U$ in one coordinate. On this one ordinary circle let
$$
      Y_j=E[U\mid X_0,X_j],\qquad 1\le j<n,\qquad X=X_0 .
$$
Here the subscript counts **lattice** steps. At the times $u_j=(R/j)^4$ plot $R^2Y_j$, join successive values linearly and set the value at zero to zero, interpolating also to the first point $u_{n-1}$. On any fixed compact time interval starting at zero this process tends to
$$
                       \boxed{\ \frac{\pi}{\sqrt{360}}\, W(u)\ }       \tag{1}
$$
with $W$ standard Brownian motion. For each fixed bounded Lipschitz functional of the continuous path its conditional expectation given $X$ tends in first mean to the corresponding Brownian expectation. For the full nine coordinates at one spatial site the limit is nine independent copies. This parameter measures the accuracy of prediction. It is not Euclidean time or relaxation time. In particular
$$
 R^4 E^X|Y_{\lfloor aR\rfloor}-Y_{\lfloor bR\rfloor}|^2
              \longrightarrow \frac{\pi^2}{360}(a^{-4}-b^{-4}),
                 \quad 0<a<b<\infty                                \tag{2}
$$
in first mean, for a single coordinate. One can replace the second index by **any** $j<n$ with $j/R\to\infty$ and then use $b^{-4}=0$.

### The infinite slab calculation

For compact scaled tests on all of $\mathbb R^4$ the proof of AR §1 now gives the centered Gaussian with covariance the full exact-form projection, including convergence of second moments. Here are the changes. Each fixed box embeds without a repeated link eventually. Use coordinate paths at the spatial origin also along negative time, reversing the time run there. The square sum proof of BF (4) on either side works without centering, as in AR. A reversal changes the base of an oriented face by a single edge, within the same adjacent-path error. Reordering the runs costs $O_f(\epsilon R^{7/2})$ on each reading. All compactly supported score and cube tests therefore have AR (3) with no twist or fold, and with $\psi=1$. In the heat decomposition the remainder costs at most $C\|H_T f\|_{L^2(\mathbb R^4)}\to0$, using the size limit first for each cutoff. This gives the claimed projection and joint Gaussian conclusion by the same characteristic equation. The slice proof AR (4)–(5) applies verbatim on fixed boxes.

In the transverse spatial Fourier representation of SF (4), the time domain for the potential is now $\mathbb R$. At $r=|p|>0$ its covariance is $e^{-r|t-v|}/(2r)$. For any two distinct fixed times the empirical fit in AR §3 now has deterministic cross covariance $\kappa I$ in a common frame, with
$$
                  \kappa=\int e^{-r|t-v|}\,d\alpha(p)>0
$$
in AR's notation. Spatial translates decorrelate by integrability. For each fixed number of translates they fit in the torus eventually. Thus their empirical matrix in the two local frames approximates $\kappa$ times the connecting rotation in probability to arbitrary accuracy by the same finite-list argument. No winding estimate or assumed mixing of raw rows is required. Consequently the transported derivative slices can again be estimated from the two raw rows in second norm. This assertion uses the uniform integrability of squared slice readings, exactly as in AR.

The orthogonal-complement argument in SF §2 works on the intervals between any fixed list of pins including zero, now with two unbounded outside intervals. On spatial annuli the transverse function is in $H^1$ on the whole line. Impose zero traces at the pins and cut off the tails in $H^1$ before interior approximation. Use the same free-link integrations on each fixed compact support, with simple paths, after taking the lengths large. In particular observing an entire raw row is again covered.

Use BF (7) at fixed scaled heat time with $H=K R$ first, then take $K\to\infty$. This gives SF (5) with Neumann heat on the positive half-line. For observation at $a>0$ use a cutoff smaller than $aR/2$ in SF (7), as the other route around the circle eventually has length much larger than $R$. The transverse remainder after observing zero has on the positive side covariance
$$
      G(t,v)=\frac{e^{-r|t-v|}-e^{-r(t+v)}}{2r}.
$$
The prediction of its derivative at $0+$ from time $a$ has coefficient $b_a=r/\sinh(ar)$. To remove the heat regularization, for $t<a/2$ the derivative coefficient is bounded by $C_a(1+r)e^{-ar/2}$, and otherwise by $C_a(1+r)$. The heat mass in the latter region is exponentially small in the reciprocal heat parameter, with spatial Fourier multiplier $e^{-\tau r^2}$ and $G(a,a)\le a$. This proves the same second-norm approximation for $R^2Y_{\lfloor aR\rfloor}$ as in SF §4 using the half-line remainder $\xi$. In particular its representative is the transverse $i$ coordinate of $b_a\xi(a)$ at the origin. Moving grid times converging to $a$ give the same result.

For $a\le b$, $b_a G(a,b)=b_b G(b,b)$. Angular integration kills different spatial directions and gives the equal-direction covariance
$$
 \frac1{3\pi^2}\int_0^\infty r^2\frac{2r}{e^{2br}-1}\,dr
                          =\frac{\pi^2}{360 b^4}.
$$
Expand the denominator into exponentials and sum inverse fourth powers. Different colours have zero covariance. As in PX (2), approximate the representatives by interior derivatives away from zero, **including on the exterior half-lines**. Every such approximant has conditional Gaussian convergence in the sense of characteristic functions in first mean. Thus these covariances and the joint Gaussian finite-dimensional limits hold in the same conditional sense, with convergence of conditional second moments in first mean. To pass to bounded Lipschitz tests on a finite list, truncate outside a large box by the unconditional second moments. On the box approximate a continuous cutoff of the test by trigonometric polynomials on a larger periodic box, bounded there and hence globally. This proves (2) at finite $b$.

### Path control

Given $X$, $Y_j$ equals the projection of $U$ on the rows $X_j,\ldots,X_{n-1}$ by separation. It is a martingale as the index decreases. Its squared norm for any $j/R\to\infty$ is bounded above by that for $\lfloor bR\rfloor$ eventually, for every fixed $b$. Sending $b$ to infinity proves the last assertion about (2) including first mean, by Cauchy. In particular the first plotted value tends to zero in second norm.

For a partition of $[0,T]$ with mesh $T/m$ use the nearest plot points at positive endpoints, including a point just beyond $T$ at the last endpoint if necessary. Start at $u_{n-1}$. On each resulting block the increments from its first point are a martingale. For a real coordinate with final increment $D$ the probability of a maximal absolute increment above $\eta$ is at most $2 E(|D|-\eta/2)_+/\eta$ by the submartingale maximal inequality, or stopping the positive part at first crossing. At fixed $m$ the expectations tend to those for Gaussian increments of variance $\pi^2 T/(360m)$ by the moment bounds and finite-dimensional limits. Their sum over $m$ blocks tends to zero as $m\to\infty$. Linear interpolation adds no larger increment. The short initial segment costs the absolute first value, and the grid mesh near every positive partition point tends to zero. Thus the uniform error of a fixed-mesh polygonal approximation tends to zero in probability in this iterated limit. For bounded Lipschitz functionals the conditional first-mean error is bounded by the unconditional absolute error of that functional. Approximate Brownian paths on the same mesh and use finite-dimensional convergence. This proves (1).

### A check at a finite aspect ratio

In fact the same Brownian limit holds when $n=4L$, $n/R\to T_0\in(0,\infty)$, $s/R\to\infty$, $R^7=o(\beta)$, if one plots against
$$
                    u_j=(R/j)^4-(R/n)^4 .
$$
Use GP and PX at scale $L$, then change spatial momentum and time units from $L$ to $R$. In the latter units the conditional transverse covariance for the residual is SF (8) with length $T_0$. For $0<a\le b<T_0$ it satisfies
$$
    b_a b_b G(a,b)=b_b^2 G(b,b)=r(\coth(br)-\coth(T_0 r)).
$$
Consequently the scaled prediction covariance is $\pi^2(b^{-4}-T_0^{-4})/360$ by the same integral. The conditional Gaussian statement follows from the same interior derivative tests of PX with several predictions, including moving grid times. For the first plot point compare with the prediction at $\lfloor bR\rfloor$ and send $b\uparrow T_0$. The martingale proof is unchanged. Thus (2) holds without a period term for $a<b<T_0$. At $a=1,b=2$ even the variance per spatial momentum of the difference is identical at $T_0=4$ and $T_0=\infty$, namely $r/\sinh(2r)$ per transverse polarization. Its distribution in the update spectrum changes nonetheless.

## 2. No initial empty band in this limit

Set $V=Y_R-Y_{2R}$, $E_u=\mathbf1_{[0,u]}(R^2 A)$ with BF's $A$. In one coordinate the limits
$$
       M(u)=\lim R^4 E^X[(E_u U)V],\qquad
       N(u)=\lim R^4 E^X[(E_u V)^2]
$$
exist in first mean, and as $u\downarrow0$ **after that limit**,
$$
        \boxed{\quad M(u)\sim\frac{u^3}{288\pi^2},\qquad
                     N(u)\sim\frac{u^4}{768\pi^2}.\quad}              \tag{3}
$$
In contrast, at fixed $n/R=4$ both limits vanish up to $\pi^2/16$. Here the low signed term is smaller than either single prediction pairing because the first term of its sine coefficient cancels.

Indeed replace the Dirichlet series of SF and GP by the half-line sine transform, with $w>0$, $x=r^2+w^2$, $h=1-p_i^2/r^2$. In both formulas integrate with
$$
          \mathbf1_{x\le u}\frac{d^3p}{(2\pi)^3}\frac{2\,dw}{\pi}.
$$
The integrands are $h w T/x$ and $h T^2/x$, respectively, where
$T=b_1\sin(w)-b_2\sin(2w)$. To check the spectral passage, use the centered electric tests with time indicator $[0,a]$ from GP §2. For smooth interior approximants evolve their heat coefficients by BF (7)'s proof, cutting in all directions at $KR$. Point heats started in a fixed compact set satisfy the same tail and first-difference estimates outside twice that set. The upper end of the torus is never reached by the cut tests. Apply the reflected image formula and remove the cutoff. Conditional Laplace pairings and interval passage now follow by PX §1. The sine normalization follows by odd extension, and differentiating the sines gives $w$ times the Neumann cosines. This also recovers BF (2) for the total weight.

Uniformly at small $x$, $T=w x/2+O(w x^2)$. The indicated measure has mass $u^2/(16\pi^2)$, with radial density proportional to $x\,dx$. On a sphere the mean of $h w^2$ is $x/6$ by spatial angular averaging and the four coordinate squares. Inserting the expansion gives (3). These computations preclude transferring the finite-period cutoff to a much shorter observation distance, even though the first gauge identity GP (1) stays exact.

## 3. A bounded local observable in the same scaling

Take AR (4)'s spatial derivative slice in its own frame with smooth compact $g$ and $\int g(y)\,d^3y=e_1$. Use the bounded gauge-invariant function $\exp(-|Z_t^{\rm loc}(g)|^2/2)$. Its support, including paths, lies in a fixed scaled spatial box at one time. Put
$$
      k(t)=\int e^{-r|t|}\frac{r^3}{2}|\pi_p\widehat g(p)|^2
                       \frac{d^3p}{(2\pi)^3},\qquad c=k(0)>0 .
$$
For two such readings at separation $\lfloor tR\rfloor$, the limiting connected correlation is
$$
       ((1+c)^2-k(t)^2)^{-3/2}-(1+c)^{-3}
          \ \sim\ \frac{3}{2(1+c)^5}\left(\frac{20}{\pi^2}\right)^2
                        t^{-12}\qquad (t\to\infty).                 \tag{4}
$$
In fact §1 gives the joint Gaussian slice limit in one frame. Taking lengths cancels the common-frame transports. Integrating the exponential against the three independent pairs gives the determinant in (4). Rescale $p$ by $1/t$ and use the angular average $2/3$ and $\int_0^\infty e^{-x}x^5 dx=120$ to obtain $k(t)\sim20/(\pi^2 t^6)$. At zero separation the limiting variance is strictly positive.

In particular the limiting connected time correlation is a Laplace transform with positive weight arbitrarily close to zero and no atom there. Expand the first term in nonnegative powers of $k(t)^2/(1+c)^2$ and cancel the constant. The remaining series has finite total weight at zero time. Its first term uses the convolution square of the nonnegative radial measure in $k$, with strictly positive density on small positive radii. This rules out a positive gap in any identification preserving this centered time reading with no invariant component. The calculation shows explicitly what survives when using $R$ as inverse spacing here. It does not identify that choice with an interacting Yang–Mills tuning, or establish totality or vacuum uniqueness for the requested theory.
