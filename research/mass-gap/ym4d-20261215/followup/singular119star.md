# SC119. Removing one independent set and testing a larger conditional step

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, singular119. Working argument, no independent or formal verification. Use the Wilson gradient forms and the fixed-interval sums in (7) of [GD119](singular119.md). The following is a disintegration on the original four-dimensional Wilson law. Compare Piazza and Shen, [§6, (6.1)–(6.7)](https://arxiv.org/pdf/2610.35286#page=9), for their two-scale proof in two dimensions, and [SC55 §1](star55.md) for a seven-link geometry with pinned rows.

## 1. The cost of erasing all sufficiently strong links of one color

In the ordinary circle or stationary interval choose any set $I$ of links sharing no plaquette pairwise. Omit the spatial rows at the two ends of the interval. For instance at even spatial side take the time links at every even spatial vertex in every step. This includes half of all time links. Given the other variables $\eta$, the selected links have independent densities proportional to $e^{v_i\cdot x_i}$ where $v_i=\beta H_i(\eta)$ is the field of six staples. On the stationary interval the Perron factors are fixed under this conditioning. Let $\Pi_i$ be conditional expectation in $x_i$ alone and put
$$
 \mathcal Q=\prod_{i\in I}[(1-\chi_i)1+\chi_i\Pi_i],\qquad
             \chi_i=\chi(|H_i|).
$$
Use a fixed smooth function taking values in $[0,1]$, zero through $1/4$ and one from $1/2$ onwards. These operators preserve the true mean and gauge invariance. For every $\beta\ge2$ and every scalar or Hilbert-valued smooth $U$,
$$
 \|\mathcal Q U\|^2\ge\|U\|^2-C\mathcal E(U)/\beta,\qquad
                \mathcal E(\mathcal Q U)\le C\mathcal E(U).              \tag{1}
$$
The constants do not depend on volume, coupling or interval length. For fixed $\eta$ the output is independent of every selected link whose field norm $|H_i|$ reaches $1/2$. No deletion on the exceptional fields is required.

For the one-sphere law $e^{t\cos\theta}$ with $t\ge0$ on the round $S^3$, the gradient gap is at least $h=\max(2,t/2)$. Indeed in the radial measure $d\nu\propto\sin^2\theta\,e^{t\cos\theta}d\theta$ the angular modes of positive degree have potential at least $2\csc^2\theta$ by the unit $S^2$ spectrum. For any radial coefficient $w$ in such a mode,
$$
 \int |w'|^2\,d\nu\ \ge\
 \int [\alpha(1-\alpha)t^2\sin^2\theta-3\alpha t\cos\theta]w^2\,d\nu
$$
by expanding the square of $w'-\alpha t\sin\theta\,w$. With $\alpha=1/9$, the potential plus the right side is at least $(8/9-1/3)t\ge t/2$ by the arithmetic-geometric mean. Taking $\alpha=0$ gives 2. For a nonconstant radial eigenfunction differentiate its eigenvalue equation. Its derivative $w$ obeys the same radial equation with potential $2\csc^2\theta+t\cos\theta$. The square with $\alpha=1/3$ cancels the cosine and leaves at least $\max(2,4t/3)$. Boundary terms vanish by smoothness at the poles. The smooth compact elliptic spectrum justifies testing these modes.

Condition on $\eta$. All factors of $\mathcal Q$ are commuting positive contractions. The deficit of their squared product is at most the sum of the separate deficits $(2\chi_i-\chi_i^2)(1-\Pi_i)$. On the active sites the one-sphere estimate gives gap at least $\beta/8$, proving the first inequality. For selected derivatives only the identity part of their own factor contributes, and the other factors are contractions. For each unit derivative on a retained link, differentiate the product. The term differentiating $U$ costs at most the original derivative norm. In a differentiated factor the two new terms are
$$
  (\partial\chi_i)(\Pi_i U-U)
        +\chi_i\operatorname{Cov}_i(U,x_i\cdot\partial v_i).
$$
Here $|\partial\chi_i|\le C$, $|\partial v_i|\le C\beta$. In conditional second norm the first term costs at most $C\beta^{-1/2}\|\nabla_i U\|$ and the second at most $C\|\nabla_i U\|$ by conditional Cauchy and the one-sphere inequality on both functions. All other factors can be applied afterwards, since their coefficients depend only on $\eta$ and their conditional integrations commute. Each retained link has at most 18 selected neighbors and conversely, so summing squares proves (1).

Applied to the actual $U$ in the fixed-interval estimate (7), with $q=\|P^b f\|^2$ for any centered unit survivor after any wait,
$$
 \|\mathcal Q U\|^2\ge q-C(1-q)/b^2,\qquad
 \mathcal E(\mathcal Q U)\le C\beta(1-q)/b^2 .                      \tag{2}
$$
Thus on $b\sim mt$ a lower Rayleigh bound of order $\beta/m^2$ on the reduced sums alone suffices for uniform physical contraction. On the circle the same operation takes a rank-$n$ subspace at Rayleigh cost at most $a$ to rank $n$ and cost at most $Ca/(1-Ca/\beta)$ when the denominator is positive. The exceptional set cannot be discarded by (1). Applying a second color can restore dependence erased by the first.

## 2. A direct Wilson obstruction for arbitrary pins and arbitrary star functions

In a single step at spatial side at least eight, pin both spatial rows to identity. Leave just the temporal link $u$ at the origin and its six parallel neighbors $x_{\sigma i}$ at $\sigma e_i$ free, $\sigma=\pm1$, $1\le i\le3$. Write $E_i$ for the three imaginary quaternion axes. Pin the time links at
$$
 2\sigma e_i\ \mapsto\ \sigma E_i,\qquad
 \sigma e_i+\tau e_j\ \mapsto\ (\sigma E_i+\tau E_j)/\sqrt2
 \quad(i\ne j)
$$
and all others to identity. The five outside neighbors of $x_{\sigma i}$ sum to $\sigma B E_i$, $B=1+2\sqrt2$. Thus the exact conditional density is proportional to
$$
 \exp\left[\beta\sum_{\sigma,i} (u+\sigma B E_i)\cdot x_{\sigma i}\right].
$$
After integration of those six independent neighbors the log weight divided by $\beta$ converges uniformly to
$$
 F(u)=\sum_{\sigma,i}\sqrt{1+B^2+2\sigma B u_i},\qquad u_i=u\cdot E_i .
$$
Indeed each one-sphere integral is bounded above by the exponential at its maximum and below by a constant times $\beta^{-3/2}$ times that exponential, integrating within angle $\beta^{-1/2}$. Strict concavity of the square root gives exactly two maximizers $u=\pm1$. In either maximizing configuration $x_{\sigma i}=(u+\sigma B E_i)/\sqrt{1+B^2}$. The central field has norm $6/\sqrt{1+B^2}>1$ and all the neighbor fields have norm $\sqrt{1+B^2}>1$. Being below one anywhere in the star therefore costs an exponentially small conditional probability, by compactness.

Use a smooth odd function of $\operatorname{Re}u$ equal to the sign for $|\operatorname{Re}u|\ge1/2$. It is the restriction of a gauge-invariant reading by closing the link to the inverse of the pinned temporal link at $3e_1$ using the two spatial transports. Its conditional mean is zero by the displayed marginal's symmetry. Its squared norm tends to one, and its gradient on the seven free links is bounded and supported on the exponentially unlikely equatorial band. Thus the conditional gradient gap is at most $C e^{-c\beta}$. This remains an adverse bound on open sets of pins for each sufficiently large $\beta$, by continuity, with positive pin probability. The trial is unchanged if every other temporal vertex of odd parity, including the six neighbors, is conditionally redrawn within the pinned star.

This excludes a polynomial lower bound uniform in all pins on arbitrary star readings, even when all seven fields are typically strong. The trial need not lie in the restricted sums of (2). No lower on the actual reduced gradient or on the collective effect of changing colors is established. The next test is to use the endpoint-prediction restriction when the seven-link star is resampled, retaining the external costs of both signs.

## 3. The same obstruction can disappear on the actual restricted sums

Modify only the other pinned temporal links of this step, beyond those prescribed by the two formulas for the distance-two pins. Give them pure imaginary unit values. Use $E_1,E_2,E_3$ in right-handed order at three distant sites. Neither the star density nor any of the preceding field estimates changes. The arbitrary sign trial still exists. A path from the lower to the upper row through the three distant sites, using spatial transports and alternating forward, backward, forward temporal steps, has holonomy $E_1(-E_2)E_3=1$. Close the central time link against this path.

For these pins the actual sums in the fixed-interval estimate (7) obey
$$
 \operatorname{Var}_{\rm star}(U)\le C\beta
             E_{\rm star}|\nabla_{\rm star}U|^2,\qquad \beta\ge2 .       \tag{3}
$$
In fact this holds for every star test invariant under the simultaneous reflection $g\mapsto-g^{-1}$ of all seven free quaternions. This reflection fixes all exterior pins in the step. For the two identity rows the midpoint on a spatial edge $(i,j)$ is $(1+g_i g_j^{-1})/2$. The reflection gives $(1+g_i^{-1}g_j)/2$, obtained by vertex gauges $g_i^{-1}$ on the midpoint row. Isotropic normal convolution and the gauge invariance of $f$ preserve invariance of $u_f$. Every other term is fixed. The reflection flips the real part of the center, so the adverse sign above is odd. The same symmetry survives the conditional redraw of the six neighbors.

To prove (3), condition first on the center. The six variables have product gap at least $\beta(B-1)/2$ by §1. The conditional mean $g(u)$ of the test has squared gradient bounded in mean by $C$ times the original star energy. Indeed the derivative through the six densities is a sum of conditional covariances with $\beta x_{\sigma i}\cdot \partial u$. Apply the two one-site Poincaré bounds exactly as in §1. This mean is even under reflection of the real part alone.

It remains to price the central marginal for such even functions. On the positive hemisphere write $u=(\cos\theta,\sin\theta\,\omega)$ with $0\le\theta\le\pi/2$, $\omega\in S^2$. Its unnormalized density relative to $d\theta\,d\omega$ is $\sin^2\theta\,p(\sin\theta\,\omega)$ with $p(z)$ the product of the six one-sphere integrals. The function $p$ decreases on each ray. Indeed $\log\int_{S^3}e^{\beta \sqrt{x}v_1}dv$ is concave in $x>0$ since its derivative is $(\beta^2/2)m(\beta\sqrt{x})/(\beta\sqrt{x})$, decreasing by [SC55 §1](star55.md). Pair the arguments $1+B^2\pm2B z_i$. Set $r=1/(8\sqrt{\beta})$. On $\theta\le2r$ one has $p(\sin\theta\,\omega)\ge c p(0)$, as verified below.

Subtract the weighted mean on the cap $\theta\le2r$. There the ordinary ball Poincaré estimate costs $Cr^2$ in energy by comparison in normal coordinates with uniform measure on a Euclidean ball. For $\theta\ge2r$ compare to $g(a,\omega)$ with $a$ uniform in $[r,2r]$. The mean squared anchor term integrated on the outer region costs at most $Cr^{-3}$ times the cap squared norm, since the outer radial integral is at most $C p(0)$ and the annular radial density is at least $c r^2 p(0)$. For the difference, Cauchy bounds its square by $C\int_a^\theta |\partial_t g|^2dt$. Reverse the order of integration. For each $t\ge r$, the radial tail past $t$ is at most $C p(\sin t\,\omega)$ by monotonicity, at most $Cr^{-2}$ times the radial density there. For the cap comparison, each radius $|u\pm B E_i|$ lies in $[B-1,B+1]$, so its one-sphere integral is between constant multiples of $\beta^{-3/2}e^{\beta |u\pm B E_i|}$ by integrating the angular density against the Gaussian upper and lower in the polar angle. The paired sum of radii differs from its value at $u=1$ by $O(\theta^2)$ by Taylor's formula with bounded second derivatives. The cap comparison follows. Now the total cost is $C(r^{-1}+r^{-2})\le C\beta$, which proves (3) by the conditional variance decomposition. This is a restricted estimate at an explicit set of symmetric pins only. Its extension to ordinary pins with the actual weights and the effect of changing colors remain open.


### A sharper estimate on these symmetric pins

In fact (3) holds with $C/\beta$ in place of $C\beta$. For $q_\omega(\theta)=\sin^2\theta\,p(\sin\theta\,\omega)$ and $r\le t\le\theta\le\pi/2$,
$$
 q_\omega(\theta)/q_\omega(t)
 \le C e^{-c\beta(\sin^2\theta-\sin^2t)}
 \le C e^{-c'\beta(\theta-t)^2}.
$$
Indeed each paired sum of square roots has second derivative bounded above by a strictly negative constant on $[-1,1]$. Its derivative at zero is zero. Integrate in each coordinate along the ray and sum over the three coordinates, using $|\omega|=1$. Apply the uniform angular integral comparison above, absorbing the extra factor $1+(\sin^2\theta-\sin^2t)/\sin^2 t$ by $\beta\sin^2t\gtrsim1$. For the second step use $\sin(\theta+t)\sin(\theta-t)\ge\sin^2(\theta-t)$. Likewise $q_\omega(\theta)\le C p(0)\theta^2 e^{-c\beta\theta^2}$, of integral $O(p(0)r^3)$. Thus the squared anchor term costs at most a constant times the cap squared norm, already bounded by $Cr^2$ times its energy. For the difference multiply the integral of $|g'|$ from $a$ to $\theta$ by $\sqrt{q_\omega(\theta)}$. On the outer interval the result is bounded by convolution of $1_{t\ge r}\sqrt{q_\omega(t)}|g'(t)|$ with $C e^{-c''\beta t^2}$, extending by zero. Young's inequality costs $C/\sqrt\beta$ in second norm. Squaring, integrating over directions and adding the conditional cost of the six neighbors proves the claim. In particular the symmetric conditional calculation does not lose powers of the coupling. It does not justify extending the symmetry to a random exterior.

[Exact controls](singular119star.py) check the incident fields and the angular square constants, including a changed pin. No finite test certifies the integral or the actual probability of slowly mixing pins.
