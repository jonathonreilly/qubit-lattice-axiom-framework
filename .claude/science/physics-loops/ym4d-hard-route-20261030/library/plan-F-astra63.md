> **Expert prompt in the style of Christophe Garban** (my reconstruction).
> Start with a multiscale bound on what survives independent link noise, using gauge symmetry before taking any volume limit. A one-link contraction pays for every link, the moving cutoff loses fixed signal, and a fixed-aspect comparator misses the spatial density. Find the smallest connected observations that couple the rows. Control their total cost uniformly in the two limits, or isolate the exact Wilson estimate still needed and prove the strongest reduction to it.

# 2504 · Fixed heat time on the opposite row

**PROVED here, conditional on the matched setting.** I get a positive part of the **full-row** integral to vanish starting at one fixed finite heat time. I did **not** prove that the entire integral above that time vanishes. The exact remaining cost is (42)–(45).

* At fixed physical dimensions, the only directions needed up to vanishing cost have vanishing total squared mass in **every** window of order \(\beta^{2+1/256}\) links, even when selected using the display. They require a positive response from distant pairs in the Hessian of the log density of just the noisy row. See (31) and (35)–(38).
* For the spatial-density question we can also restrict to at most \(\lceil\exp(12(C_Q+1)L^3)\rceil^2\) directions at each display and heat time, uniformly in refinement. Their squared projections are still integrated with the original four densities. The rank bound permits an extensive physical cost.
* More concretely, deleting any prescribed \(O(\beta^{2+1/256})\) readings, with the rest of the display left in place at the same fixed signal, costs \(o(1)\) in log affinity at fixed aspect. Observing only that many links can still see the balanced two-stiffness control on cubes. See (47) and §9. This number of links is a vanishing fraction of the row.

**ARGUED — choice of method.** Gauge averaging localizes the likelihood derivatives. A transfer estimate pays for small covariance directions without multiplying by the number of links. What is left can be collective even when every local prediction is accurate. No additional owner resource was needed.

**CITED — setting and pins.** LANE is the staged `.claude/science/physics-loops/ym4d-hard-route-20261030` at the brief's be16aa3d8. Write BUILD for its `ym4d-fresh-attack-astra63/build.md` (verified SHA-256 `0632697f3404976c0d5ceb8c90bfcf9053f34d29fe43932c33266d7ef00d846d`), PLAN for `library/next-plan-astra63.md` and CHECK for `library/next-plan-astra63-check.md`. I use the matched choice and limiting conventions of BUILD:8408–8427,8896–9047,18212–18224,34500–34520,52497–52507, with (2983) at 45677–45684. In particular the Wilson exponent uses the defining two-dimensional representation,
\[
 H_p=1-\operatorname{ReTr}(U_p)/2=|1-U_p|^2/2,\qquad
 S=\beta\sum_p H_p .
\]
Chords are in the unit quaternions. Use probability Haar, even compatible periods, \(B/d_N\to t,\ n/d_N\to L\), first at fixed \(L,t\), then \(L\to\infty\). Throughout take \(L,t>4Q\) with the fixed \(Q\) in BUILD (542). The chosen heat time is independent of \(Q\). On this family \(\beta\asymp\log d_N\). At fixed \(L,t\) the log of the number of sites divided by \(\beta\) is eventually bounded by an absolute constant on the matched run, with the onset allowed to depend on \(L,t\).

**CHECKED by Claude Opus 5.5, row 2499, at the scope used.** CHECK:23–54,159–163,273–283,323–362,519–529,551–554,563–565. I take (542) as in the checked normalization, conditionally on the matched construction. For the physical transfer \(T\), including every physical state, put \(M(s)=\operatorname{Tr}(T/\|T\|)^s\). In particular \(M(B/4)\) is bounded at each fixed \(L,t\), using the preceding integer if necessary. I use no total-volume bound on a density of noisy data from that comparison. The exact identity, with \(p_\tau\) and \(A\) of the question, is
\[
 D_B=2\log M(B)-\log M(2B)=2\log Z_B-\log Z_{2B}=-\log A(0),
 \qquad -\log A(a)=\int_a^\infty J(\tau)\,d\tau,\quad J=\partial_\tau\log A\ge0 .
\]
Both periods use precisely the same coupling. The limiting normalized \(D_B\) is \(2\Pi(t)-\Pi(2t)/8\) where (3459) is taken. No claim here exchanges the limits for the observed cost. I do not use the unverified high-noise bound in the outside thread or any further assertions about the release.

## 1. Two estimates to combine

**ARGUED — plan of proof.** Work directly with the positive integrand \(J\). A vector of scores on the second row has three real coordinates per link. A small eigenvalue in its conditional covariance can be paid once, instead of once per link, using a truncation of the half-transfer kernel. The truncation must work under the square-root tilt in the question. A different problem is to show that no large eigenvalue can be supplied by just a small region, even one selected *after* seeing the data. For this I use a local extension estimate for the actual compact gauge group.

**PROVED — a quick test of the necessary distinction.** A small diagonal of a covariance matrix does not exclude large eigenvalues. If \(m\) readings all equal the same fair sign divided by \(\sqrt m\), the covariance is the orthogonal projection onto the constants. This example concerns a matrix inequality only. The bounds below preserve the direction in this example. They will require control of collective fluctuations for a complete answer.

**CHECKED by Claude Opus 5.5 — failed direct estimate.** Multiplying (A1) by the volume factor at fixed noise costs \(O(B^3 q^8\beta^{-2-1/512})\), CHECK:417–436. This fails to give the requested limit. The following estimates address fixed noise. They are my written proofs, pending the separate check.


## 2. How to discard directions without a factor \(n^3\)

**PROVED — transfer and observation lemma.** Write \(\mu\) for the common law of \(X,Y\), and \(f=dP_{XY}/d(\mu\otimes\mu)\). Given \(Y=y\) use the heat experiment with an extra independent Haar gauge at every site of the row, and call its density \(k(y,z)=k_\tau^G(y,z)\). This gives exactly the required law of \(X,Z\), by a change of variables in the Wilson integral, including the adjacent temporal links. We will use \(Y\) before the extra gauges as a latent variable. Define
\[
 \begin{split}
 p(z)&=\int k(y,z)\,d\mu(y),\quad \nu_z(dy)=k(y,z)\,d\mu(y)/p(z),
 \qquad m_x(z)=\nu_z f(x,\cdot),\\
 s(y,z)&=\nabla_z\log k(y,z),\qquad
 C_\tau(z)=q^{-8}\operatorname{Cov}_{\nu_z}(s,s),\qquad q=e^{-3\tau}.
 \end{split}                                                     \tag{1}
\]
Use left-invariant orthonormal frames on each round group. The notation \(\nu_z g\) means integration in \(y\). All these objects are on a single original \(B\)-torus. In particular \(C_\tau\) uses only the law of **one** row and the channel.

