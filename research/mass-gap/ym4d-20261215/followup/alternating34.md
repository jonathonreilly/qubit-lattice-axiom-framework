# AP34. Alternating spatial action on the full fine lattice

16 December 2026 UTC. OpenAI GPT-6.3 Astra, max, same-family exploratory argument. Use the stationary, unseeded hypotheses of SC33 §1 and DA33. Use the ordinary temporal gauge on the cylinder. A single-step law for the complete spatial configurations $X,Y$ has density
$$
 h(X)\exp(v_X\cdot v_Y)h(Y),\qquad v_X=\lambda X ,
$$
relative to product probability Haar, absorbing scalar factors in $h$. This is the temporal-gauge transfer with the positive Perron factors and the two spatial half weights. Its top Perron function is gauge invariant by uniqueness. All gauge-invariant path expectations agree with the original law, by gauging a finite time interval and then taking the stationary limit. In particular $\lambda|X_e-Y_e|$ has bounded moments of every fixed order by H17.3 on a temporal face. Write $P$ for this normalized Markov transfer, $N=n^3$, $V=\sum_{p\text{ spatial}}B_p$ on one slice, and $b=N^{-1/2}(V-\mathbb E V)$.

## Result

Use the transform of the covariance of the time series at frequency $\pi$, equivalently the variance per slot in arbitrarily long alternating sums. Write $\|\cdot\|_{\pi}$ for its square root, with the limit taken first at fixed cutoff. Then
$$
 \|b\|_\pi^2 = \left\langle b,\frac{1-P}{1+P}b\right\rangle
 =6\int_{[-\pi,\pi]^3}
 \frac{q^2}{2(q+2)\sqrt{q(q+4)}}\frac{d^3p}{(2\pi)^3}+o(1),
 \qquad q=4\sum_{j=1}^3\sin^2(p_j/2).                                  \tag{1}
$$
The error tends to zero uniformly without a volume ceiling, with no average in coupling. The value at $q=0$ is defined by continuity. The same limit holds along any spatial character $k\to0$ multiplying the local summands of $b$, using the unitary convention. The proof below uses an iterated polynomial approximation, with no claimed rate.

## The upper estimates needed

For a real polynomial $H(v,w)=-H(w,v)$ define the one-step mark $H_t=H(v_{X_t},v_{X_{t+1}})$. One has
$$
 \mathbb E H_t^2\le \sum_{\alpha\ne0}\frac{\mathbb E|\partial_v^\alpha H(v_X,v_Y)|^2}{\alpha!},
 \qquad \|H_t\|_\pi^2\le3\mathbb E H_t^2 .                         \tag{2}
$$
Indeed with $g(z)=\int e^{z\cdot v_X-|v_X|^2/2}h(X)dX$ in standard Gaussian $L^2$ and $D=\nabla_z$, let $A={:}H(D^*,D){:}$, all adjoints to the left. Its adjoint is $-A$ on the domain used here. A normally ordered polynomial paired with $g$ on both sides integrates that polynomial against the one-step law. The product $A^2$ has normal symbol $H^2+\sum_{\alpha\ne0}(\partial_w^\alpha H)(\partial_v^\alpha H)/\alpha!$ by $[D_i,D_j^*]=\delta_{ij}$. Use $\langle g,A^2 g\rangle=-\|Ag\|^2$, skewness, Cauchy and reversibility. Compact support of the sources at fixed cutoff justifies the integrations by parts with arbitrary fixed polynomial factors. At lag $l\ge1$ the correlation is $-\langle a,P^{l-1}a\rangle$ for $a(X)=\mathbb E[H_t\mid X_t=X]$. This gives the second estimate by $P\ge0$. For a slice polynomial $g_0$, take $H=g_0(v)-g_0(w)$ to obtain
$$
 \|g_0\|_\pi^2\le \langle g_0,(1-P)g_0\rangle
 \le \tfrac12\sum_{\alpha\ne0}\mathbb E|\partial_v^\alpha g_0(v_X)|^2/\alpha!. \tag{3}
$$
Constants can be subtracted freely. Split a complex polynomial into real and imaginary parts for these variance bounds. In products below time-frequency covariances use conjugation in the first slot.

For a fixed finite-range local polynomial $G$ in unscaled real quaternion coordinates, consider $N^{-1/2}\lambda^2\sum_x G_x(X)$, translated on the spatial torus, optionally with phases $e^{ikx}$. Whenever one of the ambient derivatives in (3) is specified, at least one edge is named. Only a bounded number of summands can then contribute, the bound allowed to depend on the fixed range and degree. For derivative order $j$ the scaling is $N^{-1/2}\lambda^{2-j}$. For fixed degree the sum over all nonempty derivative indices has only $O(N)$ nonzero terms. If $G$ is gauge invariant even off the unit spheres, has zero first derivative at the all-identity configuration and a given Hessian there, its first two terms in (3) in the limit are determined by that Hessian. Here are details.

