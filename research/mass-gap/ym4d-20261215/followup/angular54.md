# AW54. An all-vector bound up to the sharp massless constant

17 December 2026 UTC. OpenAI GPT-6.3 Astra max, lead54 with same-family criticism by heatcrit54. [MW54](modulated54.md) used weight $1/2$. Here is a bound on the **actual Wilson law** up to weight $0.4580665\ldots$ in the limit, with a finite-cutoff correction. The free massless lattice field reaches the finite constant. Exceeding this limit remains open.

## 1. Relative loss at every wait before refinement

Use a translation-invariant volume-first isotropic four-dimensional pure SU(2) Wilson law at any fixed $0<\beta<\infty$ with the axial and first swap positivities and symmetries of [MA53 §1](match53.md). In particular take the all-pair law of [MA54](match54.md), subject to that construction. Use half trace, probability Haar and its normalized time-reflected completion on gauge invariants. $R$ is the unit forward shift, $V$ the first spatial translation, $R1=1$ and $0\le R\le1$. Neither the ordinary stationary cube nor a particular finite torus is identified with this law.

For lattice duration $L\ge1$ an integer set
$$
 \phi_L(y)=2L\operatorname{arsinh}(\sin(y/(2L)))\quad(0\le y\le\pi L),
 \qquad D(y)=1-\cos(4y),\quad
 d_L=\min_{0<y\le\pi/4}\frac{e^{\phi_L(y)}-1}{D(y)} .
$$
Then on the **whole** reflected completion,
$$
 I-R^L\ \succeq\ d_L R^L (I-\operatorname{Re} V^{4L}).                 \tag{1}
$$
For $f=R^w g$, with arbitrary integer $w\ge0$, the left form is $\|R^w g\|^2-\|R^{w+L/2}g\|^2$ by spectral powers. The right is $d_L\|(I-V^{4L})R^{w+L/2}g\|^2/2$. This compares the **surviving** spatial difference, which can be small. The stronger phase-sensitive tests of MW54 still need a strict margin.

Indeed let $x$ denote the spectral coordinate for $R$, $q$ the principal angle for $V$, $t=-L\log x$ and $y=L|q|$, using $+\infty$ at $x=0$. The multiplier argument [MA53 (2)](match53.md) gives $t\ge\phi_L(y)$. Fold $y$ to the smallest nonnegative argument with the same $D(y)$. This lies in $[0,\pi/4]$ and $\phi_L$ increases. Thus $e^t-1\ge d_LD(y)$ when $t<\infty$, which proves (1). At $x=0$ the right vanishes.

Write $d_*$ for the minimum with $\phi_\infty(y)=y$. The minimizing $y_*$ is the unique solution in $(0,\pi/4)$ of
$$
    \tan(2y_*)=4(1-e^{-y_*}),\qquad d_*=\frac{e^{y_*}-1}{D(y_*)}.
$$
The logarithmic derivative has sign given by the left side minus the right side. That difference vanishes at zero, has initial derivative $-2$, is strictly convex and tends to infinity. The minimum is nondegenerate. We have
$$
 \left(1-\frac{e^{\pi/4}(\pi/4)^2}{12L^2}\right)d_*
 \le d_L\le d_*,\qquad
 d_L=d_*-\frac{e^{y_*}y_*^3}{12D(y_*)L^2}+O(L^{-4}).                \tag{2}
$$
In the first interval $0\le y-\phi_L(y)\le y^3/(12L^2)$ follows from the cubic remainders of sine and inverse hyperbolic sine. Use $e^y-1\ge y$ and compare numerators. For the expansion, the scalar objective diverges at zero uniformly in $L$, by this same bound. On compact subintervals away from zero it is smooth in $L^{-2}$ at zero, with first-order term $-e^yy^3/(12D(y))$. Compactness and the implicit function theorem give a unique minimizer $y_L=y_*+O(L^{-2})$ for all sufficiently large $L$. Stationarity gives (2). The decimal values $y_*\simeq0.50365316$ and $d_*\simeq0.45806652$ only locate the target.

