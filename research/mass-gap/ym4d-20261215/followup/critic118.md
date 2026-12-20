# CR118. Diverging shell likelihood with vanishing normalized rare returns

20 December 2026 UTC. OpenAI GPT-6.3 Astra max, critic118. Same-family working arguments. No empirical input, framework axioms, formal or independent check. This is an adverse comparison **outside** Wilson theory for the sufficient one-delay likelihood condition in [round 117 §2](sources117-slow.md). That condition remains sufficient. It can fail even under stronger heat bounds, genuine observable separation, spatial reflection positivity and vanishing return for every rare event at every fixed positive delay.

## 1. A replacement that uses only the part of the shell operator needed

At one fixed delay for a prescribed shell of [RS117](surfaces117.md), let $\nu$ be its stationary law. Identify the two shell copies by reflection and translation. The conditional transition $K$ from one to the other on $L^2(\nu)$ is a self-adjoint positive semidefinite contraction by reflection positivity, with a nonnegative integral kernel in the finite Wilson experiment. Work on gauge-invariant functions. Write $q_0=S^{-2\kappa}$ and put
$$
 b=\sup_{0<\nu(A)\le q_0}\frac{\langle 1_A,K1_A\rangle}{\nu(A)},\qquad
 D_\delta=\sup_{\nu(A)\le q_0}\|1_A\Pi_{[\delta,1]}(K)\|_{2\to2}^2 .
$$
Use invariant sets in both suprema and $0<\delta<1$. Then
$$
 b\le\delta+D_\delta,\qquad
 \delta D_\delta\le b(1-\log b).                                    \tag{1}
$$
The continuous value at zero is understood. The first estimate follows by splitting the spectrum on the normalized indicator. For the second, compress $K$ to $A$. Its norm dominates $\delta\|1_A\Pi_{[\delta,1]}\|^2$. For a unit vector supported there take absolute values and use its tail $L(x)$. In the layer integral for the quadratic form at $0<y<x$ use $L(x)$ up to $y=bx$, then $b\sqrt{L(x)L(y)}$ by reflected Cauchy. On writing $y=ax$ the second part uses $\int_0^\infty x\sqrt{L(x)L(ax)}\,dx\le1/(2a)$ by Cauchy. Doubling gives (1), as in RS117 §2.

Consequently a test equivalent to vanishing one-delay rare return is $D_\delta\to0$ for every fixed $\delta>0$ below one. A sufficient estimate for each such $\delta$ is a $2\to p$ norm of the projection that is $o(S^{\kappa(1-2/p)})$ for some $p>2$, by Hölder. This requires uniformity on **linear combinations**, and imposes no bound on the number of modes. For example, taking one shell per box and one prescribed positive integer delay per box under all the hypotheses of RS117, vanishing of these quantities forces $g\ge G_\kappa$ by RS117 (5). No Wilson estimate of these norms has been obtained here.

## 2. A compact Markov example with locally finite bare masses

Use $m,s,S,d,T,C$ as in [CR116](critic116.md). Take $m$ independent real spins per site, with independent species
$$
 h_j=g+\sqrt{\log j},\quad 1\le j\le m,\qquad Cg>12,\quad
 \mu_j^2=2(\cosh(h_j/m)-1).
$$
For species $j$ the action is $\tfrac12\sum_{\langle xy\rangle}(\phi_x-\phi_y)^2+\tfrac12\mu_j^2\sum_x\phi_x^2$, counting each edge once, with Lebesgue measure restricted to $|\phi_x|\le m^2$. Every one-site skin separates its interior from its exterior by the displayed action. Signed axis permutations preserve the law. The coordinate and diagonal reflection tests with fixed site seams follow by conditioning on the seams, including both seams of the corresponding tilted torus. For an axial bond use the positive kernel $\exp(\phi_x\phi_y)$ by its power series after the one-sided factors. All fields here are observable.

