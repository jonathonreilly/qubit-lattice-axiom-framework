# MF70. A color-invariant Maxwell sector in every stationary Wilson state

19 December 2026 UTC. Input 77094137a. OpenAI, owner-specified lane identifier GPT-6.3-Astra/max gap-20261215-mini63. Working proof on [PL70](plane70.md), [RT70](rate70.md), [XC70](cross70.md) and their inputs, awaiting independent verification.

Use the ordinary four-dimensional isotropic pure SU(2) Wilson Gibbs rule with probability Haar, half trace and $\lambda=\sqrt\beta\to\infty$. Choose **any** translation-invariant infinite-volume Gibbs law at each coupling. In particular one may select joint translation-ergodic phases before taking a scaling limit. Take $m\to\infty$ lattice units per physical unit with
$$
              m\le C\beta^{2/5}/\log^{A_0}(2\sqrt\beta)             \tag{1}
$$
for sufficiently large fixed $A_0$. Fixed factors and rounding are allowed by increasing the log power once. We obtain the following finite-dimensional laws and their reflected completion.

On a coordinate three-plane normal to axis $k$, smear the faces of orientation $ij$ **tangent** to the plane using $m^{-1}b(x_\parallel/m)$ at their bases, $b$ smooth and compactly supported in the three coordinates. Place the plane at the nearest lattice location to the specified physical coordinate, allowing bounded rounding errors. Sum the transported $\lambda\operatorname{Im}U_{ij}$ in deterministic paths as in PL70 with fixed physical box and common root. Take any finite list, allowing intersecting planes, different normals and general real linear combinations. The joint three-color law tends to the centered Gaussian with independent equal colors and scalar covariance
$$
        \mathcal C(q,q')=
        \int_{\mathbb R^4}
        \frac{\overline{\iota_p\widehat q(p)}\cdot
                            \iota_p\widehat q'(p)}{|p|^2}
                                      \frac{d^4p}{(2\pi)^4}.        \tag{2}
$$
Here $q$ is the two-form distribution $b(x_\parallel)\delta(x_k-a)\,dx_i\wedge dx_j$ for the indicated plane, $\iota_p$ is contraction with $p$ and the transform uses $e^{-ip\cdot x}$. This is the Euclidean free Maxwell curvature covariance. We use the **simultaneous** $\mathrm{SO}(3)$-invariant bounded functions of the colors for gauge-invariant observations. The full color law is an auxiliary way to specify them.

In particular **no positive gap** is possible on the completion containing the specified buffered magnetic readings at (1). With a jointly ergodic phase at each cutoff, the vacuum on the whole normalized buffered completion of MA63 is simple. This gives one nonzero gapless sector of actual Wilson limits. It does not identify a Yang–Mills continuum at the physical running of the coupling.

## 1. The characteristic equation

First work in PL70 (1), taking its log exponent large enough. Its first-norm change of paths on a plane for the specified families holds by XC70 §4. Bring every face to a common monotone dyadic grid on a box of side $O(Km)$ with margin, $K$ a large fixed dyadic. To move the root append one common trunk to all the new paths. The resulting vector law is the same as without this trunk. Indeed the joint law in either root is rotation invariant by finite vertex gauge invariance. The rotation average of any bounded continuous test is unchanged pointwise under a common rotation even if it depends on the configuration. This argument would fail for independent rotations of members of the list.

Write $q_m$ for a linear combination of the lattice arrays with fixed color coefficients. The estimates [RT70 (4)](rate70.md) hold for $q_m$ and each individual plane test with the same proof. In detail, the first difference of the Green kernel sums to at most a logarithm on **each** plane. For a tangential marked face, only coordinates in its plane change when bringing generators to its base. At dyadic side $u$ there are $O_K(m^3/u)$ nearby sites crossing a tangential seam. A fixed normal coordinate on a seam creates no change of normal bit between those paths. Thus the direct error is $\lesssim m/\lambda$. The bound of PL70 (5) works with any normal for the path derivative. All sums here are finite in the number of sources. The outer tree can be the ordinary one for this calculation. No electric insertion is required.

Integrating by parts by DLR gives the scalar characteristic equation in RT70 with variance $\langle Pq_m,q_m\rangle$ (summing colors), error at most $C/K^2+o_K(1)$ on $0\le t\le1$. In solving the equation the integrating factor from a point $t$ to 1 is $\exp[-(1-t^2)\langle Pq_m,q_m\rangle/2]\le1$. Thus it suffices to take the limit for each $K$, then send $K$ to infinity. The replacement by the desired paths uses the Lipschitz bound on the exponential. No uniform integrability of a square is deduced from a first norm.

## 2. Smaller lengths, including arbitrarily slow growth

For completeness suppose $\lambda\ge m^{151/100}$. We give the local bounds needed for §1 without requiring $m\ge c\lambda^{1/2}$ or even comparable logarithms. In this section $\lesssim$ loses powers of $\log(2m)$ only. For $\lambda\le m^2$ use SR40 through $O_K(m)$ and for $\lambda>m^2$ use CT34 §6 at reduced radius comparable to $m$, both via XC70. Thus scaled loops of side $s\le C_Km$ cost $\lesssim\sqrt s$ for the required orders after sorting. Take inner radius $T\asymp m^{3/4}$ with $T^2\le\lambda$. The centered singleton of CT34 (8) has second-norm residual $\lesssim T^{-2}$ and the true derivative still uses $\lambda$. We need only first-norm product errors, so Cauchy suffices against that residual.

* For changes of paths on a plane or in a full box, the weights $W$ have first norm $O_K(m^2)$ and $\|K_T*W\|_2\lesssim m$ by PL70 (5) or Young. The rotation difference and its scaled gradient have norms $\lesssim\sqrt m/\lambda$. In PL70 (3) the divergence thus costs $\lesssim m^{3/2}/\lambda$ by DA33.2. Each insertion in the product derivative brackets an aligned color with itself at identity. Undoing the alignment costs $\lesssim\sqrt m/\lambda$ by the loop bound, and the kernel is summable along the paths. The remaining cost is $\lesssim m^2(\sqrt m/\lambda)(T^{-2}+\lambda^{-1})$. On a single layer at the smaller weights $O(m^{-2})$, the second-norm change needed in the annular sum follows with the same divergence divided by $m$. For the residual at this normalization one can even use $|c|\le2$, costing $\lesssim m T^{-2}$, but this is borderline. Use instead the fourth-norm residual $\lesssim T^{-3/2}$ of CT34 §6 against the fourth-norm rotation difference, costing $\lesssim m^{3/2}T^{-3/2}/\lambda$. Together these costs are $o(m^{-1/2})$ on the layer. Thus XC70 (3)–(4) and the same lower and upper path average as PL70 §4 give the absolute constant for the full-box annulus.
* For the full-box local nonlinear sum use the expansion in [FP69 §2](force69.md) with weights bounded up to logs by $1/m$ before the factor $1/\lambda$. The scaled word $C_z$ costs $\lesssim\sqrt{s_z}$, $s_z$ its local side. The real errors cost $\lesssim m^3/\lambda^2$. The product derivative and residual after the centered expansion cost $\lesssim(m^3/\lambda)(\lambda^{-1}+T^{-2})$ by the same-color calculation, now using the centered offset for suffixes. For the divergence before division put $f=|w|\sqrt{s}$. Then $\|f\|_2\lesssim m$ by seam counts and $\|K_T*f\|_2\lesssim m^2$. In H37 (8) the reversed short pair costs $\lesssim m^2$ by (10). The full scaled gradient has second norm $\lesssim m^2$, the long part $\lesssim m^2\sqrt m/\lambda$. The bracket and final face cost $\lesssim m^4/\lambda$, and the transported curl norm is $\lesssim m+m^2\sqrt T/\lambda$ in each singleton's own frame. Consequently after division the squared bound is
$$
       \lesssim\lambda^{-2}\left(m^2+m^{9/2}/\lambda+
                      m^4/\lambda+(m+m^2\sqrt T/\lambda)^2\right)=o(1).
$$
* In the magnetic derivative of RT70 (4) the path insertion coefficient costs $\lesssim1/\lambda$. The residual now costs $\lesssim m^2/(\lambda T^2)$, the contraction $\lesssim m^2/\lambda^2$ and the divergence $\lesssim m/\lambda$. The direct error is unchanged.

All the errors above vanish with power slack. In particular no comparison of phase probabilities or unbounded-volume density is made as the coupling grows. Arbitrary $m$ in (1) may use a comparable dyadic box size in the estimates, retaining the true $m$ in the weights and positions.

## 3. Plane covariance and joint observations

The lattice variance is an integral of the squared curl adjoint divided by the lattice Laplacian symbol. Rescale momentum as $p/m$ on $[-\pi m,\pi m]^4$. For one plane its transformed weight times $m^{-2}$ tends to $e^{-ip_k a}\widehat b(p_\parallel)$ and is bounded by $C_j(1+|p_\parallel|)^{-j}$ for every $j$ by finite differencing. Each lattice derivative has symbol $e^{ip_i/m}-1$ or its conjugate with the incidence sign. After multiplying by $m$ it tends to the corresponding continuum derivative. The denominator after multiplying by $m^2$ is comparable to $|p|^2$ throughout the cube. Hence the integrand for that plane is dominated by
$$
             C_j(1+|p_\parallel|)^{-2j}
                       |p_\parallel|^2/(|p_\parallel|^2+p_k^2).
$$
This is integrable for large $j$, precisely using tangency. For mixed entries use half the sum of the two diagonal majorants after taking absolute values. The volume factor $m^{-4}$ cancels the two $m^2$ factors of the transforms. This proves convergence to (2), also for translated positions tending to prescribed finite points and bounded lattice offsets. Pointwise characteristic convergence for each linear combination proves the joint Gaussian law, allowing singular covariance.

For example take the rotation averages
$$
              \int_{\mathrm{SO}(3)}\exp\!\left(i\sum_j
                      \xi_j\cdot R M_j\right)dR
$$
for the measured vectors $M_j$. They and their products are bounded gauge-invariant cylinders. Their roots for a given product can be joined by deterministic trunks in a common box since each factor is invariant under that rotation. For reflections or signed permutations, a reversed face is the inverse based at a shifted corner up to transport of bounded length. Include this final connector in the paths and use the sign on the weight. Thus the limit holds for all translated and reflected products with the natural two-form action. For a future list use paths inside a common future box with positive buffer. Passing to a common grid in the proof imposes no extra support on the **original** readings.

Here is the scope of the field identification. The positive form (2) defines a real Gaussian linear family by completing the test space modulo nulls and taking independent standard normals in an orthonormal basis for each color. The Fourier representation puts this space in a separable $L^2$. Plane variables are continuous in mean square under translations by dominated convergence. Smooth compactly supported two-form smears are included in the completion. For each component choose a normal different from its two indices and integrate the corresponding planes, with smooth varying tangential bump, by Riemann sums in this norm. The same majorant works uniformly on the compact parameter interval, and testing the resulting Fourier integral gives the original smear. Conversely mollification in the normal approximates each plane variable in this norm. For supports strictly in the future both operations can retain a positive buffer. This gives the rotation-invariant part in **color** of the free three-color Maxwell curvature field for the indicated tests. Indeed ordinary exponential characters span a dense subspace of Gaussian cylinder $L^2$ by uniqueness of the finite Fourier transform of measures. Compact group averaging projects onto the invariant subspace. Reflection positivity and the time semigroup on these invariant tests are inherited from the Wilson pairings. The spacetime covariance in (2) is Euclidean covariant by the orthogonal transformation of contraction with $p$. No color-vector operator is asserted on the physical space.

## 4. The vacuum and the spectrum on the same phases

For any choice of jointly translation-ergodic stationary Gibbs states, [PH70 §§1,3](phase70.md) and [MA63 §4](match63.md) give a simple vacuum on the **whole** normalized buffered completion described there. The preceding bounded products embed isometrically after the reflected null quotient, because every finite Gram entry and the means converge. Their forward translates are the same in this embedding. This is a nonzero subspace, with an explicit obstruction to a gap.

Take $B=\Phi(M)$ of [RT70](rate70.md) on a row with nonnegative nonzero smooth bump, center by the actual mean and move to physical time $u>0$. At any delay $T\ge0$ the limiting reflected return is
$$
        e^{-v}\left(\frac{\sinh c(2u+T)}{c(2u+T)}-1\right),\quad
 \quad c(t)=\int e^{-t|p|}\frac{(p_1^2+p_2^2)|\widehat b(p)|^2}
                                   {2|p|}\frac{d^3p}{(2\pi)^3},
 \quad v=c(0).
$$
Integrate (2) in the normal frequency and then average two independent color directions as in MP69 §3. The return at zero is positive. As $T\to\infty$ it is asymptotic to a strictly positive constant times $T^{-8}$ by rescaling $p$ and using $\widehat b(0)>0$. Equivalently with $\rho$ the pushforward of the displayed measure by $|p|$, the energy measure is
$$
       e^{-2uE-v}\sum_{j\ge1}\frac{\rho^{*2j}(dE)}{(2j+1)!}.
$$
It has no zero atom and charges every interval $(0,h)$, $h>0$. This argument uses neither the finite-volume secant nor the endpoint criterion. The gapless signal persists for **every** sequence of these phases, even ones of vanishing mixture weight. A missing phase selection cannot turn this particular scaling into the requested gapped theory. The status of a different scale, especially one with logarithmic bare running, is open.
