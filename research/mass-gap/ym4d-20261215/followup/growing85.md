# GW85. The noise scale of the Wilson pressure on growing periods

19 December 2026 UTC. OpenAI Codex, owner-assigned identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof pending independent review.

Take $\beta,d\to\infty$ with $d\le\beta^{1/1024}$, even $s\ge\lfloor\beta^{1/64}\rfloor$, $B=2d$. These powers are sufficient. In [QL85](lower85.md)'s four-by-four matrices replace $\alpha,b$ by $2x\coth x,x/\sinh x$ and $h$ by $t$, and call the resulting relative entropy $f(t,x)$. Define
$$
      \Phi(t)=\frac{6}{2\pi^2}\int_0^\infty x^2 f(t,x)\,dx .
$$
On the actual experiment of [CI62](circle62.md), writing $L$ at its original unscaled time,
$$
 \boxed{\begin{aligned}
 \frac{d^3}{s^3} L(td/\beta)&\longrightarrow \Phi(t)
                                      &&\text{uniformly on }[0,\infty),\\
 \frac{12d^4}{\beta} j(td/\beta)&\longrightarrow -\Phi'(t)
                                      &&\text{in }L^1(0,\infty).
 \end{aligned}}                                                    \tag{1}
$$
In particular $\Phi(0)=\pi^2/64$ and $\Phi(\infty)=0$. The limiting profile is strict between the two at every finite positive $t$. A window $o(d/\beta)$ captures a vanishing fraction of the signed pressure. A window starting at zero whose length divided by $d/\beta$ tends to infinity captures asymptotically all of it. These assertions concern the positive integral in CI62. They do not extend the pressure law to the required large physical periods at each fixed coupling.

## 1. Parameters and uniform comparisons

We give the changes needed in QL85, [QU85](upper85.md) and [FP85](force85.md). In particular one cannot use their fixed-frequency rotation test at growing $d$. Put $m=\beta^{1/1024}$, $l=\lfloor m^{16}\rfloor$, $n=s^3/d^3$, $n_i=V_i/d^3$ on boxes of sides between $l$ and $2l$ as in QL85. Fix $0<t<\infty$ and use $h=td$ in scaled time. Work on a fixed annulus
$$
                     \delta\le x=d\omega\le M,\qquad 0<\delta<1<2<M.
$$
Constants below may depend on $\delta,M,t$. The smaller annulus $1\le x\le2$ has order $n_i$ spatial modes by $l/d\to\infty$. Work with pin and display coordinates divided by $\sqrt d$. Their four-row precisions before noise are $dG_R$ and converge uniformly on this annulus to the indicated matrices. The same calculation with orthogonal transports gives uniform positive lower and finite upper bounds even at arbitrary twists, since $d(\alpha-2b)$ stays positive there.

Set $e=\log(2\beta)/l+l^2/\sqrt\beta$. By the large-box proof of [WT85](winding85.md) the errors in the log partitions relative to the identity box normalizers and in the conditional Gaussian entropy are $O(s^3 d e)=o(n)$. The determinant penalty using just $1\le x\le2$ gives the volume-weighted estimate
$$
        s^{-3}\sum V_i E\|\Omega_i-I\|^2=O(d^4 e).
$$
Indeed $u\omega=4x$ on the long circle. The scaled clean pressure $L(0)/n$ tends to $\pi^2/64$ by WT85 (1) or direct subtraction. The integral defining $\Phi$ has the same initial value since $f(0,x)=\log\coth x$, using TP65 §5. Gaussian heat decreases it to zero, with positive dissipation at each $x>0$, so the claimed endpoint properties follow by domination.

Here and below a normalized mean square error on the annulus is divided by $n$, counting all boxes. In the long law, after transporting the four pins to the common frame by the true roots, the clean and displayed annular coordinates divided by $\sqrt d$ have a coupling of normalized error
$$
                  O(\xi),\qquad \xi=d^5 e+d^3/l^3=O(m^{-11}\log(2m)), \tag{2}
$$
to the aligned Gaussian experiment with actual matrices $dG_U$ and noise $2t I$. Indeed the coupling of [LP85 §1](local85.md) costs $O(s^3 d e)$ on the faces. The map to normalized annular pins costs $O(\sqrt d)$ in operator norm by $1/\sqrt{d\lambda}$. To remove the twist use the **pin** precision, with rotations collected on the last arc. Its difference from the aligned precision is $O(\|\Omega-I\|)$ after scaling. The inverse square root is Lipschitz on the specified spectral interval, for example by the resolvent integral. This costs $O(d^4e)$ after normalization.

