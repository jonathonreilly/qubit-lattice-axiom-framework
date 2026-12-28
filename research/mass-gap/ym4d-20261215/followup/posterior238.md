# NT238b. A common posterior captures the optimized response

28 December 2026 UTC. Use [NT238 §§1–2](nodal238.md) on the true stationary four-dimensional isotropic SU(2) Wilson cylinder. One may keep the two comparison labels exactly equal. This removes the question of matching the neighbors in the optimization of (2). The variance under the true mixture of conditional laws still has to be bounded below.

Let $\beta>0$, even $s\ge8$, $\kappa>42\beta$. For real gauge-invariant $f\in L^2(\pi)$ write
$$
 V_\kappa=E\operatorname{Var}(f(x)\mid h,y).
$$
Let $M$ be the supremum of NT238's left side in (2), using the **unminimized** cost and two copies of the joint $(x,h,y)$ law coupled with $h=h',y=y'$ and $\kappa\|x-x'\|^2\le2$ almost surely. Let $R$ be the full supremum in (2), allowing even gauge minimization and no restriction on the coupling of the two $(x,h)$ records. Then
$$
 \boxed{\quad \frac{V_\kappa}{29e}\le M\le R\le 8V_\kappa
                     \le 8\langle f,(I-P^2)f\rangle.\quad}          \tag{1}
$$
The upper follows before the last conditioning step of NT238, since $E D_f=2V_\kappa$. We prove the lower by an estimate on the **entire** posterior at every $h,y$. No typical-label restriction or independence of the links under this posterior is used.

## 1. Variance at a fixed label

For a single quaternion tilted by a field of length $H>0$, the round gradient gap is at least $H/2$. Here are details of the change to [SG184i §2](sphere184i.md). Using axial coordinate $z$, put
$$
 L_j=(1-z^2)\partial_z^2+[H(1-z^2)-jz]\partial_z .
$$
For the radial sector differentiate the first nonconstant eigenfunction equation of $-L_3$. Its derivative has the same eigenvalue for $-L_5+3+2Hz$. For the angular sector the spherical gap two on the transverse two-sphere gives $-L_3+2/(1-z^2)$ as a lower bound on each nonconstant harmonic. Substituting $\sqrt{1-z^2}\,u$ gives $-L_5+3+Hz$ on $u$. Both comparisons are in weight $(1-z^2)^{3/2}e^{Hz}$ after transformation. The arguments apply to smooth radial eigenfunctions by compact ellipticity and rotational smoothness at the poles. In the angular calculation one may first cut off radius-$\delta$ caps, costing $O_H(\delta)$ in gradient energy for bounded smooth functions, then use density.

For $b=1,2$ take $w>0$ with $(\log w)'=-H a$, $a=b/5-z/10$. Then
$$
 \frac{(-L_5+3+bHz)w}{w}
 =3+[a(1-a)H^2-H/10](1-z^2)+Hz^2/2\ \ge H/2,
$$
since $a(1-a)\ge9/100$ and $9H^2/100-3H/5\ge-1$. Testing on $w$ times a function adds a nonnegative gradient term by integration by parts. This proves the one-link bound.

In NT238 §2 this improves the single-site covariance estimate for a chord-Lipschitz test of constant $l$ against a unit linear test to $2l/(\kappa-6\beta)$, by applying the variance bound to both tests and Cauchy. Chord Lipschitz controls the round gradient almost everywhere. Thus the same random single-site refresh $K_h$ contracts the vector of Lipschitz constants in Euclidean norm by at least the fraction
$$
              n^{-1}(1-24\beta/(\kappa-6\beta)),\qquad n=3s^3.
$$
Its norm on the centered space is at most one minus this fraction. Indeed iteration gives this geometric rate in oscillation with a fixed, possibly size-dependent prefactor on each Lipschitz test. $K_h$ is an average of orthogonal conditional projections. Apply the spectral theorem to each such test, then density at fixed size. The quadratic form of $I-K_h$ averages the one-link conditional variances. Applying the one-link gradient estimate to those variances proves for every Lipschitz $F$
$$
 \operatorname{Var}_{h,y} F\le\frac{2}{\kappa-30\beta}
                                     E_{h,y}|\nabla F|^2 .          \tag{2}
