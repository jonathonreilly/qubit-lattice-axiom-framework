# SC33. Undifferenced action and an alternating test on the genuine Wilson cut

16 December 2026 UTC. Same-family working argument for ordinary isotropic Wilson SU(2). Two estimates on the stationary cylinder address different issues. The first keeps a hypercubic scalar, including its zero Fourier coefficient, and gives an inverse moment with a coupling exception. The second uses an alternating score identity for every β≥1 and gives a lower bound at sufficiently large coupling parameter β for the transfer form of arbitrary linear combinations of spatial actions. We specify exactly where normalization is controlled.

## 1. An inverse moment with the zero mode retained

Use the spatial $n^3$ torus at infinite time, $\lambda=\sqrt\beta$, $J=\log(2\lambda)$, $R$ the dyadic ceiling of $\lambda^{5/8}$ and $n\ge1024R$ even. Use the unseeded inputs of [DA33](divergence33.md) and the ordinary stationary transfer $\mathcal R$ divided by its Perron top. Take the centered mark of [S18](coarse18.md),
$$
 F(t,x)=\frac14\sum_{p\subset\partial{\rm cube}(t,x)}
              (B_p-\mathbb E B_p),\quad B_p=\beta(1-\operatorname{Re}U_p).
$$
There are 24 elementary faces of the four-cube. Define $Qe_x=\mathbb E[F(-1,x)\mid X_0]$ on the actual spatial slice $X_0$. Write $E=-\log\mathcal R$ and work on the centered subspace, including a possible kernel of $\mathcal R$ at $E=+\infty$. For a spatial unitary character $k$ write $v_k$ for its image under $Q$, and $\nu_k$ for the **unnormalized** spectral measure of $v_k$ in $r=e^{-E}\in[0,1]$. Define the stationary susceptibility
$$
 \chi=\lim_{D\to\infty}\frac{\beta^2\operatorname{Var}_{n^3\times D}(H)}{n^3 D}
$$
over even $D$, where $H=\sum_p B_p/\beta$. There is no spatial volume ceiling. Put $c_*=9/2$, $\eta=\lambda^{-5/24}$. Then
$$
 Q^*(1-\mathcal R)^{-1}Q \le \tfrac12\chi I ,                  \tag{SC33.1}
$$
$$
 \sup_{|k|_\infty\le\eta}
 \int_{1-r\le\eta}\frac{d\nu_k(r)}{1-r}
 \le C\big[\chi-c_*+C J^C\lambda^{-5/12}\big].                   \tag{SC33.2}
$$
The bracket is nonnegative for a fixed sufficiently large $C$. In (SC33.2) one can also use any $\eta'\in[\eta,1/10]$ in both places on the left, adding $C(\eta')^2$ on the right. Each bound holds simultaneously on the corresponding Fourier subspace by translation orthogonality. These are operator bounds for actual cut vectors with the input coefficient norm. Section 2 treats the cut denominator.

For $u=\log\beta$ average over $[X,X+W]$, $0<W\le1$, with $n$ fixed in the window and satisfying the margin at the upper end. Write $\lambda_-=\exp(X/2)$ and denote the normalized average by an overline. Then
$$
 \overline{|\chi-c_*|}
 \le C\log^C(2\lambda_-)\big[\lambda_-^{-5/12}
                            +\lambda_-^{-5/4}/W\big].             \tag{SC33.3}
$$
In particular $W=\lambda_-^{-5/6}$ already gives the first rate up to logs. For each fixed $0\le d<5/4$ the average tends to zero if $W\ge\lambda_-^{-d}$. This includes windows narrower than the previous mean-error estimates would justify. It still gives no upper estimate at an independently prescribed exact coupling.

### Proof on the cylinder

At each fixed cutoff the ordinary transfer is compact with simple positive top and is analytic in $\beta$ locally in Hilbert-Schmidt norm by bounded finite-lattice action. Its isolated simple top and projection are locally analytic by integrating the resolvent around a short enclosing circle (use the Neumann series there). The normalized trace of its $D$-th power, after removing the top, decays geometrically including two derivatives. Indeed write the remainder as the normalized operator times the complementary spectral projection. On a small complex neighborhood its operator norm is less than one by continuity and its Hilbert-Schmidt norm is bounded. Two factors in the trace take the latter norm and Cauchy's formula gives derivative convergence on a smaller neighborhood. Thus the pressure per site in the time limit has the two actual derivatives. With $e=\lim\beta\mathbb E H/(n^3D)$ they give
$$
 \chi=e-\partial_u e,\qquad |e-c_*|\le C J^C\lambda^{-5/4}.        \tag{SC33.4}
