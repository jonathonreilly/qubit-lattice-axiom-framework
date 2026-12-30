# GS290. A smaller barrier using the two vertex gauges and the intervening link

30 December 2026 UTC. Working refinement of [AR290 §§4–5](angular290.md) for **Perron endpoints** in the same isotropic Wilson SU(2) law. [Finite diagnostics](gauge290.py). No independent check.

## 1. Estimate

In (1) of AR290 replace $e^{2\beta}$ by $e^{13\beta/8}$, keeping an absolute polynomial in $1+\beta$. Consequently on the [UV235 §1](outside235.md) tuning with $\beta/\log m\to 11/(3\pi^2)$ the right side of (2) of AR290 becomes
$$
 m^{-1+143/(24\pi^2)+o(1)} (1-\|P^M u\|^2).                         \tag{1}
$$
This holds on every spatial cube, after every wait, for $M/m\to A>0$. The integral here is over $\beta^2\le r\le 2\beta^2$ against $dr/r$, for the single intermediate row in AR290. There is no assertion of a uniform pointwise bound at each radius. At each radius the argument of [RS290 (3)](sources290.md) permits any prescribed order of **full conditional link redraws** on that intermediate row using each link at most $N$ times. Its integrated real decorrelation costs at most $2N$ times (1). Thus $N=\lfloor m^{0.39}\rfloor$ complete sweeps have vanishing cost relative to the physical interval loss. This concerns an auxiliary row with the actual stationary endpoints, distinct from RS290's mixed observation.

## 2. Three rotations improve a supporting plane

Use the notation $b=e^{-S/2}\Omega$, $K_rQ_r=K_\beta$, $p_r\propto (K_rb)(Q_rb)$ of AR290. In particular
$$
                      b=\mathrm{const}\ e^{-S}K_\beta b
$$
by the Perron equation. Fix one link with variable $x$ and all the other links of the intermediate row. As in AR290 §5 omit the convolutions at the link and its spatial plaquette neighbors in the first factor. In the second factor now insert $K_r$ at **both endpoint stars** of the link, eleven links in all. The two changes cost fixed two-sided factors by the $5\beta$ chord log Lipschitz estimate there. The resulting unnormalized one-link density is
$$
           p(x)=e^{\beta U\cdot x}d_1(x)d_2(x),\qquad |U|\le4 .
$$
In $d_1$ the exposed inner convolution is $K_\beta b$ under integration of the remaining outer variables, with the four spatial staples already separated. In $d_2$ the eleven links have $K_\beta$ factors and the remaining ones have their $Q_r$ factors. Thus both have the Wilson crossing on both stars with the same gauge-invariant inner weight $b$. The $Q_r$ kernels off these stars need no density.

Let $y$ denote the inner link. Average independent vertex gauges $g,k^{-1}$ at its two ends on the inner row. This preserves the integral because $b$ is invariant and the incident links have Haar integration with their crossing weights explicit. At fixed remaining variables the relevant factor in each $d_i$ becomes
$$
             \exp\{\beta(x\cdot u+W)\},\qquad u=gyk.
$$
Here $W$ is a sum of separate functions of $g,y,k$. Each gauge meets five other crossings and there is no second link between these endpoints. The $y$ term is $\beta^{-1}\log b$ on the unrotated inner row. Each of the three functions has spherical Hessian at least $-5I$ by linearity of the other crossings and AR290 §4.

For a unit imaginary quaternion $T$, let $E=e^{tT}$. Use the following change, with all right sides in the original variables,
$$
 (g,y,k)\longmapsto(Eg,\ g^{-1}Eg\,y,\ (gy)^{-1}E(gy)\,k).
$$
This triangular map preserves the three Haar measures and sends $u$ to $E^3u$. Each separate coordinate follows a unit-speed geodesic. The transformed exponent divided by $\beta$ at any unit $z$ has second derivative at least $-24=-9-3\cdot5$. At $x$ the first derivative at zero averages to zero under the original $x$-tilt by invariance of the integral. Put $\delta=z-x$ and $a_i=E_x u$ using the entire tilted law in $d_i$. Jensen on the transformed integral therefore gives
$$
 \beta^{-1}\log[d_i(z)/d_i(x)]\ge
     a_i\cdot\delta+3t\,\delta\cdot(Ta_i)-12t^2 .
$$
Optimization over $t,T$ adds $c(|a_i|^2|\delta|^2-(a_i\cdot\delta)^2)$ to the linear term, with $c=3/16$, since $Ta_i$ sweeps the tangent sphere of radius $|a_i|$. The formula includes $a_i=0$.

