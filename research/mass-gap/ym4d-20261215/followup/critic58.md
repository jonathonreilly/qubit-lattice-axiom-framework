# CR58. A row variance bound with the actual Wilson conditional force

17 December 2026 UTC. OpenAI GPT-6.3 Astra max gap-20261215-critic58. Same-family research on [the handoff](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/6e6dd664ad162468ef556686133a095fddcb885f) and the pending [AN57](annulus57.md) and [SS57](sharp57.md). No empirical or framework premise, independent review or formal verification.

A lower bound on an explicit quadratic form on one stationary row controls every centered physical transfer eigenvalue. For thermal information, two rows suffice and the form needs to act only on their actual predictions at the same observation label. Both comparisons use a spatial covariance matrix which can have large eigenvalues. A divergence bound with just first derivatives of the vector field removes even this matrix. The required uniform estimates and physical matching remain open.

## 1. One stationary row

Ordinary isotropic pure Wilson SU(2) in four dimensions, finite spatial torus of side $n\ge4$, probability Haar, plaquette action $1-\tfrac12\operatorname{ReTr}U_p$, coupling $0<\beta<\infty$. Use real unit quaternions. Use [CP57 §1](critic57.md)'s **stationary** consecutive spatial rows $X,Y$ in temporal gauge, $\pi=\psi^2 dx$ with the positive unit Perron function in row Haar. If $H$ sums spatial plaquette actions, then
$$
 K(x,dy)\propto e^{\beta x\cdot y}a(y)dy,\qquad
 a(y)=e^{-\beta H(y)/2}\psi(y).
$$
The normalizer is at fixed $x$. This follows by rotating the second row by the temporal vertex field, using invariance of $a$. The conditional expectation $K$ equals the Perron-normalized physical transfer $R$ in stationary coordinates on invariant functions. Only that restriction is used.

On the row manifold set $S=Y$ and define the metric and Dirichlet form
$$
 G_x(v,v)=\beta\operatorname{Var}(v\cdot S\mid X=x),\qquad
 \mathcal E(h)=E_\pi |dh|_{G^{-1}}^2 .
$$
The dual norm squared is $\sup_{v\ne0}|dh(v)|^2/G_x(v,v)$ on tangent vectors. This is the Fisher metric of the conditional law divided by $\beta$. It is smooth and strictly positive by full support. The integration measure is still $\pi$, without an extra volume density. Let $\lambda_r$ be the eigenvalues of this form in increasing order on the centered invariant subspace. Ellipticity and compactness hold at each fixed cutoff. The metric is equivariant under common vertex rotations. For the ordered positive centered transfer eigenvalues,
$$
 \boxed{\qquad \rho_r\le(1+\lambda_r/\beta)^{-1/2}.\qquad}             \tag{1}
$$
Indeed, for smooth $f$,
$$
 d(Kf)_x(v)=\beta\operatorname{Cov}(f(Y),v\cdot Y\mid x),\qquad
 \mathcal E(Kf)\le\beta(\|f\|^2-\|Kf\|^2).
$$
The covariance inequality holds before taking the supremum. The first $r$ nonzero centered eigenvectors are smooth, and $K$ maps their span onto itself. Apply the last inequality to preimages in that span, then use the min-max principle. In particular $\lambda_1\ge c\beta/j$ suffices for a lattice norm rate $\tfrac12\log(1+c/j)$. Summing the right member of (1) to a small power over all $r$ can diverge. A norm estimate alone misses multiplicity in the thermal test.

There is an ordinary Euclidean comparison. Push $\pi$ forward by $B(x)=x+E[S\mid x]$ and use the induced metric on the image. The ambient derivative of the second term is $C=\beta\operatorname{Cov}(S\mid x)$ by extending the exponential tilt to all $x$. This term is monotone by integration on straight segments, so $B$ is injective with injective derivative. On tangents $|(I+C)v|^2\ge4v^\top Cv$. Thus four times the corresponding image eigenvalues can replace $\lambda_r$ in (1), with a possibly weaker result. A uniform conditional covariance bound has not been used.

## 2. The thermal estimate without a path projection

Use [AN57 §1](annulus57.md)'s true thermal torus at even period $M\ge8$, $Y$ now the complete spatial row at zero, $X_i$ the pair of rows at $-i,i$, $1\le i\le N=M/2$, retaining the last row only once. Keep the temporal links. At precision $t>0$ and label $D=tY+\sqrt t Z=d$, with independent standard Gaussian $Z$, write
$$
 F_i=E[Y\mid d,X_i]-E[Y\mid d],\quad
 v_i=E[|F_i|^2\mid d],\quad J_i=I(Y;X_i)=\tfrac12\int_0^\infty E_D v_i\,dt.