For any measurable orthogonal projection \(P=P(\tau,z)\) on the score coordinates define
\[
 \begin{split}
 h_{xx'}&=\int p(z)\sqrt{m_x(z)m_{x'}(z)}\,dz,\\
 J_P(\tau)&=\frac{1}{2A(\tau)}
 \int d\mu(x)d\mu(x')\,h_{xx'}
 \int p(z)\sqrt{m_x(z)m_{x'}(z)}
 \left|P(\tau,z)\nabla_z\log\frac{m_x(z)}{m_{x'}(z)}\right|^2\,dz .
 \end{split}                                                     \tag{2}
\]
Here \(dz\) denotes product probability Haar. Then \(0\le J_P\), \(J=J_P+J_{1-P}\). Indeed \(A=\int h_{xx'}^2\,d\mu(x)d\mu(x')\) and the two gradients in the checked heat identity (PLAN:405–412, CHECK:354–360) give identical terms after integrating out the other reading. Orthogonality splits their squared norms. This does not differentiate a projection.

For any \(a>0\) let
\[
 b_P=\int_a^\infty q^8\,\mathbb E_z\|P C_\tau(z)P\|_{\rm op}\,d\tau .
\]
For \(0<u<1\) one has
\[
 \boxed{\displaystyle
 \int_a^\infty J_P(\tau)\,d\tau
 \le C e^{D_B}\left[(1+M(B/4)^{4/3})\sqrt u+u^{-9/2} b_P\right].}   \tag{3}
\]
Numerical constants denoted \(C\) may increase. In particular on a fixed physical torus, \(b_P=o(1)\) pays this entire part of the affinity cost. All parameters can be left in the order first refine, then \(u\downarrow0\) at fixed \(L,t\).

*Proof.* First the required tail estimate is
\[
       \int f^{4/3}\,d\mu\,d\mu\le M(B/4)^{8/3}.                  \tag{4}
\]
Take the real spectral expansion of \(T^{B/2}/\sqrt{\operatorname{Tr}T^B}\) with coefficients \(c_i=(\lambda_i/\lambda_1)^{B/2}/\sqrt{M(B)}\) for positive eigenvalues and Haar-orthonormal eigenfunctions \(\phi_i\). Its kernel is the square root of the joint Haar density by the identical arcs. Thus the marginal density is \(w=\sum_i c_i^2\phi_i^2\), and \(\sqrt f=\sum_i c_i\psi_i\otimes\psi_i\) in \(L^2(\mu\otimes\mu)\), \(\psi_i=\phi_i/\sqrt w\). The bound \(|\psi_i|\le1/c_i\) and unit \(L^2(\mu)\) norm give \(\|\psi_i\|_{8/3}\le c_i^{-1/4}\). The sum of tensor norms including coefficients is at most \(\sum_i c_i^{1/2}\le M(B/4)\). This proves (4), by absolute convergence in that norm. The normalized trace at the shorter time is used only at fixed geometry.

Since \(h_{xx'}\le1,\ \int\sqrt{m_{x'}(z)}\,d\mu(x')\le1\) and \(A(\tau)\ge e^{-D_B}\), (2) gives
\[
 J_P(\tau)\le 2e^{D_B}\int d\mu(x)\int p\,m_x^{-3/2}|P\nabla m_x|^2 .
                                                                    \tag{5}
\]
The singular power in (5) matters. For fixed \(x\), let \(g(y)\ge0\) be bounded and independent of heat time, and put \(v=\nu_z g\). Both \(p\) and \(pv\) solve the heat equation in \(z\). Direct differentiation and integration by parts on the product of spheres give
\[
 \frac{d}{d\tau}\int p\,\Phi(v)=-\int p\,\Phi''(v)|\nabla v|^2.
                                                                    \tag{6}
\]
In fact \(\partial_\tau v=\Delta v+2\nabla\log p\cdot\nabla v\), and the terms in \(\nabla p\) cancel. For \(g=0\) almost surely use zero for the gradient cost. Otherwise \(v>0\) at positive times. With \(\Phi(v)=4\sqrt v\), the time integral of the right side from \(a\) on is at most \(4\sqrt{\mu g}\) by Jensen. With \(\Phi(v)=4\sqrt v-2v/\sqrt u\) for \(v\le u\) and constant \(2\sqrt u\) above, the same integral bounds the cost restricted to \(v<u\) by \(2\sqrt u\). The derivative is continuous at the join. The formula follows by smoothing there or the chain rule for a locally Lipschitz first derivative, with gradient zero almost everywhere on a level set.

Split \(f(x,y)=g(y)+r(y)\) by \(g=\min(f(x,\cdot),R)\), \(R=u^{-3}\). At each finite lattice the densities used here are bounded, by positivity and continuity on compact spaces. In (5) split the two gradients at cost two. In the term for \(r\), use \(m_x\ge\nu_z r\) and (6), then integrate over \(x\). This costs, apart from the displayed common constants,
\[
 4\left(\int r\,d\mu\,d\mu\right)^{1/2}
      \le 4 R^{-1/6}M(B/4)^{4/3}.
\]
In the term for \(g\), \(v<u\) costs \(2\sqrt u\) by the second use of (6). On \(v\ge u\), differentiation of (1) gives \(\nabla v=\operatorname{Cov}_{\nu_z}(g,s)\). Testing against a unit vector after projection and applying scalar Cauchy–Schwarz gives
\[
 |P\nabla v|^2\le q^8\|PC_\tau P\|_{\rm op}\,\nu_z(g^2).
\]
At every \(z\), \(\int\nu_z(g^2)d\mu(x)\le R\), since \(g^2\le R f\) and \(\int f(x,y)d\mu(x)=1\). Pay \(u^{-3/2}\) for the denominator. This proves (3). In particular bad likelihood ratios need no dimension-dependent gradient bound. \(\square\)

**PROVED — useful variant.** Equation (3) also holds with
\[
 b_P=\int_a^\infty q^8\,\mathbb E_z\|C_\tau(z)\|_{\rm op}\,d\tau
\]
when \(P\) is the identity. A much weaker requirement is available when there is a large part of \(C_\tau\) supported on a small subspace. Taking \(P\) to annihilate just that subspace pays all other directions. No claim is made that small rank *alone* pays the omitted directions.


## 3. Filling a shell at cost proportional to its radius times its energy

**PROVED — lattice extension.** Let \(Q_R=[-R,R]^4\cap\mathbb Z^4\), with its cells, and take arbitrary \(SU(2)\) links on its boundary subcomplex. Let \(E_\partial=\sum_{p\subset\partial Q_R}H_p\). There are numerical \(c>0,C<\infty,R_0\) such that
\[
 R E_\partial\le c,\quad R\ge R_0
 \quad\Longrightarrow\quad
 \exists\text{ an extension to }Q_R,\qquad
                      \sum_{p\subset Q_R}H_p\le C R E_\partial .    \tag{7}
\]
No gauge is prescribed in the interior. Here is a discrete proof, including control across the ridges of the shell. All \(\ell^p\) norms on cells below use counting measure. Additive differences and curls are denoted by \(d\).

### 3.1. A three-dimensional box

**PROVED.** On a three-dimensional lattice cuboid with interval lengths between \(l\) and \(2l\), every real vector edge array \(A\) admits a vertex potential \(h\) with
\[
                    \|A-dh\|_4\le C l^{1/4}\|dA\|_2 .             \tag{8}
\]
Reflect the box evenly as a cochain, pulling back by coordinate folding from the periodic box of doubled lengths. Edge signs reverse in the reflected direction. The mean of each component is zero and the curl extends by the same pullback with bounded multiplicity. At frequency \(k\ne0\) subtract the projection on the line spanned by the gradient symbol \(z=(e^{ik_j}-1)_j\), which is a gradient. The residual coefficient is bounded by \(|\widehat{dA}|/|z|\), from the exterior product by \(z\). Use normalized Fourier coefficients. The \(\ell^4\) norm in frequency of \(|z|^{-1}\) off zero is at most \(Cl\), by comparison with \(l/|m|\) on the centered integer frequencies and summation in three dimensions. Hölder bounds the \(\ell^{4/3}\) norm of the residual coefficients by \(Cl\) times the curl norm in probability \(L^2\). Fourier synthesis to probability \(L^4\) has norm at most one (also by Parseval on the square and Young's convolution inequality). Converting both norms to counting measure and restricting gives (8). All vector dimensions here are fixed.

We also use
\[
                   \operatorname{osc} h\le Cl^{1/4}\|dh\|_4        \tag{9}
\]
for Euclidean-valued functions. For one vertex average on nested cubes about it intersected with the cuboid, from radius zero up to the whole cuboid by doubling the radius from one. On each such rectangle of scale \(r\) the average deviation from its mean is at most \(C r\) times the average absolute edge difference there. Indeed average the paths between all ordered vertex pairs which change the three coordinates in order. For each direction the other coordinates on a segment are independent uniform coordinates, and summing its differences over the entire coordinate line gives the asserted bound. Successive averages differ by at most a constant times this deviation on the larger rectangle by volume comparability, hence by \(C r^{1/4}\|dh\|_4\). Sum the geometric series from either vertex.

**PROVED.** For a group connection on such a box with plaquette energy \(E\) and \(l E\) sufficiently small, there is a vertex gauge with links \(V\) satisfying
\[
                         X=\|1-V\|_4\le C l^{1/4}\sqrt E .          \tag{10}
\]
Minimize \(X^4\) over all vertex gauges by compactness. Write \(A_e=\operatorname{Im} V_e\). Differentiating at each vertex by an imaginary quaternion gives
\(\langle |1-V|^2 A,dh\rangle=0\) for every imaginary-valued \(h\). The endpoint contributions have opposite signs by cyclicity of the scalar part. If \(X\le1\), then \(|A_e|^2=|1-V_e|^2(1-|1-V_e|^2/4)\), so (8) implies
\[
 c_1 X^4\le\langle |1-V|^2 A,A-dh\rangle
 \le C X^3 l^{1/4}\|dA\|_2,\qquad
 \|dA\|_2\le C(\sqrt E+X^2).
\]
The last inequality follows by expanding a plaquette to first order in \(V-1\) with the imaginary part of an inverse negated. The remainder on each plaquette is bounded by \(C\sum_{e\in\partial p}|1-V_e|^2\). Hence if \(l^{1/4}X\) is below an absolute threshold the quadratic term can be absorbed.

To justify that branch, grow the target cuboid from one unit cube, keeping aspect at most two by growing the shorter sides first up to the shortest final length, then finishing the others. Use the final \(l,E\) on the right throughout. For a unit cube a tree gauge bounds \(X\) by \(C\sqrt E\), since the finitely long coordinate loops are filled by sorting steps. Suppose the preceding minimum is at most \(K l^{1/4}\sqrt E\) for \(K\) fixed above the absorbed constant and the initial constant. Extend its gauge by making the new normal links identity. Each new tangential link differs from the one below by a plaquette chord. Thus the trial norm is at most \(2K l^{1/4}\sqrt E+C\sqrt E\) by the triangle inequality and \(\ell^4\le\ell^2\) for the extra chords. The new minimum times \(l^{1/4}\) is therefore below the absorption threshold if \(lE\) is sufficiently small, chosen **after** \(K\). Applying the preceding estimate with the current side lengths restores the original \(K\). This proves (10) without an assumed continuous choice of minimizing gauges.


### 3.2. The whole three-dimensional boundary

**PROVED.** With the hypotheses of (7) we can gauge the boundary so that
\[
                   \|1-V\|_{4,\partial}\le C R^{1/4}\sqrt{E_\partial}.
                                                                    \tag{11}
\]
We detail the geometry. In any fixed bounded neighborhood on the boundary, a loop of bounded length can be filled with a bounded number of boundary plaquettes, uniformly for \(R\) large. Intersect a slightly larger coordinate box with the boundary. It sees at most one end of each coordinate. Push the coordinates that can reach an end successively to that end, then contract remaining intervals. Each push keeps every boundary vertex on the boundary, since a coordinate already at its end stays there. The consecutive paths differ by elementary strips, with backtracks allowed. This gives the assertion. It also shows that any two nearby vertices at bounded distance are joined by a bounded boundary path in such an enlargement.

Here and below a fixed number of layers of margin can be used on any chart. Divide each coordinate interval of \(Q_R\) into \(K\) intervals of lengths \(s\) or \(s+1\), \(s=\lfloor 2R/K\rfloor\), with \(K\) a sufficiently large **fixed** integer. Use the vertices of this coarse boundary as chart centers \(c\). Around each take the following coordinates, in the maximum metric. The active axes are those within \(100s\) of an end at \(c\), with signed coordinates \(v_i\) increasing toward that end. Choose an active \(i_0\) at its end at \(c\). Use the differences \(v_i-v_{i_0}\) for the other active axes and the actual remaining coordinates. Given the differences, restore the active coordinates by subtracting the maximum of the differences (including zero) from \(R\) to obtain \(v_{i_0}\), then adding the differences. These maps on vertices are inverse, integral and Lipschitz with constant at most two on the chart. In fact the coordinate cube of radius \(40s\) about the image of \(c\) stays on the boundary with no inactive end reached, and no opposite active end reached for \(K\) large. Every boundary point within \(10s\) of \(c\) belongs to its image with spare room. This works also at corners.

Pull back the connection to the coordinate cube by choosing bounded boundary paths for its unit edges, using the reversed path for the reverse edge. The preceding filling shows that the pulled-back energy is at most \(C E_\partial\). Indeed each image plaquette has chord bounded by a sum of a bounded number of nearby plaquette chords, by bi-invariance, and multiplicities are bounded by the coordinate Lipschitz bounds in both directions. Apply (10). Pushing its gauge back yields a gauge \(g_c\) on the neighborhood of radius \(10s\), with the bound (11) there. To see this on actual edges, take a bounded coordinate path between their preimages. Close its image with the actual edge. The difference of transports costs a bounded sum of boundary plaquette chords again, with bounded multiplicities. Their \(\ell^4\) cost is at most their \(\ell^2\) cost \(C\sqrt{E_\partial}\).

Use the convention \(V^c_{ij}=g_c(i)U_{ij}g_c(j)^{-1}\). For two centers in one coarse cell, the transition \(g_c g_d^{-1}\) changes on an edge by at most \(|1-V^c|+|1-V^d|\). Its variation is \(O(\sqrt{R E_\partial})\) between all points of that cell, including the two centers. Here are precise margins for (9). Use the coordinate cube of radius \(3s\) at \(c\) for the transition. Its image lies within \(6s\) of \(c\) and within \(6s+s+1\) of \(d\), so bounded paths stay in both neighborhoods for large \(s\). It contains the full cell since \(2(s+1)\le3s\). Pull back differences by those paths with bounded multiplicity, and apply (9) and the local bound (11). The same estimate covers an extra unit of distance about the cell, for \(s\) sufficiently large.

For each oriented coarse edge choose the transition at an endpoint, using the inverse on reversal. The product around any coarse square differs from identity by \(O(\sqrt{R E_\partial})\), by moving evaluations to one common vertex. The coarse boundary graph with its squares has trivial fundamental group. Indeed the full cubical boundary is homeomorphic by radial projection to \(S^3\), and the attached three-cells do not affect the fundamental group, by van Kampen. Thus the finitely many fundamental loops for a fixed spanning tree are products of finitely many conjugated square boundaries. Their lengths in this presentation depend only on \(K\). Adjust \(g_c\) by a constant left multiplier at each center along this tree so the chosen tree transitions become identity. Every adjusted transition on a coarse edge is now within \(C\sqrt{R E_\partial}\) of identity. On a cell the same estimate compares any two of its vertex gauges at any common point of the cell or its unit enlargement, by using coarse edges of the cell.

Use the multilinear hat weights of the coarse grid on the boundary, nonnegative with sum one. At a vertex take the normalized quaternion sum of the adjusted gauges with these weights. All contributing gauges are within \(C\sqrt{R E_\partial}\) of each other, so the norm before normalization is at least \(1/2\) for the smallness in (7). On each fine boundary edge both sets of weights are supported at vertices of a common coarse cell, with changes at most \(C/s\). Compare the sum at the first vertex times the actual link to the sum at the second vertex. Changes in gauges with fixed weights cost the local gauged chords. The weight changes sum to zero, so they cost at most \(C\sqrt{R E_\partial}/s\) per edge by the transition comparison. Normalization is Lipschitz here and commutes with unit quaternion multiplication. There are \(O(R^3)\) edges and \(s\asymp R\). The \(\ell^4\) cost of the weight changes is \(O(R^{1/4}\sqrt{E_\partial})\). Adding the finitely many chart bounds proves (11).

### 3.3. Extension to the inside

**PROVED.** First pull this gauged connection into the collar \(|x|_\infty\ge R/2\) by \(x\mapsto R x/|x|_\infty\), rounding to nearest boundary vertices, exactly the identity on the boundary. Resolve every edge by a bounded boundary path, choosing the edge itself on the boundary. This map is uniformly Lipschitz up to rounding. Each boundary vertex has \(O(R)\) preimages even allowing a bounded tolerance, by counting separately at each integer radius. By the same small-loop filling, the pulled connection \(W\) satisfies
\[
 \sum H_p(W)\le C R E_\partial,\qquad
 \sum |1-W_e|^4\le C R^2 E_\partial^2,\qquad
 \sum |1-W_e|^2\le C R^3 E_\partial .
\]
The middle estimate uses (11), the last uses Cauchy–Schwarz. In particular all links are in a fixed small exponential chart since \(R E_\partial\) is small. Set \(A_e=\log W_e\). Use links \(\exp(\chi_e A_e)\) with a scalar cutoff on edge midpoints equal to one on the boundary and zero for radii at most \(3R/4\), Lipschitz \(C/R\), and identity elsewhere inside. A new plaquette chord is bounded by
\[
 C\left(|1-W_{\partial p}|+\sum_{e\in\partial p}|A_e|^2
                    +R^{-1}\sum_{e\in\partial p}|A_e|\right)
\]
by the linear term in the product, first with the cutoff frozen and then with its differences included. All nonzero stencils are inside the collar. Squaring and summing costs \(C(R E_\partial+R^2 E_\partial^2)\). Undo the boundary gauge, extending the vertex multipliers arbitrarily inside. This proves (7). The construction is used to lower bound an integral with the original boundary, without imposing a boundary law. \(\square\)


## 4. Uniform conditional control at all candidate locations

**PROVED — simultaneous energy bound.** For any set of plaquettes \(\mathcal P\) on the homogeneous Wilson torus at large \(\beta\),
\[
       \mathbb E\exp\left(\frac{\beta}{8}\sum_{\mathcal P} H_p\right)
                         \le C^{|\mathcal P|}.                     \tag{12}
\]
Assign each plaquette to one of its two directions, giving at most four sets. In a single such set choose the assigned direction as time. Halving precisely those electric couplings in layer \(i\) gives a positive layer operator \(T_i\le C^{k_i}T\) for \(k_i\) selected faces there. This is the one-link normalized electric convolution order plus the bounded scalar integral ratio, PLAN:305, CHECK:277–283. Tensor over all spatial edges, compress by the common gauge projection and multiply on both sides by the unchanged spatial half-weights. These operations preserve the order. For a time circumference \(N'\), the trace of the product of the \(T_i\) is at most \(\prod_i\|T_i\|_{S_{N'}}\) by trace Hölder. The eigenvalue min-max principle bounds each factor by \(C^{k_i}(\operatorname{Tr}T^{N'})^{1/N'}\). This proves (12) with \(1/2\) for that set, with no commutation of the layer operators required. Ordinary four-factor Hölder proves (12). These are estimates of expectations in the unmodified measure.

**PROVED — conditional estimate.** Fix an absolute \(a>0\) large enough for the small-\(q\) gauge expansion of CHECK:323–338, with room to decrease \(q\) by increasing \(a\). We take \(\tau\ge a\). Let \(\mathcal D\) contain the heat readings of any subset of the second row, optionally also the exact opposite row. Here and below this means the sigma field generated by just the specified data. Either the usual experiment or that with extra gauges may be used. Write \(E_r(v)\) for the total energy \(\sum H_p\) in the closed four-dimensional cube \(Q_r+v\), including the boundary. There are absolute \(\epsilon>0,\ C<\infty\) on the matched family such that, for
\[
             R=\lfloor\beta^{1/8}\rfloor,\qquad m=\lfloor\sqrt R\rfloor,
\]
\[
       \boxed{\displaystyle
       \mathbb E\max_{v\text{ in second row}}
                  \mathbb E[E_m(v)\mid\mathcal D]\le C\beta^{-\epsilon}.}   \tag{13}
\]
The estimate is eventual at each fixed physical geometry and uniform in the heat time in this range. We use the maximum *inside* the outer expectation. The statement does not place an almost sure smoothness restriction on the true configurations or a uniform restriction on the values of the readings.

*Proof.* The same proof works if \(\log(n^3B)\le C_*\beta\) with a fixed \(C_*\), the periods exceed \(10R\), and the optional exact pins avoid all the cubes. Fix that \(C_*\) for the matched tail. From (12) and \(R^4=O(\sqrt\beta)\), a sufficiently large constant \(K\) gives
\[
 \mathbb E W\le e^{-c_2\beta},\qquad
 W=\max_v\mathbb E[E_R(v){\bf1}_{E_R(v)>K}\mid\mathcal D].            \tag{14}
\]
Indeed sum the expectations over the at most \(n^3\) centers, bound \(E_R\le C R^4\), and pay \(C^{C R^4}e^{-\beta K/8}\) per center. \(K\) stays fixed.

Consider a single radius \(m<r\le R\) and center. Hold the exterior and boundary links fixed as well as \(\mathcal D\), varying all edges of the cube except those lying in its boundary. No exterior plaquette contains such a varied edge. Put \(e_r=\sum_{p\subset\partial Q_r}H_p\) at this center. If \(r e_r\le c\) in (7), under this conditioning
\[
                 \mathbb E[E_{r-1}\mid\text{exterior, boundary},\mathcal D]
                     \le C r e_r+C r^4\log\beta/\beta .            \tag{15}
\]
For the denominator integrate over chords at most \(1/\beta\) from the extension (7) at every free edge. Haar mass is at least \((c'\beta^{-3})^{C r^4}\), by the sphere volume element. The energy there is at most \(C r e_r+C r^4/\beta\) by the triangle inequality and bounded incidence. The ratio of the largest and smallest likelihood as the free links vary is at most \(\exp(C r^3)\), since each changed heat factor is bounded above and below by positive absolute constants and there are at most \(C r^3\) such factors. The same ratio holds after integrating the extra gauges by comparing at the same gauge. Exact pins are exterior. Thus the conditional tail for \(E_r\ge C r e_r+s\) is bounded by \(\min(1,\exp(C r^4\log\beta-\beta s))\). Its integral proves (15). The extension only supplies the value of a lower bound, so no measurable choice of minimizing gauges is needed.

On \(r e_r>c\) we have \(E_{r-1}\le(K/c) r e_r\) whenever \(E_R\le K\). The remaining cost in conditional mean is at most \(W\). Use (15) on the small-boundary event without further conditioning on \(E_R\). With \(F_r=\mathbb E[E_r\mid\mathcal D]\), the deterministic inclusion \(e_r\le E_r-E_{r-1}\) now gives
\[
 F_{r-1}\le C_0 r(F_r-F_{r-1})+b,\qquad
 b=C R^4\log\beta/\beta+W,\qquad F_R\le K+W .
\]
Take \(C_0\ge1\) fixed, absorbing the \(K/c\) cost. Subtract \(b\) on both sides after solving for \(F_{r-1}\). Iteration yields
\[
 F_m\le b+(K+W)\prod_{r=m+1}^R\frac{C_0 r}{1+C_0r}
      \le b+(K+W)\left(\frac{m+1}{R+1}\right)^{1/(1+C_0)} .
\]
The last inequality follows by \(\log(1-x)\le-x\) and the harmonic sum bound by an integral. It holds simultaneously at all centers with the same \(W\). Taking expectations proves (13), for instance with \(\epsilon=1/[16(1+C_0)]\). \(\square\)

**PROVED — scope of this input.** This is a uniform local statement about predictions, even when the location is selected using the full display, with or without \(X\). No conditional independence between distinct cubes was used. Replacing the maximum of conditional means by a maximum of actual energies would invalidate the argument at (15).


**PROVED — stronger tail form of (13).** There is a fixed \(C_1\) such that
\[
 \mathbb E\max_v
 \Pr(E_m(v)>C_1\beta^{-\epsilon}\mid\mathcal D)
                \le C e^{-c_3\sqrt\beta}.                          \tag{16}
\]
For clarity, in the proof of (15) use the conditional tail there at \(s=C'R^4\log\beta/\beta\), \(C'\) sufficiently large. At one center the probability given \(\mathcal D\) that **any** of the small-boundary implications \(E_{r-1}\le C r e_r+s\) fails is at most \(R\exp(-cR^4\log\beta)\), by conditioning separately at each radius. This bound is uniform over the choice of the center. The conditional probability of \(E_R>K\) is at most \(W/K\). Outside these exceptions iterate the very same inequalities pathwise with \(F_r\) replaced by \(E_r\) and \(b=s\). Now take the maximum of the conditional probabilities, then its expectation, using (14). This proves (16). In particular it works for a polynomial number of sites around each possible center inside that maximum, by the union bound. Applying a union bound to the first error over the entire physical row would be unjustified.

## 5. Many strips at once

**PROVED — Gaussian estimate with an exact Wilson kernel.** This part buys a scale beyond the raw single-plaquette variance. Select any coordinate as time, of period \(N'\). Choose an arc of \(l\le N'/2\) layers. In temporal gauge on that arc let \(x_i\) be the full transverse row, in extrinsic real quaternion coordinates. For arbitrary deterministic real row vectors \(\theta_i\),
\[
 \mathbb E\exp\left\{\sum_{i=0}^{l-1}\theta_i\cdot(x_{i+1}-x_i)\right\}
 \le \frac{M(N'-l)}{M(N')}
          \exp\left\{\frac{1}{2\beta}\sum_i|\theta_i|^2\right\}.     \tag{17}
\]
Here \(M\) uses this choice of time. At fixed physical geometry with all lengths greater than \(4Q\) the prefactor is bounded independently of the mesh by (542). The fixed lower threshold on \(L\) is immaterial for the spatial limit.

*Proof.* Without gauge projection the step is \(T_0=M_s C M_s\) where \(M_s\) multiplies by the spatial half-weight, and \(C(x,y)\) is a scalar times \(e^{\beta x\cdot y}\). The scalar is independent of both arguments. This kernel is positive semidefinite, for example by the Gaussian representation below. It commutes with simultaneous vertex gauges. Its top norm after the two multiplications equals \(\|T\|\). Indeed a maximizing eigenfunction of the compact positive operator can be replaced by its absolute value by kernel positivity, and the gauge average of a nonzero nonnegative eigenfunction is nonzero at the same eigenvalue. Projection gives the physical step.

For the step twisted by \(e^{\theta\cdot(y-x)}\) the operator norm is at most \(e^{|\theta|^2/(2\beta)}\|T\|\). To verify this, with \(g\) a standard real Gaussian vector of the row dimension use
\[
 C(x,y)=c_\beta\,\mathbb E_g e^{\sqrt\beta\,g\cdot x+\sqrt\beta\,g\cdot y}.
\]
The squared norms of \(x,y\) are constant. In the two factors of this Gram representation insert respectively
\[
       e^{-\theta\cdot x+\theta\cdot g/(2\sqrt\beta)},\qquad
       e^{ \theta\cdot y-\theta\cdot g/(2\sqrt\beta)} .
\]
Their product is the twist. In the Gram kernel of either factor with itself, the Gaussian shift cancels the two endpoint terms and leaves exactly \(e^{|\theta|^2/(2\beta)}C\). This holds also with the half-weights on the two arguments. Taking the product of the norms of the two maps proves the claim. In temporal gauge the arc has successive unprojected steps and the complement has physical kernel \(T^{N'-l}\). This follows by transporting each new row by the temporal links on the arc, retaining the unaltered closing gauge integrations. Take the trace against that complement, use its trace norm and divide by \(\operatorname{Tr}T^{N'}\). This proves (17). No commutativity of successive twists was needed. \(\square\)

**PROVED — a sparse set of failures.** Use
\[
       r=\lfloor\beta^{1/64}\rfloor,\qquad
       \alpha=1/32,\qquad \delta=1/256,\qquad
       w=\lfloor\beta^{(2+\delta)/3}\rfloor .                       \tag{18}
\]
The exponents leave slack. In every following maximum let \(W_0\) range over **all translates** of a spatial cube of side \(C_w w\), with \(C_w\) any fixed constant. Edge membership uses the starting vertex. At each spatial edge \(e\) of the second row take a four-dimensional cube of radius \(r\) at its start. Call that edge bad on the true input if in its cube some width-one coordinate strip of length \(j\le 2r\) (including a single face) has
\[
                        \sqrt\beta\,|1-U_{\rm strip}|>\sqrt j\, r^\alpha .
                                                                    \tag{19}
\]
Use either long orientation and all choices of axes. In particular the event is gauge invariant. Except on an event of probability \(O_{L,t}(e^{-c\beta})\), every \(W_0\) contains at most \(C\beta r^4\) bad edges.

Indeed, for a fixed coordinate as time the strip chord is the length of the difference of the transverse unit link at the ends in temporal gauge. For \(k\) strips disjoint in their elementary electric plaquettes inside one half-period arc, take in (17) linear combinations of their differences divided by \(\sqrt{j/\beta}\). The squared coefficient cost in the exponent is exactly one half the sum of the squared testing coefficients, by disjointness. If all differences exceed \(r^\alpha\) in these units, choose a signed real component of each exceeding \(r^\alpha/2\). Summing over these choices and using the exponential bound with parameter \(r^\alpha/2\) on each selected component gives probability at most
\[
                C(L,t) 8^k\exp(-k r^{2\alpha}/8).                  \tag{20}
\]
In each window, including the box enlargements, the candidate strips lie in a suitable half-period arc in any chosen direction. Their number is polynomial in \(\beta\), with exponent fixed. If there are more than \(C\beta r^4\) bad edges, greedily retain disjoint closed boxes, discarding \(O(r^4)\) centers per choice including all orientations. From each retained box select a failed strip. By pigeonhole at least \(\lceil\beta\rceil\) of them have the same longitudinal direction if \(C\) is large enough. Apply (20) with this \(k\), summing over choices and over the \(n^3\) possible window origins. The log loss is \(O(\beta\log\beta)\), dominated by \(c\beta r^{2\alpha}\). The prefactor in (20) occurs just once. This establishes the claim.


**PROVED — cost of bad locations in a window.** Let \(\mathcal W\) be any of the above windows enlarged by \(O(r)\) in four dimensions. For any \(\mathcal D\) from §4 and a sufficiently large fixed \(D\), put \(h_*=D\log\beta/\beta\). Then
\[
 \mathbb E\max_{\mathcal W}\mathbb E\left[
       \sum_{p\subset\mathcal W} H_p^2{\bf1}_{H_p>h_*}
                         \ \middle|\ \mathcal D\right]\le C\beta^{-\epsilon}.
                                                                    \tag{21}
\]
To see this first bound the sum with \(H_p\) in place of \(H_p^2\) by a constant \(K_1\), simultaneously in all windows outside probability \(e^{-c\beta}\). For a subset of \(k\) large terms with sum exceeding \(K_1\), (12) gives the bound \(C^k e^{-\beta(K_1+k h_*)/16}\), since the sum exceeds the maximum of \(K_1,k h_*\). There are at most a fixed power of \(\beta\) to the \(k\) choices per window. Choose \(D\) to sum the geometric series and \(K_1\) to pay for all origins. On this event's complement of high probability, bound the squared sum in (21) by \(K_1\) times the largest face energy there. All such faces have time within \(O(r)\) of the second row, hence are inside a cube of radius \(m\) from (13) at the corresponding spatial point. Apply (16) with a polynomial union bound inside each window. The other exceptions cost at most a polynomial times their probabilities, using the common exceptional event for the first-moment bound. This proves (21).

We also have
\[
 \mathbb E\max_{W_0}\mathbb E\left[
     \sum_{e\in W_0}{\bf1}_{e\ {\rm bad}}
             \big((H_e^{\rm loc})^2+\beta^{-2}\big)
             \ \middle|\ \mathcal D\right]
       \le C (\log\beta)^C\left(\beta^{-\epsilon}+\beta^{-1}r^4\right),        \tag{22}
\]
where \(H_e^{\rm loc}\) is the maximum only within radius \(C'\log\beta\) of \(e\), for any fixed \(C'\). Indeed if it is at most \(h_*\), use the count following (19). Otherwise sum (21) with a polynomial in \(\log\beta\) for the multiplicity. For the exceptional count failure use its common event and the deterministic polynomial number in one window as before. The restriction of the energy maximum in (22) to the smaller neighborhood is important.


## 6. Conditional prediction on a small four-cube

**PROVED — score locality.** We may fix \(a\) once and for all so that \(q=e^{-3\tau}\) lies strictly inside the convergent regime below for every \(\tau\ge a\). For each of the three components at edge \(e\) write \(h_e=q^{-4}s_e\), suppressing the component index. We can use functions \(h_e^0\) of links and readings within radius \(C'\log\beta\) of \(e\) with
\[
 \begin{split}
  &|h_e-h_e^0|\le\beta^{-10},\qquad |h_e|+|h_e^0|\le C,\\
  &|h_e^0(y,z)-h_e^0({\bf1},z)|\le C(\log\beta)^C H_e^{\rm loc}.
 \end{split}                                                       \tag{23}
\]
Each \(h_e^0\) is gauge invariant in \(y\). To verify these claims take the ratio of the gauge integral with all links to that omitting \(e\), using the common auxiliary variable of PLAN:362–377, CHECK:323–338. Its log derivative in \(z_e\) at parameter one gives \(s_e\), as the denominator is independent of \(z_e\). In a fixed complex neighborhood of \(z_e\) as well as of \(y\), the small-\(q\) bound on the heat density minus one remains \(Cq\) by the radial series in PLAN:355–360. The same vertex-deletion induction works on \(|u|\le c/q\) in the auxiliary parameter, since it uses only that bound and bounded degree. For precision, deleting the same endpoint in numerator and denominator leaves identical graphs, and both deletion ratios differ from one by at most \(1/2\). Thus each has a bounded analytic log via the series at one. Their difference supplies a bounded log for the edge ratio. The monomial connectedness argument and the zeros through degree three pass to that log by multiplication of coefficients. Cauchy estimates in \(z_e\), and up to three real exponential-coordinate derivatives in any fixed tuple of input links, bound the degree-\(j\) coefficient after division by \(q^4\) by \(C c^{-4}(q/c)^{j-4}\), \(j\ge4\). Choose \(a\) so that \(q/c\le1/2\) and the one-link heat bounds of §4 hold. Truncate at a sufficiently large fixed multiple of \(\log\beta\). Use a spatial coordinate tree on a cube containing the resulting support. Each link in this gauge has chord at most \(C(\log\beta)^C\sqrt{H_e^{\rm loc}}\) by plaquette swaps. The linear term at the identity vanishes by common conjugation, since the imaginary representation has no fixed vector. Taylor to second order, or boundedness if the chart fails, proves (23). Constants cover the polynomial number of coordinates in this cube. Enlarge \(C'\) once for the tree and its fillings.

**PROVED — local conditional estimate.** Realize the extra gauges as variables \(g\). Given \(z,g\), the Wilson density is multiplied by the product of one-link heat likelihoods at the specified gauges. In the cube of radius \(r\) from (18), let \(\mathcal B_e\) consist of \(z,g\) and the entire exterior including the boundary links, with all non-boundary cube links free. Put \(b_e=\mathbb E[h_e^0\mid\mathcal B_e]\). There is a deterministic function \(b_e^*(z)\) with
\[
 \begin{split}
  |b_e^*(z)-h_e^0({\bf1},z)|&\le C(\log\beta)^C/\beta ,\\
 |b_e-b_e^*(z)|&\le C(\log\beta)^C\left[
    \beta^{-1}r^{-1/4}
    +\mathbb E\!\left[{\bf1}_{e\ {\rm bad}}
              (H_e^{\rm loc}+\beta^{-1}r^{16})\mid\mathcal B_e\right]\right].
 \end{split}                                                       \tag{24}
\]
We give the details because an averaged error at one fixed position cannot simply be maximized over all positions.

Take a smooth cutoff \(\chi\) equal to the product over the strips in (19) of smooth functions of \(\beta|1-U_{\rm strip}|^2/(j r^{2\alpha})\), each one on \([0,1]\), zero on \([4,\infty)\), between zero and one. On the support of the cutoff or of a nonzero derivative all the bounds (19) with the inequality reversed and the threshold doubled hold. The derivative is supported on bad configurations. Write \(F_p=\sqrt\beta\,\operatorname{Im}V_{\partial p}\) with fixed face bases in a tree frame starting with a boundary tree extended to the box, as in CHECK:285–313. On the indicated support,
\[
  |F_p|\le C r^\alpha,\qquad
  |1-V_f|\le C r^{8+\alpha}/\sqrt\beta .                            \tag{25}
\]
For the second inequality the two tree paths and one edge have length \(O(r^4)\), and sorting coordinate steps costs \(O(r^8)\) plaquette swaps, all internal to the box. For the coordinate-ordered tree from the same root corner, denoted by a superscript \(c\), each such loop is composed of a bounded number of width-one strips by moving the extra edge successively past the later straight segments. Thus with \(A^c_f=\sqrt\beta\,\operatorname{Im}V^c_f\),
\[
 \|A^c\|_\infty\le C r^{1/2+\alpha},\qquad
 \|F-dA^c\|_\infty\le C r^{8+2\alpha}/\sqrt\beta .                  \tag{26}
\]
Indeed the coordinate curl error is bounded by \(C r^{1+2\alpha}/\sqrt\beta\) by product expansion. Changing frames conjugates each curvature by the loop of the two paths, of chord \(O(r^{8+\alpha}/\sqrt\beta)\). The common root frame is used for the color coordinates.

### 6.1. A compactly supported curl test

**PROVED.** For each face \(p\) in the logarithmic neighborhood in (23), there is a deterministic edge array \(v\) vanishing on the boundary and on the tree, with \(w_p=dv\) (a face array with distinguished index \(p\)), satisfying
\[
 \|v\|_\infty\le C r^8,\qquad \|w_p\|_1\le C r^2,\qquad
 |(w_p)_{p'}|\le C,\qquad
 |\langle w_p,F\rangle-F_p|\le C r^{-11/32}                       \tag{27}
\]
on the support just described. The final statement is componentwise.

Here is one construction. On the infinite lattice let \(d^*\) be the counting adjoint and \(\Delta_+=dd^*+d^*d\) on forms, using the appropriate degrees. With forward differences for \(d\), this is the scalar positive nearest-neighbor Laplacian on each component, by cancellation of mixed terms. Use
\[
     G=\int_0^{T_*}e^{-s\Delta_+}{\bf e}_p\,ds,\qquad T_*=r^{7/4}.
\]
Truncate \(G\) by retaining the entries within radius \(r/2\) of the center of the cube, giving \(G'\). Take \(v_0=d^*G'\), \(w_p=dv_0\). The truncation error in \(\ell^1\), also after any fixed number of differences, is \(O_M(r^{-M})\) for every fixed \(M\). Indeed the scalar heat is the displacement law of independent differences of two Poisson variables of mean \(s\) in each coordinate. Its exponential moment along a coordinate at \(\lambda\) is \(\exp(2s(\cosh\lambda-1))\). Use a small multiple of \(r/T_*\) for \(|\lambda|\), paying \(\exp(-c r^2/T_*)\) for displacement \(>r/3\), and integrate in \(s\). Clearly \(\|G'\|_1\le T_*\). The untruncated \(dd^*G\) has \(\ell^2\) norm at most one by Fourier transformation, since \(dd^*/\Delta_+\) is a projection at nonzero frequency and \(0\le1-e^{-T_*\Delta_+}\le1\). This proves both asserted bounds on \(w_p\).

For the last estimate in (27), replacing \(F\) by \(dA^c\) in the pairing costs at most \(C r^{10+2\alpha}/\sqrt\beta\) by (26). Extend \(A^c\) by zero. Pairing \(dd^*G\) with \(dA^c\) is the same as pairing \(\Delta_+G\) with it since \(d^2=0\). What is left from the unit face is \(e^{-T_*\Delta_+}{\bf e}_p\). Its adjoint curl has \(\ell^1\) norm \(O(T_*^{-1/2})\). For example the \(\ell^1\) distance of a Poisson law of mean \(s\) from its translate by one equals \(\mathbb E|1-N/s|\le s^{-1/2}\) by the ratio of successive masses. Convolution contracts this norm. Thus the heat remainder costs \(C r^{1/2+\alpha}T_*^{-1/2}\), giving (27) including the replacement at \(p\). Finally subtract the gradient of the potential obtained by integrating \(v_0\) on the rooted tree. The potential is constant on the boundary, and at most \(O(r^4)\) increments each bounded by \(C r^2\) are used. This proves the claimed lift. No property of an infinite-volume Wilson measure was used.


### 6.2. Integration by parts with the cutoff

**PROVED.** Vary the non-tree links in the boundary-first frame by left multiplication by \(\exp(t' v_f{\bf i}_a/\sqrt\beta)\) with a fixed unit imaginary basis element \({\bf i}_a\), and denote the derivative at zero by \(\partial\). Fix the tree links during differentiation. The Haar divergence is zero, also after integration over those tree links, since the change of frame of each remaining Haar variable is by translations with the tree fixed. On the support in (25),
\[
 \begin{split}
   \partial S &=\langle w_p,F^a\rangle+O(r^{20+2\alpha}/\sqrt\beta),\\
   \partial F_{p'}^b &={\bf1}_{a=b}(w_p)_{p'}+O(r^{16+\alpha}/\sqrt\beta),
       \qquad |\partial\log \mathcal L|\le C r^{12}/\sqrt\beta .
 \end{split}                                                       \tag{28}
\]
Here \(\mathcal L\) is the product of heat likelihoods with \(g\) fixed. For the first line cyclically move each insertion to the beginning of its plaquette. Its signed contribution is \(v_f\) times a curvature component rotated by at most four intervening links, so the error per face is \(O(r^{16+2\alpha}/\sqrt\beta)\). For the second line replace the four factors about the derivative by identity with (25). At most \(C r^4\) links move and the one-link log derivatives are bounded. All faces of the action touched by the variation lie inside the box.

For the cutoff derivative, at most \(C r^5\) strips can enter. For a single strip the derivative of the scaled chord is bounded in norm by \(C j r^8\), in the sense of the vector difference before taking the norm. On the transition of the cutoff the derivative of its factor is at most \(C\sqrt j\,r^{8-\alpha}\). Hence \(|F_{p'}^b\partial\chi|\le C r^{16}{\bf1}_{e\ {\rm bad}}\), with slack. Integrate the derivative of \(\chi F_{p'}^b e^{-S}\mathcal L\) conditional on \(\mathcal B_e\), using (27)–(28). This gives
\[
 \left|\mathbb E\!\left[\chi
 (F_p^aF_{p'}^b-{\bf1}_{a=b}(w_p)_{p'})\mid\mathcal B_e\right]\right|
 \le C r^{-1/4}+C r^{16}\Pr(e\ {\rm bad}\mid\mathcal B_e).         \tag{29}
\]
Indeed the error in (27) is multiplied by at most \(C r^\alpha\). In (28) even the largest error times \(r^\alpha\) is \(O(r^{20+3\alpha-32})\). The derivative of the cutoff is needed. Dropping that derivative or estimating a large lifted curvature on the entire bad set would change the cost.

**PROVED — completion of (24).** On the support of \(\chi\) the aggregate score of (23) has expansion
\[
 h_e^0=h_e^0({\bf1},z)+\beta^{-1}
            \sum_{p,p',a,b} c_{pp'ab}(z)F_p^aF_{p'}^b
             +O\big((\log\beta)^C\beta^{-1}r^{-1/4}\big),           \tag{30}
\]
with \(\sum |c|\le C(\log\beta)^C\). One way to see the expansion is to evaluate \(h_e^0\) in the **local spatial tree** of (23) starting from the boundary-first frame, keeping its local root fixed. For each local link the tree loop is a product of conjugated plaquettes with signs by step sorting, with a polynomial in \(\log\beta\) number of swaps and path lengths. Each conjugating path differs from one by at most \(C(\log\beta)^C r^{8+\alpha}/\sqrt\beta\) by (25). Each plaquette chord is at most \(C r^\alpha/\sqrt\beta\). Consequently the local link logarithm is its signed sum of the \(F_p/\sqrt\beta\) plus an error \(C(\log\beta)^C r^{8+2\alpha}/\beta\), using the quadratic Taylor error in a product and in the log at one. Each logarithm has size at most \(C(\log\beta)^C r^\alpha/\sqrt\beta\). Use the vanishing first derivative in (23), the second derivative and the third derivative remainder with the bounds proved there. The resulting error is at most \(C(\log\beta)^C r^{8+3\alpha}/\beta^{3/2}\), which suffices. This argument uses only a common choice of frame for the colors and evaluates a gauge-invariant function.

Define \(b_e^*(z)\) by the two main terms in (30), replacing the product by \({\bf1}_{a=b}(w_p)_{p'}\). On the cutoff use (29), and on \(1-\chi\) use (23) and the deterministic \(O((\log\beta)^C/\beta)\) shift of \(b_e^*\). This gives precisely (24). These conditional identities use the likelihood of the readings under the actual Wilson measure. In particular no uniform absolute continuity estimate for the entire posterior is being assumed. \(\square\)


## 7. A vanishing operator norm in every window

**PROVED — Wilson estimate at fixed signal.** With (1), (18) and \(W_0\) as in §5, let \(1_{W_0}\) keep all score components there. For some \(\eta>0\) independent of the physical geometry,
\[
 \boxed{\displaystyle
 \sup_{\tau\ge a}\mathbb E_z\max_{W_0}
      \|1_{W_0} C_\tau(z)1_{W_0}\|_{\rm op}
                         \le C(L,t)\beta^{-\eta}.}                 \tag{31}
\]
Here \(w^3\asymp\beta^{2+1/256}\). The bound controls arbitrary directions selected with the window and the readings. The operator on a whole window need not have small trace. We also obtain the decomposition below into a globally small operator and a covariance of predictions.

*Proof.* Take conditional covariances given \(z\) in the augmented experiment of §6. By construction the covariance of \(h=q^{-4}s\) is exactly \(C_\tau(z)\). Write
\[
                 h=d+b+u,\qquad d_e=h_e^0-b_e,\quad u_e=h_e-h_e^0 .
\]
The covariance of \(d\) is zero between centers farther apart than \(3r\). Indeed the conditional integral defining \(b_e\) uses only boundary data and the local gauges and readings, by factorization of the Wilson weight and the product likelihood given \(g\). At the stated distances \(d_f\) is \(\mathcal B_e\)-measurable, whereas \(\mathbb E[d_e\mid\mathcal B_e]=0\). Its diagonal entries are at most \(\mathbb E[(h_e^0-h_e^0({\bf1},z))^2\mid z]\) by conditional variance minimization. In a ball of radius \(4r\) about a second-row site \(v\), (23) and bounded multiplicity of the logarithmic neighborhoods bound their sum by
\[
           C(\log\beta)^C\mathbb E[E_m(v)\mid z] .
\]
Use \(H_p^2\le2H_p\) and \(4r+C'\log\beta<m\) eventually. A positive semidefinite matrix \(D\) of this range has operator norm at most the largest such local sum of diagonal entries. Indeed \(|D_{ij}|\le\sqrt{D_{ii}D_{jj}}\), and in the quadratic form bound each summand in absolute value by \((v_i^2D_{jj}+v_j^2D_{ii})/2\) on the range. Therefore
\[
          \mathbb E_z\|\operatorname{Cov}(d\mid z)\|_{\rm op}
                          \le C(\log\beta)^C\beta^{-\epsilon}.      \tag{32}
\]
This is a bound on the **full** matrix.

For \(b\) use (24), square by conditional Jensen, and take conditional expectation given \(z\), which is included in each \(\mathcal B_e\). Summing on the window, the exceptional term with \(H_e^{\rm loc}\) uses (22). The other exceptional term uses the count after (19), including its common exponential exception. This gives
\[
 \begin{split}
 &\mathbb E_z\max_{W_0}\sum_{e\in W_0}
                 \mathbb E[(b_e-b_e^*(z))^2\mid z]\\
 &\quad\le C(L,t)(\log\beta)^C
     \left(\beta^{2+\delta}\beta^{-2}r^{-1/2}
                  +\beta^{-\epsilon}+\beta^{-1}r^{36}\right).      \tag{33}
 \end{split}
\]
The last power pays \(r^{32}\) for the square of the cutoff derivative estimate and \(r^4\) for the count. The trace bound for \(u\) on this window is \(C\beta^{2+\delta-20}\). Now \(\delta<1/128\) and \(36<64\). Since the variance of a sum of three variables is at most three times the sum of their variances, (32)–(33) prove (31), for example with
\(\eta=\frac12\min(\epsilon,1/256)\), after absorbing logarithms. The same proof works for any fixed enlargement \(C_w\). \(\square\)

**PROVED — interpretation as a bound on the actual one-row density.** Partition the row into cubes of side comparable with \(w\). For the next assertion one can divide each circle into \(\lfloor n/w\rfloor\) nearly equal intervals and use the product boxes. A pair of boxes is near if their cyclic interval indices differ by at most one on every axis. For a matrix write \({\rm Far}\) for setting all near blocks to zero. With \(\mathcal H_\tau\) the Riemannian Hessian of \(\log p(z)\) on the product of round spheres, put
\[
         F_\tau(z)=q^{-8}{\rm Far}(\mathcal H_\tau).
\]
Then
\[
 \boxed{\displaystyle
  \sup_{\tau\ge a}\mathbb E_z\|C_\tau(z)-F_\tau(z)\|_{\rm op}
                   \le C(L,t)\beta^{-\eta}+C e^{-c w}.}             \tag{34}
\]


*Proof.* The operator norm of the near part of \(C_\tau\) is at most a fixed multiple of the largest compression in (31), since a near pair fits in one enlarged window, and each box has boundedly many neighbors. Use Cauchy–Schwarz on the vector of block norms. Differentiating the gauge-averaged mixture gives
\[
       \mathcal H_\tau
        =\mathbb E[\nabla_z^2\log k(Y,z)\mid z]+q^8 C_\tau(z).
\]
For distinct links at graph distance \(d\) the mixed derivative of \(\log k\) uses only degrees \(j\ge d\) up to an immaterial change of one in \(d\), by the connected expansion of §6. The second Cauchy derivative in the two reading variables has the same bound \(C(q/c)^j\) before scaling. Far pairs have distance at least \(w-O(1)\). Factor out eight powers of \(q\) **before** taking the geometric tail. Summing the remaining exponential over the polynomial number of links at each distance bounds every absolute row and column sum after scaling by \(C e^{-c' w}\). This proves (34). In particular \(F_\tau\) need not be positive, but its negative spectrum has small norm in this estimate. The Hessian is that of the unconditional noisy row on the same torus. \(\square\)


## 8. What remains of the full physical integral

**PROVED — a positive split at one fixed heat time.** Use the absolute \(a\) of (23) as \(\tau_0\). The following construction defines a subspace for every \(\tau\ge a,z\) using only the one-row experiment. In (32)–(33) put
\[
 \begin{split}
 D(z)&=\operatorname{Cov}(d\mid z),\qquad V(z)=\operatorname{Cov}(b+u\mid z),\\
 l(z)&=\|D(z)\|_{\rm op}+
       \max_{W_0}\operatorname{Tr}(1_{W_0}V(z)1_{W_0})+
                   \|C_\tau(z)-F_\tau(z)\|_{\rm op},\\
 \theta(z)&=\beta^{\eta/2}\big(l(z)+\beta^{-\eta}\big),\qquad
 Q_z={\bf1}_{(\theta(z),\infty)}(V(z)).
 \end{split}                                                       \tag{35}
\]
Use a fixed window enlargement covering the near block pairs in §7. The letter \(Q_z\) denotes an orthogonal projection, distinct from the physical length \(Q\). By (32)–(34) and the estimate on \(u\),
\(\sup_{\tau\ge a}\mathbb E_z l(z)\le C(L,t)\beta^{-\eta}\).
These finite-dimensional measurable projections can be used even at eigenvalue ties.

There are three consequences.
* **Small discarded cost.** For \(P=1-Q_z\), \(C_\tau\preceq 2D+2V\) implies \(\|PC_\tau P\|_{\rm op}\le 2l+2\theta\). Thus \(b_P=O_{L,t}(\beta^{-\eta/2})\) since \(\int_a^\infty q^8d\tau<\infty\). By (3), at every fixed \(L,t>4Q\),
\[
       -\log A(a)=\int_a^\infty J_{Q_z}(\tau)\,d\tau
                           + O_{L,t}(\beta^{-\eta/20}).             \tag{36}
\]
The error is nonnegative. Take \(u=\beta^{-\eta/10}\) in (3).
* **Spatial spread.** For every \(z,\tau\) and each such window,
\[
           \operatorname{Tr}(1_{W_0}Q_z1_{W_0})\le \beta^{-\eta/2}.   \tag{37}
\]
Indeed \(V\succeq\theta Q_z\). The left side is the sum of the squared masses there of any orthonormal basis of the retained space. In particular every retained unit vector has squared mass at most \(\beta^{-\eta/2}\) there. Covering by the disjoint boxes also gives \(\operatorname{rank}Q_z\le C n^3 w^{-3}\beta^{-\eta/2}\). The data dependence of the threshold in (35) avoids exceptions in (37).
* **Long-distance correlation.** Every unit vector \(v\) in the retained space satisfies, eventually,
\[
                \langle v,F_\tau v\rangle\ge \theta/4.               \tag{38}
\]
In fact \(V\preceq 2C_\tau+2D\), so the left side is at least \(\theta/2-2l\). This is a necessary positive response of the far blocks of the Hessian of the actual noisy marginal. On its own (37) gives no upper bound on this response.

**PROVED — further restriction to a finite number of directions per fixed physical box for the iterated target.** Neither the rank in (37) nor the number of gradient variables need be left divergent with refinement in the final density formula. Let \(K\ge1\), using the leading \(K\) terms of the expansion in the proof of (4). Define \(Q_{z,K}\) as the projection on the span of
\[
              Q_z\nabla_z \nu_z(\psi_i\psi_j),\qquad 1\le i,j\le K . \tag{39}
\]
Use any real orthonormal choice in a tie and omit nonexistent positive modes. All of (37)–(38) hold on this smaller space. At each finite lattice
\[
   0\le \int_a^\infty (J_{Q_z}-J_{Q_{z,K}})\,d\tau
             \le C e^{D_B} M(B/2)^{1/2}K^{-1/4}.                   \tag{40}
\]
The integrands on the left have the **full** original \(p_\tau,A\). There is no replacement of the thermal state by a truncated state.

*Proof.* We first justify a signed approximation in the square-root weighting (5). For any bounded \(g(x,y)\) independent of noise time suppose \(P(\tau,z)\nabla_z\nu_z g(x,\cdot)=0\) for all \(x\) up to null sets. Write \(m=m_x\), \(v_\pm=\nu_z(f-g)_\pm\), \(h=v_++v_-\). On \(m\ge h\), \(P\nabla m=P(\nabla v_+-\nabla v_-)\), so (6) bounds the integrated cost \(p m^{-3/2}|P\nabla m|^2\) there by \(8\sum_\pm\sqrt{\mu(f-g)_\pm}\) at fixed \(x\). On \(m<h\), use the jointly concave nonnegative function
\[
                     \Phi(m,h)=4\min(\sqrt m,\sqrt h).
\]
Both arguments are ratios of heat solutions with denominator \(p\). In the two-variable version of (6) the right side is minus the Hessian contracted with their gradients. On \(m<h\) it pays the full \(p m^{-3/2}|\nabla m|^2\), and elsewhere it is nonnegative in the concave sense. Explicitly replace the minimum of \(u,v\) by \((u+v-\sqrt{(u-v)^2+\xi^2})/2\). This is concave and nondecreasing in each argument, lies within \(\xi/2\) of the minimum, and the coefficient on the first argument tends to one on the strict region. The extra Hessian term has the favorable sign. Integrate first on a finite heat interval and use Fatou as \(\xi\downarrow0\), then enlarge the interval. If \(h\) vanishes identically the strict region is empty. The endpoint bound by Jensen is \(4\sqrt{\mu|f-g|}\). Thus (5) and Cauchy–Schwarz in \(x\) give
\[
              \int_a^\infty J_P\le C e^{D_B}
                         \|f-g\|_{L^1(\mu\otimes\mu)}^{1/2}.        \tag{41}
\]
In particular small \(m\) where an approximation is relatively poor has been accounted for.

Use the pointwise square \(g=(\sum_{i\le K} c_i\psi_i\otimes\psi_i)^2\) and \(P=Q_z-Q_{z,K}\). The annihilation condition follows from (39). Cauchy–Schwarz on the difference of squares gives \(\|f-g\|_1\le2(\sum_{i>K}c_i^2)^{1/2}\). Since the \(c_i\) are decreasing, the squared tail is at most \(K^{-1}(\sum_i c_i)^2\), and that sum before squaring is at most \(M(B/2)\). This proves (40). \(\square\)


**PROVED — physical residual.** Write \(C_Q>0\) for a constant bounding \(\log M(s)/(n/d_N)^3\) for \(s\ge Qd_N\) in (542). Let
\[
 K_L=\left\lceil \exp(12(C_Q+1)L^3)\right\rceil,\qquad
 \mathcal R_{N,L,t}(a)=\int_a^\infty J_{Q_{z,K_L}}(\tau)\,d\tau .      \tag{42}
\]
In (39) the functions and projection can depend on \(\tau\). Formula (2) still uses all states and the same-coupling Wilson probabilities. Equations (36) and (40) give
\[
 \begin{split}
   0\le -\log A(a)-\mathcal R_{N,L,t}(a)
      &\le O_{L,t}(\beta^{-\eta/20})
           + C \exp\!\left(\tfrac52 C_Q(n/d_N)^3\right)K_L^{-1/4},\\
 \limsup_{L\to\infty}\limsup_N (B/n)^3[-\log A(a)]
      &=\limsup_{L\to\infty}\limsup_N (B/n)^3\mathcal R_{N,L,t}(a).
 \end{split}                                                       \tag{43}
\]
Indeed at fixed \(L\) the first bound loses its first term on refinement. The upper limit of its second term is at most \(C e^{-3L^3}\). The prefactor tends to \((t/L)^3\) in this order. In (42) the dimension is at most \(K_L^2\), independent of mesh. For the **fixed-aspect** equality up to \(o(1)\), take any \(K\to\infty\) however slowly with refinement, or just use (36). Neither equality asserts that the retained term is small.

**PROVED — localization of the unpaid pressure.** With \(J\) on the unchanged full rows,
\[
 (B/n)^3 D_B=(B/n)^3\left[\int_0^a J\,d\tau+\mathcal R_{N,L,t}(a)\right]
                     +{\rm err}_{N,L,t},\quad
 {\rm err}_{N,L,t}\ge0,\quad \limsup_L\limsup_N{\rm err}_{N,L,t}=0.    \tag{44}
\]
At most the interval \([a,\tau_B]\) need be retained in (42), with another nonnegative, vanishing normalized error, by \(J_{Q_{z,K_L}}\le J\) and the checked (A4), PLAN:283–293, CHECK:354–362. In particular (43) discards a positive part starting at a fixed, nonzero observation strength. No assertion about the fraction of the heat integral so discarded follows. All the conclusions hold for any larger **fixed** \(a\), with the same construction.

**GUESSED — unpaid step.** Show for some such \(a\) and each sufficiently large fixed \(t\) that
\[
        \limsup_{L\to\infty}(t/L)^3\limsup_N\mathcal R_{N,L,t}(a)=0 . \tag{45}
\]
Positivity, (43) and heat monotonicity make this equivalent to the existence assertion in the question. There is no claim of strict weakening. An alternative *sufficient* input at fixed aspect would be
\[
        \limsup_N\int_a^\infty
          \mathbb E_z\big[\lambda_{\max}({\rm Far}(\mathcal H_\tau))\big]_+
                     \,d\tau=0 ,                                   \tag{46}
\]
where the positive part can be taken inside the expectation. Indeed (34) and (3) with identity projection then pay the entire cost. The far matrix has zero trace, so its largest eigenvalue is already nonnegative. I have no bound proving (46). The locality proof controls (31) but leaves the accumulation of predictions at widely separated positions open. Even the total expected trace estimate from (33) summed over boxes carries order \(n^3/w^3\) boxes. The small norm and the small total squared mass *in one window* do not let one replace that number by a bounded constant. The low-energy rank in (39) still allows a direction carried by very many small components.


## 9. An observation consequence and the comparison

**PROVED — deleting readings from a fixed-strength experiment.** At each fixed \(L,t>4Q\) let \(S\) be any predetermined set of at most \(C\beta^{2+1/256}\) spatial links, possibly dispersed over the whole opposite slice. Keep an arbitrary subset \(T'\) of the other readings at arbitrary deterministic times at least \(a\). Denote by \(A_{S,T'}\) the affinity with \(X\) exact, \(S\) observed at \(a\) and these other readings present. Then, uniformly in those choices,
\[
           0\le -\log A_{S,T'}+\log A_{\varnothing,T'}
                     \le O_{L,t}(\beta^{-\eta/20}).               \tag{47}
\]
This includes deleting the set with the whole rest of the display in place, and observing only that set at fixed signal. The first inequality is data processing. We give details for the second because a marginal bound on the smaller list need not bound the increment given the rest.

Run heat on \(S\) alone from \(a\) to infinity. Equations (2)–(6) apply with the gradient and Laplacian in those slots only. At infinity the slots are independent Haar. For the moving slots set \(q=e^{-3\tau}\) and scale the scores by \(q^{-1}\), so their covariance in (1) uses \(q^{-2}\). The rest have signals at most \(e^{-3a}\). Use perturbations \(u(k_i-1)\) with their actual signals and radius \(c/e^{-3a}\) in the deletion argument. Every derivative in a moving \(z_e\) has one factor \(q\), even when the other links have stronger signal. Explicitly the ratio minus one is linear in the perturbation on \(e\), as the denominator omits it. Its \(z_e\) derivative is bounded by \(C q/e^{-3a}\) on that disk by first taking signal \(e^{-3a}\) as a bound for the perturbation and then scaling the perturbation down. This scaling argument uses the vertex-deletion bound for any perturbation with the same uniform complex upper bound, also for the rescaled \(k_e-1\). The ratio is bounded away from zero there. Thus the log derivative divided by \(q\) has a summable geometric tail with all fixed-coordinate derivative bounds used in §6. Absent slots are omitted. Neither (15) nor (28) requires equal heat times.

In (19)–(22) use the polynomial-size collection of boxes at \(S\) instead of a window. For (20) a bounded number of half-period arcs suffices in each direction, for example with starts spaced at most a quarter period apart, since \(2r=o(N')\). Pigeonhole once more to retain a fixed fraction in one arc. Both the number of candidate strips and the number of faces in the union of the boxes are polynomial, and (16) covers their centers. The estimates (32) and (33) therefore apply to the compression to \(S\). The bound for its scaled covariance norm integrates with the finite factor \(\int_a^\infty q^2\,d\tau\) in (3). The result is (47). In particular both iterated upper limits of the normalized nonnegative increment vanish. The bound is for each prescribed mask, with constants independent of the mask. Equation (31) separately permits choosing a window and score direction from the displayed data.

**CHECKED comparison, Claude Opus 5.5, row 2499.** PLAN:424–476,481 and CHECK:370–428,526–540,567–570 give a lower bound on the balanced finite physical cubes of the two-stiffness face law with fixed sufficiently large stiffness ratio \(\kappa\), head \(y\asymp\log D\), cube side \(D\), and balancing fugacity allowed to depend on \(D\). Its face weight is \(e^{-bH}+e^v e^{-\kappa bH}\), \(b=y(1+e^v)/(1+\kappa e^v)\). There is also the list comparison in one translation-invariant, possibly mixed Gibbs limit at each fixed head. No balance on finite tori with the limiting weight is available.

**PROVED from those checked inputs — fixed-strength list test.** Even in the sparse case \(T'=\varnothing\) of (47) the balanced comparator keeps an order-one signal. Take \(k\asymp y^{2+\delta}\) edge-disjoint spatial plaquettes in the second row, using their four links each. They fit in a cube of side \(O(y^{(2+\delta)/3})\) by a separated subgrid. Take \(y=\beta\) and \(q=e^{-3a}>0\) fixed. In the notation of PLAN:431–476 take \(f_0(X)\) equal to the label posterior on a single first-row face and
\[
       W(Z)=\frac b k\sum_p(1-q^{-4}\operatorname{ReTr}(Z_{\partial p})/2).
\]
Its conditional mean is the average of \(bH_p\) and its conditional variance is at most \(b^2/(k q^8)=O_a(y^{-\delta})\), since \(b\le y\). The checked bounds on pairs, including the selected-face energy bound, give
\[
  \mathbb E f_0=\tfrac12,\quad
  \mathbb E W\ge c_0,\quad \mathbb E W^2\le C,\quad
  \mathbb E f_0 W\le C/\kappa+C\sqrt{e_\kappa},\quad e_\kappa\to0 .
\]
Thus the two wirings have expectations of \(f_0(X)W(Z)\) separated by a fixed positive amount and have bounded second moments. Factoring the difference of their densities through the square roots and applying Cauchy–Schwarz gives \(1-A\ge c'>0\). Only links are observed. The argument uses only pairs and the number of disjoint faces and works also on those finite lists in the specified Gibbs limit, at large head. The Wilson assertion here is on the matched finite tori. In particular for full rows take \(X\) exact and discard its unneeded links in the test.

**PROVED scope.** These lower bounds are of order one on the indicated lists. They do not imply a positive spatial density after opening space. For example a joint law generated from one common fair bit with conditionally independent displays has information at most \(\log 2\) by the chain rule, hence affinity cost at most \(2\log2\) by (A2). This is a scope example, with no upper bound inferred for the actual two-stiffness law. Monotonicity transfers the lower bound from a list to a full display but supplies no additive lower bound over overlapping or correlated tests. Nor is there a conclusion about an independent spectator invisible to Wilson-link measurements. No discrimination of a radiative pressure, including a Maxwell component, is needed for (43) or follows from (47). These estimates do not give A, a seed or a gap.


## 10. A check on the last inference with actual link noise

**PROVED — comparison outside the Wilson class.** The full observed cost in the question can be extensive for a row model even when one has the moving-cutoff conclusion, (31), (47), a simple leading eigenvalue and a finite heat count per physical volume. This checks why the remaining question concerns collective prediction. This comparison is separate from the checked two-stiffness example. It has neither a Wilson action nor the four-direction matching and symmetry.

Let \(d\to\infty\) through even integers, \(n=Ld\) with integer \(L\), and \(B/d\to t\) with even \(B\). Partition space into unit physical cells of \(d^3\) sites each. Let \(M_c=L^3\). In each cell choose \(k\asymp d^3\) edge-disjoint elementary spatial plaquettes strictly inside it, by using separated grid points. Use two possible templates there, indexed by \(\sigma=0,1\). The first is flat. The second changes exactly one link per chosen face to a fixed quaternion of scalar part \(1-k^{-1/2}\), with all other links identity. Perturb every link of the full array independently by a smooth probability density supported in chord distance \(k^{-2}\) of identity, then apply independent Haar site gauges. For each array of labels \(\sigma\) let \(p_\sigma\) be the resulting Haar density. Distinct labels have disjoint supports for large \(d\) since every marked face in a cell has energy \(\sigma_{\rm cell}/\sqrt k+O(k^{-2})\) by the chord inequality. The template before gauging has every link within \(C k^{-1/4}\) of identity after the perturbation.

The functions \(\sqrt{p_\sigma}\) are orthonormal. On their span put the transfer equal in this basis to the tensor product over the cells of
\[
           P_+ + e^{-1/d}P_-,\qquad
  P_\pm=\tfrac12\begin{pmatrix}1&\pm1\\ \pm1&1\end{pmatrix},
\]
and zero on the orthogonal complement. The kernel is nonnegative and gauge invariant, the operator positive semidefinite, its leading eigenvalue simple and \(M(B)=(1+e^{-B/d})^{M_c}\). It uses the same operator at \(2B\). Use the ordinary time circle of this transfer. Because the supports are disjoint, squaring its half-period kernel gives independent pairs of labels from cell to cell with Haar densities \(p_\sigma,p_{\sigma'}\) conditionally independent for the two rows. Each marginal bit is fair. Coding by signs, the correlation of each pair is
\[
               \frac{2r_0}{1+r_0^2},\qquad r_0=e^{-B/(2d)} ,
\]
since the two possible entries before squaring are \((1\pm r_0)/2\).

Observe the second row with precisely the heat of the question. At fixed \(a>0\) let \(q=e^{-3a}\). In each cell take the sign \(2\sigma_{\rm cell}-1\) read from the first row and the statistic
\[
       W_c=\sqrt k\left(q^4-k^{-1}\sum_{p\ {\rm marked\ there}}
                              \operatorname{ReTr}(Z_{\partial p})/2\right).
\]
Conditional on the true templates with perturbations and gauges the mean is \(q^4(\sigma'_{\rm cell}+O(k^{-3/2}))\), and variance is at most one. The covariance with the first sign tends to \(q^4 e^{-t/2}/(1+e^{-t})>0\). Under each wiring the displayed signs and statistics factor over the cells. Indeed the site gauges can be removed from the noisy plaquette traces by bi-invariance, and the primitive perturbations and heat variables on the marked links are independent across cells. As in §9 the affinity of each cell's two wirings is at most \(1-c(a,t)\) for large \(d\). Affinity multiplies on independent products, and projecting the data can only increase it by Cauchy–Schwarz on the fibers. Consequently
\[
        \liminf_{L\to\infty}\liminf_d (B/n)^3[-\log A(a)]
                    \ \ge\ t^3[-\log(1-c(a,t))]>0 .                \tag{48}
\]

For completeness check the local and weak-signal sides of this example. In the proof of (23) evaluate each coefficient before the random site gauges, since it is gauge invariant. With the links within \(C k^{-1/4}\) of identity, the quadratic Taylor bound for degree \(j\) costs \(C(j+1)^C 2^{-j} k^{-1/2}\) after reducing the common signal bound if needed. This holds even for a support winding on the torus. Use the actual template coordinates, with at most a polynomial in \(j\) links in the support, and vanishing first derivative at the identity by conjugation. Thus the scaled score differs from the flat value by at most \(C k^{-1/2}\) everywhere on the support, uniformly for \(\tau\ge a\) with \(a\) as large as in §6. The conditional covariance on a list of \(b\) links has norm at most \(C b/k\) by its trace. In particular (31) holds with \(\beta\) there interpreted just as \(\log d\). In (2) the difference of the log derivatives is a difference of posterior means of the score, so the full \(J\) is at most \(C n^3 q^8/k\). The normalization cancels since the integral of the weight in (2) before division by \(2A\) is \(A\). Hence the normalized tail vanishes even for **any** \(q\to0\) at fixed \(t\). The mixed-time version of the same coefficient estimate in (47) gives a deletion cost at most \(C |S|/k\). These upper bounds coexist with (48).

This example is a test of the inference from the indicated estimates alone. It violates the homogeneous Wilson local specification already at the definition of the transfer. No modification of the target family, disproof of F, or strictness claim on that family is intended.


## 11. Sources and verification boundary

**CITED.** The underlying matched setting is the OpenAI Yang–Mills 4 November 2026 release as identified in BUILD:8410–8425, with the reselected family at BUILD:8990–8998 and the pressure normalization at BUILD:9025–9047,52501–52507. I use it at the conditional level stated by CHECK:23–54,159–163,519–525. The positive heat split also appears in the staged outside thread, `_astra-thread/research/mass-gap/ym4d-20261215/followup/force62.md:7–40` (FR62, *The local Wilson force in the pressure at doubled period*, pin `45d75281d24b796f54f64a754a2e62fda690f4b4`), confirmed in CHECK:243–248,354–362. The comparator uses the van Enter–Shlosman chessboard and contour mechanism only through PLAN:442–455 and the checked consequences in CHECK:377–410. The local gauge expansion and electric comparison are used at the lines given in §§4–6. The other tools are standard Haar invariance, Schatten Hölder, the spectral min-max principle, Cauchy's estimates, Parseval and Young's inequality, the van Kampen theorem and ordinary integration by parts. The extension, Gaussian tilt, conditional estimates and projection arguments used here are given above. No estimate from the unchecked part of FR62 or from a later pressure attempt is used.

**CHECKED by the Lean 4.36.0 kernel — finite arithmetic and algebra only.** Local `ym4d-F-2504/F.lean` (SHA-256 `72b076c96828437652d7655d0ac7ef714edf7cfb4f26b88a2ccf931c2653618c`) imports Init. In theorem order the checks concern the exponent arithmetic in (3)–(4), shell powers and chart margins, the one-radius rearrangement and energy powers, the Gaussian square identity and strip powers, the heat-test and variation powers, the window powers, the retained-direction inequality and physical volume margin, and the two-state matrix and template powers. All are proof terms or kernel decisions. None verifies the analytic inequalities, the geometry, any Wilson input, the limits or a mass gap.

The command in that folder was `~/.elan/bin/lean -j1 -M 4000 F.lean` with the local toolchain pin. The three memory checks each showed 70 percent free. The first run's final arithmetic tactic did not close the volume bound and its zsh status recorder used a read-only variable. The failed diagnostic `F1.log` includes the compiler's error placeholder for that failed declaration and is not a receipt. Factoring out the common volume before linear arithmetic fixed the proof. Run 2 exited zero on 13 lemmas. Run 3, including the comparison, exited zero on all 16. Logs under `ym4d-F-2504/` are `memory{1,2,3}.log`, `version{1,2,3}.log`, `F{1,2,3}.log` and `status{2,3}.log`. Verbatim final `#print axioms` output follows.

```text
'FixedObservation.holderTrace' does not depend on any axioms
'FixedObservation.smallParameter' does not depend on any axioms
'FixedObservation.shellPowers' does not depend on any axioms
'FixedObservation.chartMargins' depends on axioms: [propext, Classical.choice, Quot.sound]
'FixedObservation.iterateShell' depends on axioms: [propext, Quot.sound]
'FixedObservation.energyPowers' does not depend on any axioms
'FixedObservation.gaussianShift' depends on axioms: [propext, Classical.choice, Quot.sound]
'FixedObservation.stripPowers' does not depend on any axioms
'FixedObservation.parametrixPowers' does not depend on any axioms
'FixedObservation.variationPowers' does not depend on any axioms
'FixedObservation.windowPowers' does not depend on any axioms
'FixedObservation.retainedDirection' depends on axioms: [propext, Quot.sound]
'FixedObservation.finalVolume' depends on axioms: [propext, Quot.sound]
'FixedObservation.signWeights' depends on axioms: [propext, Classical.choice, Quot.sound]
'FixedObservation.signProjection' depends on axioms: [propext, Classical.choice, Quot.sound]
'FixedObservation.templatePowers' does not depend on any axioms
```

**CHECKED by the author — scope of the record.** I used the supplied staged files. I did not replay the November construction or run numerics, and there is no independent check of this return yet. No account, spending, commit, push or external posting.

RESULT: PROVED in writing subject to the named matched inputs, the fixed-time Wilson window bound (31), the vanishing positive part (36)–(44) on the actual full rows, and the uniform deletion estimate (47). The direct fixed-time sum and the inference from local estimates alone fail. The requested full spatial-density limit remains open. The first unproved step is (45), bounding the retained collective cost after refinement by subvolume in space at one finite noise time for every sufficiently large fixed physical time.
