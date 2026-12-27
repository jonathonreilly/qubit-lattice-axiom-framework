# CU230. A quantitative angle or commutator test for the charged Wilson loss

27 December 2026 UTC. Working strengthening of [FL230 §4](flux230.md) with the same isotropic pure SU(2) Wilson law and [UD229](unstable229.md) interior hypotheses. All constants below are absolute. For each charged base choose a fixed order of coordinate axes. Take the positive plaquettes in the maximum-norm box of radius $\lfloor n/2\rfloor$ about the base, with all their vertices inside. Write $\omega_p=\arccos(\operatorname{Re}P_p)$ and transport each $P_p$ back by the ordered coordinate path to its base, writing the result $Q_p$. Among the six incident faces of the charged link take $p_*$ maximizing $\omega_p$, with any fixed tie rule. Write $Q_*=Q_{p_*}$.

Outside **only** the exceptional pairs in UD229 (1), for sufficiently large $n$,
$$
 6-s_i\ge C n^{-1/6}\quad\Longrightarrow\quad
 \begin{cases}
 \max_{p}|Q_*Q_p-Q_pQ_*|\ge n^{-49/12},\ \text{or}\\
 \max_p\omega_p>11/10,\ \text{or}\\
 \displaystyle\sum_{p\subset\partial B}\omega_p\ge 2\pi-C/n
       \quad\text{for some elementary three-cube }B\text{ in the box}.
 \end{cases}                                                     \tag{1}
$$
There is a second version, replacing the first alternative by
$$
                   \max_\ell |Q_*L_\ell-L_\ell Q_*|\ge n^{-7/12}.    \tag{1a}
$$
Here $L_\ell$ follows the ordered path to the start of a link in the box, traverses that link and returns along the reversed ordered path from its end. These are original Wilson holonomies. The two angle alternatives imply $\max\omega_p\ge\pi/3-C/n$. If the second fails, every face of a witnessing cube has angle at least $2\pi-11/2-C/n$. One can retain the full commutator and angle alternatives at **every** intermediate radius $N\le n$ with $N$ sufficiently large by using $N$ throughout (1), with no extra exceptional cost.

At $n=\lceil\beta^{1/8}\rceil$, $t=A_0/m^2$ and $\beta\asymp\log m$, every direction of the indicated conditional heat-bath band obeys
$$
 \sum_{i\ \mathrm{in\ core}} E\left[1_{\text{none in (1)}}(6-s_i)|h_i f|^2\right]
                 \le C\beta^{-1/48} D(f).                         \tag{2}
$$
Use the interior separation of FL230, and the $O(\beta^{-1/16})D$ cost on the discarded pairs with $6-s_i\le6$. This holds uniformly in volume and pins. No estimate of the complementary share is assumed.

One can also give a direct weighted inequality in terms of Wilson loops. Normalize the measure on core link-field pairs as $d\rho(i,U)=|h_i f(U)|^2d\mu(U)/D(f)$ when $D(f)>0$, a subprobability. For any fixed $0<\delta<\pi/3$ write $A=\{\max_p\omega_p\le\pi/3-\delta\}$ and
$$
 J=\max_\ell(1-\operatorname{Re}(Q_*L_\ell Q_*^{-1}L_\ell^{-1})).
$$
Then
$$
    \int_A(6-s_i)\,d\rho
         \le C_\delta\left(\beta^{-1/48}
                        +\left[\int_A J\,d\rho\right]^{1/7}\right).   \tag{2a}
$$
Indeed $\max_\ell |Q_*L_\ell-L_\ell Q_*|=\sqrt{2J}$. The ordered paths and the marked face can be kept fixed over nested boxes. On good pairs in $A$ use (1a) at the integer part of $\min(n,(2\sqrt{2J})^{-12/7})$, using $n$ if $J=0$. If this size is sufficiently large depending on $\delta$, neither angle alternative holds and the commutator is strictly below threshold. This bounds $6-s_i$ by $C(n^{-1/6}+J^{1/7})$. For smaller sizes enlarge the constant depending on $\delta$ and use $6-s_i\le6$. Integrate, include the exceptional cost and use concavity. The loop may depend on the field and the charged link.

## 1. Abelian approximation in one gauge

Suppose the deficit lower holds with $C\ge1$ and the second alternative fails. By $\sum_{p\ni i}(1-\operatorname{Re}P_p)\ge6-s_i$ and $\cos\omega_{p_*}>0$,
$$
               |\operatorname{Im}Q_*|\ge n^{-1/12}/\sqrt6 .
