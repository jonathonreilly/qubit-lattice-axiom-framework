# HF246. Moving both rows and testing every signed spatial action phase

28 December 2026 UTC. Use [MS246 (1)](split246.md) on the genuine stationary bond $(X,Y)$, $d=1$, of the four-dimensional isotropic Wilson SU(2) law, even spatial side $s\ge8$, $\beta\ge4$, time infinite first. Probability Haar, cost $\beta(1-\operatorname{Tr} U_p/2)$ once per face. The bond density $e^{-V}$ uses both spatial half weights, the actual two Perron ends and divisor $\lambda$ in temporal gauge. Its gradients include the end factors. Read the physical transfer $P$ on spatial gauge invariants only. No empirical premise.

## 1. One continuous motion as a test of the whole physical edge

Give all links on the bond independent standard normal tangent velocities and run the exact Hamiltonian flow with potential $V$ and the unit round metrics. Write $X_u$ for the first row at auxiliary time $u$. This is neither Euclidean lattice time nor an independent draw at each instant. Take $T$ independent exponential of rate $\sqrt t$, $t>0$. For a row reading $f$ write
$$
 J_t(f)=\tfrac12 E|f(X_T)-f(X_0)|^2.
$$
For a real centered invariant eigenunit with $Pf=e^{-E}f$ one has
$$
 \boxed{\qquad
 \frac{J_t(f)}{1-J_t(f)}
 \le \frac{a+t}t(e^{2E}-1),\qquad a=(\beta-1/100)/2 .
 \qquad}                                                        \tag{1}
$$
No derivative of the reading is required. The whole experiment is on **one** stationary bond. Freezing the other neighbors and running the interior flow for the same duration would be a different test.

Indeed in canonical coordinates the Hamiltonian vector field has zero divergence by commutation of mixed derivatives and preserves its energy. Compactness of the base and the energy bound give global flow. The Gibbs measure in these coordinates disintegrates as $e^{-V}$ times the stated normalized Gaussian velocities by the metric determinant. The flow gives a strongly continuous unitary group on this measure, first by continuity on compactly supported continuous readings and then by density. Let $D$ be its skew-adjoint derivative, $B=D^*D$. For any phase space reading $F$ the analogous half squared difference is
$$
 \mathcal J_t(F)=\langle F,B(B+t)^{-1}F\rangle
 =\inf_h\{\|F-h\|^2+t^{-1}\|Dh\|^2\}.
$$
The first equality integrates $1-\cos(\omega u)$ against the exponential clock on each spectral frequency $\omega$ of $-iD$. The second is scalar completion of squares. For position trials $h(X,Y)$, $\|Dh\|^2=E|\nabla h|^2$ by Gaussian covariance. Restricting to these trials gives $J_t(f)\le\langle f,K_{1,t}f\rangle$, hence (1) by MS246. In particular, writing $W(f)=\langle f,(1-P)f\rangle$,
$$
     J_\beta(f)\le 3W(f),\qquad J_{\beta/m}(f)\le(m+2)W(f)
                                                                    \tag{2}
$$
for all invariant row readings by MS246's operator bound and $1-P^2\preceq2(1-P)$, including constants and complex inputs.

For $m\to\infty$, $s/m\to\infty$, $\beta\asymp\log m$ as a running hypothesis, a lower $\liminf J_{\beta/m}(f)\ge c\in(0,1)$ on **one true slowest** centered invariant eigenunit suffices for $\liminf m E_{\min}\ge c/(1-c)$. If tested only when $E_{\min}\le 1/m$, take the minimum with one. A resulting lower $b>0$ gives squared retention at most $e^{-2b+o(1)}$ over $\lfloor m\rfloor$ steps for every centered invariant survivor after every wait. A total strongly continuous unselected match identifying constants is still needed in the limit.

## 2. A uniform lower on an extensive class, including rare tilts

The following lower uses the Wilson spatial action. Let
$$
 \Phi(X)=\sum_p c_p H_p(X),\qquad H_p=\beta(1-\operatorname{Tr}U_p/2),
 \qquad \sum_p c_p^2=1