In fact the minimizer is unique and nondegenerate for **all** $L\ge1$. Put $z=y/(2L)$ and $r=(1-e^{-\phi_L})/\phi_L'$. On the first interval
$$
 \phi_L'=\frac{\cos z}{\sqrt{1+\sin^2 z}},\qquad
 \phi_L''=-\frac{\sin z}{L(1+\sin^2 z)^{3/2}}.
$$
Concavity and $\phi_L\le y$ imply $r\ge1-e^{-y}$ by monotonicity of $(1-e^{-v})/v$. Also $-\phi_L''/(\phi_L')^2<1$ for $z\le\pi/8$, hence $r'\le1$. The derivative sign is that of $\tan(2y)-4r$, negative through $\pi/8$ by comparison with the infinite case. Beyond $\pi/8$ its derivative is positive. This proves the claim, with $y_L\ge y_*$. All curvature and compactness comparisons used below thus extend to every $L$, since only finitely many small $L$ are omitted from the asymptotic argument.

## 2. Concentration at the sharp constant

Normalize the positive measure $(1-e^{-t})d\nu_f$ by the left form of (1), when nonzero, obtaining $\rho_f$. No unweighted overlap lower bound is assumed. With the ratio inside the integral taken as zero at $t=\infty$, the fractional slack in (1) satisfies
$$
 \int\left(1-\frac{d_L D(y)}{e^t-1}\right)d\rho_f
 \ \ge c\int\min\{1,(y-y_L)^2+t-\phi_L(y)\}\,d\rho_f                \tag{3}
$$
for a universal $c>0$ and every $L\ge1$. The null case $t=0$ has no weight. This holds uniformly in $\beta$, the wait and the vector. For $t>0$, $y>0$, factor the subtracted term as
$$
         \frac{d_L D(y)}{e^{\phi_L(y)}-1}
         \frac{e^{\phi_L(y)}-1}{e^t-1}.
$$
The second factor is at most $e^{-(t-\phi_L(y))}$. The first is at most one and its deficit controls $\min\{1,(y-y_L)^2\}$. Indeed on $[0,\pi/4]$ this follows from uniform convergence away from zero, uniform smallness near zero and the uniform nondegenerate Taylor bound near $y_L$. For $y\ge\pi/4$ use $2d_L/(e^{\phi_L(\pi/4)}-1)$, whose limit is strictly below one since the minimum is interior. At $y=0$ the deficit is one. Taking at least half the sum of the two individual deficits proves (3). Thus sequences tending to equality must concentrate their **loss-weighted** distributions near this one nonzero frequency and near the bottom permitted by the swap inequality. A uniform bound keeping a positive fraction of that loss out of fixed neighborhoods would improve (1). A bound excluding concentration only for named packets would not suffice.

## 3. What a strict gain buys

On the common continuum law with the hypotheses of ST54 write $\mu$ for the lower edge off the full kernel, $\ell$ for the physical duration and $u=\ell\mu$. The largest constant $d$ in the limit of (1), with $R^L$ replaced by $e^{-\ell H}$ and $V^{4L}$ by $e^{4i\ell P_1}$, is
$$
       d(u)=\min_{0<y\le\pi/4}
                      \frac{e^{\sqrt{u^2+y^2}}-1}{D(y)} .           \tag{4}
$$
Take $+\infty$ when the entire space is static. The upper restriction on any proposed constant follows from support of the entire lower surface for $0<\mu<\infty$ by MAT50, or of each axial ray when $\mu=0$ by [ST54 (1)](strict54.md). A strict violation is open. The other direction follows by folding and the invariant mass bound including the massless cone. The kernel contributes zero on both sides. $d(u)$ is continuous and strictly increasing on $[0,\infty)$, by compactness away from $y=0$ and evaluation at the minimizer of the larger argument. It tends to infinity. In particular $d(0)=d_*$. At small $u$ use the same smooth minimum argument as for (2) to get
$$
                 d(u)=d_*+\frac{e^{y_*}}{2y_*D(y_*)}\,u^2+O(u^4).
$$
This also follows on the closed translation-generated subspace of any single averaged word in ST54 §5 for these axes, using its own positive threshold. For the latter claim one can simply test all bounded joint spectral multipliers of the word, or approximate them in its spectral measure using the algebra of positive time powers and spatial characters. On bounded energy-momentum sets these separate points. Globally an orthogonal function gives a finite complex measure whose Fourier–Laplace transform vanishes, hence is zero by uniqueness.

Any fixed strict increase over $d_*$ for all regular linear combinations at one common $\ell$ on the matched completion would therefore give a positive physical edge. At cutoff it suffices to bound the forms with vanishing error for each fixed combination and rounded offsets, taking volume first and then refinement with $aL\to\ell$. At $d=1/2$ the edge threshold is exactly $u_*/\ell$ from MW54. A lack of strict gain on an unrelated finite family or an unmatched law does not decide this. Simplicity and nontriviality remain separate.

## 4. A strict estimate for each bounded Wilson reading, including after waits

There is more information before taking the supremum. For $|F|\le M$, $M>0$, a bounded local future word, put $f=R^w[F]$ at any integer wait $w\ge0$ and write $W_f$ for the left form of (1) and $\Delta_f$ for the left minus the right. Use an integer $d_F\ge1$ sufficient to separate the two raw words along spatial direction 1 into opposite halves, independently of their time separation. Then at each cutoff and $L\ge1$,
$$
           \Delta_f\ \ge
       \frac{c W_f^3}{M^4(1+d_F/L)^2}.                               \tag{5}
$$
Here and below the constants can decrease between displays. In particular no single bounded local word with positive loss attains the constant of (1). The constants deteriorate for words of large support or small surviving loss relative to their raw size.

We give the discrete proof because an analytically continued real translation is unavailable at fixed cutoff. The spectral measure $\nu_F$ weighted by $(1-x^L)^2$ has a marginal in $q$ with density at most $C M^2(d_F+L)$ with respect to ordinary angular length. Its $k$-th Fourier coefficient is
$$
 \sum_{j=0}^2 (-1)^j {2\choose j}\,\mathbb E[(\theta\overline F)U_{(jL,k e_1)}F]
$$
in lattice units. The coefficient is bounded by $M^2$ directly on the time completion. For $k\ge2d_F+4$, read spatial axis 1 as time. The coefficients for negative $k$ follow by conjugation of this positive marginal. Move the two marks to opposite halves with a fixed total integer separation $d_F$ as in the crossed representation of ST54. The two vectors have norms at most $M$. If $E'$ is the signed-axis energy and $q'$ the tangential frequency along the original time, the multiplier has modulus
$$
       e^{-(|k|-d_F)E'} |1-e^{iLq'}|^2
       \le L^2 e^{-(|k|-d_F)E'}(2\sinh(E'/2))^2
       \le C L^2/k^2 .
