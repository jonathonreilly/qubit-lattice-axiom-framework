# SP192. A deterministic finite transfer that retains the slowest state

26 December 2026 UTC. Working estimate, with [MT192 (3)](mask192.md)'s single-link cubature error. It controls every ordered eigenvalue in the ordinary gauge theory. Neither an upper bounded away from one for the physical return ratio nor a nontrivial continuum match has been proved.

## 1. Uniform comparison at all ranks

Use pure four-dimensional isotropic Wilson SU(2) at any $\beta>0$, probability Haar, spatial cube of even side $s\ge8$ and $N=3s^3$. Let $T$ be the ordinary one-step transfer divided by its Perron value. Its continuous kernel $K(x,y)$ includes both spatial half weights and the full integration of the temporal links. It is positive as a kernel on any finite list of points. Indeed the temporal-gauge exponential is an inner product of exponential power-series features from the real quaternion coordinates, with coefficients $\beta^k/k!\ge0$. Vertex gauges act orthogonally on those features, so the average is the orthogonal projection on invariant features. Multiply them by the corresponding spatial half weights and divide by the square root of the Perron value. On the full row space the nonzero eigenvalues are the physical ones. Both entries and the top eigenfunction are strictly positive.

At each spatial link choose **any** rotation of the positive degree-$D$ rule of MT192. Use the same product rule $\sigma$ at every time, with at most $K_0^N$ nodes, $K_0\le C(D+1)^3$. Let $G$ have kernel $K$ acting in $L^2(\sigma)$, equivalently the matrix with entries $\sqrt{w_iw_k}K(x_i,x_k)$ for row weights $w$. Write $\lambda_i,\mu_i$ for the eigenvalues in decreasing order of $T,G/\|G\|$, starting at $i=0$ and padding by zeros. With $\epsilon$ as in MT192 and $\eta=(1+\epsilon)^N-1\le 1/10$,
$$
 \boxed{\quad \sup_{i\ge0}|\mu_i^2-\lambda_i^2|
                \le 2(2+\eta)\eta,\qquad
     \sup_i|\mu_i^l-\lambda_i^l|\le (2+\eta)l\eta\quad(l\ge2).\quad}  \tag{1}
$$

**Proof.** Let $A:L^2(\sigma)\to L^2(dx)$ have kernel $K$ between these spaces. For any rows $x,y$,
$$
 \left|\int K(x,z)K(z,y)(d\sigma(z)-dz)\right|
                    \le\eta\,T^2(x,y).                             \tag{2}
$$
Expand the two temporal integrations **before** changing the middle spatial links. At any one such link the two halves give one whole spatial action with four incident spatial faces, and the two steps add one temporal face each. All other factors are positive. By MT192 (3) replacing that Haar integral by cubature has relative error at most $\epsilon$ at every fixed value of the other variables, including previously discretized ones. Iteration proves (2), since $1-(1-\epsilon)^N\le\eta$. This also holds on the diagonal and requires no bound on the ratio of a row overlap to its mean.

On the continuous side $AA^*-T^2$ is bounded entrywise in absolute value by $\eta T^2$. Thus its operator norm is at most $\eta$ by testing with absolute values of both vectors. On the grid $A^*A$ has kernel $T^2$ sampled there. The same reasoning gives $\|G^2-A^*A\|\le\eta\|A^*A\|\le\eta(1+\eta)$. The nonzero spectra of $AA^*,A^*A$ coincide with multiplicity by mapping eigenvectors with $A$ and $A^*$. The min-max bound gives absolute error $(2+\eta)\eta$ for **every** eigenvalue of $G^2$ against $T^2$, including its top. Normalizing costs at most this much again because $G^2/\|G\|^2$ has spectrum in $[0,1]$. Apply the Lipschitz bound $l/2$ to $x^{l/2}$ on $[0,1]$.

This step avoids multiplying a quadrature error by a trace or a number of states. It does pay for exponentially many row nodes. In [TD112 (1)](thermal112.md) any positive two-step rule supported on at most $\exp(c s^3)$ nodes with sufficiently small $c$ fails in the stated regime. The product rule used for (2) need not have such a small exponent.

