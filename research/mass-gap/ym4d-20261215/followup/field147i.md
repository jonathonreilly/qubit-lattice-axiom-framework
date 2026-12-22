# PF147i. A power return on the same periodic cubes as the flat calculation

22 December 2026 UTC. OpenAI Codex. Working extension of [FT147i §§2–5](flat147i.md), pending independent review. [MF70](field70.md) and [SP114i](spectrum114i.md) address stationary infinite-volume laws on much wider short scalings. Here we keep the original periodic cube, control a growing delay **relatively** and use a bounded four-dimensional smearing. This also differs from the large-side hypothesis $\beta m^4/s\to0$ in [MS143i §3](signal143i.md).

## 1. A field reading and a simultaneous estimate

Use ordinary isotropic pure Wilson SU(2), probability Haar and half trace on the even four-cube $s=mL$, with integer $m$ and
$$
         \beta\ge 2s^{512},\qquad m\to\infty,\qquad L\to\infty .
$$
Take a nonnegative real smooth function $\varphi$ on $\mathbb R^4$, supported in a fixed box of radius $d$, even in time, of integral one. Use axes 1 and 2 for a spatial face, axis 4 for time. At a center $y$ define
$$
  Y_y=m^{-2}\sum_x\varphi(x/m)\operatorname{Ad}U(y,y+x)
                 \sqrt\beta\,\operatorname{Im}U_{12}(y+x),\qquad
                 F_y=\exp(-|Y_y|^2).
$$
Take the coordinate-order run from the center to each base, using inverse links for negative steps. The transporter brings the face into the center frame. Thus $F$ is gauge invariant and even under time reflection at the center. Only displacements in the support are used. For any $t\to\infty$ with $t/L\to0$, including $t\sim C\log L$,
$$
 \boxed{\displaystyle
 \operatorname{Cov}(F_0,F_{\lfloor mt\rfloor e_4})\sim
             \frac{6}{\pi^4(1+2v)^5}t^{-8},\qquad
 v=\int |\widehat\varphi(p)|^2
            \frac{p_1^2+p_2^2}{|p|^2}\,\frac{d^4p}{(2\pi)^4}.}       \tag{1}
$$
The same leading law holds at long times **after** taking the cutoff limits at each fixed separation. A positive physical spectral edge fails for any time-reflected limit retaining this buffered reading on these cubes. No issued interacting construction is identified with them.

## 2. Quantitative use of the two charts

Here $S=s$, the aspect is one, and $W=s^4$. We detail the measure comparison since (1) requires more than an $O(1)$ comparison of partition functions. Work in the coordinates of FT147i. Translate the two support boxes together away from all wraps, possible whenever their total span is less than half a side, for all sufficiently large sizes. The tree and origin are fixed for this translated experiment.

Define a positive mixture of the following Euclidean Gaussian integrals with the angle measures of the charts, normalized by their **total** integral.

1. For $r_0\le s^{-24}$ keep the four Haar variables. Use density proportional to $e^{-Q}$ in the remaining coordinates, with $Q$ from FT147i §4. Retain the constant Haar densities in the scaled charts. Thus the mixing weight includes $e^{-Q_{\min}}$. The vector $\sqrt\beta\,b+dX$ has mean the constant part of $\sqrt\beta\,b$ and covariance the projection onto the ordinary curl image, separately in each color.
2. Otherwise use as $h$ the **first** index with $|\operatorname{Im}g_h|>s^{-24}$. All estimates in FT147i §5 use only this lower bound for the chosen radius when controlling the other perpendicular coordinates. Include the Haar law of $g_h$ and the constant densities at zero perpendicular displacement for the three two-dimensional charts there, including their angle differentials and scale factors. Use the Gaussian with quadratic form $\tfrac12\|d_\theta X\|^2$ in charged coordinates and $\tfrac12\|dX\|^2$ in the parallel ones. In this mixture impose $|\sin\phi_j|\le s^{-24}$ for $j<h$. The linear face array is centered and its covariance is the projection onto the corresponding image. This follows by changing variables onto the image, using FT147i (6)–(7).

For bounded observables of modulus at most one in these coordinates, the error from replacing the true law by this mixture is $O(s^{-12})$, allowing arbitrary bounded extensions beyond chart domains. Here are the details.