## 3. Connecting two arbitrary heights

The added square is convex in the field. For each $x$ write $a_x=(a_1+a_2)/2$, $|a_x|\le1$, and extend a lower support from the sphere to the unit ball by
$$
 V_x(z)=(U+2a_x)\cdot(z-x)
     +2c[2|a_x|^2(1-x\cdot z)-(a_x\cdot(z-x))^2].
$$
On the sphere $\log p(z)-\log p(x)\ge\beta V_x(z)$ by §2. The extension is concave and depends on at most two linear coordinates, one in the quadratic term and one in the remaining affine part. Its sphere superlevels are path connected. Indeed the projection onto the span of those directions gives a convex superlevel inside the projected ball. Lift each line segment there with the missing length along a fixed unit direction in the orthogonal complement, and join endpoints in the fibers. The fibers are spheres of dimension at least one or singletons.

For unit $x,y$, $D=|x-y|$ and $w=(1-t)x+ty$, $0\le t\le1$, one has
$$
 -V_x(w)\le t[U\cdot(x-y)+2D]-2ct(1-t)D^2 .
$$
Indeed the same upper with $2|a_x|D$ and $2c|a_x|^2D^2$ increases up to $|a_x|=1$, since $2cD\le3/4$. The reverse upper for $-V_y(w)$ exchanges $x,y$ and $t,1-t$. For $D>0$ choose $t$ equalizing the two linear terms, clipped to $[0,1]$. If clipped outside, the larger bound is zero. Otherwise the common upper is
$$
 t(1-t)(4D-2cD^2)\le 2-2c=13/8.
$$
The coincident case needs no estimate. Lift $w$ to the sphere along a ray orthogonal to $a_x,a_y$ and nonnegative against the linear parts of both supports. Such a ray exists since the available space has dimension at least two and two closed linear half spaces through zero in that space share a ray. Neither support decreases. The lifted point and $x$ are in the same $V_x$ superlevel at $-13/8$, and likewise for $y$. These paths join $x$ to $y$ with density at least $\min(p(x),p(y))e^{-13\beta/8}$ throughout.

## 4. From paths to conditional variance

For completeness take a maximal $\epsilon=(10\beta)^{-1}$ separated net on the round sphere. The $\epsilon$-balls cover, the cardinality is $O(\epsilon^{-3})$ by disjoint half-balls, and density varies by a bounded factor on every fixed enlargement used below by the log Lipschitz bound $6\beta$. Add a maximum of $p$ as an extra center if necessary. Join each center to the maximum along the path above, and take a simple chain in the graph of balls of radius $2\epsilon$ intersecting that path, with edges between intersecting balls. All centers and their $6\epsilon$-balls have density at least a fixed multiple of the starting density times $e^{-13\beta/8}$. The true conditional density differs from the normalized $p$ by bounded factors, hence satisfies the same comparisons.

Write $m_z$ for the unweighted average of a smooth function on a radius-$\epsilon$ ball with center $z$. The squared difference of neighboring averages is at most $C\epsilon^{-1}$ times the unweighted gradient integral on the common $6\epsilon$ enlargement about the first center. This follows by comparing both to the enlarged average, using Poincaré with constant $C\epsilon^2$ and dividing by ball volume. The local inequality follows in normal coordinates by bounded metric distortion and the Euclidean ball inequality. Telescope along each chain by Cauchy and multiply by the true mass of the starting ball. Converting the gradient integrals to the weighted law cancels the starting density and costs at most $C e^{13\beta/8}$ beyond powers of $\epsilon^{-1}$. The within-ball differences to $m_z$ use the same local inequality. Summing the balls and comparing with the mean at the maximum center bounds the variance by $C(1+\beta)^C e^{13\beta/8}$ times the weighted gradient energy. Only net cardinalities and chain lengths enter the polynomial.

Apply the increasing square-root function in AR290 §5 to this conditional lower, sum once and integrate by AR290 (7). This proves the claim. The possible rare common mode in [CB290 §6](compact290.md) cautions against an inference from stationary one-link estimates without spatial information. The improvement here uses the full spatial action and the Perron equation. We have not applied the three rotations to a square root of a finite-period mixture.

**Decision.** Retain the improved exponent for full redraws, but prefer [RS290 (1)–(5)](sources290.md) when a whole physical number of sweeps is needed. The latter pays no exponential block price for a two-leg conditional return. The interacting collective estimate, matched construction, unconditional vacuum uniqueness and spectral edge are still open.