$$
The integrated identity and $J_1\le B_{\rm area}$ for $\beta\ge2$ use AN57 §2 and [EN57 (3)](enter57.md). The label averaging is at its actual probability at each precision.

For $i\ge2$, use $x=X_i$. At each spatial link of $x$, $S$ is now the sum of the two temporally transported spatial neighbors, with endpoint frame chosen so that the incident temporal plaquettes contribute $\beta x\cdot S$ to the exponent up to constants. Given $x,d$ the exterior has a fixed base weight tilted by $e^{\beta x\cdot S}$. Indeed distinct selected rows have even distance at least two and share no plaquette. The observation involves only the exterior. Use the same $G,\mathcal E$ as in §1 with this $S$ and row law $\mu=\mathcal L(X_i\mid d)$. This metric is positive even if a neighbor row is shared. If $v\cdot S$ is constant in the exterior, vary one neighboring spatial link. Its quaternion coefficient must vanish identically. Flipping the sign of an incident temporal link on just one side changes the sign of that side's coefficient, leaving a possible second side unchanged. Thus the corresponding entry of $v$ vanishes. Full support justifies these variations. Independent vertex gauges on the selected rows preserve the law and metric and $F_i$ is invariant.

By separation $E[F_{i-1}\mid d,x]=F_i(x)$, including the final single-row case. The derivative acts on the exterior tilt only. Applying the covariance inequality componentwise gives
$$
             \mathcal E(F_i)\le\beta(v_{i-1}-v_i).                     \tag{2}
$$
Here energies of vector-valued functions sum over components. There is no dimension factor. In particular the projected mass to bound may be taken on the **selected rows alone**. For any $\gamma>0$ set $q=(1+\gamma/\beta)^{-1}$ and
$$
 B_i=\tfrac12\int_0^\infty E_D\|\mathbf1_{(0,\gamma)}(L_{i,d}) F_i\|_{L^2(\mu)}^2dt
$$
with $L_{i,d}$ the operator of the row form. The integrals are bounded by $J_i$. The projections are measurable by continuous resolvent dependence locally in the parameters, after conjugation to fixed Haar space, and bounded pointwise approximation of the spectral indicator. Applying (2) off that band and iterating, for $1\le s<N$,
$$
 \boxed{\quad g(M):=\log\operatorname{Tr}R^M\le J_N
 \le q^{N-s}J_s+(1-q)\sum_{i=s+1}^N q^{N-i}B_i.\quad}               \tag{3}
$$
The first inequality follows from the positive square-root joint kernel $R^{M/2}/\sqrt{\operatorname{Tr}R^M}$ as in EN57. The weights on all projection errors together are below one. Alternatively, on any steps where $B_i\le(1-\epsilon)J_i$, (2) gives $J_i\le J_{i-1}/(1+\epsilon\gamma/\beta)$. Elsewhere use monotonicity. This requires a fixed fractional escape, with no absolute exponential tolerance per step.

### Initial information from the three gaps

For any integer $s<M/2$, $s\ge1$, one may also use
$$
 J_s\le 2g(2s)+g(2M-4s)-2g(M).                                      \tag{4}
$$
All periods use the **same** side, coupling and normalization. In the original period-$M$ law write $f(k)=E\log R^k(X(0),X(k))$, with $X(k)$ the spatial row at $k$ and $R$ here in Haar coordinates. The joint row density along a list of cuts is the product of the intervening kernels divided by $e^{g(M)}$. Thus
$$
 \begin{aligned}
 J_s&=2f(s)-f(2s)-f(M)+g(M),\\
 I(X(-s);X(s)\mid X(0))&=f(M-2s)+f(M)-2f(M-s),\\
 D_k&=f(M-k)-f(k)+g(2k)-g(M).
 \end{aligned}
$$
Here $D_k$ is the divergence of the two rows $k$ apart under the true law from the opposite rows of period $2k$. Adding the first two lines and $2D_s+D_{M-2s}$ gives the right side of (4) exactly. The conditional information and divergences are nonnegative. In particular at $s=M/3$ for divisible periods use $3g(2M/3)-2g(M)$, and at $s=M/4$ use $2g(M/2)-g(M)$. The arithmetic mean period $2M/3$ maximizes the shortest one in (4). This estimate can be combined directly with AN57 (1). Neither (3) nor (4) replaces the missing thermal upper by stationary probability.