* The true tail $H>s^6$ costs at most $e^{-s^6/2}P_{\beta/2}/P_\beta$ by changing the action. By FT147i (1) at both couplings the log ratio is $O(s^4)$ at these fixed sizes. For the mixture the corresponding quadratic tail past $s^6$ is also exponentially small. The centered Gaussian has $O(s^4)$ real coordinates. For the central minimum use the angular upper at half the coefficient in FT147i §4 and the lower there. In particular the mixing moments of every fixed power of $Q_{\min}$ are bounded uniformly. For the noncentral estimate one may drop the conditions $j<h$ in the upper integral, as in FT147i §5.
* On $H\le s^6$ the central chart has $\|X\|\le Cs^7$ by (4) of FT147i. Conversely $Q\le s^6$ implies $\sqrt{\beta\Delta}\le Cs^3$ by (9), so $\sqrt\beta\|b\|\le Cs^4$ since the double wraps have $s^2$ faces per pair. Thus $\|X\|\le Cs^8$ by (5). For either restriction the error in the scaled chord array is at most $Cs^{-24}\|X\|+C\|X\|^2/\sqrt\beta+C s\sqrt\beta\Delta=O(s^{-16})$. For the true restriction use (4) to bound $\Delta$ in the last term. One array has norm $O(s^3)$, hence the error in the action is $O(s^{-13})$.
* In the other chart the true restriction gives $\|X\|\le Cs^{31}$. The same bound holds on the quadratic restriction. Indeed, linearize the word inequality (4) of FT147i at the commuting background, with the root $h$ fixed. For each other root the derivative of its commutator with $g_h$ has norm $2|\sin\phi_h|\,|X_j^\perp|$, because right multiplication by $e^{w\phi_j}$ preserves the perpendicular plane and length. Thus $|X_j^\perp|\le C s^{26}\|d_\theta X\|$, using the combined curl norm. Each other edge differs to first order from its root deviation or zero by at most $Cs^2$ times this norm. Summation gives the bound. Consequently the Taylor error in the scaled array is $O(s^{62}/\sqrt\beta)$ and the error in the action is $O(s^{65}/\sqrt\beta)$. Both charts have Haar density ratios to their constant factors $1+O(s^{62}/\beta)$ on the indicated sets, using the sine Jacobians (for the two-dimensional chart use $\sin z\cos z/z$). The quadratic restrictions lie in the coordinate domains.
* For the first-index rule,
$$
 |\operatorname{Im}g_j|^2=\sin^2\phi_j+
             \cos^2\phi_j\sin^2(|X_j^\perp|/\sqrt\beta).
$$
  On either restriction a changed indicator hence requires $||\sin\phi_j|-s^{-24}|\le Cs^{31}/\sqrt\beta$. The scaled angle density, relative to (10) of FT147i times $\beta^{-3}$, is bounded by $C|\theta|^{-4}\le C s^{96}$ after Gaussian integration by (8) and §5 there. The strip therefore has negligible mass even at precision $s^{-12}$. Enlarge the earlier-angle conditions for this upper. The same density bounds hold for the true integrals restricted to the strip by the preceding Taylor comparison.
* Compare on the union of the two good sets in each chart, discarding the two tails and changed strips. The pointwise relative errors are $O(s^{-13})$. Normalizing costs at most twice the relative integral error, by the lower in FT147i §4 and the two angle uppers. This proves the claimed bound.

On the support boxes all reference edges are identity. The transport paths have length $O(m)$ and hence their adjoints differ from identity by $O(m s^{31}/\sqrt\beta)$ on the good sets. The scaled untransported chords have combined norm $O(s^3)$. The smearing weights have bounded Euclidean norm. By the preceding chord errors and Cauchy, replacing each $Y$ by its linear array reading inside the mixture costs $O(s^{-12})$ in the expectations of $F$ and the two-point products, using the global Lipschitz bound of the exponential of minus the squared norm. We do not require the full Wilson field to be close to a single flat connection in the original gauge.

## 3. Uniform finite-torus correction

In each color at zero angle, and in the complex plane at twist $\theta$, the $12,12$ entry of the covariance is sampled from
$$
                  M(p)=\frac{|e^{ip_1}-1|^2+|e^{ip_2}-1|^2}
                                   {\sum_j |e^{ip_j}-1|^2}
$$
at $p=(2\pi k+\theta)/s$ with zero assigned at the origin. This is the orthogonal projection onto exterior multiplication by the difference vector, by the exterior algebra identity. Fourier waves in wrap gauge are $s^{-2} e^{ip\cdot x}$. In the two real perpendicular coordinates the complex matrix acts by its real two-by-two representation. No factor two is applied to either real variance.

For integer $|z|_\infty\le s/2$ the twisted sum with factor $s^{-4}e^{ip\cdot z}$ differs from the infinite-lattice coefficient $K(z)$ by $O(s^{-4})$, uniformly in angle. To see this, cut off a ball of radius $O(1/s)$ about zero. Its integral and sum are both $O(s^{-4})$ by boundedness. Use smooth dyadic annuli of radii $\rho\ge 1/s$ on the remainder. After rescaling, derivatives through order six are uniformly bounded. A piece has coefficient at $y$ bounded by $C\rho^4(1+\rho |y|)^{-6}$ by integration by parts. Sampling on the shifted grid adds images $y=z+s j$, $j\ne0$, with phases of modulus one. Their summed cost per annulus is at most $C\rho^4(\rho s)^{-6}$. Sum the geometric series, treating the smooth outer piece at unit scale.

