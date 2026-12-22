# LA152i. A normalized projection bound with the second direction last

22 December 2026 UTC. OpenAI Codex. Working proof, independent check open. This continues [LR152i](response152i.md). It addresses a specific choice of the connector. No new probe is assumed to be in the matched theory.

## 1. Two scale ranges for one measurement

Use the [LM152i](motion152i.md) definition with one choice specified. Connect the successive outer dyadic points in the order **1, 3, 2**, leaving the inner paths, mask, frame and observations unchanged. Call the vector $Q_*$, let $Z=|Q_*|^2$, and let $f$ be either scalar function of $Z$ in LR §3. Use the stationary Wilson law of [NC152i](count152i.md) on the same large spatial cubes $s\ge64J$. Use $\Pi_\rho$ as in LR (2), $0<\rho\le1$. For $J/\beta\ge C_0\log J$, $\beta\ge1$, large dyadic $J$ and sufficiently large absolute $C_0$, one has
$$
 \begin{aligned}
 E Z &= \frac{3\beta}{2(J/8)^5}+O(\beta e^{-cJ/\beta}),\\
 \frac{\|\Pi_\rho(Z-E Z)\|_2}{\|Z-E Z\|_2}
       &\le C\rho^{-1}J^5 e^{-cJ/\beta},\\
 \frac{\|\Pi_\rho(f-E f)\|_2}{\|f-E f\|_2}
       &\le C\left(\rho^{-1}J^5 e^{-cJ/\beta}+\beta/J^3\right).
 \end{aligned}                                                       \tag{1}
