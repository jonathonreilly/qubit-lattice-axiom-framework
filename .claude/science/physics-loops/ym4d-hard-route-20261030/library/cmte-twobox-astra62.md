# Row 2211 · Signed plaquette comparison on two periodic boxes

Source revision `0c5dda853f69defd5edc4ea7cfe7d9d3fe6cd941`.

**PROVED.** On the last unit of bare coupling, the part of the signed plaquette response involving doubled spatial-link spin above the cutoff in (3) costs at most $36q^4(1+q^3)/N^2$ after multiplication by $6(qN)^4$. The bound holds after restricting this insertion to nonvacuum states of zero electric flux. The contribution of actual neutral transfer eigenstates below the eigenvalue threshold in (6b) costs at most half this amount. Removing the ordered neutral thermal tail costs at most $6(q^4+q^3)/N^6$ in the endpoint increment (6c), with a precise convention for degeneracies. Compressing the transfer matrix at every time slice gives the endpoint error $6q^4/N^5$ in (6d). A separate exterior comparison prices the change in the two-volume response when $w^2/2$ contractible exterior Wilson loops are fixed to identity. These bounds hold on fixed physical sides along the release cutoffs. The low-spin neutral response and the charged thermal weights remain open. Their relative contributions to the Wilson defect are undetermined.

## Criteria fixed before the estimate

- **Spectator.** Tensoring with an independent factor leaves the normalized Wilson plaquette mean unchanged. To infer a bound on the full defect one must also account for the spectator's partition function, including any integration constant or additional derivative.
- **Coexistence.** A proposed sufficient condition for a thermal seed must distinguish the coexisting weights in rows 1948 and 1953 wherever the respective conclusion fails. An identity or partial estimate may survive at coexistence.
- **Massless compact U(1).** A group-independent weak-coupling step must be valid on that branch. To infer a gap from it one would also need a step distinguishing the Wilson SU(2) theory.
- **Circularity.** Full-distance mixing, a boundary-data supremum assumed small, or independent transmission at the two cuts cannot serve as evidence for the required signed comparison.
- **Budget.** Use the actual finite-volume Wilson laws at the two volumes, the full factor $6(qN)^4$, and the allowances $\tau=(q-1)/81$ and $B_q=q^4/1600$. A bound on a proper summand is credited only to that summand. Witness depths and physical sides are fixed before taking a tail of the sequence.

## The boxes, the identities and the exterior

**CITED.** Fix the release witnesses first, any positive even integer $n_0$ and integer $q\ge256$. Write $b=\beta_{K_j}$, $N=n_0L^{K_j}$, $Q=qN$, $H=6Q^4$. The physical sides are $n_0$ and $qn_0$. Use all sufficiently late $j$ so $b\ge1$ and $N\ge32$. The last-unit interval is $J=[b-1,b]$. The release gives $b/\log N\to 11/(3\pi^2)$ for these fixed sides. No identification of a physical correlation length is needed. The consumer and calibration are in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-term/GapChain/CubicSeed.lean` lines 105–108, 143–156, 169–172 and 204–225, and `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean` lines 297–311. The mass-gap question concerns the Hamiltonian on the physical Hilbert space. [Jaffe and Witten, section 4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)

**PROVED (what to cut).** Let $w=2\lfloor N/16\rfloor$. For $i=1,2$ take the embedded vertex cubes $[-iw,iw]^4$, their links $D_i$ with both endpoints in the cube, and all faces $C_i$ with at least one link in $D_i$ and one outside. Mark the single plaquette $X=p_x$ based at zero in the plane of directions 1 and 2. A crossing face has precisely one inside link. Choose the normal axis, its sign, a tangential axis, a starting coordinate for the tangential edge and two free tangential coordinates. With $k_i=2iw+1$ this gives

$$
 M_i=|C_i|=24(k_i-1)k_i^2. \tag{1}
$$

Equivalently choose the plane of the face in six ways, its outward coordinate in two ways and its sign in two ways. The remaining choices are the same. A face touching just a corner vertex contributes zero mixed link interactions. The collars are disjoint. The marked plaquette and both complete cuts embed without periodic identification in either torus. Counting edges separately in each facet in (1) counts a different crossing face for each outward normal.

**PROVED (sign, factors and normalization).** At homogeneous coupling $s$, $Z_V(0)=1$ and $(\log Z_V)'=6V^4(\langle X\rangle_{V,s}-1)$ for $V=N,Q$. Translation and axis permutation give the same mean in all $\binom42=6$ planes per site. The alternative count is $4V^4$ links, each in six faces, divided by four links per face. Hence $\Phi_q(N,b)=H\int_0^b\delta_s(1,1)\,ds$. In particular the quantity on $J$ is an increment of $\Phi$. This also checks the conventions in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-crux-solve-astra62-check-opus.md` lines 42–47.

Let $m_V(u,v)$ be the normalized marked mean after multiplying the two cut couplings by $u,v$. Set $\delta_s=m_N-m_Q$, $B_i=\sum_{f\in C_i}p_f$. At $u=0$ product Haar and the action split across $D_1$. At $v=0$ they split across $D_2$, retaining the multiplier $u$ inside. The enclosed factor is identical in both periods on each axis, so $\delta_s(0,v)=\delta_s(u,0)=0$. Bounded integrands on a compact product group and strictly positive normalizers allow differentiation under the integral, including extension past the endpoints. The quotient rule gives $\partial_u m_V=s\,\mathrm{Cov}_V(X,B_1)$ since the constant $-sM_1$ has zero covariance. Differentiating once in $v$ gives $s^2\kappa_V(X,B_1,B_2)$, with $\kappa_V=E_V[(X-E_V X)(B_1-E_V B_1)(B_2-E_V B_2)]$. Thus

$$
\begin{aligned}
\delta_s(1,1)&=s\int_0^1\Delta\mathrm{Cov}_{s,u,1}(X,B_1)\,du,\\
\delta_s(1,1)&=s^2\int_0^1\!\int_0^1\Delta\kappa_{s,u,v}(X,B_1,B_2)\,du\,dv .
\end{aligned} \tag{2}
$$