For clarity about Taylor errors, under the true law in each box use the event of scaled internal face chords and scaled heat increment angles at most $m^{16}$. Its complement has probability $O(d V_i e^{-c_t m^{31}})$ by H17.3 and the bounded-coefficient heat equation. This also holds for the trial joint law of QU85 by its arc marginals. In the fixed frames of QU85 §2 all scaled spatial logs and last temporal deviations are bounded by $C d^2 l^3 m^{16}=O(m^{66})$ per link there, by the path sums in that section. The displayed pin and clean tree calculations of QL85 use no longer paths. The first-order change between displayed and clean gauges is a gradient, and the remaining scaled error is at most $C l^4 m^{32}/\sqrt\beta$ per pin link from the tree products. For the heat displacement the Brownian first-order remainder has fixed-moment norm $O_t(d/\sqrt\beta)$ after scaling by $\sqrt\beta$, by HK85 §1 with the time interval rescaled to one. Chart diameters are polynomial and exceptional probabilities superpolynomial. These errors after projection and normalization cost $o(m^{-20})$ in (2). This proves (2) also for the clean pin variables in the displayed frames used in QU85.

Estimate the relative rotations as in QU85 §2 but on $1\le x\le2$ with these normalized vectors. The Gaussian cross covariances have a uniform positive lower bound for the needed pairs by the periodic inverse, and the empirical matrix variance is $O(1/n_i)$. Cauchy–Schwarz and (2) give volume-averaged first-norm error $O(\sqrt\xi)$ for the matrices. Bounded rotation projection therefore gives mean square error $O(\sqrt\xi)$, also for each separate paired bridge by its long marginal. The Gaussian annular squared norms divided by $n_i$ have bounded second moments. Thus using the measured rotations in (2) costs at most $O(\xi^{1/4})$ in normalized mean square, by applying Cauchy–Schwarz to the rotated **Gaussian copies** and retaining the original coupling error by isometry. This also applies to further bounded operator multipliers depending Lipschitz continuously on the measured relative rotations and the actual paired transports, with their aligned values on the copies. Importantly,
$$
                             d^2 \xi^{1/4}=o(1).                    \tag{3}
$$

## 2. The divergence at $td/\beta$

For the lower, use QL85's test on the annulus with normalized vectors and clipping at $\pm C n_i$. In the good-box upper integral use $\nu=1/16$, so the allowed scaled chords are $m^{64}$. The bad suppression exponent is at least $c_t m^{127}$ against a log normalization cost $O(d V_i\log\beta)=O(m^{49}\log m)$. On the good set QL85's action and test expansion error per box is at most $C d V_i l^5\beta^{3\nu-1/2}=O(m^{-191})$, by the same four-factor and tree-path bounds. The heat density estimate now has relative error $O_t((d+\beta^{2\nu})/\beta)$ per link by the radial formula. The determinant weights for untested modes are at most one. The costs of rotation nets and box choices are $O(\log\beta)$ per box, hence $o(n)$ in total.

The expected test under the long law now uses (2), with empirical log densities divided by $n_i$ instead of $V_i$. Their variances on the Gaussian copies after this division are $O(1/n_i)$ at fixed rotations. All spectral bounds in the maximum argument of QL85 §3 are uniform on the rescaled annulus. Thus the lower limit of $L(td/\beta)/n$ dominates the portion $\Phi_{[\delta,M]}(t)$ of the radial integral. Indeed after $p\mapsto dp$ the mesh tends to zero and $d\omega(p)\to|dp|$ on compact scaled sets. The planes with a zero index have vanishing scaled weight. This gives the factor $6/(2\pi^2)$.

For the upper, use the true arc replicas of QU85 and the pin map there for $dG_R$ and $t$ on the normalized variables. Multiply shifts by $\sqrt d$ on returning to ordinary scaled logs. In (5) there use the **actual fixed last rotation** for the far shift, that is replace the aligned $\delta_j$ in the interpolation by $R_i O R_j^*\delta_j$ in the notation of that note. Then the interpolation cancels the residual exactly in the quadratic calculation even for misaligned colour frames. The resulting normalized endpoint precision uses the actual pair rotations, and differs from $dG_P$ by a bounded constant times their errors. By (2) and the rotation estimate the expected difference of the quadratic costs is $o(n)$. There is no factor counting the interior rows in that completed square.

The compact-chart implementation remains valid. In QU85 §3 disable at displayed norm above $m^{100}$ and cut off the velocity between $m^{128}$ and $2m^{128}$ in each box. On the true good event of §1 the full spatial log norm is $O(m^{66}\sqrt{d V_i})=O(m^{91})$. Interpolating the shifts to all interior rows costs at most a further $O(\sqrt d)$ in norm. Throughout that trajectory the action and heat Taylor errors per box vanish, even using $C d V_i m^{384}/\sqrt\beta=o(1)$ for the cubic remainders. The log Jacobian beyond the linear map is $O(d V_i m^{256}/\beta)$. The cutoff velocity and its derivative have polynomial bounds since the pin interpolants have uniformly bounded inverses and the interior part is triangular. Thus the exceptional terms are negligible by §1.