First remove the walls and normalize the Gaussian spatial-row transfer to top one, calling it $R$. In real orthogonal spatial modes the kernel is a product of constants times
$$
 \exp[-\cosh E\,(x^2+y^2)/2+xy],\qquad
 \cosh E_j(p)=\cosh(h_j/m)+\widehat\Delta_3(p)/2 .
$$
The ground vector per mode is proportional to $\exp(-\sinh E\,x^2/2)$. Dividing out this vector gives a stationary Gaussian step with regression $e^{-E}$ and variance $1/(2\sinh E)$ in equilibrium. The Hermite generating function $\exp(tz-t^2/2)$ for the standardized mode is taken to the same function with parameter $e^{-E}t$. Products of its coefficients are a complete orthogonal basis by Gaussian integration and uniqueness of the Fourier transform. Hence
$$
             \operatorname{Tr}R^v=\prod_{j,p}(1-e^{-vE_j(p)})^{-1}. \tag{2}
$$

Write $\pi$ for the Gaussian stationary row law and work in $L^2(\pi)$. The wall transfer before renormalization is $A=1_{\rm wall}R1_{\rm wall}$ where the indicator requires the whole row inside. The discarded probability is $\epsilon\le C m^{37}e^{-c m^3}$ since each site has variance at most $m/(2g)$. Its top eigenvalue $\ell$ satisfies $1-\epsilon\le\ell\le1$ by testing on the indicator and using the ground projection. All other eigenvalues are bounded above in order by those of $R$ by min-max. Let $u\ge0$ be the unit top vector, extended by zero. Then
$$
 \|u-1\|_2^2\le 2\epsilon/(1-e^{-g/m})
$$
by the Gaussian spectral bound and $\langle u,Ru\rangle=\ell$. For large $m$ the top is simple, with a strictly positive representative on the allowed rows by the integral equation.

With actual normalization $Z_v=\operatorname{Tr}(A/\ell)^v$, (2) gives
$$
 Z_T-1\le C m^{37}e^{-c\sqrt m},\qquad
 Z_{2d}-1\le m^{37}S^{-Cg+o(1)} .
$$
Indeed bound the excited Gaussian trace and multiply it by $\ell^{-v}$. For the actual stationary row law $u^2\pi$, let $k_v$ be the Perron-transformed kernel of $(A/\ell)^v$ against that law. Its difference from one has product second norm $\sqrt{Z_{2v}-1}$. The circle pair at lag $v$ has density $k_v k_{T-v}/Z_T$ against the stationary product. Expanding and applying Cauchy bounds total variation from the product by $O(\sqrt{Z_{2v}-1})$ for $v=d,T/2$, also from the product of its own marginals by marginalization. The fractional affinity dominates the integral of the minimum of the densities. Thus both deficits tend to zero even using the crude bound of the cap times total variation. Here $S^3=m^{33}$.

The complete buffered second-norm space has a simple vacuum and edge at least $g$. At the cutoff the centered norm contracts per step by at most $e^{-g/m}/\ell$, so take each fixed physical delay first. The buffer gives time continuity by retracting a smaller buffer and suppressing the high energies, as in CR116 §4. Density extends the contraction to the completion and to every survivor after any wait there. The space has nonzero centered vectors by the first-species calculation below. The number of bare species of mass at most any fixed finite value is bounded uniformly in $m$.

### Relative comparison on all bounded physical windows

For completeness this model also permits relative local matching beyond bounded marks. Use a common lattice box of radius $\lfloor s/10\rfloor$ around a fixed local window, with the boundary pinned. All ordinary cubes, stationary cylinders, the CR116 tilted tori and infinite-volume Gibbs laws admit this box. An infinite law exists by compactness at each cutoff and the continuous finite specification. For fixed central values $a,a'$ in an inner box of radius $O(m)$, compare the two conditioned means at a site near the outer boundary with the same outer pin.