$$

## 2. A coupling with bounded moves

First take $f$ continuous, $\|f\|_\infty\le A$. On two copies of the compact joint space let the reward be the integrand of NT238 (2) for the pairs allowed in $M$, and zero otherwise. It is bounded, symmetric and upper semicontinuous. Maximizing over all self-couplings gives the same value $M$. Symmetrize the coupling and replace its disallowed part by its first marginal on the diagonal. The second marginal is then also correct.

For any $\epsilon>0$ there is a continuous nonnegative function $a$ on the joint space such that the sum of its values on a pair dominates the reward, and $2Ea\le M+\epsilon$. To verify this duality, majorize the reward $p$ by decreasing continuous functions $p_j(z)=\sup_w[p(w)-j\,d(w,z)]$ on the pair space with the symmetric product metric. They decrease to $p$ by compactness and upper semicontinuity. Their maxima over couplings decrease to $M$, by taking a weakly convergent subsequence of maximizing couplings, first bounding by each fixed earlier $p_i$ then using bounded convergence. For a fixed continuous majorant take a finite continuous partition of unity on sets so small that on each product of supports its oscillation is at most $\epsilon/3$. The finite transportation problem uses the integrals of the partition functions as marginal masses and the suprema on these products as rewards. Its optimum exceeds the continuous optimum by at most $\epsilon/3$ since any finite plan can be lifted by independently drawing from the laws weighted by the indicated partition functions, omitting zero-mass slots. Use finite linear programming duality, average the two potentials by symmetry and interpolate by the partition of unity. The resulting sum dominates the continuous majorant and the diagonal implies nonnegativity. One can keep all slots, including those of zero mass, in the dual. Choose $j$ sufficiently large. This proves the assertion.

Hold $h,y$ fixed and put $g(x)=\sqrt{e\,a(x,h,y)}$. For $\|x-x'\|\le\sqrt{2/\kappa}$ the reward is at least $e^{-1}|f(x)-f(x')|^2$, hence $|f(x)-f(x')|\le g(x)+g(x')$. With product chord distance and infinite distance to the empty set form
$$
 F(x)=-A+\int_{-A}^A\min\{1,\sqrt\kappa\,d(x,\{f+g\le t\})\}\,dt .
$$
For $t<f(x)-g(x)$ the integrand is one in a neighborhood of $x$, by the short-pair bound. For $t>f(x)+g(x)$ it is zero in a neighborhood by continuity. Hence $|F-f|\le g$. Each integrand is $\sqrt\kappa$-Lipschitz. Taking the local upper limit of absolute difference quotients under this bounded integral gives $|\nabla F|\le2\sqrt\kappa\,g$ almost everywhere. Thus (2) yields
$$
 \operatorname{Var}_{h,y} f
 \le [2+16\kappa/(\kappa-30\beta)] E_{h,y}g^2
 \le 58 E_{h,y}g^2 .
$$
Here $\kappa>42\beta$. Average this last inequality and let $\epsilon\downarrow0$ to get (1). Continuous gauge-invariant functions are dense by compactness and gauge averaging. The square root of each reward integral changes by at most twice the $L^2(\pi)$ error, uniformly over couplings. The square root of $V_\kappa$ is also continuous by conditional projection. This finishes the proof.

The same improved influence estimate in NT238's divergence proof permits $\kappa>30\beta$ and cost
$$
             \tfrac\kappa2\|x-x'\|^2+
             \frac{\beta^2}{\kappa-30\beta}\|h-h'\|^2 .
$$
In fact $2\beta/(\kappa-6\beta)$ in place of $c$ there gives response $2\beta/(\kappa-30\beta)$. This replaces the left side of NT238 (5) by $\beta(15R+\sqrt{2RH})$ in that note's notation. The lower comparison with the displayed constant $29e$ in (1) still uses $\kappa>42\beta$.