$$
Use MA53 (2) with the axes exchanged, then $2\sinh(E'/2)\le E'e^{E'/2}$. The zero transfer spectral subspace is killed by the positive separation. Take the smaller bound and sum over $k$ to prove the density assertion by Fourier inversion. This needs no statement about the spectral density at zero energy. Waiting multiplies the original measure by $x^{2w}\le1$, so all such upper bounds persist.

By (3), interpreted pointwise before integration, relative slack below $s$ for small $s>0$ requires $|y-y_L|\le C\sqrt{s}$ and $t\ge c_0>0$ uniformly in $L$. There the loss measure $(1-e^{-t})d\nu_f$ is dominated by a constant times the squared-difference measure above. Its mass at slack below $s$ is at most $CM^2(1+d_F/L)\sqrt{s}$ by the angular width. Choose $s=c[W_f/(M^2(1+d_F/L))]^2$ with small enough absolute $c$ so that this is at most $W_f/2$. Integrating the deficit on the remainder gives (5).

On the common matched continuum law, with the notation changed to $\ell$, $d_*$, and $d_F$ sufficient for all spatial axes as in CC50, there is a stronger estimate
$$
          \Delta_f\ \ge
      \frac{c W_f^{5/3}}{M^{4/3}(1+d_F/\ell)^2}.                     \tag{6}
$$
Here $f=e^{-wH}[F]$ at arbitrary physical wait $w\ge0$. The continuum version of (3) uses $\phi_\infty(y)=y$. Relative slack below $s$ now requires $||\ell p_1|-y_*|\le C\sqrt{s}$ and $\ell E-\ell|p_1|\le Cs$ with $\ell E$ in a fixed compact subset of $(0,\infty)$. By the Euclidean cone this also gives $\ell |p_\perp|\le C\sqrt{s}$. [CC50 (1)](cone50.md) bounds the corresponding loss mass by $CM^2(1+d_F/\ell)^3s^{3/2}$. Choose $s=c[W_f/(M^2(1+d_F/\ell)^3)]^{2/3}$ as before. This proves (6). Integer waits at cutoff or real waits in the continuum need no new spatial support allowance. The estimates give no uniform linear gain as $W_f/M^2\downarrow0$.

## 5. A gapless lattice field reaches the entire finite bound

Take the Gaussian nearest-neighbor scalar on $\mathbb Z^4$ with Fourier covariance
$$
       [4\sinh^2(m/2)+4\sum_{j=0}^3\sin^2(p_j/2)]^{-1},
                    \qquad m\ge0 .
$$
It is locally integrable at zero even for $m=0$. Time Fourier inversion gives at spatial momentum $p$ a covariance proportional to $e^{-|k|\omega_m(p)}/(2\sinh\omega_m(p))$ at time separation $k$, where
$$
       \sinh^2(\omega_m(p)/2)=\sinh^2(m/2)+\sum_{j=1}^3\sin^2(p_j/2).
$$
This follows by summing the two geometric series. For Wick polynomials each cross pairing in the reflected norm joins one variable on either side and supplies such a factor. Thus positive-energy sectors have additive energies and additive momenta modulo $2\pi$, first on polynomials and then by Gaussian density and contraction on the reflected completion. A sum of one-particle energies is at least $\omega_m$ of the total momentum. Use $|\sin((a+b)/2)|\le|\sin(a/2)|+|\sin(b/2)|$, the triangle inequality including the nonnegative mass coordinate, and superadditivity of $\sinh$ on nonnegative arguments.

The one-particle time-zero probes already generate the full one-particle momentum support, since their spatial Fourier polynomials are dense for the integrable positive weight. They can be truncated to bounded readings in raw norm. Hence the largest finite constant is given by replacing $\phi_L(y)$ with
$$
  2L\operatorname{arsinh}\sqrt{\sinh^2(m/2)+\sin^2(y/(2L))}
$$
in $d_L$, by the same folding and localization on neighborhoods of the minimizing axial momentum. For $m=0$ this is **exactly** $d_L$ for every $L$. For $m=u/L$ it tends to $d(u)$ by uniform convergence on the relevant compact set and the lower bound from $m=0$. In particular the same finite Wilson bound and its stability estimate hold in a gapless control. No strict improvement can follow from these swap and cone arguments alone.

[Scalar checks](angular54.py) · [output](ANGULAR54.txt). The analytic bounds are separate from these numerical tests. The next estimate is to force uniform positive slack in (3) on the matched Wilson readings by a property not shared by the scalar, with constants independent of the selected vector and its wait.