$$
Take its imaginary direction for the circle. If the first alternative in (1) fails, all $Q_p$ are within $C n^{-4}$ of this circle since $|PQ-QP|=2|\operatorname{Im}P\times\operatorname{Im}Q|$. In the ordered path gauge the links themselves are within $C/n$ of this circle. In fact the 4-links are identity. A $d$-link is identity where all later coordinates vanish. For each $b>d$ use
$$
 U_d(x+e_b)=U_b(x)^{-1}Q_{db}(x)^{-1}U_d(x)U_b(x+e_d).
$$
Extending in either direction costs at most the face error plus twice the largest later link error per step, by subadditivity of distance to a subgroup in the bi-invariant metric. Descending through $d=3,2,1$ thus costs at most three factors $Cn$.

Replace links by nearest circle elements. Each plaquette changes by $O(1/n)$, also in angle by the triangle inequality for distance from identity. If the second alternative fails, the signed principal angles $\theta$ of the replaced field satisfy $|\theta|\le 11/10+C/n$, so $\cos\theta\ge9/20$ for large $n$. The signed oriented cube sums are multiples of $2\pi$. Failure of the third alternative with sufficiently large $C$ makes all those sums zero. The actual link forces in this box are at most $1/n$ by UD229 on the good pairs. They change by $O(1/n)$ by bounded derivatives. Their circle components for the replacements are $d^*\sin\theta$ on the interior. Thus
$$
 d\theta=0,\qquad \|d^*\sin\theta\|_\infty\le C/n.                \tag{3}
$$
Here $d=\sum e^j\wedge\partial_j$ with forward lattice differences, $d^*$ its counting adjoint, and sine acts componentwise. The equations are needed only on a smaller concentric box.

For the version (1a), the same marked component and commutator formula put all $L_\ell$, precisely the links in this gauge, within $C n^{-1/2}$ of the circle. Replace them by their normalized parallel projections. Each parallel component changes by $O(n^{-1})$ by unit norm. In any plaquette product the terms with one perpendicular component are perpendicular to the circle plane, because left and right multiplication by circle elements preserve this splitting. Terms with at least two such components are $O(n^{-1})$, also for reverse links. Thus the real and axial imaginary parts in each based face, including all rebasings for a link force, differ by $O(n^{-1})$. This suffices for the circle component of the force and $\cos\theta\ge9/20$. If a replaced cube has nonzero winding, each replaced face has absolute angle at least $2\pi-5(11/10+O(n^{-1}))$ since the upper angle bound follows from the cosine comparison near $11/10$. On this interval away from zero and $\pi$ the actual angles differ by only $O(n^{-1})$, forcing the third alternative. Hence (3) holds in this version too. Returning from replaced fields to the full covariant differences below costs $O(n^{-1/2})$, sufficient there.

## 2. A discrete interior estimate

Let $g_j=\partial_j\theta$, $b_j=\partial_j(\sin\theta)$, $e=d^*\sin\theta$. On a Euclidean lattice ball in the interior set
$$
 E(R)=\sum_{|x|<R}\sum_j g_j\cdot b_j,
 \qquad g_j=d(\iota_j\theta),\quad d^* b_j=\partial_j e,
 \qquad b_j=A_j g_j,\quad \alpha I\le A_j\le I.
$$
Here $\iota_j$ is contraction by $e_j$, the identities follow from the exterior algebra anticommutator and (3), and the diagonal matrices of divided differences admit $\alpha=9/20$. Center the balls at any lattice point, suppressing the translation. If $\sigma$ bounds $|e|$ locally and the equations hold on the ball with a fixed four-layer margin, then for all sufficiently large $R$
$$
                    E(R/2)\le 2^{-8/3} E(R)+C R^4\sigma^2.          \tag{4}
$$
We give the proof below. Also $E(R)\le C R^2+C R^4\sigma^2$ if the equations hold out to $2R+4$ and $|\theta|$ is bounded as in §1. To see this, pair $d^*b_j=\partial_j e$ with $\chi^2\iota_j\theta$, for a cutoff on $B_{2R}$ equal to one on $B_R$, with differences bounded by $C/R$. Put $T=\sum_{x,j}\chi^2 g_j\cdot b_j$. The left side is $T$ up to $C R\sqrt T+C R^2$ since differences of $\chi^2$ at $x$ cost $C(\chi(x)/R+1/R^2)$ and $\theta,b_j$ are bounded. On the right move the difference onto the test. At each point its backwards difference costs $C(\chi^2|\partial_j^-\theta|+1/R)$, writing the product with the cutoff at the current point. Replacing the cutoff by its translate at the backwards base also costs $C/R$. Thus the right side costs $C\sigma(R^2\sqrt T+R^3)$. Absorption gives the bound.