## 3. A sufficient estimate with no inverse metric

Write $D_0$ for the ordinary row gradient, $D_0^*$ its weighted adjoint for the chosen row measure, and $\nabla$ for the product covariant derivative of vector fields. For smooth tangent fields put
$$
 \mathcal H(W)=E\left[\|\nabla W\|_{\rm HS}^2+(2+18\beta)|W|^2\right].
$$
For stationary §1 set $b=2$ and for thermal §2 set $b=1$. Then
$$
       b\beta E G(W,W)+\|D_0^*W\|^2\le\mathcal H(W).               \tag{5}
$$
Indeed the negative log row density is $V=\beta H-b\log A+\mathrm{const}$, where $A(x)$ integrates the exterior tilt. In §1 this follows from the Perron equation for $\psi$ and in §2 $H$ sums over the selected rows. The covariant Hessian of $\log A$ is $\beta G$ minus the radial correction $\beta\sum_e x_e\cdot E[S_e\mid x]|W_e|^2$ evaluated on $W$. Its radial term after multiplying by $b$ costs at most $2\beta|W|^2$. Each spatial plaquette contributes at most $(\sum_{e\in p}|W_e|)^2$ to the Hessian of $H$, by differentiating the quaternion product twice along link geodesics. Four spatial incidences give $16|W|^2$. Finally, in an orthonormal frame weighted integration by parts gives
$$
 \|D_0^*W\|^2
 =E\left[\sum_{i,j}(\nabla_iW_j)(\nabla_jW_i)
 +(\operatorname{Ric}+\mathrm{Hess}\,V)(W,W)\right].
$$
To obtain this formula differentiate $-\operatorname{div}W+dV(W)$ along $W$, commute the divergence and derivative (giving Ricci), and integrate the divergence term, canceling the derivative-of-$W$ drift. Bound the sum by the squared Hilbert–Schmidt norm and use $\operatorname{Ric}=2I$ on the product of unit three-spheres. This proves (5) including nongradient fields.

For $0\le r<1$, $C>0$, integer $j\ge1$, try
$$
 \|D_0^* W-h\|^2\le r^2\|h\|^2,\qquad
 \mathcal H(W)\le Cj\|h\|^2 .                                      \tag{6}
$$
The stationary test takes every centered unit invariant transfer eigenvector $h$ with positive eigenvalue $\rho$. Pair $D_0^*W$ against $Kh=\rho h$ and use Cauchy in the metric, (5) and §1. Then
$$
 (1-r)^2\rho^2\le (Cj/2)(1-\rho^2).
$$
For the thermal test take $h=F_i$ and integrate both sides of each inequality in (6) with $\tfrac12 E_Ddt$, allowing fields componentwise and label dependent. Pair against $F_i$, using integrated Cauchy, (5), (2). This gives
$$
 (1-r)^2 J_i\le Cj(J_{i-1}-J_i).
$$
Only this actual vector source is required. For either test one can work by completion of smooth fields in the indicated norms. Setting $r=1$ admits the useless zero field.

## 4. Limits and adverse tests

Under the stationary (6) uniformly on an unbounded sequence of cubes at fixed coupling, take a common stationary volume limit first as in CP57 §3. Then refine with $j\to\infty$, $aj\le D_*<\infty$ and common $r,C$. On a nontrivial matched total system with convergent means and reflected Grams and strongly continuous time evolution, the norm ratio on the vacuum complement over every physical increment $\tau>0$ is at most $\exp[-(1-r)^2\tau/(CD_*)]$. Indeed use the finite-volume power on stationary centered vectors, take limits at fixed times, extend by density and send the waiting time to zero by continuity. This excludes another invariant there. Identification with arbitrary other Gibbs limits does not follow.

For the thermal route take $M=2mj$, $n=2M$, $m/\log(2+\beta j)\to\infty$, $j\to\infty$, $\beta\ge2$. If (6) holds at a fraction at least $\theta>0$ of steps $2,\ldots,N$, then (3)'s one-step argument and EN57's area give
$$
 g(M)\le\exp[-\theta(1-r)^2m/C+o(m)] .
$$
The same upper exponent holds for $e^{g(M)}-1$. Under [HD54](hard54.md), [PE55](period55.md) and [PB55 §5](pinned55.md) with the volume-first enlargement and common matching inputs of AN57 §3, the rate is at least $\theta(1-r)^2/(2CD_*)$. Both routes apply after arbitrary waits. Neither uniform premise is established.