$$
The second assertion uses DA33.1 on each of six orientations, with no symmetry between unequal periods. We do not differentiate the estimate of its error.

Let $\widehat C(\omega,k)$ denote the unnormalized transform of the stationary covariance of $F$. Let $C_k(l)$ be its lag-$l$ covariance after the unitary spatial Fourier sum. The marked one-step kernel is symmetric for each real mark by reversal of the cube. Consequently
$$
 C_k(l)=\langle v_k,\mathcal R^{l-1} v_k\rangle,\quad l\ge1,
 \qquad
 \widehat C(\omega,k)=C_k(0)+2\int\frac{\cos\omega-r}
              {1-2r\cos\omega+r^2}\,d\nu_k(r).                  \tag{SC33.5}
$$
At fixed $n,\beta$ the centered correlations are summable by the ordinary Perron separation. The same formula is the limit of the periodic Fourier grid values at approximating temporal frequencies. To see summable domination, use the centered one-step kernels and the two-power trace expansion of [A9](action9.md). The term with two Perron indices vanishes for the stationary centering. The remaining terms are bounded by a fixed multiple of $\rho^{l-1}+\rho^{D-l-1}$ with some $\rho<1$ at fixed cutoff, by Hilbert-Schmidt summability. Changing to the finite-period mean costs an exponentially small constant per lag. This also justifies $\widehat C(0,0)=\chi$ by summing the cubes. All passages here take $D\to\infty$ **first**. The constants in this passage need no uniform bound as $n$ grows.