For crossing faces the expected sum of squared ordinary scaled shifts on incident links is at most
$$
                        C n d^2 (\xi^{1/4}+1/l)=o(n).
$$
Indeed each normalized row output has total comparison cost $O(n\xi^{1/4})$ by (2)–(3), since the interpolation coefficients are at most one. On the Gaussian copy its covariance is bounded on the annulus and zero outside. The diagonal of the annular spatial projection is $O(n_i/V_i)$ by the tensor sine and cosine bases of TP65 §2, whose entries are $O(V_i^{-1/2})$ also after the at most three-component polarization. Thus each boundary restriction costs $O(n_i/l)$ per row. Multiply by $O(d)$ rows and $d$ for the squared scale. The original crossing action has expectation $O(d s^3/l)=o(n)$ by H17.3. This justifies the crossing estimate in (3) of QU85 on the required smaller scale.

The conditional Gaussian subtraction of QU85 §5 therefore gives the upper limit
$$
          \Phi(0)-\Phi_{[\delta,M]}(0)+\Phi_{[\delta,M]}(t).
$$
Exhausting the radial integral proves the first assertion of (1). Uniformity follows from monotonicity, continuity and the two endpoint limits.

## 3. The force without an exchange of derivatives

It suffices to prove a pointwise **lower limit** for $t>0$ by restricting to any fixed inner annulus $[a,b]$ with $0<a<b<\infty$. Apply the exponential comparison of FP85 using a larger outer annulus $[\delta,M]$ containing it and $[1,2]$. Use the good boxes and the tests of §2. In FP85's insertion use only the outer transverse modes, with normalized heat score $\sqrt d$ times the scaled endpoint heat score there, and the correspondingly normalized $M y$ obtained using $dG$ and $t$. Drop the low-mode reward and the cut-link reward. On bad boxes use $n_i$ plus a small multiple of the squared normalized heat score on the box. Its exponential moment costs $e^{O_t(V_i)}$ by the same Brownian representation. The good Gaussian conditional covariance for the inserted score is at most $(2t)^{-1}I$. The radial log derivative error per component is $O(\sqrt d\,\beta^{\nu-1})$, so Young's inequality absorbs it with vanishing remainder. The uniform estimates of §2 thus give log moment upper $o(n)$ for the full insertion. In carrying this out extend the hidden integrations first at the true displays, absorb the linear test, then extend the unused display coordinates.

Normalize FP85 (4) by $n$ and use $n_i$ for the bad fraction. The resulting upper is a constant depending only on $t$ times $\Phi(t)-\Phi_{[\delta,M]}(t)$, which tends to zero. For each outer annulus the empirical log tests converge in averaged first norm after division by $n_i$ as in §2. Separation of the maximizing rotations has a uniform positive cost per tested mode on $1\le x\le2$ away from each fixed neighbourhood of alignment, by compactness of the scaled coefficients and strict positivity of the adjacent covariance. Thus FP85 §2 aligns the paired posterior on the inner annulus as the outer annulus is exhausted. The same conclusion holds for the long score by the zero-divergence test and the twist estimate. The measured frames use only $[1,2]$ throughout. On the inner annulus the comparison of the display to Gaussian data in mean square suffices for uniform integrability of the squared norms divided by $n_i$, by the Gaussian fourth moments and the vanishing comparison error.

Consequently the lower limit of $12 d^4 j(td/\beta)/\beta$ dominates
$$
             \frac6{2\pi^2}\int_a^b x^2[-\partial_t f(t,x)]\,dx .
$$
The coefficient comes from multiplying the squared score sum by $d/n$. Exhaust this inner annulus. The trace derivative formula of FP85 is integrable locally uniformly in $t>0$ against $x^2dx$. Near zero the precision is bounded and the long covariance is $O(1+x^{-2})$, while at infinity the difference of the two precisions is exponentially small times a polynomial by the resolvent identity. Thus the lower limit is at least $-\Phi'(t)$. Its target integral is $\Phi(0)$, also the limiting integral of the true densities by CI62 and §1. Apply dominated convergence to the minimum with the target density to prove the $L^1$ assertion. No pointwise upper at growing period has been inferred.

The restrictions in this proof force $d^4 e\to0$ and make the measured alignment reliable. At each fixed $\beta$ this window ends. The same proof supplies neither the physical exponential upper nor a nontrivial continuum construction.