Start at a dyadic radius comparable to $n$ sufficiently small to use (3) around each point within maximum distance $n/8$. The outer bound is $C n^2$. Iterate (4) to fixed radius. Since $8/3<4$, the error series is bounded by $C n^{4-8/3}\sigma^2$, hence $E$ at this fixed radius is $O(n^{-2/3})$ and every first difference there is $O(n^{-1/3})$. The replaced links commute with their faces, so returning to the actual links gives
$$
                        M_i(\lfloor n/9\rfloor)\le C n^{-1/3}.
$$
Apply FL230 (1) at $\eta=C_0 n^{-1/6}$ with sufficiently large $C_0$. Its radius fits for large $n$, and its lower contradicts this upper. This proves (1) subject to (4). For any smaller $N$, the force and second eigenvalue bounds on the same good pairs imply the corresponding ones at $N$ by restriction and interlacing.

## 3. Scaling the difference equations, including the product

If (4) fails for arbitrarily large constants and lower radius cutoffs, there is a sequence with $R\to\infty$, $E(R)>0$, $R^4\sigma^2/E(R)\to0$ and $E(R/2)>2^{-8/3}E(R)$. On the mesh $1/R$ in the open unit ball set
$$
 U= R(\theta-\bar\theta)/\sqrt{E(R)},\qquad
 (G_j,B_j,f)=R^2(g_j,b_j,e)/\sqrt{E(R)} ,
$$
where $\bar\theta$ is the mean over the concentric ball of half radius. Write $D_j=R\partial_j$ and $d_R=R d$ on this mesh, with cell volume $R^{-4}$. Then $D_j U=G_j=d_R(\iota_j U)$, $d_R^* B_j=D_j f$ and $\|f\|_2=o(1)$. The $G_j,B_j$ are bounded in second norm and $\sum_j G_j\cdot B_j$ has total mass one on the cells with bases inside the ball.

After a subsequence the cellwise constant fields $U$ converge strongly in local $L^2$ to $u\in H^1_{\rm loc}$, the pairs converge weakly to $G_j^0=d(\iota_j u)$ and $B_j^0$ with $d^*B_j^0=0$ in the continuous sense. Here is one justification of compactness. On any smaller ball multilinear interpolation on cubes has first derivatives bounded in second norm by a constant times that of the mesh differences, by averaging parallel edges. Its distance from the cell function is bounded by the same quantity divided by $R$. Poincaré on concentric smaller balls containing the half ball controls the interpolated function itself, since the cell function has zero mean on the union of cells with bases in the half ball, of volume bounded below. Approximation there by averages on fixed small cubes costs at most the cube side times the derivative bound on a slightly larger ball. Finite dimensional compactness and a diagonal choice suffice. Summation by parts identifies all weak derivatives.

For smooth compactly supported $\phi$ test $d_R^* B_j=D_j f$ against $\phi\iota_j U$. The right side tends to zero by moving the difference to the test. Expand $d_R(\phi\iota_j U)$ as $\phi G_j$ plus differences of $\phi$ wedged with translates of $\iota_j U$ by one mesh step. These latter terms converge strongly, since translations by one step cost $O(1/R)$ locally. Reversing the integration by parts in the limit gives distributional convergence of $G_j\cdot B_j$ to $G_j^0\cdot B_j^0$. In particular the nonnegative energy measures converge locally, with no interior singular part. Suppress the superscript from now on. By positivity and approximation of balls by smooth cutoffs,
$$
       H(r)=\int_{|x|<r}\sum_j G_j\cdot B_j,
       \qquad H(1-)\le1,\qquad H(1/2)\ge2^{-8/3}.                    \tag{5}
$$
The cell diameter tends to zero and the limiting sphere has measure zero for this density. This scaling limit is an auxiliary elliptic argument, with no physical continuum hypothesis.

## 4. The three-sphere estimate

Split 2-forms into tangential and normal parts at the sphere through $x\ne0$, denoted by subscripts $T,N$. Pointwise on the mesh,
$$
               G_j\cdot B_j\ge\alpha |(G_j)_T|^2+|(B_j)_N|^2 .
$$
Indeed for $B=A G$, completing the square in the normal variable gives the Schur complement of $A_{NN}$ on $G_T$ plus $(B_N)^t A_{NN}^{-1} B_N$. The first matrix is at least $\alpha I$ by minimization and the second at least $I$. The inequality passes to the limit by product convergence and weak lower semicontinuity against nonnegative smooth cutoffs away from zero.

For almost every sphere of radius $r$, with unit normal $\nu$, integration by parts gives
$$
      H(r)=\sum_j \int_{S_r^3} (\iota_j u)_T\cdot\iota_\nu B_j .
$$
The normal contractions on the right are orthogonal to tangential gradients since $d^*B_j=0$. For smooth fields test this equation with the differential of any scalar extension of a sphere function and use $d^2=0$. For the stated regularity, mollify $u,B_j$ locally in the open ball. The mollifications remain coclosed for $B_j$, and convergence in local $H^1$ for $u$ and local $L^2$ for $B_j$ gives all required sphere limits along a subsequence for almost every radius by integration in $r$.