$$
Thus the entire normalized projection onto any fixed bounded lattice-energy interval vanishes. The quadratic version admits even a growing interval $[0,c'J/\beta]$ for small absolute $c'$ and large enough $C_0$.

On the other hand for $\beta\ge J^2$ and large $J$, one choice of the two bounded readings still has at least an absolute positive squared vacuum spectral weight in $[a/J,b/J]$ by NC §3. Indeed the outer route remains monotone, with the same dyadic shell bounds of LM (6) by the independent coordinates and the same bounded numbers of coordinate swaps within each stage. No estimate of a derivative on the outer path used its final direction. Only the first square side untouched by the subtraction is used for the main derivative, and the other terms keep a small imaginary loop as in LM §4. Thus LM (1)–(2) and the local arguments of ED and NC apply. The large-scale erasure and small-scale survival are for the **same definition**. Neither result controls the crossover.

## 2. A private segment for each pair

Put $r=J/8$. There are $2r^5$ samples of absolute weight $r^{-5}$ in $Q_*/\sqrt\beta$, indexed by the outer base $z$, the two inner displacements and the choice of shift $0$ or $J$ in direction 2. Write $v_a$ for each transported imaginary loop, omitting the sign and weight. For every ordered pair $a,b$,
$$
                 v_a\cdot v_b-\tfrac34 1_{a=b}                       \tag{2}
$$
has zero Haar mean in the product of a straight segment of at least $J/2$ links when all links off the segment are fixed. Each use of the segment is through its complete product.

* For distinct square starts use a far side private to $a$ as in LR §1. The first vector is linear in that product, and the second does not use it.
* For the identical sample use the same far side. A uniform unit quaternion has mean squared imaginary length $3/4$, unchanged by the other factors and connector.
* Suppose the starts agree and the samples differ. The common second coordinate of the square determines both $z_2$ and the shift, because the two ranges are disjoint. At least one of $z_1,z_3$ differs, since otherwise the inner displacements too would be fixed. The last outer direction-2 run of $a$ goes along the line $(z_1,\cdot,z_3)$ from $\lfloor z_2/2\rfloor$ to $z_2$. Use the segment from $3J/2$ to $2J$ on this line. The earlier stages of both samples are below it in coordinate 2. The final run of $b$ uses a different line. The possible additional shift starts at or above $2J$, and the inner paths and squares have no direction-2 steps. Thus the first vector uses this product just as one adjoint rotation in the connector. Its average vanishes since a rotation-invariant three-vector is zero.

For each pair separately condition on all spacetime links off its segment. The density of the segment product differs from Haar by $C e^{-c J/\beta}$ in sup norm by LR §2, now using every link on just one straight line. Since (2) is bounded, both its expectation and its norm after one application of $P$ are at most $C e^{-c J/\beta}$ in absolute value or second norm, respectively. For the latter pair against any unit reading on the neighboring row, which is exterior. No simultaneous independence for different pairs is required.

Sum with the signed pair weights of total absolute mass four and multiply by $\beta$. This gives the first line of (1) and $\|P(Z-E Z)\|_2\le C\beta e^{-cJ/\beta}$. By LR §3 the variance is at least $(1-\delta) E[(H Z)^2]/9$, and $E Z\le (1+\delta)E H Z$ with $\delta=o(1)$. The first line therefore gives $\|Z-E Z\|_2\ge c\beta/J^5$, increasing $C_0$ to absorb the error. The spectral theorem gives the second line. LR §3 bounds the centered Taylor remainder by $C(\beta/J^3)\|Z-E Z\|_2$ in second norm, giving the last assertion.

In numerical order $1,2,3$ the same-start argument can fail. For example fix $z_1,z_2$ and use $z_3=2J,2J+1$, compensating by a unit decrease of the inner third displacement from $J+1$ to $J$ at the second point. The two final direction-2 runs then lie on the very same line at third coordinate $J$. LR §3 remains available in that order. This limitation concerns the proof by private segments.

## 3. A conditional Gaussian limit for the entire rescaled vector

In fact put $\mu=3\beta/(2r^5)$ and let $\mathcal E_*$ contain **all links except the alternate far-side links of LR §2** at this time. For any fixed real three-vector $t$, if $\beta\log J=o(J)$, then
$$
  \left\|E[e^{i t\cdot Q_*/\sqrt\mu}\mid\mathcal E_*]
              -\exp(-|t|^2/6)\right\|_2
       \le C_t\sqrt{\beta\log J/J}                                  \tag{3}
$$
for large $J$. This includes the whole neighboring row in the conditioning. The conditional convergence is in mean square over the exterior, with no uniformity over rare exterior values. It concerns an equal-time vector lost by the very next step.

**Covariance of one plane.** Replace the retained products by independent Haar under $H$ as in LR §2. This changes the conditional characteristic function by at most $\delta\le C J^2 e^{-cJ/\beta}$. Group the vector into $2r$ terms $Q_y$ by the second coordinate $y$ of the **square** start. These terms are independent and centered under $H$, since they use disjoint families of the retained products. At each $y$ there are $r^4$ samples. For each individual start $w$ on this plane let $n_w$ be its multiplicity and $M_w$ the sum of the $n_w$ connector adjoint rotations with their common sign. Both are exterior quantities. Different starts have at least one unpaired far segment and the imaginary part at each start has covariance $I_3/4$. Thus
$$
         K_y=H Q_y Q_y^t=\frac{\beta}{4r^{10}}\sum_{w_2=y} M_w M_w^t ,
        \qquad \mu_y=\mu/(2r)=3\beta/(4r^6).                        \tag{4}
$$
Here the superscript on a vector or matrix denotes transpose.

The following estimates are under the true law, **without** conditioning on $\mathcal E_*$:
$$
 E(\operatorname{tr}K_y)^p\le C_p\mu_y^p\quad(1\le p\le4),\qquad
 E\left\|\sum_y K_y-\frac\mu3 I_3\right\|_F^2
                         \le C\mu^2\frac{\beta\log J}{J}.            \tag{5}
$$
To prove the first, for this plane select alternate links by base parity in each direction-2 segment from $3J/2$ to $2J$ on the $r^2$ lines indexed by $(z_1,z_3)$. Use a new conditioning on the complement of just these links. As in LR §2 there are no conflicts. Their complete segment products have density within $C r^2 e^{-cJ/\beta}$ of independent Haar. At each fixed $w$, distinct summands in $M_w$ use distinct such lines, and each is a rotation on either side of one centered Haar adjoint. Thus under this comparison law $E M_w M_w^t=n_w I_3$, and the $2p$-th moment of the Frobenius norm is at most $C_p n_w^p$. Indeed in expanding a power of each bounded entry only indices appearing at least twice survive, so there are at most $p$ distinct indices in a surviving term. Use integer powers and interpolation. The bounded density transfers the upper to the true law. Minkowski in (4) and $\sum n_w=r^4$ prove the first estimate. In particular the comparison mean of $K_y$ is exactly $\mu_y I_3/3$.

For the second estimate treat the shifted and unshifted ranges of $y$ separately and add their second norms. Within either range take $y'>y$ with $y'-y>D=C_1\beta\log J$. On every line for $y'$ select alternate links of the final direction-2 run from coordinate $y$ to $y'$. The shift when present continues the last outer run on the same line. These segments are absent from all connectors for $y$. Conditional on the new complement, $K_y$ is fixed. The same Haar comparison now gives
$$
       \big\|E[K_{y'}\mid\text{new complement}]-\mu_{y'} I_3/3\big\|_F
                 \le C J^{-4}\mu_{y'} .
$$
Indeed the density error is at most $C r^2 e^{-cD/\beta}\le C J^{-4}$ for large $C_1$, multiplied by the comparison mean trace since the matrix is positive. This bounds the expected Frobenius product of the two deviations in absolute value by $C J^{-4}\mu_y\mu_{y'}$. For the $O(r(D+1))$ close pairs use the first estimate and Cauchy. Summation proves (5). No two of these successive conditioning arguments require the same set of independent links.

**Characteristic function.** By the bilinear expansion of LR §3 at each $y$, $H|Q_y|^{2p}\le C_p(\operatorname{tr}K_y)^p$ for $p=1,2,3,4$. Telescope the product of the $2r$ conditional characteristic functions against that of centered Gaussians of respective covariances $K_y/\mu$. The constant, linear and quadratic terms agree. Each difference in second norm over the exterior is at most
$$
 C_t\mu^{-3/2}\big(E(\operatorname{tr} K_y)^3\big)^{1/2}
                                    \le C_t r^{-3/2}
$$
by the third-order Taylor remainder and (5). The other factors have modulus at most one. The total error is $O_t(r^{-1/2})$. For the comparison Gaussian product use the Lipschitz bound on $e^{-x}$ for $x\ge0$ and (5). This proves (3). Combining the same eighth-moment estimate for the full bilinear sum with Minkowski and (5) gives $E Z^4\le C\mu^4$, so the $\beta/J^3$ term of (1) improves to $\mu$ in the regime of (3).

**Implication for fixed functions.** Every fixed bounded continuous function of $Q_*/\sqrt\mu$ converges in law to its value on the isotropic Gaussian of covariance $I_3/3$. This follows from (3) by characteristic functions. After centering, the norm of its projection on $\Pi_\rho$ tends to zero for every fixed $\rho>0$. Indeed finite linear combinations of the characters have this property by (3) and conditioning against a reading one step away. They are dense in Gaussian second norm by uniqueness of the Fourier transform of a finite measure. The squared approximation error for each fixed combination converges by weak convergence, proving the claim by contraction. If the limiting variance is positive the same holds after division by the true standard deviation. Radial functions give gauge-invariant neutral examples. This argument makes no assertion for arbitrary cutoff-dependent decoders or for nontrivial continuum matching.

## 4. Uniform test against bounded decoders, even in slow states

There is a stronger conclusion in the same regime. Write $\omega=\beta\log(J)/J$, $U=Q_*/\sqrt\mu$ and let $\gamma$ be the centered Gaussian of covariance $I_3/3$. In total variation, for every fixed pair of neighboring rows $X_{-1},X_1$ with the usual positive bridge law,
$$
    \|\mathcal L(U\mid X_{-1},X_1)-\gamma\|_{\rm TV}
                                      \le C\omega^{1/3} .            \tag{6}
$$
In particular for **any** cutoff-dependent Borel function $|f|\le1$,
$$
      \|\Pi_\rho M_{f(U)-\gamma f}\Pi_\rho\|_{\rm op}
                                 \le C\rho^{-2}\omega^{1/3},         \tag{7}
$$
where $M$ denotes multiplication. This controls all matrix elements in the band with no rank factor. The constant in (6) need not work for a conditioning that fixes most links of the measured row.

First, (5) holds uniformly after fixing the neighboring rows. The conditional row and the intervening temporal links have exactly the two-step bridge density. Every use of the true law in (5) conditions on the complement of links in the central row, where the six-face pole bound is uniform. The connector resampling uses its own complement and does **not** keep $\mathcal E_*$ fixed. The uniform estimates therefore hold also with the two neighboring rows fixed throughout. Recall that $K_y$ is an explicit connector function even though defined by the auxiliary $H$.

Condition on $\mathcal E_*$ and replace its retained products by independent Haar at cost at most $\delta$ in total variation. In this comparison experiment keep the original marginal on the exterior. Then condition on the second family of Haar products in LR §3. The vector $U$ now has the form
$$
      U=\sum_i D_i A_i,\qquad
      K'=\tfrac14\sum_i D_iD_i^t,\qquad
      b=\max_i\|D_i\|^2 ,
$$
with independent uniform sphere vectors $A_i$ in four dimensions. The $D_i$ are fixed real three-by-four matrices at this last conditioning. Conditional on the exterior alone, the plane contributions $K'_y$ to $K'$ are independent with means $K_y/\mu$. Moreover $(\operatorname{tr}K'_y)^2$ is bounded by the conditional fourth moment of $Q_y/\sqrt\mu$ by Jensen. Thus by (5) and the bilinear moment estimate,
$$
 E\left\|K'-\sum_y K_y/\mu\right\|_F^2+E b^2
      \le C\sum_y E(\operatorname{tr} K'_y)^2\le C/r .
$$
The expectations are in the comparison experiment with the neighbors fixed. Here $b\le4\max_y\operatorname{tr} K'_y$. Therefore for $D=\|K'-I_3/3\|_F+b$ one has $E D^2\le C\omega$.

For completeness the conditional total variation distance to $\gamma$ at fixed matrices is bounded by $C D^{2/3}$. It suffices to show this for $D$ below a small absolute threshold. Then $K'$ is bounded above and below by positive absolute multiples of the identity. Write $\varphi(u)$ for the characteristic function of a uniform unit four-vector. It satisfies
$$
       |\varphi(u)|\le(1+c|u|^2)^{-1/2},\qquad
       \log\varphi(u)=-|u|^2/8+O(|u|^4)\quad\text{near zero}.
$$
The expansion uses symmetry and the second moment. For large argument integrate the density proportional to $\sqrt{1-x^2}$ on $[-1,1]$ by parts, using its integrable derivative. The modulus is strictly below one away from zero, giving the global bound by compactness on intermediate radii. Consequently
$$
 \prod_i|\varphi(D_i^t t)|
        \le(1+c b|t|^2)^{-c'/b} .
$$
Indeed $\sum_i|D_i^t t|^2=4t^tK't\ge c''|t|^2$ and each term is at most $b|t|^2$, so use the chord lower for the concave logarithm. For $|t|\le c_0/\sqrt b$ the product differs from $\exp(-t^tK't/2)$ by at most $C b|t|^4 e^{-c|t|^2}$ by summing the log remainders, with $c_0$ small. Beyond this radius the integral of the product bound is at most $C b^{-3/2}e^{-c/b}$ by scaling by $\sqrt b$ and using half the exponent for integrability. Fourier inversion now bounds the sup norm of the difference from the target density by $C D$, including the covariance change via integration of $C D |t|^2 e^{-c|t|^2}$. Both distributions have bounded sixth moments by the independent linear sum estimate in LR §3. Integrate over the ball of radius $D^{-1/9}$ and use the sixth moments outside to obtain $C D^{2/3}$.

Average this bound and restore the original conditional product law at cost $\delta$. This proves (6). To obtain (7), write two band vectors as $P g,P h$ with preimage norms at most $\rho^{-1}$ times the respective norms. Their matrix element equals
$$
 E[\overline{g(X_{-1})}(f(U)-\gamma f) h(X_1)]
$$
by reversibility and the conditional independence of the two neighbors given the central row. Apply (6) and Cauchy. In particular every unit vector in this band gives the same asymptotic law for this rescaled reading under its squared stationary weight. Taking one vector to be the vacuum also controls centered projections of bounded decoders. A vanishing variance may still be amplified by an unbounded normalization. Neither this test nor a Gaussian limit at a single time implies a spectral gap.