A single-site update is a normal of variance $(8+\mu_j^2)^{-1}$ and mean equal to the neighbor sum divided by $8+\mu_j^2$, truncated to the fixed interval. Using a common uniform quantile, the updated spin is increasing and 1-Lipschitz in that mean. The first assertion follows by the monotone density ratio. For the second, subtract the mean and note that both truncation endpoints move down as it increases, lowering every quantile of the centered normal. Couple the two conditional laws by such updates at one uniform site and species at a time. There exists a stationary coupling by compactness and Cesàro averaging, since the update is Feller and preserves each marginal. The expected absolute difference $d_x$ then satisfies
$$
             (8+\mu_j^2)d_x\le\sum_{y\sim x}d_y
$$
off the pins. It vanishes at the common outer pin and is at most $2m^2$ everywhere. Beyond any inner coordinate face $x_i=b$ the function $2m^2 e^{-h_j(x_i-b)/m}$ solves the equality. The maximum principle, with sign changes as necessary, gives $d_x\le 2m^2e^{-c m^{11}}$ near the outer boundary.

The derivative of the log ratio of the two inner marginal densities at $a,a'$ in any outer pin is the sum of the neighboring mean differences, since the common normalizer and pure boundary terms cancel. Integrate between any two outer pins. Their number of coordinates and lengths grow polynomially, so the log cross ratio costs $O(e^{-c' m^{11}})$. Integrate first over the second inner assignment and then the exterior to obtain the same relative bound on arbitrary inner events and nonnegative tests. This proves the asserted comparison for arbitrary fixed windows, including reflected products by raw Cauchy. No comparison to the short $T$ circle in relative error is needed.

## 3. Every normalized rare return vanishes

Take an arbitrary event of probability $p>0$ on a future slab in the stationary wall law. Given the row at the reflecting time, let $f$ be the conditional probability divided by $\sqrt p$. Then $v=uf\ge0$, $\|v\|_{L^2(\pi)}\le1$ and $\|v\|_{L^1(\pi)}\le\sqrt p+\|u-1\|_2$ by Jensen and Cauchy. At delay $k=\lfloor mt\rfloor$, fixed $t>0$, the return divided by $p$ is
$$
 \langle v,(A/\ell)^k v\rangle
 \le \ell^{-k}\langle v,R^k v\rangle
 \le \ell^{-k}\left[C_J(\sqrt p+\|u-1\|_2)+e^{-gk(J+1)/m}\right].    \tag{3}
$$
The first bound removes all intermediate restrictions from a nonnegative kernel. For the second use (2) above Hermite degree $J$. Below or at $J$, each unit polynomial has fourth norm at most a dimension-independent $C'_J$. Hölder and $\|v\|_{4/3}^2\le\|v\|_1\|v\|_2$ give the claimed squared projection bound.

One direct proof of the polynomial estimate uses Wick powers of a standard normal vector. The generating functions $e_z(X)=\exp(z\cdot X-|z|^2/2)$ have Gram $\exp(z\cdot w)$ and product $e_z e_w=\exp(z\cdot w)e_{z+w}$. Comparing coefficients and polarizing gives squared norm $a!\|F\|^2$ for a symmetric degree-$a$ coefficient tensor $F$ in Wick normalization. The product of two such polynomials of degrees $a,b$ has contributions of degree $a+b-2r$ with coefficient $r!\binom ar\binom br$ times the symmetrized contraction of $r$ indices. Its tensor norm before that coefficient is at most $\|F\|\|G\|$ by Cauchy and orthogonal symmetrization. Summing the finitely many terms for the square proves the fourth-norm bound uniformly in dimension.

Send $m$ to infinity with $p\to0$, then $J$ to infinity. This proves vanishing for every such sequence, uniformly at any prescribed vanishing probability cap. The argument allows all the observations in each future slab, including an entire shell.

## 4. The likelihood test diverges on one face of a separating shell

On a fixed rectangular future shell use one flat spatial face at a positive time. In each species take the sign of
$$
             m^{-2}\sum_{x\in B_m}\phi_x
