# Start A of plan 2740: the flat ring (row 2743, end)

gpt-6.3-astra, max, one session, ended 29 December 2026. Written by the author, NOT CHECKED by another model. This is the whole file.

**Expert prompt (my construction, in the spirit of David Brydges).** Win by an exact covariance identity that keeps the Wilson interaction and the sign of the observable. A one-link force bound loses the projection, independent directions erase the shared face, and free-field comparison admits known counterexamples. Find the first term that can distinguish the interacting theory, keep its full weight through the limits, and bound everything dropped.

# Start A · job 2743 · current summary

**ARGUED.** Keep the Clay problem with the identification of the fields. The Hamiltonian condition alone leaves that identification open. The first question here is which **signed** response survives the exterior average, the sum over the wall and the ordered limits. A conformal scalar passes A with no gap. A universal short-distance inequality would even contradict this Wilson family's own ultraviolet comparison. No purchase or account is needed.

**FAILED.** I have no proof of \(\liminf_{L\to\infty}[A-4Z/15]_L\le0\) or of a Yang–Mills gap. The result is a costed interval and a cancellation, on any one prescribed November refinement in the periodic mixture. All PROVED labels mean written proofs with the stated inputs. No Lean run or independent review.

**PROVED.** [§§2–3](#2-the-adjacent-pair-with-both-posterior-changes) integrate the requested adjacent pair with all four face factors, the residual normalizer, both changes in the posterior and the projected coefficient. The face can reverse a parallel difference at every positive finite heat time. Even the two centered, signed integrands including density changes compare both ways on open sets of actual exteriors (§12). This does not settle the exterior average.

**PROVED.** Write \(M=6(P/a)^3,\ l=\log(3+M)\). In the original (9) it suffices to retain
\[
   [s_0,s_c]=
   \left[\frac{1}{M(1+\beta)^2l},
         \frac{\log M}{12}-\frac{\log(1+\beta)}{16}\right].
\]
The full error is (47). On its initial part through \(1/(l^3(\log l)^2)\), comparing both responses with an incident face deleted separately at each measured link gives a **vanishing total signed difference**, (24). This includes the change of conditional law at the same report. Through \(1/(l\log l)\) even the explicit spatial force can be dropped with the true posterior kept. Neither assertion says the remaining response is small.

**PROVED.** The main Wilson input is the two-wall transfer inequality (38). The crossed arguments in (39) put the derivative cost back on the original torus. Gauge averaging and product-space orthogonality give a cost independent of wall size for shifted momentum tests, (40)–(41). Clustering of the reflected pair then removes the whole late interval, (42). The calculation also prices a comparison with noisy scalar plaquettes in (32). No uniform torus mass or energy-cut point bound enters.

**PROVED conditional on the declarations.** §8 identifies real lifts by ruling out a grade-four discrepancy of zero mean and zero translation flux, using the free quadratic currents. For the two rays, (45) then cancels the entire term proportional to the conditional ray mean, component by component. §10 checks the controls. §11 puts the surviving answer on a physical interval of transfer energy differences, with error at most \(2/L\) in the log mean, via a shear and an antisymmetric pair.

**GUESS, first unproved step.** Control (50) with its sign on the surviving interval. Its large ratios and tiny projections have explicit costs in §13. The needed estimate still concerns the correlated posterior at physical separation. I would bank this face comparison. Another cycle needs a mechanism for that mixed response. Input revisions, checks and limitations are at the end.

## 1. Scope and signs

**CITED as hypotheses.** Fix any one of the prescribed refinements, fundamental SU(2), from the [November declarations](./_releases/OpenAI-YM-20261104/lean/YangMills/). Below, declaration names refer to that directory. I use Wilson.Construction.Realizes and its witnesses in Existence.lean, with the same period table and the same hierarchy throughout. Use the periodic mixture (none) in CorrelationHierarchy.lean. I take no theorem of existence or gap as proved by inspecting a declaration. The relevant inputs are the following.

* Geometry.lean uses timeAxis = Fin.last 3. Relabel physical \(0,1,2,3\) as release \(3,0,1,2\). WilsonLattice.lean gives the four ordered factors and the normalized trace, i.e. scalar quaternion part for this group. CutoffTrajectory.lean gives periodFour. WilsonRegularity in CorrelationHierarchy.lean and WilsonData in LatticeFields.lean give continuous invariant fixed-stencil insertions, bare running, translations and the conjugate mirror on the late tail.
* Take fixed grade-four lifts of all \(p_i=J_{0i}\) and \(J_{12}\) by AdjointOn.covers. By VacuumReconstruction.lean, wickAxis, minkowskiStress, PhaseSource.stressAdjoint and commonAdjoint, \(i p_i\) and \(-J_{12}\) are Hermitian as labels. The adjoint is antilinear (Wightman.lean, WightmanTheory.adjointLabel). Hence the reflected conjugate tokens read \(-p_i,+J_{12}\) by AdjointOn.respects and TableLaws.multilinear. This makes no reality assertion about a finite token.
* Use FixedPointReturns.fixedPeriod in FiniteVolume.lean, then ContinuumLimit.pointwise on the chosen volumes, then the large-scale limit. Reconstructed gives smoothness on separated sets and permutations. StressTensor.lean gives StressWardLaws for the very same fields. The marked comparison in ShortDistance.lean, MaxwellLimit.mixed, concerns radii tending to zero only.

**PROVED given these inputs.** Here is a normalization check of [2740, (1)](drafts/push/2740.md#L37). In units of \(R\) let \(T_{ab;ij}(t,u v)=R^{12}\operatorname{Re}\langle J_{ab}(R(t e_0+u v))p_i(0)p_j(2Re_0)\rangle\) for a spatial unit vector \(v\). For the time row or outward spatial radial row put
\(D=T_{\cdot\,2;12}-T_{\cdot\,2;21}\) at \(v=e_1\), denoting the two answers \(D_0,D_1\). First take a small round three-sphere about zero of scaled radius less than \(c=1/16\). With \(Le_1=e_2, Le_2=-e_1\), rotationFlux applied to a smoothed ball gives outward flux of \(T_{ab;12}(Ly)_b\) equal to \(-Z\), where \(Z=-R^8\operatorname{Re}\langle p_2(0)p_2(2Re_0)\rangle\). Indeed minus the gradient of the window tends to the outward surface measure, the generator on \(p_1\) gives \(p_2\), and the physical surface times lever arm supplies \(R^4\). Smoothness in a collar justifies this limit. Exchange 1 and 2 to obtain the opposite flux. Conservation and symmetry give zero divergence between surfaces, including the derivative on the lever arm since L is skew.

On the antisymmetric difference of the two endpoint readings the spatial column has form \(D(v_i\delta_{bj}-v_j\delta_{bi})\). To see this fix \(v=e_1\), use reflections in each transverse axis to force them to occur in pairs and interchange them to identify coefficients. Then rotate. Its contraction for \(i,j=1,2\) with \(Lv\) is \(D(v_1^2+v_2^2)\). Dividing by two and integrating gives \(kD,\ k=4\pi/3\). Thus \(\partial_t(u^3D_0)+\partial_u(u^3D_1)=0\) off the axis. Enclosing the small sphere by the two half cylinders with \((t,u)\) ranges \([-1,0]\times[0,1]\), \([0,c]\times[0,c]\), and reversing the flux gives
\[
 A=-k\int_c^1u^3D_0(0,u)du,\qquad
 B=k\left(\int_0^1u^3D_0(-1,u)du-\int_0^c u^3D_0(c,u)du
 -\int_{-1}^0D_1(t,1)dt-c^3\int_0^c D_1(t,c)dt\right),
 \qquad A+B=Z .
\]
Only the first reading and the pair are used below.

**PROVED given the same inputs.** Write \(a,P\) for mesh and physical period, \(P>10L\) with \(1\le R\le L\). Round \(R\) to the nearest time slice and pin the spatial links \(X\) there and exactly half a period behind it. In the arm containing zero use the actual lifts with nearest-node rounding also on the rays, integrating the resulting step functions,
\[
 F=R^4p_2(0),\quad
 G=kR^8p_1(0)\int_c^1u^3[p_2(Ru e_1)-p_1(Ru e_2)]du,\qquad H=G-\alpha F,\quad\alpha=4/15.
\]
Take conditional means given \(X\), centering at the finite unconditional means, denoted \(f,g,b=g-\alpha f\). The arms are independent mirror images given \(X\), since no plaquette straddles them. Thus their forecast products unfold as ordinary products with one arm conjugated and reflected. This puts the far label \(-p_2\) at the reflection of zero. Swapping 1 and 2 in the second **continuum** triple gives precisely the subtracted \(T_{02;21}\). The one-point mean of F goes to zero by reflection, the mean of G is bounded in the ordered limits by two separated marks. For \(\|g\|^2\) even the four marks stay separated, with at least \(cR\) within either arm before rounding and \(2R\) between arms in time. The two compact convergence statements above apply uniformly in the nodes at fixed L, first in the mesh at each sufficiently large P, then in P. Consequently
\[
  \|f\|^2\to Z,\qquad (f,b)\to A-\alpha Z,\qquad
  \|f\|^2+\|b\|^2=O_L(1)
  \tag{18}
\]
in those limits. Here all norms are probability \(L^2\), pairings take the real part after conjugating the first argument. There is no coincident product of point fields in the bound.

**PROVED, finite.** Set \(M=6(P/a)^3\), \(Y_s\) independent link heat observations of X, generator \(\sum_e\Delta_e/3\) on unit three-spheres. Write \(\rho_s\) for the report density relative to product Haar and \(u_s=\mathbf E[U\mid Y_s]-\mathbf E U\) with \(u=f,b\) for \(U=F,H\). Write \(D_e\) for the three left derivatives on link e. Then
\[
 C_e^U=D_e u_s=\operatorname{Cov}(U,\sigma_e\mid Y_s),
 \qquad \sigma_e=D_e\log(\text{Wilson density}),\qquad
 (f,b)=\frac23\int_0^\infty\sum_e(C_e^F,C_e^H)\,ds. \tag{19}
\]
Covariances here are bilinear, with a real score. Moving the true link by the same left translation as the report differentiates only the density since the marks miss X. Alternatively \(\rho_s u_s,\rho_s\) both solve the heat equation. In differentiating \(\int \rho_s\bar f_s b_s\), integration by parts cancels the density gradients, leaving \(-2/3\) times the gradient product. At infinite time the centered forecasts vanish. Compactness and smooth strictly positive wall densities at fixed cutoff justify these derivatives, including at zero by integrating the smooth Wilson weight first. The same identity for squares prices all signs by Cauchy–Schwarz when necessary.


## 2. The adjacent pair, with both posterior changes

**PROVED at finite cutoff.** Fix one report \(Y\) at time \(s>0\). Choose positive spatial links \(v=U_i(x), w=U_j(x)\) with \(i<j\) on one wall, and let the exterior \(E\) include all the other true links. Their common face is
\[
 \phi=\operatorname{Re}(v\,U_j(x+e_i)\,U_i(x+e_j)^{-1}w^{-1})
      =v\cdot O w,\qquad O w=w\,U_i(x+e_j)U_j(x+e_i)^{-1}.
\]
For other orientations use the resulting orthogonal map O, with conjugation if needed. There are five other staples for each link, three spatial and two temporal. Write their **sums of unit four-vectors** as \(a_E,d_E\), after orienting to dot with \(v,w\). There is just one common face on the late tail. Write \(y,z\) for these links' reports. For \(0\le t\le1\) the two-link weight times normalized Haar is
\[
 h_s(y,v)h_s(z,w)
 \exp\{\beta(a_E\cdot v+d_E\cdot w+t\,v\cdot O w)\}\,dv\,dw.
\]
Here 1 reads Wilson, 0 is the deletion comparison only. All factors constant in the configuration can be omitted. For \(a=a_E+t O w\) put
\[
 L(a,y)=\int h_s(y,v)e^{\beta a\cdot v}\,dv,\qquad
 d\nu_t(w)=h_s(z,w)e^{\beta d_E\cdot w}L(a,y)\,dw,\qquad
 N_t=\int d\nu_t .
\]
Let \(W_s(a,y)\) be the derivative of \(\log L\) in \(\hat a\cdot y\) at fixed \(\lambda=\beta |a|\). Write \(P_y\) for orthogonal tangent projection. The differentiated force averaged over this pair is
\[
 T_t(E)=D_y\log N_t=
 \frac1{N_t}\int W_s(a,y)P_y\hat a\,d\nu_t(w),                 \tag{20}
\]
setting the vector to zero at \(a=0\). Tangent vectors are identified with triples by the frame \(\mathbf i_j y\). In fact differentiating by moving v and y together gives the conditional expectation of the true score. Rotational invariance at fixed a gives the displayed projection, independently recovering [2740 (17)](drafts/push/2740.md#L383). In particular \(T_0=W_s(a_E,y)P_y\widehat{a_E}\). No scalar bound at antipodal pins is used.

Let \(d\pi_t(E)=N_t(E)d\eta(E)/\int N_t\,d\eta\), where \(\eta\) contains every untouched Wilson factor and every remaining heat observation. For a mark U put \(U^\circ_t=U-\pi_t U\), \(C_t^U=\pi_t(U^\circ_t T_t)\) at this report and link. For two independent exteriors with this **same** report the requested integrand is exactly
\[
 \operatorname{Re}\iint\overline{F^\circ_1(E)}H^\circ_1(E')
 \iint \frac{d\nu_1(w)d\nu'_1(w')}{N_1 N'_1}
 W_s(a,y)W_s(a',y)
 \{\hat a\cdot\hat a'-(\hat a\cdot y)(\hat a'\cdot y)\}
 \,d\pi_1(E)d\pi_1(E').                                      \tag{21}
\]
Here prime uses its own exterior. It includes all six staples and the residual distribution of w. Neither factorization of the two staples within a copy nor independent tangent directions between copies follows from conditional replication.

Take \(p=C_1^F\) in the real six-dimensional space of complex tangent vectors. If \(p\ne0\), the parallel part of \(C_1^G\) is \(\gamma p\) with \(\gamma=(p,C_1^G)_{\mathbb R}/|p|^2\), the rest perpendicular. Thus (21) is \((\gamma-\alpha)|p|^2\), zero at \(p=0\). To compare with deletion, put \(r=N_1/N_0\), \(m=\pi_0 r\), and use
\[
 C_1^U-C_0^U
 =\pi_1[U^\circ_1(T_1-T_0)]
 +\pi_0[(r/m-1)U^\circ_0(T_0-\pi_0T_0)]
 -(\pi_1 U-\pi_0 U)(\pi_1 T_0-\pi_0 T_0).                       \tag{22}
\]
This follows by centering first under \(\pi_0\), then under \(\pi_1\). For either U project this difference onto p by the same real scalar product, leaving its orthogonal part out of that pairing only. In comparing **both** deleted responses one needs the term \((C_1^F-C_0^F,C_0^H)_{\mathbb R}\) as well as \((p,C_1^H-C_0^H)_{\mathbb R}\). A change of the report law itself would further multiply by its likelihood ratio. Below I use Wilson's report law throughout, including when evaluating a comparison forecast there.

## 3. What survives at fixed exteriors

**PROVED.** For every finite \(\beta>0\) and every \(0<s<\infty\) the shared face can *reverse* a parallel difference. It can also preserve its sign and increase its magnitude. Here is a calculation using attainable exteriors. Choose O taking z to y and use \(Ow\) as second coordinate. With \(n\perp y\) unit take
\[
      a_E=\epsilon n,\qquad O d_E=\delta n,\qquad \delta=\pm1.
\]
One can prescribe both sums independently in the radius-five ball. Once the two connectors are fixed, each of the other faces has a distinct free opposite edge, parallel to its chosen link, not used by any other of those faces. Prescribe its unit staple by varying that edge. A sum of two unit vectors fills the radius-two ball, and adding successive spheres fills the radii three to five. This works also for arbitrary y,z, since the two connectors can realize any right translation needed here. The mark stencils are far from these choices. Every neighborhood has positive posterior measure by strict positivity of heat and Wilson densities.

Use \(h_s(y,v)=h(y\cdot v)\). The zonal function is nondecreasing, nonconstant. For a direct proof approximate the initial point mass by normalized \(e^{\lambda y\cdot v}\), \(\lambda\to\infty\). The evolved z-derivative satisfies \(3g_s=(1-z^2)g''-5zg'-3g\), by differentiating the sphere equation. The minimum principle for \(e^s g\) preserves nonnegativity, also at either endpoint by the inward drift. The approximants converge under positive heat by continuity, and the first coordinate has nonzero heat multiplier \(e^{-s}\). Thus \(h'\ge0\), positive on an open subinterval.

At \(\epsilon=0\) differentiate the outer y at fixed z and exterior, using the n direction. Up to a positive denominator the derivative for \(t=1\) is the integral of
\[
 h'(y\cdot v)(n\cdot v)\ h(y\cdot w)
       \exp\{\beta(v\cdot w+\delta n\cdot w)\}
\]
in the transformed coordinates. Reflect independently the two n-coordinates \(x=n\cdot v,\ b'=n\cdot w\). Summing the four signs at positive \(x,b'\) leaves the positive even factors times
\(4x\sinh(\beta x b')\sinh(\beta\delta b')\).
It has strict integrated sign \(\delta\). All other tangent components vanish by symmetry fixing \(y,n\). For \(t=0\), the same calculation on v alone gives strict positive sign at \(\epsilon>0\), tending to zero as \(\epsilon\downarrow0\). Hence for small positive \(\epsilon\) the two shared answers have opposite signs although the two deleted answers are identical. Negating both sums negates each response by reflection. Taking differences across such opposite exteriors doubles these vectors. Strict inequalities persist on neighborhoods, and \(\epsilon\) can be chosen uniformly on any compact positive heat interval at fixed cutoff by continuity. This includes, for example, the entire interval \([1,2]\) inside (10) for all sufficiently fine meshes.

**PROVED, projection test.** If the actual \(p\ne0\), some attainable difference \(F(E)-F(E')\) and real direction n have nonzero pairing \((p,(F(E)-F(E'))n)_{\mathbb R}\). Otherwise the two-draw difference formula for \(C_1^F\) would give \(|p|^2=0\). The same statement holds for H whenever \((p,C_1^H)_{\mathbb R}\ne0\). The mark differences can be kept while installing either opposite pair of staple choices just described. Consequently even after fixing the actual F direction one cannot order each such projected difference by deleting this face. This is a support test, with no lower bound on the probability of the neighborhoods. It does **not** decide the averaged sign.


## 4. Removing a dependence on the microscopic lift

**PROVED.** The following bound uses both walls, with no pin comparison. It will also keep the heat interval used for polynomial estimates away from arbitrarily small numbers. Set
\[
 l=\log(3+M),\quad s_0=[M(1+\beta)^2 l]^{-1},\qquad
 s_+=(\log M)/8+\log l .
\]
For \(U=F,H\), define \(B_U^4\) as the normalized trace of \((J_U^*J_U)^2\), where \(J_U\) is the time transfer kernel through a quarter period carrying \(U-\mathbf E U\) in its interior. Normalize the trace by the unmarked partition function. Choose each quarter block in its own half starting about \(R/2\) from the nearer wall, so the inserted stencil is about \(R/2\) inside the block. Then
\[
 \frac23\int_0^{s_0}\sum_e\|C_e^U\|_2^2 ds
 \le \frac{C}{l}\big(B_U^2+\|u\|_2^2\big).                      \tag{23}
\]
\(B_U\) stays bounded at fixed L in the ordered limits. In particular \(s_0\ge s_-\) of [2740 (10)](drafts/push/2740.md#L220), even with no size bound on the representatives.

**Proof.** Write \(n=P/a\), divisible by four. Use product Haar on the spatial links at a time as the transfer space. A step T includes half the spatial face weight at each end and integrates the temporal links of that step with every electric face. This gives a real symmetric kernel by reflection and inversion of temporal links, bounded on a compact space, with partition function \({\cal Z}=\operatorname{Tr}T^n\). Let A and N in this paragraph only be the half-period kernels without and with the centered insertion. The density of X is \(A^2/{\cal Z}\), with \(A>0\), and \(u=N/A\) with a consistent order of the ends. At either end the logarithmic derivative of the half weight is bounded by \(3\beta\) in each left direction, from four half spatial faces and one temporal face. Thus \(|D\log A|\le3\beta\) per component.

For a component at one link,
\[
 {\cal Z}^{-1}\int |DN|^2\le 9\beta^2 B_U^2 .
\]
Indeed unfold the two differentiated arms. Besides the two separated centered marks one has the product of the two half scores at that wall, supported in the two time steps about that wall. Its two-step kernel Q obeys \(|Q(x,y)|\le9\beta^2 T^2(x,y)\) pointwise. Since \(p=n/2\) is even, expansion of the trace of \((Q^*Q)^{p/2}\) gives \(\|Q\|_{S_p}\le 9\beta^2 {\cal Z}^{1/p}\). The two marked quarter blocks each have Schatten 4-norm \({\cal Z}^{1/4}B_U\), by reversal and translation. The remaining individual unmarked steps have Schatten n-norm \({\cal Z}^{1/n}\) by symmetry. The reciprocal exponents sum to \(1/2+2/n+(n/2-2)/n=1\). Trace Hölder gives the bound. All kernels used have finite Hilbert–Schmidt norm. For recall, the trace inequality follows in finite dimension by bounding each product of the first j singular values of a product by the products for its factors (operator norms on exterior powers). Thus the ordered log singular values have bounded partial sums, which bounds sums of positive parts above any common threshold by taking the best partial sum. Integrate these threshold bounds against \(e^t dt\) to bound the sum of singular values, then use scalar Hölder. Zeros follow by continuity. Finite-rank approximation in Hilbert–Schmidt norm suffices for these traces by two-factor Cauchy–Schwarz and operator norm bounds.

The trace defining \(B_U^4\) unfolds as four alternating reflected blocks at the **original** period. No shifted volume or new coupling occurs. Each block has its marks a fixed positive physical distance from its ends and separated from one another when there are two. Thus all terms, also those from centering, are bounded by the separated convergence used in (18), uniformly for \(1\le R\le L\). This is where a quarter, even with off-center marks, matters. It avoids a pointwise bound on a shorter-arm conditional prediction.

The quotient rule now gives \(\|Du\|_2^2\le C\beta^2(B_U^2+\|u\|_2^2)\) in the X law. Move the true link with its report in the integral for the forecast of u. Its derivative is
\(\mathbf E[Du\mid Y_s]+\operatorname{Cov}(u,D\log\rho_0\mid Y_s)\).
The second term has norm at most \(6\beta\|u\|_2\) since \(\rho_0=A^2/{\cal Z}\). Summing all \(3M\) components proves (23). In particular the error bound also controls the absolute products by Cauchy–Schwarz. Compare [2710 §4.2–4.3](drafts/push/2710.md#L269), which obtains a square-root wall volume cost with a bounded substitute or a separate pin input. No such input is used here.

**PROVED, other end.** For completeness the error from \(s_+\) onward is at most \(C l^{-8}\|u\|_2^2\) for the square, by the following heat-kernel check. Gauge randomize the input at all wall vertices before reporting, preserving the experiment for the invariant forecasts. The squared Haar norm of this channel row is
\(\int dg\prod_{e=ij} h_{2s}(x_e,g_i x_e g_j^{-1})\)
by heat composition. On a unit three-sphere the harmonic degree j has Laplacian eigenvalue \(-j(j+2)\) and dimension \((j+1)^2\), by the polar Laplacian and subtraction of degree \(j-2\) polynomials from degree j. Indeed homogeneous polynomials split into harmonics and radial-square multiples by induction using \(\Delta_{\mathbb R^4}(|x|^{2k}H_d)=4k(k+d+1)|x|^{2k-2}H_d\) for harmonic homogeneous \(H_d\). Polynomial restrictions are dense. Projection kernels have constant diagonal equal to the dimension and are bounded by it by Cauchy–Schwarz. Thus the excess of a factor over one has sup norm at most \(Ce^{-2s}\) for \(s\ge1\). Expand by supports. Degree-one vertices integrate to zero, so each remaining connected component has at least four edges. Doubling its edges and walking gives at most \(C M 6^{2j}\) choices for j edges. The exponential series over unordered components bounds the row's squared distance from 1 by \(\delta=\exp(C'M e^{-8s})-1\) for large s. At \(s_+\) this is \(O(l^{-8})\).

On report density at least \(1/2\), Cauchy–Schwarz applied to the forecast numerator with 1 subtracted from the channel row bounds the squared forecast norm there by \(2\delta\|u\|_2^2\). The complementary Haar volume is at most \(4\delta\), hence each row gives it mass at most \(6\delta\) by Cauchy–Schwarz. Conditional Jensen bounds that contribution by \(6\delta\|u\|_2^2\). Apply (19) from \(s_+\) on. This recovers the needed tail of (10) without changing its leading constant.


## 5. A comparison that goes through the sum over links

**PROVED, finite inequalities below, followed by ordered limits.** Take large M on the specified trajectory, so \(1+\beta\le C_* l\) by bare running and \(M=6(P/a)^3\). Define
\[
 s_d=\frac{1}{l^3(\log l)^2},\qquad s_w=\frac{1}{l\log l}.
\]
In particular \(s_0\ll s_d\ll s_w\ll 1\). For each link e choose one incident spatial face, or any subset of its four incident spatial faces. Write \(C_e^{U,d}\) for the gradient at e of the forecast with those faces deleted, evaluated at the **original** report. This recomputes the posterior, including all effects in (22), separately for each e. It does not change the experiments at other links. Write \(C_e^{U,\mathrm{time}}\) for the covariance with only the two temporal staples of the score, but with every face in the posterior. In the norm
\[
 \|V\|_I^2=\frac23\int_I \mathbf E_{\rm Wilson}\sum_e |V_e(Y_s)|^2\,ds
\]
one has
\[
 \boxed{\begin{aligned}
 \|C^U-C^{U,d}\|_{[s_0,s_d]}&\le C(\log l)^{-1}\|u\|_2,\\
 \|C^U-C^{U,\mathrm{time}}\|_{[s_0,s_w]}&\le C(\log l)^{-1}\|u\|_2 .
 \end{aligned}}                                                    \tag{24}
\]
The same inequalities hold on subintervals. In particular both are estimates **inside** (10). No probability estimate on the examples in §3 is used.

For each comparison on its interval the change of the entire real signed product in (19) is bounded by \(C(\log l)^{-1}\|f\|_2\|b\|_2\), expanding the difference of the products and using (19) on squares. In the first range the net signed gain from including the shared face in the two responses thus tends to **zero**, whatever the share of the norm carried there. This statement includes posterior reweighting at each measured link. It says nothing yet about deleting all the wall faces together in a new report law. In the longer range the explicit spatial force may be dropped at vanishing cost, but its effect on the posterior is retained.

### 5.1 Local heat calculus with a cost that can be summed

**PROVED.** Here is the argument for (24). We give details because a small error for each link with the same bound multiplied by M would lose the result.

Fix a link and let S be the links of its chosen faces, or of all four spatial faces at e. The number of links in S and the number of such sets covering any link are bounded by absolute constants. Condition on the reports **outside** S only. Let \(a_0(x)\) be the density of \(X_S\) under this conditioning. For \(u=f,b\) let
\[
 b_0(x)=a_0(x)\mathbf E[u(X)\mid X_S=x,Y_{S^c}],\qquad
 J^2=\mathbf E[|u(X)|^2\mid Y_{S^c}].
\]
The use of the unblurred forecast u here is exact even after a wall reweighting, since the conditional arm law given all of X does not change. In this subsection use \(P_s=\exp(s\mathcal D)\), \(\mathcal D=\sum_{i\in S}\Delta_i/3\), and \(a=P_s a_0,\ b=P_s b_0,\ q=b/a\) locally. Thus q is \(u_s\), including its original centering. Norms with subscript a integrate the remaining reports against a. For a left derivative D on these links,
\[
 |D\log a_0|,\ |D\log a|\le 6\beta,\quad
 e^{-C\beta}\le a_0,a\le e^{C\beta},\quad
 \|b_0\|_{L^2(dx)}\le e^{C\beta}J.                              \tag{25}
\]
Indeed each such derivative of the initial marginal averages the six-face score. It commutes with heat. The diameter of this fixed product is bounded, the density integrates to one, and the last inequality is conditional Jensen. In particular there is no sup norm of a token in (25).

For a deletion let \(r(x)=\exp[\beta\sum_{p\ {\rm chosen}}(1-\phi_p(x))]\). The ratio in question is
\(q^d=P_s(rb_0)/P_s(ra_0)\), up to a constant immaterial to its derivative. For the other comparison take h equal to one component of \(D_e\phi_p\), a scalar of absolute value at most one. Its posterior covariance with U is
\[
        [P_s(h b_0)-qP_s(h a_0)]/a .                            \tag{26}
\]
There are at most four terms, each with factor \(\beta\), in the explicit spatial force.

For \(s_0\le s\le s_w\) put
\[
        N=\left\lceil C_1\sqrt{l/s}+C_2 l\right\rceil,\qquad
        B=N+\lceil l\log l\rceil .
\]
Constants in this proof can depend on \(C_*\) and the bounded size of S. Choose \(C_2,C_1\) sufficiently large in that order as specified below. We will prove
\[
\begin{aligned}
 \|(26)\|_{2,a}&\le C s e^{C s B}\|\nabla_S q\|_{2,a}+M^{-4}J,\\
 \|D(q^d-q)\|_{2,a}&\le C s l B\|\nabla_S q\|_{2,a}+M^{-4}J
                &&(s\le s_d).                                  \tag{27}
\end{aligned}
\]
Here \(D\) can be any one of the derivatives in S. For the second estimate \(s l B\le C/\log l\), and for the first \(s B\le C,\ \beta s\le C/\log l\). Squaring, integrating the other reports, and summing uses only bounded overlap for the gradient term and \(\mathbf E J^2=\|u\|_2^2\) for the error term. Integrating in heat and applying (19) proves (24).

### 5.2 Finite polynomial reduction

**PROVED.** Work first with polynomial inputs. Here are precise error conventions justifying that step. Replace r by its exponential Taylor polynomial through degree \(D_0=\lceil C_3 l\rceil\) in the nonnegative exponent. The result \(r_*\ge1\) is a polynomial of degree at most \(D_0\) in each sphere variable. The absolute uniform error is at most \(e^{C l}(C l)^{D_0+1}/(D_0+1)!\), less than \(M^{-A}\) for any preassigned A by taking \(C_3\) large. Take \(C_2>2C_3+4\). Replace \(a_0,b_0\) by their harmonic projections to degrees at most N in each variable. Every omitted component has some degree \(>N\). After multiplication by \(1,h\) or \(r_*\) it still has some degree \(>N-D_0-1\), by orthogonality against polynomials of lower degree in that variable. Thus after heat, in sup norm with up to one derivative, those errors cost at most
\[
 C (1+s^{-1})^{C} e^{-c sN^2+C l}
 \quad\text{times 1 or J respectively}.                        \tag{28}
\]
Indeed use half the heat for the spectral gap on those terms and half to bound evaluation or derivative of evaluation by Cauchy–Schwarz. The squared norm of degree-j evaluation is \((j+1)^2\), and for its gradient \(j(j+2)(j+1)^2\), by rotation invariance and integration of the eigenvalue identity. Multiply the resulting polynomially weighted Gaussian sums in the fixed number of factors. Use (25) before heat. Taylor error before projection costs at most \(C(1+s^{-1})^C e^{C l}M^{-A}\) by the same smoothing bound.

Here and below the reduction errors can be taken smaller than \(M^{-4}\) even in the final ratios. More explicitly, \(s^{-1}\le M^2\) for large M. The true denominators are at least \(e^{-C l}\) by (25) and \(r\ge1\). Denominators and numerators after heat with one derivative are bounded by \(M^{C'}\) times 1 and J respectively, by the same smoothing estimate. The exponents depend only on \(C_*\) and the size of S. Taking A and then \(C_1\) large makes the errors in all six heated quantities and their first derivatives less than any prescribed inverse power times 1 or J. The quotient rule uses at most two inverse factors per differentiated ratio, with the approximate denominators at least half their originals. Increase the prescribed power to absorb these fixed polynomial costs and finitely many additions. This also permits conversion between true and approximate weighted norms, with factor at most two. No division by J is required, and when \(J=0\) the numerator vanishes.

For the rest of the proof of (27) write \(a,b,q\) for their polynomial-input versions after heat and \(r_*\) for the polynomial deletion factor. Only a and b are polynomials here, not necessarily their ratio. The new a is positive and \(|D\log a|\le C l\) by (25) and (28). A word of k left derivatives of \(r_*\) is bounded pointwise by \((C l)^k r_*\) for \(k\ge1\). To check this for \(k\le D_0\), each nonempty derivative word of the exponent is bounded by \(C\beta\) since the plaquettes are multilinear products of isometries and unit quaternions. Each scalar derivative of the truncated exponential is bounded by the same polynomial at a nonnegative argument. In the chain rule, partitions into j blocks number at most \(\binom{k}{j}k^{k-j}\), choosing one distinguished element per block and assigning the others. Their total contribution is bounded by \((C\beta+k)^k r_*\). For \(k>D_0\), the sup bound for derivatives of a trigonometric polynomial of degree \(D_0\) on each left circle gives \((C D_0)^k e^{C l}\le(C' l)^k r_*\). The elementary derivative bound is included next. All derivative words of h are bounded by one.


### 5.3 Keeping the forecast gradient instead of a point norm

**PROVED.** For any polynomial P of degree at most \(2N\) per link and any left derivative D,
\[
 \|w DP\|_p\le C B\|wP\|_p,\qquad
 (w,p)=(a^{-1},\infty),\ (a^{-3/2},2).                          \tag{29}
\]
Here norms use Haar. Restrict to the left circle of D. For \(-\pi\le t\le\pi\), the weight ratio between any two points separated by t is at most \(\exp(C l|t|)\). Use the even polynomial
\[
 V(t)=\prod_{j=1}^{\lceil\log_2(4\pi l)\rceil}
 \left(\frac{\sin(2^j t/2)}{2^j\sin(t/2)}\right)^{2\lceil A l/2^j\rceil}.
\]
Its value at zero is 1, derivative zero, degree \(O_A(l\log l)\). For \(|t|\ge1/l\) choose a dyadic \(2^j\) between \(2\pi/|t|\) and \(4\pi/|t|\). This factor before powering is bounded in absolute value by \(1/2\) since \(|\sin(t/2)|\ge |t|/\pi\), and all others by one. Taking the constant A sufficiently large gives \(|V(t)|e^{C l |t|}\le C'\), also for smaller t.

Differentiate at zero the product of V with the circle restriction of P by convolution with \(2F_{2m}-F_m\), for integer \(m>2N+\deg V\) of order B. Here \(F_m=m^{-1}(\sin(mt/2)/\sin(t/2))^2\). The convolution is exact by the triangular Fourier coefficients \( (1-|k|/m)_+\). Its derivative kernel has normalized \(L^1\) norm \(O(m)\), since \(|F_m'|\le C m^2\) on \(|t|\le1/m\) by the Fourier sum and \(\le C(t^{-2}+m^{-1}|t|^{-3})\) outside by differentiation. Translate the weighted input in Haar norm and use the bound on V. This proves (29) by the integral triangle inequality. With \(V=1\) and constant weight the same proof gives the unweighted \(C\) times degree bound used above.

For an ordered word I of k left derivatives set
\[
 W_I=aD_I b-bD_I a,\qquad L_I=D_I b-qD_I a=W_I/a .
\]
Left derivatives preserve degree because the rotations are linear. Iterating the first bound in (29) gives \(\|D_I a/a\|_\infty\le(C B)^k\). For \(k\ge1\) one has
\[
 \|L_I/a\|_{2,a}\le (C B)^{k-1}\|\nabla_S q\|_{2,a}.          \tag{30}
\]
Indeed \(W_D=a^2Dq\). In adding one derivative on the left use
\[
 W_{DI}=D W_I-(Da/a) W_I+a(Dq)D_I a .
\]
Apply the second part of (29) to the first term, use the density bound for the others, and iterate the resulting geometric sum with a larger constant. This controls all orders by the first derivative energy **on S**, even if the ratio itself has no finite bandwidth.

### 5.4 Commuting the local weight through heat

**PROVED.** Let \(m=h\) or \(r_*\), and put \(d=1,\ m_0=1\) in the first case and \(d=l,\ m_0=r_*\) in the second. Write \(M_m\) for multiplication by m. On the finite polynomial inputs,
\[
 P_s M_m P_{-s}
   =\sum_{j\ge0}\frac{s^j}{j!}\operatorname{ad}_{\mathcal D}^{j}(M_m),
 \qquad \operatorname{ad}_{\mathcal D}(T)=\mathcal D T-T\mathcal D . \tag{31}
\]
This is a finite-dimensional matrix exponential on maps from input to output degree spaces, by differentiation. There is no negative heat applied to general data. The j-th commutator is a sum of at most \(C^j\) terms with bounded coefficients of the form
\((D_J m)D_I,\ |I|=k\le j,\ |J|=2j-k\).
Indeed the Laplacian commutes with each left derivative by rotational invariance. The product rule either puts two derivatives on the multiplier or one there and one on the input. This proof needs no commutation between the left derivatives themselves.

Call the map in (31) T, and set \(E=T b-qT a\). The order-zero term vanishes, as does every \(k=0\) term. By (30) a remaining term divided by \(a m_0\) costs in \(L^2(a)\) at most
\[
 C^{2j} d^{2j-k} B^{k-1}\|\nabla_S q\|_{2,a}
 \le C^{2j} d^j B^{j-1}\|\nabla_S q\|_{2,a}.
\]
A further derivative on E before dividing costs at most an additional \(C B\), since \(D L_I=L_{DI}-(Dq)D_I a\). Summing gives
\[
 \|E/(a m_0)\|_{2,a}+ B^{-1}\|(DE)/(a m_0)\|_{2,a}
 \le C s d\,e^{C s dB}\|\nabla_S q\|_{2,a}.
\]
This gives (26) for h. For \(m=r_*\), use \(\|D_I a/a\|_\infty\le(C B)^k\) in the same series, now including \(k=0\), to get
\[
 \left\|\frac{T a}{a r_*}-1\right\|_\infty\le e^{C s l B}-1,\qquad
 \left\|\frac{D(T a)}{a r_*}\right\|_\infty\le C B e^{C s l B}.
\]
For \(s\le s_d\) the first right side is below \(1/2\) on the late tail. Differentiate \(E/(T a)\) to obtain the second line of (27). Restoring the true inputs by §5.2 proves (27), hence (24).


## 6. A signed calculation on a logarithmically long interval

**PROVED.** There is a different reduction at the upper end of the retained interval. It gives the **whole signed answer there** up to a vanishing absolute error. Only one scalar per spatial plaquette is needed. Unlike a test that treats the hidden plaquettes as independent, it keeps their full Wilson law.

For each geometric elementary spatial square p in either wall use one orientation and put \(X_p=\phi_p(X)\), the scalar quaternion part of its holonomy. The comparison report is
\[
       Z_p(t)=\sqrt t\, X_p+\xi_p
\]
with independent real standard normal noise independent of the Wilson sample. Write \(K(t)=(\mathbf E[f\mid Z(t)],\mathbf E[b\mid Z(t)])\). This Z with subscript p denotes reports only. In particular \(K(0)=0\). There are absolute constants \(s_*,C\) such that for **any** \(s_*\le v<w\le\infty\), on sufficiently large spatial tori,
\[
 \boxed{\left|
   \frac23\int_v^w\sum_e(C_e^F,C_e^H)\,ds
       -K(4e^{-8v})+K(4e^{-8w})
 \right|\le C M e^{-12v}\|f\|_2\|b\|_2.}                       \tag{32}
\]
This compares the signed covariance, not just a bound on force size. In particular take
\[
 s_g=(\log M)/12+\log l,\qquad t_g=4M^{-2/3}l^{-8}.
\]
The portion \([s_g,s_+]\) has length \((\log M)/24\). Its value is \(K(t_g)\) with error bounded by \(C(l^{-12}+l^{-8})\|f\|_2\|b\|_2\) by (32) to infinity and §4. One must keep \(K(t_g)\), despite \(t_g\to0\).

### 6.1 Local calculation of the score seen by the report

**PROVED.** Put \(z=e^{-s}\). It is legitimate to give every true wall vertex a fresh independent Haar gauge before applying link heat. The entire joint law of reports with the forecasts or with the additional Gaussian readings is unchanged. This uses invariance of both the law and the marks under all wall gauges extended to the four-dimensional box. At fixed x before this randomization denote the randomized conditional density of the heat report y by \(k_s(x,y)\). Write \({\cal C}_j(e)\) for simple unoriented cycles of length j containing e, taking each once. For the score of one observed link,
\[
 D_e\log k_s(x,y)=4\sum_{j=4,6} z^j
       \sum_{p\in{\cal C}_j(e)}\phi_p(x)D_e\phi_p(y)+O(z^8).       \tag{33}
\]
This is uniform in the two fields, volume and prior. In particular the bound is local in the following sense. One does not expand the full density about 1 in a volume where its distance from 1 could be large.

To prove it, condition on all vertex gauges outside the ball of graph radius 9 about the ends of e. Integrate the remaining gauges in the product over links incident to that ball. All other factors are positive and independent of \(y_e\). The number of incident links is bounded by an absolute constant. Each factor equals 1 plus a convergent series of mean-zero kernels of harmonic degrees \(r\ge1\), powers \(z^{r(r+2)/3}\). By the estimates of §4, including the differentiated projection bound, the series and one report derivative have uniformly summable absolute bounds at, say, \(s\ge1\). We may discard all products of power at least 8 at \(O(z^8)\) including one derivative. This follows by factoring \(e^{-8(s-1)}\) from those bounds.

Every connected component of nonconstant factors touching e with power less than 8 has at most seven edges, entirely internal. Integration kills a degree-one vertex. The edges of odd harmonic degree form an even graph by invariance under a central sign at any internal vertex. A component with no odd edge costs at least \(4(8/3)>8\), since it contains a cycle. A nonempty odd subgraph contains a cycle of length four or six on this local cubic graph, which does not wrap. With at most seven edges it consists of just that cycle, since even graphs decompose into edge-disjoint cycles of length at least four. For a six-cycle there is no room in the power budget for an extra even edge. For a four-cycle a single such edge would have to be a chord to avoid a leaf, and there is no chord. Two cost too much. A higher odd degree costs at least 5 on its edge, already bringing a square to power 8. Thus only cycles with every degree equal to one in the harmonic expansion occur here.

The degree-one kernel is \(4 x\cdot y\) before the power z. For a cycle orient all its links along the walk, inverting both inputs on reversed links. The scalar part is invariant under inversion, and the link inner product is unchanged. The integral of the product of these kernels is \(4\phi_p(x)\phi_p(y)\). One direct verification uses the defining two-dimensional complex matrices. Each kernel is \(2\operatorname{tr}(g_i x_e g_j^{-1} y_e^{-1})\). At each vertex \(\int g A g^{-1}dg=\operatorname{tr}(A)I/2\) since the average commutes with the diagonal unit quaternions and a matrix interchanging the two coordinates. Equivalently \(\int g_{ab}\overline{g_{cd}}=\delta_{ac}\delta_{bd}/2\) by matrix units. Contracting gives one trace of the x product and one of the inverse y product. The factors of 2 cancel. Each trace is twice the scalar part.

To see the normalization in (33), let \(N_0\) denote the local integral with the e factor replaced by 1. It is \(1+O(z)\), independent of \(y_e\). The part containing a given cycle just computed factors from the integral over edges with neither endpoint on that cycle. Replacing the latter integral by \(N_0\) changes this term by \(O(z^8)\) or less. Indeed any extra nonconstant component in \(N_0\) meeting a cycle vertex must cost at least four, by the leaf argument within the ball. For a six-cycle even a component of cost less than two is excluded. All these comparisons include an e derivative. The local integral is therefore \(N_0\) times one plus the displayed cycle terms before differentiation, with \(O(z^8)\) error. The cycle coefficients are independent of the exterior gauges. Integrate those gauges with their actual positive weights and divide by the resulting density. The lower bound on \(N_0\) for sufficiently small z and the \(O(z^4)\) leading terms give (33).

### 6.2 Taking the scalar product after the exterior average

**PROVED.** Allow an independent Gaussian report at any strength t in addition to the link report. Write \(\widehat u=\mathbf E[u\mid Y_s,Z(t)]\), and
\[
 L_p(u)=\operatorname{Cov}(u,\phi_p(X)\mid Y_s,Z(t)).
\]
Differentiating the report likelihood in (33) gives
\[
 D_e\widehat u=4\sum_{j=4,6}z^j\sum_{p\in{\cal C}_j(e)}
         D_e\phi_p(Y_s)\, L_p(u)
 + O\big(z^8\mathbf E[|u|\mid Y_s,Z(t)]\big).                    \tag{34}
\]
This is an alternative exact conditioning order to (20)–(21), with a controlled expansion. The conditional expectations in it still see the shared fields. The following contraction is the part sensitive to using a **common** report.

For each e let S now contain the links of all the cycles of lengths four and six touching e. Hold all other reports, including the Gaussian data, fixed. Given x the density of \(Y_S\) under this conditioning is \(1+O(z^4)\) uniformly relative to product Haar. Indeed (33) bounds its logarithmic derivatives on S by \(C z^4\), and this fixed product has bounded diameter. This also holds after mixing over x. In the covariance factors of the product of two leading square terms in (34) we can therefore replace conditioning on all reports by conditioning on the retained reports outside S and the Gaussian data, at cost at most \(C z^4\mathbf E[|u|\mid\text{retained}]\) per factor before its coefficient. This is Bayes' formula with the bounded relative error and \(|\phi_p|\le1\). The same argument works for mixed terms. It costs \(O(z^{12})\) in the final product, also when changing the local report integration to Haar. Errors are bounded after averaging by \(C z^{12}\|f\|_2\|b\|_2\) per e by conditional Jensen and Cauchy–Schwarz.

Under that Haar integral distinct simple cycles have zero gradient pairing because some link other than e occurs once. In particular all order-ten products vanish. A square paired with itself gives \(3/4\), since \(|D_e\phi_p|^2=1-\phi_p^2\) and a Haar coordinate has second moment \(1/4\). Restore the full conditioning for the surviving diagonal terms with the same error. Each square is counted at four links. Thus with \(V(s,t)=\mathbf E\operatorname{Re}(\overline{\widehat f}\,\widehat b)\),
\[
 \left|\partial_s V(s,t)+32 e^{-8s}\sum_{p\text{ square}}
         (L_p(f),L_p(b))\right|\le C M e^{-12s}\|f\|_2\|b\|_2 .    \tag{35}
\]
In fact the heat identity at fixed Gaussian report gives the negative derivative, and \((2/3)4^2(3/4)4=32\). The use of the actual posterior **before** this bounded local replacement matters. Treating all observed links as Haar at once would not be justified on this interval.

### 6.3 Integrating without losing the sign

**PROVED.** At fixed heat report,
\[
                 \partial_t V(s,t)=\sum_p(L_p(f),L_p(b)).       \tag{36}
\]
For a proof first report \((X_p)_p\) in additive Gaussian noise of variance \(v=1/t\), rescaling the report by a deterministic factor. Differentiation of its density and weighted numerators uses the Euclidean heat equation with generator \(\Delta/2\). As in (19) the v derivative is minus the gradient product. Differentiation of the Gaussian likelihood gives each report derivative of a forecast as \(L_p(u)/v\). Multiply by \(dv/dt=-v^2\). The inputs and finite forecasts are bounded at each cutoff, giving Gaussian tails, so the integrations by parts are valid. At zero strength use continuity by the likelihood formula and dominated convergence at fixed dimension.

From \((v,0)\) in the \((s,t)\) plane follow \(t(s)=4(e^{-8v}-e^{-8s})\) to \(s=\infty\). Equations (35) and (36) cancel the scalar covariance sum. Integrating the remaining bound gives
\[
       |V(v,0)-K(4e^{-8v})|\le C M e^{-12v}\|f\|_2\|b\|_2 .
\]
At fixed cutoff heat tends uniformly to Haar, leaving only the independent Gaussian readings. Subtract at two endpoints and use (19) to get (32).

**PROVED, interpretation on the actual measure.** A report value \(z_p'\) in this last experiment multiplies the Wilson density by
\(\prod_p\exp(\sqrt t\,z_p'\phi_p-t\phi_p^2/2)\) up to constants. In particular the normalizing denominator and the quadratic term both remain. \(K(t_g)=\int_0^{t_g}\sum_p(\operatorname{Cov}(F,\phi_p\mid Z(t)),\operatorname{Cov}(H,\phi_p\mid Z(t)))\,dt\) by the same proof. The use of real scalar traces here is a consequence of integrating the SU(2) gauge labels in the **measurement**. It does not identify a bare plaquette with the stress trace or change the continuum theory.


## 7. A Wilson estimate on the whole late response

**PROVED on paper, with the construction inputs for the limits.** In fact the F response on the late interval of §6 vanishes in the ordered limits. The reason uses the fundamental temporal Wilson interaction, not merely a support count on spatial gauge invariants. The useful estimate is for translations of the insertion, and works for tests jointly on the two walls. This avoids a claim of uniform mixing on the torus.

### 7.1 A two-end inequality for one step

Put \(h=n/2\) in time steps and \({\cal Z}=\operatorname{Tr}T^{2h}\), with T as in §4. Use spatial configurations x,y for the two walls. Work in the real gauge-invariant subspace of spatial \(L^2\), complexifying when needed. There the kernel for one step can be used without the temporal gauge average:
\[
 K(x,x')=D(x)\exp(\beta x\cdot x')D(x'),                       \tag{37}
\]
where the dot sums over all spatial quaternion coordinates. The positive D includes half the spatial weight and the constant from the electric energy. Indeed transport the second slice along the temporal links. Each time plaquette gives precisely the quaternion dot product in that frame. Integration over temporal links is gauge averaging at the second end. K commutes with the simultaneous gauge action by orthogonality, so T on the whole space is K followed by gauge projection and \(K T^{h-1}=T^h\) for \(h\ge2\). In (37) x is an ambient real vector of dimension four times the single-wall link count.

The kernel is positive definite by expanding the exponential. On the invariant space it has no kernel for \(\beta>0\). Indeed vanishing of the quadratic form kills the integrals against D times every coordinate monomial. Polynomial restrictions are dense and D is strictly positive. Use a real orthonormal eigenbasis \(u_i\) there, with positive eigenvalues \(\lambda_i\); T is compact. Write \(A=T^h\). The normalized two-wall density is \(A(x,y)^2/{\cal Z}\). For any polynomial Q of the ambient coordinates of the two walls, invariant separately on the spheres, let
\[
 B_{ij}={\cal Z}^{-1/2}\int u_i(x)\,Q(x,y)A(x,y)\,u_j(y)\,dx\,dy .
\]
For multiindices I use ordinary ambient derivatives and put
\[
 {\cal E}_x(Q)=\sum_{I\ne0}\frac{\mathbf E|\partial_x^I Q(X)|^2}
                                     {\beta^{|I|} I!}
\]
and similarly for y. This cost uses the chosen polynomial extension. The following is a finite-volume estimate:
\[
 \boxed{\displaystyle
 \sum_{ij}|B_{ij}|^2
 \left(\frac{\lambda_i}{\lambda_j}+\frac{\lambda_j}{\lambda_i}-2\right)
 \ \le\ {\cal E}_x(Q)+{\cal E}_y(Q) .}                           \tag{38}
\]
In particular the left side dominates the same sum weighted by \(\log^2(\lambda_i/\lambda_j)\), by the exponential series.

**Proof.** Here is a direct feature-space calculation to track the crossing of the two ends. In the real Hilbert space of square-summable arrays indexed by multiindices define
\(\psi(x)_J=D(x)\beta^{|J|/2} x^J/\sqrt{J!}\).
Its scalar product is K. For a polynomial p in the first argument let \(\psi_p(x)\) be the feature vector characterized by multiplying the kernel in the **test** variable by p:
\[
 \langle\psi(z),\psi_p(x)\rangle=p(z) K(z,x).
\]
Explicitly, for \(p(z)=z^I\) use \(D(x)\beta^{-|I|}\partial_x^I(\psi(x)/D(x))\) and extend linearly. Differentiation of the exponential series converges in the feature space uniformly on compact sets for each finite order, by factorial decay. For complex p use the complexification, conjugating the first argument. The product rule gives
\[
 \langle\psi_p(x'),\psi_q(x)\rangle
 =K(x',x)\sum_I
 \frac{\overline{\partial^I p(x)}\,\partial^I q(x')}{\beta^{|I|} I!}.   \tag{39}
\]
Indeed each common differentiation on the bilinear exponent pairs one derivative of each monomial, with multiplicity \(\binom{J}{I}\binom{L}{I}I!\) for monomials J,L. This proves the identity including the term with no contractions.

The vectors \(c_i=\int u_i(x)\psi(x)dx\) are orthogonal of squared norms \(\lambda_i\). Form
\[
 V={\cal Z}^{-1/2}\int T^{h-1}(x,y)\,
         \psi_{Q(\cdot,y)}(x)\otimes\psi(y)\,dx\,dy .
\]
Its coefficient against \(c_i\otimes c_j\) is \(\lambda_j B_{ij}\). Indeed contraction at the y end integrates \(K(y',y)u_j(y')\) to \(\lambda_j u_j(y)\); at the x end the polynomial is evaluated at \(x'\), so the remaining integration in x is exactly \(K T^{h-1}=A\). Bessel thus bounds \(\sum |B_{ij}|^2\lambda_j/\lambda_i\) by \(\|V\|^2\).

Expand that square by (39). The positive reference weight is
\[
 {\cal Z}^{-1}T^{h-1}(x,y)T^{h-1}(x',y')K(x,x')K(y,y').
\]
The two arguments of the differentiated polynomials are **\((x,y')\) and \((x',y)\)**. Either of those pairs has precisely law \(A^2/{\cal Z}\), by integrating out the other two variables. This proves normalization and lets one bound each term by Cauchy–Schwarz in the original two-wall norm, even for noninvariant ambient derivatives. Hence
\(\|V\|^2\le\mathbf E|Q|^2+{\cal E}_x(Q)\).
Interchange the ends and add. Parseval gives \(\sum |B_{ij}|^2=\mathbf E|Q|^2\), proving (38). In particular no ratio between densities at separations \(h-1\) and h is being estimated.

### 7.2 Applying (38) to actual noisy tests

**PROVED.** For \(s\ge(\log M)/13\) and \(M\) large, let G here denote an arbitrary complex report test of norm at most 1 in the actual report law (write it as \(G_{\rm test}\) to distinguish the two-ray mark). There is an invariant polynomial Q such that, with \(q_*(X)=\mathbf E[G_{\rm test}(Y_s)\mid X]\) using the randomized gauge channel,
\[
 \|Q-q_*\|_2\le C M^{-2},\qquad
 {\cal E}_x(Q)+{\cal E}_y(Q)\le C e^{-8s}/\beta
 \quad(\beta\ge1).                                               \tag{40}
\]
This bound is independent of the number of links. A factor M on its right would make it unusable here.

Truncate each link heat kernel after degree 12, extending each retained degree in the **input** as a homogeneous harmonic polynomial. The discarded sup norm is \(O(e^{-65s})\) since \(13(13+2)/3=65\). At these times the individual density and its truncation are positive and bounded below by \(1/2\) on the spheres. Their product likelihood ratio differs from 1 uniformly by \(O(M e^{-65s})=O(M^{-4})\). The truncation still integrates to 1 in the output even at ambient inputs since all nonconstant degrees have zero output integral. Average the truncated product over the vertex gauges, and apply it to \(G_{\rm test}\) to get Q. The gauge action extends linearly on each input. This proves invariance, polynomiality and the norm approximation by conditional Cauchy–Schwarz. All finite report laws here have positive continuous densities, so these integrations are defined also for general \(L^2\) tests.

Here are details of the dimension-free estimate. Color the links of the two walls using a bounded number of colors such that the balls of radius 4 about ends of links of one color have disjoint incident edge sets and disjoint vertex sets. Greedy coloring works by bounded degree. Fix one color, call its links centers, and condition on all gauges outside the balls. At fixed true input X, integrating the interior gauges leaves independent report blocks, one on each ball's incident edges and one singleton for every remaining edge. This conditioning is only for the polynomial kernel, and the outside gauges will be integrated with Haar. The density of each block is 1 plus \(O(e^{-s})\) uniformly, since the block size is bounded. For any nonempty multiindex of input derivatives on a block, its derivative divided by its density has block mean zero, by normalization, and bounded norm. Only boundedly many multiindices per block are nonzero because the degree per edge is bounded. If the derivatives include a coordinate of the center link, this norm is at most \(C e^{-4s}\). Indeed in the support expansion a nonconstant factor on the center is required. Any component containing that edge of total power below four is internal and has a leaf, so its gauge integral vanishes identically, even for ambient inputs. For the latter assertion the mean over a rotation orbit of any nonconstant homogeneous harmonic is zero on every sphere. An identity in the ambient coordinates can be differentiated. The remaining finitely many terms cost \(O(e^{-4s})\) including all derivatives, with constants independent of M.

For clarity, for a nonempty set J of blocks, the normalized derivative of the product density with exactly those active blocks is a product of such mean-zero functions. In the product report Hilbert space it lies in the subspace of functions on J centered in each of its coordinates. Different J give orthogonal subspaces (integrate a coordinate in the symmetric difference). Let \(P_J\) project the test onto that subspace. For this J, summing the squares of the derivative pairings with weights \(\beta^{-|I|}/I!\) over multiindices hitting at least one center of the fixed color costs at most
\[
               (C/\beta)^{|J|} e^{-8s}\|P_J G_{\rm test}\|_2^2 .
\]
Indeed apply Cauchy–Schwarz in the subspace, multiply the block norm bounds, and count at most a fixed constant per active block. At least one factor has the extra square \(e^{-8s}\). For \(\beta\ge 2C\) the coefficient is bounded by \(C e^{-8s}/\beta\). For \(1\le\beta<2C\), use also that **every** nonempty derivative costs \(O(e^{-s})\), so all unselected factors can be bounded by one including their counts for sufficiently large M, reserving one center (a factor \(|J|\) for choosing it is absorbed by geometric decay in the others). Sum over J by orthogonality. Jensen now permits averaging over the outside gauges. Integrate X, use the likelihood ratio bound on the truncated report law, and sum over the bounded colors. Each nonempty multiindex hits some color. This bounds even the cost including mixed derivatives across the two walls and proves (40).


### 7.3 What this costs for the momentum mark

**PROVED.** For a nonnegative integer k translate the centered insertion k steps farther from the near wall toward the other end, staying strictly in the arm. Denote its centered forecast by \(f^{[k]}\), keeping the original \(R^4\) multiplier. One gets the explicit estimate
\[
 \boxed{\displaystyle
 \|f_s\|_2\le \|f^{[k]}\|_2+C M^{-2}\big(\|f\|_2+\|f^{[k]}\|_2\big)
 + C\,\frac{k e^{-4s}}{\sqrt\beta}
          \big(\|f\|_2+\|f^{[k]}\|_2\big),\quad s\ge(\log M)/13 .} \tag{41}
\]
In fact the same bound holds for any centered arm mark translated without crossing a wall.

Write \(N^{[k]}\) for its marked half kernel divided by \(\sqrt{\cal Z}\). It has Hilbert–Schmidt norm \(\|f^{[k]}\|_2\), including at \(k=0\). All such kernels are invariant separately at their ends by changes of gauge variables and invariance of the mark. Its entries in the eigenbasis in §7.1 are those of \(N^{[0]}\) multiplied by \((\lambda_i/\lambda_j)^k\), taking the near end first. Indeed isolate the translated mark in a fixed-width block, leaving ordinary powers of T at its ends, increasing one exponent and decreasing the other. Centering is the same by translation invariance. No inverse operator on arbitrary vectors is used. The pairing with Q is the matrix pairing against B. By
\[
                 |r^k-1|\le k|\log r|(1+r^k)\qquad(r>0)
\]
and Cauchy–Schwarz, the change of the pairing is at most \(k\sqrt{{\cal E}_x+{\cal E}_y}\,(\|f\|_2+\|f^{[k]}\|_2)\). Equations (38) and (40) now bound the pairing with the arbitrary normalized test. The randomized channel has the same joint law with either forecast as the original. Take the supremum over the tests to get (41).

Put
\[
                  s_c=\frac{\log M}{12}-\frac{\log(1+\beta)}{16}.
\]
Along the trajectory \(s_c\ge(\log M)/13\) eventually and \(s_c<s_g\). Fix a physical translation \(d>0\) first. Use k nearest \(d/a\) and sufficiently large fixed \(P>10(L+d+1)\). The last coefficient of (41) without C is at most \(C(1+d/P)(1+\beta)^{-1/4}\) for \(\beta\ge1\), tending to zero in the mesh limit. By unfolding and compact convergence, uniformly for \(1\le R\le L\),
\[
 \|f^{[k]}\|_2^2\ \longrightarrow\ R^8 S(2R+2d),\qquad
 S(t)=-\operatorname{Re}\langle p_2(0)p_2(te_0)\rangle .
\]
Thus whenever \(S(t)\to0\), taking d arbitrarily large **after** the ordered upper bounds gives
\[
 \limsup_{P}\limsup_{a\downarrow0}\ \sup_{1\le R\le L}
 \frac23\int_{s_c}^\infty\sum_e\|C_e^F\|_2^2\,ds=0.               \tag{42}
\]
Here and below the periods follow the fixed refinement. There is no rate or gap hypothesis. Cauchy–Schwarz with (19) and (18) removes the same interval even for the **absolute products** with H. Combining with (32) gives \(K(t_g)\to0\) on this actual family, a conclusion not obtained from \(t_g\to0\) alone.

**PROVED given the declared reconstruction, why \(S\) tends to zero.** Here are details to isolate the very weak spectral input. Work in each phase supplied by VacuumReconstruction.lean, Phases.source. In Wightman.lean use W0.spectralRepresentation, positiveEnergy, uniqueVacuum, W1.domain and adjoint, W2.fieldCovariance and vacuumInvariant, with PhaseSource.translations. For the Hermitian label \(i p_2\) the translation-covariant vector-valued tempered map \(\Phi(g)=(i p_2)(g)\Omega\) has a positive spectral measure \(\mu\) on the forward cone with \(\|\Phi(g)\|^2=\int|\widehat g|^2 d\mu\) in the plus Fourier convention \(\widehat g(p)=\int e^{ip\cdot x}g(x)dx\). To construct it, translation covariance gives \(\Phi(g*h)=\widehat h(P)\Phi(g)\) by integration of translates and polarization of the diagonal spectral representation. Use a Gaussian g and divide its vector spectral measure by \(|\widehat g|^2\) on compact sets. Interchanging g and h gives the identity first on those sets then everywhere. The mass on balls grows polynomially by testing rescaled Fourier cutoffs equal to one on each ball and using tempered continuity. The zero-energy space is the invariant vacuum line by the cone and W0. The field has zero vacuum mean by spatial rotation through \(\pi\) reversing axis 2, using the tensor action of ContinuedStress.tensor and translation invariance of the mean. Hence \(\mu\{0\}=0\).

For precision about point values, the joint real-time two-point boundary is the distribution with kernel \(\int e^{ip\cdot(x_2-x_1)}d\mu(p)\) by the adjoint and polarization on tensor tests. These determine the tempered distribution (on compact boxes use smooth cutoffs times Fourier series, then exhaustion in Schwartz topology). For imaginary heights \(0,r\), \(r>0\), the tube kernel is this integral times \(e^{-r p_0}\) inside. Indeed by the Cauchy–Riemann equations the derivative in r in Fourier space is multiplication by minus the second time frequency. Test with compact Fourier support and cancel that multiplier before differentiating. Differentiation is valid away from zero by Cauchy estimates and PhaseSource.sliceGrowth. At zero use PhaseSource.boundary, also on converging tests by uniform boundedness on Schwartz space. This identifies the distributions at each positive height. Both functions are continuous there by PhaseSource.continuous and polynomial growth on the cone, so equality holds at the specified points. PhaseSource.euclidean identifies the phase pair of \(p_2\) with the negative of this Laplace integral by the two factors i. It decreases in **reflected** sign to zero by dominated convergence, bounded at \(r\ge1\) by its value at 1. The latter is continuous on the compact phase space by Reconstructed.characterContinuity. Apply Reconstructed.mixture and dominated convergence. This proves the input to (42) without uniform phase decay or any bound on point operators between energy cuts.


## 8. A different use of the ultraviolet data, fixing the real lifts

**PROVED on paper conditional on the November declarations.** For this fundamental SU(2) family one can in fact use **real** momentum and shear lifts. This takes an argument beyond the adjoint signs in §1. It does not require the lattice rotation of a raw token to be another token. The useful rigidity statement is as follows.

> In the grade-four physical space of this hierarchy a symmetric array whose translation fluxes vanish for all separated spectators, and whose one-point means vanish, is zero. It suffices to use the unselected table. No transformation law for the array under rotations is required.

Here the zero flux is the difference of two Ward implementations with the **same** translation action. More precisely, insert the array in the shell slot of translationFlux, take any first letter and any remaining letters, and use all allowed windows.

### 8.1 Passage of a possible discrepancy to the free test

Suppose the array U were nonzero. Use sampling radii \(r_i\) in ShortDistance.lean, FixedFieldLaws. Pull all entries back by the inverse of the same grade-four frame, multiply by one positive number \(c_i\) to give the tuple norm one in fixed free coordinates and pass to a convergent subsequence. Finite dimensionality is given by the frame and Hierarchy.fieldFinite. The limiting free tuple P has norm one. With arbitrary free spectator polynomials in their grades, use their moving frames as physical letters. Correlations of \(c_i U\) against these letters at \(r_i\) times the positions converge uniformly on compact separated sets to the corresponding Wick moments with P. In detail one can use MaxwellLimit.mixed with no marked slots and order zero on a fixed basis in each grade, then take linear combinations with the converging coefficients, by TableLaws.multilinear. This avoids any assumption on the size of \(c_i\).

In the zero-flux identity use the window \(\chi(\cdot/r_i)\), scale all points, multiply by \(c_i/r_i^3\). Its gradient is supported on a compact set clear of all the marks. Passing to the limit gives zero translation flux for P against every free word. The means also vanish. Vary a window by any smooth compact test away from all marks. The difference gives the divergence equation in each free correlation off the marks. A distinguished first spectator can always be taken when there is one, and the vacuum value is constant.

By FreeFields.lean, Coordinates.Admissible and Reference.sector_iff, a grade-four color invariant is constant plus a quadratic in the undifferentiated curvature, contracted by the color dot product. Indeed one curvature letter of any allowed jet order transforms in copies of the adjoint, with no invariant linear form. At weight four, two letters must both have jet order zero. In the imaginary quaternions the adjoint rotations are all three-dimensional rotations (conjugate by a unit quaternion of half the angle). Half-turns eliminate off-diagonal invariant coefficients and permutations with sign changes identify the diagonal ones. Linear constraints on jets do not add invariants, since the shell is a tensor product of color with the ordinary colorless shell. The zero means kill the constants by the cross-insertion Wick rule.

Thus the divergence vanishes as an on-shell polynomial. For detail, differentiate a Wick quadratic against spectators by the product rule on its two outgoing lines. This is the Wick moment of its jet derivative in grade five. The curl kernel of FreeFields.lean and its derivatives obey the shell equations off zero by commuting derivatives and harmonicity of \(|x|^{-2}\) in four dimensions. Hence projection to the shell in Coordinates.covariance acts identically on those slots, with first-jet Taylor factor \(1/1!\). The sign on a second-end derivative is the chain-rule sign in that covariance. Apply Reference.detected to the resulting invariant polynomial, whose correlations all vanish. There is no assumption that fixed physical grades are homogeneous scaling dimensions in the infrared.

### 8.2 The needed free classification

**PROVED.** It is enough to study one color, since the same quadratic is summed over colors with no cross terms. Set \(E_i=F_{0i},\ B_i=\epsilon_{ijk}F_{jk}/2,\ X=E+B,\ Y=E-B\) in this paragraph. Maxwell jets have
\[
 \partial_0 X=\operatorname{curl}X,\quad
 \partial_0 Y=-\operatorname{curl}Y,\quad
 \operatorname{div}X=\operatorname{div}Y=0 .
\]
Conversely the values and the two traceless matrices of spatial derivatives are freely specifiable, since the displayed equations then give all time derivatives. For a homogeneous quadratic current j satisfying \(\partial_a j_a=0\), comparison of the two arbitrary traceless matrices yields
\[
 (j_i)_{X_j}=-\epsilon_{kij}(j_0)_{X_k}+u\delta_{ij},\qquad
 (j_i)_{Y_j}=+\epsilon_{kij}(j_0)_{Y_k}+v\delta_{ij}
\]
with summed k and scalar linear forms u,v. For distinct \(i,j,l\), commuting the \(X_j,X_l\) derivatives of \(j_i\) forces
\((j_0)_{X_l X_l}=-(j_0)_{X_j X_j}\). Thus all three diagonal entries vanish. Repeat in rotated orthonormal frames to get zero full XX Hessian by polarization. The same holds for YY. Commuting \(X_j,Y_l\) instead forces \((j_0)_{X_l Y_l}=(j_0)_{X_j Y_j}\). In every rotated frame this holds, so the symmetric part of the mixed matrix is scalar. It follows that \(j_0\) is a linear combination of \(X\cdot Y\) and the three components of \(X\times Y\). If \(j_0=0\), each \(j_i\) depends only on \(X_i,Y_i\), with its two first derivatives the same u,v for all i. They must be constants, hence zero by homogeneity. Thus the dimension is at most four.

The four columns of the free stress T supply these currents. Indeed \(T_{ab}=-F_{al}F_{bl}+\delta_{ab}F_{il}F_{il}/4\) with four-dimensional sums, in the sign of Coordinates.stressValue. Divergence vanishes since \(\partial_a F_{al}=0\) and the cyclic identity gives \(F_{al}\partial_a F_{bl}=\partial_b(F_{al}F_{al})/4\). Their time entries are \(-X\cdot Y/2,\ (X\times Y)_i/2\). Therefore \(P=T C\) for a constant matrix C, reinstating the color sum. The values of T span the traceless symmetric four by four matrices. A single nonzero plane component gives two equal negative and two equal positive diagonal entries of opposite magnitude. Permutations span the traceless diagonal subspace, and plane rotations then give the off-diagonal basis. Symmetry of \(TC\) for those diagonal matrices forces all off-diagonal entries of C to vanish (one selected diagonal entry can be zero and another nonzero). Using the off-diagonal basis makes all its diagonal entries equal.

Finally the free stress has nonzero translation flux. To verify normalization directly from the same inputs, apply the physical translation Ward identity to two marked stress letters at scaled points with the shell stress also marked. Multiply by \(r^{9}\) after the window rescaling in physical coordinates: the gradient and volume give \(r^3\) on the left, hence \(r^{12}\) on its triple, and the right is the scaled-coordinate derivative of the \(r^8\)-weighted pair. MaxwellLimit.mixed at orders zero and one passes both sides to the limit. The free pair of \(p_2\) at time separation t is \(-32\,\dim\mathfrak{su}(2)/(4\pi^2)^2 t^{-8}\), with \(t^{-8}\) multiplying the constant, by the electric and magnetic contractions below. Its time derivative is nonzero. Thus a scalar multiple of T with all zero translation fluxes must vanish. This contradicts the normalized limit P and proves the rigidity assertion.

### 8.3 Reflection without assuming a real bare formula

**PROVED under the stated inputs.** For a raw grade-four stress lift \(v_{ab}\) (choose the same lift for \(a,b\) and \(b,a\)), put \(\theta v=\mathrm{starToken}(\mathrm{conjugate}(v))\). This operation stays in the raw grade by GradedTokens.tokenBar and tokenOS. At late cutoff it is geometric reflection **without** conjugation by WilsonData.reality and reflection. With \(\eta_0=-1,\eta_i=1\) for spatial i define
\[
              J'_{ab}=\eta_a\eta_b\,\operatorname{project}(\theta v_{ab})
\]
in grade four. Every unselected separated moment with all tokens reflected and all points reflected equals the original one, by finite invariance and ordered convergence. Reflecting twice gives back the original readings. Apply the translation identity to the original J with the other tokens reflected, their points reflected, and the reflected window. Returning to the original points gives the translation identity for \(J'\): the gradient in a carries \(\eta_a\), the derivative in b carries \(\eta_b\). Derivatives of spectator readings agree by equality on the open separated set. Surjectivity of project allows arbitrary spectators. The means agree by spatial and time reflections for the off-diagonal entries, and directly for the diagonal ones. Thus \(J'-J\) satisfies §8.1 and is zero.

Consequently \(\theta v_{ab}\) projects to \(\eta_a\eta_b J_{ab}\). Applying AdjointOn.respects to this token and using the stress adjoint gives the original physical label for \(\mathrm{conjugate}(v_{ab})\), since starToken is involutive. Reconstructed.injective at grade four gives equality there. Average v with its conjugate in the *raw* linear coordinates. WilsonData.reality makes this a real finite insertion on the late tail and AdjointOn.quotient preserves the projection. All applications above can use these same lifts from the outset. No assertion about a chosen clover or about an arbitrary lattice rotation closing on the raw space was required.


## 9. A cancellation on the whole surviving interval

**PROVED.** Use the real lifts just obtained. Write
\[
 F_i=R^4p_i(0),\quad V=kR^4\int_c^1u^3[p_2(Ru e_1)-p_1(Ru e_2)]du,\quad
 G_i=F_i V,\quad {\cal J}(x_1,x_2)=(x_2,-x_1).
\]
Thus the prescribed F and G are \(F_2,G_1\). Use **uncentered** \(m_s=\mathbf E[(F_1,F_2)\mid Y_s]\), \(r_s=\mathbf E[(G_1,G_2)\mid Y_s]\), \(v_s=\mathbf E[V\mid Y_s]\). At zero heat these are functions of X. Then
\[
 \frac12\mathbf E[({\cal J}m_0)\cdot r_0-\alpha |m_0|^2]
                       \ \longrightarrow\ A-\alpha Z.            \tag{43}
\]
In fact the extra term \(-\mathbf E[m_{1,0}r_{2,0}]\) tends to the same A by exchanging axes 1 and 2 in the continuum, which negates V. The extra squared norm tends to Z. Centering differences tend to zero as in §1. This is a second estimator for the **full** integral (19). I do not assert that swapping the labels of the lifts preserves an arbitrary partial heat integral at finite cutoff.

At every report the parallel component \(m_s v_s\) cancels exactly in (43) with s in place of zero. The remaining determinant is
\[
 ({\cal J}m_s)\cdot\operatorname{Cov}((F_1,F_2),V\mid Y_s)
 =\tfrac12\mathbf E[(F_1 F'_2-F_2 F'_1)(V-V')\mid Y_s],           \tag{44}
\]
with independent copies given that report. No separate sign or smallness of the one-ray conditional means is needed. Reality matters for this identity.

More importantly there is a cancellation **inside the force integral**. For one left component, keep the common report and use the conditional variables
\[
 p=D m_s,\quad a=D v_s,\quad
 b_i=\mathbf E[(F_i-m_{i,s})(V-v_s)(\sigma-\mathbf E[\sigma\mid Y_s])\mid Y_s].
\]
All three scores can use (20) in place of \(\sigma\), since the marks miss the pair. Direct expansion gives \(D r_s=v_s p+m_s a+b\). Hence the symmetrized signed integrand, before the factor \(1/2\) in (43), is exactly
\[
       (p_2 m_{1,s}-p_1 m_{2,s})a + p_2 b_1-p_1 b_2
                    -\alpha(p_1^2+p_2^2).                      \tag{45}
\]
This removes **all** of \(v_s p\) for each tangent direction. Dropping the first term as well would be wrong. The mark p here denotes the response pair, not a field. Keep the first two terms together for integrability estimates. The separated norms bound the original combination, without a claim about products of unbounded limiting forecasts.

**PROVED, signed error budget.** For a scalar \(\sigma\) in any of these formulas, changing the force comparison in §5 means computing *all* the corresponding moments consistently. In the deletion range use the deleted posterior for both responses. In the temporal-score range change only the score. Put
\[
 {\cal I}(R)=\frac23\int_{s_0}^{s_c}
    \sum_e \mathbf E\,\operatorname{Re}\big(\overline{\widetilde C_e^F}
                                                   \cdot\widetilde C_e^H\big)\,ds,
 \qquad
 \widetilde C=\begin{cases}
 C^d &s_0\le s<s_d,\\
 C^{\rm time}&s_d\le s<s_w,\\
 C&s_w\le s\le s_c .
 \end{cases}                                                     \tag{46}
\]
This uses the original two rays and marks. Let \({\cal N}_U^2=B_U^2+\|u\|_2^2\), \(E_F(k)\) be the right side of (41) at \(s_c\). At finite cutoff on the late tail,
\[
 |(f,b)-{\cal I}(R)|
 \le C l^{-1}{\cal N}_F{\cal N}_H+
      C(\log l)^{-1}\|f\|_2\|b\|_2+E_F(k)\|b\|_2 .                \tag{47}
\]
Indeed apply (23), (24), then (19) and (41), in that order. Take mesh and prescribed volumes at fixed L and then take the bound for arbitrarily large fixed d as in (42). All errors vanish uniformly on the fixed compact interval. There is no exchange with the last \(L\)-limit. For (45) use the same estimates for \((F_2,G_1-\alpha F_2)\) and \((F_1,-G_2-\alpha F_1)\), averaging the two results. This proves that the ordered answer for (46) is also the ordered answer for \(1/3\) times the integral of the sum and expectation of (45) over the three ranges with the indicated comparisons. The same conclusion holds with the original C on any or all of the ranges.

**FAILED, the remaining sign.** In (45) the first term measures the turn of the two F responses coupled to the change of the ray reading. The next two measure its centered three-variable correlation. Neither sign follows from the one-sphere ordering. Their required joint upper bound after integration is \(\alpha\) times the p energy, up to a nonpositive lower limit of the logarithmic mean of the difference. It is important that (43)–(46) give an equivalent obligation, not a proof of the inequality. In particular no contribution on \([s_w,s_c]\) was discarded. The coefficient \(4/15\) has not been gained anywhere by weakening a single face.


## 10. The surviving interval really can have positive sign

**PROVED on the same hypotheses.** The argument for (47) works unchanged on any fixed compact interval of strictly positive physical radii, changing the buffers accordingly. On sufficiently small fixed radii the ordered signed answer on **(46)** is strictly positive for the actual family. This tests all the posterior replacements above together. It also shows why an estimate blind to physical length would fail.

Here is my control calculation. Put \(g=(4\pi^2)^{-1},\ d=4+u^2\) at \(R=1\), and label origin, sheet and far point by O,S,T. Differentiating the propagator \(g/|x|^2\) and taking the two curls in FreeFields.lean gives the curvature line \(4g(I_{ac}I_{bd}-I_{ad}I_{bc})/|x|^4\), \(I=1-2xx^\top/|x|^2\). Indeed its Hessian is \(g(-2\delta_{ab}/|x|^4+8x_ax_b/|x|^6)\) and the terms of fourth degree in the product of I's cancel. On OT the electric matrix is negative and the magnetic one positive, both scalar with magnitude \(4g/16\). On OS the electric signs are \((-,+,+)\), and the magnetic ones opposite, of magnitude \(4g/u^4\). Neither line mixes E and B. The stress vertices are \(p_1=E_3B_2-E_2B_3,\ p_2=E_1B_3-E_3B_1\). Hence \(Z=32g^2/256\) per color.

In the triangle with labels \(1,2,2\) at O,S,T no term at O can match both other vertices. For \(2,2,1\) the choices of terms (with vertex signs retained) are \(E_1B_3,E_1B_3,-E_2B_3\) and \(-E_3B_1,-E_3B_1,E_3B_2\). The ST contractions \(B_3E_2,E_3B_2\) are respectively \(+16gu/d^3,-16gu/d^3\). Thus each term gives \(+16g^3/(u^3d^3)\), and the difference is negative. This gives the fraction
\[
 \frac{4}{3\pi}\int_{1/16}^1(1+u^2/4)^{-3}du .
\]
With \(s=u^2/4\) the integrals of \(1-3s+6s^2-10s^3\) and \(1-3s+6s^2\) are respectively above \(74/100\) and below \(77/100\), by direct integration. Taylor's remainder and \(31/10<\pi<22/7\) give \(31/100<A/Z<1/3\). The elementary pi bounds follow for example by four and five terms of each alternating arctangent series at \(1/2,1/3\), whose sum is \(\pi/4\). The color multiplicity cancels. MaxwellLimit.mixed on these compact separated shapes now gives the claimed strictly positive ultraviolet answer, with limiting excess per Z greater than \(13/300\).

**PROVED, a check of what the question tests.** The single inequality allows an ordinary conformal scalar. For an independent reduction of the Wick calculation take its off-diagonal stress \(a\phi_0\phi_i+b\phi\phi_{0i}\) with \(b=1/3,\ a=b-1\) (improvement \(b\partial_0\partial_i\phi^2/2\)). This improvement has zero translation and rotation charges by integration by parts in the identically conserved tensor \((b/2)(\partial_\mu\partial_\nu-\delta_{\mu\nu}\Delta)\phi^2\). For the time-axis pair at unit separation the four signed products after reversing the pair sign give \(12a^2+32ab+40b^2=8/3\) times \(g^2\): the two first derivatives on each end give \(6\cdot2\), each cross term \(2\cdot8\), and the two mixed derivatives 40. At distance two divide by 256.

For the triangle, the two derivatives in direction 2 must land on their common edge, by reflection in that coordinate. The direction-1 derivative must land on OS for the first ordering and ST for the second, since it cannot land alone on OT. Write \(x,y,z\) for independent copies of the OS, OT, ST forward time differences, evaluated at \(0,2,2\) after differentiation. Let \(N(x)=2/(u^2+x^2)^2,\ M(y)=y^{-2}\), and write \(X,Y,Z'\) for the corresponding derivatives. The two direction-2 derivatives give N, the direction-1 derivative gives uN. For the first ordering this leaves the operator
\((-aY-bX)(aX-bZ')(aY+bZ')\) on \(u N(x)M(y)N(z)\), and for the second it is
\((aY+bZ')(-aY-bX)(-aZ'+bX)\) on the same function. Subtraction leaves \((a-b)(-aY-bX)(aY+bZ')(X+Z')\). With \(N'(0)=0,\ N''(0)=-8/u^6,\ N'(2)=-16/d^3,\ N''(2)=-8/d^3+192/d^4\), this gives \(D_0/g^3=-64(1+u^2)/(9u^3 d^4)\). Thus in the fraction above replace the integrand by \((2/3)(1+u^2)(1+u^2/4)^{-4}\). The Taylor upper polynomial through fourth degree in \(u^2/4\) for the last factor gives integral below \(61/100\), so the fraction is below \(4/15\). The even massless field algebra still sees two-particle states of arbitrarily small positive energy. This check justifies treating A as a partial target. No Weyl or fixed-point calculation is used as an input.


## 11. A physical check on where the unknown sign can be

**PROVED given the same inputs.** There is a second, physical energy restriction on the **answer** in (46). It is useful for separating the heat parameter from transfer energy. It does not require an energy-cut point bound. The reduction below is on the ordinary finite torus, so negative energy differences must be priced as well.

Interchange axes 0 and 1 in the continuum triple, and keep the convention of time 0 in the resulting formula. The single sheet mark becomes \(R^4 J_{12}(Ru e_0)\). For orthonormal spatial \(n,v\) put
\[
 D(n,v)=R^8[p_n(0)J_{nv}(2Rn)-J_{nv}(0)p_n(2Rn)],\qquad
 D^\sharp=5\int (n_1v_2+n_2v_1)D(n,v)\,d\omega(n,v)
\]
where \(\omega\) is uniform on ordered spatial orthonormal pairs. The needed reading is
\[
 A=-k\int_c^1 u^3\operatorname{Re}\langle D^\sharp R^4 J_{12}(Ru e_0)\rangle\,du. \tag{48}
\]
Indeed the unaveraged version with \(n=e_1,v=e_2\) follows directly from the interchange. The spatial tensor of the last insertion paired with \(D(n,v)\) is proportional to \(n v^\top+v n^\top\). At the coordinate pair this follows by reflection in 2 (odd) and 3 (even), then by covariance. At uniform frames the mean square of \(n_1v_2+n_2v_1\) is \(1/5\): conditionally \(\mathbf E[v_i v_j\mid n]=(\delta_{ij}-n_i n_j)/2\), and \(\mathbf E n_1^2=1/3,\ \mathbf E n_1^2 n_2^2=1/15\) by integrating one uniform coordinate and using \(n^2=1\). This proves (48). Angle integration uses real linear combinations of the implementing components. The ordered convergence is uniform on these compact separated sets. No rotated microscopic token is inferred from symmetry.

Put the near mirror at zero and the other at half a period. In the arm at negative times insert \(D^\sharp\) at time \(-cR/2\), with center and spatial displacement as above. Call its uncentered half kernel divided by \(\sqrt{\cal Z}\) the matrix d. Call the normalized kernel of the single shear \(R^4 J_{12}\) at time \(-(u-c/2)R\) the matrix \(q(u)\). Use the same convention as §7.3 for the near index. The reflected shear has sign plus. Thus the ordered answer for A is **minus** k times the integrated real pairing of \(d,q(u)\), by translation (bring the two-mark insertion to zero after unfolding). The same sign would result from reflecting D instead, accounting also for its odd parity and reversing the time separation. For Z use the normalized kernel p of \(R^4 p_2\) at \(-R\), giving its squared norm. One can use uncentered p since its mean goes to zero. All Hilbert–Schmidt norms here have separated unfolded bounds, including d by four marks. Powers of R stay fixed under all subsequent translations.

Let
\[
 \xi_{ij}=(R/a)\log(\lambda_j/\lambda_i),\quad u_*=3c/4,\quad
 W(\xi)=\int_c^1 u^3 e^{-(u-u_*)\xi}du .
\]
The following real form on a finite interval of **dimensionless energy differences** gives the complete target up to a controlled error:
\[
 {\cal B}_{\epsilon,B}(R)=
 \sum_{\epsilon<\xi_{ij}\le B}
 \left[-k\,W(\xi_{ij})\,\operatorname{Re}(\overline{d_{ij}}\,q_{ij}(u_*))
                  -\alpha |p_{ij}|^2\right].                    \tag{49}
\]
There is no assumption of a finite number of eigenvalues in that interval. The sum converges absolutely by Cauchy–Schwarz. Here are explicit choices and the cost of everything omitted.

* For positive \(\xi>B\), every \(q(u)\) in (48) comes from moving \(q(u_*)\) at least \(cR/8\) farther from the near wall for sufficiently fine mesh. Time translation multiplies each entry by the ratio of eigenvalues to the number of steps, exactly as in (41). The omitted shear pairing has magnitude at most \((k/4)e^{-c B/8}\|d\|\|q(u_*)\|\). Similarly start the momentum half kernel at \(-R/2\), still weighted by \(R^4\), calling it \(p_*\). The omitted squared term costs at most \(\alpha e^{-B/2}\|p_*\|^2\) since the displacement is at least \(R/4\).
* Fix \(D>1\) and \(\epsilon=1/(D+1)\). For \(\xi\le\epsilon\), move the single-mark kernels a further physical distance \(D R\) into their arm, denoting the results by \(q^+(u),p^+\). Choose P sufficiently large at fixed D,L. On this spectral set the original entry is bounded by \({\rm e}\) times the translated one, including every negative difference, since the rounded displacement is at most \((D+1)R\). Thus the omitted terms cost at most
\[
       (k/4){\rm e}\,\|d\|\sup_{c\le u\le1}\|q^+(u)\|
                           +\alpha {\rm e}^2\|p^+\|^2 .
\]
In the ordered limits this goes to zero uniformly on \(1\le R\le L\) as D grows. The shear pair decays by the proof of §7.3 with Hermitian label \(-J_{12}\), of zero mean by rotation, and positive reflection sign. This is solely clustering of a single letter in each phase.
* Inside the band the rounded translation factor for \(q(u)\) differs from \(e^{-(u-u_*)\xi}\) by at most \(2a B/R\) for fine mesh by the mean-value theorem on the negative exponential. This costs at most \((k/4)(2aB/R)\|d\|\|q(u_*)\|\). All estimates compare with the unfolded finite products before passing to the continuum.

For each \(L>1\), choose a fixed \(D_L\) and \(B_L>1\) making each of the first two ordered upper costs at most \(1/L\) on that compact interval. These choices can use just the indicated separated norm readings. For definiteness use the first integers larger than one giving strict bounds. Take the mesh and volume limits with these choices fixed, using successive upper limits for (49) if needed. Then the lower limit as \(L\to\infty\) of the resulting log mean of (49) is **equal** to the requested lower limit, since the difference for each L is bounded by \(2/L\). The ordered upper limits are taken on the log mean, not inside a positive-part integral. There is no claim of either a common fixed band or a uniform rate of clustering.

**ARGUED.** This gives a physical diagnostic for a proposed posterior sign mechanism. The surviving mixed term tests only the indicated spin-two projection of an antisymmetric product against a single shear, with positive filter W. Positivity of that filter imposes no sign on the mixed coefficient. Even a very small remainder in a computation of spectral norms would leave that coefficient to be controlled. Equation (49) is a comparison for the total, without an identification of spectral subintervals with subintervals of heat.


## 12. Testing the signed integrand itself

**PROVED.** With §§8 and 10 one can strengthen §3 to a test of (21) **including the two actual centered marks**, at any fixed positive physical R on the late ordered tails. For any positive finite heat time and fixed report, compare the two-exterior integrands after the pair integration, relative to the same positive exterior base measure. Even after including the factors \(N_t\) and recomputing the two centers, the difference between inclusion and deletion has both strict signs on open sets.

First F and H are nonconstant on sufficiently late lattices. To see this without a lower bound on infrared Z, use an auxiliary sufficiently short fixed physical radius r with \(Z(r)>0\) by §10. The central tokens do not depend on the original radius except through the multiplier \(R^4\). Test their centered predictions on the auxiliary mirror at r. Those for \(F_1,F_2\) have limiting squared norms \((R/r)^8 Z(r)>0\) and mutual pairing zero by reflection. Therefore no real linear combination with coefficient \(-\alpha\) on \(F_2\) can be constant on the late tail, by positive definiteness of the two by two Gram matrix. This is only a support check and uses the same table. Freeze the ray stencils of V, which miss the central stencils. As the central links range freely H is just such a combination. Thus H is nonconstant as well.

For either posterior the real mean of a continuous nonconstant mark is strictly between its minimum and maximum by full support. In the first exterior choose F above **both** means. In the second choose H above both means. These choices are possible independently and leave the local staples free. Install the positive shared sign of §3 in the first exterior and the negative shared sign in the second, with the same small \(\epsilon>0\) and same tangent n. Both deleted vectors have positive n component and no other component. Thus the Wilson integrand is negative and the deleted one positive, including all positive density factors. Choosing H below both means instead gives the reverse pair of signs. All strict signs persist on neighborhoods. This works for the interval \([1,2]\) in particular, with no uniform lower bound on the weights as the cutoff changes. Neither example is a signed gain after averaging. Equations (24) and (47) refer to that separate question.


## 13. An explicit remaining test, with costs at small projections

**PROVED.** This describes exactly which parallel coefficients would have to be controlled after the exterior average. Use (45) in (46), combining all three left directions of each link into a real pair of three-vectors \(p=(D_e m_1,D_e m_2),\ r'=(D_e r_1,D_e r_2)\). Here subscripts 1 and 2 denote the two components, at the same noise s. Take the original responses for simplicity. Use the finite measure \(d\nu=ds\,d\Pr(Y_s)\) summed over e on \([s_0,s_c]\). Set
\[
 \gamma=\frac{({\cal J}p)\cdot r'}{|p|^2}\quad(p\ne0),\qquad
 \gamma=0\quad(p=0).
\]
The signed reading on this interval is
\[
             \tfrac13\int (\gamma-\alpha)|p|^2d\nu .             \tag{50}
\]
Let \(B_L\ge1\) here be a strict upper bound in the ordered limits for \(\int |r'|^2 d\nu\) uniformly on \(1\le R\le L\). One can take one plus \(3/2\) times the supremum of the limiting sum of the two uncentered squared forecasts of \(G_i\), by (19). These are separated four-point quantities. There is no demand that the bound be independent of L.

The change in the numerator of (50) before division by three on dropping \(|p|\le h/\sqrt{M s_c}\) is at most \(h\sqrt{B_L}+\alpha h^2\). Its p energy is at most \(h^2\) by the total mass bound and one uses Cauchy–Schwarz. Dropping \(|\gamma|>T\) costs at most \(B_L/T+\alpha B_L/T^2\), since \(\gamma^2 |p|^2\le|r'|^2\). Thus \(h=1/(L\sqrt{B_L})\), \(T=L B_L\) give vanishing error in the final mean. These are absolute cost estimates. In particular a proof using the large value of a ratio at a tiny response needs to pass this truncation.

**GUESS, sufficient only.** One estimate with real room for cancellation inside the score is the following. For each \(s,Y,e\) use any measured real \(\lambda\), for instance the least-squares coefficient of \(r'\) on p at \(p\ne0\) and zero at zero. Bound the lower limit of the log average, with ordered upper limits on the finite expression, of
\[
                  \int (|r'-\lambda p|^2-\alpha^2|p|^2)d\nu
\]
by zero. It suffices by \(\mathcal Jp\cdot p=0\) and the nonnegativity of \(|r'-\lambda p-\alpha\mathcal J p|^2\), giving an upper bound on (50) by the displayed expression divided by \(6\alpha\). The choice of the least-squares coefficient never increases the squared norm. This criterion also charges perpendicular directions and could be too strong. The exact first obligation remains the signed (50) with the costs above, which tolerates large negative responses. No estimate of the sufficient type is used in the result.


## No-Go Discipline Gate

**ARGUED, scope of the partial result.** There is no claim that the averaged estimate is impossible.

1. **N1.** ATTEMPTED, a uniform ordering of the pair-integrated forces on every exterior for fixed report and positive finite s (§3), and of the signed two-replica integrand including its density (§12). The opposite strict signs refute either ordering in these domains. ATTEMPTED, integration against Wilson itself (§§5–7). This gives an early comparison and a late bound. The middle signed estimate is open.
2. **N2.** There is one unresolved target here. The signed tests (46), (49) with its errors and (50) describe the same ordered target. No independence is claimed. The stronger square test in §13 implies the target, converse unknown.
3. **N3.** Physical statements use the declarations listed in §§1, 7 and 8 as inputs. Real lifts require the argument of §8. Neighborhoods in §12 have full-support justification but no uniform probability. The time-translation limit in (42) uses single-field clustering. There is no hidden pin, phase-selection or gap estimate.
4. **N4.** The negative witnesses are the direct calculations in §§3, 10 and 12, respectively for a parallel difference, a short-distance sign and an integrand before averaging. No prior negative result is used as a witness against the present average.
5. **N5.** At a link and pair of exteriors the signs cross. At a full report after its posterior average the sign is unknown. For sums of links integrated over intervals the results are (24), (32), (42) and (47). The spectral band in (49) is a restriction of the total. No comparison for every eigenmode, block or large physical radius follows.
6. **N6.** The real-label issue is resolved using the fixed field space, without new physical input. No extra axiom is proposed to supply a sign.
7. **N7.** Strongest objection to stopping on a sign reversal alone: the Wilson exterior could weight the two signs very unequally, particularly after the cancellation of the conditional ray mean. A bound on the joint projected sum of the two surviving terms of (45), even with adverse contributions on individual links, could prove (50). The support examples give no estimate of those weights. This is why the negative claim is restricted to a pointwise order.
8. **N8.** [2710 §4](drafts/push/2710.md#L248) treats the volume cost of a heat observation, [2713 §16.1](drafts/push/2713.md#L305) uses a temporal Gaussian bridge for another loss, and [2740 §9](drafts/push/2740.md#L383) warns about antipodal tilt. The present estimates use the half kernel and both ends together, and the failure in §12 persists even with the residual normalizer. None of these earlier tests is invoked for the middle sign.

## Sources, finite checks and decision

**CITED for provenance.** [Local source fingerprints](work/sources.sha256) specify the snapshot. The only theory used for the Wilson bounds is the fundamental unmodified law. The controls are separate calculations. I used the release declarations as hypotheses, with no construction replay and no appeal to a threshold theorem. I did not audit the other start, the prior campaign or the perturbative matter control.

**PROVED in writing above.** The [exact-arithmetic script](work/finite.py) checks the jet count by a different route in E,B variables, forming the spatial-jet constraints and eliminating the symmetric array directly. Its [log](work/finite.log) reports rank 80 of 84 and 209 of 210, the rational Taylor integrals and finite spot checks of the monomial coefficients of (39). This single run uses rational arithmetic. Spot checks do not establish an all-degree identity. The [Lean draft](work/Annulus.lean) covers selected algebraic reductions, including projections, moment identities, the two-end sum and rational comparisons. **Unrun.** It supplies no kernel certificate for this paper. No simulation, external action, record edit or repository operation. The local scope check above is not a release certification.

**ARGUED, stop.** I would not allocate another session to the adjacent-face comparison on this evidence. Where deletion is controlled the net saving vanishes, the late contribution disappears altogether, and the actual signed pointwise comparison fails on the remaining interval. Progress on the average would need a different estimate on the joint exterior weights or the physical shear matrix element. The conclusion is limited to this attempt.

RESULT: PROVED on paper the adjacent-pair formula and sign reversals, the summed early comparison, the Wilson two-wall estimate and late bound, real lifts under the November inputs, and the signed reductions with omission costs (47) and (49). FAILED to prove Start A or the Yang–Mills gap. The first unproved step is the nonpositive lower logarithmic mean of (50) on the actual Wilson posterior. Lean unrun.