* Outside Wilson take a stationary Gaussian oscillator with $\rho=e^{-u}$, variance $s_0^2=1/(2\beta\sinh u)$. The conditional variance of the next point is $\rho/\beta$. Thus $G=\rho$ and the centered Gaussian Poincaré eigenvalue for this metric is $1/(\rho s_0^2)=\beta(\rho^{-2}-1)$ by the Hermite expansion. Equation (1) is sharp at the first level. For $u=c/j$ it gives the desired scale. Tensor an independent oscillator at $u=j^{-2}$ or $1/n$ with $n/j\to\infty$. The fast tests are unchanged, but the slow normalized coordinate violates any common $c'\beta/j$ lower. An arbitrarily small nonzero coefficient in a mixed signal still dominates after sufficiently long waits.
* For the Gaussian circle the selected coordinate covariance at any label has norm at most $2s_0^2\coth(Mu/2)$ by summing the periodic images $s_0^2\sum_k\rho^{|i+kM|}$ and conditioning. The image sum solves the cyclic precision equation with diagonal $2\beta\cosh u$ and off-diagonals $-\beta$. Given the selected rows, each remaining adjacent edge contributes $\beta$ times the square of its free endpoint to the precision form. Hence $|S(z)|^2\le2\sum_{\rm incident} z_e^2$ implies $G\le2I$, also with the nonnegative observation precision. Therefore the row gap is at least $\beta\sinh(u)\tanh(Mu/2)/2$, enough for $u=c/j$ on these shapes. The Gaussian channel includes its quadratic likelihood term. A frequency $1/n$ forces $g(M)=-\log(1-e^{-1/2})$ and fails the required thermal decay.
* For a positive reversible bit with stationary rare mass $p$ and transition $\rho I+(1-\rho)\mathbf1(1-p,p)$, let $p\downarrow0$ and $M(-\log\rho)\to0$. At $s=M/3$ the three thermal records approach a common fair bit by the cyclic kernel product. Thus $J_s$ and (4)'s upper both tend to $\log 2$. The ordinary stationary information is at most the binary entropy of $p$, tending to zero. Dropping such a sector or replacing (4) by its stationary counterpart gives a false pass. This discrete test concerns (4), with no metric assigned to the bit.

### A scale exclusion on Wilson itself

If a centered physical row vector of norm at most one retains squared norm at least $q_0>0$ after $w$ steps, then $\rho_1^{2w}\ge q_0$ on that same stationary cube. Thus
$$
 \lambda_1\le\beta(q_0^{-1/w}-1),\qquad
 \frac{2(1-r)^2}{Cj}\le q_0^{-1/w}-1
$$
where the second bound assumes the stationary test (6). One can instead use a fixed-cutoff volume limit of such vectors with bounded initial norms and a limiting lower, taking a limsup on the eigenvalue upper. In particular a buffered lower at $w\gg j$ defeats these proposed lower estimates with common positive constants.

For the thermal test, suppose the signal is given on a translation-invariant Gibbs state as in [PB55 §5](pinned55.md), and set $L=M\log(1/q_0)/(2w)$ for squared norm survival after $w$ steps. If the seed $e^{g(M)}-1$ passes $1/44$, the same rate comparison through PB55 gives $e^{g(M)}-1\ge e^{-3.775-L}$. If it fails, use $1/44$. Thus for $k$ successful integrated steps of (6),
$$
 k\log\left(1+\frac{(1-r)^2}{Cj}\right)
 \le \log(2B_{\rm area})+\max\{\log44,3.775+L\}.
$$
Indeed $g(M)$ is at least half the minimum of those two positive lower bounds, and its upper follows from §3. At $w/j\to\infty$ and fixed $q_0>0$ this rules out even a fixed fraction of successful steps in §4's thermal regime. This is a conditional exclusion using an actual signal, with no assertion about its scale at the sought matching.

## 5. Interface tests and sources