## 3. Controls and choice

At any prescribed $\kappa>42\beta$ one can thus restrict to bounded displacements and exact common labels up to fixed factors. The two records in this optimal coupling need not be independent posterior draws. However $V_\kappa$ itself is half the mean squared change from two **conditionally independent** draws given the common label. Independent replications require fresh such labels with their true joint law. No uniform sampling variance for arbitrary raw units follows from their second norm.

For NT238's Gaussian model take $\beta=1$, $\kappa=96$, $f=x/\sqrt V$. Then $V_\kappa=2\sinh w/(2\cosh w+\kappa)$. The massive control $w=c/m$ has the required order $1/m$, and $w=2\pi/(mL)$ fails at $L\to\infty$. A crude strengthening to all centered raw units at a **fixed** lower independent of $m$ already fails in the massive case. A small-coupling proof of decay from a full-space Dobrushin matrix cannot be inferred from the conditional matrix. The large auxiliary field is absent after removing the observation. In particular on UC237's collapsing Wilson trajectory, for the actual second eigenvector $V_\kappa\le1-q_1^2=o(1/m)$ on that note's energy inputs, despite (2).

**A smooth gapped control on the same one-link sphere.** Even $V_\kappa\ge c/m$ on the slowest direction can fail for a positive analytic transition with the same observation. This comparison chain lacks the Wilson interaction. Set $\beta=\log m$, $a=12\beta$, $\kappa=96\beta$. Draw a fair sign $S$, then a quaternion $X$ with density proportional to $e^{a S x_0}$ for scalar coordinate $x_0$. Denote its marginal by $\mu$. Put $u(x)=E[S\mid X=x]=\tanh(a x_0)$ and $d=E u^2$. By restricting the normalizer to a radius $a^{-1/2}$ cap, $\Pr(S X_0<1/2)\le C a^{3/2}e^{-a/2}$. The sign of $X_0$ predicts $S$ with this error, so $1-d\le4C a^{3/2}e^{-a/2}$. For $r=e^{-1/m}$ we have $d>r$ eventually. Thus
$$
 P(x,dz)=[1+r u(x)u(z)/d]\,\mu(dz)
$$
is strictly positive and reversible with centered norm $r$ and centered unit eigenfunction $f=u/\sqrt d$. Its physical ratio is $e^{-1}$. For the same observation $Y$ as in NT238, when $S X_0\ge1/2$ every $S y_0\le0$ has $x\cdot y\le\sqrt3/2$. Hence $\Pr(SY_0\le0)\le C[a^{3/2}e^{-a/2}+\kappa^{3/2}e^{-\kappa(1-\sqrt3/2)}]=o(1/m)$. Since $S$ and $Y$ are independent conditional on $X$, Jensen with the predictor $\operatorname{sign}(Y_0)/\sqrt d$ gives $E\operatorname{Var}(f\mid Y)=o(1/m)$. Adding any neighbor labels only lowers this expectation. Thus a Wilson lower must use additional dynamics even on a continuous state space.

**Decision.** For this route stop optimizing the matching of the two exterior records. Seek $V_\kappa\ge c/m$ for the true slow directions at logarithmic tuning, or a counterexample to that sufficient estimate. Since increasing the tilt can reduce the residual, keep a fixed multiple of $\beta$ first. The independent signed trace test [CF238](uc238.md) and the once-weighted sign test NT238 (6) remain live. The only Wilson premises above are the stationary law and transfer facts in NT238, plus the single-sphere argument detailed here. The compact argument uses Kantorovich duality in the form proved above. Compared NT238, [SG184i §2](sphere184i.md) and [BN215 §2](bins215.md). [Exact finite checks](posterior238.py) test the constants and the transport step. Same-family derivation pending independent review. The physical gap, simple unselected vacuum and total identified construction remain open.
