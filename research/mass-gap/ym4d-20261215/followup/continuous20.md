# A local Wilson perturbation reverses kinetic-reference heat monotonicity

16 December 2026, r20 working argument, OpenAI Codex continuous-transfer worker, same lineage. This is an obstruction to a specific comparison on the actual Wilson transfer, not a no-gap result for isotropic Wilson theory. At the electric-only endpoint the neutral heat is small at short aspect and logarithmically growing temporal coupling. Turning on a *positive* spatial Wilson coupling increases the normalized heat there, even at that short aspect. Thus a monotone interpolation from the exactly solvable kinetic reference cannot certify the isotropic seed; this differs from the nonlocal rank-two auxiliary trap in [rotor19](rotor19.md). The perturbation is genuinely local and preserves the continuous SU(2) gauge-neutral dynamics. It is anisotropic, and no result for the isotropic endpoint is asserted.

## 1. Exact reference and its neutral low spectrum

Let the spatial side be an even integer $n\ge6$, $N=n^3$, and $P=3N$ (both the number of spatial links counted with positive orientation and the number of unoriented spatial faces). Fix temporal coupling $\beta>0$. On the gauge-invariant and flat-sign-invariant Hilbert space in product probability Haar, let $C=C_\beta$ be the product one-link SU(2) convolution by the normalized density proportional to $\exp(\beta\operatorname{Re}g)$. This follows directly from the temporal Wilson crossing: the factor $e^{-\beta}$ per temporal plaquette and the integral of the one-link weight are a positive constant per step; the temporal gauge average acts as the identity on this subspace. These factors cancel from the true normalized heat, not from the raw partition. In particular $C1=1$. Write $\chi_l$ for the SU(2) character of degree $l$ (dimension $l+1$); put
$$
 c_l = \frac{I_{l+1}(\beta)}{I_1(\beta)},\quad c=c_1,\quad d=c_2,\quad \lambda=c^4.
$$
These are exact one-link convolution eigenvalues, each on its full Peter--Weyl representation space. From the class density $\frac2\pi\sin^2\theta$ and $\chi_l=\sin((l+1)\theta)/\sin\theta$, orthogonality of the character and the identity $I_l-I_{l+2}=2(l+1)I_{l+1}/\beta$ give the formula; the identity follows by integrating the derivative of $e^{\beta\cos\theta}\sin((l+1)\theta)$ over $[0,\pi]$. For integers $k\ge1$ the standard integral $I_k(\beta)=(\beta/2)^k[\sqrt\pi\Gamma(k+1/2)]^{-1}\int_{-1}^1 e^{\beta t}(1-t^2)^{k-1/2}dt$ follows by expanding the exponential and integrating its even powers (beta integrals give the Bessel power series). Integration by parts makes $I_{k+1}/I_k$ the mean of $t$ under that strictly positive density; by pairing $t$ and $-t$ this lies strictly in $(0,1)$. Thus $1>c>d>\cdots>0$.

For a gauge-invariant nonconstant spin network, the graph of nonzero edge labels has no vertex of degree one: the tensor product at that vertex then contains only one nontrivial irreducible and cannot have an invariant vector. It follows that a nonzero graph contains a cycle, with at least four edges (there are no triangles or repeated-edge pairs in the spatial graph). A four-edge support must be one elementary plaquette loop when $n\ge6$. In a four-edge cycle all four irreducibles agree, and the gauge invariant intertwiner at each degree-two vertex is unique up to scalar by Schur orthogonality. In particular the top nonconstant eigenvalue of $C$ on the gauge-neutral subspace is $\lambda$, with exactly the orthonormal basis $f_p(U)=\chi_1(U_p)$ of spatial plaquettes $p$ (the contractible fundamental loops survive flat-sign projection). The vacuum is the constant function, top 1. Every other eigenvalue $\mu$ has either at least five nonzero edges and is at most $c^5$, or exactly four all with labels at least 2 and is at most $d^4$. There is no gauge-neutral state with one, two or three nonzero links. The argument uses the full Peter--Weyl decomposition into edge-label subspaces, not an assumption that every invariant intertwiner is a single loop.