$$
for **any real array on elementary spatial faces**. For absolute $\varepsilon,\delta>0$, every real invariant row unit $f$ with $W(f)\le\varepsilon$, every $z\ge1$ and $0<t\le\beta$,
$$
 \boxed{\qquad J_t(e^{iz\Phi}f)\ge\delta .\qquad}                 \tag{3}
$$
In particular if $W(f)=o(1/m)$, then uniformly over the same coefficients and frequencies
$$
 E\{ f(X_0)^2 |e^{iz\Phi(X_T)}-e^{iz\Phi(X_0)}|^2\}
                   \ge 2\delta-o(1)\qquad(t=\beta/m).             \tag{4}
$$
This follows by the triangle inequality and (2). Thus a hypothetical collapsing unit sees actual changes in **every** such phase under its own squared weight, regardless of rarity. By (2) at $t=\beta$ the modulated unit also pays $W(e^{iz\Phi}f)\ge\delta/3$ on the original transfer. The lower applies to the full modulated signal before subtracting its mean, which does not affect the forms.

### A lower probability that does not use a bounded test assumption

For each $p$ with $c_p\ne0$ select an edge $e$ of $p$ and write $l$ for its opposite. Under the probability weighted by $f(Y)^2$,
$$
        \Pr\{|\nabla_e\Phi|<u\sqrt\beta|c_p|\}\le C u .          \tag{5}
$$
Extend by one preceding stationary row so $X$ is interior, and condition on every link except $X_l$. The tilt does not affect that conditional. Only the $p$ contribution to $\nabla_e\Phi$ varies with $X_l$. In a left orthonormal frame this contribution is $\pm\beta c_p$ times three orthogonal coordinates of an orthogonal transform of $X_l$, since multiplication by a fixed quaternion of norm one and inversion are real orthogonal operations. The conditional density is proportional to $\exp(\ell n\cdot X_l)$ with $0\le\ell\le6\beta$. Project the three-vector on one unit direction orthogonal to the transformed $n$. Its unscaled scalar density is at most $C\sqrt{1+\ell}$, uniformly over translations. Indeed slicing the sphere gives an unnormalized density proportional to $\sinh(\ell\sqrt{1-r^2})/\ell$ at coordinate $r$, with continuous limit at zero tilt. The spherical normalizer is at least $ce^\ell(1+\ell)^{-3/2}$ by a cap. This proves (5), the local calculation of [CC246 §3](critic246.md).

Choose fixed small $u$ so the expected sum of $c_p^2$ on failed tests is at most $1/8$. With probability at least $3/4$ the successful weight is at least $1/2$. Each spatial link is selected at most four times, hence
$$
      \Pr_{f(Y)^2}\{|\nabla\Phi|^2\ge u^2\beta/8\}\ge3/4 .       \tag{6}
$$
This uses no independence across the faces and no pointwise bound on $f$.

### The force in the tested direction

Let $A$ be the joint gradient generator of MS246 and use the real optimizer $w=\beta(A+\beta)^{-1} f(X)$, with the constant included. It is smooth for smooth input. For general inputs use approximation in the first Sobolev domain of the form. At fixed parameters the joint density is smooth and strictly positive. By (2)'s proof,
$$
 \|w\|\le1,\qquad \|w-f(X)\|^2+\beta^{-1}E|\nabla w|^2\le3W(f).
$$
In particular $\|w-f(Y)\|\le(\sqrt3+\sqrt2)\sqrt{W(f)}$ and (6)'s event has weight at least $1/2$ under $w^2$ for small fixed $\varepsilon$. These assertions follow by density for general $f$.

On the position manifold the quadratic form $\operatorname{Hess}V$ is bounded **above** by $24\beta$ times the metric. To see this add one stationary row on either side of the bond. Along a unit-speed product geodesic in $(X,Y)$ every incident plaquette contributes second derivative bounded by $\beta$ times the square of the sum of the link speeds on it, by the product rule and round acceleration. Each moving link belongs to six faces and each face has at most four moving factors. The end multipliers are fixed. Taking minus log after integrating the added rows subtracts a conditional variance from the averaged second derivative. A lower curvature bound does not follow.