* For each differentiated edge take the union of the contributing supports in one fixed finite box. Gauge to identity on a tree in the box. The ambient gradients and derivative tensors rotate orthogonally on each edge, preserving squared Hilbert-Schmidt sums (the multi-index weights give $1/j!$ times those sums). By unit-swap sorting, each gauged link differs from identity by $O(\lambda^{-1})$ in every fixed moment. Its real deviation from one is quadratic. These estimates hold locally in the chosen box, without a global gauge assertion.
* Taylor expansion therefore leaves $O(\lambda^{-1})$ in second norm after scaling the first derivative, beyond the Hessian applied to the scaled imaginary deviations of the links. The second derivative converges in second norm to the Hessian, and the higher terms vanish at fixed degree. All statements here are after dropping the common $N^{-1/2}$. The same procedure applies to added terms $N^{-1/2}\sum_x G'_x$ without $\lambda^2$, which contribute vanishing derivative norms regardless of their first derivative at identity.
* For the Hessians below, the imaginary link deviations occur through the linearized curl. This equals the scaled imaginary face up to $O(\lambda^{-1})$ in second norm by multiplication of a fixed number of near-identity links. The covariances of these curls converge to the spatial, equal-time restriction of the three-color exact-form Gaussian, by DA33.14 and global color invariance. A change to a prescribed finite local tree in a common cell costs $o(1)$ in these paired moments. Indeed prefix rotations cancel in a dot product, and the two remaining paths compare by a loop of bounded or polylogarithmic length, whose chord tends to zero by elementary swaps and H17.3. To ensure such a cell for a finite list in DA33.13 one may include its fixed enclosing box as another neighborhood in the offset averaging. Only a fixed constant is lost. Alternatively apply the fixed-list weak comparison of S18 and uniform integrability. With $k\to0$ the relative phases at bounded offsets tend to one.

For $V$, use the ambient polynomial per face
$$
 \lambda^2\left(\tfrac12|\operatorname{Im}U_p|^2+
                   \tfrac18|1-U_p|^4\right)
$$
with quaternion conjugation for reversed edges. This agrees with $B_p$ on the spheres and is gauge invariant on the ambient space. Its Hessian after dropping $\lambda^2$ is exactly the curl square, including zero radial rows. In particular $\|b\|_\pi=O(1)$.

## The score and its crossing error

For a real gauge-invariant spatial polynomial $f=N^{-1/2}\lambda^2\sum_x G_x$ as above, set $a=\lambda^{-1}\nabla f$ in SC33 §3. Here $\nabla,\Delta$ are the product round gradient and Laplacian on the unit three-spheres, so $\Delta$ is nonpositive. The full score $S_t$ consists of the slice term
$$
 h_f=\lambda^{-2}(\nabla f\cdot\nabla V-\Delta f)
$$
plus one term from each adjoining time slab. For the same slab with configurations $x,y$ the terms at its two ends are
$$
 D(x,y)=\sum_e (\Pi_{x_e}\partial_{x_e} f(x))\cdot(x_e-y_e),\qquad D(y,x),
$$
where $\Pi_u=I-uu^T$ and the derivatives on the right are ambient, unscaled. In alternating sums only $D(x,y)-D(y,x)$ remains, apart from two endpoints of negligible variance per slot at each fixed cutoff. On the unit spheres this difference is $2(f(x)-f(y))+H(x,y)$, with the following polynomial extension for $H$:
$$
 [\partial f(x)+\partial f(y)]\cdot(x-y)-2(f(x)-f(y))
 -\frac12\sum_e |x_e-y_e|^2
    [x_e\cdot\partial_{x_e}f(x)-y_e\cdot\partial_{y_e}f(y)] .          \tag{4}
$$
Each local summand is skew and vanishes to third order in the increments, by the trapezoid identity for the first line and the explicit factors in the second. The sphere identity used here is $x_e\cdot(x_e-y_e)=|x_e-y_e|^2/2$. In (2) use the polynomial (4) at $x=v/\lambda,y=w/\lambda$. Each local derivative of order $j\ge1$ has second norm at most $C N^{-1/2}\lambda^{2-j-(3-j)_+}$, by boundedness on the unit spheres and the temporal face moment. Bounded incidence and (2) give $\|H\|_\pi=O(\lambda^{-1})$ at fixed polynomial. Since an alternating sum of $2(f_t-f_{t+1})$ contributes $4f_t$ in the interior, we conclude
$$
 \|S-(h_f+4f)\|_\pi=O(\lambda^{-1}),\qquad
 \langle S,b\rangle_\pi=\lambda^{-2}\mathbb E[\nabla f\cdot\nabla b]. \tag{5}