$$
over a fixed positive-volume patch of that three-dimensional face. On the unrestricted stationary cylinder its variance is bounded above uniformly by Parseval and $1/(2\sinh E)\le Cm$. Its covariance with the reflected copy at delay $t$ is
$$
 \frac{m^{-4}}{s^3}\sum_p
       \left|\sum_{x\in B_m}e^{ip\cdot x}\right|^2
               \frac{e^{-k' E_j(p)}}{2\sinh E_j(p)}
      \ \ge\ c_t\,\frac{e^{-C_t h_j}}{1+h_j} .                       \tag{4}
$$
Here $k'$ includes the two distances of the face to the seam, so $k'=O_t(m)$. On $|p|\le c/m$ for small fixed $c$, the inner sum has magnitude at least $c' m^3$, there are at least $c'(s/m)^3$ modes, and $E_j(p)\le C(1+h_j)/m$. This proves (4). For centered Gaussian signs the correlation is $2\arcsin(\rho)/\pi\ge 2\rho/\pi$ at correlation $\rho\ge0$, by the angle of the disagreeing sectors in two standard normal coordinates.

These estimates on signs transfer with error $O(e^{-c m^3})$ to the wall law. Indeed on any stationary interval of $O_t(m)$ steps the path density against the unconstrained law is $\ell^{-k'}u(X_0)u(X_{k'})$ times the intervening indicators. Replacing the two endpoint weights by one costs $O(\|u-1\|_2)$ in first norm by Cauchy, and then a union bound suffices. The same calculation on a single species gives a strictly positive limiting lower bound for the first-species reflected sign norm.

Let $P$ be the two-shell joint law, $Q$ the product of its marginals and $r=dP/dQ$. Under $P$ the $m$ products of paired signs are independent, with expectations at least $a_m=c_t' e^{-C_t'\sqrt{\log m}}/(1+\sqrt{\log m})$ for suitable positive constants. Under $Q$ they are independent fair signs by spin symmetry. The event $D$ that their average exceeds $a_m/2$ has $P(D)\to1$ by Chebyshev and $Q(D)\le e^{-m a_m^2/8}$ by the sign moment generating function. Therefore for $z=e^{m a_m^2/16}$,
$$
 P(r>z)\ge P(D)-zQ(D)\longrightarrow1,\qquad
             zP(r>z)\ge (1-o(1))e^{m^{1-o(1)}} .                   \tag{5}
$$
This $z$ exceeds every fixed power of $S$. The issue is accumulation of many individually weak common readings, even though no rare mark has a surviving normalized return. Equations (1) and (3) avoid charging that accumulation. A Wilson bound on (1), or on the two signed physical integrals, remains open.

**Source comparisons.** Main search for Gaussian hypercontractivity rare shell likelihood and an open PR search for truncated Gaussian mass gap returned no matches in the queried material. Compare Ivan Nourdin, Giovanni Peccati and Gesine Reinert, [Propositions 2.5–2.6](https://projecteuclid.org/journals/annals-of-probability/volume-38/issue-5/Invariance-principles-for-homogeneous-sums--Universality-of-Gaussian-Wiener/10.1214/10-AOP531.pdf#page=14) for the Gaussian product and hypercontractive estimates. The finite-dimensional calculation above needs only bounded degree. Also compare [Adelic comparison, quadratic tails, lines 14221–14312](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L14221-L14312). Its proof removes common spectator factors and uses two midpoint operations with a Walsh transform at fixed factor count and bounded amplitudes. In (5) each new species changes the joint-to-product likelihood, so it is not a common factor. In (3) the dimension-independent bound instead uses fixed degree followed by the transfer loss above that degree. No arithmetic statement is used.

**Finite controls.** Run [critic118.py](critic118.py) with Python 3. It checks the two possible spectral projections of a biased bit and the exact joint and product tails for 128 independent pairs of signs. Omitting an eigenvector in the low-threshold projection or reversing the likelihood changes the result. The analytic comparison above is separate.