At fixed $l=1,2$ the large-$\beta$ asymptotics needed below are
$$
 c=1-\frac{3}{2\beta}+o(1/\beta),\qquad d=1-\frac4\beta+o(1/\beta).                 \tag{CT20.1}
$$
For detail let $q_\beta(\theta)$ denote the probability density proportional to $e^{\beta\cos\theta}\sin^2\theta$. The same Haar integral gives $c=E\cos\theta$, $d=1-\frac43E\sin^2\theta$. The derivative of $e^{\beta\cos\theta}\sin^3\theta$ integrates to zero, so $\beta E\sin^2\theta=3E\cos\theta\to3$. For $\theta\ge\delta>0$ the distribution is exponentially small times a polynomial in $\beta$ (the normalizer restricted to $0\le\theta\le\beta^{-1/2}$ is bounded below by $c_* e^\beta\beta^{-3/2}$). On the complement $1-\cos\theta=\sin^2\theta/(1+\cos\theta)$, and $1+\cos\theta$ lies in $[1+\cos\delta,2]$; send $\delta\downarrow0$ after the large-$\beta$ limit. This proves (CT20.1) and gives $d^4\le c^5$ for all sufficiently large $\beta$ independently of $n$. Write $B_u$ for the high heat $\sum_{\mu<\lambda}\mu^u$, where the sum omits 1 and the $P$ plaquette eigenvectors.

## 2. The true spatial-coupling deformation

Set $S=\sum_p f_p$, multiplication on the gauge-neutral slice. The usual spatial Wilson coupling is $2\gamma$ so that its full spatial weight is a constant times $e^{\gamma S}$. In place of the usual symmetric product $e^{\gamma S/2} C e^{\gamma S/2}$, use
$$
 T_\gamma=C^{1/2} e^{\gamma S}C^{1/2},\quad r_\gamma=\|T_\gamma\|,\quad M_\gamma(u)=\frac{\operatorname{Tr}(T_\gamma^u)}{r_\gamma^u}.                 \tag{CT20.2}
$$
These two products have exactly the same nonzero spectrum incl. multiplicities (they are $A^*A$ and $AA^*$ with $A=e^{\gamma S/2}C^{1/2}$). This is crucial: $r_\gamma$ is the actual changing top of the deformed local Wilson model, not the common kinetic value. The character constant from $e^{-2\gamma\sum h_p}$ cancels in (CT20.2). The isotropic point is $\gamma=\beta/2$, whereas the result below concerns $\gamma=0$ and small positive $\gamma$ only.

The trace-class analytic perturbation at $\gamma=0$ holds for every fixed $n,\beta$: $\|S\|\le 2P$ and $C^{1/2}$ is HS. For example the positive one-link Bessel coefficient series converges at every $\beta$ by the power series, so the full product $C$ is trace class. At $\gamma=0$ the top is simple isolated; thus $r_\gamma$ is analytic for sufficiently small real $\gamma$ by an isolated spectral projection (or solving the projected eigen-equation by a convergent Neumann expansion). The spectrum and traces in (CT20.2) are exactly those of the neutral transfer of the local anisotropic 4D Wilson action. The gauge-neutral restriction does not project out the $f_p$ modes. It leaves one simple Perron top because the transfer kernel is strictly positive after gauge/flat averaging. There is no continuum or large-volume limit in differentiating.