Put $b=\sqrt\beta\,\nabla\Phi/(\beta+|\nabla\Phi|^2)$, zero on the second row. Then
$$
 |b|\le1/2,\qquad |b||\nabla\Phi|\le\sqrt\beta,\qquad
 \|\nabla b\|_{\rm HS}\le C\sqrt\beta .
$$
Indeed each face Hessian has boundedly many blocks of norm $O(\beta)$ and each block occurs boundedly often, so $\|\operatorname{Hess}\Phi\|_{\rm HS}\le C\beta$ by the squared coefficient normalization. The derivative norm of the vector rescaling is at most $1/\sqrt\beta$.

For any smooth vector field $l$ let $\delta_V l=-\operatorname{div}l+\nabla V\cdot l$. With Gaussian tangent velocity $v$,
$$
 \begin{split}
 \|\delta_V l\|^2
 &=E\{\operatorname{tr}[(\nabla l)^2]+(\operatorname{Ric}+\operatorname{Hess}V)(l,l)\}
 \le E\|\nabla l\|_{\rm HS}^2+(2+24\beta)\|l\|^2,\\
 \|D(l\cdot v)\|^2
 &=2 E\|\operatorname{sym}\nabla l\|_{\rm HS}^2+\|\delta_V l\|^2.
 \end{split}                                                       \tag{7}
$$
For the first equality pair $l$ with the gradient of its weighted divergence adjoint. Commuting the two derivatives of the vector field gives the Ricci term and integrating the remaining derivative gives $\sum_{ij}\nabla_i l^j\nabla_j l^i$, with the density drift canceled. Each unit three-sphere has Ricci tensor twice its metric. For the second, the flow derivative is $\langle\nabla_v l,v\rangle-l\cdot\nabla V$. Its conditional mean is $-\delta_V l$ and the centered quadratic variance is the Gaussian fourth-moment pairing displayed above. Apply (7) to $l=w b$. The bound is $C\beta$, independent of the number of sites.

### Use the signed pairing before taking norms

Set $U=e^{iz\Phi}w$ and $\psi=i e^{iz\Phi} w b\cdot v$. Then $\|\psi\|\le1$ and $\|D\psi\|^2\le C z^2\beta$ by (7) and $E_v|(v\cdot b)(v\cdot\nabla\Phi)|^2\le3\beta$. Since $w$ is real,
$$
 \operatorname{Re}\langle DU,\psi\rangle
       =z\sqrt\beta E\!\left[w^2\frac{|\nabla\Phi|^2}{\beta+|\nabla\Phi|^2}\right]
       \ge c_0 z\sqrt\beta .
$$
Here $c_0>0$ follows from (6). Skew-adjointness and Cauchy in the variational formula give
$$
 |\langle DU,\psi\rangle|^2\le\mathcal J_t(U)(\|D\psi\|^2+t\|\psi\|^2).
$$
Indeed pair $U-h$ against $-D\psi$ and $Dh$ against $\psi$. The velocity polynomials here lie in the flow derivative domain by smooth energy cutoffs and Gaussian tails. The resulting absolute lower on $\mathcal J_t(U)$ persists for $e^{iz\Phi}f(X)$ by the seminorm triangle inequality and $\sqrt{3\varepsilon}$ error, decreasing $\varepsilon$ once. This proves (3).

## 3. Spectral consequence, replication and falsification

For the **complex** invariant band projection $\Pi=1_{[1-\eta,1]}(P)$, any real unit in its range, and all the phases of §2,
$$
           \|\Pi(e^{iz\Phi}f)\|^2\le1-\delta/4
$$
for $\eta\le\min(\varepsilon,\delta/12)$. Indeed the projected part has $J_\beta$ seminorm at most $\sqrt{3\eta}$ by (2) and the complementary part has seminorm at most its norm. This excludes near-exact conversion of a hidden slow vector into another by any one such phase. It does not exclude a small but nonzero overlap or a vector outside all these modulations.

For the Gaussian bond of MS246 with covariance $\sigma^2\left(\begin{smallmatrix}1&r\\r&1\end{smallmatrix}\right)$, $\sigma^2=r/[\beta(1-r^2)]$, the sum and difference coordinates are independent oscillators with squared frequencies $\omega_\pm^2=1/(\sigma^2(1\pm r))$. For $f=X/\sigma$,
$$
 J_t(f)=\sum_\pm\frac{1\pm r}{2}\frac{\omega_\pm^2}{t+\omega_\pm^2}.