Here $\Delta$ always means short minus long. The second equality integrates the mixed derivative and uses both vanishing axes. In general the unintegrated edge term is $\delta_s(0,1)+\delta_s(1,0)-\delta_s(0,0)$. The complete mixed-face cuts make it zero. Independently, adding a source $tX$ to the action exponent and differentiating $\log Z$ in $t,u,v$ gives the same connected moments. Expansion of the two sums in (2) has exactly $M_1M_2$ pairs. No correlation sign or product estimate follows from the formula. The geometry and identities agree with row 2199, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-collars-astra62.md` lines 11–38. Row 2199 also prices weak sewing strips and a rare negative six-face sum at full sewing (lines 102–176 of that note). The estimate below resolves the marked plaquette by neutral transfer eigenstates.

**PROVED (the probability on the pins).** Cut $C_2$ and take the marginal $\rho_V$ of the exterior law on the list $\xi$ of oriented three-link staples of its crossing faces. Let $\pi_u$ be the common isolated law on $D_2$ with the first cut at $u$. Define

$$
 Z(\xi)=\pi_u(e^{sv B_2}),\qquad F(\xi)=\pi_u(Xe^{svB_2})/Z(\xi),\qquad
 d\lambda_V=Z(\xi)\,d\rho_V/\rho_V(Z).
$$

All other outside plaquettes, including wrap-around plaquettes, are integrated in $\rho_V$. Cut action constants cancel. Fubini gives $\delta_s(u,v)=\int F\,d(\lambda_N-\lambda_Q)$ and $|F|\le1$. At full coupling $\lambda_V$ is exactly the marginal of the unmodified periodic Gibbs law. A component common to the two measures integrates to zero in their difference. This is the reached-law normalization of `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-collars-astra62.md` lines 40–57.

## A part of the neutral excited trace at full coupling

**PROVED.** Use direction 4 as time. On the spatial $V^3$ torus let $T$ be the symmetrically weighted Wilson transfer on spatial links, $O$ multiplication by the spatial plaquette $X$, and $P_0$ the projection onto zero electric centre flux. Write $\rho=T^V/Z_V$. The periodic integral gives $m_V(1,1)=\operatorname{Tr}(\rho O)$. Multiplication by $O$ has norm at most one. The transfer inserts half the spatial action at each end of a layer and integrates its temporal links. Its kinetic kernel is positive as an operator since the fundamental trace has positive type, tensor powers and the exponential with positive coefficients preserve that property, and integration over time links projects onto gauge invariants. Multiplying this kernel on both sides by the spatial half-weights preserves positivity. The continuous, pointwise strictly positive kernel on the compact slice has a positive simple top eigenvector $\Omega$. Indeed the variational principle applied to the absolute value of a real top vector forces constant sign, strict positivity makes that vector positive, and a second independent top vector could be taken orthogonal to it. Gauge and centre translations preserve this normalized vector. The kernel varies continuously in Hilbert–Schmidt norm with $s$. Integrating the resolvent on a circle around its isolated simple top gives a locally continuous vacuum projection, so the thermal integrands below are measurable. The symmetric choice fixes the equal-time spin labels. The release's two layer orderings have the same nonzero spectrum sector by sector, since they are the products $A^*A$ and $AA^*$ of a centre-equivariant layer factor. For the kernel, periodic sewing and this factor see `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Transfer.lean` lines 512–555 and 665–696 and `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean` lines 948–959 and 1554–1583. [Lüscher's transfer construction](https://bib-pubdb1.desy.de/record/396349?ln=en).

Take $S$ to be one of the mutually orthogonal projections

$$
 S_{\rm vac}=|\Omega\rangle\langle\Omega|,\qquad
 S_{\rm exc}=P_0-S_{\rm vac},\qquad S_{\rm ch}=1-P_0.
$$

They commute with $T$. For a nonnegative integer $d$, let $\Pi_d$ cap the Peter–Weyl index $n=2j$ of **every** spatial link at $d$ on the marked time slice. It is the product of commuting one-link projections, equivariant under left and right translations. Choose $D$ to be the least integer such that $2^D\ge N^9$, the same cutoff for both tori and every $s\in J$. The part of the signed plaquette mean considered here is

$$
 E_S=H\int_J\left[
   \operatorname{Tr}\big(S\rho (O-\Pi_D O \Pi_D)\big)_N
  -\operatorname{Tr}\big(S\rho (O-\Pi_D O \Pi_D)\big)_Q\right]ds . \tag{3}
$$

In particular $E_{S_{\rm exc}}$ uses only nonvacuum states of zero electric flux. The insertion includes off-diagonal matrix elements between retained and omitted link representations. State weights, trace denominators and eigenvectors are those of the **original** transfer. The link projection acts on the insertion in (3).

**PROVED (one-link tail in the periodic thermal state).** Both $V=N,Q$ are even. The kernel $A(x,y)$ of $T^{V/2}$ is the positive path integral on a half torus with the two endpoint spatial fields held fixed. For the projection $Q_{e,D}$ onto indices $n\ge D$ on link $e$ of the first endpoint,

$$
 \operatorname{Tr}(\rho Q_{e,D})=
 \frac{\|Q_{e,D}T^{V/2}\|_{\rm HS}^2}{\|T^{V/2}\|_{\rm HS}^2}. \tag{4}
$$

This is cyclicity of the trace and $Q_{e,D}^2=Q_{e,D}=Q_{e,D}^*$. Equivalently its denominator glues two mirror halves as $\int A(x,y)^2\,dx\,dy$. No independence of the halves under the sewn measure is assumed.

Hold the interior integration variables and the remaining endpoint links fixed. A boundary link enters four spatial faces at strength $s/2$ and one temporal face at $s$. Equivalently the full torus has six incident faces, with the spatial faces bisected and one of the two time neighbours in each half. Thus the factor depending on that link is $\exp(Rt)$ up to a positive factor independent of it. Here $t$ is its scalar quaternion component after translation, and $R$ is the norm of the weighted staple sum, $0\le R\le 3s$. Inverses preserve real linearity on unit quaternions. A character expansion and a direct quaternion approximation both give relative error at most $r=2^{-D}e^{9b}$ below the index cutoff $D$.

1. **Characters.** Expand $e^{Rt}=\sum_{k\ge0}(R/2)^k\chi_1^k/k!$. The tensor power has positive irreducible multiplicities, total dimension $2^k$, and highest index $k$. The sup norm of its terms of index $\ge D$ is bounded by that dimension. Consequently the omitted value is bounded absolutely by $\sum_{k\ge D}R^k/k!\le2^{-D}e^{2R}$. Divide by the pointwise lower bound $e^{-R}$. Translation preserves every index.
2. **Quaternion integration.** Before integrating the other links, approximate the positive density by $e^{-R}\sum_{k<D}[R(1+t)]^k/k!$. The error relative to $e^{Rt}$ is a Poisson tail of mean $R(1+t)$. Summing the series with factor $2^k$ bounds it by $2^{-D}e^{R(1+t)}\le2^{-D}e^{2R}$. Each retained monomial is a polynomial of degree $<D$ on the unit three-sphere. Its harmonic components have degrees $<D$, equivalently the same Peter–Weyl indices. This construction works at $R=0$ as well.

In either calculation integrate the approximant in the positive half-torus path integral. The resulting $A_{\rm app}(x,y)$ has indices $<D$ in $x_e$, and $|A-A_{\rm app}|\le r A$ everywhere. Orthogonal projection minimizes the $L^2(dx\,dy)$ error. Equation (4) therefore gives $\operatorname{Tr}(\rho Q_{e,D})\le r^2$. This argument integrates the actual exterior into $A$ and uses its exact norm for the denominator. The only worst-case input is the proved **local** length $R\le3s$.

**PROVED (adding the spins and charging the volume).** On each of the four marked links $O$ raises the Peter–Weyl index by at most one. This follows either from $j\otimes\tfrac12$ or by multiplying the spherical harmonic polynomial by one quaternion coordinate. On all other links it preserves the index. Therefore $U=O-\Pi_D O \Pi_D$ annihilates $\Pi_{D-1}$ on both sides and $\|U\|\le2$. Put $Q_D=1-\Pi_{D-1}$. Since $S\rho$ is positive,

$$
 |\operatorname{Tr}(S\rho U)|\le 2\operatorname{Tr}(S\rho Q_D),\quad
 Q_D\le\sum_e Q_{e,D},\quad
 \sum_S|\operatorname{Tr}(S\rho U)|\le 6V^3 r^2 . \tag{5}
$$

There are $3V^3$ undirected spatial links, also obtained by counting six incidences at each site and dividing by two. This counts each electric label with its full multiplicity in the Haar trace. No commutation of $\Pi_d$ with $T$ is used. Integrating (5) gives the single allowance

$$
 \sum_S |E_S|\le 36q^4(1+q^3)N^7\,2^{-2D}e^{18b}
 \le C_{\rm spin}:=\frac{36q^4(1+q^3)}{N^2}. \tag{6}
$$

The last inequality applies once $b\le\tfrac12\log N$, which follows eventually from $\pi>3$ and $11/27<1/2$. It uses $e^{18b}\le N^9$ and $2^{2D}\ge N^{18}$. The same proof bounds any further division of the excited spectral sums into disjoint pieces. The positive high-spin **weight** of neutral excited states, $\sum_{i\in{\rm exc}}(\lambda_i^V/Z_V)\|Q_D\psi_i\|^2$, is itself at most $3V^3r^2$. This specifies which neutral excitations the estimate sees. $D$ grows logarithmically. A fixed spin threshold and the low-spin neutral multiplicities have not been priced.

**PROVED (normalization inside zero flux).** The same bound holds for the high-spin excited insertion with denominator $Z_V^0=\operatorname{Tr}(P_0T^V)$ separately on each torus. In (4) replace $T^{V/2}$ by $P_0T^{V/2}$. This operator has kernel $A^0(x,y)=\tfrac18\sum_c A(c x,y)$, a positive average over the eight centre translates of the endpoint. Translating a spatial link by a centre sign preserves its degree. Averaging the same approximants therefore gives $|A^0-A^0_{\rm app}|\le r A^0$. Since $P_0$ commutes with $T$, the squared norm in the denominator is exactly $Z_V^0$. This proves $\operatorname{Tr}(Q_D S_{\rm exc}T^V)/Z_V^0\le3V^3r^2$ and the bound $C_{\rm spin}$ in (6) for this separately normalized neutral excited insertion. The denominator includes the neutral vacuum. Converting to units of the vacuum eigenvalue would also require the neutral multiplicity $Z_V^0/\lambda^V$.

**PROVED (actual neutral transfer eigenstates).** The same estimate prices a spectral tail of the **original** spatial plaquette, without changing its insertion. Order the neutral transfer eigenvalues $\lambda_1^0\ge\lambda_2^0\ge\cdots$ with multiplicities, starting with the vacuum. Define the integer

$$
 R_V=\operatorname{rank}\Pi_{D-1}=\left[\frac{D(D+1)(2D+1)}6\right]^{3V^3},
 \qquad Y_V=\sum_{i>R_V}(\lambda_i^0)^V .
$$

The rank here is on the full link space, an explicit upper bound for the rank on the invariant neutral space. Indeed the $n$th block on one link has dimension $(n+1)^2$. For any rank-at-most-$R_V$ projection, its diagonal entries in the neutral transfer eigenbasis lie in $[0,1]$ and sum to at most $R_V$. Their weighted sum with decreasing weights $(\lambda_i^0)^V$ is at most the sum of the first $R_V$ weights, by moving weight to the largest entries. Taking the neutral restriction of $\Pi_{D-1}$ proves

$$
 Y_V/Z_V^0\le \operatorname{Tr}(P_0 T^V Q_D)/Z_V^0\le 3V^3 r^2 . \tag{6a}
$$

Equivalently this is the squared error of the best rank-$R_V$ approximation to the neutral half-torus kernel, bounded by the error of its explicit spatial-link projection. At $s>0$ this is an infinite-state tail: all one-link kinetic multipliers are strictly positive by the series below, the spatial weights are invertible at fixed volume, and the gauge average is identity on gauge-invariant fields. The transfer is thus injective on the neutral physical space. Characters of an internal spatial plaquette already span an infinite-dimensional neutral subspace, since its holonomy is Haar under the slice reference measure. Compactness then gives infinitely many positive neutral eigenvalues. The number $R_V$ grows rapidly with the cutoff.

Let $G_V$ be the projection onto neutral states with eigenvalue strictly below $\lambda_{R_V}^0$. This convention retains the entire multiplet at a tie. The eigenvalue threshold is continuous in $s$ by the min–max principle and the resulting spectral projection is measurable. At $s=0$ use zero for the weight of the tail. Since $G_V$ commutes with $T$ and $\|O\|\le1$, the signed contribution of **these states themselves** satisfies

$$
 \left|H\int_J\Delta\operatorname{Tr}(\rho G_V O)\,ds\right|
 \le 3H(N^3+Q^3)r^2\le \frac{18q^4(1+q^3)}{N^2}. \tag{6b}
$$

The bound is the same with the two traces normalized by their own $Z_V^0$. The lowest neutral excitation energy and the number of low-energy glueball states remain unestimated.

There is also an endpoint bound directly in units of the cubic defect. Erase precisely $Y_V$ from $Z_V$ (or, separately, from $Z_V^0$) and denote the resulting defect by $\widehat\Phi$ in that ensemble. At a tie the sum of erased eigenvalue weights is independent of basis. For all late witnesses with $6q^3\le N^6$, (6a) gives $Y_V/Z_V^0\le3V^3N^{-9}\le1/2$. In either ensemble, the change in its log partition is nonnegative and at most $2Y_V/Z_V^0\le6V^3N^{-9}$ by $-\log(1-x)\le2x$ on $[0,1/2]$. Each of the two log changes stays in its own fixed interval. Therefore for every $I\subset[0,b]$, with brackets denoting endpoint increments,

$$
 \big|[\Phi-\widehat\Phi]_I\big|
 \le C_{\rm log}:=\frac{6(q^4+q^3)}{N^6}. \tag{6c}
$$

For the full ensemble $[\Phi]_J$ is the requested pressure-scaled plaquette integral. Equation (6c) charges erasure of the ordered tail at both endpoints. Equation (6b) charges the marked contribution of the states strictly below the threshold, retaining a multiplet that straddles rank $R_V$. The endpoint estimate takes no derivative of a spectral projection or a pinned partition.

**PROVED (finite transfer matrix at every time slice).** One can express the remaining full defect using a specified matrix without access to the unknown transfer eigenvectors. Put $P=\Pi_{D-1}$ and $T_P=PTP$ on its finite-dimensional range. Write $Z_{V,P}=\operatorname{Tr}(T_P^V)$ and $\Phi_P=q^4\log Z_{N,P}-\log Z_{Q,P}$. The matrix entries are those of the original symmetric Wilson kernel between products of matrix coefficients of indices below $D$. All plaquette weights in these integrals are the original ones.

On the full slice or on its invariant neutral subspace let $A=T^{1/2}PT^{1/2}$. It has the same nonzero eigenvalues as $PTP$ by the two products of $PT^{1/2}$ with its adjoint. Since $0\le A\le T$, min–max gives $\operatorname{Tr}A^V\le\operatorname{Tr}T^V$. In a $T$-eigenbasis, put $p_i=\langle\psi_i,P\psi_i\rangle$. Convexity of $x^V$ in the spectral measure of $A$ at $\psi_i$ and the scalar inequality $p_i^V\ge1-V(1-p_i)$ give

$$
 \operatorname{Tr}A^V\ \ge\ \sum_i\langle\psi_i,A\psi_i\rangle^V
 =\sum_i\lambda_i^V p_i^V
 \ \ge\ \operatorname{Tr}T^V-V\operatorname{Tr}((1-P)T^V).
$$

A second derivation uses Schatten Hölder. With $x=\operatorname{Tr}((1-P)T^V)/Z$ in the chosen sector, $(1-x)Z=\operatorname{Tr}(T^{V-1}A)\le Z^{(V-1)/V}(\operatorname{Tr}A^V)^{1/V}$. Also $\|A\|_{S_V}\le\|T^{1/2}\|_{S_{2V}}^2$. Hence $(1-x)^V\le\operatorname{Tr}A^V/Z\le1$, recovering the same factor $V$ by the scalar Bernoulli inequality.

Thus the fractional loss from projecting at **all $V$ times** is at most $3V^4r^2$, using (5) or its neutral half-kernel version. The factor $V$ pays for the repeated projection, with no independence assumption between time slices. For $6q^4\le N^5$ the loss is at most $1/2$, giving $0\le\log Z_V-\log Z_{V,P}\le6V^4N^{-9}$ uniformly on $[0,b]$. The identical statement holds for the neutral partition and its neutral compression. In particular,

$$
 \left|H\int_\alpha^\gamma\delta_s(1,1)\,ds-[\Phi_P]_\alpha^\gamma\right|
 \le \frac{12q^4}{N^5},\qquad
 |\Phi_q(N,b)-\Phi_P(N,b)|\le\frac{6q^4}{N^5}. \tag{6d}
$$

Here $[\Phi_P]_\alpha^\gamma=\Phi_P(N,\gamma)-\Phi_P(N,\alpha)$ for $0\le\alpha\le\gamma\le b$. The single-endpoint bound uses the sign of both log losses and $q^4 N^4=Q^4$. At $s=0$ both uncompressed and compressed partitions equal one. A finite-matrix estimate $\Phi_P(N,b)\le\tau-6q^4/N^5$ would therefore suffice along infinitely many witnesses. The same statement with $B_q$ gives the doubling entrance. The matrix dimension $R_V$ increases with the cutoff and the signed estimate on its traces is open. The comparison first returns to the full Wilson defect, where row 2080 applies. The compression itself singles out a time direction.

**PROVED (residual identity).** The exact remaining last-unit term is

$$
 L_J=H\int_J \Delta\operatorname{Tr}(\rho \Pi_D O \Pi_D)\,ds,\qquad
 \Phi_q(N,b)-\Phi_q(N,b-1)=L_J+\sum_S E_S . \tag{7}
$$

For an assigned last-unit debit $A$, $L_J\le A-\sum_S E_S$ is exactly what is needed. The bound $L_J\le A-C_{\rm spin}$ suffices. For a full direct seed the exact right side for $L_J$ is $\tau-\Phi_q(N,b-1)-\sum_S E_S$. The same split with $S_{\rm exc}$ names the low-spin excited neutral obligation separately. Its finite link space still has ambient dimension $\big[\sum_{n=0}^D(n+1)^2\big]^{3V^3}=\big[(D+1)(D+2)(2D+3)/6\big]^{3V^3}$ before imposing Gauss' law. Cutting the representation tail alone gives no useful count of thermally occupied states in this space.

## A signed part carried by neutral holonomies on the outer cut

**PROVED (a different decomposition of the same response).** Fix the face of the outer box with $x_4=2w$. In its flat interior use the rectangles in directions 1 and 2 with sides $[-w,w]$ and $[a,a+w]$, at $x_3=c$. Choose $a=-w,-w+2,\ldots,-2$ and $c=-w,-w+2,\ldots,w-2$. Traverse the corresponding **exterior staples** in order, based at a fixed corner of each rectangle. The radial links cancel successively, leaving the rectangle translated to $x_4=2w+1$, conjugated by the first radial link. Denote the list of these based holonomies by $\Gamma$. Each loop is contractible and invariant under all electric centre flips at the level of its trace. Pinning its group value to the identity is gauge invariant. The loops have limiting physical sides $n_0/4$ and $n_0/8$.

There are $R_*=w^2/2$ such loops. Reserve the $m=2w$ consecutive direction-1 links on the translated side $x_2=a$ of each one. There are $w^3$ reserved links. A unit square contains two parallel direction-1 links only on adjacent transverse rows. Distinct reserved rows are separated by at least two, and consecutive collinear links share no plaquette. The opposite long sides have $x_2=a+w\ge0$ and contain no reserved links. All transverse connectors and radial conjugations use the other links. These facts also count the packing by scanning the $w/2$ permitted second coordinates and $w$ third coordinates at each of $2w$ first-coordinate starts.

Conditional on all links outside these runs in the **actual sewn Wilson measure**, the reserved links are independent. Each has a translated probability-Haar density proportional to $e^{t p(g)}$ with $0\le t\le6s$, also for every $u,v\in[0,1]$. The six staples may be completely correlated before this conditioning. Condition on one additional reserved link when a crossing face uses it. Fixing that link inserts a deterministic matrix in its path. Each path still contains at least $m-1$ independent factors. The products for different loops remain conditionally independent.

**PROVED (all representation labels, two derivations).** Write $\chi_n$ for the character of doubled spin $n$ and $d=n+1$. For a central tilted link the normalized Fourier multiplier is $I_d(t)/I_1(t)$ for $t>0$, where

$$
 I_k(t)=\sum_{a\ge0}\frac{(t/2)^{2a+k}}{a!(a+k)!}.
$$

First expand $e^{t\chi_1/2}$ in tensor powers. In $\chi_1^{n+2a}$ the multiplicity of $\chi_n$ is $\binom{n+2a}{a}-\binom{n+2a}{a-1}$ (with the second term zero at $a=0$). This follows by multiplying by $\chi_1$, which steps the index up or down and stops at zero. Substitution gives coefficient $2d I_d(t)/t$. Alternatively integrate directly on unit quaternions. The class angle $\theta$ has density $(2/\pi)\sin^2\theta$ and $\chi_n=\sin(d\theta)/\sin\theta$. The coefficient is $I_n-I_{n+2}=2d I_d/t$ by the sine product and the series above. The cosine Fourier coefficients $I_k$ themselves follow by multiplying the series of $\exp(te^{i\theta}/2)$ and $\exp(te^{-i\theta}/2)$. Divide by the Haar normalizer $2I_1/t$ and by $d$ in both calculations. At zero the nonconstant multipliers vanish.

For completeness set $r_k=I_{k+1}/I_k$. Differentiating the series gives $r_k'=1-(2k+1)r_k/t-r_k^2$. The positive zero of the right side is $u_k=\exp[-\operatorname{arsinh}((k+1/2)/t)]$. Near zero $r_k\sim t/[2(k+1)]<u_k\sim t/(2k+1)$. At first contact the derivative of $r_k-u_k$ would be $-u_k'<0$. Thus $r_k\le u_k$ everywhere. For $k\ge1$, $\operatorname{arsinh}(x)\ge x/(1+x)$ by integration, hence $r_k\le e^{-1/(1+t)}$. Multiplying these bounds from $k=1$ to $d-1$ gives $I_d/I_1\le e^{-(d-1)/(1+t)}$. This rebuilds the line estimate in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-solve2-astra62.md` lines 15–38. Its role here is to control the error of an explicit change to the two periodic exterior laws.