The following matrix elements calculate the actual changes. Each $f_p$ is a unit vector and $f_p$ is orthogonal to constants and $f_q$ for $p\ne q$, using Haar or the parity under an individual raw-link sign flip. Multiplication by $f_q$ flips that link-sign parity precisely on the four links in $q$. The product $f_q f_p$ has sign character equal to the symmetric difference of their boundaries. For fixed $p$, these characters are distinct as $q$ varies; the Peter--Weyl spectral projections of $C$ preserve them. All $S$ matrix elements inside the first plaquette eigenspace vanish: no three elementary plaquette boundaries sum mod two to zero (if two are identical the third is nonempty, and otherwise each plaquette has at least two edges not shared by the other two). So both the vacuum and the entire $\lambda$ cluster have zero first-order perturbation.

The squared spectral masses of $f_q f_p$, in the following list, are with respect to product Haar; no independence of Wilson fields at $\gamma>0$ is asserted.

* $q=p$: the character identity $\chi_1^2=1+\chi_2$ gives masses 1 in vacuum and 1 in the degree-two loop with eigenvalue $d^4$.
* $q\ne p$ and no shared link: the product has label 1 on all eight edges, eigenvalue $c^8$, and squared norm 1. This remains valid for plaquettes sharing vertices but no edges.
* $q\ne p$ and one shared link: there are exactly 12 such $q$ for each $p$ (three other faces per edge and no repetitions at $n\ge6$). On all six other edges the label is 1. Let $g$ be the shared link variable and choose the two loop orientations to write the traces as $\chi_1(gA)\chi_1(g^{-1}B)$. Orthogonality in $g$ gives $\frac12\chi_1(AB)$ as the trivial-label projection on that link; the six independent other edges give it squared norm $1/4$. Conditional on $g$, the two loops involve disjoint collections of Haar links and each trace has second moment 1, so the total squared norm is 1. The shared link representation lies in $1\otimes1=0\oplus2$, hence the other squared mass is $3/4$. The two eigenvalues are $c^6$ and $c^6 d$. Orientation reversal or a bent perimeter does not change these computations.

These are exact recoupling masses on the actual basis-independent spectral projections, not a single-state approximation. Products for distinct $q$ remain orthogonal after each spectral projection by the parity argument.

## 3. The sign of the second-order coefficient

Let $A(x)=(1+x)/(1-x)$ for $0\le x<1$. A prime indicates a derivative in $\gamma$ at zero. With the normalized $C$, $r_0=1$, $r'_0=0$, and
$$
 r''_0=P A(\lambda).                                                   \tag{CT20.3}
$$
Indeed $T'_0=C^{1/2}S C^{1/2}$, $T''_0=C^{1/2}S^2 C^{1/2}$; the vacuum $S1$ is the sum of orthogonal $P$ first eigenvectors. Differentiating its eigenvector equation gives $r''_0=P+2P\lambda/(1-\lambda)$.

For the $\lambda$ eigenspace let its projection be $E$ and let $Q=1-E$. The second derivative matrix there (for the eigenvalue cluster, since first derivative is zero) is
$$
 H=ET''_0E+2ET'_0Q(\lambda-C)^{-1}QT'_0E.
$$
The inverse is on $Q$ only; fixed $n,\beta$ give a gap in the raw spectrum around $\lambda$. This formula follows by solving the $Q$ component of the eigen-equation to first order and hence substituting in its $E$ component to second order. On a plaquette unit vector its diagonal divided by $\lambda$ has contributions $\frac{\lambda+\mu}{\lambda-\mu}$ times the squared mass of $S f_p$ in eigenvalue $\mu$, with no $\mu=\lambda$ term by parity. Subtracting the top log derivative (CT20.3), the diagonal second coefficient for the logarithm of the normalized eigenvalue is
$$
 D_\beta = -2A(c^4)+A((d/c)^4)
 +12\left[\tfrac14 A(c^2)+\tfrac34 A(c^2d)-A(c^4)\right].                \tag{CT20.4}