The coordinatewise monotonicity in the cosines from S18 uses symmetry of the marked kernel, half-weights and positivity separately in each axis. Its derivation works with each of the actual periods in its own direction. Thus $0\le\widehat C(\omega,k)\le\chi$ and (SC33.5) at zero proves (SC33.1). The lower comparison
$$
 \widehat C(\omega,k)\ge c_*-C J^C\lambda^{-5/12}-C(\eta')^2
       \quad\text{if } |(\omega,k)|_\infty\le\eta'
                                                                  \tag{SC33.6}
$$
follows from the weighted frequency argument of [M19](match19.md) on those rectangles. Explicitly use a smooth nonnegative weight $(\eta')^{-4}\psi(q/\eta')$ supported inside $(\eta',2\eta')^4$, with positive integral on the rescaled box. The normalized mass stays bounded below. The discrete Fourier coefficients, summed over all aliases, have absolute sum at most $C(\eta')^{-4}$, and the part at cyclic distance $>R/16$ has absolute sum at most $C_N(\eta')^{-4}(1+\eta' R)^{4-N}$ for any fixed $N>4$. This follows by $N$ integrations by parts and summation on the cover, also for unequal periods. Use DA33.1 on the inner part, bounded elementary moments on the outer part, and the Wick-square Gaussian tail $O(R^{-4})$ there. With $N=10$ the total comparison error is at most $C J^C\lambda^{-5/12}$ since $\lambda^{-5/4}\eta^{-4}=\lambda^{-5/12}$. The Gaussian frequency modulus at the origin is quadratic by its finite second spatial and temporal moment and reflection symmetry, and its integral covariance is $c_*$ by the projection identity of S18. Monotonicity supplies the lower bound at each frequency in the smaller cube. The same proof at $\eta$ absorbs $C\eta^2$.

Subtract (SC33.5) at $\omega=\eta'$ from its value at zero. The resulting nonnegative integrand is
$$
 \frac{2(1+r)(1-\cos\eta')}
 {(1-r)((1-r)^2+2r(1-\cos\eta'))}.
$$
On $1-r\le\eta'$ this is at least $c/(1-r)$, proving (SC33.2). Finally integrate the exact identity (SC33.4). The mean excess over $c_*$ is bounded in absolute value by $C\log^C(2\lambda_-)\lambda_-^{-5/4}(1+1/W)$. The negative part is uniformly bounded by (SC33.6) at zero with $\eta'=\eta$. This proves (SC33.3) and simultaneous control in log-coupling mean of the entire left side of (SC33.2), including $k=0$.

## 2. Normalizing the undifferenced scalar on separated sites

There are absolute constants $b_*,c_0>0$ so that on **any** set $S$ of sites at pairwise cyclic sup distance at least $b_*$ in links, one has for large cutoff
$$
 Q_S^*Q_S\ge c_0 I,\qquad
 \sup_{0\ne f\in\operatorname{ran} Q_S}
 \frac{\langle f,(1-\mathcal R)^{-1}f\rangle}{\|f\|^2}
        \le\chi/(2c_0).                                         \tag{SC33.7}
$$
Here $Q_S$ uses the **original** marks and no spatial or temporal differences. There is no restriction on coefficients of the separated sites. In particular the true fine zero mode is not removed. A constant coefficient on a sublattice also sees aliases. We make no claim that the pure fine constant by itself has a uniform cut floor.

To prove the floor use the contraction $U=\prod_{i=1}^3[(I-U_i)/2]^2$ only for testing, with $U_i$ the one-link translations. The diagonal of the Gram of $U Q$ has a strictly positive limit. Indeed for every fixed spatial displacement the cut covariance is the lag-one covariance of the two cube marks, converging by DA33.1 to the Wick-square answer. The latter is positive definite as a limit of the positive cut kernels on all fixed finite lists. It is summable in space, and its value at zero displacement is positive because adjacent cubes share spatial faces and every Gaussian contribution is nonnegative. Its continuous spectral density is therefore nonnegative with positive integral. Multiplication by the squared difference multiplier, nonzero off a null set, leaves positive integral.

For completeness an off-diagonal bound with **no growing sup norm** is needed. At any displacement with cyclic distance $d\ge16$ in one spatial axis, vary that separation in a complex disk of radius $d/4$ on a sufficiently long ordinary temporal circle. Read the chosen spatial axis as time. Each mark lies in a slab of width one. For the two insertions with normalized kernels $A,B$ the trace has powers $l-1+z,n-l-1-z$ in its two gaps, divided by $\operatorname{Tr}\mathcal R_{\rm sp}^n$, with $l$ the integer spatial separation and $\mathcal R_{\rm sp}$ the spatial normalized transfer. In its eigenbasis bound the absolute trace by Cauchy with the same eigenvalue weights at the real exponents. Each of the resulting two squared-kernel sums at integer exponents is a marked autocorrelation with reversed slab, hence at most the ordinary raw second moment by Cauchy. At intermediate real exponents use log convexity between neighboring integers by Hölder. The raw second moments are bounded by H17.3. Positive gaps give holomorphy by the spectral series and locally uniform domination. Fractional powers of any zero eigenvalue contribute zero.

The four differences from that axis in $U^*U$ now cost $C(1+d)^{-4}$ by integrating the fourth derivative with Cauchy estimates, and the other two axes cost at most one each in total variation. The bounds pass to infinite time at the integer readings. Thus on any set $S$ as above the off-diagonal row sums are $O(b_*^{-4})$ by three-dimensional packing in doubling annuli. Choose $b_*$ sufficiently large for diagonal dominance. The test is a contraction, so the same positive floor holds for $Q_S$. Equation (SC33.1) proves (SC33.7). This is why the differences used in the proof do not change the final tested family.

Two consequences, for every unit vector of this space, are
$$
 \|\mathcal R^t f\|^2 \le \frac{\chi}{2c_0(2t+1)},\qquad
 \|\mathbf1_{\{E\le y\}} f\|^2 \le \frac{\chi(1-e^{-y})}{2c_0}.
$$
Use $(1-r)r^{2t}\le1/(2t+1)$ and the inverse moment, respectively. They hold simultaneously and are stable under any coherent contraction in the whitened Gram. In particular for $A_t=(Q_S^*Q_S)^{-1/2}Q_S^*\mathcal R^{2t}Q_S(Q_S^*Q_S)^{-1/2}$, $(\operatorname{Tr} A_t^j)^{1/j}$ costs at most $e$ times the first bound for integers $j\ge\max(1,\log |S|)$. This compares powers of one matrix in the true cut norm. Taking products of independent traces would lose the factor $|S|$ at each step.

With the additional projection onto **fine** $|k|_\infty\le\eta$ and $1-r\le\eta$, the same inverse moment on unit vectors is at most the right side of (SC33.2) divided by $c_0$. To see this, extend the site coefficients by zero off $S$, use the unitary spatial Fourier transform and sum the diagonal bounds. In particular the response of the fine constant component inside the normalized unfiltered subspace is bounded even in arbitrarily large finite boxes for those windows. If one renormalizes again after removing all other Fourier components, this argument could lose a small denominator.

## 3. An exact test at every coupling

There is a different result for general slice fields. Fix $\beta\ge1$ and a finite spatial torus with all periods at least four. In this section $X_t$ again denotes the entire spatial slice in the actual stationary chain. Use the Markov transfer on the full slice space, which on gauge-invariant vectors is the usual transfer in stationary coordinates. The gauge projection permits a kernel on the other vectors. For a real smooth tangent field $a(X_t)$ on the product of spatial links use invariant frame coordinates, and put
$$
 S_t=\lambda^{-1}\sum_i X_{t,i}^* a_i(X_t),\quad
 B_a=\mathbb E[S_t\mid X_t],\quad
 \mathcal D(a)=\mathbb E[|a|^2+\beta^{-1}|\nabla a|_{\rm HS}^2] .
$$
The $X_{t,i}$ in the sum are the invariant derivatives of the spatial links at that time, and the adjoint here is in the full Wilson law, as in DA33.2. In particular $S_t$ involves the two adjoining slabs. Define
$$
 \mathcal B(a)=\mathbb E S_0^2-2\mathbb E S_0 S_1 .
$$
By Haar integration by parts $\mathbb E S_0=0$ and $\mathbb E S_0 S_l=0$ for $|l|>1$. Indeed there is no differentiated link in the other argument. These are identities on ordinary circles with room for the supports and then on the cylinder. Thus $0\le\mathcal B(a)\le C\mathcal D(a)$ by the variance per site of alternating sums, Cauchy and (DA33.2). The exact estimates are
$$
 \beta^{-1}|\mathbb E[a\cdot\nabla f]|^2
     \le \mathcal B(a)\left\langle f,
             \frac{1-\mathcal R}{1+\mathcal R} f\right\rangle,
 \qquad
 \left\langle B_a,\frac{1+\mathcal R}{1-\mathcal R} B_a\right\rangle
     \le \mathcal B(a).                                         \tag{SC33.8}
$$
These hold for every smooth real slice $f$. Fractions are spectral on the centered space. A constant can be subtracted from $f$.

Indeed the covariance of $m^{-1/2}\sum_{t=1}^m(-1)^t S_t$ with the identically weighted sum of $f(X_t)$ is exactly $\langle B_a,f\rangle=\lambda^{-1}\mathbb E[a\cdot\nabla f]$, since all different-time terms are zero. The first variance tends to $\mathcal B(a)$. The second tends to the integral of $1+2\sum_{l\ge1}(-r)^l=(1-r)/(1+r)$ against the spectral measure of $f$, by the stationary Markov property and fixed-cutoff Perron separation. Apply Cauchy. The second inequality follows by duality and density of smooth functions, with bounded inverse at each fixed cutoff. This is a covariance calculation in **one** time series. Independent trajectories for the two factors would give zero. Neither the score nor the multiplier needs a pointwise conditioning bound.

A consequence with no loss from the spatial volume or any zero momentum is the following. Let $\mathcal P$ be all spatial elementary faces counted once and set
$$
 f=\sum_{p\in\mathcal P} z_p(B_p-\mathbb E B_p).
$$
These are on the slice itself. Under the elementary inputs of [DC23](curvature23-direct.md) at sufficiently large $\beta$,
$$
 \langle f,(1-\mathcal R) f\rangle
 \ \ge\ \left\langle f,\frac{1-\mathcal R}{1+\mathcal R} f\right\rangle
 \ \ge\ c\sum_p |z_p|^2 .                                       \tag{SC33.9}
$$
To verify this, the spatial gradient and its matrix of derivatives satisfy
$$
 c\beta\sum_p |z_p|^2\le \mathbb E|\nabla f|^2
 \le C\beta\sum_p |z_p|^2,\qquad
 |\nabla(\nabla f)|_{\rm HS}^2\le C\beta^2\sum_p |z_p|^2.
$$
For the two uppers use bounded incidence, H17.3 on the first derivatives and bounded second derivatives of each unscaled action. For the lower, the derivative at a fixed spatial edge is the sum of the neighboring imaginary plaquette vectors in the frame of that link, with signs or orientations absorbed into the vectors and factor $\beta$. For any one incident spatial plaquette, condition all links in the full field except the opposite parallel edge. The other incident terms are then fixed. The selected imaginary quaternion is the three-coordinate projection of an orthogonal image of that randomized link. In the one-link density $\exp(t v\cdot U)$ with $0\le t\le6\beta$ the transverse three directions have covariance at least $c/(1+t)$ by the elementary integral in DC23. The projection retains at least two directions by the dimension count in four real coordinates. This lower bounds the squared norm in expectation by $c\beta |z_p|^2$ at the chosen edge. Average over its bounded list of incident faces and sum links. Apply (SC33.8) to $a=\nabla f$ and use $\mathcal B(a)\le C\mathcal D(a)$, then split complex coefficients into real and imaginary parts. This proves (SC33.9). It improves the **raw** ordinary covariance floor of DC23 to a floor on a genuine transfer loss at one step. It does not upper bound $\|f\|^2$ by the coefficient norm, and even a positive loss of a fixed fraction would not exclude a low-energy component.

## 4. Failure tests, sources and remaining work

The estimates price different signals. For a scalar Gaussian chain with variance one and correlation $r$ per step, normalized transfer on the first chaos has eigenvalue $r$. The full unscaled additive score is $S_t=((1+r^2)X_t-rX_{t-1}-rX_{t+1})/(1-r^2)$, in units with unit derivative normalization. Its cut mean is $X_t$ and its alternating variance is $(1+r)/(1-r)$, giving equality in (SC33.8). The cost diverges for this observable as $r\uparrow1$. With natural crossing coefficient held fixed at one, the stationary variance is $r/(1-r^2)$ and the unnormalized coordinate itself has transfer loss $r/(1+r)$ while its normalized loss vanishes. This tests the denominator in (SC33.9).

Even (SC33.7) permits a spectral probability with density $2E$ on $(0,1)$, since $1/(1-e^{-E})\le1+1/E$. It also permits an arbitrarily small atom of weight $o(y)$ at a soft energy $y\downarrow0$ in a family. The massless Gaussian curvature has the leading covariance of DA33. A separate sector can be orthogonal to all these tests. Neither the exceptional set in (SC33.3) nor the control of the full vacuum complement on a matched limit has been resolved. Next seek an upper estimate on the **normalized** inverse moment of the isolated fine constant and a comparison on the full low-energy space. In (SC33.8) a genuine obstruction is the derivative cost of a state-dependent vector field. Using $a=\nabla f$ for an unknown slow eigenfunction requires an upper estimate for its Hessian relative to its gradient. The elementary action calculation does not supply that.

The lead used OpenAI GPT-6.3 Astra at max. Same-family work without independent or formal verification. Prior checks in the research notes included [A9](action9.md), [S18](coarse18.md), [M19](match19.md), [DC23](curvature23-direct.md), [KT28](kinetic28.md), [O15](odd15.md), [J31](jet31.md), and the common tensor and period readings in [SP33 §9](symmetric33.md). The additional steps compared with those arguments are the stationary inverse-moment comparison with a true separated-site denominator, and use of a tangent field at the common alternating temporal frequency. All assumptions on unseeded Wilson inputs for §1 and §2 are inherited from DA33. The adjoint and alternating identities in §3 use only the normalized smooth finite-volume dynamics and stationarity, with elementary moments added for the plaquette estimates.

The [finite diagnostics](scalar33.py) check the positive inverse-moment kernel, the window and alias qualifications, alternating normalization, and the gapless control. Run `python3 -E scalar33.py` here. No proof or continuum verification is implied.