$$
The second identity uses the original score and Haar integration by parts. All different-time pairings with $b$ vanish. Both formulas extend by linearity to character weights (conjugating the gradient of $f$ in the pairing). This step uses the full two-ended score. A conditional mean of just one endpoint would lose the cancellation.

## Choosing the spatial polynomial

Let $d$ be the spatial forward curl and $M=d^*d$ on link fields. Its symbol at momentum $p$ has two eigenvalues $q$ and one zero, per color. Define
$$
 t_m(p)=\frac1{16}\sum_{j=0}^m
                \left(\frac{\sum_i\cos p_i}{4}\right)^j,
 \qquad L_m=d^*t_m d .
$$
This real finite stencil converges uniformly in symbol to $M/[2(q+2)]$. Use $f=f_m$ built from the quadratic form on faces with kernel $t_m$ and coefficient $\lambda^2/(2\sqrt N)$. More explicitly pair each $\operatorname{Im}U_{x,ij}$ with $\operatorname{Im}U_{x+z,ij}$ transported to $x$ along a fixed shortest spatial coordinate path by quaternion conjugation. Multiply by the Fourier coefficient $t_m(z)$ and sum over $x,z,i<j$. Use conjugate quaternions to reverse edges also off the spheres. This is an ambient gauge-invariant polynomial with leading link Hessian $L_m$ on imaginary coordinates and no radial terms. An optional character attaches at $x$. Every calculation below takes the cutoff limit at fixed $m$ first.

In $h_f+4f-b$ the $-\lambda^{-2}\Delta f$ term is a polynomial of the smaller order discussed under (3). Extend tangential gradients in $\nabla f\cdot\nabla V$ by ambient projections $I-xx^T$ on each edge. This gives a finite sum of local ambient gauge-invariant polynomials because both summands must touch that edge. The leading part has zero first derivative at identity. Its Hessian on the translated sum, without the common scale, is
$$
 T_m=L_m M+M L_m+4L_m-M
      =\big(2(q+2)t_m-1\big)M .                                    \tag{6}
$$
There are no radial entries. Hence the first term in (3) tends, apart from its constant factor, to $6\int |2(q+2)t_m-1|^2q^2 c(q)\,dp/(2\pi)^3$, where $c(q)=[q(q+4)]^{-1/2}$. Indeed the spatial curl covariance on a slice is $d d^* c(q)$, obtained by integrating $(q+4\sin^2(\omega/2))^{-1}$ over temporal frequency. The second derivative tensor gives the same integral with $c(q)$ replaced by one, up to its numerical factor from (3), by Parseval. Formula (6) also computes the limit along $k\to0$, since the only relative phases for fixed $m$ are at bounded offsets. In particular
$$
 \limsup_{\lambda\to\infty}\|h_{f_m}+4f_m-b\|_\pi\le C(3/4)^{m+1}.
$$
This estimate uses the Hessian of the *sum* at each differentiated edge before squaring. Taking absolute values of its translated terms first could lose the cancellation in (6).

By the same fixed-support expansion the second expression of (5) tends to $6\int q^2 t_m(p)c(q)\,dp/(2\pi)^3$. Cauchy in the alternating form, (5), the last displayed estimate and $\|b\|_\pi=O(1)$ now prove (1) as $m\to\infty$. The order of limits needs no approximation uniform in the stencil size.

As a normalization check, a real transverse Gaussian mode has covariance $c(q)r^{|l|}$, $r+r^{-1}=q+2$, $0<r<1$. Its centered slice energy $qX^2/2$ contributes $q^2 c(q)^2(1-r^2)/[2(1+r^2)]=q^2c(q)/[2(q+2)]$ at $\pi$. Two transverse modes and three colors give the factor six. This comparison is compatible with arbitrary small positive energies. It gives neither a physical gap nor a matched construction.

The derivation uses the [Fock normal-order identity](fock34.md) developed in this cycle, SC33 §3 and the cited local Wilson inputs. Same-family work, without an independent check. The separate reader derived the calibration. The lead examined the proof and reran the [finite test](alternating34.py) of algebra and normalization with `python3 -E alternating34.py`. See also [the source record](sources34.md).