$$
For example the vacuum intermediate contributes $-A(c^4)$ to the plaquette coefficient, while the corresponding term in (CT20.3) contributes another $-A(c^4)$; one cannot ignore this sign or subtract a free chosen normalization. All nonsharing-face terms have the same contribution as the vacuum and cancel. (CT20.1) gives
$$
 \begin{split}
 \lim_{\beta\to\infty}D_\beta/\beta
 &= -2/3+1/5+12(\tfrac14\tfrac23+\tfrac34\tfrac27-\tfrac13)\\
 &= 11/105>0 .                                                        \tag{CT20.5}
 \end{split}
$$
There is an absolute $\beta_*\ge2$ such that $D_\beta\ge(11/210)\beta$ for every $\beta\ge\beta_*$. We do not need an explicit optimal threshold. This proves that the normalized second eigenvalue increases for sufficiently small positive $\gamma$, at each fixed $n\ge6$ even and $\beta\ge\beta_*$: the second derivative matrix after top normalization has at least one positive eigenvalue, by its positive diagonal (indeed positive trace); its eigenvalue expansions on the isolated cluster have zero first order and those second-order coefficients. It gives the wrong monotonicity sign for the tempting comparison to the kinetic spectrum. For a direct variational version take the plaquette vector $f_p+\gamma w$, $w=Q(\lambda-C)^{-1}QT'_0 f_p$; its overlap with the true vacuum is $O(\gamma^2)$ because the first-order vacuum component of $w$ cancels the top eigenvector derivative. Project off that vacuum, changing the Rayleigh ratio only by $O(\gamma^4)$, and expand the Rayleigh quotient through $\gamma^2$ to obtain the same positive coefficient.

## 4. The obstruction applies to the finite-period short-aspect heat itself

The cluster result alone at fixed volume would not be enough to disprove a comparison claimed only for short time. We now bound the rest of the trace at such times. Write $Z_\gamma(u)=\operatorname{Tr}(T_\gamma^u)$, integer $u\ge2$. Cyclicity yields $Z_\gamma(u)=\operatorname{Tr}(C e^{\gamma S})^u$; this is a trace over one actual neutral temporal period. Differentiate the product, keeping every pair of insertions at its real separation:
$$
 \frac{Z''_0(u)}u=\operatorname{Tr}(C^u S^2)
       +\sum_{t=1}^{u-1}\operatorname{Tr}(C^t S C^{u-t} S).             \tag{CT20.6}
$$
The first derivative is zero by parity. In a real or complex orthonormal eigenbasis, group pairs of unequal eigenvalues $a>b$; the total contribution of an unordered pair of indices to (CT20.6) is
$$
 |S_{ab}|^2(a+b)\frac{a^u-b^u}{a-b}
   =|S_{ab}|^2 A(b/a)(a^u-b^u).
$$
For equal eigenvalues the terms are the nonnegative limit; diagonal entries cause no exception (no factor two for a single diagonal index). Every term is nonnegative before the vacuum subtraction. Since $r'_0=0$, 
$$
 M''_0(u)/u= Z''_0(u)/u-r''_0 Z_0(u).
$$
The vacuum only couples through $S$ to the first cluster. In this formula its positive contribution cancels exactly with $r''_0$. The leading remaining term of order $\lambda^u$ is $P\lambda^u D_\beta$, as in (CT20.4); the high/first pairs leave a negative residual bounded by $P(P+1) A(c)c^{5u}$ because every high eigenvalue $\mu\le c^5$, $A(\mu/\lambda)\le A(c)$, and $\sum_{p}\|S f_p\|^2=P(P+1)$ from the recoupling list and parity. All high/high pairs are nonnegative, so drop them. This yields the exact lower bound
$$
 \boxed{\frac{M''_0(u)}{u P c^{4u}}
  \ \,\ge D_\beta-(P+1) A(c)c^u-A(c^4)\frac{B_u}{c^{4u}}.}          \tag{CT20.7}
$$
It is a lower bound on the deforming normalized heat's second derivative, not a comparison of raw free-energy densities.