On $S_r^3$ the component $v$ of a smooth one-form orthogonal to gradients, obtained by subtracting the gradient solving the scalar Poisson equation, obeys
$$
 \|d_S v\|^2=\|\nabla_S v\|^2+2r^{-2}\|v\|^2
       \ge\tfrac12\|d_S v\|^2+2r^{-2}\|v\|^2 .
$$
For the equality expand the squared exterior derivative, integrate the crossed derivative by parts and commute derivatives using $\operatorname{Ric}=2r^{-2}I$ and $d_S^*v=0$. The inequality retains only the skew part. The scalar equation has mean-zero right side and is solved, for example, by division by the positive eigenvalues on nonconstant spherical harmonics. Apply the estimate to the smooth approximations above and pass to the limit. Since tangential restriction commutes with exterior differentiation, Cauchy gives
$$
 H(r)\le\frac r2
     \left(\int_{S_r^3}\sum_j|(G_j)_T|^2\right)^{1/2}
     \left(\int_{S_r^3}\sum_j|(B_j)_N|^2\right)^{1/2}
     \le\frac{r}{4\sqrt\alpha} H'(r).
$$
Hence $r^{-4\sqrt\alpha}H(r)$ is nondecreasing. But $4\sqrt{9/20}>8/3$, contradicting (5). This proves (4).

## 5. Controls and next test

[Finite arithmetic checks](curl230.py) test the winding cube, exponents and Schur bound. Three analytic checks discriminate the steps.

* On a single elementary cube, prescribe outward angles $\pi/3$ on all six faces. Subtract $2\pi$ on one face. These real fluxes sum to zero and are realized by real edge variables. For example, use a spanning tree of the dual octahedron and assign flow to discharge the face demands successively from the leaves. Each dual edge is one oriented primal edge with opposite signs on its two faces. Exponentiating into a common circle restores all six principal angles with nonzero cube winding. Thus a size restriction allowing equality at $\pi/3$ alone cannot give (3). This local construction makes no stationarity claim.
* For an actual Abelian Wilson configuration, put angle $1/n$ on one link, zero on all others on the infinite grid. Then $\theta$ is the curl of this finite potential, $\sigma=O(1/n)$ and $E(R/2)=E(R)>0$ for every $R\ge 10$ centered at the link. A contraction (4) with no force term would fail. This test concerns the discrete equation before any selection by the loss.
* In §4 the constant continuum two-form $G=B=dx_1\wedge dx_2$ with primitive $(x_1dx_2-x_2dx_1)/2$ saturates the radial bound for $\alpha=1$. The energy is proportional to $r^4$ and the primitive on the sphere is dual to half a rotation field. Increasing the factor $4$ in the exponent would fail in this class.

At any fixed charged deficit one can first choose a sufficiently large **fixed** $N$ in (1). The commutator threshold is then a fixed positive number. Bound the weighted occurrence of the three alternatives, or investigate their simultaneous persistence over radii. The angle sum is only a necessary test for winding. Neither the noncommuting fields nor the winding case have been excluded. The small-deficit Gaussian controls in [PC227](alternate227.md) and the unrestricted-running Wilson control [CL229](cold229.md) are unaffected. No estimate here passes by itself to all late waits, the [GA30.5](activation30.md#limits-and-discrimination) heat upper, a total matched construction, a simple vacuum or a physical edge.

**Search and scope.** Main at de138ed5e845d9bce916d6c91d4e20b413fc55f6 and open PR queries for Wilson Hodge and Wilson div curl supplied no matching lemma. Searched for radial estimates on forms, sphere curl, discrete compensated compactness and Morrey estimates for differential forms. [Christian Bär, Theorem 4.2 and (16), pp. 10–11](https://arxiv.org/pdf/1702.02044#page=10) gives the nonzero curl eigenvalue bound on oriented closed Riemannian three-manifolds with $\operatorname{Ric}\ge2\kappa I$, $\kappa>0$, using a modified connection. The particular sphere inequality needed here is derived directly in §4, with gradients removed. [Dan Poliševski, Theorem 2.1 and (2.1)–(2.8), pp. 3–4](https://arxiv.org/pdf/0712.2133#page=3) compares weak limits of vector fields in conjugate Lebesgue exponents under compactness of their divergence and curl in the corresponding negative Sobolev spaces, via auxiliary Poisson problems. We instead have explicit lattice potentials and verify the scaled multiplication step directly. The arithmetic readings of FL230 supply no ellipticity or product compactness hypothesis. Same-lineage working argument with analytic controls. No independent or formal verification.