**Finite evaluation.** The unknown Perron scalar cancels from $G/\|G\|$. Even its temporal integrations may be replaced by the same-degree rule. Each temporal link has the same six-face bound. Symmetrize the entries by averaging with the transpose. In units of the true Perron value the resulting matrix differs in norm by at most $\eta\|G\|$ by pointwise domination. Its positive top is within $\eta\|G\|$ of the original. Clip negative eigenvalues to zero, then divide by this new top. The ordered values differ from $\mu_i$ by at most $2\eta$ by min-max and scalar normalization, since clipping does not increase distance to a nonnegative value. Thus the second bound in (1) increases by at most $2l\eta$. This is a finite specification with controlled error, potentially an enormous computation. It does not assign transfer positivity to an arbitrary space-time grid.

## 2. Fixed physical increment and arbitrary waits

Let inverse spacing $m\to\infty$, $L=s/m\to\infty$ at any $\beta_m>0$. Formula MT192 (2) with $M$ replaced by $N+m$ and sufficiently large fixed $C_A$ ensures $m\eta\to0$. For each fixed $h>0$ put $l=\lceil mh\rceil$. In particular,
$$
 \left|\sup_{k\ge0,\ v\perp\Omega,\ T^kv\ne0}
       \frac{\|T^{k+l}v\|}{\|T^kv\|}-\mu_1^l\right|\to0 .          \tag{3}
$$
Indeed the norm ratio is at most $\lambda_1^l$ for every such $k,v$, with equality on a second eigenvector at every wait when $\lambda_1>0$. At zero use $k=0$. The finite top is simple by strict entry positivity, as is the continuous top by the strictly positive continuous kernel. The error is on the optimal contraction factor, not on matching individual late vectors between Hilbert spaces. No estimate accumulates for the prior wait. Even degeneracies and exponentially small overlaps with chosen words do not evade (1).

A bound $\limsup\mu_1^l\le\rho<1$ gives a physical edge at least $-\log(\rho)/h$ in the lower limit for $0<\rho<1$. Under convergence of all centered Gram returns to a common positive, strongly continuous semigroup on a **total** matched family, with constants identified, the conclusion passes to that completion. Indeed apply $\lambda_1^{2k}$ to centered squared norms at $k/m\to t$ for each fixed $t$, then pass by density. This gives a simple vacuum there. The uniform finite-box test can be stronger than needed if some slow sectors do not survive matching. The tested boxes here are stationary in time. No automatic identification with IP191's finite thermal cylinders is used.

For independent bits at energy $E>0$ the factor tends to $e^{-hE}$. Add even one independent two-state factor with subleading value $e^{-L^{-2}/m}$ and the factor tends to one, no matter how small its overlap with a measured vector. The massless nonzero-mode Gaussian on the spatial torus likewise has a mode of energy $2m\,\operatorname{arsinh}(\sin(\pi/s))\to0$. These comparisons test the target in (3), without applying SU(2) cubature to Gaussian fields. Accuracy $o(1/m)$ in the squared eigenvalues matters. The family $e^{-1/m}$ versus $e^{-1/m^2}$ has vanishing absolute one-step discrepancy but different physical answers.

## 3. Two extensions

[LG192](latent192.md) places both transfers on the same Gaussian Hilbert space up to their null spaces. At the original order of degree it also approximates the **first** power in operator norm. This does not align ground states uniformly through a closing splitting. [UT192](uniform192.md) gives deterministic integration of the nonlinear conditional information with a larger alphabet. It allows all arrays of rotations but does not use them as transfer operators.

[Finite tests](spectrum192.py) exercise the two Gram operators, top division, the Gaussian constant, nonlinear angular integration, weak overlap and a missed slow factor. Next estimate the second eigenvalue of the same-grid matrix at (3) or its neutral variant with a separately verified sector comparison. The dimension, conditional dependence of the finite labels, nonzero total matching and survival of global sectors remain unresolved. No independent verification.