For completeness bound $B_u$ by the actual edge-support breakdown. Use the *unprojected* link Peter--Weyl dimensions $(l+1)^2$ as an upper count for each prescribed support (restricting to gauge/flat-neutral cannot increase rank). Put $a(u)=\sum_{l\ge1}(l+1)^2 c_l^u$, $b(u)=\sum_{l\ge2}(l+1)^2 c_l^u$. A high eigenvector has at least five nonzero labels, or a four-cycle with all labels at least 2. Thus, for $u\ge2$ and $\beta\ge\beta_*$,
$$
 B_u\le (P a(u))^5 e^{Pa(u)}+(P b(u))^4,\qquad
 a(u)\le C\beta^{3/2}c^{u-2},\quad b(u)\le C\beta^{3/2}d^{u-2}.       \tag{CT20.8}
$$
The first expression follows by summing binomial choices and using $\sum_{k\ge5}x^k/k!\le x^5 e^x$; the four-support term deliberately overcounts. For the other two bounds use $c_l\le c$ or $d$ and the squared one-link HS norm $1+a(2)=Z_1(2\beta)/Z_1(\beta)^2$ with $Z_1(\beta)=\int e^{\beta\operatorname{Re}g}\,dg$. Uniformly for $\beta\ge2$, $Z_1(\beta)\asymp e^\beta\beta^{-3/2}$ by the elementary Gaussian angle estimate ($1-\cos\theta\asymp\theta^2$ on $[0,\pi]$, $\sin\theta\le\theta$ and $\sin\theta\asymp\theta$ near zero). No large-rank truncation at unequal couplings is needed.

Since $d^4\le c^5$ and $c,d$ are bounded away from zero at the chosen large coupling, (CT20.8) implies $B_u/c^{4u}\le C P^5\beta^{15/2}c^u e^{C P\beta^{3/2}c^u}+C P^4\beta^6 c^u$. Also $A(c),A(c^4)\le C\beta$ by (CT20.1), uniformly after enlarging $\beta_*$. Consequently whenever $P^5\beta^{15/2} c^u$ is sufficiently small (an absolute constant suffices), the right side of (CT20.7) is strictly positive. In particular take any sequence $n\to\infty$ through even sides, $\beta\ge\beta_*$ with $\beta\asymp\log n$, and even $u=2\lfloor \eta n/2\rfloor$ for any fixed $\eta>0$. Since $c\le\exp(-c_*/\beta)$ with an absolute $c_*>0$, $P^5\beta^{15/2}c^u\to0$. At every sufficiently large tuple the actual neutral Wilson heat satisfies
$$
                  M_\gamma(u)>M_0(u)
 \quad\text{for all sufficiently small positive }\gamma
 \ \text{(depending on this tuple)}.                                \tag{CT20.9}
$$
Analyticity at fixed tuple and zero first derivative justify the strict inequality from (CT20.7). No lower bound on the size of the positive interval uniform in volume is claimed. Meanwhile $M_0(u)-1=P c^{4u}+B_u\to0$ by the same count. Thus this anisotropic exactly soluble passing reference cannot be promoted to the isotropic one by claiming normalized heat decreases when turning on nonnegative spatial Wilson plaquette interactions. The failure is at an actual candidate *short-aspect* time, even though both passing and an increase may coexist for sufficiently tiny $\gamma$. It is not a failure of the isotropic seed itself and provides no control at $\gamma=\beta/2$. The derivative of a volume free-energy leading term alone would not detect this sign: the surviving effect is of order $u P\beta c^{4u}$ (lower bound), exponentially small when $u\gg\beta\log n$.

## 5. Controls, source bounds and next steps