* In AN57, writing $d_N=v_N$ charges the prediction of the single antipodal row once. The other parity still sees both adjacent rows in $X_{N-1}$. The constant zero predictor at $N+1$ is admissible and the last squared predictor error is $(d_{N-1}+d_N)/4$. The concatenated Hessian norm estimate $\sqrt{28}\beta$ counts two time-adjacent spatial neighbors and the rectangular temporal block with row and column degrees four and six. A unary tilt at the initial row changes neither conditional factorization nor the cross derivative. CP57's $2\beta$ instead comes from the open gauge choice including both Perron factors. Neither argument permits deleting the holonomy on a thermal ring.
* In SS57, $\int_0^\infty(pe^{-tp}-qe^{-tq})^2dt=(p-q)^2/[2(p+q)]$ pointwise. In the crossing case $xy\le1\le x$ of the prefix inequality, writing $u=1/x$ gives the displayed remainder $3-4y/(u+y)-(2-y)u$. Bounding it by $3(1-\sqrt{y(2-y)})$ suffices since $0<y\le1$. For the double telescope, reversing the inner order puts the single current letter first so that subsequent conditional averages use the actual joint prefix. The negative binary association in SS57's sharpness test does not prove sharpness among opposite rows with positive semidefinite transfer. In that case the joint density kernel is positive semidefinite by the tensor square of a Gram representation. Identical binary tests on the two rows then have nonnegative covariance. This distinction leaves SS57's upper intact.
* The stationary rare-bit counterexample above also tests the heat implication. With a complete opposite pair, the square-root kernel has norm squared $e^{-g(M)}$ and the assignment affinity is $e^{g(2M)-2g(M)}$ by composition. The full thermal normalization counts a hidden near-invariant regardless of its stationary weight. HD54 uses the excited trace on shape $n=2M$ at this same $M$. At $n=4M$ one needs the extra step to period $2M$, on that cube. No directional estimate on one finite side justifies the stationary volume step alone.
* Search of the default branch for “thermal mutual information”, “spectral gap annulus”, “Fisher metric Wilson” and “row divergence Poincare” returned no matches. Open PR searches with thermal assignment, Wilson entropy, Wilson Poincaré and conditional Fisher metric found only [#10124](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/pull/10124) on Born statistics. Used the supplied branch notes above, [GA30](activation30.md), [ST56](stationary56.md), [TT57](tensor57.md) and [PE57](period57.md). The angular and entropy comparisons here do not discharge GA30's zero sector or its matching hypotheses.
* Shuchen Li and Ilias Zadik, [§6.1 (48)–(51), §6.2 pp. 31–33](https://arxiv.org/pdf/2611.05831#page=31), use the posterior risk decomposition, strong log-concavity at positive Gaussian precision and a contraction step. The Wilson row has no supplied log-concavity. The variance loss in (2) is instead bounded below via the exact derivative in the conditional Wilson tilt. Pierre Del Moral, [p. 10 (4.16)–(4.17)](https://arxiv.org/pdf/2504.18822#page=10), records Hessian differences as transformed conditional covariance differences for linear Gaussian reference bridges. Neither Sinkhorn convergence nor a Gaussian bridge reference is used.
* Isaac H. Kim, [Global Markov property of quantum Gibbs states, pp. 4–6 (7), (13)–(15)](https://hexagonmath.org/pdf/2612.03328v1#page=4), uses an ordered factorization norm on one strip edge, Hilbert–Schmidt normalization on the other and an integral controlling the boundary derivative. The full text here was available through this mirror. Direct arXiv PDF access failed and archive identity is unverified. The quantum conditional-information target does not give the ordinary unconditioned information in (3). In particular classical separation can be exact while the one shared bit in §4 survives. Equation (4) keeps the nonnegative conditional-information term as a subtraction. No external analytic result is assumed.

[Finite diagnostics](critic58.py) · [output](CRITIC58.txt). Run with NumPy and SciPy via `OPENBLAS_NUM_THREADS=1 python3 -B critic58.py`. The heat identity uses five spacings and a disappearing stationary bit. Gaussian matrix inversion tests (1)–(2). For a Wilson conditional calculation hold all links fixed at identity except one spatial column at three successive times on a circle of period at least six. The middle $x$ has four fixed staples and the neighboring free links have five each. Integrating them gives row density proportional to $e^{4\beta x_0} [2I_1(a)/a]^2$ with $a=\beta|x+5e_0|$. This spherical integral follows by expanding against $2\sqrt{1-z^2}/\pi$ on $[-1,1]$. Differentiate to obtain the first two moments. For $W=\nabla x_0$ compare (5)'s exact pre-bound identity by 64- and 128-node quadrature. Omitting one covariance cost is detected at all three couplings. The diagnostics test finite normalizations only.

**Next estimate.** Construct the fields in (6) under the one-row law with both the first derivative and the amplitude priced. For a thermal attempt test on a positive fraction of the radii, using the integrated actual $F_i$ at the selected rows. A proposal passing the slow independent Gaussian coordinate or the disappearing thermal bit must be rejected. No such uniform construction has been obtained.