$$
This follows by the cosine solution and integration against the clock. At $t=\beta/m$, $r=e^{-g/m}$, it tends to $g/(1+g)$ for fixed $g>0$, saturating the limit of (1) with the flat constant $\beta/2$. At $g=1/m$ it tends to zero. The simple-vacuum comparison with physical energies $1/j$ in MS246 therefore fails the decisive uniform lower on the slowest unit and its fixed-increment loss fails after late waits. Deterministic travel time could miss an oscillator at a full period.

The modulation lower need not discriminate these controls. Append independent fast Gaussian coordinates with unit variance and frequency one, taking $\beta=1$ in this comparison. For every phase of a unit linear combination of the fast coordinates, at frequency $z\ge1$, its endpoint correlation conditional on duration $u$ is $\exp[-z^2(1-\cos u)]$. For an independent real slow unit the modulated correlation at each $u$ is at most this value by Cauchy. At rates $\sqrt t\le1$ the clock has a fixed positive chance of $\cos u\le0$, by summing the intervals $[\pi/2+2j\pi,3\pi/2+2j\pi]$. Thus a lower like (3) coexists with either physical edge and with an extra static sign. This is a comparison of the inference only.

The motion uses exponential travel times as in Nawaf Bou-Rabee and Jesús María Sanz-Serna, [Randomized Hamiltonian Monte Carlo](https://arxiv.org/pdf/1511.09382), pp. 4 and 20–21, equations (26)–(29). Their Gaussian calculation uses fresh momenta and independent exponential durations. We use a single exact trajectory on the curved product with the true bond potential and derive its comparison directly. No convergence theorem for a numerical integrator is used. Main and open-PR searches for Wilson randomized Hamiltonian and Wilson kinetic lift found no corresponding step.

The common-label distinction in [ME246 §6](mask246.md) matters here too. For independent copies the bond normalization is $\lambda^{-n}$ for $n$ copies. Giving them one clock retains the product of their **conditional** correlations before averaging. It need not give the product of unconditional correlations. Each fresh trial for $J_t$ needs the stationary bond, fresh velocities and clock. At $|f|\le B_0$ its half squared difference lies in $[0,2B_0^2]$, so $\lceil2B_0^2/(J_t\epsilon_0^2\eta_0)\rceil$ independent trials suffice by Chebyshev for relative tolerance $\epsilon_0$ with failure probability $\eta_0$ when $J_t>0$. Exact flow and samples are assumptions of this cost comparison. No such uniform bound for rare normalized units follows.

### An event version with no bounded-density restriction

At $t=\beta/m$ put $h=\inf_A\Pr(X_T\notin A\mid X_0\in A)$ over invariant row events of mass in $(0,1/2]$. Then $J_t(f)\ge h^2/2$ on every real centered invariant unit. Indeed the endpoint pair is exchangeable by momentum reversal. For nonnegative invariant $u$ supported on an invariant set of mass at most half, integrate the crossing of $\{u^2>r\}$ over $r$. This gives $2h\|u\|^2\le E|u_0^2-u_T^2|\le\sqrt{2J_t(u)}\,2\|u\|$. Use the two parts about a median of $f$. Their squared differences sum to at most the original squared difference, and their squared norms sum to at least one. Thus a uniform positive $h$ would suffice, including on all rare sets. The Gaussian collapsing unit above forces $h\to0$ by this very bound.

**Decision.** Test the slowest unmodulated unit at $t=\beta/m$. Equations (3)–(4) use the actual spatial action and remove a possible source of slow behavior, freezing of a spatial action phase on the rare support. The fast-coordinate control shows why a lower on the modulations cannot replace the required lower on the original signal. [CB246](critic246_bond.md) also blocks the converse in smooth alternative spatial weights. Seek a bound on exit from invariant row events under the **joint** motion, allowing sets of vanishing measure. Neither this bound, [GA30.5](activation30.md#limits-and-discrimination), nontrivial interacting matching nor vacuum uniqueness is established. [Finite checks](flight246.py) cover the projected response, frequency cost, common clock and signed divergence identity. Same-family working argument only.