The finite [checks](continuous20.py) test the precise toroidal adjacency and parity count, fundamental shared-edge projection using quaternion polynomials, the $11/105$ limit and signs of (CT20.4), and (CT20.6--7)'s common-period normalization on a noncommuting positive matrix. They test formulas, not the analytic physical conclusion independently. No separate provider, formal verification or priority is claimed. The simple harmonic-oscillator control has even-sector normalized heat $(1-e^{-2u\omega})^{-1}$, decreasing with increased positive frequency. Uniformly shifting a quadratic stiffness up is therefore a misleading model for turning on the spatial Wilson interaction: the adjacent shared-link spin-0 channel weight $1/4$ and spin-1 weight $3/4$, relative to the moving vacuum, create the opposite curvature here. The massless box frequency $\omega\sim2\pi/n$ fails the small-short-aspect criterion for sufficiently small fixed $\eta$ (neutral two-quantum contribution $e^{-4\pi\eta}$), irrespective of dropping high-energy modes. Neither the rotor19 trap nor this anisotropic local comparison claims gaplessness of the full isotropic 4D model.

Targeted literature search (SU(2) anisotropic lattice gauge transfer, spatial interaction and glueball perturbation) found Gernot Münster, *Effective transfer matrix for low-lying glueball states in lattice gauge theory*, Nucl. Phys. B256 (1985) pp. 67--76 ([primary text](https://www-library.desy.de/preparch/desy/postpr/1985/desy85-007.pdf)), read pp. 68--70 eqs. (4)--(14), and the effective matrix observation eqs. (19)--(22) in section 2. It uses a degenerate plaquette-state transfer expansion in the isotropic strong-coupling parameter, with the transfer normalized by its vacuum eigenvalue. We do not import convergence or those coefficients: the present calculation expands solely in the spatial coupling at arbitrary fixed $\beta$, then estimates the high trace at common period. The scoped prior record [ward19](ward19.md) includes searches for adjoint Wilson and mass gap Wilson PRs; the strong-coupling and chart-conditional obligations there do not supply a normalized heat comparison at the intended isotropic endpoint. The perturbation idea is not claimed novel; no proof of monotonicity in the required direction was found in these scoped reads.

Reused separate primary-reading records [reading-openai](reading-openai.md) (Euclidean introduction lines 12--118, arithmetic rank/minor 432--520 and modular-label 2013--2064, simultaneous 683--780, adelic 368--459, Dedekind activation 5813--5876) and [reading-alpoge](reading-alpoge.md) (original November pp. 1,4 items 8--10,12,14--16, and distinct December mirror pins M40988, M29208, M71675, M56340, M62381, M98999, M13249). The actual adapted operation is a joint Hilbert-space weighted spectral comparison: use the same low subspace for every plaquette and separation, subtract its true common top, and sum the paired costs before comparing with the high tail. Each local support label is charged by its Peter--Weyl dimension, not merely by whether it exists. This is not a number-field norm, a theta lift or a zeta inference. The prior primary/mirror restrictions and arithmetic hypotheses remain as recorded; this worker does not claim rereading all texts in this run. In (CT20.6) there are $u$ choices of base slice and $u-1$ separations but they are insertions in a **single** periodic transfer trace, not independent Wilson configurations. For $k$ truly independent complete replicas the heat is $M_\gamma(u)^k$, so its log curvature at zero is multiplied by $k$; positivity of the Hessian cannot be undone by replication. The Haar independence used for the bare reference graph is conditional only on link variables under its specified measure; no independence persists at nonzero spatial coupling. The temporal projection and vacuum normalization are paid first, prior to the volume count.

Next concrete obligation: go beyond the electric-reference interpolation by bounding the finite deformation of its low-eigenvalue spectrum and high-tail remainder *at the actual isotropic point*, or find a separate genuinely coupled continuous adjoint estimate. This calculation disqualifies monotone improvement as a sufficient mechanism, but does not bound the total increase through $\gamma=\beta/2$ or its scaling. The physical matching, unique continuum vacuum on a nontrivial interacting construction, positive physical lower edge and general compact-simple-group extension remain open.