A product with at least $m-1$ reserved links has a density differing pointwise from Haar density one by at most

$$
 \eta=\sum_{n\ge1}(n+1)^2 z^n=\frac{1+z}{(1-z)^3}-1,\qquad
 z=\exp[-(m-1)/(1+6b)]. \tag{8}
$$

Translations, fixed connectors and inverses act by unitaries on each irreducible matrix. Fourier inversion costs $d^2$ per index, counting all matrix entries. The same count is the dimension $\binom{n+3}{3}-\binom{n+1}{3}$ of degree-$n$ harmonics on the unit three-sphere. The series is absolutely convergent. For an explicit representation tail beginning at index $D'\ge1$, replace (8) by

$$
 z^{D'}\left[\frac{(D'+1)^2}{1-z}
 +\frac{2(D'+1)z}{(1-z)^2}+\frac{z(1+z)}{(1-z)^3}\right].
$$

These sums follow both by differentiating the geometric series and by multiplying by $(1-z)^3$ and taking finite differences of $(n+1)^2$. In particular $\eta\le22z$ for $z\le1/2$.

**PROVED (which signed term is small).** Let $h=(1,\ldots,1)$ be the prescribed list of identity holonomies. Write $m_V^h(u,v)=E_{V,s,u,v}(X\mid\Gamma=h)$. This is a density-defined conditioning at a point. Starting with product Haar, solve for the last reserved link of each path at value $h$ with all others fixed. Left/right invariance gives unit Haar Jacobian and a positive smooth finite integral depending on $h,u,v$. This defines the version at the identity and justifies differentiation under the constrained integral. No boundary was taken open. Use this common value to define the following signed part of the original comparison.

$$
 D_\Gamma=H\int_J\{\delta_s(1,1)-[m_N^h(1,1)-m_Q^h(1,1)]\}\,ds . \tag{9}
$$

Here is its exact dependence on the exterior. For $X$, let $\mathcal F$ fix all nonreserved links. For a moment involving $X,p_f,p_g$ with $(f,g)\in C_1\times C_2$, also fix the reserved link of $g$ if it uses one. The mark $X$ and $f$ use none. For every product $Y$ of the insertions in that moment, $|Y|\le1$ and $Y$ is $\mathcal F$-measurable. Let $k_\mathcal F(h)$ be the conditional density of $\Gamma$. For sufficiently late cutoffs $\eta<1$. Equation (8) and conditional independence give

$$
 L_*=(1-\eta)^{R_*}\le k_\mathcal F(h)\le U_*=(1+\eta)^{R_*},\qquad
 E(Y)-E(Y\mid\Gamma=h)=-\frac{\operatorname{Cov}(Y,k_\mathcal F(h))}{E k_\mathcal F(h)} . \tag{10}
$$

The covariance and its denominator are evaluated separately under each actual periodic law, at its own $s,u,v$. The proof works pointwise for these local line integrations. It requires no estimate on the difference of the complete pinned laws. Write $\epsilon=U_*/L_*-1$ for $\eta<1$. The ratio $k_\mathcal F(h)/E k_\mathcal F(h)$ differs from one by at most $\epsilon$. The change of each moment costs at most $\epsilon$. For the normalized neutral twist mixture of the marked spatial plaquette, take the positive average of the eight temporal-twist integrals, include the twist among the variables conditioned upon and put the seams outside the core. The bound $6s$ persists even for a signed staple. Using the original neutral weight $\operatorname{Tr}(P_0T^V)/Z_V\le1$ prices this change also within the full normalized plaquette mean. The finite-volume neutral vacuum subtraction was handled separately in (3).

In particular $|D_\Gamma|\le 2H\epsilon$. On the pinned tori both axes of (2) still have identical interiors, since $\Gamma$ is outside $D_2$. Thus (9) equally prices the difference of the **two-cut connected responses** before and after this pinning. For a fixed face pair, expanding the third cumulant into moments gives a pinning error at most $(1+3\cdot2+2\cdot3)\epsilon=13\epsilon$ per volume. Products are telescoped using moments of norm at most one. Even after summing absolute errors over all face pairs, integrating the square and allowing both exteriors, the cost is at most

$$
 C_{\rm pairs}=26H b^2M_1M_2\epsilon. \tag{11}
$$

The signed corner evaluation $2H\epsilon$ is sharper. For a single cut the corresponding covariance error costs at most $6HbM_1\epsilon$, by keeping $v=1$ in (2) and expanding the two covariance terms. The remaining signed response with $h$ fixed still needs a bound within the pressure budget. In particular pinning breaks translation invariance, so its marked spatial plaquette cannot simply be substituted for the derivative of a pinned partition function.

**PROVED (uniform pinning cost).** Require $m-1\ge16(1+6b)\log N$. This holds eventually since $m$ grows linearly in $N$ whereas $b=O(\log N)$. Then $z\le N^{-16}$, $R_*\le N^2/128$, $\eta\le1/2$ and $R_*\eta\le1/8$ for $N\ge32$. The elementary inequalities $\log[(1+y)/(1-y)]\le4y$ for $0\le y\le1/2$ and $e^x-1\le2x$ for $0\le x\le1/2$ give $\epsilon\le8R_*\eta\le(11/8)N^{-14}$. Therefore

$$
 |D_\Gamma|\le C_\Gamma:=\tfrac{33}{2}q^4 N^{-10},\qquad
 C_{\rm pairs}\le123552\,q^4 b^2 N^{-4}. \tag{12}
$$

The latter uses $M_i\le24N^3$. These constants cover the full interval of length one and all spins at full sewing. Equations (6) and (12) concern two decompositions of the same integral. Their missing terms differ.

## Pressure costs and what can carry them

**PROVED (allowances).** The bounds below hold for all sufficiently late members of the already chosen witness sequence. Write $[a]_J=a(b)-a(b-1)$. Each row uses the original sign and the full $H=6(qN)^4$. The spin insertion, energy-rank tail, endpoint deletion and holonomy pinning are alternative decompositions of the same integral. The all-face estimate in (11) also bounds every subtotal of its error.

| Part on $J$ | Bound on absolute pressure cost | Divided by $\tau$ | Divided by $B_q=q^4/1600$ |
|---|---:|---:|---:|
| Common Wilson action constant, or volume-independent term in the mean | $0$ | $0$ | $0$ |
| High-spin insertion (3), including all neutral excited states and also allowing all other sectors together | $C_{\rm spin}=36q^4(1+q^3)/N^2$ | $2916q^4(1+q^3)/[(q-1)N^2]$ | $57600(1+q^3)/N^2$ |
| Actual neutral eigenstates in (6b), beyond the explicit rank with ties retained | $C_{\rm spin}/2$ | $1458q^4(1+q^3)/[(q-1)N^2]$ | $28800(1+q^3)/N^2$ |
| Deletion of the neutral thermal eigenvalue tail (6c), endpoint increment | $6(q^4+q^3)/N^6$ | $486(q^4+q^3)/[(q-1)N^6]$ | $9600(1+1/q)/N^6$ |
| Compressing the actual transfer at every time slice, endpoint increment (6d) | $12q^4/N^5$ | $972q^4/[(q-1)N^5]$ | $19200/N^5$ |
| Pinning the $w^2/2$ exterior loops to identity, signed corner (9) | $C_\Gamma=33q^4/(2N^{10})$ | $2673q^4/[2(q-1)N^{10}]$ | $26400/N^{10}$ |
| Same pinning error, summed in absolute value over both cut surfaces | $C_{\rm pairs}$ in (11) | $\le81\cdot123552\,q^4 b^2/[(q-1)N^4]$ | $\le1600\cdot123552\,b^2/N^4$ |
| Long-box electric-sector correction $-[\log(Z_Q/Z_Q^0)]_J$ | $\log 8$ | $81\log8/(q-1)$ | $1600\log8/q^4$ |
| Short-box electric-sector correction $q^4[\log(Z_N/Z_N^0)]_J$ | $q^4\log 8$ | $81q^4\log8/(q-1)$ | $1600\log8$ |
| Low-spin term $L_J$, or the remaining identity-pinned signed integral in (9), from the norm bound $\|O\|\le1$ alone | $2H=12q^4N^4$ | $972q^4N^4/(q-1)$ | $19200N^4$ |

For example fix $q=256$. Then $\tau=85/27$ and $B_q=67108864/25$. Once $N\ge2^{36}$ and the two displayed late inequalities on $b,m$ hold, each of $C_{\rm spin}$ and $C_\Gamma$ is individually at most $\tau/32$ and hence below $B_q/32$. These are sufficient conditions. The calibration gives eventual validity, with no effective first witness index claimed. For general fixed $q$, (6), (11) and (12) each tend to zero against either fixed allowance. No numerical values of the signed observables have been substituted.

**PROVED (electric correction).** Fix one transfer axis and let $Z^0_V=\operatorname{Tr}(P_0 T^V)$. The three independent centre flips give eight electric projections summing to one. $Z^0_V$ is the average of the eight temporal-twist partitions. Each is a positive integral, and the untwisted one is $Z_V$. Thus $1\le Z_V/Z^0_V\le8$. Substituting $\log Z_V=\log Z^0_V+\log(Z_V/Z^0_V)$ at both endpoints proves the table entries. This decomposition concerns the total derivative of the partition functions. Isotropy in (3) was used **before** splitting the spatial plaquette mean. A fixed-sector spatial insertion alone does not differentiate the twisted partition function. The short-box factor $q^4$ makes sector counting too expensive as a proof of either test. The upper bound for the long box gives no lower bound on its actual cost. See `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage3.lean` lines 224–240, 294–301 and 2874–2884.

**PROVED (which states could dominate at a weak endpoint).** Enlarge the four periods successively from $N$ to $Q$. At the $k$th step, $0\le k<4$, take the direction being enlarged as time, so the transverse box has $k$ sides $Q$ and $3-k$ sides $N$. Let $\lambda$ be the top eigenvalue of this box's transfer, and $\lambda_e$ the top in electric sector $e$. An absent sector contributes zero. Write $Z_e=\operatorname{Tr}(P_eT^N)$. The positive top is neutral by the same finite-volume argument as above. The following three nonnegative quantities separate one leading winding-flux state per charged sector, the remaining charged multiplicity and the excited neutral multiplicity.

$$
 u_{\rm wrap}=\sum_{e\ne0}(\lambda_e/\lambda)^N,\quad
 u_{\rm ch}=\sum_{e\ne0}(Z_e-\lambda_e^N)/\lambda^N,\quad
 u_0=Z_0/\lambda^N-1 .
$$

Use the values for each transverse box to set $S_b=\sum_{k=0}^3 q^{3-k}\log(1+u_{\rm wrap}+u_{\rm ch}+u_0)$ at coupling $b$. Then

$$
              (q-1)S_b\le\Phi_q(N,b)\le qS_b. \tag{13}
$$

Indeed, if $p_i=\lambda_i^N/\sum_j\lambda_j^N$, the one-period defect $q\log\operatorname{Tr}T^N-\log\operatorname{Tr}T^{qN}$ is $-\log\sum_i p_i^q$. The largest $p_i$ equals $1/(1+u_{\rm wrap}+u_{\rm ch}+u_0)$. Bounding the sum of powers from below by its maximal term and from above by $p_{\max}^{q-1}\sum_i p_i$ proves (13) after telescoping with weights $q^3,q^2,q,1$. Equivalently the two bounds follow directly from $\lambda^{qN}\le\operatorname{Tr}T^{qN}\le\lambda^{(q-1)N}\operatorname{Tr}T^N$. This allocation counts one leading state per charged sector. A pair of winding fluxes can carry zero net electric flux.

At a calibrated endpoint $S_b>1/81$ would rule out the cubic seed there, and $S_b\le(q-1)/(81q)$ would prove it there. For example (13) implies $\Phi_q\ge q^3(q-1)\log(Z_N/Z_N^0)$, since $Z_N^0\ge\lambda^N$ on the first transverse cube. A charged fraction above $1-\exp[-1/(81q^3)]$ in the short cube alone would rule out the seed. A smaller charged fraction leaves the within-sector multiplicities to be measured. **ARGUED (interpretation).** Neither the flux-sector weights nor the low-spin neutral trace on these boxes were estimated finely enough to rank them. Actual dominance between charged and neutral multiplicity is undetermined. The local action constant cancels. The spectral and pinning errors priced above cannot exhaust a fixed budget at late cutoffs. Differentiating the inequalities in (13) would not determine the sign of a coupling increment. Equation (13) supplies a diagnostic, with no premise that its sum is small. Row 2091's checked composite stiffness bound illustrates how assuming such a premise can already impose an all-sector seed. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-p4-1w-carbon-check-astra62.md` lines 63–69.

## Tests and remaining obstruction

- **PROVED (spectator test).** Tensor with a decoupled centre-trivial factor with a gapless spectrum. The Wilson marginal and its pinning corrections stay fixed. With the link cutoff acting on the Wilson factor, the summed high-spin weight has the same bound since the spectator trace divides out. The product defect acquires $q^4\log Z_{\rm sp}(N)-\log Z_{\rm sp}(Q)$. If the spectator is fixed during the interpolation it enters the integration constant. If its coupling varies it also supplies its own derivative. In (13) it raises the neutral thermal multiplicity. The implication from the partial costs to a full seed fails this test. The pinned record gives a concrete wall-invisible product with an increase **at least** $(q^4-q^2)D^2\log(3/2)$ for its prescribed binary-plane parameters. CITED, same-provider check, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-exit-check-astra62.md` lines 149–169.
- **CITED and PROVED (coexistence test).** The fixed-weak-head two-Wilson twin has coexisting states and fails the strict thermal seed at every allowed size. The fourth twin can match any prescribed finite set of Wilson log modes and fails the cubic bound at coexistence. See the cross-provider checks in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-wpar-astra62-check-opus.md` lines 71–80 and 172, and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-select-astra62-check-opus.md` lines 37–55, 131–159. Neither weight has the pure Wilson log action used for the constants in (4)–(12). Furthermore, line randomization as a proposed sufficient condition **actually fails** this test. For any one fixed strictly positive continuous twin plaquette weight $w_t$, let $a=(\min w_t/\max w_t)^6>0$. At full coupling each conditional one-link density is between $a$ and $a^{-1}$. Each independent link then has a Haar component of mass $a$. After $r$ such links the product density differs from one in sup norm by at most $a^{-1}(1-a)^{r-1}$. Expand the first $r-1$ factors by their Haar component and use the last density for the sup bound. Thus large rectangles randomize and their pinning correction vanishes even at that fixed coexistence weight as the box grows. Here $a$ depends on the twin parameters. The fourth twin also precludes inferring a seed from agreement of finitely many action coefficients.
- **PROVED (massless-branch test).** For the compact $U(1)$ Wilson action the Taylor half-kernel proof works with integer Fourier modes and the same local length bound. For the collar, the multiplier at charge $n$ is $I_{|n|}(t)/I_0(t)$ by direct circle integration. The ratio proof preceding (8) starts at $k=0$ and gives at most $\exp[-|n|/(2(1+t))]$. There are two modes per positive $|n|$. Thus the analogous thin-loop pinning also works at fixed weak coupling or along $b=O(\log N)$ with adjusted constants. Both controls are compatible with a massless photon. For the difference between the detailed Villain proof and the Wilson discussion see `.claude/science/physics-loops/ym4d-hard-route-20261030/library/gap-u1-audit-opus.md` lines 10–17 and [Fröhlich and Spencer](https://doi.org/10.1007/BF01213610).
- **PROVED (circularity and a failed local estimate).** Equation (10) integrates actual conditional Wilson links. It does not assume that changing the remote boundary weakly affects $X$. Perfect correlation of two crossing events of probability $p$ gives joint probability $p$ even when $p^2$ is small. A second cut cannot supply a second independent suppression without a joint argument. The short-loop obstruction is visible already in row 2199's first allowed square-pair coefficient, which contains an annular connected covariance times a difference of expectations of a single exterior square in the two holed tori. CITED, `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-collars-astra62.md` lines 213–247. For a square translated out of a flat facet, hold every other link at identity and leave one of its tangential sides free in the cut exterior. Five incident faces remain. Its conditional square mean is the scalar mean under $e^{5s p(g)}\,dg$, which tends to one by concentration at the identity. Haar gives zero by $g\mapsto-g$. Continuity supplies open neighbourhoods of the conditioning for each finite $s$. The path argument cannot replace this local conditional square by Haar uniformly at weak coupling. This is a failure of that **particular estimate**, with no lower bound on the actual signed difference of the two periodic marginals.

**ARGUED (first unproved signed comparison).** In (9) the remainder is exactly $H\int_J[m_N^h(1,1)-m_Q^h(1,1)]\,ds$. Its two exteriors retain all the short loop shapes, the conditional laws of the run links given their products, and different sewing normalizers. In (7) the corresponding obstruction is a bound on the low-spin plaquette response in the actual periodic thermal state, including its neutral excited trace and the normalized sector weights. The norm bound for each remainder is $2H$ in the table. A signed upper bound small enough for either budget is unproved. A conditional bound for all complete boundary fields would be an additional assumption. The cited $\beta=4/5$ and $\beta=1$ tests concern other stated inequalities on small boxes and supply no weak-coupling counterexample here. See `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md` lines 2178, 2181, 2184–2185.

## Earlier intervals and a second collar

**PROVED.** Keep $N,Q,D$ and the loops fixed at their values chosen for $b$. All tail bounds use only $0\le s\le b$. For **any** interval $I\subset[0,b]$, the bounds in (6), (6b), (11) and (12) acquire a factor $|I|$, with the left sides evaluated on $I$. The endpoint bounds (6c) and (6d) keep the same allowances regardless of interval length. In particular these specified parts of the entire Haar-to-weak integral cost $o(\tau)$ and $o(B_q)$, since $b=O(\log N)$. This treats earlier intervals even when the physical box spans more running-coupling lengths. It supplies no corresponding bound for the earlier low-spin or pinned increments. For instance the direct full seed would follow from $L_{[0,b]}\le\tau-bC_{\rm spin}$ along infinitely many prescribed witnesses. Replacing $\tau$ here by $B_q$ gives a sufficient entrance for the doubling route.

**CHECKED (Opus, cross-provider record for row 2080).** The check described as in progress in the brief is present at this pin. Its domain is finite $\beta\ge0$, integer side at least three and the full untwisted $Z$. The bound $d_q(D)\le1/1600$ is an entrance assumption. At $q=256$ six doublings suffice from that entrance. The check gives no entrance on the calibrated sequence. `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-contraction-opus.md` lines 23–25, 40–59 and 160–178.

**PROVED.** A second collar is already present in (2) and (11). For another collar take $D_3$ of radius $3w$, which also embeds, and give all $M_3=24(6w)(6w+1)^2$ crossing faces multiplier $z_3$. The outer exterior must be weighted by the partition function of the entire enclosed region with the two previous sewings. This follows by applying the Fubini formula for $Z(\xi)$ a second time. In particular the kernel for the new annulus is proportional to its own Wilson weight times that **inner partition function**. The mixed derivative is $s^3\Delta\kappa(X,B_1,B_2,B_3)$. Closing any cut leaves a common interior, so integration over the unit cube recovers the signed mean. The same outside-loop construction can be put on the outer facet of $D_3$, or on both flat facets with disjoint reserved runs and no face shared by two reserved links. At most three reserved links have to be fixed for any one product of insertions. Replace $R_*$ by the combined loop count and $m-1$ by $m-3$ in (8)–(10). The change in each four-variable cumulant under this pinning costs at most $75\epsilon$ per volume, from $\sum_{j=1}^4 {4\brace j} j!=1+14+36+24$. Its integrated pinning error costs at most $150H b^3 M_1M_2M_3\epsilon$ on $J$. With $R_*$ at most doubled the exponential in (8) beats these extra surface powers. This construction controls the pinning error. The true pinned four-point cumulant still needs a signed estimate across the new annulus.

## Verification and scope

**CHECKED (author, Lean kernel).** The local 4.36.0 kernel at compiler revision `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` ran the submitted source with one thread and `-M 4000`. The memory-pressure check immediately before the final run reported 51% free. The source and its replay copy matched byte for byte. A preliminary version of the packing enumeration needed explicit list operations for the `Init` environment. The final run exited zero. Source SHA-256 is `1352d8c056deec4f37775adaea5676ab17dc0c681a79f77473ba203fe5b67ed0` and log SHA-256 is `d7bb6ddb99949cddf8e73c9ad7dd1a2894320dca99fd37385b57f1e5d475acc6`. The files are `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-twobox/TwoBox.lean` and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmte-twobox/lean.log`.

The two evaluations of the SU(2) coefficients also have a direct finite check. For $0\le k\le10$ and $0\le n\le12$ the code compares the tensor recurrence for $\chi_1^k$ to its coefficient from the class-angle Fourier integral and from radial quaternion integration. In the latter calculation $E(2p)^{2j}=\binom{2j}{j}/(j+1)$ and the odd moments vanish. Indeed the density $(2/\pi)\sqrt{1-p^2}$ yields successive even-moment ratio $2(2j+1)/(j+2)$ for $2p$ by integration by parts. The degree-$n$ character polynomial has coefficients $(-1)^a\binom{n-a}{a}$ on $(2p)^{n-2a}$ by the two-step character recurrence. Thus the radial calculation evaluates the integral independently of the tensor decomposition. The kernel also checks the mixed-face counts by enumerating edge memberships, the reserved-row separation, the dimension factors, cumulant coefficients and the pressure constants. Arbitrary-size counts, analytic inequalities and the Wilson transfer estimates have the written proofs above. The analytic bounds are author proofs. No cross-provider review of row 2211 is recorded.

Verbatim output of the ten `#print axioms` commands follows.

~~~text
'TwoBox2211.surface_enumeration' does not depend on any axioms
'TwoBox2211.collar_packing' does not depend on any axioms
'TwoBox2211.incidence' does not depend on any axioms
'TwoBox2211.character_quaternion' does not depend on any axioms
'TwoBox2211.radial_haar_check' does not depend on any axioms
'TwoBox2211.harmonic_dimensions' does not depend on any axioms
'TwoBox2211.cumulant_counts' does not depend on any axioms
'TwoBox2211.tail_constants' does not depend on any axioms
'TwoBox2211.spectral_costs' does not depend on any axioms
'TwoBox2211.budgets_256' does not depend on any axioms
~~~

**CITED (downstream scope).** The CUB theorem would give the gap rate $(2/\ell)\log(2^{18}/5041)$ and a unique vacuum for the release's centred observable, with $\ell=2qn_0$. Its hypothesis is the full, untwisted endpoint defect along infinitely many selected cutoffs. A choice between the centre-projected purity route and the local clustering route would require new information about the three occupations in (13), or an estimate directly on one of those consumers. Their quantifiers are given in `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Offset.lean` lines 701–706 and `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Stage0.lean` lines 225–231 and 243. The corrected cross-provider check of CUB is recorded in `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md` lines 2012–2014.

RESULT: PROVED the one-cut covariance and two-cut cumulant identities, vanishing cutoff-uniform costs for the high-spin insertion and for the actual neutral thermal tail beyond the rank in (6a), and a vanishing cost for fixing the specified exterior holonomies, including their two-cut face-pair errors. Spectator factorization, pin insensitivity at coexistence and Fourier-tail suppression on the massless branch each show why the corresponding partial estimate cannot certify a seed. The first unproved step on the spectral route is an upper bound on the signed low-spin term (7) at the required physical sides. The full endpoint defect is within $6q^4/N^5$ of the defect of the explicit finite transfer matrices in (6d). On the collar route it is the remaining identity-pinned two-box comparison (9). Which low-energy multiplicity dominates, the full cubic bound and the continuum mass gap remain open.