Also as $|z|\to\infty$,
$$
 K(z)=-(\partial_1^2+\partial_2^2)(4\pi^2|z|^2)^{-1}+O(|z|^{-5}).
$$
Indeed after subtracting the homogeneous symbol $(p_1^2+p_2^2)/|p|^2$ near zero the same rescaled derivative estimates gain at least one power of $\rho$. The smooth high frequency part of the homogeneous symbol contributes $O(|z|^{-6})$ off zero by integrability of sixth derivatives in the distributional Fourier identity. For the leading term integrate the Euclidean Gaussian heat kernel to transform $1/|p|^2$.

The smearing weights have absolute sum $O(m^2)$, so the error per covariance from replacing the finite projection by the infinite one is $O(L^{-4})$. The single-site variance is $v_m I_3+O(L^{-4})$ with $v_m\to v$ by Riemann sums in rescaled frequency. Indeed the rescaled transforms $m^{-4}\sum_x\varphi(x/m)e^{ip\cdot x/m}$ converge on compacts and decay faster than any fixed inverse power on $[-\pi m,\pi m]^4$ by discrete summation by parts. The same proof gives, for fixed $t$, cross covariance tending to $u(t) I_3$ with
$$
       u(t)=\int e^{ip_4 t}|\widehat\varphi(p)|^2
                   \frac{p_1^2+p_2^2}{|p|^2}\frac{d^4p}{(2\pi)^4}.
$$
For growing $t$ under (1) the coefficient estimate instead gives uniformly over the mixture
$$
 \operatorname{Cov}_{\rm component}(Y_0,Y_{\lfloor mt\rfloor e_4})
       =(\pi^{-2}+o(1))\,t^{-4} I_3+O(L^{-4}).                      \tag{2}
$$
Indeed each displacement has axial time $mt+O(m)$ and spatial displacement $O(m)$, and $m^{-4}\sum_x\varphi(x/m)\to1$. The only possible mean is the constant part of the central array. Its pointwise norm is $\sqrt{2Q_{\min}}/s^2$, so each smeared mean is $O(\sqrt{Q_{\min}}/L^2)$ with the bounded mixing moments above.

## 4. Returning to the bounded reading

At fixed time the limiting covariance of $F$ is
$$
       [(1+2v)^2-4u(t)^2]^{-3/2}-(1+2v)^{-3}.                       \tag{3}
$$
For the simultaneous assertion one must also control the mean of the mixture. Within each Gaussian component the expectation of $F$ differs from $(1+2v_m)^{-3/2}$ by $O((1+Q_{\min})L^{-4})$ by the covariance bound and evenness in the mean, taking $Q_{\min}=0$ on the other chart. Thus the covariance of component expectations costs $O(L^{-8})$.

Write $D$ for the cross covariance (2) in a component. At zero means the connected Gaussian expectation starts at quadratic order in $D$. For marginal covariances $v_m I_3+O(L^{-4})$ it is
$$
       2(1+2v_m)^{-5}\operatorname{Tr}(D D^*)+
                O(L^{-4}\|D\|^2+\|D\|^3).
$$
This follows by the determinant of the joint covariance plus identity after doubling the covariance. Equivalently differentiate the expectation in $D_{ij}$ by applying one derivative in each variable, by Gaussian integration by parts. The linear term at general means is bounded by $C\|D\|$ times the product of the two mean lengths since the averaged gradients vanish at zero. The quadratic coefficient changes by at most $C$ times the sum of those lengths. The third derivative is bounded globally by bounded derivatives of the readings, interpolating the cross covariance from zero to $D$ with the marginals fixed. After averaging, all errors are $o(t^{-8})$ by $t=o(L)$, including the original $O(s^{-12})$ comparison. This proves (1).

For clarity (3) detects positive energies directly. Move the centered reading to time $h>d$ before reflection. Its return after additional time $T$ is (3) at $2h+T$. For $t>2d$ integrating the time frequency by the kernel of $(-\partial_t^2+|p|^2)^{-1}$ gives
$$
 u(t)=\int_{\mathbb R^3} e^{-|p|t}\frac{p_1^2+p_2^2}{2|p|}
       \left|\int\varphi(x,v')e^{-|p|v'+i p\cdot x}\,d^3x\,dv'\right|^2
                              \frac{d^3p}{(2\pi)^3}.
$$
Time evenness gives the squared modulus. The measure with the buffer included is finite, atomless and positive on every sufficiently low positive interval by the unit integral of the test. Expanding (3) gives positive multiples of convolution powers of this measure of even orders starting at two, convergent also at $T=0$. The resulting nonzero vector has no static component and has weight in every $(0,\epsilon)$. This defeats a positive edge on any completion containing it. The argument identifies one gauge-invariant signal. It does not prove completeness of these readings or draw a conclusion about the interacting theory.

[Checks](field147i.py) compare finite Fourier sampling, the charged real covariance and the Gaussian expansion.
