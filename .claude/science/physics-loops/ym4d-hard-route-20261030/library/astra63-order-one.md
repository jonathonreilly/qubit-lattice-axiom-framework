*Row 2762, gpt-6.3-astra max, state after its third session, 30 December 2026, 02:35 UTC, the job goes on; sections 15, 22 to 25 were checked by Gemini 4 Carbon, see 2762-check.md, the rest is NOT CHECKED. Written by the author, no Lean run.*

# Physical decay and its obstruction on rectangular Wilson lattices

**Expert prompt.** My formulation in the spirit of Thomas Spencer.

> Start with an exact transformation of the interacting measure that preserves a specified long-distance observable. Find a sign or contraction that survives arbitrary volume. A generic bounded-coupling estimate admits phase mixtures, a formal flow loses control in the crossover, and a gap criterion leaves the work undone. Test the proposed inequality on a massless Gaussian field and on the strongest counterexample you can build. Prove the surviving estimate with its constants and identify exactly what it controls.

## Current summary

**ARGUED, question.** Keep the [Jaffe–Witten continuum target, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). A free-field violation can coexist with an unseen slow mode. Ask instead whether **every surviving neutral signal loses a fixed fraction in the next physical time step**. The new main argument starts in §28 and is independent of §§1–27. No owner resource was needed.

**PROVED on paper, §§28 and 31.** On the four-dimensional lattice take \(SO(3)\) and the Wilson trace in its faithful spin-two representation. In rotation angle \(\phi\) the weight per plaquette is
\[
       \exp[t(1+2\cos\phi+2\cos2\phi)],\qquad
       t=1/(10g^2).
\]
The action above its minimum starts with \(\phi^2/(2g^2)\). On every periodic spatial box of sides at least four, at infinite time, the normalized one-step transfer **on the entire vacuum-orthogonal physical space** obeys
\[
 \boxed{\quad
     0\le\mathbb T|_{\Omega^\perp}\le
       \begin{cases}
          (25/196) I&g^2\ge1,\\
          (2500/2601) I&g^2\ge2/3 .
       \end{cases}
 \quad}
\]
Thus at \(g=1\) a nonzero connected autocorrelation leaves at most \(25/196\) of its value after one more step, at every age. The centered square of a transverse wave in three free colors gives ratios tending to one. Equation (129) is a finite-time torus bound with arbitrary periods at least four. Section 31 removes the spatial box, proves uniqueness of the Gibbs state, and constructs the infinite-lattice time Hamiltonian on the reflection space with the same gap lower bound \(2\log(14/5)\) at \(g=1\), a simple vacuum and a nonzero finite-energy excitation.

**Scope.** This is an order-one **bare** coupling. The whole face log weight oscillates by just \(5/8\) at \(g=1\). The interval is on the disordered side for this particular action. It gives no identification with a running coupling at a fixed physical size, no gap for the ordinary \(SU(2)\) action at \(\beta=4\), and no continuum gap. Matching only the small-angle curvature across representations would give a misleading comparison.

**Mechanism.** In the exact conditional square law, separate sums of single-side readings from the orthogonal space of joint readings. Use the character content of the tilted rotation laws to bound how strongly the two spaces mix. This gives a four-dimensional heat-bath form bound, then (132) uses an inverse with weights in **physical** distance. The proof pays separately for squares cut down to three sides. The small character estimates depend on the full single-face weight. The finite-period decay bound even allows the strengths in this family to vary below the stated ceilings. Homogeneity in time and positive character coefficients enter the spectral step. No generic upper bound on the log Hessian is sufficient for this argument.

**PROVED, §§29–30.** For both this action and ordinary fundamental \(SU(2)\) at every fixed positive coefficient, (135)–(136) bound transmission also from below for **all** neutral polynomials of bounded total representation label, uniformly in their spatial support. The factorial order is sharp. There are positive-probability exteriors in the actual \(SU(2)\) law at \(\beta=4\) where the four-side conditional gap is below \(2/5\), against the \(5/6\) needed by the worst-square proof. In the spin-two action the same local gap can be exponentially small as \(t\) increases. Neither example bounds the physical mass from above.

**PROVED, §§32–33.** The weak-coupling obstacle is typical. In both laws with \(u=1/g^2\) large, on every torus, the best conditional four-link gap falls below the free value \(5/6\) by at least \(c_\eta/\sqrt u\) with probability \(1-\eta\) or higher. On even periods its **mean** is below \(5/6-c/\sqrt u\) for a suitable positive \(c\). A noncommuting correction has either sign according to the handedness of a motion on the four sides. Equations (156)–(158) bound the signed sum of those corrections for one common link velocity by its covariant differences and a local curvature error.

**Other progress.** For the \(SU(2)\) Hamiltonian (116) estimates all derivatives after applying a shifted inverse vacuum Hessian. Equations (119)–(121) force any escape from the delayed loop test to spread outside every bounded selection of links. The previous cancellation estimates (96), (108), (114) hold outside §28's range but do not force source decay.

**Checkpoint.** Continuation from copy 6f571f1be218fd09, through §33. The mean of the four-link minima failed in (149), and the bound on \(\theta\) in §27.2 remains open. Before trying to pay for the compatibility of all the residuals, test the rectangular target itself for the homogeneous fundamental law, including a spatial circle held short. The earlier check covered selected claims through §26. No Lean run here.

## 1. Choose the inverse forced by Gauss's law

**CITED for scope.** [Jaffe and Witten, §4, p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) require the continuum theory, with local fields and ultraviolet identification, and an interval free of positive energies. Here the question about order one has two meanings. I will allow even \(g=1\) in the bare Hamiltonian and \(\beta=4\) in the isotropic Wilson measure. I do not identify those two laws or assign a value to a running coupling at a fixed physical size.

**ARGUED.** A single prescribed transporter can randomize even on a thin tube. Instead use the optimizer over *all* electric fields satisfying the Gauss constraint, with no limit on support. Its response is a specific term of the kinetic energy. Ask for its decay even after selecting an arbitrary low-energy state, including a state varying on the scale of the whole box. A free transverse field has a long-range projector. This tests the kinematics of a possible soft mode *in the interacting measure*. To get at the dynamics as well, we will need a further step.

Use a periodic rectangular spatial lattice with all sides at least four. Count positive links once. Write \(U_e\in SU(2)\), with reversed link \(U_e^{-1}\), and \(W_p=\frac12\operatorname{Tr}\prod_{\partial p}U_e\). Work in probability product Haar measure. Let \(X_{ei}\) generate left multiplication with the generators \(i\sigma_i/2\), where \(\sigma_i\) are Pauli matrices. Identify the Lie algebra with Euclidean three-space in that basis. Let \(a\) denote the spatial spacing. Take the continuous-time pure gauge Hamiltonian
\[
 H={g^2\over a}K,\qquad K=-\tfrac12\sum_{ei}X_{ei}^2+V,\qquad
 V={4\over g^4}\sum_p (1-W_p),\qquad B=1+4/g^2.                  \tag{1}
\]
This specifies the coupling convention. Physical states are invariant under \(U_{xy}\mapsto h_x U_{xy} h_y^{-1}\). First take \(K\) on the full space. At finite volume it has a smooth positive simple ground state \(\psi_0\), hence an invariant one, of energy \(k_0\). Indeed the Laplacian on the compact product has compact resolvent, multiplication by \(V\) is bounded and smooth, and elliptic regularity gives smooth eigenvectors. The ground variational problem allows replacement by absolute value, and the strong maximum principle makes a nonnegative minimizer strictly positive. Applying the same argument to the absolute value of a real ground vector orthogonal to it rules out degeneracy.

**Definitions.** Our estimates use any of these probability measures \(\nu\) on a spatial slice.

* Take \(|\psi|^2\,dU\) for **any** unit vector in \({\bf1}_{[0,LB]}(K-k_0)\), \(L\) fixed and nonnegative. This includes arbitrary superpositions and the full physical part of the band. In units of \(H\) this window has width \(L(g^2+4)/a\).
* Take the marginal of a slice of the four-dimensional periodic Wilson probability with exponent \(\sum_p\beta_p W_p\), \(|\beta_p|\le\beta\), and \(B=1+\beta\). One may even condition on the rest of the links outside that slice. All periods are at least four. There is also a version using the full four-dimensional graph, with the same proof.

For \(R_e=\operatorname{Ad}U_e\), write
\[
 (d_U v)_e=v_x-R_e v_y,\quad e=(x,y),\qquad
 M=d_U^* d_U,\qquad G=M^{-1},\qquad P=I-d_U G d_U^*.            \tag{2}
\]
The star uses counting measure and Euclidean inner products. The first expression is the derivative of a gauge transformation in the chosen frame. Thus \(d_U^*J=0\) is the constraint on neutral electric vectors. The matrix \(P\) is the orthogonal projector onto these, whenever \(M\) is invertible. We will prove almost sure invertibility. No Faddeev–Popov operator in a fixed gauge is substituted here.

## 2. A local estimate with the physical energy cut already made

**PROVED.** There is a positive envelope measure \(\rho\ge\nu\) of total mass at most \(\exp(2L)\) in the Hamiltonian case, one in the Wilson case. Its density \(w\) in the links satisfies for every constant-coefficient field \(X=\sum h_{ei}X_{ei}\)
\[
                    X^2\log w\ \ge - C B |h|^2 .               \tag{3}
\]
For a marginal it suffices to prove and use the estimate before taking that marginal. Constants denoted by \(c,C\) are strictly positive, independent of volume and coupling and may change at each occurrence.

**Proof.** For the Wilson law differentiate the action twice along the product of the indicated one-parameter groups. The absolute second derivative on each square is at most \((\sum_{e\in p}|h_e|/2)^2\le\sum_{e\in p}|h_e|^2\), by the operator norms of the inserted generators. At most six squares use a link. The same computation gives \(|X^2 V|\le C B^2|h|^2\) in (1).

Set \(T_t=\exp[-t(K-k_0)]\). For smooth strictly positive initial data put \(u=\log T_t f\). Positivity follows by parabolic comparison, also giving \(|T_t F|\le T_t|F|\). With \(\Delta=\sum X_{ei}^2\), the equation is \(u_t=\frac12\Delta u+\frac12|\nabla u|^2-V+k_0\). Use the opposite invariant frame \(Y_i\) on the product, generated by right multiplications, for the Laplacian and gradient. It is orthonormal and commutes with \(X\). Thus \(z=X^2u\), for \(|h|=1\), satisfies
\[
 (\partial_t-\tfrac12\Delta-\sum_i(Y_i u)Y_i) z
       =\sum_i(Y_i Xu)^2-X^2 V \ \ge\ z^2-C B^2 .
\]
The last inequality uses \(|X(Xu)|\le|\nabla Xu|\). Compare at the spatial minimum with \(-t^{-1}-C_1 B\), a strict lower barrier since its derivative is \(t^{-2}\) and \(C_1^2>C\). Start sufficiently near zero for each smooth positive datum and use first contact on the compact product. This proves the bound independently of that datum. It extends to nonzero nonnegative \(L^2\) data by smooth positive approximation, positivity improving at positive time and smoothing. For the latter, powers of \(K\) after any positive time are bounded on \(L^2\) by spectral calculus and elliptic regularity gives convergence in \(C^2\). Strict positivity also follows by comparison with free heat multiplied by \(\exp(-t\|V\|_\infty)\).

Now let \(t=1/B,\ F=\exp[t(K-k_0)]\psi\), and \(w=(T_t|F|)^2\). It dominates \(|\psi|^2\) pointwise and integrates to at most \(\|F\|^2\le e^{2L}\). The minimum calculation gives (3). In particular one does not condition the square of a signed eigenfunction as though it were the vacuum density. \(\square\)

**PROVED.** For \(w\) in (3), fix all but one link and a unit color \(n\). For any left and right rotations \(A,D\), and a unit \(m\), the conditional probability under the normalized envelope obeys
\[
 \Pr\{|A R_e^{\pm1} D n-m|\le r/\sqrt B\mid\hbox{other links}\}
                      \le C r^2 \qquad(0<r\le1).                \tag{4}
\]
To see this, put \(s=c/\sqrt B\) with \(c\) a small absolute constant. At a link value \(q\) average the two inequalities for displacements \(\exp(\pm h)q\), \(|h|\le s\), in (3) integrated along the geodesic. The linear terms cancel. The geometric mean of the two densities is at least \(e^{-CBs^2/2}w(q)\). Hence \(w(q)\) is at most \(C s^{-3}\) times its integral over the radius \(s\) ball there. Here normalized Haar has a smooth positive volume factor in the exponential chart and inversion preserves that factor. Integrate this inequality on the event and interchange the integrals. Its intersection with *any* radius \(s\) ball has Haar volume at most \(C s(r/\sqrt B)^2\). Indeed realize \(SU(2)\) as unit quaternions with the round metric up to scale. The image of a fixed unit vector under a Haar rotation is uniform on the two-sphere by rotation invariance. Conditional on that image the fiber is a uniform translate of the stabilizer circle, a great circle. A ball cuts an arc of length at most \(Cs\), and the image cap has area at most \(Cr^2/B\). The same proof works after inversion. This proves (4), with no lower bound on the conditional normalizer required.


## 3. Pay for distance, even on a route chosen from the sample

**PROVED.** At each site \(x\) use the twelve incident plaquettes in the three spatial directions, based at \(x\). Write \(O_i\) for their adjoint holonomies. Define
\[
 v_x=\min_{|n|=1}\sum_{i=1}^{12}|(I-O_i)n|^2,\qquad
 \sum_x v_x |f_x|^2\le C_0\|d_U f\|^2.                         \tag{5}
\]
For the inequality telescope around each square, apply Cauchy–Schwarz to the four transported differences, and count bounded multiplicity. In four dimensions keep just the spatial tests at all time coordinates.

For \(0<r\le1\) and any \(k\) disjoint test neighborhoods (no links in common), under \(\nu\)
\[
           \Pr\{B v_x\le r^2\text{ on all }k\}
                   \le e^{2L}(C r^{22})^k ,                   \tag{6}
\]
where \(L=0\) for Wilson. Indeed at each specified site choose the rotation \(O_j\) with largest operator norm of \(I-O_j\). If nonidentity let \(n_j\) be its axis. The defect for another unit vector is that norm times the sine of the angle with \(n_j\). On the event a minimizing vector is therefore within \(\sqrt 2 r/(\sqrt B\|I-O_j\|)\) of one of \(\pm n_j\). Every other rotation then moves \(n_j\) by at most \((1+\sqrt 2) r/\sqrt B\). If all are identity the same conclusion holds with any axis. Sum over the twelve choices at each site, choosing a measurable axis from just that rotation. Every square has an edge opposite one of its edges at \(x\) which belongs to no other test square at \(x\). Indeed that edge starts off in the other signed direction and runs along the first, identifying both directions and signs. The period assumption prevents identification across the two signs. Leave one such private link free in each of the other eleven squares. The chosen axis is fixed with respect to all those links, and each remaining event uses only one of them. Apply (4) one link at a time to the *envelope*, increasing \(C\) for the larger radius. This gives (6). In particular \(M\) is positive definite almost surely by (5), and
\[
            \mathbb E_\nu v_x^{-p}\le C_p e^{2L} B^p
                         \qquad(0<p<11) .                       \tag{7}
\]
This follows by integrating the one-site tail below \(1/B\) and using the trivial bound above.

Fix a small numerical \(\epsilon>0\) and call a site good when \(v_x>\epsilon^2/B\). Give an unoriented edge length one if both endpoints are good and zero otherwise. Let \(D_U(x,y)\) be shortest-path length with this rule and let \(d(x,y)\) be graph distance. Then
\[
          \Pr_\nu\{D_U(x,y)<d(x,y)/2\}
                    \le C e^{2L} e^{-c d(x,y)}.                 \tag{8}
\]
In fact a violating path can be made simple by erasing loops. If its ordinary length is \(n\ge d(x,y)\), more than \(n/2\) of its edges cost zero and at least \(n/4\) of its vertices are bad. A test neighborhood meets at most \(J-1\) others, with \(J\) absolute by the fixed radius and degree. Greedy deletion gives at least \(n/(4J)\) disjoint bad tests. Sum (6) over subsets of the path and then paths from \(x\). The sum is at most
\[
          e^{2L}\sum_{n\ge d(x,y)} 2^{n+1}8^n
                                  (C\epsilon^{22})^{n/(4J)}
\]
once \(C\epsilon^{22}<1\). Choose \(\epsilon\) so the geometric ratio is at most \(1/2\). No probability independence of the Wilson field is used.

## 4. Exponential locality of the Gauss response

**PROVED.** Even allow sample-dependent real symmetric \(3\times3\) link matrices \(m_e\) with \(\lambda I\le m_e\le\Lambda I\) for any fixed \(0<\lambda\le\Lambda<\infty\). Write \(G_{m,u}=(d_U^*m d_U+u I)^{-1}\) for \(u\ge0\). The following supremum is taken *inside* the expectation. For \(1\le p<11\),
\[
 \boxed{\quad
 \left\|\sup_{m,u}\|G_{m,u}(x,y)\|_{\rm op}\right\|_{L^p(\nu)}
       \le C_{p,\lambda,\Lambda} e^{2L/p} B
                         \exp[-c_{p,\lambda,\Lambda}d(x,y)/\sqrt B].
 \quad}                                                        \tag{9}
\]
The same estimate holds for the blocks of \(P\) at two links, using the minimum endpoint distance, and for \(I-m^{1/2}d_U G_{m,u}d_U^*m^{1/2}\) simultaneously. The supremum is measurable by continuity and a countable dense set. In particular this includes the exact, unregularized, unit-weight constraint (2).

**Proof.** Fix a sample with positive \(v_x\) everywhere. For \(f=G_{m,u}\delta_y b\), \(|b|=1\), put \(w_x=\exp(\alpha D_U(x,y)/\sqrt B)\). Here \(w\) denotes just the spatial multiplier. Expanding one real edge square gives
\[
 \|m^{1/2}d_U(w f)\|^2+u\|w f\|^2
   = f_y\cdot b+
       \sum_{e=(z,z')}(w_z-w_{z'})^2\,
                             f_z\cdot m_e R_e f_{z'}.
\]
Indeed pair the equation with \(w^2 f\) and subtract. When \(w_z\ne w_{z'}\) both endpoints are good and
\((w_z-w_{z'})^2/(w_z w_{z'})\le C\alpha^2/B\) for \(0<\alpha\le1\). Thus the sum in absolute value is at most \(C\Lambda\alpha^2\epsilon^{-2}\sum v_z w_z^2|f_z|^2\). Take \(\alpha\) so this costs at most half the lower bound \((\lambda/C_0)\sum v_z w_z^2|f_z|^2\) from (5). Consequently
\[
 \sum v_z w_z^2 |f_z|^2\le C |f_y|,\qquad
 \|G_{m,u}(x,y)\|_{\rm op}
 \le {C\over\sqrt{v_x v_y}}\exp(-\alpha D_U(x,y)/\sqrt B).       \tag{10}
\]
The second assertion follows by first taking \(z=y\) and then \(z=x\). On the complement of (8)'s event use (7) and Cauchy–Schwarz at the two ends. On that event take any \(p<q<11\), use the same moment bound at \(q\) and Hölder with the event probability to the power \(1/p-1/q\). This proves (9). The link assertions use only the at most four blocks between endpoints, orthogonal matrices, the bounded multipliers, and a diagonal identity block. \(\square\)

**PROVED, what was summed.** For \(m=I\) on a graph of degree \(k\), \(M=kI-A_U\), with \(A_U\) the adjacency matrix using adjoint parallel transport. For \(u>0\)
\[
 G_{I,u}(x,y)=\sum_{n\ge0}(k+u)^{-n-1}
             \sum_{\gamma:x\to y,\ |\gamma|=n} R_\gamma .
\]
Here \(R_\gamma\) transports back from \(y\) to \(x\) along the path. The row and column sums of block norms bound \(\|A_U\|\le k\). The formula holds in the limit \(u\downarrow0\) by almost sure invertibility and (9) with any \(p>1\) for convergence of expectations. This is an Abel sum including arbitrarily many self-intersections. Bounding each summand in absolute value would lose the estimate.


## 5. Neutral measurement and a macroscopic free-field violation

**PROVED.** If an electric impulse \(J\) is applied, the nearest admissible electric field in the kinetic metric is \(P J\), by the orthogonal decomposition (2). For a prescribed charge \(d_U^* E=q\) the minimum of \(\|E\|^2\) is \(q\cdot G q\), attained by \(d_U Gq\). These are exact constrained minima, not the full static potential. Also, for a smooth scalar wavefunction \(\Psi\), the *electric part* of its quantum form in units of \(K\) splits exactly into
\[
     \tfrac12\int \|P\nabla\Psi\|^2\,dU+
     \tfrac12\int (d_U^*\nabla\Psi)^* G(d_U^*\nabla\Psi)\,dU .   \tag{11}
\]
On invariants the second term vanishes. The first term uses precisely the projector of (9). Its blocks between separated sets are small in the measures specified above. This statement does not put the measure \(|\nabla\Psi|^2\,dU\) in that class.

Take two sets \(A,D\) of spatial links a distance \(r\) apart. Set
\[
    Q_{AD}(U)=\|\mathbf1_A P\mathbf1_D\|_{\rm op}^2.
\]
This is the maximal fraction of unit electric input on \(D\) seen on \(A\) after enforcing Gauss's law. It is gauge invariant because the action on each link frame is orthogonal, and \(0\le Q_{AD}\le1\). It tests even field-dependent optimal input and output. Bounding by the block Hilbert–Schmidt sum, (9) with \(p=2\) gives
\[
   \boxed{\quad \|\Pi_L Q_{AD}\Pi_L\|_{\rm op}
       \le C e^{2L}|A||D|\,B^2 e^{-c r/\sqrt B} .\quad}          \tag{12}
\]
Here \(\Pi_L={\bf1}_{[0,LB]}(K-k_0)\), \(Q\) acts by multiplication, and the operator bound follows from positivity and the estimate for all unit vectors in the band. For Wilson the left side is \(\mathbb E Q_{AD}\), with \(L=0\). A large number of low states costs no dimension factor. For example if \(B=O(\log N)\), \(r\) proportional to \(N\) and the sets of polynomial size, (12) vanishes faster than any inverse power. The same conclusion holds for \(L=o(N/\sqrt B)\).

**PROVED, free control.** In the linear gauge theory of three free gluons, each color has the same ordinary divergence constraint, so \(P\) has \(R_e=I\) with the constant scalar nullspace removed from the inverse. Use a cube of side \(N\) a multiple of eight. Take links of direction 1 based on the slabs \(0\le x_1<N/8\) and \(N/2\le x_1<5N/8\), including the whole transverse torus. Use just one color and transverse Fourier character \(e^{2\pi i x_2/N}\). This avoids the scalar zero mode for every longitudinal momentum. With \(\mu=4\sin^2(\pi/N)\) and \(D_1\) the positive one-dimensional difference Laplacian, the 11 block on this subspace is exactly
\[
                         \mu (D_1+\mu)^{-1}.                    \tag{13}
\]
Indeed the other term subtracted from identity is \(D_1(D_1+\mu)^{-1}\). The inverse on the circle is the sum over periodic images of \(e^{-\alpha |n|}/(2\sinh\alpha)\), \(2\cosh\alpha=2+\mu\), by the difference equation away from zero and its unit jump there. Every entry in (13) is at least \(c/N\) because \(\mu\asymp N^{-2}\), \(\alpha\le\sqrt{\mu}\le 2\pi/N\), and one image has distance at most \(N\). Pair the two normalized constant longitudinal profiles on their respective slabs. This gives a lower bound \(c'>0\) on the block norm independent of \(N\). Real and imaginary parts yield the same real-operator bound. Thus \(Q_{AD}\) stays bounded below in *every* free state, whereas the right side of (12) tends to zero even at \(g=1\) or \(\beta=4\). The test uses no prescribed color axis in the interacting field.

**ARGUED.** The inverse in (11) is imposed by Gauss's law, with no choice of transporter. Its locality by itself says nothing about propagation within the horizontal space. For example a product with an independent neutral massless degree of freedom leaves the measurement unchanged. The next estimate addresses the actual energy of neutral readings.


## 6. Energy paid by a neutral signal between two regions

**ARGUED, choice.** The test in §5 optimizes over spatial currents. Now take a different test of *physical time*. It will give an energy scale and distinguish it from a glueball mass. The layer geometry in [row 2754, (73)](drafts/push/2754-full.md#L1253) suggests a useful generality. Instead of a conditional law on a slice, estimate the operator between two arbitrary spectral subspaces. Retain unequal lengths of physical time at its two ends. This will fix the leading coefficient, including in the true interacting vacuum.

Select disjoint nonempty groups \(I_j\) of spatial links, \(1\le j\le n,\ |I_j|=m_j\). No spatial plaquette may meet two different groups. For example take any number of links parallel to direction 1 in each successive distinct layer perpendicular to it. Within a group there is **no** separation requirement. Call the other spatial links the exterior. Allow an exterior-dependent orthogonal choice of Lie algebra axes obtained by group conjugation at each selected link. A common rotation of group \(j\) acts by left multiplication in these axes, namely \(U_e\mapsto A_e^{-1}qA_e U_e\) for all its links, \(q\in SU(2)\). For reversed link coordinates use the same convention after inversion. All frames use only exterior data.

With the exterior held fixed let \(Y_j\in SO(3)\) be any measurable function of its own group satisfying \(Y_j(q\cdot U)=\operatorname{Ad}(q)Y_j(U)\). It can be chosen using the exterior. For instance, parallel links with different endpoints can first be brought back to the same endpoints by exterior connectors and jointly mapped to one rotation. Let \(b,d\) be unit color vectors using only exterior data. Use
\[
          F=b^{\mathsf T}Y_1\cdots Y_n d,\qquad
          R=\sum_{j=1}^n m_j^{-1}.                             \tag{14}
\]
Take gauge-covariant choices so the scalar is invariant for the physical statements. The operator bounds even hold on the full unconstrained Hilbert space. A group with a single forward link may use \(Y_j=R_e\). No axis or endpoint has to be deterministic in the full field.

**PROVED, unequal times.** Write \(D=K-k_0,\ T_s=e^{-sD}\), and \(\Pi(E)={\bf1}_{[0,E]}(D)\). There is an absolute \(C_*\) such that for all \(s,t>0\), putting \(\kappa=s^{-1}+t^{-1}+C_*B\),
\[
 \begin{split}
 \|T_s F T_t\|&\le\prod_j(1+2/(m_j\kappa))^{-1/2},\\
 \|T_s(F^2-1/3)T_t\|&\le \tfrac23\prod_j(1+6/(m_j\kappa))^{-1/2}.
 \end{split}                                                    \tag{15}
\]
Multiplication by \(F\) and its square is meant. In particular, for \(0<\eta<1\), \(E,E'\ge0\),
\[
 \boxed{\quad (\sqrt E+\sqrt{E'})^2\le(1-\eta) R
   \quad\Longrightarrow\quad
      \|\Pi(E) F\Pi(E')\|\le \exp(-c\eta^2 R/B).\quad}            \tag{16}
\]
The rate for the vacuum as an initial state therefore extends to any fixed fraction below \(R\), with no small-coupling or small-volume assumption. These are energy *above the interacting vacuum* and actual operator norms. No eigenvector count appears.

### 6.1 Conditional kernel calculation

**PROVED.** Condition on the exterior paths in the kernel from one fixed configuration to another over a time interval of length \(t+s\), splitting at time \(t\). Given these paths the groups at the split are independent. Their densities \(w_j\) obey
\[
           X^2\log w_j\ \ge -\kappa |h|^2                       \tag{17}
\]
for a simultaneous product translation of the links of group \(j\), with generator \(X\) of length \(|h|\) in the product metric.

Here are details to justify the conditioning and the uniformity in the paths. Free heat for (1) is the product of the independent group heat kernels. It can be realized by independent Brownian motions with generator \(\Delta/2\) on the factors. For instance the Stratonovich equation using the three orthonormal invariant vector fields with independent real Brownian increments stays on the group and its generator is the half sum of squares. The free bridge has finite-time densities given by products of the free heat kernels divided by the full transition density. For positive duration these kernels are strictly positive by parabolic comparison. Up to any earlier time the bridge is given by reweighting the free process by the remaining transition density divided by the full one, consistently by composition. Reversal gives the same construction near the other end by symmetry, so one may use continuous paths. The bounded potential weights the bridge by \(\exp(-\int V)\), with a scalar \(\exp((s+t)k_0)\) outside. Indeed expand that exponential in ordered times and integrate the free transition densities. This is the iterated Duhamel series for the perturbed heat operator, converging in operator norm by the exponential series for the bound on \(V\) at the given volume. Multiplication at the split gives precisely the kernel with that insertion.

With exterior paths fixed, the spatial potential is a sum of one function of each group and a function of the exterior, by the plaquette condition. The free bridges are independent before weighting. At the split the density in one group is therefore proportional to the product of two kernels from fixed endpoints for that group, one evolving forward for \(t\), the other with time reversed for \(s\). Each uses a time-dependent potential with the same second derivative bound \(CB^2|h|^2\) as in §2. The minimum argument there applies unchanged. For precision one may approximate continuous exterior paths by step paths, apply the barrier successively on the constant subintervals with the clock running from the original endpoint, and start with a smooth heat approximation to its point mass. At fixed positive time the kernel limit for the latter follows by continuity of the heat kernels on the compact product and composition. Uniform convergence of the potentials for the path approximation gives uniform multiplicative comparison by the exponential weight. The bound passes to the limit as the inequality for second differences of the logarithm along each one-parameter group. All integration estimates below can first be made on the smooth approximations. Inverted coordinates are isometries, preserving the kinetic operator and the potential derivative estimate. Adding the bounds for the two kernels gives (17). The exterior *at the split* in (14) is now fixed. No independence is asserted after the exterior is averaged.

### 6.2 Keep the Casimir in the averaging

**PROVED.** In one group write \(Z=Y_j v\) for a fixed unit vector, or \(Z=Y_j vY_j^{\mathsf T}\) for a symmetric traceless matrix of Frobenius norm one. Let \(J_i\) be the angular generators in the respective real spaces. Let \(c_0=2\) for vectors and \(6\) for matrices. Then
\[
             -\sum_i J_i^2=c_0 I.
\]
For vectors the generators are cross products with an orthonormal basis up to signs or orientation. For matrices they act by commutators. If \(A_i\) are the vector generators, \(\sum A_i v A_i=v^{\mathsf T}-\operatorname{Tr}(v) I\) by contraction of the alternating tensors, giving the second formula by expanding the double commutator.

Take the common rotation fields \(X_i\) within the group and \(l_i=X_i\log w_j\), with the density normalized. Each field has length \(\sqrt{m_j}\), is divergence free for Haar, and their brackets for distinct axes are signed other axes. For any real triple \(u\),
\[
  \mathbb E(u\cdot l)^2=-\mathbb E(\sum u_i X_i)^2\log w_j
                             \le m_j\kappa |u|^2.
\]
For \(z=\mathbb E Z\), equivariance and invariance of the Haar integral give \(J_i z=-\mathbb E[l_i(Z-z)]\), even for measurable \(Y_j\), by the change of variables along the common rotation. Thus
\[
 c_0|z|^2=\sum_i|J_i z|^2\le m_j\kappa\,\mathbb E|Z-z|^2
                           =m_j\kappa(1-|z|^2).                 \tag{18}
\]
In this inequality apply the operator norm bound on the Gram matrix of the three scores to each component of \(Z-z\), then sum. Charging the trace of that Gram matrix would lose the leading coefficient. The resulting bounds hold for all input vectors of norm one. At the split multiply the mean operators of the independent groups. The square minus \(1/3\) uses the two endpoint matrices \(bb^{\mathsf T}-I/3, dd^{\mathsf T}-I/3\), each of norm \(\sqrt{2/3}\). This bounds the absolute kernel with insertion by the corresponding factor in (15) times the positive kernel of \(T_{s+t}\). Pair against absolute values of the endpoint functions and use \(\|T_{s+t}\|=1\), proving (15).

**PROVED, optimization.** For a prescribed \(\tau=(s^{-1}+t^{-1})^{-1}\), the infimum of \(sE+tE'\) is \(\tau(\sqrt E+\sqrt{E'})^2\). Write \(s=\tau/p,\ t=\tau/(1-p)\) and optimize over \(0<p<1\), taking limits at zero energies. Removing the two heat factors on their respective bands costs at most \(\exp(sE+tE')\). Also \(\log(1+x)\ge x/(1+x)\) for \(x\ge0\) by integration. Hence
\[
 \|\Pi(E)F\Pi(E')\|
 \le \exp\left(\tau(\sqrt E+\sqrt{E'})^2-
                  {R\tau\over1+(C_*+2)B\tau}\right).
\]
Take \(\tau=\eta/[2(C_*+2)B]\) and use \(1/(1+x)\ge1-x\). This gives (16).


## 7. Where the spectral weight actually goes

**PROVED.** The following results are uniform in every spatial box admitting the stated geometry. Let \(\langle\cdot\rangle\) denote vacuum expectation, \(\bar F=F-\langle F\rangle\), and let \(\sigma_F\) be the probability spectral measure of \(D\) in the normalized state \(\bar F\psi_0/\|\bar F\psi_0\|\). Write
\[
  C_F(u)=\int e^{-uE}\,d\sigma_F(E),\qquad
            u=g^2\,t_{\rm physical}/a .
\]
For (14), (15) with the vacuum at both ends and \(s,t\to\infty\) gives
\[
       |\langle F\rangle|+|\langle F^2\rangle-1/3|
             \le C e^{-c R/B}.                                 \tag{19}
\]
In particular the variance is at least \(1/4\) for \(R\ge C B\), with a sufficiently large numerical \(C\). The projection of \(\bar F\psi_0\) is that of \(F\psi_0\) with its vacuum component removed. Hence
\[
     \sigma_F([0,(1-\eta)R])\le 4e^{-c\eta^2 R/B},\qquad
     C_F(u)\le 4e^{-c\eta^2R/B}+ e^{-(1-\eta)R u}.              \tag{20}
\]
This already costs a positive energy for an arbitrary neutral reading of the stated form, irrespective of what other physical modes exist. We next determine the scale from above.

### 7.1 Straight readout with local magnetic ends

Take the \(n\) distinct forward links of a straight interval in direction 1 with distinct endpoints \(x,y\). Use \(Y_j=R_{e_j}\) and at each end the \(23\) plaquette based there. In unit quaternion coordinates let \(b,d\) be the directions of their imaginary parts. The exceptional event of a zero imaginary part is null since we can integrate a private link against an absolutely continuous density. This gives an invariant real scalar.

**PROVED.** For these ends, \(n\ge CB\), one has
\[
 \int E\,d\sigma_F(E)=n+O(B),\quad
 \int (E-n)^2\,d\sigma_F(E)\le C nB
       \quad\text{for the smooth ends specified below}.        \tag{21}
\]
The first-moment conclusion holds for the unit directions too. The smooth ends are obtained by replacing each direction \(z/|z|\) by
\(b_B(z)=z/(B^{-1}+|z|^2)^{1/2}\). For them the constant 4 in (20) is replaced by an absolute \(C\).

**Proof.** In the vacuum the chance that one of the plaquettes has \(|z|\le r/\sqrt B\) is at most \(C r^3\) for \(0<r\le1\). In fact use the ball averaging proof of (4) on a private link. Now the target consists of two balls of radius at most \(Cr/\sqrt B\) in the group, by the quaternion coordinates. Thus \(\mathbb E |z|^{-2}\le C B\). Unit directions have squared derivatives bounded by \(C|z|^{-2}\), so their total expected derivative cost is \(O(B)\). Approximate by \(z/(\delta^2+|z|^2)^{1/2}\) and use dominated convergence for the first derivative form. The smooth ends have first and second derivatives bounded by \(C\sqrt B\) and \(CB\), respectively. With \(A=|b|^2|d|^2\), both choices have \(\langle A\rangle\ge c>0\) by taking a fixed small \(r\) and the union bound. For either choice (15) holds with \(F^2-A/3\) in its second line, by the same tensor calculation with endpoint norms at most one. Thus
\[
       \operatorname{Var}F=\langle A\rangle/3+O(e^{-c n/B}).
                                                                    \tag{22}
\]
No factor depending on the number of sites occurs here.

The eigenvalue equation and integration by parts give
\(\langle F\psi_0,D F\psi_0\rangle=\tfrac12\langle|\nabla F|^2\rangle\).
For each of the \(n\) links the sum of squared derivatives is \(A-F^2\), by the cross product formula in the transported axes. The remaining derivatives are at the fixed ends. Dividing \((n/2)\langle A-F^2\rangle+O(B)\) by (22) gives \(n+O(B)\) since \(n e^{-cn/B}\le C B\).

Here is a second-moment estimate that uses the interaction. Write \(S=\log\psi_0\). By §2, now taking initial data \(\psi_0\), \({\rm Hess}\,S\ge-C B I\) as quadratic forms on the product manifold. Indeed all geodesics for the product of round metrics are the invariant one-parameter motions already used. With the product Riemannian Hessian and Ricci tensor,
\[
 4\|D(F\psi_0)\|^2
   =\left\langle |\operatorname{Hess} F|^2+
       (\operatorname{Ric}-2\operatorname{Hess} S)
                         (\nabla F,\nabla F)\right\rangle.       \tag{23}
\]
For clarity, conjugation by \(\psi_0\) gives \(-(\Delta+2\nabla S\cdot\nabla)/2\). In a normal orthonormal frame apply the operator \(\Delta+2\nabla S\cdot\nabla\) to \(|\nabla F|^2/2\) and subtract the gradient of its application to \(F\) paired with \(\nabla F\). The two derivatives on different factors give the squared Hessian, commuting the traced third derivatives gives \({\rm Ric}(\nabla F,\nabla F)\) by the curvature commutator on the gradient, and differentiating the drift contributes \(-2{\rm Hess}\,S\). Integration against \(\psi_0^2\) kills the first term and integrates the subtracted one to the squared norm. The Ricci upper bound is absolute on this product because it is block diagonal with the same fixed sphere metric on each factor.

For each ordered pair of **different** line links the sum of squares of the mixed second derivatives is \(A+F^2\). Transport the two orthonormal generator bases to one frame and rotate their indices independently, preserving the sum of squares. For endpoint vectors \(v,w\) in that frame one is summing the squares of \(v^{\mathsf T}J_iJ_j w=v_j w_i-\delta_{ij}v\cdot w\), giving \(|v|^2|w|^2+(v\cdot w)^2\). Equal-link terms cost \(O(n)\) by smoothness of the rotation matrix in the fixed metric. Terms involving the smooth ends cost \(O(nB+B^2)\) including the connection terms. Consequently
\[
  \int E^2\,d\sigma_F(E)
    \le {n(n-1)\langle A+F^2\rangle\over4\operatorname{Var} F}
                                      + C(nB+B^2)
    \le n^2+C n B .
\]
Use the first moment to get (21). This upper calculation did not infer the coefficient from the lower tail. \(\square\)

**PROVED, a comparison after preparation.** Jensen gives \(C_F(u)\ge\exp[-u(n+CB)]\) for either straight reading. For \(0<\eta<1\), reduce a numerical \(c_1>0\) sufficiently. For \(0\le u\le c_1\eta^2/B\) and all \(v\ge0\),
\[
  e^{-(n+CB)v}\le {C_F(u+v)\over C_F(u)}
           \le C e^{-c_1\eta^2 n/B}+e^{-(1-\eta)nv}.             \tag{24}
\]
For the upper bound split the tilted probability at \((1-\eta)n\) and apply (20) and the Jensen lower bound on the denominator. For the lower bound the tilted mean energy is at most the original one, by negative covariance of \(E\) with the decreasing exponential, then use Jensen. For fixed \(g\) both delays can be fixed strictly positive in lattice units. This rules out a loss confined to the contact variance. The allowed preparation time is bounded. The additive remainder can dominate at large delays.

### 7.2 Broad magnetic ends that become soft for three free gluons

**PROVED.** Use a cubic torus of side \(N\) a multiple of eight. Choose a fixed smooth nonnegative nonzero function \(h\) supported in \((0,1/8)\). Mark a straight line from \(x_1=N/4\) to \(y_1=N/2\) on the same longitudinal row, so \(n=N/4\). For the left sum take magnetic plaquettes of orientation \(12\) based at \(z\) with weights \(h(z_1/N)\). Transport their imaginary parts to \(x\) along fixed spatial paths in \(0\le z_1\le N/4\). Use the direction of the resulting sum for \(b\). For \(d\) translate the weights by \(N/2\) and use root \(y\), with all right paths in \(N/2\le z_1\le3N/4\). No end uses a marked link.

The sum at either end is nonzero almost surely for large \(N\). It is real analytic on the connected product and not identically zero. Its linearization at identity is the weighted linear curl, which is nonzero since the sampled weights are not constant. A nonzero analytic component has a null zero set, for example by slicing power series in coordinate boxes and using the one-variable result and induction. Thus (19)–(20) hold with \(R=N/4\). In particular at \(g=1\) the normalized correlation at dimensionless delay one is \(O(e^{-cN})\).

For three free colors use the same weights with the linear curl and identity adjoint transports. Work in unit lattice and time units. Omit the constant vector potential, which contributes no curl. For each nonzero momentum \(k\), take the transverse real oscillator modes with frequency \(\omega(k)=(\sum |e^{ik_i}-1|^2)^{1/2}\). The covariance of each orthonormal oscillator coordinate is \(1/(2\omega)\) by the Gaussian ground state, and the kinetic form on a multiplier of that state is half its squared Euclidean gradient averaged against the vacuum. A fixed positive rescaling of the time unit makes no difference to the conclusion.

For each color of the first vector \(Z\) only momenta \((2\pi l/N,0,0)\) occur. Its variance is
\[
       {N^3\over2}\sum_{l\ne0}\omega_l |\widehat h_N(l)|^2,
 \qquad \widehat h_N(l)=N^{-1}\sum_x h(x/N)e^{2\pi i l x/N},
 \qquad \omega_l=2|\sin(\pi l/N)|.
\]
This follows because the curl contributes \(e^{ik_1}-1\) on the second transverse component. The cross covariance with the second vector replaces each term by \((-1)^l\) times itself. Each of \(l=1,2\) contributes at least \(cN^2\) for large \(N\). Their limiting Fourier coefficients are nonzero, since the phases on the support lie in arcs of length at most \(\pi/2\). The total variance is at most \(CN^2\). Indeed repeated discrete summation by parts gives \(|\widehat h_N(l)|\le C_j(1+|l|)^{-j}\) on principal representatives by smoothness and the chord inequality. The two-vector correlation coefficient thus stays in \([-1+c,1-c]\). The scalar product of the two directions has variance bounded below by a positive constant. For each such coefficient the joint normal has positive density on open sets giving different dot products, and continuity by coupling the two vectors to two independent standard normals gives a uniform bound by compactness.

The squared norm of the linear map to one color of \(Z\) is \(N^3\sum_{l\ne0}\omega_l^2|\widehat h_N(l)|^2=O(N)\). The mean of \(|Z|^{-2}\) is \(O(N^{-2})\) by the three-dimensional Gaussian radial integral. Differentiating the two directions, or first regularizing as in §7.1, now gives mean excitation energy \(O(N^{-1})\) after centering and normalization. Consequently the free normalized correlation is at least \(e^{-Cu/N}\) at every delay \(u\), violating (20) at fixed positive delay. It even stays bounded below at delays proportional to the box. This comparison uses the neutral bilinear of three colors on both sides. The cost in §7.1 identifies a danger in interpreting the interacting result. A thin color connection can itself create energy proportional to its length.


## 8. Remove the measuring line. Test the electric gradient of the actual state

**ARGUED.** The straight line can account for the scale in (21). To remove it, take an arbitrary slow state of the actual Hamiltonian and measure the spatial frequencies of its own electric response. A tiny absolute error would allow all of that response to be missed. The normalization below uses exactly its excitation energy, however small. The trick is to expose a middle time under an energy-weighted law by differencing two endpoints. We will also allow the evolution to react to a change of the kinetic form.

From here use the cubic spatial torus of side \(N\ge4\), volume \(V_N=N^3\). Put \(\mu=\psi_0^2dU\), and write \(L_0=\psi_0^{-1}D\psi_0\) for the ground state transform in \(L^2(\mu)\). Use the same letter \(\Pi\) for the corresponding spectral projectors when the Hilbert space is clear. Thus
\[
    \mathcal E(f)=\langle f,L_0 f\rangle_\mu=
                  \tfrac12\|\nabla f\|_\mu^2,\qquad
    (\nabla f)_{x,i}\in\mathbb R^3 \quad(1\le i\le3).
\]
The second index is the positive link direction. Use \(M\) from (2) separately on the three arrays in the base site \(x\). The frame at \(x\) is indeed the left electric frame. Let \(P_r(U)=\mathbf1_{[0,r]}(M(U))\) on each array and \(A_r=\{\lambda_{\min}(M)\le r\}\). The scales below are
\[
          H_r=\min(r^{-3/2},V_N),\qquad W=B V_N.
\]
Constants in §§8–10 are numerical. By increasing a fixed lower cutoff \(N_0\) on \(N\) when inverse moments of high order are needed, all displayed estimates there hold for every \(N\ge N_0\). The basic estimates (9), (15), (16) have no such extra cutoff.

### 8.1 Rare eigenvalues on a time bridge

**PROVED.** Under a density with the logarithmic lower Hessian bound \(-C b I\), \(b\ge1\), on the slice, for \(b r\le c\)
\[
                    \Pr(A_r)\le C V_N(C b r)^{c H_r}.           \tag{25}
\]
In particular this holds conditional on **both complete endpoints** at times \(-t,t\) for the process of \(L_0\), with \(b=B+1/t\). The ground state factors telescope out of the conditional density, leaving the two heat kernels as in §6 with the entire slice as one group. It also holds for the product free heat on link space with \(b=1+1/t\). This free heat is an averaging device on compact links, distinct from the free gluon control.

**Proof.** If \(M f=\lambda f,\ \lambda\le r\), take \(a_x=|f_x|\). Then \(\sum_{\{x,y\}}|a_x-a_y|^2\le r\sum a_x^2\) by orthogonality, and \(\sum v_x a_x^2\le C_0 r\sum a_x^2\) by (5). Partition each coordinate circle into intervals of length between \(\ell\) and \(2\ell\), with \(\ell=\min(N,\lfloor \delta/\sqrt r\rfloor)\) for a small numerical \(\delta\), taking \(r\) small enough that the floor is at least one. Such a partition follows by assigning the remainder to the last interval. Within product boxes use the average \(a_Q\). Then
\[
     \sum_Q\sum_{x\in Q}|a_x-a_Q|^2\le C\ell^2 r\sum_x a_x^2 .
\]
In one dimension average the squared telescoping differences over all pairs and use Cauchy–Schwarz. Apply this successively in the three coordinates, since coordinate averages are commuting orthogonal projections. If every box had at least half its sites with \(v_x>K r\), their total squared \(a\)-mass would be at least \(\tfrac14\sum_Q |Q|a_Q^2-\sum_Q\sum_{x\in Q}|a_x-a_Q|^2\), by \((u+v)^2\ge u^2/2-v^2\). Choose \(\delta\) small then \(K\) large to contradict the weighted inequality. Thus some box has at least half its sites with \(v_x\le K r\). Each box has at least \(c H_r\) sites. As in §3 extract a fixed fraction of disjoint tests, pay for subsets by \(2^{|Q|}\), use (4)–(6) directly for this density with \(B\) replaced by \(b\), and sum over at most \(V_N\) boxes. This gives (25), shrinking the upper bound on \(br\) to absorb the subset count. No spectral independence assumption is involved. \(\square\)

### 8.2 A relative estimate without a lower bound on the energy

**PROVED.** Let \(f\) lie in the spectral subspace \(L_0\le J\) and let \(A\) be any slice event of conditional probability at most \(p\) given every pair of endpoints at \(\pm t\). Then
\[
   \|\mathbf1_A \nabla f\|_\mu^2
     \le C V_N (B+1/t)^2\, t\,e^{2tJ}p\,\|\nabla f\|_\mu^2.     \tag{26}
\]
To see the uniform score bound, let \(K_t(x,y)\) be the kernel of \(T_t\) against Haar, writing \(x,y\) here for configurations. In each unit generator direction at \(x\), \(\partial^2\log K_t(x,y)\ge -C(B+1/t)\) by §2 with the one-point initial condition justified in §6.1. Integrate along the one-parameter circle for a full period in both senses. Periodicity bounds the first derivative in absolute value by \(C(B+1/t)\). The vector \(h(x,y)=\nabla_x\log K_t(x,y)\) therefore has squared norm at most \(C V_N (B+1/t)^2\).

Use the stationary process with transitions \(K_t(x,y)\psi_0(y)/\psi_0(x)\) against Haar. These integrate to one, are reversible for \(\mu\), and have generator \(-L_0\). Denote the middle state by \(X\), its two neighbors at times \(\pm t\) by \(Y,Z\). They are conditionally independent and identically distributed given \(X\). Put \(g=e^{tL_0}f\) on the specified band. Differentiating \(f(X)=\mathbb E[g(Y)\mid X]\) subtracts the conditional mean score from \(h\), giving exactly
\[
     \nabla f(X)=\tfrac12\,\mathbb E[
      (h(X,Y)-h(X,Z))(g(Y)-g(Z))\mid X].
\]
Square by conditional Cauchy–Schwarz using the uniform score bound. After multiplying by \(\mathbf1_A(X)\), integrate \(X\) **given \(Y,Z\)**. The squared difference now costs at most
\[
    p\,\mathbb E|g(Y)-g(Z)|^2
        =2p\,\langle g,(1-e^{-2tL_0})g\rangle_\mu
        \le 4pt e^{2tJ}\mathcal E(f).
\]
This proves (26) even when the window contains eigenvalues tending to zero faster than any prescribed rate. In particular the large factor \(\|f\|^2/\mathcal E(f)\) has disappeared. \(\square\)

**PROVED, no line, no choice of source.** There exist numerical \(a_0,c,C>0\) such that for \(B r\le a_0\), \(0\le J\le a_0 H_r/r\), and every \(f\) as above,
\[
   \boxed{\quad \|P_r\nabla f\|_\mu^2
     \le \|\mathbf1_{A_r}\nabla f\|_\mu^2
     \le C V_N^2 r^{-1} e^{-c H_r}\|\nabla f\|_\mu^2 .\quad}    \tag{27}
\]
Take \(t=A r\) with a sufficiently large fixed \(A\), then \(a_0\) sufficiently small in (25), (26), absorbing \(2tJ\) into the exponential. In particular at \(r=C_2/N^2\) for fixed \(C_2>0\), \(B=O(\log N)\), the *fraction* of electric energy in those covariant modes is \(O(e^{-c_{C_2}N^3})\) for every physical superposition of energy at most \(c_{C_2} N^5\) in units of \(K\), when \(N\) is large enough. It includes the lowest nonvacuum state if that state has small energy. No preparation or division by a particular observable is required.

**PROVED, free violation with neutral states.** In the three-color transverse theory use a single real transverse wave at momentum \((2\pi/N,0,0)\) in direction 2. Let \(q_i\) be its three real color coordinates in a normalized spatial basis. The centered polynomial \(f=\sum_i(q_i^2-\langle q_i^2\rangle)\) is a global color singlet of energy \(2\omega_1\) for the free ground state transform. This follows by applying \(-\frac12\partial_q^2+\omega_1 q\partial_q\) to each centered square. Its entire gradient lies at spatial Laplacian eigenvalue \(4\sin^2(\pi/N)\). Taking \(C_2>4\pi^2\) makes the fraction in (27) exactly one for every \(N\). The violation concerns \(P_r\nabla f\), not the auxiliary event used to bound it.


## 9. The singular inverse and the physical spectrum

An extremely small mobility on rare configurations might introduce very slow levels missed by testing old low-energy states. We can control this effect for a linear vanishing of the mobility, with no floor. The high-energy part of the proof is needed even for conclusions about the first excitation.

**PROVED.** For \(B s\le a_0\) put
\[
  m_s(U)=\min(I,M(U)/s),\qquad
  \epsilon_s=C W^{C} e^{-c H_s},\qquad
  \delta_s=C s/H_s .
\]
The minimum is by spectral calculus, identically on each polarization. On smooth scalar functions,
\[
 \boxed{\quad
 \tfrac12\langle\nabla f,(m_s^{-1}-I)\nabla f\rangle_\mu
       \le \epsilon_s\mathcal E(f)+\delta_s\|L_0 f\|_\mu^2 .
 \quad}                                                        \tag{28}
\]
The unspecified power of \(W\) is fixed, independent of \(s\), even as \(s\downarrow0\) at fixed sufficiently large \(N\). We give the details to handle the singularity at zero. This estimate is on the physical ground state transform, with continuous time. It does not identify an auxiliary diffusion of the four-dimensional Euclidean Wilson law with the Hamiltonian.

### 9.1 Very small eigenvalues. An uncertainty estimate on the compact link product

**PROVED.** Write \(T=-\Delta/2\) on product Haar space, acting componentwise on arrays in a fixed frame. Set \(\ell(U)=\lambda_{\min}(M(U))\). For all \(N\ge N_0\), \(0<r_0\le c/N^2\), and any array \(w\) in the first derivative form domain,
\[
   \int_{\ell\le r_0} {|w|^2\over\ell}\,dU
         \le C(\|w\|^2+ V_N^{-1}\langle w,Tw\rangle).           \tag{29}
\]
Indeed for \(r\le c/N^2\) one has \(H_r=V_N\). Apply (25) to the middle of the free heat bridge for \(T\). As in the positive-kernel estimate (15) the operator norm of \(e^{-tT}\mathbf1_{A_r} e^{-tT}\) is bounded by that conditional probability bound. For \(J\ge0\) take \(t=(1+J/V_N)^{-1}\). Removing the exponentials on \(T\le J\) costs at most \(e^{2V_N}\) in the squared norm, so
\[
    \|\mathbf1_{A_r}\mathbf1_{T\le J}\|
       \le C\min\{1,[r(1+J/V_N)]^2\}.                          \tag{30}
\]
For detail, if \(z=r(1+J/V_N)\) is smaller than a fixed numerical constant, the squared norm is at most \(C V_N e^{2V_N}(C' z)^{c V_N}\). Absorb the exponential and \(V_N\) into the base and take \(N_0\) with \(c V_N\ge4\), then shrink the base threshold. Above it use the trivial norm one with a larger constant in (30). Componentwise extension is a Hilbert direct sum.

Split \(w=\sum_{k\ge0}w_k\) by \(2^k\le1+T/V_N<2^{k+1}\) and put \(r_j=r_0 2^{-j}\). Then
\[
 r_j^{-1/2}\|\mathbf1_{A_{r_j}} w\|
    \le C\sum_{k\ge0}\min\{(r_j2^k)^{-1/2},(r_j2^k)^{3/2}\}
                                    2^{k/2}\|w_k\|.
\]
Both row and column sums of the matrix of minima are bounded by geometric series split at \(r_j2^k=1\), uniformly in \(r_0\). Cauchy–Schwarz with these weights bounds the sum of the squares of the left sides by \(C\sum_k 2^k\|w_k\|^2\). On \(r_{j+1}<\ell\le r_j\) charge \(2/r_j\), giving (29). The null set \(\ell=0\) has no cost. This summation avoids a logarithmic divergence from a uniform truncation estimate.

**PROVED.** For \(w=\psi_0\nabla f\) in the fixed left electric frame,
\[
       \langle w,T w\rangle
          \le C\|L_0 f\|_\mu^2+C B^2 V_N\|\nabla f\|_\mu^2 .    \tag{31}
\]
The lower Hessian bound on \(S\) and periodicity along each generator give \(|\nabla S|^2\le C B^2 V_N\). From the ground equation \(\Delta S=2(V-k_0)-|\nabla S|^2\le C B^2 V_N\), since \(k_0\ge0\). All Hessian eigenvalues are at least \(-CB\), so the largest is at most \(C B^2 V_N\) by the trace bound. Equation (23) now bounds \(\|\operatorname{Hess} f\|_\mu^2\) by the right side of (31). The frame derivatives of the gradient differ from covariant derivatives only by bounded connection coefficients within each fixed three-dimensional factor. Differentiating \(\psi_0\) adds the term controlled by \(|\nabla S|^2\). This proves (31).

### 9.2 Match spectral ranges before integrating

**PROVED, (28).** In spectral calculus
\[
             m_s^{-1}-I=\int_0^s {s\over r^2}P_r\,dr .
\]
We use (27) above \(r_0=b_0/W^2\), with \(b_0>0\) a sufficiently small fixed constant. At each \(r\) in \([r_0,s]\) split \(f\) at \(J(r)=a_0 H_r/r\). Bound the squared norm of a sum by twice the sum of the squared norms. For the lower band use (27) and \(\|\nabla\Pi(J) f\|^2_\mu\le\|\nabla f\|^2_\mu\). Integration costs at most \(C W^{C}e^{-cH_s}\|\nabla f\|^2_\mu\) because \(r^{-1}\le W^2/b_0,\ s\le1\). For the higher band simply charge its full gradient. With \(d\rho_f(E)\) the spectral measure of \(f\) for \(L_0\), this costs at most
\[
 C\int E\,d\rho_f(E)\int_0^s {s\over r^2}
                       {\bf1}_{E>a_0 H_s/r}\,dr
             \le {C s\over H_s}\int E^2\,d\rho_f(E).
\]
It is essential that the energy threshold varies inside the integral.

For \(0<r\le\min(s,r_0)\) split just once at \(J_*=B^2 V_N\). For the high piece \(f_>\), the layer integral is bounded by \(s\int_{\ell\le r_0}|w|^2/\ell\,dU\) with \(w=\psi_0\nabla f_>\). By (29)–(31) this is at most
\[
          C s\big(B^2\|\nabla f_>\|_\mu^2+
                    V_N^{-1}\|L_0 f_>\|_\mu^2\big)
                  \le C s V_N^{-1}\|L_0 f\|_\mu^2 .
\]
For the low piece take \(t=1/J_*\) in (26). Then (25) gives the factor \(C V_N(C J_* r)^{c V_N}\) at every such \(r\). Since \(J_* r_0=b_0/V_N\), choose \(b_0\) sufficiently small that this is bounded by \(C V_N e^{-c' V_N}(r/r_0)^2\) for \(N\ge N_0\). All other factors in (26) are at most a fixed power of \(W\). Integrating incurs at most \(s/r_0\) times that bound with the squared ratio removed. This is absorbed in \(\epsilon_s\), even for \(s<r_0\). Combining proves (28). All estimates apply to real and imaginary parts. By spectral approximation and Fatou the estimate also holds throughout the operator domain of \(L_0\). \(\square\)

### 9.3 Change the evolution, including its slowest mode

**PROVED.** Use the closed form obtained by completing smooth functions in the squared norm plus
\[
       \mathcal E_m(f)=\tfrac12\int(\nabla f)^*m(U)\nabla f\,d\mu,
                       \qquad m_s\le m\le I .                   \tag{32}
\]
Take \(m\) measurable Hermitian, gauge equivariant for a physical restriction. Closability follows by testing a putative gradient limit on compact subsets of \(\ell>0\), where \(m^{-1}\) is bounded and distributional differentiation is closed. Exhaust this full-measure open set. Denote the nonnegative self-adjoint operator by \(L_m\). For \(p>0\) its inverse at price \(p\) is determined by the form inner product with \(p\|f\|^2\) added. Its quadratic form on \(G\) is the supremum of \(2\operatorname{Re}\langle G,f\rangle-\mathcal E_m(f)-p\|f\|^2\) over the smooth core by completion of squares. Then
\[
 0\le (L_m+p)^{-1}-(L_0+p)^{-1}
       \le \epsilon_s (L_0+p)^{-1}+\delta_s I .                 \tag{33}
\]
For the upper bound take \(h=(L_0+p)^{-1}G\). Write the linear term using \(\nabla h\) and \(ph\). Complete squares against \(m\) on gradients and against \(p\) on scalars. The excess over the original exceeds no more than
\(\frac12\langle\nabla h,(m^{-1}-I)\nabla h\rangle_\mu\).
Apply (28), since \(\mathcal E(h)\le\langle G,(L_0+p)^{-1}G\rangle\) and \(\|L_0 h\|\le\|G\|\). The lower bound follows by using \(m\le I\) on the same smooth tests. This proof needs no positive essential infimum for \(m\).

Let \(\gamma,\gamma_m\) be the infima of the two forms on unit mean-zero invariant vectors. At finite volume \(\gamma>0\) by compact resolvent and simplicity, without a value uniform in \(N\). Both leave constants fixed. Take norms on their common mean-zero subspace and let \(p\downarrow0\) in (33). The spectral theorem gives
\[
       \boxed{\quad
        {\gamma\over 1+\epsilon_s+\delta_s\gamma}
                  \le \gamma_m\le\gamma .
       \quad}                                                  \tag{34}
\]
This includes the possibility of new states under the change, since the supremum for the modified inverse was over the whole form core. It also excludes an additional kernel vector. No compactness of the new inverse is required.

**PROVED, example and scale.** The original \(\gamma\le C B\) uniformly in volume. To see this take the direction dot product for **one** straight link with the two end plaquettes. For small \(n/B\) (19) need not lower bound the variance. Instead one may use a bounded local test of the class angle \(\theta\in[0,\pi]\) of a single plaquette, \(\cos\theta=W_p\). Its gradient has bounded norm almost everywhere by the Lipschitz property of distance to the identity on the round sphere and invariance of the link multiplications. In the ball averaging proof of (4) an angle interval of length \(r/\sqrt B\) cuts any radius \(c/\sqrt B\) ball in volume at most \(C r B^{-3/2}\). Indeed the round area at polar angle \(\theta\) has factor \(\sin^2\theta\), and the allowed unit imaginary directions are in a spherical cap of area at most \(C\min(1,(c/\sqrt B)^2/\sin^2\theta)\) by the chord distance on that slice. Integrate in \(\theta\). Conditioning on a private link thus bounds the interval probability by \(Cr\); choosing the interval around the mean gives \(\operatorname{Var}\theta\ge c'/B\). Approximation in the first derivative form or smooth Lipschitz truncation near the two poles gives the claimed upper bound by the variational principle.

Take \(s=C_2/N^2\), \(B=O(\log N)\). Then (34) keeps the ratio of gaps within \(O_{C_2}(B/N^5)+O(e^{-c_{C_2}N^3})\) of one, even though the mobility can vanish in the limit of a flat configuration. For the free transverse field take \(m=m_s\) on nonzero momenta. The ground transform is the sum of commuting oscillator generators weighted by \(\min(1,\omega_k^2/s)\). In the global singlet subspace the old gap is \(2\omega_1\) and the new one is \(2\omega_1\min(1,\omega_1^2/s)\). Indeed products of Hermite polynomials diagonalize the oscillator generators by their degrees, no degree-one polynomial is a color singlet, and the centered square in §8 attains degree two at minimal frequency. Polynomial density follows, for example, by expanding the Gaussian Laplace transform of a function orthogonal to all polynomials and using uniqueness of its Fourier transform. Thus the ratio tends to \(4\pi^2/C_2<1\) when \(C_2>4\pi^2\). This violates the relative estimate (34), independent of the energy normalization.

**Scope.** Equations (27) and (28) are statements on the undeformed pure Hamiltonian. The comparison (32) changes the kinetic form in the ground state probability space, keeping that ground state fixed. On conjugating back, its scalar term generally changes as well. It is not the Hamiltonian obtained by just inserting \(m\) into the bare electric term of (1). The proof of (34) has no implication that \(\gamma\) itself is bounded away from zero as \(N\) grows.


## 10. Neutral probes only. Reconstruct the kinetic form from closed loops

**PROVED.** Here is a way around the possibility that the conclusion is solely about the spectrum of a covariant Laplacian or the energy of a long inserted line. Measure the response of an *arbitrary physical state* by double commutators with neutral Wilson observables. All operators in these commutators act in the physical Hilbert space. There is no line joining the two sides of a macroscopic box. The loops can even be kept of fixed size, with an arbitrarily small power loss. The argument uses the full commuting algebra of scalar multipliers, the Lie algebra of the actual gauge constraint, and the conditional dynamics of (1).

Choose \(k\) based loops \(C_{x,j}\) at each site, to be specified. Let \(z_{x,j}=\operatorname{Im}U(C_{x,j})\in\mathbb R^3\) in quaternion coordinates, \(Z_x\) the matrix of these columns, \(S_x=Z_xZ_x^{\mathsf T}/k\). For every positive link \(e=(x,y)\) take the \(k\times k\) array
\[
                 G_e=Z_x^{\mathsf T} R_e Z_y .                  \tag{35}
\]
Each entry is a bounded neutral scalar. For quaternions \(A,B'\) denoting the two holonomies, the latter brought to \(x\) by \(U_e\), it is \((W(A(B')^{-1})-W(AB'))/2\), by quaternion multiplication with \(W=\operatorname{Re}\). These are two ordinary closed Wilson readings. Subtracting any constants from them changes nothing below.

For a real invariant multiplier \(f\) define
\[
     \mathcal A(f)=\frac1{k^2}\sum_{e,j,l}
          \big\| [[K,f],(G_e)_{jl}]\psi_0\big\|^2 .
\]
For a physical excited state \(\psi=f\psi_0\), this is a test of its transition from the vacuum, normalized below by its exact energy above the vacuum. Smoothness of \(f\) for finite spectral sums follows from positivity of \(\psi_0\) and elliptic regularity. By the product rule
\[
                  [[K,f],G]=-\nabla f\cdot\nabla G .            \tag{36}
\]
In particular the term \(V\) cancels from the commutator. The dynamics will enter in how the norm is taken and in which \(f\)'s are tested. Complex \(f\)'s follow by real and imaginary parts.

### 10.1 A pointwise identity

**PROVED.** At a configuration with \(S_x\ge hI\) at all sites, \(h>0\), every horizontal vector \(v\) satisfies
\[
          {1\over k^2}\sum_e\|\dot G_e\|_{\rm F}^2
                          \ge 2h^2\|v\|^2 .                    \tag{37}
\]
A dot means derivative along \(v\), and \({\rm F}\) is the Frobenius norm. This costs **no derivatives of the chosen loops**, regardless of overlap, repetitions or dependence on the very link receiving the test.

Indeed set \(Q_x=Z_x^{\mathsf T}(Z_xZ_x^{\mathsf T})^{-1}\), \(L_x=\dot Z_x Q_x\). Then \(Z_xQ_x=I\), \(\|Q_x\|_{\rm op}\le(kh)^{-1/2}\). Use the skew matrix \(J(u)\) of the infinitesimal adjoint action in coordinates \(u\), so \(\|J(u)\|_{\rm F}^2=2|u|^2\) and \(R J(u)R^{\mathsf T}=J(Ru)\). Define \(\alpha_x\) by \(J(\alpha_x)=(L_x-L_x^{\mathsf T})/2\). Direct differentiation gives
\[
 \begin{split}
 Q_x^{\mathsf T}\dot G_e Q_y R_e^{\mathsf T}
       &=L_x^{\mathsf T}+J(v_e)+R_e L_y R_e^{\mathsf T},\\
 \operatorname{skew}(Q_x^{\mathsf T}\dot G_e Q_y R_e^{\mathsf T})
       &=J\big(v_e-(d_U\alpha)_e\big).                          \tag{38}
 \end{split}
\]
Sum the squared Frobenius norms. Orthogonality gives
\(\|v-d_U\alpha\|^2=\|v\|^2+\|d_U\alpha\|^2\) because \(d_U^*v=0\). This proves (37). In particular the possibly large motions of both measurement frames cancel as a single gauge variation. For non-horizontal \(v\) the same calculation gives the lower bound with \(\|Pv\|^2\). In (36) the vector \(\nabla f\) is horizontal by gauge invariance. \(\square\)

### 10.2 An absolute lower bound at short length compared with the box

**PROVED.** For any \(J\ge0\) one may use
\[
     d=\lceil C_3 B\rceil,\qquad
     k\ge C_4(\log(2W)+J/B),\qquad
     d+2<N,\quad 2k+2<N .                                      \tag{39}
\]
Here \(C_3,C_4\) are sufficiently large numerical constants. At \(x\) go \(2j\) steps along direction 3, go around a \(d\)-by-one rectangle in directions 1 and 2 there, and retrace the direction 3 stem, for \(1\le j\le k\). For every invariant \(f\) in the band \(L_0\le J\),
\[
             \boxed{\qquad \mathcal A(f)\ge c\,\mathcal E(f).
                    \qquad}                                    \tag{40}
\]
The constant is numerical, including when \(B\) grows. Each probe has length \(O(B+k)\), and there are \(k^2\) per link with the corresponding average in (40). For \(B=O(\log N)\) and \(J=O(B)\) this is logarithmic length. The following proof gives the stronger bound
\[
 \|\mathbf1_{\mathcal B}\nabla f\|_\mu^2
  \le C V_N^2 B\, e^{2J/B-ck}\|\nabla f\|_\mu^2,\qquad
       \mathcal B=\{\exists x:\lambda_{\min}(S_x)<h_0\},         \tag{41}
\]
for a numerical \(h_0>0\).

Fix just one \(x\) and two arbitrary endpoint configurations at times \(\pm 1/B\). In each rectangle select the \(d\) forward links along its first long side. No two selected links share a plaquette, including across the rectangles because of spacing in direction 3. No stem uses any selected link. Condition on all other paths as in §6. The selected link values at time zero are independent, with (17) of order \(B\). The conditional mean adjoint rotation of each link has norm at most \((1+c/B)^{-1/2}\) by (18). Hence each loop has conditional mean adjoint matrix of norm at most \(1/10\) by taking \(C_3\) large. The vectors \(z_{x,j}\) are conditionally independent. For any unit \(a\), a unit quaternion \((q_0,z)\) and its rotation \(R\),
\[
                  (a\cdot z)^2=\tfrac14+
                        \tfrac12 a^{\mathsf T} R a-\tfrac14\operatorname{Tr} R .
\]
This follows from the symmetric part \((2q_0^2-1)I+2zz^{\mathsf T}\) of \(R\). Thus \(\mathbb E[(a\cdot z_{x,j})^2\mid\text{fixed paths}]\ge1/8\). For independent variables \(Y_j\in[0,1]\) with these means, \(\Pr(\sum Y_j< k/32)\le e^{-c k}\). Indeed \(e^{-y}\le1-(1-e^{-1})y\) on that interval, and apply Markov's inequality to the product. Take a fixed \(1/256\)-net of the unit sphere and use \(\|S_x\|\le1\) to pass to every axis. This gives a bound \(C e^{-ck}\) for the failure of \(S_x\ge h_0 I\), say \(h_0=1/64\). Integrate the exterior, then take the union over \(x\). There is no need for joint independence across sites. Now (26) gives (41), so the bad contribution is at most half by (39). Apply (37) on the rest. \(\square\)

### 10.3 Fixed loops, any prescribed small power

**PROVED.** Fix \(\xi>0\). There is a *fixed finite* list of bounded closed-loop probes per link, depending on \(\xi\) only, and \(c_\xi>0\) such that in every sufficiently large cube, at every \(B\ge1\),
\[
       \boxed{\quad \mathcal A(f)\ge c_\xi B^{-2}
                         (B V_N)^{-\xi}\mathcal E(f)
                \quad (L_0\le B,\ f\ {\rm invariant}).\quad}    \tag{42}
\]
Here \(L_0\le B\) refers to spectral support of \(f\). In particular for fixed \(g=1\) the power of \(N\) can be taken arbitrarily small. These probes do not change with box size, coupling or state after \(\xi\) is chosen.

Take the same geometry with \(d=1\) and a fixed \(k=k(\xi)\). For one unit \(a\), any of the \(k\) conditional private links, and \(0<r\le1\),
\[
                  \Pr\{|a\cdot z|\le r/\sqrt B\}\le C r .
\]
Indeed this is a strip around the equator in a linear quaternion coordinate after fixed orthogonal transformations, and (17) applies at \(t=1/B\). The volume of its intersection with a ball of radius \(c/\sqrt B\) is at most \(C r B^{-3/2}\) by the polar area argument after (34) with pole along that coordinate, using \(|\cos\theta|\le r/\sqrt B\). For \(r\ge 1/2\) increase \(C\) and use probability one. Apply ball averaging from (4). If \(\lambda_{\min}(S_x)<r^2/B\), for some unit direction at least half of the absolute coordinates are at most \(\sqrt2 r/\sqrt B\). Approximate that direction by a net of mesh \(r/\sqrt B\) and size at most \(C B/r^2\) by packing disjoint spherical caps. The threshold increases to at most \(3r/\sqrt B\). Sum over subsets, multiply the independent bounds, and integrate back as in §10.2. The failure probability conditional on the two time endpoints is at most
\[
                     C_k V_N B r^{k/2-2}.
\]
After (26) with \(J=B\), the fraction of the squared gradient at failure is at most \(C_k W^2 r^{k/2-2}\). Take \(r=b_\xi W^{-\xi/4}\), choosing \(k\) large enough that \((k/2-2)\xi/4>2\), then \(b_\xi\) sufficiently small. At least half the mass remains and (37) gives (42).

### 10.4 The same neutral probes on the free field

**PROVED.** On three free transverse colors replace the imaginary part of a loop by its linear flux, adjoint transport by identity, and retain the dot products (35). Equivalently these are the leading quadratic observables of the two trace differences. The same upper estimate below holds if one uses the bounded radial version \(z\mapsto(\sin |z|)z/|z|\) of the free flux, with value zero at the origin. Its derivative norm is at most one by radial and tangential differentiation. A fixed normalization of the linear flux only changes constants. The stems cancel exactly. For the globally neutral centered square of the plane wave in §8,
\[
                 \mathcal A_{\rm free}(f)
                      \le C\,{d^3\over N^2}\,
                                \mathcal E_{\rm free}(f).        \tag{43}
\]
To verify this, write \(p\) for the normalized real wave in direction 2, so \(\nabla f=2(q_i p)_{i=1}^3\), with independent \(q_i\) of variance \(1/(2\omega_1)\). The flux of \(p\) in each \(d\)-by-one rectangle is at most \(C V_N^{-1/2}d/N\) by differencing the two short sides. In the free product rule (36) only these flux derivatives occur. Projection of gradients to the transverse space makes no change in a pairing with \(p\). Each color of the random rectangle flux \(z\) has variance at most \(C d\). Indeed its Fourier multiplier before the normalized sum is the product of a curl row of norm at most \(\omega\) and \(\sum_{b=0}^{d-1}e^{ik_1 b}\). The oscillator covariance is \(1/(2\omega)\) on transverse coordinates; \(\omega\) is bounded, and the average square of the latter sum is \(d\) by discrete orthogonality. For jointly Gaussian variables \(\mathbb E(|q|^2 |z|^2)\le3\mathbb E|q|^2\,\mathbb E|z|^2\) by the fourth moment formula. Thus the mean squared derivative of the dot product along \(\nabla f\) costs at most \(C V_N^{-1}(d^3/N^2)\mathbb E|q|^2\), including the two differentiated ends. Sum over \(3V_N\) links and average over the \(k^2\) pairs. Since \(\mathcal E_{\rm free}(f)=2\mathbb E|q|^2\), this gives (43). In particular (40) fails even at \(d=O(\log N)\), and (42) fails at fixed coupling for every \(0<\xi<2/3\).

**ARGUED.** The scalar test is the same operation in the two theories. A nearly constant Maxwell electric wave changes a bounded loop only by its curl. In the nonabelian law, simultaneous small changes of the measured scalar products would reconstruct a nearly pure gauge variation by (38). The actual low-energy gradient cannot spend its norm on the failure of that reconstruction. This is the role of the two-sided physical time conditioning. It applies to arbitrarily small energies without a spectral lower bound.


## 11. Fixed local bounded probes with a uniform constant

**PROVED.** A normalization removes even the small power in (42). There is a tradeoff. These are bounded functions of finitely many short loops with integrable derivatives, not polynomials. The uniform pointwise inequality is kinematic. Its application to legitimate finite-energy physical probes and the estimates for *polynomial* probes above are distinct.

Use \(k=24,\ d=1\) in the fixed construction, \(N>2k+2\), and set
\[
     H_x=(Z_x Z_x^{\mathsf T})^{-1/2}Z_x,\qquad
     D_e^{\,\rm loc}= H_x^{\mathsf T} R_e H_y.                   \tag{44}
\]
Here \(D_e^{\,\rm loc}\) is a matrix of scalar readings, unrelated to \(D=K-k_0\). On a rank failure set \(H_x=0\). Every entry has absolute value at most one. These readings are gauge invariant and measurable in ordinary neutral Wilson data alone. Indeed \(H_x=Z_x(Z_x^{\mathsf T}Z_x)^{\dagger/2}\) on the full-rank set by singular value decomposition, where \(\dagger/2\) denotes the positive square root of the pseudoinverse. The two Gram matrices and the middle matrix (35) are all made of trace differences. Rank can also be read from the Gram matrices.

For every smooth real invariant \(f\), in particular every finite energy-band multiplier of §10,
\[
       \boxed{\quad
         \sum_{e,j,l}\|[[K,f],(D_e^{\,\rm loc})_{jl}]
                                     \psi_0\|^2
                    \ \ge\ 4\langle f\psi_0,D f\psi_0\rangle .
       \quad}                                                  \tag{45}
\]
The sum here has **no** \(1/k^2\). The probes are fixed as the box and coupling change. Each of them has vacuum excitation form bounded above by \(CB\), with no dependence on volume. In the free theory the analogous sum divided by excitation energy on the singlet of §8 is at most \(C/N^2\). Thus one need not select a wave with a costly connecting line, or tune a loop length to the size of the box, for a relative violation.

**Proof of the constant.** At full rank \(H_xH_x^{\mathsf T}=I\). Repeat (38) with \(H_x\) in place of \(Z_x\) and \(Q_x=H_x^{\mathsf T}\) of norm one. In fact \(\dot H_x H_x^{\mathsf T}\) is already skew. For horizontal \(v\),
\[
    \sum_e \|\dot D_e^{\,\rm loc}\|_{\rm F}^2\ge
          2\sum_e |v_e-(d_U\alpha)_e|^2\ge2\|v\|^2.
\]
Taking \(v=\nabla f\), (36) and integration give (45) once the differentiations are justified.

**Proof of admissibility.** Let \(l_x\) be the least singular value of \(Z_x\) as a map onto \(\mathbb R^3\). At a fixed \(x\), conditional on the endpoints at \(\pm1/B\), use the \(k\) private links of §10.3. If \(l_x<u\), one unit direction gives absolute coordinates at most \(u\) for *all* \(k\) columns. The strip bound with a mesh-\(u\) net now gives
\[
          \Pr\{l_x<u\}\le C_k u^{-2}(C\sqrt B\,u)^k
                     \quad(0<u<c/\sqrt B).                     \tag{46}
\]
In particular there is no rank failure almost surely. For the sharper moment constant needed below, the loss of \(B\) from this net can be avoided as follows.

For any deterministic \(3\times k\) matrix \(Z\) of rank three, select two columns \(z_i,z_j\) of largest parallelogram area. Let \(a\) be their unit normal. Then
\[
                   |a\cdot z_l|\le C_k l_{\min}(Z)
                       \qquad\text{for every }l.               \tag{47}
\]
Indeed the maximal absolute three-column determinant is at most the product of the three singular values, by orthogonal projection onto the three input coordinates or by Cauchy–Binet. The sum over unordered pairs of squared areas is the sum of the products of pairs of squared singular values, by summing the two-row minors in Cauchy–Binet. Thus the largest area is at least the product of the two largest singular values divided by \(\sqrt{\binom{k}{2}}\). Divide the determinant by that area. For rank two the statement holds with a normal to its span; rank below two has probability zero by (46). Sum over the possible maximizing pairs, condition on the pair, and use the independent strip bounds on the remaining \(k-2\) columns. In this order one uses the implications of maximality and then drops the maximality condition. It follows that
\[
                \Pr\{l_x<u/\sqrt B\}\le C_k u^{k-2},
             \qquad \mathbb E_\mu l_x^{-p}\le C_{k,p}B^{p/2}
                       \quad(0<p<k-2).                         \tag{48}
\]
The same tail bounds hold conditional on the time endpoints. Haar nullity also follows since \(\psi_0>0\) on the compact product.

Here are derivative details. Regularize \(H\) by \(H_\delta=(ZZ^{\mathsf T}+\delta I)^{-1/2}Z\), \(\delta>0\). Its first differential in a matrix direction \(P\) is bounded by \(C\|P\|_{\rm F}/l_{\min}(Z)\), uniformly in \(\delta\). One verification uses
\[
             H_\delta={2\over\pi}\int_0^\infty
                    (ZZ^{\mathsf T}+(\delta+t^2)I)^{-1}Z\,dt
\]
by scalar integration on each eigenvalue. With \(R\) the inverse in the integral, the three differentiated terms are \(RP,-RPZ^{\mathsf T}RZ,-RZP^{\mathsf T}RZ\). Use \(\|Z^{\mathsf T}RZ\|\le1,\ \|RZ\|\le(l_{\min}^2+\delta+t^2)^{-1/2}\) and the inverse norm for \(R\), then integrate. A cruder second differential bound \(C_k(1+l_{\min}^{-5})\) suffices here. Differentiate the terms once more, using at most three inverse factors, bounded \(Z\), and the integrals of \((l_{\min}^2+t^2)^{-j}\) for \(1\le j\le3\). All loop derivatives up to second order are bounded at these fixed lengths. For products of two frames use \(2/(l_x l_y)\le l_x^{-2}+l_y^{-2}\). Equation (48) with \(p=10\) therefore gives convergence through two derivatives in \(L^2(\mu)\) by dominated convergence. At fixed volume the weighted and Haar norms are equivalent. Thus the multipliers applied to the smooth vectors in (45) are in the operator domain, and the product rule is justified by the regularizations. For the vacuum first derivative form the sharper differential bound uses only \(p=2\), giving \(CB\) per entry since each involves only boundedly many links. This establishes admissibility with a size-independent first moment.

**Free comparison.** For the three free colors use linear fluxes in \(Z_x\) and identity adjoint transport between the two frames. The \(k\) squares at a site have disjoint links, with the stems cancelling. In each color the joint covariance of the \(k\) fluxes is bounded above and below by positive numerical multiples of \(I\). For the lower bound, any linear combination of the elementary square boundaries has squared link norm four times the squared coefficient norm by disjointness. It is divergence free, has zero constant mode, and the oscillator covariance is at least \(1/(2\sqrt{12})\) on this space. For the upper bound use the curl Fourier estimate in §10.4 and fixed \(k\). For a unit direction \(a\), the remaining coordinates \(a\cdot z_l\) given the two columns of (47) have a joint Gaussian density bounded by \(C_k\), uniformly in those values and that direction. Indeed the three rows are independent with the same covariance, and each conditional covariance has the same lower bound by minimizing the full quadratic form over the two eliminated components. The density argument also gives rank three almost surely. The pair selection proof of (48) now gives bounded inverse moments through order ten uniformly in \(N\). The same regularization is justified in Gaussian \(L^2\), with polynomial factors in \(Z\) harmless by Gaussian moments and Hölder, using powers strictly below 22. Products with polynomial oscillator states and the drift in the free generator are allowed by the same estimate at finite volume.

For the wave of §8 the change in each entire matrix \(Z_x\) along \(v=\nabla f\) is at most \(C_k |q|/(N\sqrt{V_N})\), as in (43). Hence the expected squared derivative of one matrix in (44) is at most
\[
       {C\over N^2 V_N}\mathbb E\{|q|^2(l_x^{-2}+l_y^{-2})\}
           \le {C'\mathbb E|q|^2\over N^2 V_N}
\]
by Cauchy–Schwarz, the inverse fourth moment, and Gaussian fourth moments. Summing gives the stated \(C/N^2\) ratio. This is a neutral comparison under the same local frame normalization.

**Limit of this step.** Equation (45) is stronger in its range of states than (40), but it tests a different function of the same local data. Its lower bound only needs full rank almost everywhere and horizontality. The ordinary polynomial test (40) is where the physical evolution prevents concentration on poorly conditioned frames. Neither result gives a lower bound on \(\mathcal E(f)/\operatorname{Var}_\mu f\). Both sides of (45) are allowed to tend to zero together.


## 12. A local second-derivative estimate relative to excitation energy

**PROVED.** There is a stronger replacement for the power loss in (42). It also permits a comparison on the *whole* form domain, including high-energy states on poorly conditioned frames. The degree needed in a local angular expansion grows only logarithmically with the volume. This step uses both the polynomial plaquette interaction and physical time.

Index individual unit left generators by \(i,j\), including the color component. Take any specified list \(\mathcal P\) of pairs \((i,j)\) with at most \(D_*\) second indices \(j\) per \(i\), \(D_*\) fixed. Put
\[
              R_*= B^2+\log(2 V_N).
\]
Then for every smooth \(f\) (even without invariance)
\[
 \boxed{\quad
  \sum_{(i,j)\in\mathcal P}\|X_j X_i f\|_\mu^2
       \le C_{D_*}\left(R_*^2\|\nabla f\|_\mu^2
                                  +\|L_0 f\|_\mu^2\right).
 \quad}                                                        \tag{49}
\]
This is a sparse subset of the Hessian. Using all pairs would invalidate the fixed \(D_*\) in this statement. Compare the volume factor in (31).

### 12.1 Two-link analyticity with no volume in the exponent

**PROVED.** Let \(x_\alpha=\exp(\alpha X_j)x\) denote motion of the indicated coordinate of a configuration, with real period \(4\pi\). For \(0<t\le1/B\), both \(K_t(x_\alpha,y)\) and \((X_i K_t)(x_\alpha,y)\) have holomorphic continuations in \(\alpha\) to \(|\operatorname{Im}\alpha|\le1\), bounded there by
\[
                            e^{C/t}K_t(x,y).                    \tag{50}
\]
This includes \(i,j\) on the same link. We prove the bound, since ordinary analyticity at fixed volume would not suffice.

Condition on all paths except the one or two links in question as in §6.1. The remaining time-dependent potential consists of the plaquettes touching these links, with norm at most \(CB^2\). As a function of each free unit quaternion it is affine separately, since an inverse is the conjugate. Drop the scalar ground energy into the positive exterior weight. We need a ratio for that fixed small product, uniformly in the other paths.

On one round three-sphere the degree \(l\) spherical harmonic space has dimension \((l+1)^2\), and \(-\Delta/2\) in (1)'s normalization has eigenvalue \(l(l+2)/8\). To recall the calculation, restricting a harmonic homogeneous polynomial in four variables to the unit sphere and using the radial Laplacian gives the eigenvalue \(l(l+2)\) for the negative round Laplacian. The three fields have round length \(1/2\), giving the indicated factor. Homogeneous polynomials split into harmonic ones plus \(|x|^2\) times degree \(l-2\) polynomials. This follows inductively by applying the Euclidean Laplacian to \(|x|^{2m}P_j\) for harmonic homogeneous \(P_j\), giving \(2m(2j+2m+2)|x|^{2m-2}P_j\). Dimension subtraction gives \((l+1)^2\), and polynomial density gives completeness. Multiplication by a coordinate moves the harmonic degree only by one up or down, by applying the Laplacian twice to its product with a harmonic polynomial. Rotation of one factor preserves the degree. Along the circle it has frequencies of absolute value at most \(l/2\) by substitution in a degree \(l\) polynomial. At each point the sum of squared moduli of an orthonormal basis is the dimension by rotation invariance and normalized measure.

Let \(P_n\) now denote total harmonic degree \(n\) on the one or two links, and \(T\) the free positive kinetic operator there. Its lower bound on \(P_n\) is \(c n^2\). For the conditional kernel evolving from its fixed endpoint use first half the time without any complex motion. At \(t/2\) its \(L^2\) norm is at most \(e^{CB^2 t}C t^{-C}\) by comparison to free heat and the polynomial dimension bound. Over the second half put weight \(\exp(\theta n)\) on \(P_n\), increasing \(\theta\) linearly from 0 to 3. The weighted multiplication operator of the potential has norm at most \(5 e^6 CB^2\). Indeed it splits into the five shifts \(-2,\ldots,2\), each of unweighted norm at most the original norm by orthogonality of the inputs and of the outputs along one shift. The free part plus the derivative of the weight is bounded above in the evolution by \(\sup_n(6n/t-c n^2)\le C/t^2\). Differentiating the squared weighted norm and integrating gives a final weighted norm at most \(e^{C/t}\) since \(Bt\le1\). For justification one can first use weights \(\exp(\theta\min(n,M))\); the same shift bounds hold, then let \(M\) increase. Step-potential approximation or the integral evolution gives the bound for the continuous fixed paths.

On each degree, imaginary rotation of size one costs at most \(e^{n/2}\) in \(L^2\) by the circle frequency bound, and the generator applied before that rotation costs at most \(n/2\). Evaluation costs the square root of the polynomial dimension. The weighted estimate thus gives absolute locally uniform convergence of the continued series and bound \(e^{C/t}\), also on a slightly wider strip. At a real point the kernel on this small product is at least \(e^{-CB^2t-C/t}\). Indeed the free kernel has mass one, and by the log Hessian estimate with zero potential its value at bounded distance from a maximum is at least the maximum times \(e^{-C/t}\). The small product has bounded diameter. Comparison of the potentials supplies the first factor. This gives (50) for each fixed exterior. The integral over exterior paths has a positive weight independent of the initial one or two links. The real-point bound therefore dominates the continued integrand by an integrable multiple of the original integrand. This proves (50) for the entire kernel, including differentiation under the integral. \(\square\)

### 12.2 Keep the energy factor under angular continuation

**PROVED.** For \(f\) in the band \(L_0\le J\), \(g=e^{tL_0}f\), put \(v_i=X_i f\). The expression \(\psi_0(x_\alpha)^2 v_i(x_\alpha)\) for real \(\alpha\) is the integral over \(y,z\) against product Haar of
\[
 \tfrac12\psi_0(y)\psi_0(z)(g(y)-g(z))
 \big[(X_i K_t)(x_\alpha,y)K_t(x_\alpha,z)
        -K_t(x_\alpha,y)(X_i K_t)(x_\alpha,z)\big].             \tag{51}
\]
This is the identity in §8.2 with the denominator cleared. In particular no claim about a zero-free complex neighborhood for the vacuum is needed.

Choose an integer \(m=\lceil B^2\rceil\) and a \(4\pi\)-periodic function \(\chi(\alpha)=c_m\cos^{2m}(\alpha/4)\), normalized with squared integral one in normalized circle measure. Define a linear operator of \(f\) with one output for each listed pair,
\[
       F_{ij}(x,\alpha)=
            \chi(\alpha)\,{\psi_0(x_\alpha)^2\over\psi_0(x)}
                                      v_i(x_\alpha).            \tag{52}
\]
Use product Haar in \(x\) and normalized circle measure in \(\alpha\). For \(u=|\alpha|\le 2\pi\), \(|\chi|\le C m^{1/4} e^{-cm u^2}\), \(|\chi'|\le C m^{5/4} u e^{-cm u^2}\), and \(\int_{u\le 1/B}|\chi|^2\ge c\). These follow from the quadratic bounds for \(\log\cos w\) near zero and its upper bound \(-c w^2\) up to \(\pi/2\), integrating for the normalizer. On the complex strip of (50) \(|\chi|\le e^{CB^2}\).

On the real circle, changing \(x\) to \(x_\alpha\) in the integrals and using \(|X_j S|\le CB\) gives
\[
 \sum_{\mathcal P}\|F_{ij}\|^2\le C_{D_*}\|\nabla f\|_\mu^2,\qquad
 \sum_{\mathcal P}\|X_j v_i\|_\mu^2
     \le C\sum_{\mathcal P}\|\partial_\alpha F_{ij}\|^2
                             +C_{D_*}B^2\|\nabla f\|_\mu^2 .    \tag{53}
\]
In detail, the squared weight after the substitution relative to \(\mu\) is \(\psi_0(x_\alpha)^2/\psi_0(x)^2\) in the original variables, between \(e^{-CBu}\) and \(e^{CBu}\). Its integral against \(\chi^2\) is between two fixed positive constants and against \(|\chi'|^2\) at most \(CB^2\). Differentiate (52) and move the terms with \(\chi'\) and \(2\chi X_j S\) to the other side. This proves both bounds.

On the complex strip, (50)–(51) instead give the estimate
\[
  \sum_{\mathcal P}\int |F_{ij}(x,\alpha)|^2\,dx
       \le C_{D_*} V_N e^{C B^2+C/t+2tJ}\,
                                       \|\nabla f\|_\mu^2 .     \tag{54}
\]
Indeed each integrand before squaring is bounded in modulus by \(e^{CB^2+C/t}\psi_0(x)\mathbb E[|g(Y)-g(Z)|\mid X=x]\) for the real process of §8.2. Integrate after conditional Cauchy–Schwarz and use the endpoint difference bound there. There are at most \(9D_* V_N\) pairs. This is where the potentially very small excitation energy survives a complex-variable estimate.

**PROVED, summation.** For each dyadic \(q=2^j\ge1\) take the Fourier block \(q\le|l|<2q\) in the convention \(\exp(i l\alpha/2)\). A shift to imaginary part \(1\) or \(-1\) and Parseval bound its squared norm by the right side of (54) times \(2e^{-q}\). Take \(q\ge C_1 R_*\) with \(C_1\) sufficiently large. Split the input at \(J=c_1 q^2\). On the lower part take \(t=A/q\) with a sufficiently large numerical \(A\), increasing \(C_1\) so \(t\le1/B\). Choose \(c_1\) small so the terms \(C/t+2tJ\) use at most \(q/4\), and \(C_1\) large enough to absorb \(C B^2+\log V_N\) into another \(q/4\). The block costs at most \(C_{D_*}e^{-q/2}\|\nabla f\|_\mu^2\). On the higher part use just (53), at cost \(C_{D_*}\int_{E>c_1 q^2} E\,d\rho_f(E)\). Charge the squared norm of the sum at most twice the sum of these bounds. Multiply by \(q^2\) for the derivative and sum over dyadic \(q\). The latter cost is at most \(C_{D_*}\int E^2\,d\rho_f(E)\) by the geometric sum. Smaller frequencies cost \(C_{D_*} R_*^2\|\nabla f\|_\mu^2\) by (53) in one step. This proves (49) by (53), first for finite spectral sums. Smooth inputs follow by convergence of spectral truncations in the operator graph norm and at fixed volume by elliptic regularity. \(\square\)


## 13. Fixed polynomial probes with a logarithmic loss, and a bounded change of kinetic form

Keep exactly the 24 elementary squares with stems in §11. Write \(l_x\) for the least singular value as there. All constants in this section are independent of \(N>50\) and \(g>0\).

### 13.1 A local inverse square

**PROVED.** For a fixed site \(x\), let \(\mathcal I_x\) be the 24 forward private links, one per square. For any scalar \(w\) on product Haar space,
\[
       \int l_x^{-2}|w|^2\,dU
           \le C\int\left(|w|^2+
                  \sum_{j:\,e(j)\in\mathcal I_x}|X_j w|^2\right)dU .       \tag{55}
\]
It suffices to work conditionally on the other links. Take \(T\) the free positive kinetic operator on just these private links. In its free heat bridge at \(\pm t\) the links are independent, and the strip proof of (48) gives
\(\Pr(l_x\le u)\le C [u\sqrt{1+1/t}]^{k-2}\) for \(k=24\). There is no volume factor. Remove the two heat factors on \(T\le J\) with \(t=(1+J)^{-1}\), exactly as for (30). This yields
\[
       \|\mathbf1_{l_x^2\le r}\mathbf1_{T\le J}\|
               \le C\min(1,[r(1+J)]^2)
                    \qquad(0<r\le1).
\]
Here \((k-2)/4>2\) and the norm is the square root of the bound on the sandwiched indicator, up to \(e^{tJ}\). The same geometric summation used in (29), now with \(r_j=2^{-j}\) and frequency \(1+T\), gives (55), bounding \(l_x^2>1\) trivially.

For a link \(e=(x,y)\) put \(a_e=1+l_x^{-2}+l_y^{-2}\). Apply (55) to \(w=\psi_0 X_i f\) at its two ends. In differentiating the product, \(|X_j S|\le CB\), and each \(i\) has at most \(6k\) specified derivative directions. Thus (49) proves
\[
      \boxed{\quad
       \int\sum_e a_e |(\nabla f)_e|^2\,d\mu
              \le C\big(R_*^2\mathcal E(f)+\|L_0 f\|_\mu^2\big).
       \quad}                                                    \tag{56}
\]
This uses a local Hardy estimate after, not before, retaining the energy factor of the remote state.

**PROVED, ordinary Wilson traces.** For every invariant \(f\) with spectral support in \([0,J]\), the original unnormalized array (35) with these fixed squares satisfies
\[
    \boxed{\qquad
       {c\over(R_*^2+J)^2}\,\mathcal E(f)
          \ \le\ \mathcal A(f)\ \le\ C\mathcal E(f).
    \qquad}                                                       \tag{57}
\]
At full rank let \(u_e=v_e-(d_U\alpha)_e\) from (38) and \(v=\nabla f\). The inverse matrices there have norms \(1/l_x,1/l_y\). In the identity \(\|v\|^2=\sum v_e\cdot u_e\), bounding \(u_e\) by (38) costs their product. **FAILED shortcut.** Applying (56) just once with the weight \(a_e\) would leave a weight on \(\|\dot G_e\|^2\) as well. To put the whole cost on \(v\), we will use a second local derivative.

**PROVED, local products on a spectral band.** Let \(v_i=X_i f\), take any fixed finite sets of generator directions \(j,h\) per \(i\), and suppose \(L_0\le J\) on \(f\). Then
\[
        \sum_{i,j,h}\|X_h X_j v_i\|_\mu^2
                    \le C(R_*^2+J)^2\|\nabla f\|_\mu^2 .        \tag{58}
\]
Here and below the constant depends on the fixed bound on the number of terms per \(i\). We give the details, including the second derivative of the denominator. Use two independent circle parameters with \(x_{\alpha,\beta}=\exp(\alpha X_j)\exp(\beta X_h)x\), including the case of motions of the same link. Use \(\chi(\alpha)\chi(\beta)\) in (52). Condition on at most three links in (50), which changes only the constants. The degree shifts are at most three, the free lower bound remains \(c n^2\), and the dimension bound is still polynomial. The two complex rotations on one degree cost at most \(e^n\) together, so weight \(e^{3n}\) still suffices. The continuation bound (54) follows with two parameters. Take \(t=1/(B+\sqrt J)\), so its exponent including the volume is at most \(C(R_*+\sqrt J)\). In a dyadic block of the maximum absolute frequency with value \(\ge q\), shift the parameter with frequency at least \(q\) by imaginary part \(\pm1\), leaving the other real. Sum the four bounds, using Parseval. At \(q\ge C'(R_*+\sqrt J)\) this gives \(C e^{-q/2}\|\nabla f\|^2_\mu\). On the real two-torus the upper norm estimate follows by change of variables as in (53) since the logarithmic ratio costs at most \(CB(|\alpha|+|\beta|)\). Consequently the sum of squared norms of mixed derivatives in the parameters is bounded by \(C(R_*+\sqrt J)^4\|\nabla f\|_\mu^2\), by summing the exponential tail with weight \(q^4\) and charging the lower part once.

For the real differentiation, the \(\alpha\) field is \(X_j\) and the \(\beta\) field is \(X_h\) transported by the first rotation, fixed at any parameter pair. Include all three axes of the second link and sum their squares to undo this orthogonal rotation. Take the \(\alpha\) derivative first, then \(\beta\), so the resulting main term is \(X_{h'}X_j v_i\) with \(h'\) the rotated axis. For terms from the ground state factor it suffices to prove \(|X_h X_j S|\le C B^4\) uniformly, including for distinct links, since \(B^4\le R_*^2\).

At fixed \(x\) apply the two-parameter continuation argument to the positive function \(\psi_0(x_{\alpha,\beta})/\psi_0(x)\) via \(T_{1/B}\psi_0=\psi_0\) and (50). Multiply by \(\cos^{2m}(\alpha/4)\cos^{2m}(\beta/4)\) with the same \(m\). The real supremum is at most a numerical constant by the first derivative bound and Gaussian localization, and the complex strip bound is \(e^{CB^2}\). Truncate to maximum frequency \(C' B^2\). The tail and its derivatives through order two are bounded by a constant by geometric summation of Fourier coefficients, using the shift in a coordinate with largest frequency. For the truncated polynomial the supremum of a mixed second derivative is at most \(C B^4\) by the elementary trigonometric Bernstein estimate. For a proof of the needed estimate, in one circle variable multiply a Laurent polynomial of degree \(n\) by \(z^n\). For the resulting polynomial of degree at most \(2n\), the maximum modulus principle inside the unit disk and on its reciprocal polynomial outside bound the Laurent polynomial at distance \(1/(2n)\) from the unit circle by \(C\) times its circle supremum. Cauchy's formula gives the derivative bound \(Cn\) there on the unit circle, and iteration in each parameter gives \(Cn^2\). At zero the localizing factors have value one and first derivatives zero. Subtracting products of the first derivatives in the logarithm gives the required bound \(C B^4\) on \(X_h X_j S\).

For the remaining product terms in the mixed derivative of (52), derivatives of \(\chi\) charge at most \(CB\) per parameter in norm by (53), first derivatives of \(S\) cost \(CB\), and first derivatives of \(v_i\) in the finitely many directions cost \(C(R_*+\sqrt J)\|\nabla f\|_\mu\) after summing by (49). The mixed derivative of the ground state factor thus costs at most \(C R_*^2\) times the undifferentiated norm. The real lower bound on the integrated weight follows as in (53) on the two intervals of radius \(1/B\). This proves (58).

Apply (55) twice to bound the integral of \(l_x^{-2}l_y^{-2}|v_e|^2\). For this application the two sets of private links must not change the opposite singular values. We explain the choice of loops to ensure it. Use the **same** \(k\) offsets \(2j\) along direction 3 and the same positive \(12\) square at every site, as already specified. For neighbors in direction 3 the planes of the two stacks differ by an odd step, with no collision by the size assumption. For neighbors in direction 1 choose the private links in direction 1 for both stacks. These are not shared by the adjacent squares. For neighbors in direction 2 instead choose the private links in direction 2 for both stacks. Again they are not shared. Each private link is on just one selected square of its own stack. Stems are all in direction 3, so unaffected. Each application of (55) permits this choice by the identical private-link proof. Thus the second application differentiates no inverse weight from the first. Apply them to \(\psi_0 v_i\) and use (49), (58), and \(|X_h X_j S|\le C B^4\) in the product rule. We get
\[
   \int\sum_{e=(x,y)} l_x^{-2}l_y^{-2}|v_e|^2\,d\mu
                 \le C(R_*^2+J)^2\|\nabla f\|_\mu^2 .           \tag{59}
\]
For the lower bound in (57) use \(|u_e|\le C(l_x l_y)^{-1}\|\dot G_e\|_{\rm F}\) directly in the pairing, and (59) on \(v_e\). Divide by the gradient norm if nonzero. The upper bound uses the bounded derivatives of the fixed loops with bounded overlap under translation. This completes (57). The factor \(1/k^2\) is absorbed into a numerical constant here since \(k=24\).


### 13.2 Fixed Lipschitz probes with comparison down to the first excitation

**PROVED.** Keep the same \(Z_x,H_x\) as in §11. At each link define
\[
 b_e=\left(1+\operatorname{Tr}(Z_xZ_x^{\mathsf T})^{-1}
               +\operatorname{Tr}(Z_yZ_y^{\mathsf T})^{-1}\right)^{-1/2},
 \qquad
               F_e=b_e H_x^{\mathsf T} R_e H_y .                \tag{60}
\]
The traces here are of the inverse matrices. Set \(F_e=0\) on rank failure. These are bounded, locally supported, gauge-invariant functions with uniformly bounded first derivatives almost everywhere. Put
\[
                 \mathcal Q(f)=\sum_{e,j,l}
                  \|[[K,f],(F_e)_{jl}]\psi_0\|^2 .
\]
Then on the physical space, for every \(f\) in the band \(L_0\le J\),
\[
       {c\over R_*^2+J}\mathcal E(f)
                  \le\mathcal Q(f)\le C\mathcal E(f).            \tag{61}
\]
Moreover the relaxation rate defined by **this sum of squares itself** satisfies
\[
 \gamma_{\mathcal Q}:=\inf_{\mu f=0,\ \|f\|_\mu=1}
                              \mathcal Q(f),\qquad
 \boxed{\quad {c\,\gamma\over R_*^2+\gamma}
                      \le\gamma_{\mathcal Q}\le C\gamma .
        \quad}                                                  \tag{62}
\]
Here and in this definition use smooth invariant functions or their closure in the form norm. No positive multiple of the original kinetic term is added to \(\mathcal Q\). For fixed \(g\), the possible loss in the lower estimate is only \(O((1+\log N)^2)\), in boxes of every size \(N>50\). Even for \(B=O(\log N)\) it is at most \(O((1+\log N)^4)\), using the upper bound on \(\gamma\) after (34). The free ratio on the same fixed probes is at most \(C/N^2\).

**Proof of regularity.** We have \(a_e\le b_e^{-2}\le3a_e\). Regularize all occurrences of \(ZZ^{\mathsf T}\) by adding \(\delta I\) as in §11. In differentiating \(\operatorname{Tr}(ZZ^{\mathsf T}+\delta I)^{-1}\) in direction \(P\), the norm of its differential is at most \(C(l_{\min}^2+\delta)^{-3/2}\|P\|_{\rm F}\). Indeed the gradient matrix up to sign is \(2(ZZ^{\mathsf T}+\delta I)^{-2}Z\), and one may use the singular values. The factor \(b_e^3/2\) in the differential of the outer function absorbs this cost. The first differentials of \(H\) from §11 are absorbed by \(b_e\le(l_{\min}^2+\delta)^{1/2}\) at either end. Hence all regularized probes are uniformly Lipschitz and converge everywhere to (60). On the full-rank set their second derivatives are bounded by \(C(1+l_x^{-6}+l_y^{-6})\) uniformly for \(0<\delta\le1\). For example differentiating the inverse trace twice uses at most three inverse factors, squaring the first derivative costs at most the sixth inverse power, and the frame derivatives were bounded in §11. Use (48) with \(p=12\) for convergence in the second derivative norm. This proves (36) also for (60). The upper form bound in (61) follows by bounded overlap and the first derivative bound.

**Proof of lower estimates.** For every pair of invariant smooth functions \(f,h\) the pointwise argument of (38) gives
\[
 \begin{split}
      |\langle\nabla h,\nabla f\rangle_\mu|
       &\le C\left(\int\sum_e a_e|(\nabla h)_e|^2\,d\mu\right)^{1/2}
                                                      \mathcal Q(f)^{1/2}\\
       &\le C\left(R_*^2\mathcal E(h)+\|L_0 h\|_\mu^2\right)^{1/2}
                                                      \mathcal Q(f)^{1/2}.
 \end{split}                                                     \tag{63}
\]
Indeed in \(H_x\dot F_e H_y^{\mathsf T}R_e^{\mathsf T}\) the term from differentiating \(b_e\) is exactly \(\dot b_e I\), which has zero skew part. The other terms have skew part \(b_e J(v_e-(d_U\alpha)_e)\) for \(v=\nabla f\) and the normalized frames. Pair with the horizontal \(\nabla h\) to drop \(d_U\alpha\), then use Cauchy–Schwarz and (56). This is the advantage of keeping a *single* common factor on the two frames. Taking \(h=f\) gives (61). Taking \(h=L_0^{-1}f\) on the mean-zero invariant space gives
\[
     2\|f\|_\mu^2\le C(R_*^2/\gamma+1)^{1/2}
                                    \|f\|_\mu\,\mathcal Q(f)^{1/2}.
\]
The inverse exists at each finite volume and maps smooth mean-zero functions to smooth functions by elliptic regularity. This proves (62). The form is closable. On the open set of full rank at every site its pointwise matrix bounds a positive multiple of the horizontal metric on each compact subset, by the skew calculation. A form-Cauchy sequence of invariant functions tending to zero in \(L^2\) therefore has gradients tending locally to zero there by distributional differentiation. The limits of their measured derivatives vanish on the exhaustion, which has full measure. This justifies the equivalent use of the closed domain.

On free colors the same \(b_e,H_x\) are functions of the linear fluxes with identity transporter. The bound on their combined first derivative with respect to the flux matrices is numerical, also for unbounded matrices since the first differential estimates did not require an upper bound on \(Z\). On the transverse wave of §8 each column changes by at most \(C |q|/(N\sqrt{V_N})\), so \(\mathcal Q(f)\le C\mathcal E_{\rm free}(f)/N^2\). That wave attains the original singlet gap. It is an admissible trial function by smooth cutoff in the Gaussian norm, since the combined gradients are bounded. This disproves the lower comparison in (62) for three free colors. It disproves (61) as well. The same wave and (43) at \(d=1\) violate (57).

**ARGUED, meaning.** This is a comparison for the actual pure gauge ground probability. The fields generating \(\mathcal Q\) are gradients of a finite list of scalar magnetic readings in each cell. On the free theory their action on a long wave loses two powers of length in the squared norm. The nonabelian estimates restrict *every* physical excitation, without deleting a putative slow sector, but permit a slow mode whose motion changes these readings at a rate proportional to its own small energy. We have not proved a volume-independent lower bound for either infimum.


## 14. All four periods arbitrary. A volume-independent inequality for the isotropic Wilson law

**PROVED.** There is a second application of the scalar reconstruction, now with **fixed polynomial probes, a constant independent of every period, and no spectral cutoff needed for the explicit source family below**. It concerns response of the Euclidean Wilson probability itself. All four periods can be as small as four. This comparison has no Hamiltonian time interpretation built into it.

Let \(d\nu=Z^{-1}\exp(\sum_p\beta_p W_p)dU\), \(|\beta_p|\le\beta,\ B=1+\beta\), on the four-dimensional torus. All links and all four directions enter. Put
\[
   S=\tfrac12\sum_p\beta_p W_p,\qquad
   L=-\Delta/2-\nabla S\cdot\nabla,\qquad
   \mathcal E_\nu(f)=\tfrac12\|\nabla f\|_\nu^2 .
\]
This \(L\) is the symmetric auxiliary field diffusion. It has constants as kernel and a positive gap at each fixed volume by ellipticity and connectedness. Define \(G_e\) by (35) using just **eight** unit \(12\) squares based at the offsets
\[
             i e_3+j e_4,\qquad 0\le i,j\le3,\quad i+j\text{ even},
\]
from the base of the frame. Use stems first in direction 3 and then 4, retraced on return. The resulting \(G_e\) are fixed differences of traces of closed walks, each of length at most 34. For any smooth invariant scalar \(f\) write
\[
       \mathcal R(f)={1\over64}\sum_{e,i,j}
              \int|\nabla (G_e)_{ij}\cdot\nabla f|^2\,d\nu .
\]
Then
\[
 \boxed{\quad
     c\,\|\nabla f\|_\nu^4
        \le \mathcal R(f)
                \big(B^4\|\nabla f\|_\nu^2+\|\nabla L f\|_\nu^2\big),
           \qquad \mathcal R(f)\le C\|\nabla f\|_\nu^2 .
       \quad}                                                  \tag{64}
\]
For example on the entire invariant band \(L\le J\) this is a lower comparison with factor \(c/(B^4+J^2)\). The proof will also give the following response estimate. Change the logarithmic Wilson weight by a multiple of
\[
     A=\sum_p c_p(W_p-\nu W_p),\qquad c_p\in\mathbb R
\]
with arbitrary signs and support. Let \(u\) minimize the mean squared speed of an infinitesimal change of link variables producing this density derivative. More precisely the velocity field solves \(\int\nabla H\cdot u\,d\nu=\int H A\,d\nu\) for all smooth tests \(H\), and minimizes \(\int |u|^2\,d\nu\). Then
\[
  \boxed{\quad {1\over64}\sum_{e,i,j}\mathbb E_\nu
                    |u\cdot\nabla (G_e)_{ij}|^2
              \ge c B^{-6}\,\mathbb E_\nu |u|^2 .\quad}         \tag{65}
\]
Thus in particular at \(\beta=4\) every change of plaquette couplings, even a collective wave on the whole torus, has a fixed fraction of this squared response visible in the joint list of local neutral readings. The square is taken **before** expectation. This does not lower bound the squared changes of the means.

**Proof of (64).** For the eight columns at a site use the private links of §13.1. For neighboring sites displaced along 1 or 2, take private links along that same coordinate on both stacks. For neighbors displaced along 3 or 4 the two translated offset lists do not meet. Indeed equality would require a difference of one modulo the period in one coordinate and zero in the other. In the four consecutive offsets a nonzero difference congruent to \(\pm1\) is odd, including at period four, contradicting the equal parities of the two offset sums. Neither type of private link occurs on the stems. The Haar argument (55) still applies. In that argument eight columns give exponent \((8-2)/4=3/2\) in place of 2 in the operator norm. The geometric sum has exponents \(-1/2\) and \(1\), still summable in both indices. The proof conditions on independent *Haar heat* links for this intermediate estimate, without claiming independence in the Wilson law. Full rank almost surely follows in the same argument, or from absolute continuity.

For the derivatives needed in the two applications of (55) there is now a local estimate. Use individual generators \(X_i\), \(S_i=X_i S\). The commutator
\[
         [X_i,L]=-\sum_j (X_i S_j)X_j-\sum_j S_j [X_i,X_j]
                       =\sum_j A_{ij}X_j
\]
uses bi-invariance of the kinetic Laplacian. Each entry has absolute value at most \(CB\), with bounded numbers in each row and column, since distinct links must share a square and brackets occur only within a link. Its matrix norm is at most \(CB\) by Cauchy–Schwarz. Integration by parts gives
\[
 \begin{split}
 \tfrac12\sum_{i,j}\|X_j X_i f\|_\nu^2
         &=\sum_i\langle X_i f,L X_i f\rangle_\nu
           \le 2\|L f\|_\nu^2+CB\|\nabla f\|_\nu^2,\\
 \sum_{i,j,h}\|X_hX_j X_i f\|_\nu^2
         &\le C\big(\|\nabla L f\|_\nu^2+B^2\|\nabla f\|_\nu^2\big).
 \end{split}
\]
For the second line apply the first to every \(X_i f\), bound \(\sum_i\|L X_i f\|_\nu^2\) by \(2\|\nabla L f\|_\nu^2+CB^2\|\nabla f\|_\nu^2\), and use \(B\|L f\|_\nu^2\le(B/2)\|\nabla f\|_\nu\|\nabla L f\|_\nu\). For \(\exp(S)/\sqrt Z\) replacing \(\psi_0\) in (59), the relative first and second derivatives are bounded by \(CB\) and \(CB^2\) directly from the plaquettes. Thus the double Hardy bound gives
\[
       \int\sum_{e=(x,y)} l_x^{-2}l_y^{-2}|(\nabla f)_e|^2 d\nu
                 \le C(B^4\|\nabla f\|_\nu^2+\|\nabla L f\|_\nu^2).
\]
Use (38) in the pairing with \(\nabla f\), just as for (59), to obtain (64). The upper bound counts a bounded number of fixed walks through each link. In this argument it is the local Hessian of the actual density that removes the volume loss in (57).

**Proof of (65).** The minimum is attained by \(u=\nabla f/2\) with \(f=L^{-1}A\) on mean-zero functions, since integration by parts gives feasibility and every difference of feasible velocities is orthogonal to gradients. Invariance follows by uniqueness of the mean-zero solution. We give a volume-independent bound on its frequency quotient.

First, conditional on all other links a real linear function \(q\mapsto v\cdot q\) of the unit quaternion on one link has variance at least \(c B^{-2}|v|^2\). For \(|v|=1\), the set \(|v\cdot q-b|<r/B\) corresponds to a polar angle interval of length at most \(C\sqrt{r/B}\) uniformly in \(b\). This follows from \(\cos a-\cos(a+h)=2\sin(a+h/2)\sin(h/2)\ge 2\sin^2(h/2)\) for \(0\le a\le a+h\le\pi\). The angle bound after (34) applies by (3), so for small fixed \(r\) the interval has probability at most \(1/2\). Take \(b\) the mean. Also the total mean squared distance of that quaternion from its conditional mean is at least \(c/B\). A ball of Euclidean radius \(r/\sqrt B\) has conditional probability at most \(Cr^3\) by ball averaging, since a nonempty intersection with the sphere is contained in a cap of twice that radius. This also holds for any fixed orthogonal transform of the quaternion.

Partition links into a bounded number of classes, no two in a class sharing a plaquette, by greedy coloring of the bounded-degree conflict graph. Given the complement of one class its links are independent and \(A\) is additive in them. On link \(e\) its linear coefficient is \(v_e=\sum_{p\ni e} c_p a_{p,e}\), with each \(a_{p,e}\) a unit quaternion from the other three links and the trace pairing. A private link of a square with largest \(|c_p|\) at \(e\) occurs in no other term of that coefficient, since two different incident squares share just \(e\). Conditional on the rest it enters \(a_{p,e}\) by an orthogonal transformation. The distance estimate therefore gives
\(\mathbb E|v_e|^2\ge c B^{-1}\sum_{p\ni e} c_p^2\), since there are at most six terms. Take expected conditional variances for each class, sum and divide by the number of classes. Together with differentiating the plaquettes this gives
\[
        \|A\|_\nu^2\ge c B^{-3}\sum c_p^2,\qquad
        \|\nabla A\|_\nu^2\le C\sum c_p^2.
\]
Now \(\|A\|^2=\frac12\langle\nabla f,\nabla A\rangle\) and hence \(\|\nabla L f\|_\nu=\|\nabla A\|_\nu\le C B^3\|\nabla f\|_\nu\), including the trivial zero source. Apply (64). \(\square\)

**PROVED, discrimination and its extent.** On a four-dimensional free Gaussian gauge field, take nonzero transverse oscillators in the field measure with precision \(\omega(k)^2\) on each momentum, dropping constants and pure gauges. Take the real transverse wave of §8 varying along direction 1. Its centered square in three colors has auxiliary diffusion eigenvalue \(\omega_1^2\) with kinetic form \(\|\nabla f\|^2/2\), by the Gaussian differential operator. Use linear \(12\) curls in (35) and identity transport. Each curl has bounded variance by its multiplier of norm at most \(\omega\), and each change along the normalized wave is at most \(C/(N\sqrt{\#\text{sites}})\) on equal periods \(N\). The Gaussian calculation of (43) now gives \(\mathcal R(f)\le C N^{-2}\|\nabla f\|^2\). This violates (64) for every fixed \(B\) at large \(N\). The countertest for (64) uses a square of a wave, which has cross terms between distant plaquettes. I have not shown a free violation restricted to the single-plaquette source family in (65).


### 14.1 Exact reconstruction of the velocity by local neutral motions

**PROVED.** In (65) the field \(u\) itself can be written exactly as
\[
       u(U)=\sum_{e,i,j} c_{eij}(U)\,\nabla (G_e)_{ij}(U),
       \qquad
       \mathbb E_\nu\sum_{e,i,j}|c_{eij}|^2
                         \le C B^6\,\mathbb E_\nu|u|^2 .        \tag{66}
\]
This is for *every* real assignment of plaquette source coefficients, including a constant, a long Fourier wave or two separated groups of sources. The 64 motions per link are fixed, regardless of the source, periods and coupling. Even for a completely general smooth invariant source \(A\) of mean zero, the bound is \(C(B^4\|u\|_\nu^2+\|\nabla A\|_\nu^2)\).

In fact let \(v\) be any horizontal field. For each \(e\) define its coefficient matrix by the Frobenius pairing against a real \(8\times 8\) matrix \(Y\),
\[
     c_e:Y=\tfrac12 J(v_e):
       \operatorname{skew}(Q_x^{\mathsf T}Y Q_y R_e^{\mathsf T}).
\]
The matrix \(Q\) here is the right inverse in §10.1. On rank failure set the coefficients zero. For any tangent variation \(w\), (38) gives
\[
  \sum_e c_e:\mathrm dG_e(w)
       =\sum_e v_e\cdot(w_e-(d_U\alpha(w))_e)
       =\sum_e v_e\cdot w_e.
\]
The last equality uses horizontality of \(v\), with no condition on \(w\). This proves the synthesis identity. Each matrix of coefficients is gauge invariant for equivariant \(v\), by orthogonal change of the two site frames in the defining pairing. Its squared norm is at most \(C|v_e|^2/(l_x^2l_y^2)\). Set \(v=u\) and use the double Hardy bound in §14 and the estimates on \(A\) there. This proves (66). In particular for any smooth observable \(H\), \(\operatorname{Cov}_\nu(H,A)\) equals the sum of the mean products \(c_{eij}\nabla(G_e)_{ij}\cdot\nabla H\).

**Scope.** Only \(u_e\) and a bounded neighborhood of \(e\) are used to obtain \(c_e\). The unknown dependence of \(u_e\) itself on a distant source remains. The norm control concerns coefficients after the actual field is sampled. It would be wrong to replace them by fixed numbers or to infer decay of the covariance from the support of the generators. The same synthesis for (57) has cost \(C(R_*^2+J)^2\) on gradients in the stated band. In either theory a corresponding bounded-cost synthesis on the soft free singlet is impossible by pairing it with its own gradient and using Cauchy–Schwarz and (43) or the last calculation of §14.

### 14.2 A counterexample in the actual law to dropping the frequency restriction

**PROVED.** Even on one fixed finite torus, an estimate
\(\sum_j\|\nabla G_j\cdot\nabla f\|^2\ge c\|\nabla f\|^2\) with \(c>0\) for *all* smooth invariant \(f\) is false for every fixed finite family of smooth invariant scalar multipliers \(G_j\). This applies to the unnormalized polynomial probes in (57) and (64), for the actual interacting probabilities at \(g=1\) and \(\beta=4\) as well as at any finite positive coupling.

At the identity field every first derivative of an invariant scalar vanishes, since simultaneous conjugation fixes the field and the only invariant vector of the adjoint action on each link is zero. The same holds along its compact gauge orbit. For any \(\delta>0\) there is an invariant neighborhood of that orbit on which \(\sum_j|\nabla G_j|^2<\delta\), by continuity and invariance of the sum. Choose a nonnegative smooth bump supported near identity in this neighborhood, positive at identity, then average it over all gauge transformations. It is nonconstant if the neighborhood is chosen proper, since some plaquette traces differ from their value at identity. Its squared gradient has positive integral by connectedness and positivity of the density, and it vanishes outside the neighborhood. Subtract its mean. Cauchy–Schwarz gives the tested ratio at most \(\delta\). This is an actual field counterexample to that unrestricted strengthening. It leaves (45) untouched because the normalized frames need not be continuous at the identity, and it says nothing about uniform bounds on a fixed low band. In particular it does not settle removal of the logarithm in (57).


## 15. Test every remaining part of a physical signal at arbitrary late times

**PROVED.** Return to the Hamiltonian exactly as in (1). The following version applies after an arbitrarily long preparation, without first projecting the signal to a spectral band. For a nonzero real centered invariant reading \(A\) write
\[
   f_t=e^{-tL_0}A,\quad
   C_A(u)=\langle A,e^{-uL_0}A\rangle_\mu,\qquad
   m_A(u)=-C_A'(u)/C_A(u).
\]
In the stationary physical Euclidean evolution \(f_t\) is the conditional prediction of \(A\) a time \(t\) ahead from the slice. It has squared norm \(C_A(2t)\), the actual connected pair at that separation. At age \(t\) the squared change of this prediction along the local scalar gradient of \(G\) is measured by \(\|\nabla G\cdot\nabla f_t\|_\mu^2\). The velocity used here is the ordinary gradient of the scalar reading, not a chosen change of the transfer eigenvalues.

For the fixed bounded Lipschitz measurements (60), for every \(t>0\),
\[
   {c\over R_*^2+m_A(2t)}
    \le {\int_t^\infty\mathcal Q(f_u)\,du\over C_A(2t)}
    \le C.                                                       \tag{67}
\]
For the unweighted orthonormal frames of (45) the analogous ratio with the sum there is at least 2. For the ordinary trace differences in (39) there is a **numerical** lower bound
\[
    \boxed{\qquad
          {\int_t^\infty\mathcal A(f_u)\,du\over C_A(2t)}
                 \ge c \qquad(t\ge 1/B,\quad m_A(0)\le M B).
          \qquad}                                               \tag{68}
\]
Here \(M\) is any fixed positive number. Choose \(J=(M+4)B\) in (39) and \(k\) the least integer meeting that lower bound with \(C_4\) sufficiently large. The stated geometric room for the loops is required. The same loops work at all these ages, on every such signal. For (67)–(68) time is in units \(a/g^2\). The integral runs forward from \(t\), so early times cannot pay for the bound at a late \(t\).

**Proof.** By the spectral theorem, on the mean-zero subspace,
\[
     \int_t^\infty \|\nabla f_u\|_\mu^2 du=C_A(2t),\qquad
     \int_t^\infty \|L_0 f_u\|_\mu^2du
                         =\tfrac12 m_A(2t) C_A(2t).
\]
At finite volume the only constant contribution is absent. No rate uniform in the box is used. Apply (63) to \(h=f=f_u\) and Cauchy–Schwarz in \(u\) to obtain (67). The other fixed-frame statement follows by integrating (45).

For (68) consider the common bad event \(\mathcal B\) of (41). At every \(u\) split \(f_u\) at \(J\). On the lower piece apply (41) with error at most \(1/16\); on the higher piece charge the entire squared gradient. After time integration the high piece costs at most \(e^{-2Jt}\|A\|_\mu^2\). Jensen's inequality gives \(C_A(2t)\ge e^{-2MBt}\|A\|_\mu^2\). Thus the integrated squared gradient on \(\mathcal B\), divided by \(C_A(2t)\), is at most \(2/16+2 e^{-8}<1/2\). Apply (37) to the whole gradient on the good event. This proves (68).

For the free singlet wave, \(f_u\) is a scalar multiple of the original wave at every time. Its ratios are at most \(C/N^2\) in (67) and \(C d^3/N^2\) in (68), by the same integration. This includes preparations with \(t\) of order \(N\) or larger. Also, adjoining an independent neutral oscillator and letting the measurement list act only on the gauge variables violates (68) for the centered first oscillator mode of energy at most \(MB\). Its prediction has strictly positive squared norm and all the indicated directional derivatives vanish. This is a direct check on the added-mode issue in the brief. A mode coupled to the measured links need not have this property.

**FAILED as a decay bound.** The estimates control accumulated motion relative to the remaining prediction, even arbitrarily far down its tail. They need not put a fixed fraction of it in a bounded interval following the preparation. For instance an individual eigenmode of energy \(\lambda\) contributes the fraction \(1-e^{-2\lambda s}\) of its integrated response in the next interval of length \(s\), however well (68) holds. The first missing dynamical information here is where in time the measured motion occurs. I have not proved short-time concentration for the actual Wilson dynamics.


**PROVED, fixed polynomial version of (68).** With the very same \(t,M,A\) hypotheses, but just the 24 squares and fixed trace differences of (57), \(N>50\),
\[
 \boxed{\qquad
    {c_M\over (B^2+\log(2 V_N))^4}
        \le {\int_t^\infty\mathcal A(f_u)\,du\over C_A(2t)}
        \le C .
 \qquad}                                                        \tag{69}
\]
Use the weighted norm of \(\nabla f_u\) in (59), also integrated in \(u\) from \(t\) on. For the band \(0\le L_0\le B\) its square root is bounded by \(C(R_*^2+B)C_A(2t)^{1/2}\). On \(2^j B<L_0\le 2^{j+1}B\), \(j\ge0\), the corresponding bound is
\[
        C(R_*^2+2^{j+1}B)
                 \min(1,e^{(M-2^j)Bt}) C_A(2t)^{1/2}
\]
by (59) and the integrated energy formula and Jensen bound just used. The sum of these norms is at most \(C_M R_*^2 C_A(2t)^{1/2}\). The series converges in the weighted norm, with the correct limit by restriction to sets bounded away from rank failure. Pair (38) with the full gradient and use Cauchy–Schwarz over time and field as in (57). This gives the lower bound. The upper one follows by bounded overlap. Thus for instance at **\(g=1\)**, on every cube of side \(N>50\), the loss in this particular fixed list of ordinary scalar probes grows at most as the fourth power of a logarithm, whereas the free color singlet makes the ratio \(O(N^{-2})\). The denominator is the actual surviving correlation, not its contact value.


## 16. What remains to attack

**FAILED.** If one tries to deduce rapid decay directly by integrating (36) and undoing the time integral with positivity, the eigenmode computation in §15 defeats that inference. It is a calculation of the limitation of this proof. It is not a construction of arbitrarily low eigenvalues of pure Yang–Mills. The only actual-law counterexample in §14.2 concerns the stated unrestricted comparison of squared gradients with finitely many smooth probes. That argument applies to every choice of those probes, at a single fixed volume and for all smooth invariant multipliers as the test domain. It uses neither a prior obstruction nor a claim about a low band. Taking the normalized frames in §11 or restricting the domain as in (57) changes its hypotheses.

**GUESS for the next calculation.** Try moving the *test vectors* of (38) through physical time, not just translating the unknown prediction. For example put \(b_G(u)=(\nabla G\cdot\nabla f_u)\psi_0\) for the fixed ordinary probes. Determine how much of the sum in (69) is retained by \(e^{-\tau D}b_G(u)\) at a fixed positive \(\tau\), with a bound relative to that very sum. This asks for the energy distribution of the response to the local motion. It is different from measuring \(f_{u+\tau}\). In differentiating \(b_G\) the hard term is the Hessian of \(f_u\) with one local and one unrestricted index. For each probe one index is fixed near the probe, but summing over probes and the other index costs the *full* Hessian. Formula (31) loses a factor of volume and the sparse estimate (49) cannot be used on all those pairs. A possible attack is to keep the signed mixed term in (23) via the equation for \(X_i S\), \(L_0(X_i S)=-X_i V\), obtained by differentiating the ground equation with a commuting invariant generator. The right hand side is local. A bound on this smoothed response would itself still require a dynamical argument to control the distribution in §15. I do not regard this job as exhausted.

## 17. Two different time intervals

**ARGUED, working question.** At the start of this continuation the estimate (69) has two limitations. It integrates over an unbounded future and it measures a response immediately at its creation. Giving this response a time of its own amounts to propagating \(b_G(u)\), as proposed in §16. The distinction matters. For a single eigenfunction the first time dependence is known exactly even if the second one is unknown. I will keep the two variables separate. The test on free colors is still the neutral square in §8.

### 17.1 A choice of shorter loops, including on small tori

Use every spatial period at least four. At each site \(x\) take the twelve unit squares incident to \(x\), each starting at \(x\), going first in the lower-numbered direction of the two and using all four sign choices. Use \(Z_x\) as in §10 with these \(k=12\) columns. Two lists of scalar probes will be used:
\[
    G_e=Z_x^{\mathsf T}R_e Z_y,\qquad
    D_e^{\,\rm loc}=H_x^{\mathsf T}R_e H_y,\qquad
    H_x=(Z_x Z_x^{\mathsf T})^{-1/2}Z_x,\qquad e=(x,y).
                                                                  \tag{70}
\]
The ordinary reading uses traces of length at most ten. The second list is a function of ordinary traces of length at most ten, with the same convention at rank failure as in (44). No stems of length growing with the box are used.

**PROVED, private variables.** For \(y=x+\hat a\) there are eight columns at each end with a private link appearing nowhere else in either list, including the connecting link as a separate exclusion. At \(x\) take the four squares perpendicular to \(a\) and the four using \(-\hat a\). In the first four use a link parallel to one of the two directions and displaced by the other signed step. In the second four use the link parallel to \(a\) displaced by the other signed step. At \(y\) use the perpendicular squares and those using \(+\hat a\), with the same rule. Within one star, a displaced edge identifies its plane and the two signs. A displaced perpendicular edge in the plane through \(x\) is absent from the perpendicular plane through \(y\), and a square through \(y\) in a plane containing \(a\) could have a perpendicular edge in the plane through \(x\) only incident to \(x\). The chosen longitudinal edges have distinct longitudinal intervals on the far sides of the two sites. The period bound keeps all these distinctions. This also proves the one-site private-link property for all twelve columns separately. This is a geometric argument, with no enumeration assumed.

**PROVED, domains.** Use any positive slice density obeying (3) with \(B\) there replaced by \(b\ge1\), in particular a bridge density with \(b=B+1/t\) between times \(-t,t\). Conditional on all but one private link, the corresponding column is the imaginary part of a unit quaternion after an orthogonal change of its four coordinates. The strip proof in §10.3 applies. For \(m\) columns with private variables in this sense, the probability that their least singular value is below \(u/\sqrt b\) is at most \(C_m u^{m-2}\) for \(0<u<1\). Indeed the null set of rank below three follows by conditioning on three private links against Haar. In (47) fix the two selected columns, drop their maximality after bounding the remaining coordinates and integrate the remaining private variables successively. Each conditional strip bound is uniform in all the others. No independence assumption is needed here or below.

Thus for the full list in (70), (48) holds for \(p<10\). For the second derivative of the regularization in §11 one can improve the crude bound there to \(C/l_{\min}^2\) per pair of unit matrix directions. In the integral in that proof put \(d=(l_{\min}^2+\delta+t^2)^{1/2}\). The three factors \(R,RZ,Z^{\mathsf T}RZ\) have bounds \(d^{-2},d^{-1},1\). Differentiating each costs one more inverse power of \(d\), by the inverse derivative formula and the three terms displayed in §11 for \(RZ\). For the last factor use also the transpose formula. Thus the second derivative of \(RZ\) costs \(C d^{-3}\), which integrates to at most \(C/l_{\min}^2\). This gives the required \(L^2\) convergence for the operator product rule with only fourth inverse moments. Consequently (45) holds unchanged with this shorter list. Both lists now apply on every stated box.

### 17.2 A bound in physical energy for the response itself

Write \(P_s=e^{-sL_0}\) in this section, acting componentwise on scalar responses. For either array \(F\) in (70), let
\[
          b_e(U)=\mathrm d F_e(U)[v(U)],\qquad
          \|b\|^2=\sum_e\int\|b_e\|_{\rm F}^2 d\mu .
\]
Use any vector field \(v\) giving square integrable responses. For equivariant \(v\), including \(v=\nabla f\) with \(f\) invariant, all components are physical neutral scalars. With \(v=\nabla f\) the states in §16 have precisely these components after the ground state transform, up to the sign in (36).

**PROVED.** For every \(t>0\), with a numerical \(c>0\) independent of all periods and of both times in §17,
\[
 \boxed{\quad
      \|P_t b\|^2\ \le\ (1-\eta_t)\|b\|^2,\qquad
                 \eta_t=c(B+1/t)^{-6}.
       \quad}                                                     \tag{71}
\]
In particular the portion at physical energies in units (1) **above** \(\eta_t/(4t)\) is at least \(\eta_t/2\) of the whole squared norm, including any vacuum component in the denominator. Indeed \(1-e^{-2tE}\le \eta_t/2\) below this threshold and at most one elsewhere. At \(g=1,t=1\) these are fixed positive constants. The estimate works simultaneously on every response to every input. It does not assume any upper bound for its energy.

**Proof.** Write \(Q_x^\perp\) for the orthogonal projection in \(\mathbb R^{12}\) onto the kernel of \(Z_x\). Both lists have the pointwise restriction
\[
               Q_x^\perp b_e Q_y^\perp=0 .                       \tag{72}
\]
Indeed differentiation changes at most one of the two outside factors in each term. The normalization has the same row space. This constraint is on the entire matrix, including correlations between all of the local scalar responses.

We need a quantitative fact about the changing subspace. Use the same density with parameter \(b_0\ge1\) as in §17.1. Even conditional on all variables other than the eight private links at \(x\), for every fixed \(a\in\mathbb R^{12}\)
\[
        \mathbb E|Q_x^\perp a|^2\ \ge\ c b_0^{-3}|a|^2.         \tag{73}
\]
For the proof take \(|a|=1\) and reserve one private column \(i\). With probability at least \(1/2\) the remaining matrix \(Z_-\) has least singular value at least \(c_1/\sqrt{b_0}\), by §17.1 on the other seven private columns. This event uses no link of column \(i\) that was reserved. Fix the others on this event and let \(w_0\) minimize \(|a_--Z_-^{\mathsf T}w|\). If the full residual can be at most \(\epsilon\le1/2\), then such a fit \(w\) has
\[
   |w|\ge 1/(2\sqrt{12}),\quad |w-w_0|\le C\sqrt{b_0}\epsilon,
             \quad |a_i-z_i\cdot w_0|\le C\sqrt{b_0}\epsilon .
\]
The middle inequality follows by orthogonality of the least-squares residual. Set \(\epsilon=c_2 b_0^{-3/2}\) with a sufficiently small numerical \(c_2>0\). A fit requires \(|w_0|\ge1/(4\sqrt{12})\). When this condition holds, the last requirement has conditional probability at most \(1/2\), by the arbitrary-center quaternion interval bound in the proof of (65). In detail, an interval of width \(O(c_2/b_0)\) in the unit coordinate determines a polar angle interval of length \(O(\sqrt{c_2/b_0})\). The ball averaging estimate after (34) bounds its chance by \(C\sqrt{c_2}\). This proves (73), since the minimal full residual equals \(|Q_x^\perp a|\). The argument at \(y\) uses its own eight variables.

Given a configuration \(X\) at time zero, let \(Y\) be the field at time \(t\). The conditional density in \(Y\) is \(K_t(X,Y)\psi_0(Y)/\psi_0(X)\) against Haar, so (3) holds there with \(b_0=B+1/t\) up to an absolute factor by §2. It even holds if a further slice at time \(2t\) is fixed. For any matrix \(M_e=M_e(X)\), first condition on all but the private variables at \(x\) at time \(t\). The other projection is fixed. Apply (73) to the columns of \(M_e Q_y^\perp\), then the version at \(y\) to the rows of \(M_e\). Consequently
\[
 \mathbb E\big[\|Q_x^\perp(Y) M_e Q_y^\perp(Y)\|_{\rm F}^2
                    \mid X\big]\ge c b_0^{-6}\|M_e\|_{\rm F}^2 .
\]
The two projections together define an orthogonal projection on the matrix space. In \(\mathbb E\sum_e M_e(X):b_e(Y)\) subtract the projected part of \(M_e\) for free by (72), then apply Cauchy–Schwarz and stationarity. This gives a bound \((1-c b_0^{-6})^{1/2}\|M\|\|b\|\). Duality proves (71). The argument works for rectangular tori without a factor for the number of links. \(\square\)

**PROVED, the two time variables together.** For \(v=\nabla f_u\) as in §15 write \(b(u)\) for this response with the normalized \(D^{\,\rm loc}\) in (70). At any age \(s>0\) and any delay \(t>0\),
\[
 \frac{\displaystyle\int_s^\infty
          \|\mathbf1_{(\eta_t/(4t),\infty)}(L_0)b(u)\|^2\,du}
      {C_A(2s)}\ \ge\ \eta_t .                                  \tag{74}
\]
Indeed integrate the spectral conclusion of (71) and use (45) with the first identity in §15. At finite volume the integrals converge by smoothing and the finite-volume gap, since the squared probe derivatives are integrable. For example after one more fixed positive time smoothing maps \(L^2\) to \(C^1\) with a finite box-dependent norm, sufficient here. There is no box-dependent constant in (74).

**PROVED, scope of the free comparison.** For the twelve free curls the covariance of the three rows of \(Z_x\) still satisfies the two bounds in §11. In the lower bound each square has an edge absent from all the others, hence the squared boundary norm is at least the squared coefficient norm. The upper bound is the unit curl estimate in (43) after permuting axes. Each curl changes by at most \(C|q|/(N\sqrt{V_N})\) on the wave in §8, also for the two other planes. Thus the full left hand side of (74) in that theory is at most \(C/N^2\), even without a spectral projection. In contrast, the rank restriction (72) by itself holds also for free fluxes. The distinction in (74) comes from its conjunction with the reconstruction of the *whole* horizontal gradient. Merely forcing a fraction of an already tiny response to high energies would miss this distinction.

**FAILED as a lower bound for survival.** (71) gives an upper bound on the norm after the response has propagated. It leaves open the possibility that nearly all of it goes to arbitrarily high energies as the volume grows. The rank constraint need not hold for \(P_t b\), so iterating (71) without an intervening projection would be invalid.

## 18. A fixed positive energy interval for ordinary neutral responses

**PROVED.** One can put an upper end on the interval too. Here is the result and the restriction on its strength. Take just the ordinary polynomial \(G\) in (70), with **no division** by the frame length or the number of entries. Write
\[
        b(f)=\big(\mathrm dG_e[\nabla f]\big)_e,\qquad
        \eta=\eta_1,\qquad j_*=\eta/4 .
\]
All energies below are those of the actual Hamiltonian above its vacuum in (1), expressed through \(L_0\). By a polynomial of degree \(d\) we mean total degree at most \(d\) in the real quaternion coordinates of **all** the links. There is no bound on the number of summands, their coefficients or the diameter of their support. For example any linear combination of products of two elementary square traces qualifies with \(d=8\), even with a separate coefficient for each pair of sites. Let \(\mathcal V_d\) be the space of gradients of invariant such polynomials in \(L^2(\mu)\), and \(\mathsf P_d\) its orthogonal projection. Set
\[
       r_d=B^2+d,\qquad K_d=C\big(r_d^7+B^{14}r_d^4\big)
                      \qquad(d\ge1).
\]
The constant in \(K_d\) is numerical and can be increased throughout. For every smooth invariant \(f\),
\[
  \boxed{\quad
     \big\langle b(f),\mathbf1_{(j_*,\infty)}(L_0)
                    (1+L_0)^{-1} b(f)\big\rangle
                    \ \ge\ K_d^{-1}\|\mathsf P_d\nabla f\|^2 .
     \quad}                                                       \tag{75}
\]
The left hand side discounts arbitrarily high energy responses. Equivalently it integrates \(\|\mathbf1_{(j_*,\infty)} P_{u/2} b(f)\|^2\) against \(e^{-u}du\). Write \(p_d=\|\mathsf P_d\nabla f\|^2/\|\nabla f\|^2\) for a nonconstant \(f\). For \(p_d>0\) and \(M_d=C_0 K_d/p_d\) with a numerical \(C_0\),
\[
   \|\mathbf1_{(j_*,M_d]}(L_0)b(f)\|^2
          \ge {p_d\over 2K_d}\|\nabla f\|^2,\qquad
   \|\mathbf1_{(j_*,\infty)} P_\tau b(f)\|^2
          \ge e^{-2\tau M_d}{p_d\over 2K_d}\|\nabla f\|^2.      \tag{76}
\]
Indeed \(\|b(f)\|^2\le C\|\nabla f\|^2\) by the bounded lengths and incidence numbers. This controls the part of (75) above \(M_d\). At bounded degree the fraction \(p_d\) equals one on the original polynomial readings. Section 19 will remove this projection from the statement for their predictions. All estimates apply at \(g=1\) on arbitrarily large boxes. No condition on the spectral gap enters the constants.

### 18.1 An upper bound on the physical energy of a polynomial, independent of its footprint

**PROVED.** On any subset of links, with all other links fixed and the corresponding conditional vacuum measure, a degree \(d\) polynomial \(h\) satisfies
\[
 \|\nabla h\|^2\le C d(B^4+d^2)\|h\|^2,\qquad
 \sum_{i,j}\|X_j X_i h\|^2 + \|L h\|^2
              \le C d(B^4+d^2)\|\nabla h\|^2.                  \tag{77}
\]
The derivatives and \(L=-\Delta/2-\nabla S\cdot\nabla\) in this statement use only the chosen subset. \(L=L_0\) on the whole configuration. The second estimate is for **all** pairs, with no size loss. The conditional log density retains the lower Hessian bound \(-CB I\) and the individual first derivative bound \(CB\), by §2 and restriction. No locality of the conditional vacuum drift is assumed.

First, in one link and on any generator circle through it, a polynomial of degree \(d\) restricts to a trigonometric polynomial with frequency indices \(|l|\le d\) in the convention of §12. Each \(X_i h\) is still a polynomial of degree at most \(d\), since the generator is a linear vector field on quaternion coordinates. For any such polynomial \(q\) and any generator \(X_j\), use \(\chi(\alpha)q(x_\alpha)\) with the \(\chi\) from (52). It has indices at most \(d+\lceil B^2\rceil\). Its squared derivative norm on the circle is at most \(C(d+B^2)^2\) times its squared norm by Parseval. Integrate in \(x\) against the conditional law. After changing variables by this rotation, the density ratio is between \(e^{-CB|\alpha|}\) and \(e^{CB|\alpha|}\) on principal representatives. As in (53), the integral of \(\chi^2\) with this ratio is bounded above and below by numerical positive constants, and that of \(|\chi'|^2\) is at most \(CB^2\). The product rule gives
\[
                   \|X_j q\|^2\le C(B^4+d^2)\|q\|^2 .
\]
This one-direction bound is used only **within** a link.

For the proof by induction let the first inequality of (77) have constant \(a_d\) in place of the whole factor on its right, uniformly over subsets, with \(a_0=0\). In \(X_i h\) every surviving monomial used the link of \(i\) at least once. Freeze that link. The degree on all remaining links is at most \(d-1\). Apply the first inequality at \(d-1\) there and integrate back. Sum over \(i\), adding the three within-link derivatives by the circle bound. This gives
\[
          \sum_{i,j}\|X_j X_i h\|^2
             \le (a_{d-1}+C(B^4+d^2))\|\nabla h\|^2 .
\]
For the covariant Hessian the leading coefficient stays **one**. In the invariant orthonormal frame its entries are the symmetric parts of these second derivatives, since the connection is half the bracket for a bi-invariant metric. This also follows from the Koszul formula and skewness of the adjoint action. Apply (23) to the conditional density. That integration identity needs only the drift and holds without a conditional ground equation. Its curvature term is bounded above by \(CB\) times the squared gradient by the *lower* Hessian bound on \(S\). Therefore
\[
       4\|Lh\|^2\le (a_{d-1}+C'(B^4+d^2))\|\nabla h\|^2 .
\]
Since \(\|\nabla h\|^2=2\langle h,Lh\rangle\), one can take \(a_d=a_{d-1}+C'(B^4+d^2)\), also in the zero-gradient case. Summation proves (77). In particular arbitrarily many products at distant sites have not led to any counting factor. The direction of the use of (23) here is essential. It bounds \(Lh\) once the full Hessian has been estimated, whereas an upper bound on that Hessian from a prescribed \(Lh\) would require the opposite curvature control. \(\square\)

### 18.2 Local inverse weights on polynomials

**PROVED.** With the twelve columns in (70), for any scalar polynomial \(q\) of degree \(d\) and \(0<p<10\),
\[
           \int l_x^{-p}|q|^2\,d\mu
                    \le C_p r_d^p\int |q|^2\,d\mu.              \tag{78}
\]
Here \(l_x\) is the least singular value of this \(Z_x\). First fix all except the twelve private links of the one star. In Haar measure on these variables let \(T\) be the positive free kinetic operator. On the degree-\(D\) polynomials \(T\le C(D+1)^2\) in the spectral sense by the harmonic calculation of §12.1. In the free bridge at times \(\pm t\), §17.1 bounds the chance of \(l_x\le u\) by \(C(u\sqrt{1+1/t})^{10}\). Take \(t=(D+1)^{-2}\), insert the indicator between the two heat kernels and remove the heat factors on this band, as in (30). The cost is bounded. Thus for such a polynomial its fraction of Haar squared norm on \(l_x\le u\) is at most \(\min(1,C(u(D+1))^{10})\). Integrating the tail gives (78) for Haar with \(D+1\) in place of \(r_d\).

To transfer the estimate fix a center \(Y\) on these twelve links and multiply \(q(X)\) by
\[
       \chi_Y(X)=c_m\prod_{i=1}^{12}
          \left({1+\operatorname{Re}(X_i Y_i^{-1})\over 2}\right)^m,
                    \qquad m=\lceil B^2\rceil .
\]
Here \(c_m\) normalizes the squared Haar integral to one. This is polynomial in \(X\) of degree at most \(12m\). If \(w\) is the conditional density, then
\[
        c w(X)\le\int\chi_Y(X)^2 w(Y)\,dY\le Cw(X).
\]
Indeed the density ratio is bounded between \(\exp(\pm C B\sum_i\theta_i)\) in the twelve class angles of \(X_iY_i^{-1}\). On one link the unnormalized squared factor is \(\cos^{4m}(\theta/2)\), with polar area proportional to \(\sin^2\theta\). Its integral is comparable with \(m^{-3/2}\) by restriction to \(0\le\theta\le 1/\sqrt m\) for the lower bound and Gaussian domination for the upper. These estimates persist with the indicated exponential weights because \(B\le\sqrt m\). Use the Haar estimate on \(\chi_Y q\) with \(D=d+12m\), integrate the center with weight \(w(Y)\) and finally the exterior. This proves (78).

### 18.3 A test vector with its low energies exactly removed

**PROVED.** Let \(h\) be invariant of degree \(d\). Use the coefficients \(c_e\) in §14.1, with \(v=\nabla h\) and the new twelve-column list. Denote their array by \(c(h)\). Then for every smooth invariant \(f\)
\[
    \langle b(f),c(h)\rangle=\langle\nabla f,\nabla h\rangle,
    \quad \|c(h)\|^2\le C r_d^4\|\nabla h\|^2,\quad
           \|\nabla c(h)\|^2\le C r_d^7\|\nabla h\|^2.          \tag{79}
\]
The pairing is pointwise before integration by (38). For the bounds, the right inverse \(Q=Z^{\mathsf T}(ZZ^{\mathsf T})^{-1}\) has norm \(l^{-1}\) and differential in a matrix direction \(P\)
\[
                (I-QZ)P^{\mathsf T}Q^{\mathsf T}Q-Q P Q ,
\]
by differentiation, hence norm at most \(2l^{-2}\|P\|\). Each coefficient array uses two such inverse factors and one vector \(v_e\). The squared norm at a link costs at most \(C(l_x^{-4}+l_y^{-4})|v_e|^2\). Its squared derivative summed over all generators costs at most
\[
 C(1+l_x^{-6}+l_y^{-6})|v_e|^2+
 C(l_x^{-4}+l_y^{-4})\sum_j|X_j v_e|^2 .
\]
Only a fixed number of generators differentiate its local matrices. The derivative of \(v_e\) is unrestricted. Apply (78) to each polynomial and (77) to the sum of the latter derivatives to obtain (79). These are weak derivatives across rank failure as well. In fact replace \((ZZ^{\mathsf T})^{-1}\) by \((ZZ^{\mathsf T}+\delta I)^{-1}\) in \(Q\). The same differential formula holds with this last inverse replacing \(Q^{\mathsf T}Q\) in the first term. The uniform bounds follow from singular values and \(\|I-Q_\delta Z\|\le1\). Dominated convergence gives convergence in the form norm.

Let \(\mathcal N\) be the orthogonal projection on arrays acting by \(M_e\mapsto Q_x^\perp M_e Q_y^\perp\) at each configuration. Let \(P=\mathbf1_{[0,j_*]}(L_0)\) on the direct sum of physical scalar spaces in this paragraph. In particular this includes all the vacuum components. We claim
\[
       P\mathcal N P\ge (\eta/2)P,\qquad
       \|\nabla(\mathcal N a)\|^2\le CB^2\|a\|^2\quad(a=Pa).
                                                                  \tag{80}
\]
For the first, (71)'s proof used only \(\mathcal N b=0\), so
\(\|P_1(I-\mathcal N)\|\le\sqrt{1-\eta}\). By taking the adjoint and removing \(P_1=e^{-L_0}\) on the band,
\(\|(I-\mathcal N)P\|^2\le(1-\eta)e^{\eta/2}\le1-\eta/2\), using \(\log(1-\eta/2)-\log(1-\eta)\ge\eta/2\). This proves the first claim.

For the second, \(Q_x^\perp=I-H_x^{\mathsf T}H_x\) has local differential bounded by \(C/l_x\) from §11. The form cost of differentiating the two projections is bounded by \(C\sum_e\int(l_x^{-2}+l_y^{-2})\|a_e\|_{\rm F}^2d\mu\). For a component in the band remove the time factors on either side of the corresponding positive multiplier at \(t=1/B\), as in (30), now using the Hamiltonian. The bound on its bridge expectation is \(CB\) by §17.1. The removal costs at most \(e^{2j_*/B}\), and bounded truncations followed by monotone convergence justify this for the singular weight. Differentiating \(a\) costs \(2j_*\|a\|^2\) at most. The regularizations of \(H_x\) in §11 justify these products in the form domain. This proves (80) with room to spare.

Invert \(P\mathcal N P\) on the range of \(P\), set \(a=(P\mathcal N P)^{-1}P c(h)\), and define
\[
         z(h)=c(h)-\mathcal N a .
\]
Then \(Pz(h)=0\), while (72) leaves the first pairing in (79) **exactly unchanged**. Moreover \(\|a\|\le 2\eta^{-1}\|c(h)\|\) and \(\eta^{-1}\le C B^6\). Equations (79)–(80) give
\[
              \|(1+L_0)^{1/2}z(h)\|^2
                      \le K_d\|\nabla h\|^2 .
\]
Apply Cauchy–Schwarz with this weight to the unchanged pairing, and take the supremum over nonzero \(\nabla h\in\mathcal V_d\). This proves (75). The correction projects out even an unknown collection of very slow physical states, with no estimate for their number. \(\square\)

## 19. Time predictions of extended polynomial readings

**PROVED.** Start with *any* nonconstant centered invariant polynomial \(A\) of degree \(d\), and take \(f_s,C_A\) from §15. Use the actual positive number
\[
       D_A(s)=-C'_A(s),\qquad
       p(s)={D_A(s)^2\over D_A(0)D_A(2s)}.
\]
Then in (76) one may replace \(p_d\) by \(p(s)\) for \(f=f_s\). In particular there are numerical constants with
\[
      1\ge p(s)\ge e^{-C d(B^4+d^2)s}.                          \tag{81}
\]
This gives a uniform positive share in a fixed compact interval of **positive** physical energies for the response of every such prediction at any bounded age, including positive age. Both the interval and the share can depend on \(B,d\) and the age bound. The strength at later ages is given by a two-point measurement of the original signal. For example, a small initial Rayleigh quotient does not appear as a small multiplicative factor in (81).

Indeed \(\langle\nabla A,\nabla f_s\rangle=2D_A(s)\), and \(\|\nabla f_s\|^2=2 D_A(2s)\). Testing the projection on \(\nabla A\) proves the replacement. Cauchy–Schwarz gives the upper bound one. For the lower bound use \(D_A(2s)\le D_A(s)\) and Jensen on the probability spectral measure \(E\,d\rho_A(E)/D_A(0)\), where \(\rho_A\) is the unnormalized spectral measure of \(A\). Its mean is \(\|L_0 A\|^2/D_A(0)\le C d(B^4+d^2)\) by (77). This proves (81). In particular for any fixed age bound \(S_0>0\), with \(p_0=\exp(-C d(B^4+d^2)S_0)\), \(M=C_0 K_d/p_0\), and \(0\le s<s'\le S_0\),
\[
 \boxed{\quad
   \int_s^{s'}\|\mathbf1_{(j_*,M]}(L_0)P_\tau b(f_u)\|^2\,du
        \ge {e^{-2\tau M}p_0\over 2K_d}
                     [C_A(2s)-C_A(2s')].
       \quad}                                                     \tag{82}
\]
This uses exactly the correlation **lost in that interval**. No earlier response can supply it. There is no band projection on the incoming signal. The propagated responses use only ordinary ten-link traces and their differences.

**PROVED, control and qualification.** Extend the test to the three free colors with polynomial degree in the linear potentials on the transverse space. The singlet in §8 has degree two, so may be used e.g. at \(d=8\), and \(p(s)=1\) identically. Its whole response to the corresponding flux products has squared norm at most \(C N^{-2}\|\nabla f_s\|^2\) by (43) with the twelve orientations as in §17.2. Neither propagation nor a spectral projection can increase that norm. Thus (75), (76) and (82) fail in that field. The quantified classes are all invariant polynomials of bounded degree in the respective link variables. A separated dot product of two colors is invariant in the free linear theory with global color symmetry. On the Wilson field the local gauge groups at the two ends are independent and the same dot product generally needs a connecting transport. The comparison is **not** an assertion that the free wave square can be written as a linear combination of pairs of elementary traced squares in the interacting theory. The proof of (75) for an unrestricted \(f\) has no degree constraint on \(f\) itself.

**FAILED for uniformity in the age.** For a superposition \(p(s)\) can decrease as the age increases. For example in a two-point spectral measure with positive energies \(E_1<E_2\) it tends to the fraction of the initial *energy-weighted* measure at \(E_1\), which can be arbitrarily small. This calculation concerns the use of (81), without asserting the existence of such a bare polynomial of the Yang–Mills law. Equation (82) controls what happens to motion that does occur. It does not force a fixed part of \(C_A(2s)\) to be lost in the interval.

## 20. The Gauss projection commutes with taking one form derivative up to a lower order cost

**PROVED.** We now drop the polynomial assumption. To recover an electric response from a scalar response after time evolution we need to project *arbitrary* test vectors horizontally. Differentiating that projection appears to require control of the worst inverse in the entire box. We can instead use the heat of \(M\) to pay only for bad regions actually reached by the test vector. This will also give a fractional-power estimate for the singular Gauss inverse on its own.

Work on the spatial cube \(N\ge4\) with \(V_N=N^3\). In this section \(P\) is again the Gauss projector (2), not a temporal operator. The operator \(L_0\) on arrays always acts on each coefficient in the fixed frame. Write
\[
          R(J)=B+J^{2/5}+J/V_N,\qquad J\ge0 .
\]
For arbitrary smooth link arrays \(w\), with no symmetry assumed,
\[
 \boxed{\quad
     \|Gd_U^* w\|_\mu^2+
     \sum_i\|(X_i P)w\|_\mu^2
             \le C\langle w,R(L_0)w\rangle_\mu .
      \quad}                                                     \tag{83}
\]
In particular \(P\) is uniformly bounded in the norm squared \(B\|w\|^2+\|\nabla w\|^2\). The \(J/V_N\) part in (83) is retained at fixed volume. We use the ordinary full product-space Hamiltonian for the test vectors, including when they carry color. For comparison, the first term in the free theory on a deterministic unit longitudinal link wave of wave number \(2\pi/N\) is \(1/(4\sin^2(\pi/N))\), by Fourier inversion, while the array has coefficient energy zero. This calculation tests the inverse before restricting to transverse vectors. A neutral application follows in §21.

### 20.1 Small covariant frequencies reached from an electric vector

**PROVED.** Use \(H_s=\exp(-sM)\) in this section only, acting on spatial site vectors at a *fixed* configuration. The parameter \(s\) is not Hamiltonian time. For \(w\) in the band \(L_0\le J\), put \(F(s)=\|H_s d_U^* w\|_\mu^2\). Then
\[
        F(s)\le {C\over s}\min\left(1,{R(J)^3\over s^3}\right)
                   \|w\|_\mu^2\qquad(s>0).                    \tag{84}
\]
The first bound is deterministic since \(\|H_s d_U^*\|^2=\|M e^{-2sM}\|\le C/s\). Fix \(s\) with \(C_1 R(J)\le s\le N^2\). Partition the torus into boxes with intervals of length between \(\lfloor\delta\sqrt{s}\rfloor\) and twice that number as in §8.1. Here \(\delta\) is a small fixed numerical constant and \(C_1\) will be taken large. Call a box bad when at least half the sites have \(v_x\le K/s\), with \(v_x\) from (5) and \(K\) a large fixed number.

For any site array \(h\), one has
\[
      \|h\|^2\le \epsilon s\|d_U h\|^2+
                    \sum_{x\text{ in bad boxes}}|h_x|^2          \tag{85}
\]
in counting norm with any preassigned small \(\epsilon>0\), by the choices of \(\delta,K\). Indeed on a good box \(Q\) put \(a_x=|h_x|\). At more than half the sites, \(v_x>K/s\). Bound \(|Q|a_Q^2\) by four times the sum of \(a_x^2+|a_x-a_Q|^2\) there. The first sum costs \(s/K\) times the weighted mass and the second costs \(C\delta^2s\) times the internal squared edge differences by the interval proof in §8.1. Add the variance on \(Q\), sum over good boxes and use (5). This gives (85).

For any one of the deterministic boxes, if \(D_Q\) denotes its bad event, then every scalar component \(w_i\) in the band satisfies
\[
          \int \mathbf1_{D_Q}|w_i|^2 d\mu
                   \le C e^{-c s^{3/2}}\|w_i\|_\mu^2.          \tag{86}
\]
Use a physical time bridge of half-length \(t=A/s\) with \(A\) large. For any endpoints the middle density obeys (3) with parameter \(B+s/A\) up to an absolute factor. The disjoint tests of §3 give chance at most
\(2^{|Q|}(C K(B/s+1/A))^{c|Q|}\) for \(D_Q\), once the base is small. Choose \(A\) and then \(C_1\) large enough to bound this by \(e^{-c' s^{3/2}}\). Removing the physical heat factors on \(L_0\le J\) costs \(e^{2AJ/s}\) in the squared norm, exactly as for (30). Since \(s\ge C_1 J^{2/5}\), increasing \(C_1\) absorbs this in half the exponent. This proves (86) for each box with no sum over possible boxes.

For \(h=H_s d_U^*w\) the second term of (85) is averaged using the deterministic inequality
\[
        |h_x|^2\le \sum_y p_s(x,y)|(d_U^*w)_y|^2
               \le C\sum_y p_s(x,y)\sum_{e\ni y}|w_e|^2 .
\]
Here \(p_s\) is the scalar continuous-time random walk kernel with rate one per neighbor. Expand \(e^{-6s}\exp(s A_U)\) as in §4, take norms of the rotations, and use Jensen with the scalar row sum one. For each \(x\) use (86) for its box and the components on the right, *before* summing \(x\). The scalar **column** sums are also one. Thus the integrated bad term costs at most \(C e^{-c s^{3/2}}\|w\|^2\), independently of how many boxes there are. The first term of (85) costs at most \(C\epsilon F(s/2)\) by spectral calculus on \(M\). We have proved
\[
                F(s)\le 2^{-7}F(s/2)+C e^{-c s^{3/2}}\|w\|^2
\]
by choosing \(\epsilon\) first. Iteration down to \(C_1 R(J)\) proves (84) through \(N^2\). Explicitly multiply by \(s^4\), use the ratio \(2^{-3}\) and the uniform bound on \(s^4e^{-c s^{3/2}}\), and start from \(s^4 F(s)\le C s^3\|w\|^2\).

### 20.2 The bottom of the spatial spectrum

**PROVED.** Put \(\ell=\lambda_{\min}(M)\) and \(r_0=c_0/N^2\) with \(c_0>0\) small. For \(r\le r_0\), any array \(w\) in \(L_0\le J\) satisfies
\[
     \|\mathbf1_{\{\ell\le r\}} w\|_\mu^2
        \le C\min\{1,[r(B+J/V_N)]^4\}\|w\|_\mu^2 .             \tag{87}
\]
Use (25) on a physical bridge with \(t=(B+J/V_N)^{-1}\). Here \(H_r\) in (25) is \(V_N\). The cost \(e^{2tJ}\le e^{2 V_N}\) can be absorbed into the base \((C r(B+J/V_N))^{c V_N}\) along with the volume prefactor as in (30), for all \(N\) above a numerical cutoff. For the bounded set of smaller sizes use \(\ell\ge\min_x v_x/C_0\) from (5), the one-site exponent eleven of (6), and absorb the bounded \(V_N e^{2V_N}\) into the constant. For a large base use the bound one. Summing scalar statements gives (87), without counting the array dimension.

For \(s>N^2\), on \(\ell>r_0\) the contribution to \(F(s)\) is at most \(e^{-2r_0(s-N^2/2)}F(N^2/2)\). Applying (84) already proved at \(N^2/2\) gives the bound \(C R(J)^3 s^{-4}\|w\|^2\), since an exponential in \(s/N^2\) absorbs its fourth power. On \(\ell\le r_0\) use
\(\|H_s d_U^*\|^2\le C s^{-1} e^{-s\ell}\) at that configuration. Write \(e^{-s\ell}=\int_\ell^\infty s e^{-sr}dr\) and apply (87) at \(\min(r,r_0)\). This gives at most \(Cs^{-1}((B+J/V_N)/s)^4\|w\|^2\), sufficient for \(s\ge R(J)\). This completes (84).

**PROVED, two consequences.** For general \(w\),
\[
 \begin{split}
   \|G d_U^* w\|^2 &\le C\langle w,R(L_0)w\rangle,\\
   \int_{\ell\le r_0}\ell^{-1}|w|^2d\mu
             &\le C\langle w,(B+L_0/V_N)w\rangle .              \tag{88}
 \end{split}
\]
For the first, the exact squared norm equals \(4\int_0^\infty s F(s)ds\) by scalar integration on each positive eigenvalue. Split \(w_k\) by \(2^k\le R(L_0)<2^{k+1}\). On \(2^j\le s<2^{j+1}\), (84) bounds the square root of the contribution of \(w_k\) in this interval by
\[
     C\min(2^{(j-k)/2},\,2^{-(j-k)})\,2^{k/2}\|w_k\|.
\]
This uses the upper end of the \(L_0\) band given by the increasing function \(R\). Apply the triangle inequality in each interval, then sum the squares using the bounded row and column sums of the geometric kernel as in (29). For the second inequality use (87) with \(2^k\le B+L_0/V_N<2^{k+1}\) and the \(r_0 2^{-j}\) shells of (29). The two powers of the geometric kernel in that proof are unchanged. Spectral approximation and Fatou justify both estimates on their indicated form domains.

### 20.3 Differentiate the projector

**PROVED.** At full rank, for a generator \(X_i\) let \(E_i=X_i d_U\). Then
\[
            X_i P=-P E_i G d_U^* - d_U G E_i^* P .
\]
This follows from differentiating the inverse in (2). Each \(E_i\) acts on one site, the far endpoint of the differentiated link, with bounded norm and output on just that link. Summing the squared contributions from the first term costs \(C\|G d_U^* w\|^2\) by bounded incidence. For the second, \(\|d_U G u\|^2=u^*G u\) in counting norm. We only need the **diagonal** blocks of the inverse. They satisfy
\[
             \|G(x,x)\|\le C+{C\over V_N\ell}
                                    \mathbf1_{\{\ell\le r_0\}} . \tag{89}
\]
Indeed integrate \(H_s(x,x)\) up to \(N^2\) using the scalar walk bound \(p_s(x,x)\le C[(1+s)^{-3/2}+N^{-3}]\). To see the latter, take the product of the three circle Fourier sums, bounding the one-dimensional sum by \(N^{-1}\sum_{|k|\le N/2} e^{-csk^2/N^2}\le C(N^{-1}+(1+s)^{-1/2})\) by the chord bound and comparison to an integral. For \(s>N^2\) the positive operator \(H_s\) is bounded by \(e^{-(s-N^2)\ell}H_{N^2}\). The resulting integral is at most \(C/(V_N\ell)\), bounded by a constant on \(\ell>r_0\). This proves (89). Apply (89) to each single-site \(E_i^*P w\), sum the links and use the pointwise contraction of \(P\) on the whole array. The common weight in (89) permits use of the second bound of (88) on \(w\) itself.

For domain justification set \(G_\delta=(M+\delta I)^{-1}\), \(P_\delta=I-d_U G_\delta d_U^*\). The differentiated formula remains valid with these replacements. Both \(P_\delta\) and \(P\) are contractions, \(\|G_\delta d_U^* w\|\le\|G d_U^* w\|\) pointwise, and \(G_\delta M G_\delta\le G\). Thus the same integrable bounds control the derivatives down to \(\delta=0\). Dominated convergence proves the weak derivative formula. Together with (88) this proves (83), and the product rule gives the stated form bound since \(J^{2/5}\le1+J\). \(\square\)

## 21. Give the neutral response and the electric response their own times

**PROVED.** We can now make a comparison at arbitrary ages without a projection onto polynomials, an incoming frequency restriction or a power of the volume. We distinguish the componentwise physical evolution of the electric vector from the physical evolution of scalar readings. Their sectors differ. Let
\[
    v=\nabla f,\quad b=b(f),\quad b^{\,n}=\big(\mathrm dD_e^{\,\rm loc}[v]\big)_e,\qquad
    \mathcal I(q)=\int_0^\infty e^{-t}
        \|\mathbf1_{(j_*,\infty)}(L_0)e^{-tL_0/2}q\|^2\,dt .
\]
Use the two fixed lists in (70) and any smooth invariant \(f\) on the cube. The following hold with numerical constants:
\[
 \boxed{\begin{split}
   \mathcal I(b^{\,n}) &\ge c B^{-14}
              \big\langle v,(B+L_0)^{-1}v\big\rangle,\\
   \mathcal I(b) &\ge c(B+J)^{-21}
              \|\mathbf1_{[0,J]}(L_0)v\|^2\qquad(J\ge0).
 \end{split}}                                                     \tag{90}
\]
On the right, \(L_0\) acts on the coefficients of the electric gradient in the fixed left frames. This quantity is invariant under the gauge group, but the individual vectors propagated there transform in the adjoint at their base site. On the left, **only neutral states** are used and the whole band from the vacuum through \(j_*\) has been removed. In particular, for ordinary traces and every \(T\ge0\),
\[
   \boxed{\quad
     \|\mathbf1_{[0,J]}(L_0)v\|^2
       \le C(B+J)^{21}
          \left(\|\mathbf1_{(j_*,T]}(L_0)b\|^2+
                        {\|v\|^2\over1+T}\right).
   \quad}                                                        \tag{91}
\]
For example the absence of ordinary scalar response in a sufficiently broad *fixed* positive energy band forces the fraction of low electric response below any prescribed positive tolerance, uniformly in the age, coupling fixed. In the other direction, for the normalized probes the two sides of the first line of (90) use the same inverse power of physical energy. This assertion is about a lower bound, without an upper comparison between them.

### 21.1 The normalized list

**PROVED.** For any test array \(w\) use \(Pw\) in the synthesis formula of §14.1, with \(H_x\) replacing \(Z_x\) and right inverse \(H_x^{\mathsf T}\). Denote the resulting coefficients by \(c_n(w)\). The exact cancellation is
\[
       \langle b^{\,n},c_n(w)\rangle
          =\langle v,Pw\rangle=\langle v,w\rangle .
\]
Indeed \(Pw\) removes the gauge term in (38) and \(v\) is horizontal. To stay in the physical scalar space take equivariant test arrays. There is no restriction in the dual norm of \(v\), since the action on arrays by simultaneous transformation of the argument and frame is unitary, commutes with componentwise \(L_0\), and fixes \(v\). Averaging such a test under this action leaves the pairing unchanged and cannot increase any of the spectral norms used here.

We have \(\|c_n(w)\|\le C\|w\|\) and
\[
             \|\nabla c_n(w)\|^2
                   \le C(B^2\|w\|^2+\|\nabla w\|^2).            \tag{92}
\]
For derivatives on \(Pw\) use (83). The remaining cost is bounded by \(C\sum_e\int(1+l_x^{-2}+l_y^{-2})|(Pw)_e|^2 d\mu\). Apply (55) on the twelve private links of each star to \(\psi_0(Pw)_e\). Its proof applies with exponent \(10/4\) for the norm on the low band, by §17.1. The derivative of the vacuum costs \(CB\) in each such direction. The other terms are bounded by the full form norm of \(Pw\) from (83). This proves (92), using form approximation of \(Pw\) and the uniformly dominated derivatives of regularized \(H\) in §11.

Correct \(c_n(w)\) by the same \(\mathcal N a\) as in (80) with the low projection \(\mathbf1_{[0,j_*]}(L_0)\), now denoted by \(\Pi_*\). Again the pairing is unchanged by (72). The corrected vector has squared \((1+L_0)^{1/2}\) norm at most \(C B^{14}\langle w,(B+L_0)w\rangle\), by (80), (92) and \(\eta^{-1}\le CB^6\). Pairing with \(b^{\,n}\) and taking the supremum over tests proves the first line of (90) by the spectral theorem. Form approximation is legitimate, or one can use finite band truncations of \((B+L_0)^{-1}v\) as tests.

### 21.2 The ordinary list

**PROVED.** There are two more inverse factors here. To keep derivatives of a spectrally restricted test from accumulating a volume factor, integrate by parts against the *square of a coefficient*, one coefficient at a time. This argument does not require a pointwise upper bound on the full Hessian of \(S\).

Take \(w\) in the componentwise band \(L_0\le J\) and put \(b_0=B+J\). Write the coefficients in §14.1 for \(Pw\) as \(c_e(w)=\sum_{e'} C_{ee'}w_{e'}\). Thus \(C_{ee'}\) is the local synthesis matrix using \(Q_x,Q_y,R_e\) composed with the block \(P(e,e')\). Each input and output block has fixed dimension. For any entry \(C_{ee'}^{\,\prime}\), temporarily denoted by \(a\), and a scalar \(q\) in this band, with \(d=d(e,e')\) the minimum endpoint distance, we have
\[
 \|a q\|\le C b_0^2 e^{-c d/\sqrt{b_0}}\|q\|,\qquad
 \|q\nabla a\|\le C b_0^4 e^{-c d/\sqrt{b_0}}\|q\| .          \tag{93}
\]
Here and below exponential constants may decrease. For details, a unit \(q\) gives the law \(|q|^2d\mu\). The envelope proof in §2 at time \(1/b_0\) dominates it by mass at most \(e^2\) with parameter \(b_0\). After normalization, the proofs of (7), (9), (48) and §17.1 apply: the \(p\)-norms of \(l_x^{-1}\) for \(p<10\) cost \(C_p\sqrt{b_0}\), and those of blocks of \(P,G\) for \(p<11\) cost \(C_p b_0\) times the indicated distance exponential. The first bound of (93) follows by Hölder for two inverse factors and one block. For derivatives of the local matrices there are at most three inverse factors and one block, at a bounded number of generators. In squared norm the exponents can be chosen since \(6/10+2/11<1\).

By §20.3 a derivative of \(P(e,e')\) on a link \(e''\) uses a bounded sum of products of a \(P\) block on one side and a \(G\) block on the other, with one endpoint of each within distance one of \(e''\). Including the two inverse factors, Hölder is possible since \(4/10+4/11<1\). The norm per derivative costs at most \(C b_0^3\) times \(\exp[-c(d(e,e'')+d(e'',e'))/\sqrt{b_0}]\). In summing the squares, retain half the exponential for the distance from \(e\) to \(e'\), and use the other half to sum over \(e''\), costing at most \(C b_0^{3/2}\) in the square. This follows by counting at most \(C(n+1)^2\) links at distance \(n\) from a fixed link on the cube, by shortest coordinate representatives. Thus the norm costs at most \(C b_0^{3+3/4}\), proving (93). The differential formulas can be applied on the full-rank set. At each fixed volume the regularizations in §§18.3, 20.3 converge also in this weighted derivative norm. Indeed each \(G_\delta\) block is dominated by the geometric mean of the two diagonal norms of \(G\), by positivity, and the \(P_\delta\) blocks have norm at most one. This provides integrable domination by the same strict moment inequalities, even without retaining spatial decay for this limiting argument.

The product \(a\nabla q\) requires care because \(\nabla q\) need not be in the band. In the actual ground measure, for real entries,
\[
      \|a\nabla q\|^2
          =2\langle a q,a L_0 q\rangle
                    -2\langle a\nabla q,q\nabla a\rangle .
\]
Use (93) on \(q\) and on \(L_0 q\), whose norm is at most \(J\|q\|\). Absorb half the left hand side to obtain
\[
             \|\nabla(a q)\|\le C b_0^4 e^{-c d/\sqrt{b_0}}\|q\|.
\]
One may first use bounded smooth regularizations and then pass to the limit, since \(q,L_0q\) and their derivatives are smooth at fixed volume. The row and column sums of the exponentials now cost \(C b_0^{3/2}\). Applying Cauchy–Schwarz with these weights to the block sums gives
\[
           \|c(w)\|\le C b_0^{7/2}\|w\|,\qquad
           \|\nabla c(w)\|\le C b_0^{11/2}\|w\|.
\]
Again \(\langle b,c(w)\rangle=\langle v,w\rangle\). Correct away the low band by (80) as in §21.1. The corrected form norm squared is at most \(C(b_0^{11}+B^{14}b_0^7)\|w\|^2\le C b_0^{21}\|w\|^2\). Take the band test \(w=\mathbf1_{[0,J]}(L_0)v\) to prove (90). The bound on the high tail \(C\|v\|^2/(1+T)\) then proves (91). \(\square\)

### 21.3 A late-time bound without an incoming spectral or polynomial restriction

**PROVED.** For \(f_u\) as in §15, put \(v_u=\nabla f_u\). At any \(s>0\) divide by the remaining correlation and define
\[
 \begin{split}
     X_s(J)&={\displaystyle\int_s^\infty
              \|\mathbf1_{[0,J]}(L_0)v_u\|^2du\over C_A(2s)},\\
     Y_s(T)&={\displaystyle\int_s^\infty
              \|\mathbf1_{(j_*,T]}(L_0)b(f_u)\|^2du\over C_A(2s)} .
 \end{split}
\]
The denominator equals the integral of the whole squared electric gradient by §15. Equations (90)–(91) prove
\[
   \boxed{\qquad
       Y_s(T)+{C\over1+T}\ge c(B+J)^{-21} X_s(J).
   \qquad}                                                      \tag{94}
\]
This also holds at one single age with division by \(\|v_s\|^2\) instead of the time integrals. Fix \(g=1,J=1\). There are absolute \(T<\infty\) and \(c_1>0\) such that
\[
                      1-X_s(1)+Y_s(T)\ge c_1 .                  \tag{95}
\]
Indeed take \(T\) so the remainder in (94) is below half its coefficient on the right, and reduce the coefficient to at most one if necessary. This gives a bound even without knowing which part of the electric response is at low energy. More generally for **each** fixed \(J\), either at least half of it is above \(J\), or the ordinary neutral response has at least \(c(B+J)^{-21}/4\) of the total in a finite positive energy interval, with the upper endpoint of order \((B+J)^{21}\). Every contribution to the latter survives an additional fixed time \(\tau\) with at least the squared fraction \(e^{-2\tau T}\).

**PROVED, free violation.** On the free singlet square the electric gradient has coefficients linear in the oscillator coordinates. Its coefficient energy is \(\omega_1\), even at arbitrarily late ages. Thus \(X_s(1)=1\) for large \(N\). The entire \(Y_s(\infty)\) is \(O(N^{-2})\) by §17.2, including when \(s\) grows faster than the side. This violates (94)–(95) and the pointwise estimate (91). Both inequalities in (90) fail too, since the normalized frames have the same free upper bound and the right hand resolvent probes energy \(\omega_1\).

**ARGUED, distinction from a charge cost.** A positively charged energy threshold alone can be kinematic. In fact for the adjoint vector attached to a site, its three infinitesimal gauge rotations have squared norms summing to twice its squared norm, pointwise by equivariance. Each generator is a sum of at most six incident link derivatives with orthogonal changes of axes. This gives the elementary lower bound \(1/6\) on its coefficient energy by Cauchy–Schwarz and the half in the kinetic form. That calculation supplies no bound on the amount below an arbitrarily high \(J\), nor on the accompanying neutral response in a finite window. Equation (94) ties the two spectra directly. It allows the electric response of an exceptionally slow signal to go to ever higher energies. Whether this occurs on the true law is open here.

## 22. A comparison using only ordinary scalar Wilson readings at physical times

**PROVED. Main estimate of this continuation.** It is possible to eliminate the charged measurement in (94). The resulting question is elementary to state. Change the links of a loop along the electric gradient of an arbitrary neutral signal, one link at a time. How well can those changes cancel when the links move together? Compare the responses after allowing actual physical time evolution. Both measurements below use the **same loops**, and every propagated state is a scalar.

Take the cube \(N\ge4\). Let \(\mathcal C\) consist of every elementary square and the following two closed walks for each choice in (70). Starting at \(x\) traverse its square, travel on \(e\) to \(y\), traverse the other square with either orientation, and return on \(e^{-1}\). Count the list with its multiplicities. Each walk has length at most ten. For any invariant real \(f\) in the first derivative form domain put
\[
       a_{C,l}(f)=\nabla_l W_C\cdot\nabla_l f,\qquad
       b_C^{\,\Sigma}(f)=\sum_{l\in C} a_{C,l}(f).
\]
Use each distinct underlying link once in this sum. Its derivative changes all traversals of that link. The index \(l\) is a spatial link, not a color component. Gauge rotations rotate both factors at its base point, leaving each scalar unchanged. In the quantum notation of (36), these are the negatives of the double commutators using the single-link kinetic energy and the total Hamiltonian, respectively, on the vacuum. All measurements on the left and right are specified without choosing color frames from distant fields or inverting a measured matrix.

Write \(P_t=e^{-tL_0}\). The sums below are squared norms of individual states, with the sum over links taken **inside** the norm only on the right. For every \(\tau>0\),
\[
 \boxed{\quad
    \sum_{C,l}\|P_\tau a_{C,l}(f)\|_\mu^2
       \le C_1 B^{12}(B+\tau^{-1})^{21}
            \int_0^1 \sum_C
             \|(P_t-P_{t+1})b_C^{\,\Sigma}(f)\|_\mu^2\,dt .
       \quad}                                                    \tag{96}
\]
Here \(C_1\) is numerical. In particular one can take \(g=\tau=1\) once for all boxes. The right side uses physical times only up to two. The difference removes the entire vacuum part of the **summed** change, even though the left side includes any mean changes of individual links. A stronger version replaces the right hand side by
\[
        C_2(B+\tau^{-1})^{21}
           \sum_C\big\langle b_C^{\,\Sigma},
            \mathbf1_{(j_*,\infty)}(L_0)(1+L_0)^{-1}
                              b_C^{\,\Sigma}\big\rangle .         \tag{97}
\]
Thus there is no error proportional to the unpropagated response. The surviving individual changes cannot be paid for exclusively by the very low physical energies of their sums.

**Proof.** In (90) one has a band bound on \(v\) tested by arbitrary arrays. We first prove the needed version on the *partial scalar changes themselves*. A direct substitution of a product of a low state and a multiplier into the band would be invalid. Instead, for scalar test functions \(q_{C,l}\) all in \(L_0\le J\), use the equivariant array
\[
                     w_l=\sum_{C\ni l}(\nabla_l W_C) q_{C,l}.
\]
We claim that its coefficients \(c(w)\) in §21.2 satisfy the very same estimates there with \(\|q\|\) in place of \(\|w\|\). Indeed the matrix from the inputs \(q_{C,l}\) to the coefficients is obtained by composing each \(C_{el}\) of §21.2 with \(\nabla_l W_C\). This new factor has bounded norm and bounded full first derivative norm pointwise because at most ten generator insertions per differentiation and only a fixed set of links occur. There are a bounded number of choices of \(C\) per \(l\) by the fixed lengths and bounded degree of the graph. Thus both bounds of (93) hold for each new entry. The subsequent integration by parts now differentiates the **original band vector** \(q_{C,l}\), with \(L_0q_{C,l}\) still in its band. The row and column estimates and the correction (80) give a vector \(z\) with
\[
     \Pi_* z=0,\qquad
     \|(1+L_0)^{1/2}z\|^2\le C(B+J)^{21}\|q\|^2,\qquad
     \langle z,b(f)\rangle=\langle w,\nabla f\rangle
                              =\langle q,a(f)\rangle .
\]
Here \(b(f)\) is still the response of the differences in (70). It costs at most a numerical multiple of the sum for the individual traces in (97) in the squared weighted norm, by (35), linearity and the two-term square inequality. Duality therefore proves
\[
          \|\mathbf1_{[0,J]}(L_0)a(f)\|^2
             \le C(B+J)^{21}
                     \sum_C\mathcal I(b_C^{\,\Sigma}(f)).        \tag{98}
\]
Smooth invariant inputs are dense in the invariant form domain by spectral approximation. Both response maps are bounded from the gradient norm into the sum of \(L^2\) spaces by the bounded incidence and derivatives. Thus (98) extends as stated. Integrate (98) against \(2\tau e^{-2\tau J}\,dJ\) on \(J\ge0\). The left side becomes exactly \(\|P_\tau a\|^2\) and the integrated factor is at most \(C(B+\tau^{-1})^{21}\) by expanding the fixed power and integrating. This proves (97).

Finally the multiplier on the right of (96) before the constant is
\[
           (1-e^{-E})^2 \int_0^1 e^{-2tE}\,dt .
\]
The integral is at least \(e^{-2}/(1+E)\) by restriction to the first \(1/(1+E)\) units of time. On \(E>j_*\) the first factor is at least \(c j_*^2\ge c'B^{-12}\), with \(j_*\) as in §18. Thus (97) implies (96). \(\square\)

**PROVED, version with strictly positive times only.** For any \(\epsilon>0\), at fixed \(B,\tau>0\) there is a finite \(K(B,\tau,\epsilon)\) such that
\[
  \sum_{C,l}\|P_\tau a_{C,l}(f)\|^2
       \le \epsilon\|\nabla f\|^2+
           K(B,\tau,\epsilon)\sum_C
                        \|(P_1-P_2)b_C^{\,\Sigma}(f)\|^2 .      \tag{99}
\]
In (97) the energy tail above \(T\) costs at most \(C(B+\tau^{-1})^{21}\|\nabla f\|^2/(1+T)\) by bounded overlap. Choose \(T>j_*\) to make this at most the first term of (99). On \((j_*,T]\) one has \(e^{-E}(1-e^{-E})\ge e^{-T}(1-e^{-j_*})\). This gives (99). No short-delay limit of the right hand side is needed for this version.

### 22.1 The same loop test on three free colors

**PROVED.** On the free theory use the quadratic trace \(1-\frac12|F_C|^2\) in the convention where \(F_C\) is the linear oriented flux of the walk. A different fixed normalization of flux changes both sides by the same factor. The connecting link cancels on retracing. A flux derivative is a closed current and is orthogonal to exact and constant fields, so the gradient on the physical transverse coordinates has the same link components. The individual contributions are defined by pairing these transverse gradients on that link. Test the centered singlet square \(f\) of §8.

For any of the walks the flux is a sum of at most two signed unit square curls. Its variance per color is bounded, and its change along the normalized transverse wave \(p\) is at most \(C/(N\sqrt{V_N})\) by differencing opposite sides. Thus by the fourth moment calculation in (43)
\[
             \sum_C\|b_C^{\,\Sigma}(f)\|^2
                      \le C N^{-2}\|\nabla f\|^2 .               \tag{100}
\]
For a lower bound on the left side of (96), keep only elementary \(12\) squares and one direction-2 link \(l\) in each, say the one based at the base site of the square. The change on that link alone is, up to sign, \(2p_l\,q\cdot F_C\) with \(q\) the three wave coordinates. For any one color the variance of \(F_C\) is bounded below by a numerical constant, since the boundary has squared norm four and the covariance is bounded below on transverse modes by \(1/(2\sqrt{12})\). The rows in color are independent. For a centered real Gaussian pair \(Q,F\), \(\operatorname{Var}(QF)=\mathbb E Q^2\,\mathbb E F^2+(\mathbb E QF)^2\), by the fourth moment formula. Hence even after subtracting the individual means the sum costs at least \(c\mathbb E|q|^2\), using \(\sum_l p_l^2=1\). Every product belongs to oscillator degrees zero and two and has no energy above \(2\sqrt{12}\) by the explicit free spectrum. It follows that
\[
             \sum_{C,l}\|P_\tau a_{C,l}(f)\|^2
                 \ge c e^{-4\sqrt{12}\tau}\|\nabla f\|^2 .      \tag{101}
\]
This remains true for the centered individual changes. Since the spectral multipliers of both \(P_t-P_{t+1}\) and the weight in (97) are bounded by one, (100)–(101) violate (96) and (97) at every fixed \(\tau>0\). They violate (99) for any \(\epsilon\) smaller than half the coefficient in (101). This comparison uses the sum of changes of the *same scalar* to test cancellation. It requires no spectral observation of a single free color.

### 22.2 The actual time observable

**PROVED.** In (96) take \(f=f_s=e^{-sL_0}A\) for **any** centered invariant initial signal at **any** age \(s>0\). For a real slice reading \(h\) write \(R_h(t)=\langle h,P_t h\rangle\), without subtracting its mean. The two sides before constants are now
\[
    \sum_{C,l} R_{a_{C,l}(f_s)}(2\tau),\qquad
    \sum_C \int_0^1 [R_{b_C^\Sigma(f_s)}(2t)
             -2R_{b_C^\Sigma(f_s)}(2t+1)
                 +R_{b_C^\Sigma(f_s)}(2t+2)]\,dt .               \tag{102}
\]
This follows from self-adjointness and composition. Both are nonnegative, and the second uses only connected information since the constant terms cancel. Integrating over all \(s\ge s_0>0\) and dividing by \(C_A(2s_0)\) keeps (96) unchanged, by bounded overlap and the energy integral of §15. The free violation persists at every age and after that integration, since the wave square is a single eigenstate. Thus the distinction cannot be removed by allowing arbitrary prior physical propagation of this free signal.

**Scope.** These are correlations of responses formed by differentiating the prediction at the chosen age. The time differences in (102) act on those responses. Applying them to the original two-point function of \(A\) would be a different assertion. An extra independent neutral variable invisible to every link makes both sides of (96) zero for a signal of that variable alone. Use (74) or (95) with the full kinetic norm to test that particular evasion. Even jointly these statements allow slow decay of a signal whose measured motion per unit time is small.

## 23. A necessary delay, already on one fixed Yang–Mills box

**PROVED, counterexample on the actual law.** The delay on the left of (96) cannot simply be removed, even if on the right one allows the **entire instantaneous** squared norm of the summed changes. More quantitatively, fix any one cube \(N\ge4\) and coupling \(g>0\). Constants with subscript \(\Lambda\) below may depend on this box and coupling. For all sufficiently small \(\tau>0\), any constant \(K(\tau)\) making
\[
        \|P_\tau a(f)\|^2\le K(\tau)
               \int_0^1\|(P_t-P_{t+1})b^\Sigma(f)\|^2dt
\]
true for all smooth invariant \(f\) must satisfy
\[
                         K(\tau)\ge c_\Lambda \tau^{-2}.        \tag{103}
\]
If instead the right hand norm is just \(\|b^\Sigma(f)\|^2\), then \(K(\tau)\ge c_\Lambda/\tau\). At \(\tau=0\) no finite constant works in either comparison. The example keeps the **partial** response nonzero at leading order. The identity field in §14.2 would lose both responses together.

### 23.1 An invariant tube around commuting holonomies

**PROVED.** Use diagonal matrices \(\exp(i\theta\sigma_3)\). Give every direction-1 link the angle \(\theta_0/N\), with \(0<\theta_0<\pi\). Set all other angles to zero except one direction-2 link, with angle \(\alpha\in(0,\pi)\). Call this field \(U^0\). Through each transverse site there is a straight winding in direction 1, based at first coordinate zero. Write \(H_r\) for these holonomies, and near the gauge orbit of \(U^0\) put
\[
                      \phi=\sum_r\arccos W(H_r).
\]
Each term is smooth there by the interior angle choice. On nearby configurations gauge equivalent to diagonal ones, choose their common axis so the winding angles are all in \((0,\pi)\) in that frame. In a diagonal gauge the gradient of \(\phi\) on each direction-1 link is \(1/2\) in the common unit Lie algebra axis, and is zero elsewhere. Indeed only one winding uses this link. Inserting the generator \(i\sigma_3/2\) changes the oriented angle by \(1/2\), and either off-diagonal generator has zero linear trace against a diagonal matrix. All the test walks have zero signed number of steps in direction 1, even if they wind around a periodic seam while being drawn. Consequently in this locus
\[
               \mathrm d\phi[\nabla W_C]=0\quad(C\in\mathcal C).
                                                                  \tag{104}
\]
But for an elementary \(12\) square containing the exceptional link and a direction-1 link \(l\) in it, \(|\nabla_l\phi\cdot\nabla_l W_C|=|\sin\alpha|/4\) at \(U^0\). Shrink the neighborhood so this one partial pairing stays bounded below by a positive constant.

Here are coordinates and cutoffs for this locus. Fix a spanning tree and send its links to identity using parallel transport to a root. The original field is parametrized smoothly and invertibly by the tree links and the remaining \(m\) based holonomies, \(m=\#\mathrm{links}-\#\mathrm{sites}+1\). To invert, undo the tree rotations on every remaining link. Gauge transformations on these holonomies act by common conjugation at the root. At least one of the remaining holonomies \(Q\) at \(U^0\) is noncentral, since otherwise every winding would be central. Fix it and put \(n=\operatorname{Im}Q/|\operatorname{Im}Q|\). For each other based holonomy \(q\) use as normal coordinates the two components of
\[
             y_q=\operatorname{Im}q-(n\cdot\operatorname{Im}q)n
\]
in a local orthonormal frame of \(n^\perp\), and as its longitudinal angle the argument of \(\operatorname{Re}q+i\,n\cdot\operatorname{Im}q\) in a small arc about its value at the chosen field. These are smooth coordinates near \(y=0\): the latter complex number is reconstructed as \((1-|y_q|^2)^{1/2}\) times its unit phase. Use the angle and axis of \(Q\) itself for its three coordinates. At \(y=0\) all holonomies commute. Their common axis can be oriented for the winding calculation above by reversing it if needed at the starting field. The signs remain common on a sufficiently small product of longitudinal arcs by continuity. The number of normal coordinates is \(k=2(m-1)>2\).

Use a nonnegative smooth cutoff of the longitudinal angles supported inside these arcs and equal to one on smaller arcs. Multiply it by \(\eta(|y|^2/\delta^2)\) with smooth \(\eta=1\) up to \(1/4\) and zero from \(1\) onwards. Denote the resulting invariant cutoff by \(\chi_\delta\), extended by zero. This uses no chosen frame of \(n^\perp\) in its definition. For estimates one can work in finitely many axis charts with compact smaller subcharts covering the sphere. Tree-link variables are unrestricted. The Haar density in these charts is smooth and positive and the finite-volume \(\psi_0^2\) likewise. Hence the support has probability at most \(C_\Lambda\delta^k\), and \(\|\chi_\delta\|^2\ge c_\Lambda\delta^k\). Its first and second derivatives are \(O_\Lambda(\delta^{-1})\) and \(O_\Lambda(\delta^{-2})\).

For the joint vector field \(Y_C=\nabla W_C\), however, we have
\[
       |Y_C\chi_\delta|\le C_\Lambda,\qquad
       |Y_C\phi|\le C_\Lambda\delta
                     \quad\text{on the tube}.                  \tag{105}
\]
To verify tangency, at any field with every link diagonal the gradient of a trace has only diagonal components, by the same off-diagonal insertion argument. Therefore it is tangent to the diagonal configurations. Equivariance under fixed gauge transformations gives tangency to the entire commuting locus. In these coordinates \(Y_C y=0\) at \(y=0\), hence \(Y_C y=O_\Lambda(|y|)\) by smoothness. This controls the derivative of the shrinking cutoff. The other inequality follows from (104) and smoothness on the fixed charts. Only finitely many fields \(Y_C\) occur at this volume.

### 23.2 Quantitative loss as the observation time goes to zero

**PROVED.** Take \(f_\delta=\chi_\delta e^{i\phi/\delta}\), subtracting its mean if desired. The complex notation combines two real tests. Any quadratic inequality for all real tests holds for their complex combination by adding the two real inequalities. In the partial change the differentiated phase and differentiated real cutoff have orthogonal real and imaginary coefficients after the common phase is removed. The partial pairing bounded below in §23.1 and (105) give
\[
 \begin{split}
      \|a(f_\delta)\|^2&\ge c_\Lambda\delta^{k-2},\\
      \|\nabla a(f_\delta)\|^2&\le C_\Lambda\delta^{k-4},\\
      \|b^\Sigma(f_\delta)\|^2&\le C_\Lambda\delta^k .
 \end{split}                                                     \tag{106}
\]
Indeed the partial changes have first derivatives bounded by \(C_\Lambda\delta^{-2}\) by the product rule. Each whole change \(Y_C f_\delta\) is bounded by \(C_\Lambda\) because of both estimates in (105). The estimates integrate over the small support. By \(1-e^{-2\tau E}\le2\tau E\),
\[
            \|P_\tau a\|^2\ge\|a\|^2-\tau\|\nabla a\|^2 .
\]
Set \(\delta^2=A_\Lambda\tau\) with \(A_\Lambda\) a sufficiently large fixed constant. At least half the lower bound for the partial norm in (106) remains. This already proves the claim for the entire instantaneous norm on the right and its failure at zero delay.

There is a further loss for the time average. For any scalar \(b\) supported in this tube,
\[
       \langle b,(1+L_0)^{-1} b\rangle
                             \le C_\Lambda\delta^2\|b\|^2 .     \tag{107}
\]
In \(k>2\) normal coordinates the inequality
\(\int |u|^2/|y|^2\,dy\le4(k-2)^{-2}\int|\nabla_y u|^2dy\) for compactly supported smooth \(u\) follows by integrating the divergence of \(y/|y|^2\) against \(|u|^2\) and using Cauchy–Schwarz. The boundary term at a shrinking sphere tends to zero like its radius to power \(k-2\). Use fixed smooth chart cutoffs covering the tube and integrate the longitudinal variables. Comparability of the metrics and densities on the compact chart pieces gives \(\|\mathbf1_{\rm tube}u\|^2\le C_\Lambda\delta^2(\|u\|^2+\|\nabla u\|^2)\), including the bounded cutoff derivatives. Pairing against \(b\) and taking the dual form norm proves (107). The multiplier in (96) is bounded above by \(C/(1+E)\) by integrating the exponential. Thus the integrated right hand norm is \(O_\Lambda(\delta^{k+2})\) by (106)–(107), proving (103). At zero delay let \(\delta\) decrease directly. \(\square\)

**PROVED, preparation qualification.** At any prescribed age \(s>0\), without a bound on the energy of the initial reading, these failures persist for predictions \(P_s A\). For each fixed \(\delta\) approximate the centered test in the form norm by a finite spectral sum \(h\) of invariant mean-zero eigenstates. It is \(P_s A\) with \(A=e^{sL_0}h\) a finite sum. All response norms in (106) needed in the final ratios, namely the propagated partial norm and the instantaneous or time-averaged whole norm, are continuous in that input form norm by bounded overlap. Thus any putative uniform comparison for those predictions would extend to the example. The example uses high frequencies and establishes no failure with a fixed incoming energy cap. It gives no sequence of small physical eigenvalues.

## 24. A shorter route on the four-dimensional Wilson law itself

**PROVED.** There is a conditional form of the cancellation estimate. It gives a second result at order one, now with the **ordinary isotropic Wilson action**, and shortens the path if the energy discount in (97) is not needed. For this result one only needs §§1–4, (35), (38), the coefficient formula of §14.1, the geometric and projection arguments (70)–(73), and the definition of \(a,b^\Sigma\) in §22.

Use four arbitrary periods, each at least four. Choose one time slice, write \(U\) for its spatial links and \(\mathcal B\) for the sigma field of all other links. At \(|\beta_p|\le\beta\) put \(b_0=1+\beta\). Take *any* smooth gauge-invariant real function \(f\) on the spatial slice, including an arbitrarily nonlocal one. Define \(a_{C,l}\) and \(b_C^\Sigma\) by §22 with just spatial links and the same walks of length at most ten. Then almost surely,
\[
 \boxed{\quad
   \sum_{C,l}|\mathbb E[a_{C,l}\mid\mathcal B]|^2
      \le C b_0^9\sum_C \operatorname{Var}(b_C^\Sigma\mid\mathcal B).
   \quad}                                                        \tag{108}
\]
The constant is independent of every boundary value. In particular take \(\beta_p=4\). On the left retain only what can be predicted about each individual change. On the right charge only the fluctuations of the **sums** that remain unpredictable with the same information. The right hand side vanishes for changes that cancel identically. There is no auxiliary field diffusion in this statement.

### 24.1 Conditional proof

**PROVED.** In fact (108) holds for any conditional density in \(U\) with the lower logarithmic Hessian bound (3) with parameter \(b_0\), up to a fixed numerical multiplier. With the exterior fixed the Wilson density has this property from the plaquettes directly. The density need not be invariant. In this proof all expectations are for this fixed conditional density. The horizontality needed in the argument is that of \(\nabla f\), which does not depend on the density.

Put \(b_e=\mathrm dG_e[\nabla f]\) for the ordinary matrix in (70), and \(m_e=\mathbb E b_e\). Use (72)–(73) with the two private lists, now at this single slice. With \(\mathcal N\) the normal projection of §18.3,
\[
   c b_0^{-6}\sum_e\|m_e\|_{\rm F}^2
       \le\mathbb E\|\mathcal N m\|^2
       =\mathbb E\|\mathcal N(m-b)\|^2
       \le\mathbb E\|m-b\|^2 .
\]
The first inequality uses the column and row integrations in the proof of (71) and needs only (3). Therefore
\[
               \mathbb E\|b\|^2
                    \le C b_0^6\sum_C\operatorname{Var}(b_C^\Sigma).
                                                                  \tag{109}
\]
Here (35) was used to express each centered matrix entry as a difference of centered summed changes.

For a fixed real array \(h_{C,l}\) form the same \(w_l=\sum_{C\ni l}h_{C,l}\nabla_l W_C\) as in §22. Put \(u=Pw\), with the Gauss projector at this configuration. Then
\[
     \sum h_{C,l}a_{C,l}=u\cdot\nabla f=\sum_e c_e(u):b_e ,
     \qquad \|c_e(u)\|_{\rm F}^2
           \le C(l_x^{-4}+l_y^{-4})|u_e|^2 .                    \tag{110}
\]
The first equality uses horizontality of \(\nabla f\), the second horizontality of \(u\) in (38) as in §14.1. We will show
\[
                       \mathbb E\sum_e\|c_e(u)\|_{\rm F}^2
                                     \le C b_0^3\sum h_{C,l}^2. \tag{111}
\]
This is the step at which an uncontrolled inverse or a count of every site would spoil (108).

Write \(s_l^2=\sum_C h_{C,l}^2\) using only walks containing \(l\). Pointwise \(|w_l|\le Cs_l\) and \(\sum_e|u_e|^2\le C\sum_l s_l^2\) by bounded overlap and orthogonal projection. For \(L=b_0^{2/3}\), set \(w_{el}'=(1+d(e,l)/L)^4\) in spatial link distance. For either endpoint \(x\) of \(e\),
\[
       \mathbb E\left[l_x^{-8}\sum_l w_{el}'\|P(e,l)\|_{\rm F}^2\right]
                                 \le C b_0^4 .                  \tag{112}
\]
Indeed inside distance \(L\) the weight is bounded and the sum of squared block norms in a row is at most three by \(P^2=P=P^*\). Use the eighth inverse moment in §17.1. Outside, (9) with the present parameter and the inverse moments give
\[
          \mathbb E[l_x^{-8}\|P(e,l)\|_{\rm F}^2]
                         \le C b_0^6 e^{-c d(e,l)/\sqrt{b_0}}
\]
by Hölder since \(8/10+2/11<1\). To sum, save half the exponential at \(d>L\), giving \(e^{-c' b_0^{1/6}}\). The other half absorbs the weight and sums to at most \(C b_0^{3/2}\) by the three-dimensional shell count. The saved exponential absorbs the surplus powers of \(b_0\). This proves (112) even if the box is smaller than \(L\) in one or more directions.

Weighted Cauchy–Schwarz in \(u_e=\sum_l P(e,l) w_l\), followed by (112), gives
\[
        \mathbb E\sum_{e=(x,y)} (l_x^{-8}+l_y^{-8})|u_e|^2
           \le C b_0^4\sum_{e,l}(w_{el}')^{-1}s_l^2
           \le C b_0^6\sum_l s_l^2 .
\]
The last column sum is \(O(L^3)\), since the power four exceeds the spatial dimension. Apply Cauchy–Schwarz once more against the unweighted bound on \(\sum|u_e|^2\) to prove (111). Finally take the expectation in (110), use (109) and (111), and dualize over unit \(h\). This proves (108). \(\square\)

**PROVED, information and locality.** The same bound holds if one conditions on *less* than \(\mathcal B\), by conditional Jensen on the left and conditional variance decomposition on the right. In particular one may give just a whole earlier time slice. There is also a local strengthening with the original \(\mathcal B\): in (109) one may use for each matrix \(e\) the expected conditional variance given every link **except** its sixteen private links in §17.1. Indeed those conditions still permit both integrations in (73). Apply the normal argument with this more informed mean separately for each \(e\), then integrate back. With the centered trace differences this gives a version of (108) charging only the conditional variances of the associated walks under those local redraws, summed with their indexed multiplicities. This refinement uses no independence of the sixteen links.

**PROVED, a physical time consequence on the Hamiltonian law too.** For \(U\) one physical delay \(\tau\) in the future of a specified configuration, the density obeys (3) with parameter \(B+1/\tau\), as in §17.2. Applying (108) and integrating the starting point in the vacuum gives
\[
    \boxed{\quad
       \|P_\tau a(f)\|^2\le C(B+1/\tau)^9
          \left(\|b^\Sigma(f)\|^2-\|P_\tau b^\Sigma(f)\|^2\right).
          \quad}                                                  \tag{113}
\]
It also applies given both full time endpoints at distances \(\tau\) on the two sides, before averaging. The variance difference in (113) has multiplier \(1-e^{-2\tau E}\). It charges the high end more heavily than (97). Unlike an inequality comparing \(\|a\|^2\) to \(\|b^\Sigma\|^2\), (113) is consistent with the counterexample. It holds for all ages and all rectangular spatial boxes.

### 24.2 Free failure on the isotropic four-dimensional lattice

**PROVED.** Use the periodic free Maxwell action in three independent colors, spatial side \(N\), time period at least four. Drop constant harmonic modes and pure gauges. On a spatial slice use the wave square of §8, now with its variance computed in this periodic four-dimensional law. The two slice readings in the proof below use only spatially transverse nonzero modes and curls. In particular the violation works when the predicting information is just the spatial field one time step earlier. By the information statement above this suffices also for the test giving all exterior links.

For a spatial Fourier mode \(k\ne0\) transverse to its spatial momentum, the temporal covariance is
\[
                (D_t+\omega(k)^2)^{-1}
\]
on the time circle in unit action normalization, with \(D_t\) the positive nearest-neighbor Laplacian. Indeed the spatial curl square is \(\omega(k)^2\) on this polarization and the temporal curl contributes its time difference square without a cross term with the time component, which couples only to the longitudinal polarization. This also describes each spatial curl after applying its Fourier multiplier. The covariance at one step is at least \(1/(2+\omega(k)^2)\) times its diagonal value. In the inverse equation at distance one the two neighbor values include the diagonal, and all entries are nonnegative by the geometric expansion of the inverse in the adjacency matrix divided by \(2+\omega(k)^2\). Thus the factor is at least \(1/14\). The equal-time covariance is between \(1/(4+\omega(k)^2)\) and \(1/\omega(k)^2\) as a scalar on this polarization by the spectrum of \(D_t\). Consequently each color of a spatial elementary curl has variance bounded above and below by numerical constants, by the curl multiplier and the boundary norm argument in §22.1.

Let \(q_t,F_t\) denote the three wave and elementary \(12\) curl coordinates at times \(0\) and \(-1\) in the calculation of (101). The covariance of \(q_0\cdot F_0\) with \(q_{-1}\cdot F_{-1}\) is at least \(c\,\mathbb E|q_0|^2\). Indeed in each color one term is the product of the two one-step covariances just bounded below. The other term is the square of the cross covariance by time reflection. The variance at \(-1\) is at most \(C\mathbb E|q_0|^2\) by Gaussian fourth moments. Test the conditional expectation against the centered product at \(-1\) and apply Cauchy–Schwarz. With the factors \(2p_l\) and sum over \(l\) in (101), the expected left side of (108) is at least \(c\mathbb E|q_0|^2\). The expected sum of conditional variances on the right is at most the sum of the unconditioned second moments, bounded by \(C N^{-2}\mathbb E|q_0|^2\) as in (100). This disproves (108) with any fixed volume-independent factor. Any fixed positive common rescaling of the Gaussian precision changes only constants.

**Scope.** In the Wilson case the whole derivative of the prediction is still the derivative of a slice function. For example one may take the conditional prediction of a remote invariant reading from that slice in the periodic law. Such a prediction is invariant by a change of gauge in the integral, and smooth for bounded readings off the slice by differentiating the smooth strictly positive finite-volume integrals. No identification of a diffusion in field variables with time translation was made. The comparison does not itself give a lower bound on the left hand side for general predictions.

## 25. No limit on loop length or the number of active links

**PROVED.** In the conditional law of §24 one can control the **whole electric norm** for a large class of signals. The degree restriction here is on each link separately. There is **no restriction on total degree**. For arbitrary signals there is a projection version.

Work for the moment in the fixed conditional measure \(\rho\) of §24.1. The statements apply also to the continuous-time vacuum or one of its bridges, with their respective \(b_0\). Denote by \(\mathsf A_d\) the orthogonal projection in \(L^2(\rho)\) onto polynomials of degree at most \(d\) in each link separately, acting componentwise. This is a finite-dimensional space even though it includes products involving every link. It is not a spectral band for time translation. For each spatial link \(e\) let \(\mathcal B_e\) fix all spatial links except its sixteen private links of §17.1. Define
\[
       \mathcal V(f)=\sum_e\sum_{i,j=1}^{12}
           \mathbb E_\rho\operatorname{Var}_\rho
              \big(\mathrm d(G_e)_{ij}[\nabla f]\mid\mathcal B_e\big),
             \qquad D=d+b_0^2,\quad d\ge0 .
\]
These are variances of ordinary trace differences. Replacing them by the sums of variances of their constituent traces increases the available upper bound, by the two-term inequality. Then
\[
 \boxed{\begin{split}
    \|\mathsf A_d\nabla f\|_\rho^2
                         &\le C b_0^6 D^6\,\mathcal V(f),\\
    \|\nabla f\|_\rho^2 &\le C b_0^6 D^4\,\mathcal V(f)
           \qquad\text{if }f=\mathsf A_d f .
 \end{split}}                                                     \tag{114}
\]
The first line is for every invariant smooth \(f\). In the second \(f\) is invariant too. For example \(d=1\) covers arbitrary linear combinations of traced walks that never reuse an underlying link, even winding ones, and products of such traces on disjoint links. Neither their diameters nor their coefficients enter the bound. The second estimate also holds for the gradient of a general \(f\) if that gradient itself is in the projected space.

**Proof of the second line.** In (110) use \(u=\nabla f\) directly as the horizontal vector in (38). It is already horizontal, with no need to project. An electric derivative preserves the degree bound on its own link and on every other one. For each endpoint \(x\), (78) applies to each entry of \(u\) with \(p=4\): in its proof the degree in the twelve private variables together is at most \(12d\), and the conditional log slope is bounded by \(C b_0\) in each link by periodicity and (3). Thus the expected squared coefficient cost is at most \(C D^4\|u\|^2\). The local version of (109) gives \(\mathbb E_\rho\|b\|^2\le C b_0^6\mathcal V(f)\). Cauchy–Schwarz in the synthesis pairing proves the claim.

**Proof of the first line.** We establish a uniform one-link estimate for the measures \(|q|^2d\rho/\|q\|^2\) with \(q=\mathsf A_d q\ne0\). Conditional on other links, the following have probabilities at most \(Cr\) and \(Cr^2\) respectively for \(0<r<1\):
\[
       |a\cdot z|\le r/D,\qquad |A R_l^{\pm1} B' n-m|\le r/D . \tag{115}
\]
Here \(z\) is the imaginary vector after any fixed quaternion isometry of the kind used in §17.1, \(a,n,m\) are unit vectors, and \(A,B'\) are fixed rotations. The conditioning leaves the tested link \(l\) free. If a conditional normalizer vanishes, those exterior data have probability zero in the tilted law.

To prove (115), first work in single-link Haar space with test polynomial of degree at most \(d+\lceil b_0^2\rceil\). Its free kinetic spectral support is bounded by \(C D^2\). On a free heat bridge with time \(D^{-2}\) to each endpoint use the strip inequality of §10.3 and the cap inequality (4). They cost \(Cr\) and \(Cr^2\). Remove the two heat factors on this polynomial space as in (30), at bounded cost. Next multiply the actual degree-\(d\) polynomial by the **one-link** localizer of (78), use the Haar estimates, then integrate the center with the original conditional density. The density comparison there uses only the one-link log slope bound, so the same estimates hold after this integration. This proves (115), uniformly in the other links and in the polynomial coefficients.

The proofs of (6)–(10) and §17.1 used only these one-link bounds for their probability estimates. Consequently under each such tilted law the inverse moments and the exponential block estimates used in (112) hold with \(b_0\) there replaced by \(D^2\). This is true also for a mixture of those normalized laws, directly by averaging their bounds. No Hessian bound on the logarithm of \(|q|^2\) is asserted.

Now test \(\nabla f\) against any array \(w\) of these polynomials and put \(u=Pw\). For each input link \(l\) with \(\mathbb E_\rho |w_l|^2>0\), use the probability proportional to \(|w_l|^2d\rho\). It is one of the mixtures just described. Writing \(\omega_{el}=(1+d(e,l)/D^{4/3})^4\), the weighted Cauchy–Schwarz step takes the explicit form
\[
 \mathbb E_\rho[l_x^{-8}|u_e|^2]\le
   \sum_l \omega_{el}^{-1}\mathbb E_\rho\left[
       |w_l|^2 l_x^{-8}\sum_k \omega_{ek}\|P(e,k)\|_{\rm F}^2\right]
     \le C D^8\sum_l\omega_{el}^{-1}\mathbb E_\rho |w_l|^2 .
\]
Indeed apply (112) to the **whole inner row sum** in the law tilted by the single input \(l\). Zero inputs give zero terms. Now \(\sum_e\omega_{el}^{-1}\le C D^4\). As in (111), Cauchy–Schwarz with the unweighted contraction gives \(\mathbb E_\rho\sum_e\|c_e(u)\|^2\le C D^6\|w\|^2\). Pair with \(b\) and use the local version of (109). Taking \(w=\mathsf A_d\nabla f\) proves the first bound. This proof does not require \(w\) to be equivariant, so it is valid even with the exterior held fixed. \(\square\)

**PROVED, scope and free failure.** To test (114) on linear transverse fields, use the restrictions of the corresponding coordinate polynomials, with the full gradient understood on transverse coordinates and written in links. The free wave square has per-link degree at most two, and its gradient is linear. Every conditional variance in \(\mathcal V(f)\) is bounded in expectation by the corresponding second moment. On the Hamiltonian free law these sum to \(O(N^{-2})\|\nabla f\|^2\) by §17.2. On the isotropic free law the same conclusion after averaging the exterior follows by §24.2 and (100). In either case (114) fails at fixed \(d=2\). This does not identify a free bilocal color contraction with a product of separated single Wilson traces. For an interacting prediction of arbitrary age the first line controls its actual projected motion. It does not show that a fixed \(d\) captures a positive fraction of that motion.

## 26. Where the new estimates stop

**PROVED, a constraint on what an iteration would need to use.** In the continuous-time law take any one real invariant eigenfunction \(f\) above the vacuum, \(L_0 f=\lambda f\). For each of the two sides of (96) computed with \(f_s=P_s f\), the age dependence is *exactly* \(e^{-2\lambda s}\). This follows from linearity of all the responses and of propagation. Consequently neither taking arbitrarily large ages nor summing a succession of (96) at those ages gives a new factor per unit time on this eigenfunction. The same observation applies to (113). The time variance appearing in those estimates is that of a **derived scalar**, not that of the initial signal. In particular interpreting the coefficient \(1/K'\) in the summary as a decay rate for \(f\) fails even as an algebraic argument.

**FAILED, first unresolved estimate on this route.** At fixed bare coupling, a first missing bound is a volume-independent lower bound on
\[
             {\sum_{C,l}\|P_{\tau_0} a_{C,l}(f)\|^2
                       \over\|\nabla f\|^2}
\]
for all nonconstant invariant \(f\) of spectral support \(0\le L_0\le1\), for some fixed \(\tau_0>0\). This would remove the high-energy alternative for this measurement and this input band. It would still leave the time distribution of the motion open. A bound with no incoming frequency condition is ruled out for a fixed delay: on a fixed box take normalized-gradient eigenfunctions with eigenvalues tending to infinity. Their gradients are orthonormal by the form identity. Such invariant eigenfunctions exist since the invariant subspace contains all polynomials in a nonconstant plaquette, hence is infinite dimensional, and the resolvent is compact. The partial changes tend weakly to zero by their bounded multiplier map from gradients. The fixed-delay semigroup is compact and the list finite at that volume, so their propagated partial changes tend strongly to zero. This obstruction and the tube example in §23 have different hypotheses.

**GUESS for continuation.** A possible way to test the missing assertion is to first bound how much of a band gradient lives in \(\mathsf A_d\) for a fixed \(d\) in (114), using the Wilson vacuum equation on a single private link with the other coordinates left in the Hilbert space. A bound on the degree of the scalar in ordinary \(L^2\) would not suffice: the needed tail is relative to the squared gradient even at arbitrarily small eigenvalues. The estimate (49) pays a logarithm of volume for a union over indices. The tilting by *one input at a time* in §25 avoids precisely such a count for polynomial tests. It does not yet apply to a gradient from an incoming energy band. Even a successful bound on this degree tail would need further control of the total, including distant, derivatives for positive-time retention. I have not exhausted this route.


## 27. Which motions can be lost by a delay?

**PROVED.** There is a way of getting a bound on **all** derivatives together, uniform down to zero excitation energy, if the velocity is first changed by a matrix computed from the vacuum. In particular the high energy alternative of (95) cannot be realized on an arbitrary small set of links, even a set selected separately in every sample. Here and below in §§27–28 take (1), the product Riemannian metric there and \(\mu=\psi_0^2dU\). Put
\[
 S=\log\psi_0,\quad R=\operatorname{Hess}S,\quad
 A=R+h I,\quad h\ge C_0 B,\qquad v=\nabla f,\quad w=A^{-1}v .
\]
\(C_0\) is a sufficiently large absolute constant. Section 2 gives \(A\ge h I/2\). We use \(L_0\) for scalars and \(\mathscr L\) for its extension by the metric connection to tensors, explicitly \(-\tfrac12\operatorname{tr}\nabla^2-\nabla_{\nabla S}\). For every smooth real \(f\), invariant or otherwise,
\[
 \boxed{\quad
   \int\sum_i \langle\nabla_i w,A\nabla_i w\rangle\,d\mu
          +\tfrac12 h^2\|w\|^2
      \le \|v\|^2+2\langle w,\nabla L_0 f\rangle .
 \quad}                                                        \tag{116}
\]
The index runs over the whole product, including every pair of distant links in the quadratic form. In particular
\[
    h\|\nabla w\|^2+h^2\|w\|^2
      \le C\big(\|v\|^2+h^{-1}\|L_0 f\|^2\big).                 \tag{117}
\]
This uses the equation of the actual vacuum. Bounding its Hessian by its trace before this step would lose a factor of the volume.

### 27.1 The sign in the matrix equation

**PROVED.** First check the drift convention in a commuting frame. Temporarily write \(X_i\) for the left multiplications of §1, \(Y_j\) for right multiplications. Both frames are orthonormal, each commutes with the Laplacian, and \(X_i\) commutes with \(Y_j\). Differentiating \(\tfrac12\Delta S+\tfrac12|\nabla S|^2=V-k_0\) gives \(L_0 X_i S=-X_i V\). For clarity we give the tensor calculation of the second derivative as well. The sphere on each link has radius two and curvature \(\kappa=1/4\), so \({\rm Ric}=r I\) with \(r=2\kappa\). Write
\[
 \mathcal T(D)_e=\kappa\big((\operatorname{tr}D_{ee})I_3-D_{ee}\big)
\]
on the diagonal link blocks, with zero off-diagonal blocks. This map takes positive semidefinite matrices to positive semidefinite ones and \(\mathcal T(I)=rI\).

In an orthonormal frame normal at the point in question the commutator on a covector \(u\) is
\[
 [\nabla_i,\nabla_j]u_k=\kappa(\delta_{ik}u_j-\delta_{jk}u_i)
\]
when all three indices are in one link, zero otherwise. This follows from the round sphere curvature (equivalently differentiate the orthogonal tangent projection \(I-xx^{\mathsf T}/4\) in its Euclidean embedding), and on a covariant tensor the commutator acts on each slot. Hence
\[
 \mathscr L v=\nabla L_0 f+(R-rI/2)v,\qquad
 \mathscr L R=R^2-rR-\operatorname{Hess}V+
                 \mathcal T(R)+\mathcal T(dS\otimes dS).        \tag{118}
\]
Indeed \(\operatorname{tr}\nabla^2 df=d\Delta f+r\,df\). In tracing two derivatives on \(R_{ij}=\nabla_i S_j\), first interchange the inner derivative \(k\) with \(i\). Differentiating the commutator gives \(-\mathcal T(R)\). Interchanging the outer \(k\) with \(i\) on the two slots of \(R_{kj}\) gives \(rR-\mathcal T(R)\). The remaining divergence gives \(\nabla^2\Delta S+rR\). Also
\(\operatorname{Hess}(|dS|^2/2)=R^2+\nabla_{\nabla S}R+\mathcal T(dS\otimes dS)\)
by interchanging the derivative with the slot contracted against \(dS\). Substitute the ground equation. As a sign check, tracing the second equation gives \(\mathscr L\Delta S=|R|^2-\Delta V+r|dS|^2\), also obtained directly from \(\Delta S=2(V-k_0)-|dS|^2\).

It follows that \(\mathscr L A\ge R^2-rR-CB^2 I\), by §2 and positivity of \(\mathcal T\). Integrating the product rule gives
\[
 2\langle w,\mathscr L(Aw)\rangle
   =\int\sum_i\langle\nabla_i w,A\nabla_i w\rangle\,d\mu
        +\int\langle w,(\mathscr L A)w\rangle\,d\mu.
\]
Use (118) on \(Aw=v\). The polynomial difference
\(2(R-rI/2)A-(R^2-rR)=A^2-(h^2+rh)I\)
gives (116) on choosing \(C_0\) large. To get (117), with \(\delta_\mu\) the adjoint of the gradient, integrate by parts to obtain
\[
 \|\delta_\mu w\|^2
  =\int\left(\sum_{i,j}\nabla_i w_j\nabla_j w_i+
                         \langle w,(rI-2R)w\rangle\right)d\mu .
\]
Indeed differentiate \(-\operatorname{div}w-2dS(w)\), commute the divergence past the derivative using the same curvature formula and integrate the divergence with its drift. Bound the first term by \(\|\nabla w\|^2\) and the second by \(CB\|w\|^2\). Apply Cauchy–Schwarz to \(\langle\delta_\mu w,L_0 f\rangle\) and absorb into (116). This proves (117). No estimate of a third derivative of \(S\) in absolute value was used.

### 27.2 What a failure of the ordinary response would require

**PROVED.** For definiteness take \(g=1\), \(h=C_0 B\), invariant \(f\) of spectral support \(L_0\le1\) with \(v\ne0\). Define
\[
  \theta={\langle v,A^{-1}v\rangle\over\|v\|^2}.
\]
The frame coefficients of \(w\) have total componentwise Dirichlet form at most \(C\|v\|^2\), by (117), since the connection coefficients act only within each three-dimensional factor and \(\|L_0 f\|^2\le\|v\|^2/2\). Thus
\[
 \theta^2\|v\|^2\le C\langle v,(1+L_0)^{-1}v\rangle,\qquad
 \|\mathbf1_{[0,J]}(L_0)v\|^2/\|v\|^2
                       \ge c\theta^2-(1+J)^{-1} .              \tag{119}
\]
Use duality with \(w\), then split the resolvent. The first line of (90) therefore gives a lower bound \(c\theta^2\|v\|^2\) on the time integral there. On cubes, for the **ordinary** matrix of trace differences (70), (91) gives
\[
   {\|\mathbf1_{(j_*,T]}(L_0)b(f)\|^2\over\|v\|^2}
                    \ge c'\theta^{44}-(1+T)^{-1} .             \tag{120}
\]
Take \(1+J=C'\theta^{-2}\) in (119), with \(C'\) sufficiently large. The matrix identity (35) and the bounded number of links of the two walks per entry bound the numerator of (120) above by \(C e^{2\tau T}\sum_{C,l}\|P_\tau a_{C,l}\|^2\) for each \(\tau>0\).

For every selection \(I(U)\) of at most \(m\) links, even the \(m\) largest contributors to \(|v|^2\), one has
\[
     \int\sum_{e\in I(U)} |v_e|^2\,d\mu\le C m\theta\|v\|^2.     \tag{121}
\]
Indeed each three-by-three diagonal block of \(A\) has bounded trace by the individual second derivative estimate in §13.1, at this fixed \(B\). Apply Cauchy–Schwarz in the metric \(A\) to each coordinate of \(v=Aw\), then integrate. Consequently a sequence defeating the fixed delay of §26 must have \(\theta\to0\) by (120) and lose its entire share on **every** bounded selection. Its energy fraction on pointwise eigenspaces \(A\le M\) is at most \(M\theta\) by the inverse in the definition. This forces large **positive** collective eigenvalues of the vacuum log Hessian on the actual changing part of the state. The bare free singlet in §8 has \(R\) equal to minus the oscillator frequencies on transverse modes. For fixed large \(h\), \(\theta\) stays bounded below, whereas (100) contradicts (120) for fixed sufficiently large \(T\).

**FAILED as a uniform lower bound on \(\theta\).** Nothing in (116) prevents \(w\) itself being tiny. Replacing \(A\) by its diagonal blocks in the identity \(Aw=v\) would lose the contribution under investigation. A nearly constant extended signal can satisfy (121) with a very small right side. The proof uses a bound on the second derivative of \(V\), so the warning about other potentials still applies.


## 28. Change the representation and bound the whole transfer spectrum

**ARGUED, choice of question.** I would retain the continuum target and change the finite question. A good test is whether the **original** signal, with arbitrary previous preparation and arbitrary spatial support, loses a fixed fraction in the next time step. There is a pure simple-group Wilson action for which I can prove this at unit bare coupling. The representation matters. In particular it would be misleading to quote the numerical coupling without the face weight. This route is independent of §§1–27. The starting idea of localizing a heat-bath estimate on the four sides of a square comes from [row 2754, §12](drafts/push/2754-full.md#L628). I change the face, use a different estimate on that square and give a direct weighted proof in physical distance.

Let the lattice be a four-dimensional rectangular torus with every period at least four. On every positive link use \(SO(3)\), reverse by inversion. In rotation angle \(\phi\) write
\[
    \chi_2(U)=1+2\cos\phi+2\cos(2\phi)
             =(\operatorname{Tr}_3 U)^2-\operatorname{Tr}_3 U-1.
\]
This is the character on real symmetric traceless three-by-three matrices under conjugation. Use **exactly** the Wilson action for this faithful five-dimensional representation,
\[
   d\nu=Z^{-1}\exp\!\left(\sum_p t_p\chi_2(U_p)\right)\prod_e dU_e,
   \qquad t_p=t={1\over10g^2}\quad\hbox{in the homogeneous case}.       \tag{122}
\]
Here and in what follows \(dU\) is probability Haar. The quadratic term of \(t(5-\chi_2)\) is \(\phi^2/(2g^2)\), the same as in (1)'s isotropic \(SU(2)\) counterpart with \(4/g^2\) multiplying \(1-\cos(\phi/2)\). This explains the units. The maximum is unique at the identity, since \(\chi_2=4\cos^2\phi+2\cos\phi-1\) has range \([-5/4,5]\). There is a secondary maximum at \(\phi=\pi\) with value one. In particular at \(g=1\) the **entire oscillation** of the logarithm of a face weight is only \(5/8\). For the defining \(SO(3)\) trace at the same Hessian it is 2 and for the fundamental \(SU(2)\) trace on its group it is 8. The theorem belongs to a provably disordered regime in this discretization. It does not locate the physical crossover, and extrapolation between representations on the basis of their Taylor coefficients would be invalid.

### 28.1 A conditional square with arbitrary exterior

**PROVED.** On a face with some of its sides held fixed and \(n\) still free, the law of the remaining sides relative to a product of probabilities \(\nu_i\) has unnormalized kernel
\[
   \exp\{t_p\chi_2(X_1 X_2 X_3 X_4)\},\qquad
   d\nu_i(X)={e^{S_i(X)}\over Z_i}dX,\quad
   S_i(X)=\sum_{b=1}^{5}s_{ib}\chi_2(X A_{ib}) .                  \tag{123}
\]
The \(X_i\) use the orientation around this face. Fixed sides in the product are just fixed rotations. Other incident squares each use one of these sides, by the period condition. Inversion and cyclicity put their characters in the indicated form. Thus if \(0\le t_p\le t\) on all faces, \(0\le s_{ib}\le t\), with no assumption on the rotations \(A_{ib}\). This remains true under exterior conditioning anywhere in the torus.

For \(j=0,1,\ldots\) let \(D_j\) be real orthogonal spin matrices of dimension \(d_j=2j+1\), with character \(\chi_j\). The facts used here can be obtained on the double cover by taking degree \(2j\) homogeneous polynomials in two variables with the induced unitary action. The rotation weights are the integers \(-j,\ldots,j\), each multiplicity one, and the raising and lowering operators connect the monomials, giving irreducibility. The antilinear map on the two variables \((z,w)\mapsto(-\bar w,\bar z)\) induces a commuting real structure in even degree. These are all the irreducibles needed in tensor powers. Indeed the highest weight string in any such power splits off orthogonally by unitarity (on a vector of highest weight \(j\), the successive squared lowering coefficients in unit bases are \((j+m)(j-m+1)\) at weight \(m\), by the commutator of raising and lowering). Subtraction of weight lists gives one copy each of \(|i-j|,\ldots,i+j\) in \(i\otimes j\). Group averaging projects onto invariant vectors. In particular a unit invariant tensor has reduced matrix on a spin-\(j\) leg \(I/d_j\), since this matrix commutes with the representation and has trace one. These observations also give orthogonality of matrix coefficients with squared norms \(1/d_j\). The span is dense because the coefficients of \(D_1\) separate points and their polynomial products decompose by the same rule.

Define
\[
 e^{x\chi_2}=\sum_{j\ge0} C_j(x)\chi_j,\qquad
 C_j(x)=\sum_{n\ge0} T_{nj}x^n/n!,\qquad
 T_{0j}=\mathbf1_{j=0},\quad T_{n+1,j}=\sum_{k:\ |k-2|\le j\le k+2} T_{nk}.
                                                                    \tag{124}
\]
All coefficients are nonnegative for \(x\ge0\), and \(\sum_j d_j T_{nj}=5^n\) ensures absolute uniform convergence. The following bounds hold for (123), with \(m_0=1\),
\[
 \|\mathbb E_{\nu_i}D_j(X)\|_{\rm op}\le m_j,\quad
 y_j=C_j(5t)/d_j,\quad
 m_j={y_j\over 1+(y_j-t\mathbf1_{j=2})_+}\quad(j\ge1).            \tag{125}
\]
For the numerator before dividing by \(Z_i\), expand the exponential. For each list of \(n\) staples the matrix average has norm at most \(T_{nj}/d_j\). To see it, average \(D_j\otimes D_2^{\otimes n}\) to get the invariant projection of rank \(T_{nj}\). Contract each unit invariant vector in its orthonormal expansion against unit vectors on the marked leg on both sides. The two resulting norms are \(1/\sqrt{d_j}\) and the inserted tensor product of fixed rotations has norm one. This proves the bound \(y_j\) after summation. A second bound on the numerator is \(Z_i-1+t\mathbf1_{j=2}\). Indeed the integral with \(1+S_i\) costs at most \(5t/5\) at spin two and vanishes otherwise. The remaining scalar \(e^{S_i}-1-S_i\) is nonnegative with integral \(Z_i-1\), since each character in \(S_i\) has zero Haar mean. Maximize the smaller of the two bounds divided by \(Z_i\ge1\) to get (125). Translates, inversions and insertions of fixed rotations preserve the norm estimates.

For a product \(D_j^{[s]}\) of \(s\) such independent rotations in spin \(j\), interspersed with fixed rotations, one has for any real matrix \(B'\)
\[
 \mathbb E|\operatorname{Tr}((B')^{\mathsf T}D_j^{[s]})|^2
       \le V_{js}\|B'\|_{\rm F}^2,\qquad
 V_{js}={1\over d_j}\sum_{\ell=0}^{2j} d_\ell m_\ell^s.           \tag{126}
\]
On the \(\ell\) block of \(j\otimes j\) the expectation is a product of matrices of norm at most \(m_\ell\) for the random factors. The trace norm of the compression of \(B'\otimes B'\) there is at most \(d_\ell\|B'\|_{\rm F}^2/d_j\), by factoring at \((B'\otimes I)(I\otimes B')\) and taking Hilbert–Schmidt norms with the block projections on the outside. Their squares equal this same number by the scalar partial traces of the block projection. Summing proves (126).

### 28.2 A correlation estimate without subtracting two estimated means

**PROVED.** In (123) let \(q_{nr}\) bound absolute correlation of an arbitrary one-side reading with an arbitrary joint reading on \(r\) other free sides, \(1\le r<n\le4\). We will only need \(r=1,n-1,n-2\) with \(r>0\). The one intervening case \((n,r)=(4,2)\) can have the two observed sides separated by the unobserved one. In that case the norm calculation below uses a matrix contraction with a fixed inserted **mean** matrix. Define
\[
 b_s=\min(5/4,5m_2^s),\qquad
 \ell_{nr}=\exp[-t(b_{n-1}+b_{n-r})/2].
\]
For all these cases one may take
\[
 q_{nr}={1\over\ell_{nr}}
   \sum_{j\ge1} C_j(t)m_j^{\,n-1-r}\sqrt{V_{j1}V_{jr}}.          \tag{127}
\]
The proof for \(r=2,n=4\) requires keeping the order of the sides.

To prove it, use the two product spaces of the distinguished side and the \(r\) observed sides, with their \(\nu_i\) measures. Integrate away any unobserved sides and call the resulting positive kernel \(K\). Its left and right marginal densities \(k_1,k_2\) before normalization are at least \(\exp(-t b_{n-1}),\exp(-t b_{n-r})\) respectively. This follows from Jensen and the lower character bound, since the integrated character is a trace of a product having a factor of norm at most \(m_2\) per integrated side. The conditional expectation operator between the actual marginals, in the product reference spaces, has kernel \(K/\sqrt{k_1 k_2}\), by the square-root change of density. Its first singular value is one on the constants in the original spaces. Its norm off constants is bounded by the error in operator norm after subtracting **any** rank-one kernel. Indeed in the span of the constant and any centered unit test one can choose a unit vector annihilated by the rank-one map. The images of the constant and the centered test under conditional expectation are orthogonal. This proves the assertion even without a spectral expansion.

Subtract \(C_0(t_p)/\sqrt{k_1 k_2}\). The outside multipliers together cost at most \(\ell_{nr}^{-1}\). In each remaining character, two unit \(L^2\) tests in the reference measures give two marked matrices of Frobenius norms at most \(\sqrt{V_{j1}},\sqrt{V_{jr}}\) by (126) and duality, when no mean rotation separates observed factors. The other matrices cost \(m_j\) each, so the trace bound gives (127). For the separated case factor the mean matrix as \(m_j D\) with \(\|D\|_{\rm op}\le1\), with a zero term if \(m_j=0\). For an arbitrary test matrix \(B'\) put \(B''=(B')^{\mathsf T}\). With fixed rotations absorbed at the ends, the second moment needed in (126) is
\[
  \operatorname{Tr}\left[(B''\otimes I)\,M\,(D\otimes D)\,
                         N\,(I\otimes B'')\right],
\]
where \(M,N\) are the expectations of the tensor squares on the two observed sides. The Hilbert–Schmidt norm squared of \((B''\otimes I)M\) is at most \(V_{j2}\|B'\|_{\rm F}^2\), since \(MM^*\le\sum_\ell m_\ell^2 P_\ell\) for the block projections above. The other end has the same bound using \(N^*N\). Cauchy–Schwarz with the middle contraction proves (127) also in this order.


### 28.3 How the square uses joint readings

**PROVED.** Below \(P_i\) integrates out side \(i\) given the rest in the **actual** conditional square law. Write \(Q_i=I-P_i\) and \(L^{(n)}=\sum_i Q_i\). We need a lower bound \(d^{(n)}\) for this sum on the orthogonal complement of constants, valid for every choice of fixed sides and exterior. For two sides use \(d^{(2)}=1-q_{21}\). Indeed the sum map of two centered one-side spaces has squared norm at most \(1+q_{21}\) by expanding its norm. Its adjoint gives the projections, so \(\sum_i\|P_i h\|^2\le(1+q_{21})\|h\|^2\) for centered \(h\).

For \(n=3,4\), put \(k=n-1,\ a=q_{21},\ b=q_{n1},\ z=q_{nk},\ e=q_{n,n-2}\). Suppose \(kb<1\). Set
\[
 U_n={1-z^2\over 1+kb},\qquad
 H_3=2d^{(2)},\quad H_4=\tfrac43 d^{(3)},\qquad
 X_n={(1+ka)z^2+k e^2\over1-kb}.
\]
Then one can use any \(d=d^{(n)}\) satisfying
\[
       U_n>d,\qquad H_n>d,\qquad (U_n-d)(H_n-d)\ge X_n .        \tag{128}
\]
The distinction between \(z\) and \(a\) is important. The former concerns one side versus the other sides together, with no values specified on them. In the latter a potentially adverse setting of every other side has already been made.

Here is the proof. Split a centered function orthogonally as \(g+h\), where \(g=\sum_i g_i(X_i)\) is a sum of centered readings and \(h\) is perpendicular to each one-side space. The sum space is closed, since
\[
 (1-kb)\sum_i\|g_i\|^2\le\|g\|^2\le(1+kb)\sum_i\|g_i\|^2.
\]
The form on \(g\) is \(\sum_i(\|g_i\|^2-\|P_i g_i\|^2)\), at least \(U_n\|g\|^2\) by the conditional expectation interpretation of \(z\).

For three sides the vectors \(P_i h,P_j h\) have zero mean conditional on the remaining side, by the tower property. Given that side, each is a reading of the opposite variable of a two-side problem. Thus
\(\|\sum_i P_i h\|^2\le(1+2a)\sum_i\|P_i h\|^2\).
Pair the sum with \(h\) to get \(\sum_i\|P_i h\|^2\le(1+2a)\|h\|^2\), including the case of a zero sum. This gives \(H_3\). For four sides condition on each one in turn. The conditional mean of \(h\) vanishes. Applying the three-side form inequality and summing counts each \(Q_i\) three times and gives \(H_4\).

Finally \(L^{(n)}g=g-\sum_i P_i g_i\). For \(i\ne j\), given the other \(n-2\) sides, the conditional covariance of \(P_i g_i,P_j g_j\) costs at most \(a\) times their conditional standard deviations. Their conditional means are the predictions of \(g_i,g_j\) from those \(n-2\) sides, of norms at most \(e\|g_i\|,e\|g_j\|\). Integrating and applying Cauchy–Schwarz gives
\[
 |\langle P_i g_i,P_j g_j\rangle|
             \le(a z^2+e^2)\|g_i\|\|g_j\|,\qquad
 \left\|\sum_i P_i g_i\right\|^2\le X_n\|g\|^2 .
\]
Thus the cross term between \(g,h\) in the form costs at most \(2\sqrt{X_n}\|g\|\|h\|\). Completing the square proves (128). This argument charges the larger conditional correlation \(a\) in a sector that already pays for changing more than one variable.

### 28.4 Constants and finite calculation

**PROVED on paper.** The following are rational bounds including endpoints. In each row the \(q\) columns are **upper** bounds in units \(10^{-5}\), the last columns are lower bounds in units \(10^{-3}\).
 
| \(t\) | \(q_{21}\) | \(q_{31}\) | \(q_{32}\) | \(q_{41}\) | \(q_{42}\) | \(q_{43}\) | \(d^{(3)}\) | \(d^{(4)}\) | \(\delta=6d^{(4)}-5\) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \(1/10\) |6495|840|4293|122|570|4031|979|988|928|
| \(3/20\) |23812|5798|13607|1593|3441|10848|824|844|64|

For reproduction, group the spins as \(1,2,3,4,\ge5\). Upper bounds in units \(1/P,\ P=100000\), on \(C_j(t), C_j(5t)\) (sums for the last group) and \(m_j\) (uniform for the last group) are
\[
\begin{array}{c|r|rrrrr}
 t&&1&2&3&4&5+\\ \hline
1/10&C&556&10591&575&557&60\\
 &Y&23591&79567&27989&25209&16847\\
 &m&7291&15025&3845&2725&1509\\ \hline
3/20&C&1323&16445&1391&1330&220\\
 &Y&81496&183273&105219&94202&104797\\
 &m&21363&30131&13068&9476&8699
\end{array}
\]
In (124) stop at \(N=8\) for \(x=t\), \(N=18\) for \(x=5t\). Add
\[
 { (5x)^{N+1}\over (2j+1)(N+1)!\,(1-5x/(N+2))}
\]
for the omitted terms, using \(j=5\) for the last sum. This follows by the dimension identity and the geometric series. Apply (125) with \(Y_j/(2j+1)\) in real units for \(y_j\), again taking \(j=5\) on the last group. In (126) for \(j\ge3\) replace the part of the **numerator** above spin four by \(Y_{5+}m_{5+}^{s-1}\) in real units, by \(d_\ell m_\ell\le C_\ell(5t)\). Use \(d_j\ge11\) in the last group. Round each resulting \(V\) up to units \(1/P\), then each square root in (127) up to those units. For \(\ell_{nr}\) use \(1-u+u^2/2-u^3/6\) rounded down to those units with \(u=t(b_{n-1}+b_{n-r})/2\) computed from the upper bounds. The polynomial is a lower bound by the sign of the fourth Taylor remainder. Substitution in (127) and then (128) gives the table. All intermediate bounds are in the [exact output](work/face_certificate.log), using [the rational calculation](work/face_certificate.py) and [the recurrence](work/spin_bounds.py). There is also a [calculation by rotation weights](work/weight_check.py) with [exact output](work/weight_check.log). If \(w_{nj}\) is the coefficient of \(z^j\) in \((z^{-2}+z^{-1}+1+z+z^2)^n\), then \(T_{nj}=w_{nj}-w_{n,j+1}\) for \(j\ge0\) by the string weights, and the whole last group has coefficient \(w_{n5}\). The weight calculation starts from this Laurent polynomial and uses the recorded rounded bounds as inequalities to check. It also gives an [unrun Lean arithmetic file](work/SpinWindow.lean). The search for the parameters was exploratory. No floating point inequality is needed.

### 28.5 From a local loss to exponential decay in physical distance

**PROVED.** In either row of §28.4, for all \(0\le t_p\le t\) and any two centered readings \(F,G\) of the spatial links of two time slices at periodic distance \(s\),
\[
 |\langle F,G\rangle_\nu|\le 60 R^{-2s}\|F\|_\nu\|G\|_\nu,
 \qquad R=\begin{cases}14/5&t=1/10,\\51/50&t=3/20.\end{cases}   \tag{129}
\]
No gauge invariance restriction is needed in this finite-period assertion. All norms below use the actual torus probability.

Let \(P_e\) integrate link \(e\) given every other link, \(Q_e=I-P_e\), \(L_I=\sum_{e\in I}Q_e\), \(L=L_{\rm all}\). For a face \(p\), write \(I\cap p\) for its selected sides and \(n_p\) for their number. Then, with \(d^{(0)}=d^{(1)}=1\),
\[
 L_I^2\ \ge\ \delta L_I+
      \sum_p(d^{(n_p)}-d^{(4)})L_{I\cap p}.                      \tag{130}
\]
Expand the square. Two different links in no common face have commuting projections by conditional independence, so their product \(Q_e Q_f\) is positive. All remaining pairs occur once in \(L_{I\cap p}^2-L_{I\cap p}\). Given the exterior of those sides, §28.3 gives \(L_{I\cap p}^2\ge d^{(n_p)}L_{I\cap p}\) by the spectral theorem. Each link is in six plaquettes. In particular \(L^2\ge\delta L\). Its kernel consists of constants by equivalence at fixed volume to product Haar and successive coordinate averaging. Thus \(u=L^{-1}F\) exists on the centered space. Write \(v_e=Q_e u\).

We also need the inequality for neighbors in one plaquette
\[
                 \operatorname{Re}\langle v_e,v_f\rangle
                        \ge -a\|v_e\|\|v_f\|,\qquad a=q_{21}.     \tag{131}
\]
To see it, condition on all other links and subtract the conditional mean from \(u\). The centered one-variable spaces for \(e,f\) have sum closed by \(a<1\). On their common orthogonal complement both \(Q\)'s are the identity. Write the component in the sum as \(u_e+u_f\). If \(T\) maps an \(f\)-reading to its prediction from \(e\), the two residuals there are \(u_e-T^*u_e,\ u_f-Tu_f\). Their cross pairing is
\(-\langle u_e,(I-TT^*)T u_f\rangle\) for real functions. It is bounded in modulus by \(a\) times the product of their norms, moving a square root of \(I-TT^*\) through \(T\) by polynomial approximation. Add the nonnegative common contribution and integrate by Cauchy–Schwarz. The same calculation with real parts applies to complex readings.

Give spatial links at time \(i\) weight \(w_i=R^{2d(i,0)}\), with slice zero supporting \(F\). Give temporal links from \(i\) to \(i+1\) weight \((w_i w_{i+1})^{1/2}\). Denote all these weights by \(w_e\) and put \(y_e=w_e\|v_e\|\). Since \(Q_e F=0\) off slice zero,
\[
 \begin{split}
 \|F\|^2
 &=\operatorname{Re}\left\langle\sum_e w_e^2 v_e,Lu\right\rangle\\
 &=\int_0^\infty \|L_{I_z}u\|^2\,dz+
     \sum_{\{e,f\}}|w_e^2-w_f^2|\operatorname{Re}\langle v_e,v_f\rangle ,
 \qquad I_z=\{e:w_e^2>z\}.                                      \tag{132}
 \end{split}
\]
Indeed the integral supplies the smaller squared weight on both ordered pairs. In (130) the nontrivial cuts occur only on temporal plaquettes. If neighboring spatial weights coincide there is no cut. Otherwise the descending order is one spatial link, two temporal links tied, one spatial link. A one-link piece costs nothing extra. The three-link piece has coefficient \(-D\), \(D=d^{(4)}-d^{(3)}\). Its interval of \(z\) has length at most \((1-R^{-2})w_e^2\) for every included link. Consequently the integral is at least
\[
              [\delta-6D(1-R^{-2})]\sum_e y_e^2 .
\]
Using the four-side bound unchanged on the cut would be incorrect.

In the last sum of (132) nonneighbors cause no loss. Put \(x^2=\sum_{\rm spatial}y_e^2,\ y^2=\sum_{\rm temporal}y_e^2\). A spatial link has two spatial neighbors in adjacent slices, of weight ratio at most \(R^2\) in either direction. There are at most four temporal neighbors per spatial link and twelve spatial neighbors per temporal link, with ratio at most \(R\). Adjacent temporal links have equal weights. By (131) and Cauchy–Schwarz the possible loss is at most
\[
   a(R^2-R^{-2})x^2+\sqrt{48}\,a(R-R^{-1})xy .
\]
For both rows put \(p_0=\delta-6D(1-R^{-2})-1/100\) and \(p_1=p_0-a(R^2-R^{-2})\). Direct rational substitution gives \(p_1>0,\ p_0p_1>12a^2(R-R^{-1})^2\). Thus
\[
                  \sum_e y_e^2\le100\|F\|^2 .                  \tag{133}
\]

Finally take \(I\) to be exactly the spatial links in the slice of \(G\), with \(s\ge1\). Then \(\langle G,F\rangle=\langle G,L_Iu\rangle\) and \(\langle L_Iu,F\rangle=0\). Hence
\[
 \|L_Iu\|^2=-\operatorname{Re}\langle L_Iu,L_{I^c}u\rangle
 \le a\sum_{\substack{e\in I,\ f\notin I\\e,f\ {\rm neighbors}}}
                  \|v_e\|\|v_f\|
 \le 9a R^{-4(s-1)}\sum_e y_e^2 .
\]
Each endpoint has weight at least \(R^{2(s-1)}\) and degree at most 18. This second use of the cut avoids any factor for the area or the roughness of \(G\). Use (133) and \(900 a R^4<60^2\) to obtain (129), trivial at \(s=0\). The inverse used here is only a calculation in the Gibbs probability. The separation \(s\) is measured in the fourth lattice coordinate.

### 28.6 Every state, including arbitrarily late preparations

**PROVED.** Use a common \(0<t_p=t'\le t\), the same on all faces. At each finite spatial volume let \(\mathbb T\) be the physical transfer operator normalized by its top eigenvalue. Let \(\Omega\) be the unit vacuum. Then
\[
 \boxed{\quad
       0\le\mathbb T\big|_{\Omega^\perp}\le R^{-2}I,\qquad
       C_F(s+n)\le R^{-2n} C_F(s)\quad(s,n=0,1,\ldots).
       \quad}                                                    \tag{134}
\]
Here \(C_F(s)=\langle F\Omega,\mathbb T^s F\Omega\rangle\) for any gauge-invariant reading with zero vacuum mean and finite vacuum variance. In particular at \(g=1\) the one-step factor is at most \(25/196\), and throughout \(g^2\ge2/3\) it is at most \(2500/2601\). The lattice mass in inverse lattice spacings is at least \(2\log R\). The range includes arbitrarily strong coupling but has a fixed finite endpoint in inverse coupling.

For details multiply on both sides of the product of one-link convolutions by
\[
    D_s=\exp[(t'/2)\sum_{\text{spatial }p}\chi_2(U_p)] .
\]
The convolution kernel per link is \(e^{t'\chi_2(XY^{-1})}\). Integrating the temporal links at one step averages one spatial configuration over its site gauge group, since the two temporal factors in a plaquette transform the link at the next slice at its two ends. The convolution product commutes with simultaneous gauge transformation of both configurations by centrality, and the spatial factors are invariant. Thus the averaging is the orthogonal projection onto invariants commuting with the whole sandwiched operator. On that space the sandwich itself gives the physical transfer \(T\). Its periodic trace gives the torus integral and insertion of invariant slice multipliers gives the same identity for correlations, by successive integration.

The one-link multipliers are \(C_j(t')/d_j>0\), by orthogonality and (124) (spin two squared contains spin one, and further tensor products reach all spins). The transfer is positive self-adjoint and compact, with continuous strictly positive integral kernel after averaging. The top eigenvalue \(\rho\) is simple with strictly positive continuous eigenfunction \(\Omega\). Indeed absolute values improve the top Rayleigh quotient strictly for a real sign-changing vector and the integral equation gives strict positivity. In particular \(\Omega\) has strictly positive minimum on each fixed box. The kernel is Hilbert–Schmidt, so the normalized powers \((T/\rho)^m\) tend to the vacuum projection in trace norm by summability of the squared eigenvalues and simplicity. For fixed separation send the time period to infinity in (129). With bounded invariant readings, the trace formula gives the vacuum correlation with \(\mathbb T=T/\rho\), and the centering and norms converge too.

For any nonvacuum eigenvector \(\psi\) with eigenvalue \(\lambda>0\) of \(\mathbb T\), the reading \(\psi/\Omega\) is continuous and bounded at that volume. Taking the same reading at both ends gives \(\lambda^s\le60R^{-2s}\) when normalized. Taking \(s\)-th roots and then the limit proves the operator inequality by compactness. Expanding an arbitrary vacuum-orthogonal state proves the ratio assertion at all ages. This time the lost fraction acts on the unmodified surviving correlation. In particular multiplying the theory by an independent neutral slow system and allowing every physical state would defeat (134).

**PROVED, free failure.** Use the isotropic linearized lattice law with three colors, on spatial cubes of side \(N\) and infinite time. Take the centered global color singlet \(\sum_{a=1}^3(q_a^2-\mathbb E q_a^2)\) of a real transverse wave in direction 2 varying at \(2\pi/N\) in direction 1. Remove harmonic and gauge directions. In each color the covariance of this nonzero coordinate in time is proportional to the inverse of \(D_t+4\sin^2(\pi/N)\), by the transverse calculation of §24.2. On the infinite line the ratio to its diagonal at time \(s\) is \(e^{-\omega |s|}\), where \(\cosh\omega=1+2\sin^2(\pi/N)\), by the second-order recurrence and decay of the bounded inverse kernel (also from its geometric series). Independence and the Gaussian fourth moment give exactly \(C_F(s+1)/C_F(s)=e^{-2\omega}\to1\). This violates both rows of (134) for large enough \(N\), at **every** age. It also rules out (129) for these free laws uniformly in the period by first taking the time-period limit at fixed \(s,N\), then increasing \(s\). The free singlet need not be the expansion of a particular interacting loop. The estimate being tested quantifies over the entire neutral Hilbert space. An overall fixed rescaling of the Gaussian precision cancels out of the ratio.

## 29. A lower bound on transmission, uniform in the footprint

**PROVED.** In (134) there really are finite-energy signals, even at zero momentum on arbitrarily large boxes. In fact the next result works for the whole polynomial space of each degree. It also applies to the **ordinary fundamental \(SU(2)\) Wilson law, including \(\beta=4\)**, at every strictly positive fixed coupling, without any upper estimate on transmission. It uses a nonzero lower bound for every required temporal character coefficient. A law with missing plaquettes need not have this property.

For (122) label each spin by \(j=0,1,\ldots\) and put \(s_*=2\). For the ordinary \(SU(2)\) action \(t\chi_{1/2}\), \(t=\beta/2\), label spin \(j/2\) by the integer \(j\) and put \(s_*=1\). Thus elementary matrix coefficients of the defining representation have label one in each case. Let \(\mathcal P_d\) be the span of products of matrix entries with **sum of labels** at most \(d\). This includes polynomials of total degree at most \(d\) in the defining entries and their conjugates. The space includes all sites, with no bound on separations or number of coefficients. Use invariant readings in this space, a common coefficient \(t>0\), and the vacuum of the corresponding physical transfer. There is \(K_t\ge1\) independent of \(d\) and all spatial periods such that
\[
 \boxed{\quad
   \langle f\Omega,\mathbb T^{-1} f\Omega\rangle_{\rm form}
      \le K_t^d\lfloor d/s_*\rfloor!\,\|f\Omega\|^2
                  \qquad(f\in\mathcal P_d).
   \quad}                                                        \tag{135}
\]
Consequently, for \(f\ne0\) with vacuum mean zero,
\[
  {C_f(u+n)\over C_f(u)}
       \ge\big[K_t^d\lfloor d/s_*\rfloor!\big]^{-n},
                     \qquad u,n=0,1,2,\ldots .                   \tag{136}
\]
On (122) throughout the range of (134), this and (134) sandwich the ratio from both sides at every age. For instance a zero momentum sum of the face character of (122) has \(d=8\), and is nonconstant by changing one link starting at identity. The bound still holds if the coefficients mix all pairs of such faces at arbitrary distances, now with \(d=16\). The constants need not be good. In contrast to the small-\(t\) part of §28, it is the factorial in the inverse transfer that is sharp here.

### 29.1 One link, then every subset at once

**PROVED.** Denote the one-link convolution by \(P\), its kernel by \(p\), its multipliers by \(r_j\) and the dimensions by \(d_j\). Do not normalize the convolution. In the \(SU(2)\) case the strings of §28.1 run by half-integers, with dimensions \(j+1\), using complex unitary matrices. The tensor rules follow by the same weight subtraction, and conjugation preserves the label. For constants depending only on \(t\) one has
\[
 {c_t^{j+1}\over\lfloor j/s_*\rfloor!}\le r_j
 \le {C_t^{j+1}\over\lfloor j/s_*\rfloor!}.                      \tag{137}
\]
For the upper bound in the exponential series only powers \(n\ge\lceil j/s_*\rceil\) can contribute, and each multiplicity is at most the dimension of the power. For the lower bound take the top string at the first possible order for \(SU(2)\) and even \(SO(3)\) labels. For \(SO(3)\) label \(2k+1\), \(k\ge1\), take the top spin \(2k\) at order \(k\) and then spin \(2k+1\) at the next multiplication by spin two. Label one occurs at order two. The dimension divisor, extra factorial factor and fixed powers of \(t\) are absorbed into the exponential constants.

For a function \(a\) in the single label \(i\) of one link, uniformly in the kernel endpoint \(Y\),
\[
 \big\|P^{-1/2}(a\,p(\cdot,Y))\big\|_2
    \le C_t^{i+1}\sqrt{\lfloor i/s_*\rfloor!}\,\|a\|_{2,\rm Haar}. \tag{138}
\]
Indeed \(\|a\|_\infty\le d_i\|a\|_2\) by the normalized coefficient basis and unitarity. The label \(j\) component of the kernel has norm \(d_j r_j\). After multiplication the output labels are at most \(i+j\). Use (137), sum in \(j\), and put \(k=\lfloor i/s_*\rfloor,\ l=\lfloor j/s_*\rfloor\). The inequality
\[
    \lfloor(i+j)/s_*\rfloor!\le(k+l+1)!\le
                      (k+l+1)2^{k+l} k!\,l!
\]
leaves a summable series of an exponential in \(j\) times \(1/\sqrt{l!}\), times at most an exponential in \(i\) and \(\sqrt{k!}\). This proves (138) with uniform convergence in the form norm, hence continuity of the resulting vector in \(Y\).

For one-link basis functions \(a,b\) define the remainder kernel by
\[
   P\bar a P^{-1} b P(X,Y)
           =p(X,Y)b(X)\overline{a(Y)}+E_{a,b}(X,Y).             \tag{139}
\]
The left denotes the inner product of the two vectors of (138), with endpoints \(X,Y\) respectively. If either function is constant the remainder is zero by cancellation of \(P^{-1}\). For normalized functions with labels \(i,j\ge1\),
\[
 {|E_{a,b}(X,Y)|\over p(X,Y)}
   \le C_t^{i+j+2}\sqrt{\lfloor i/s_*\rfloor!\lfloor j/s_*\rfloor!}
\]
by (138), the positive minimum of \(p\), and the evaluation bound. The two multipliers cross in the first term of (139). This is the cancellation used for disjoint squares in [row 2754, §16.1](drafts/push/2754-full.md#L938).

Use \(\mathbf P=\bigotimes_e P\) and let \(\mathbf p\) denote its kernel. As in §28.6, \(T=D_s\mathbf P D_s\) on invariants. Put \(R_0=D_s\Omega\), so \(\mathbf P R_0=\rho D_s^{-1}\Omega\). Then
\[
 \langle f\Omega,\mathbb T^{-1} f\Omega\rangle_{\rm form}
       =\rho^{-1}\langle R_0,\mathbf P\bar f\mathbf P^{-1}
                                          f\mathbf P R_0\rangle .\tag{140}
\]
Indeed the inverse form at \(v\) of a strictly positive injective operator \(T\) is the supremum of \(2\operatorname{Re}\langle v,h\rangle-\langle h,T h\rangle\) by spectral truncation. Change variable to \(D_s h\), use the equation for \(\Omega\) and the factor \(\rho\) in \(\mathbb T^{-1}\). Gauge averaging commutes with the convolution product and the spatial multiplier, so the supremum can be taken on the full space for invariant \(v\). Formula (138) on the finite product and linearity justify (140) as a form kernel integrated against \(R_0\) on both ends.

Expand (139) over all links. The term with no remainder gives \(\langle f\Omega,\mathbb T f\Omega\rangle\) (exchange \(X,Y\) by symmetry). For a nonempty set \(I\) of remainder links, expand \(f\) in the orthonormal Haar matrix basis on \(I\) only and define
\[
 B_I(f)(X_{I^c})^2=
    \int\left|\prod_{e\in I}(1-H_e) f(X)\right|^2\,dX_I ,
\]
where \(H_e\) means Haar averaging. This is the sum of squared moduli of coefficients nonconstant on **every** link in \(I\). Because the remainder kills constants, only those coefficients occur, at \(Y_{I^c}\) for the conjugate and \(X_{I^c}\) for the other function by (139). In particular \(|I|\le d\). The product of the individual factorials on either side is at most \(\lfloor d/s_*\rfloor!\) by the multinomial inequality. The number of indices per side is at most \(C^d\): the number of positive compositions with sum at most \(d\) for fixed \(|I|\) is at most \(2^d\), and \(\prod d_i^2\le9^d\) on each one. Cauchy–Schwarz in these indices now bounds the kernel of this term by
\[
  \mathbf p(X,Y) C_t^d\lfloor d/s_*\rfloor!\,
                   B_I(f)(X_{I^c}) B_I(f)(Y_{I^c}).
\]
The positive weight \(\rho^{-1}R_0(X)\mathbf p(X,Y) R_0(Y)\) has both marginals \(\Omega^2\) by the vacuum equation. Thus the integrated cost beyond the common factor is at most \(\mathbb E_{\Omega^2} B_I(f)^2\). We must sum this without paying for the number of choices of \(I\).

### 29.2 Summation using the actual conditional action

**PROVED.** In the full periodic law, with any subset of links held fixed, let \(f\) be a polynomial in the remaining links of total label at most \(d\). Then
\[
        \sum_{|I|=k}\mathbb E B_I(f)^2
                         \le C_t^k {d\choose k}\,\mathbb E|f|^2. \tag{141}
\]
Here \(I\) ranges over free links. Color links in at most 19 classes with no two links on the same plaquette in one class, by the degree bound 18. Conditional on the rest, links in one class are independent and each has density at least \(\epsilon_t>0\) relative to Haar by the oscillation of the six face terms. In the product of their actual conditional laws, decompose orthogonally by the set of centered variables, using the commuting one-variable averaging projections. Each basis term of \(f\) originally used at most \(d\) links. Thus pieces centered in more than \(d\) of them are zero. The sum of the one-coordinate conditional variances after integration over this class is at most \(d\) times the second moment. Each variance dominates the corresponding Haar variance times \(\epsilon_t\) by minimizing over a subtracted constant. Integrate the rest and sum the classes. This proves (141) for \(k=1\) with \(C_t=19/\epsilon_t\).

For the induction, mark one \(e\) and expand in nonconstant normalized Haar coefficients on that link. Each coefficient on the other variables has total label at most \(d-1\). With \(e\) fixed, apply the assertion for \(k-1\) to each coefficient, then average \(e\) back in the actual law. The sum of squared coefficients gives \(B_{\{e\}}(f)^2\), and on the left the additional Haar removals give exactly \(B_I(f)^2\) by Parseval. Sum over \(e\), apply the one-coordinate result, and divide by \(k\) for the multiplicity of each \(I\). This proves (141), including the automatic zero for \(k>d\).

Apply (141) to spatial slice polynomials and pass to infinite time at fixed spatial size as in §28.6. There are finitely many continuous functions at fixed volume. Sum the binomial bound and insert into (140), absorbing the exponential and the no-remainder term into \(K_t^d\) for \(d\ge1\). Constants give equality for \(d=0\). This proves (135). For (136) normalize the spectral measure by the contact norm. Its mean of \(\lambda^{-1}\) is at most the right side factor of (135), and tilting by \(\lambda^u\) can only decrease this mean by opposite monotonicity. Apply Jensen to \(x\mapsto x^{-n}\). This argument measures the original signal, with its full spatial dependence, at arbitrarily late ages.

**PROVED, sharp order on even a fixed lattice.** Along \(d=4j\), there is an invariant nonzero \(f\in\mathcal P_d\) on one fixed spatial box for which
\[
       C_f(1)/C_f(0)\le C_{t,\Lambda}^d/\lfloor d/s_*\rfloor! . \tag{142}
\]
Indeed \(\mathcal P_d\) on invariants strictly contains the preceding space by the single-square spin of label \(j\) (orthogonal in Haar to the preceding space by its four labels). Choose \(f\) orthogonal to the preceding invariant space for the positive density \(D_s\Omega\) relative to Haar. Then \(D_s f\Omega\) has only total labels at least \(d\), since Haar gauge projection preserves each label. For centering in the vacuum one can impose a further linear equation \(\langle\Omega,f\Omega\rangle=0\): the dimension gain is at least two by using two different squares, orthogonal by an unshared link. For a product of labels of sum \(l\), (137) bounds its multiplier above by \(C_{t,\Lambda}^{l+1}/\lfloor l/s_*\rfloor!\). Indeed at most the fixed number of links is lost in summing integer parts and the multinomial coefficient costs at most that number to the sum of the parts. Taking the supremum for \(l\ge d\) changes only the exponential constant by factorial growth. Apply this to the sandwich and use boundedness of \(D_s\) and fixed positive \(\rho\). This proves (142). The dependence on the fixed box here is allowed for sharpness of the factorial in a bound required on **all** boxes.

**Scope.** The upper bound (134) in the spin-two window excludes a slow mode no matter how complicated its reading. The lower bound (136) by itself permits such a mode, including at fundamental \(SU(2)\), where the upper bound is missing. It prohibits arbitrarily fast loss for a signal of bounded total label. This is different from the per-link restriction of (114).


## 30. Two obstructions on the actual homogeneous actions

**PROVED, what fails.** The constant \(5/6\) in the one-plaquette method of (130) is a real barrier for that method. On the ordinary fundamental \(SU(2)\) Wilson law at **every \(\beta\ge 11/10\)** there is a positive-probability set of exteriors on which the four-link heat-bath gap is strictly below \(5/6\). At \(\beta=4\) it can be below \(2/5\). On the homogeneous spin-two action (122) there are exteriors on which this local gap becomes exponentially small in \(t\) as \(t\to\infty\). These statements concern the conditioning used in (123). They do not give upper bounds on the physical masses.

**Realizing the settings.** For each of the four sides of a fixed plaquette there are five other plaquettes containing that side. Their staples can be prescribed independently. Indeed the edge opposite the marked side in each such other square is private among these twenty staples. For extensions in the same plane these are the four outward translates. In a perpendicular direction the opposite edges are the four sides of the original square translated by the corresponding signed unit vector. These sets are distinct, and the perpendicular edges going out to the translates are a different direction. The in-plane side edges of the extensions do not contain any of the four opposite edges. Periods at least four suffice. Set all other exterior links of the staples to identity and solve separately for each private edge, inverting as needed.

### 30.1 Fundamental traces, including an invariant witness

**PROVED.** Write \(W=\operatorname{Tr}/2\), \(m(b)=\mathbb E_b W\) in Haar tilted by \(e^{bW}\). Choose the five staples for each of sides 1 and 2 to sum to zero as unit quaternions, including one identity. For example use the fifth roots in a circle subgroup. This makes their whole external weight constant, by linearity of \(W(XA)\) in \(A\). For sides 3 and 4 take all five staples to be identity. Write \(m=m(\beta),\ n=m(5\beta)\). The four-side density is now proportional to
\[
       \exp\{\beta W(X_1 X_2 X_3 X_4)+5\beta W(X_3)+5\beta W(X_4)\}.
\]
Use \(f=W(X_1)+W(X_2)\). More intrinsically, complete each of the two marked sides by its specified identity staple, so these are two actual traced squares and give a gauge-invariant test on changing exterior data.

On integrating side 1, side 2 is Haar independently of the last two which are independent with mean matrices \(nI\). The same holds exchanging the first two sides. Conditional on the other three, the mean matrix of side 1 is \(m(X_2 X_3 X_4)^{-1}\), by the central tilt and Haar invariance. Consequently each reading has mean zero and variance \(1/4\), their covariance is \(mn^2/4\), and the squared norm of the prediction of each from the other three is \(m^2/4\). The latter follows because the product of the remaining three is marginally Haar. Thus
\[
          {\sum_i\|Q_i f\|^2\over\operatorname{Var}f}
                   ={1-m^2\over1+mn^2}.                         \tag{143}
\]

For \(b>0\), \(m(b)\) is increasing by the variance identity. In the Haar variable \(x=1-W\) its tilted density is proportional to \(x^{1/2} e^{-bx}(2-x)_+^{1/2}\). The last factor is decreasing, so \(\mathbb E_b x\le3/(2b)\) by opposite monotonicity and one integration by parts. Also \(m(b)\ge b/(2+\sqrt{4+b^2})\). Indeed integrating powers of the first coordinate of the unit three-sphere gives
\(Z(b)=\sum_{k\ge0}(b/2)^{2k}/(k!(k+1)!)\):
the odd moments vanish and the even ones are \((2k)!/(4^k k!(k+1)!)\) by the beta integral. On the probability proportional to these summands \(\mathbb E k=bm/2\). Shifting the differentiated series by one index gives \(m=(b/2)\mathbb E[1/(k+2)]\). Jensen gives the stated lower root. At \(11/10\) this gives \(m>1/4\), and \(n\ge8/11\) by the bound on \(x\). Hence (143) is at most \(1815/2192<5/6\). At \(\beta=4\) use \(m\ge5/8,\ n\ge37/40\), giving strictly less than \(2/5\).

### 30.2 The spin-two square at weak bare coupling

**PROVED.** For sides 1 and 2 take staples \(A_b\) to be the five rotations about axis 3 by \(2\pi b/5\), \(0\le b<5\), and for sides 3 and 4 again take identities. The average of \(D_2(A_b)\) projects onto the weight-zero line, generated by the traceless part of \(e_3e_3^{\mathsf T}\). Its normalized matrix coefficient at \(X\) is \(P_2(X_{33})=(3X_{33}^2-1)/2\) by taking the trace inner product of the traceless matrices. Thus relative to its maximum the exponent in the conditional density is \(-t J\), where with \(D(X)=5-\chi_2(X)\)
\[
 J=D(X_1 X_2 X_3 X_4)+5D(X_3)+5D(X_4)
                       +\tfrac{15}{2}\sum_{i=1}^2(1-X_{i,33}^2).
\]
Set \(\sigma_i=\operatorname{sign}(X_{i,33})\). The zero event is null. Right multiply \(X_1\) by a half turn reversing axis 3 and left multiply \(X_2\) by its inverse. The law is unchanged but both signs reverse, so their means vanish.

On a mismatch of signs, \(J\ge12/5\). In fact the angles \(\alpha_i=\arccos|X_{i,33}|\) for \(i=1,2\) and the three rotation angles \(\phi_3,\phi_4,\phi_p\) of the last two sides and the product must sum to at least \(\pi\). Apply the product to \(e_3\) from right to left, tracking its distance from the signed axis by the triangle inequality. A mismatch gives the target \(-e_3\), while the actual rotation moves \(e_3\) by at most \(\phi_p\). Use \(\sin\alpha_i\ge 2\alpha_i/\pi\) and \(D(X)=2(1-\cos\phi)(3+2\cos\phi)\ge4\phi^2/\pi^2\). Weighted Cauchy–Schwarz gives the reciprocal of \(2/30+2/20+1/4\), namely \(12/5\).

The normalizer of \(e^{-tJ}\) is at least \(c(1+t)^{-6}\), by restricting all four rotations to angles at most \((1+t)^{-1/2}\) about the identity. The volume bound follows from the three-dimensional exponential chart and the exponent there is bounded below by a constant by the quadratic upper bounds and triangle inequality. Thus the probability \(p\) of mismatch is at most \(C(1+t)^6 e^{-12t/5}\). For the test \(\sigma_1+\sigma_2\) the variance is \(4(1-p)\). When updating one of the two links, use the sign of the other as a predictor, giving form cost at most \(4p\) per link. The gap is at most \(2p/(1-p)\) and thus exponentially small at large \(t\).

**PROVED, positive probability.** For every fixed coupling the conditional Rayleigh quotients above are continuous at the specified exterior settings. For the sign test this follows by bounded convergence in the four link integrals, including the one-site conditional means, which have strictly positive normalizers. Consequently the strict inequalities hold on open neighborhoods, allowing e.g. twice the exponentially small upper bound in the second example at sufficiently large \(t\). The neighborhoods have positive Haar measure and probability at least \(p_*>0\) uniformly in the periods at that coupling. Indeed only a fixed number of exterior links is prescribed, and each one's conditional density relative to Haar is uniformly bounded below. On \(k\) disjoint such neighborhoods of links the probability that none of the bad settings occurs is at most \((1-p_*)^k\), by conditioning successively. The examples cannot be dismissed as choices of measure-zero boundary values.

**FAILED, scope of the obstruction.** These tests preclude obtaining a positive global constant from the worst four-side gap through \(6d^{(4)}-5\) on those laws. They do not show that the same slow local motion can persist across neighboring plaquettes with their common links. In particular the activation penalty just computed refers to a conditional auxiliary update, not the physical propagation of an eigenstate.


## 31. Remove the spatial box, with no phase selection

**PROVED.** For (122) in either window of §28.4 the infinite lattice Gibbs state is unique. In the homogeneous case \(t'>0\) its physical time translation on the reflection Hilbert space is injective, has just one vacuum, and all other energies are at least \(2\log R\) in lattice units. There are nonvacuum vectors of finite mean energy. This is an infinite-volume **lattice** result.

### 31.1 The geometry that permits arbitrary boundary links

Let \(B_0\) be a rectangular product of integer intervals in four dimensions. Keep free exactly the links with **both** endpoints in \(B_0\), with arbitrary fixed exterior links. A face having a free link has either four free links or one. In its two-dimensional plane the inside vertices form a Cartesian product of two subsets of two adjacent coordinates. Thus the dangerous cases of two or three free sides cannot occur at this exterior boundary. Statement (130) still holds with all subsets of the free links, now counting also the touching exterior faces. The one-side factors at a fully free face still have form (123). The global gap for the free links in \(B_0\) is at least \(\delta\), uniformly in the exterior. This argument also permits arbitrary couplings in \([0,t]\).

For clarity a slower spatial estimate suffices here. Use distance \(d\) in the graph on free links with an edge for sharing a square. For supports \(S_1,S_2\) and centered bounded readings of these links, respectively, one has
\[
              |\langle F,G\rangle|\le C e^{-\alpha d(S_1,S_2)}
                                                \|F\|\|G\|       \tag{144}
\]
with no dependence on boundary or volume. Disconnected components are independent, so one can work componentwise, or cap distance at a large finite number and let the cap increase. In (132) take \(w_e=e^{\alpha d(e,S_1)}\), capped if needed. Neighbors have weight ratio at most \(e^\alpha\). On a face originally fully free, any negative adjustment in (130) involves an interval of thresholds of length at most \((1-e^{-2\alpha})w_e^2\) for each included link, since every two sides are neighbors. Bound the absolute size of a negative coefficient by one. A face originally having one free link contributes no loss. The possible cross loss in (132) is at most \(9(e^\alpha-e^{-\alpha})\sum y_e^2\) by degree 18 and ordinary Cauchy–Schwarz. Take \(\alpha>0\) so \(6(1-e^{-2\alpha})+9(e^\alpha-e^{-\alpha})\le\delta/2\), possible since \(\delta>0\). Then \(\sum y_e^2\le2\|F\|^2/\delta\). Take \(I=S_2\) in the last cut of §28.5, using the trivial pair constant one. This proves (144) for positive distance, and distance zero uses Cauchy–Schwarz.

Change the exterior from one setting to any other along shortest group arcs on the finitely many relevant links. Their speeds are bounded by the diameter of the fixed group. The derivative of an interior expectation is a sum of covariances with the differentiated touching face terms, by differentiating the normalized finite integral. Each term is uniformly bounded and supported on one interior boundary link, apart from constants. For a fixed local reading inside a cube of radius \(n\) about its support, the resulting difference in means is at most \(C\|F\|_\infty (n+1)^3 e^{-c n}\), since link adjacency changes coordinates by bounded distances. All constants are uniform in the exterior, and we have integrated over a parameter interval of length one.

Existence follows by compactness of the countable product of compact groups, taking limits on growing boxes. The defining conditional integration identities pass to the limit against continuous cylinder tests by locality, continuity of finite conditional integration and positive denominators, then to bounded measurable tests by measure determination. For any two such Gibbs measures condition on the complement of the free cube. Their means on each fixed continuous local reading agree in the limit by the preceding bound, proving uniqueness. In particular homogeneous periodic limits, including first taking infinite time on a periodic spatial box and then growing all spatial periods, agree. For the iterated limit, on a fixed spatial box the time limit for finite strips follows from the trace calculation of §28.6 with a bounded strip inserted. Indeed its integral kernel in the two end slices is bounded in modulus by the supremum of the reading times the appropriate power of the positive transfer kernel. The same locality argument passes the Gibbs identities on these cylinders. No assumed uniqueness of a continuum phase enters.

### 31.2 Time translation on the whole physical space

**PROVED.** Use gauge-invariant continuous cylinder readings of the half lattice \(i\ge0\), all endpoints in the half lattice. Write \(\vartheta\) for time reflection about slice zero, reversing any reversed link, and \(\tau\) for translating a reading one step into the future. On an infinite-time cylinder of finite spatial size the vectors associated with such readings are
\[
      v_F(X)=\Omega(X)\,\mathbb E[F\mid X_0=X] .
\]
For \(k\ge0\),
\[
       \mathbb E[\overline{\vartheta F}\,\tau^k G]
                          =\langle v_F,\mathbb T^k v_G\rangle . \tag{145}
\]
In fact in the vacuum limit a strip from 0 to \(l\) has the product of its transfer kernels, including integration of temporal links, times \(\Omega(X_0)\Omega(X_l)/\rho^l\). This follows by closing the complementary arc as in §28.6. The two halves are conditionally independent at the shared slice and have reflected laws there. On separated strips integrate each end up to the intervening \(k\) steps. This gives (145), also at \(k=0\).

In the unique limit of §31.1 use (145) at zero to define the nonnegative inner product, quotient by null vectors and complete. The mean is the pairing with the vector \(1\) of norm one. The shift is symmetric because translation of the reflected reading moves it in the opposite direction. Its quadratic form is between zero and the squared norm, by (145) at one and (134) before passing to the limit. It therefore descends to a positive self-adjoint contraction \(\mathbb T_\infty\): a null vector pairs to zero after shifting by Cauchy–Schwarz for the one-step form, including against its own shift. The same argument and (134) give
\[
           0\le\mathbb T_\infty|_{1^\perp}\le R^{-2}I.           \tag{146}
\]
It remains to rule out a kernel if this operator is to be written as an exponential. Density of time-zero polynomials alone in the half-space quotient should not be assumed.

For any fixed gauge-invariant polynomial \(F\) in a finite strip, the following estimate is uniform in the spatial volume large enough to contain it:
\[
             \langle v_F,\mathbb T^{-1}v_F\rangle_{\rm form}
                                                       \le C(F,t'). \tag{147}
\]
To see it, fix temporal gauge on this strip only, by successively transforming spatial configurations so that temporal links are identity, starting with the gauge transformation equal to identity at time zero. Conditional on the temporal links this is a Haar-preserving change of spatial variables, the terminal vacuum factor is invariant and so is \(F\). Thus in computing \(v_F\) the transitions can use the unaveraged sandwich \(D_s\mathbf P D_s\). The positive ground vector obeys the same eigen-equation before projection. Its unaveraged Markov transition density is \(D_s(X)\mathbf p(X,Y)R_0(Y)/(\rho\Omega(X))\). Allow a strip of length at least one by adding an unused step if needed.

After this change, expand the fixed polynomial as a finite sum of products \(a_i(X_0)F_i(X_1,\ldots,X_l)\), with the first factors localized polynomials and the other factors uniformly bounded. Integrating the future beyond \(X_1=Y\) in the preceding Markov law gives functions \(b_i(Y)\) bounded by \(\|F_i\|_\infty\). Thus
\[
        D_s^{-1}v_F=\rho^{-1}\sum_i a_i\,\mathbf P(b_i R_0).
\]
Apply the inverse form formula of (140) to this vector. Each resulting kernel \(\mathbf P\bar a_i\mathbf P^{-1} a_j\mathbf P\) is bounded in modulus by \(C(F,t')\,\mathbf p\) using (138)–(139) on the fixed union of supports, with unchanged kernels elsewhere. The exterior factors \(b_i,b_j\) are bounded, and \(\rho^{-1}\langle R_0,\mathbf P R_0\rangle=1\). This proves (147) even though the individual terms of the expansion need not be invariant.

By Cauchy–Schwarz before taking the limit,
\[
 |\langle [G],[F]\rangle|^2
      \le C(F,t')\langle [G],\mathbb T_\infty [G]\rangle
\]
for each such \(F\) and every cylinder \(G\), hence by completion for every vector in place of \([G]\). These \([F]\) are dense. Indeed finite products of defining entries are uniformly dense on each finite set of links and gauge averaging preserves their polynomial character. Uniform error bounds the error in the reflection norm. Any kernel vector is therefore zero. Functional calculus now gives a densely defined nonnegative Hamiltonian \(-\log\mathbb T_\infty\), with unique vacuum and claimed gap by (146).

Finally one spatial \(\chi_2\) has variance bounded below by a positive constant. Condition on all but one side and use the lower bound on its density from §29.2, since the Haar variance of a translated character is one. Its centered vector remains nonzero. The inequality following (147) bounds its inverse transfer form in the limit by the supremum characterization in §29.1. In particular its mean energy is finite, since \(-\log x\le x^{-1}\) on \((0,1]\). This excludes a limit in which only the vacuum remains. The argument involves no shrinking of the lattice spacing.

## 32. Even a typical square fails at weak coupling

**PROVED.** The problem of §30 is more serious than rare exterior data. Fix a plaquette of either homogeneous law, (122) or fundamental \(SU(2)\). Denote by \(d_p\) the best conditional four-link heat-bath gap with **all** other links fixed, using the sum of the four projections \(Q_i\) in §28.3. Set \(u=1/g^2=10t\) for (122) and \(u=\beta/4\) for fundamental \(SU(2)\). There are absolute constants \(c,C>0\) such that for all sufficiently large \(u\), uniformly over **all** four periods at least four,
\[
  \Pr\left\{d_p\le {5\over6}-{c\over \sqrt u\log u}\right\}
                                      \ge 1-{C\over\log u}.       \tag{148}
\]
In fact the loss is at least \(c_\eta/\sqrt u\) with probability at least \(1-\eta\) for every fixed \(\eta>0\) and all sufficiently large \(u\) depending on \(\eta\). On all **even** periods one has also
\[
                        \mathbb E d_p\le {5\over6}-{c\over\sqrt u}. \tag{149}
\]
For the unconstrained linear Maxwell conditional square with the same quadratic part the answer is exactly \(5/6\) for every exterior. Here the conditional gap measures an auxiliary update. Its decrease does **not** assert a decrease of physical mass. It means even replacing the worst local constant by its ordinary mean cannot supply the strict surplus in (130). In a true global test one must account for which simultaneous motions are possible.

### 32.1 An exterior measurement and its size

Write a face factor, up to a constant, as \(e^{-u h(U)}\), with \(h=(5-\chi_2)/10\) or \(h=4(1-W)\). In the rotation Lie algebra norm of (122) or §1, \(h(e^x)=|x|^2/2+O(|x|^4)\). The function is central, symmetric under inversion, smooth on the group, vanishes only at identity, and dominates a positive multiple of squared distance to identity by compactness. Write \(\epsilon=u^{-1/2},\ L=\log u\). Constants below are for these two choices of \(h\).

**PROVED.** With probability at least \(1-C/L\), all 21 face holonomies of the central square and its twenty other incident squares are within \(C\epsilon L\) of identity. To see this, on a torus with \(V\) sites take the normalized Haar partition function \(Z(u)\) with this nonnegative action. Restricting every link to a ball of radius \(\epsilon\) about identity gives \(Z(u)\ge (c u^{-6})^V\), since there are four links per site, each ball costs at worst \(c\epsilon^3\), and the restricted exponent costs at worst \(CV\). By convexity of \(\log Z\),
\[
  \mathbb E\sum_p h(U_p)\le-\log Z(u)/u .
\]
Translation invariance within each orientation and nonnegativity give \(\mathbb E h(U_p)\le C(1+\log u)/u\) individually, also on unequal periods. Markov's inequality and a union bound prove the assertion.

Use the notation \(X_i,A_{ib}\) of (123). Choose \(B_i=A_{i1}^{-1}\) and \(C_i=B_1\cdots B_{i-1}\), starting with identity. Define from the **exterior alone**
\[
 a_{ib}=\epsilon^{-1}\operatorname{Ad}(C_i)\log(B_i A_{ib}),\quad
 b_0=\epsilon^{-1}\log(B_1 B_2 B_3 B_4),\quad
 H={5b_0-\sum_{i,b}a_{ib}\over9}.                               \tag{150}
\]
Use the small exponential chart. Let \(\mathcal G\) mean that these logarithms exist in the chart with \(|a_{ib}|,|b_0|\le C_1 L\), with a sufficiently large fixed \(C_1\). The preceding 21-face event implies \(\mathcal G\), since \(X_i\) is then within \(C\epsilon L\) of \(B_i\), and all group products here are controlled by the bi-invariant triangle inequality. In particular \(a_{i1}=0\).

There is also a **lower** estimate, uniform in all periods:
\[
                   \Pr(\mathcal G,\ |H|<r)\le C r^3
                                      \qquad(0<r\le1).           \tag{151}
\]
Leave the private opposite link of staple \(A_{12}\) free as in §30. It occurs in just this one term of (150), and in none of the \(B_i\). Condition on every other link. Its density is at most \(C u^{3/2}\) relative to Haar. Indeed the log density is stationary at its maximum and has Hessian bounded in norm by \(Cu\) from the six terms. Integrating within distance \(\epsilon\) of a maximum gives this upper bound on the normalized density. The event in question confines \(\log(B_1 A_{12})\) to a Euclidean ball of radius \(9\epsilon r\) in the fixed chart. Its Haar measure is at most \(C\epsilon^3r^3\), since the one free link enters by fixed multiplications and possible inversion. This proves (151). In particular the residual \(H\) cannot be assumed zero even though the surrounding plaquettes are small.

### 32.2 The first noncommuting correction

**PROVED.** Work at any exterior in \(\mathcal G\). Use coordinates
\[
         X_i=\exp(\epsilon\,\operatorname{Ad}(C_i^{-1})x_i) B_i .
\]
Choose shortest logarithms measurably outside the chart, so \(|x_i|\le C/\epsilon\) globally. On a ball \(\max |x_i|\le A L\) with a large fixed \(A\), the central holonomy is exactly \(\prod_{i=1}^4 e^{\epsilon x_i} e^{\epsilon b_0}\), with the last factor occurring once after the product. The others are conjugate to \(e^{\epsilon x_i}e^{\epsilon a_{ib}}\). Writing \(S_x=\sum_i x_i\), the conditional negative logarithm of the unnormalized face factors in this ball is
\[
  Q(x)+\epsilon R(x)+O(\epsilon^2 L^4),\quad
  Q=\tfrac12|S_x+b_0|^2+\tfrac12\sum_{i,b}|x_i+a_{ib}|^2,\quad
  R=\tfrac12\left\langle S_x+b_0,\sum_{i<j}[x_i,x_j]\right\rangle . \tag{152}
\]
Indeed the quadratic term in the logarithm of a product of exponentials is half the sum of ordered pair brackets, by multiplying the series through second order and subtracting half the square of the linear coefficient. The third-order error in that logarithm is \(O(\epsilon^3 L^3)\) by analyticity in the fixed chart. In the central term \([S_x,b_0]\) is perpendicular to \(S_x+b_0\). Each two-factor staple loses its bracket for the same reason. The chart Haar Jacobians after the common scaling are \(1+O(\epsilon^2 L^2)\) up to a constant, by inversion symmetry.

The Gaussian with exponent \(Q\) has mean \(\mu\) satisfying
\(5\mu_i+\sum_b a_{ib}+S_\mu+b_0=0\). Thus \(S_\mu+b_0=H\).
Its precision and covariance in the side indices, each tensored with the three-color identity, are
\[
           B=5I+\mathbf1\mathbf1^{\mathsf T},\qquad
           C=B^{-1}=\tfrac15 I-\tfrac1{45}\mathbf1\mathbf1^{\mathsf T}.
\]
In these paragraphs \(B,C\) refer only to this finite calculation. Put \(M=\nabla^2 R(\mu)\). The **actual conditional covariance** satisfies uniformly on \(\mathcal G\)
\[
          \Sigma=C-\epsilon C M C+O(\epsilon^2 L^8).             \tag{153}
\]
Here are error details. The full unnormalized integral is at least \(c\epsilon^{12}e^{-C_2 L^2}\) by taking \(|x_i|\le1\). The four terms \(a_{i1}=0\) alone give the global lower bound \(c\sum |x_i|^2\) on the nonnegative exponent using shortest logarithms. Outside the indicated ball this makes the omitted normalized moments through order two smaller than any inverse power of \(u\) by increasing \(A\) once, even with \(\epsilon^{-12}\) and the chart diameter factors. The same estimate holds for omitted Gaussian polynomial moments since \(|\mu|\le C L\). Inside the ball the density factor relative to \(e^{-Q}\), apart from constants, is \(1-\epsilon R+O(\epsilon^2 L^6)\) uniformly. Divide by its Gaussian expectation and use moments of \(x-\mu\), whose Gaussian norms of any fixed order are bounded. The change in the centered covariance to first order is minus \(\epsilon\) times the Gaussian covariance of \((x-\mu)(x-\mu)^{\mathsf T}\) with \(R\). Two Gaussian integrations by parts give exactly \(C\,\mathbb E_G(\nabla^2 R)\,C=C M C\) since \(R\) has degree at most three. The squared mean shift is \(O(\epsilon^2 L^6)\). This proves (153) with room.

### 32.3 A motion around the four sides

**PROVED.** Each diagonal three-by-three block \(M_{ii}\) vanishes identically. In (152), terms containing the same side twice vanish by invariance of the inner product. For any four vectors \(v_i\) summing to zero one has
\[
        v^{\mathsf T} M v=\left\langle H,\sum_{i<j}[v_i,v_j]\right\rangle .
\]
Take orthonormal \(e_1,e_2\) with \([e_1,e_2]\) pointing opposite \(H\) when it is nonzero. Both Lie algebras in these metrics have brackets of length one on orthonormal pairs, by the rotation generators or the Pauli matrices. Use
\[
            v=(e_1,e_2,-e_1,-e_2)/2,\qquad f=\sum_i v_i\cdot x_i .
\]
The ordered bracket sum is \([e_1,e_2]/2\) and \(|v|=1\). Consequently
\[
      \operatorname{Var} f=\tfrac15+\epsilon |H|/50+O(\epsilon^2 L^8).
\]
To upper bound the form use **trial predictors**. For side \(i\) subtract from \(f\) the residual \(v_i\cdot(B(x-\mathbb E x))_i/6\). What remains is independent of \(x_i\) as a function, since \(B_{ii}=6\). The true prediction can only reduce its squared error. Thus
\[
     \sum_i\|Q_i f\|^2
       \le {1\over36}\sum_i v_i^{\mathsf T}(B\Sigma B)_{ii}v_i
       =\tfrac16+O(\epsilon^2 L^8),
\]
where the first correction disappears because \(M_{ii}=0\). Division, using \(|H|\le C L\), yields
\[
               d_p\le\tfrac56-\epsilon |H|/12+C\epsilon^2 L^8 . \tag{154}
\]
Taking \(r=1/L\) in (151) proves (148). Taking \(r\) small depending only on \(\eta\) proves the fixed-quantile assertion. The gap is measurable, for example by using the countable dense rational polynomial tests on this fixed compact product in the Rayleigh infimum for each exterior.

**PROVED, linear control.** For the noncompact Maxwell conditional law the four free edges have the Gaussian exponent \(Q\) after affine translation and rescaling, with exterior potentials fixed. No gauge orbit remains supported on just these four links. Conditional expectation on the other sides is orthogonal projection \(P_i^{(1)}\) on centered linear Gaussian variables. On that space the form is \(|v|^2/6\) against variance \(v^{\mathsf T}Cv\) by Gaussian conditioning, so its minimum quotient is \(5/6\). On homogeneous Hermite degree \(k\ge1\) conditional expectation acts as \((P_i^{(1)})^{\otimes k}\) restricted to symmetric tensors. Indeed projecting a linear Gaussian \(Z\) splits it into independent projected and residual parts. Condition \(e^{tZ-t^2\mathbb E Z^2/2}\) and compare coefficients, polarizing the resulting identities. The tensor inner products follow by taking the expectation of two such exponentials, and the polynomial degrees are complete by uniqueness of the Gaussian-weighted Fourier transform (or its entire Laplace transform). On the full tensor product \(I-P^{\otimes k}\ge (I-P)\otimes I^{\otimes(k-1)}\) for an orthogonal projection. Sum and restrict to symmetric tensors to get the same lower bound on every degree. This establishes the exact Gaussian threshold.

### 32.4 Averaging the deficit on even periods

**PROVED.** Here it is important to make the probability of \(\mathcal G^c\) smaller than \(\epsilon\). On an even torus we can improve the estimate for a single plaquette to
\[
                  \Pr(h(U_p)>s)\le C u^6 e^{-us/4}.              \tag{155}
\]
For details, index unit four-cubes by their lower corners. Mark one face of one such cube by the indicated indicator. Throughout the tiling use its reflected copy in each cube, reflecting across common facets. This is consistent by coordinate parity and even periods. Write \(M(I)\) for the expectation of the product over a subset of marked cubes and \(V\) for the number of cubes. For a bisection by any two opposite parallel **site** planes, reflect either half of the markings onto the other to obtain \(I_+,I_-\). Then
\[
                         M(I)^2\le M(I_+)M(I_-).
\]
Indeed conditioned on the links inside the two planes, the open halves of the field are independent with reflected laws. No plaquette connects their interiors. The hinge links are fixed by reflection and the face weights agree by homogeneity and inversion symmetry. Cauchy–Schwarz on the plane data gives the inequality, including marks using plane links.

For completeness put \(m=M({\rm all})^{1/V}\), using \(M({\rm all})+\delta\) inside the root and then decreasing \(\delta>0\) to zero if necessary. If the maximum of \(M(I)/m^{|I|}\) were greater than one, choose a maximizer with fewest adjacent unlike markings. It is nonconstant. Bisect through any unlike pair of adjacent cubes. Both duplicated patterns must still be maximizers by the inequality and \(|I_+|+|I_-|=2|I|\). The average number of disagreements in these two patterns is strictly smaller: the interiors are counted twice between the two patterns and all cut disagreements disappear. This contradicts minimality. In particular the single mark costs at most \(m\). In the fully marked tiling each plaquette is used at most four times since there are two transverse coordinates. The total nonnegative action on this event is at least \(Vs/4\) before multiplication by \(u\). Apply the partition lower bound from §32.1 to obtain (155).

It follows by the 21-face argument with \(s=c\epsilon^2 L^2\) that \(\Pr(\mathcal G^c)=o(\epsilon)\) uniformly on even periods. On the complement use \(d_p\le1\) by any nonconstant one-link test. In (154) the expectation of \(\mathbf1_{\mathcal G}|H|\) is bounded below by a positive constant by (151) with small fixed \(r\). This proves (149). The deterioration therefore occurs on ordinary, nearly flat data in addition to the exceptional exteriors of §30. The proof of (155) uses both translation and reflection of the actual homogeneous law. The reflection and duplication argument is the [chessboard estimate](https://arxiv.org/pdf/math-ph/0610025#page=44), proved here directly. No assumption about Wilson dominance over a different theory enters.

## 33. What happens if neighboring squares have to use the same velocity?

**PROVED.** The local choice in (154) can optimize the first correction separately for each face. That correction has a cancellation when tested by a single spatially smooth velocity on the links of the **actual** four-dimensional field. Smoothness here is covariant and includes all four directions. We give a deterministic bound and its consequence for the homogeneous law. No condition on the dependence of the velocity on the sample enters the deterministic estimate.

Use one orientation \(p=(x,i,j)\), \(i<j\), per face, with path \(+i,+j,-i,-j\) based at \(x\). Define \(h_p^{\rm ext}\) by the right hand side of (150) multiplied by \(\epsilon\), using the same fixed order of the five staples at each side. Set it to zero if one of its logarithms is outside a fixed small conjugation-invariant chart. On \(\mathcal G\) it is exactly \(\epsilon H\) for large \(u\). For an oriented edge \(e\) let \(v_e\) be a left velocity, with \(v_{\bar e}=-(\operatorname{Ad}U_e)^{-1}v_e\). For the four sides in order set \(z_{p,r}=\operatorname{Ad}(C_r)v_{e_r}\) using the exterior prefixes of §32, and \(w_{p,r}=z_{p,r}-\tfrac14\sum_s z_{p,s}\). Thus \(w\) is the zero-sum part of the proposed velocities in the reference frames of the local calculation. Define
\[
 \mathcal J_U(v)=\sum_p
  \left\langle h_p^{\rm ext},\sum_{r<s}[w_{p,r},w_{p,s}]\right\rangle .
\]
Write \(v_i(x)=v_{x,i}\), \(T_i f(x)=\operatorname{Ad}(U_{x,i}) f(x+\hat i)\), \(D_i=T_i-I\), and \(l_q=\operatorname{dist}(U_q,I)\). Use counting norms and put
\[
  \mathcal D(v)=\sum_{i,k}\|D_k v_i\|_2^2,\qquad
  \mathcal B(v)=\sum_q l_q^2\sum_{y:\,d(y,q)\le 6}\sum_i |v_i(y)|^2 ,
\]
where distance is to the nearest vertex of \(q\). Uniformly in the periods and field,
\[
        \boxed{\qquad |\mathcal J_U(v)|
                         \le C\big(\mathcal D(v)+\mathcal B(v)\big).\qquad} \tag{156}
\]
In particular suppose \(\sum |v_e|^2=1\) in each sample and \(\sup_e |v_e|^2\le K/V\), \(V\) the number of sites. Under the homogeneous laws of §32,
\[
    \mathbb E|\mathcal J_U(v)|\le C\mathbb E\mathcal D(v)
                                       +C K(1+\log u)/u .          \tag{157}
\]
A spread velocity exploiting a first-order term of expected size at least \(c_0/\sqrt u\) must pay \(\mathbb E\mathcal D(v)\ge c_1/\sqrt u\) for sufficiently large \(u\) at fixed \(K,c_0\). Choosing the most unfavorable direction on every square without paying for how it changes between squares loses this restriction.

**Proof.** Use as curvature vector \(F(U)\) the inverse under \(a\mapsto\operatorname{ad}a\) of the skew part of \(\operatorname{Ad}U\). This map from Lie vectors to skew matrices is an isomorphism in both groups. The vector changes sign on inversion and transforms by the adjoint on conjugation. It equals \(\log U+O(\operatorname{dist}(U,I)^2)\) near identity and is globally bounded by \(C\operatorname{dist}(U,I)\). Let \(F_p=F(U_p)\). For a directed link \(e\), let \(G_e\) be the sum of the six such vectors based at its tail, with each face traversed starting along \(e\). Then \(G_{\bar e}=-(\operatorname{Ad}U_e)^{-1}G_e\), by reversing the loops and changing base. Denote by \(P_r\) the **actual** product of links preceding \(e_r\) on \(p\). Let \(L_p\) be the sum of the 21 distances \(l_q\) of §32.1. One has
\[
 h_p^{\rm ext}= F_p-\tfrac19\sum_{r=1}^4
                \operatorname{Ad}(P_r)G_{e_r}+O(L_p^2).          \tag{158}
\]
Indeed when \(L_p\) is small the scaled coordinates of (152) satisfy \(\epsilon |x_i|,\epsilon |a_{ib}|,\epsilon |b_0|\le C L_p\) by the triangle inequality. The four central contributions in the transported \(G\)'s are exactly \(4F_p\). The other twenty sum to \(\epsilon(5S_x+\sum a_{ib})+O(L_p^2)\) by the linear term of the product logarithm, since replacing the reference prefixes by the actual ones changes the rotations by \(O(L_p)\). Also \(F_p=\epsilon(S_x+b_0)+O(L_p^2)\). Substitute to get (158). For \(L_p\) above a fixed positive threshold all terms are bounded, so the same error bound holds by increasing the constant. Likewise \(|h_p^{\rm ext}|\le C L_p\).

Here are details for the local replacements in summing (158). At \(p\) let \(M_p\) be the sum of the lengths of the four arrays \(v_k\) at its four vertices, and \(E_p\) the sum of \(|D_l v_k|\) for steps along its boundary (use the positive step for either orientation) and all \(k\). Transport along a boundary path back to \(x\) changes a vector from the value of the same array at \(x\) by at most \(E_p\), by telescoping orthogonal transports. A reversed link inserts a minus sign and uses the path including that reverse step. The four \(z\)'s therefore differ from \((v_i(x),v_j(x),-v_i(x),-v_j(x))\) by at most \(C(E_p+L_p M_p)\) each. Centering preserves that bound since the target sums to zero. The bracket sum of the target is \(2[v_i(x),v_j(x)]\). All vectors compared have length at most \(C M_p\). Thus the errors in replacing the bracket sum and using (158) cost at most
\[
         C\sum_p (L_p M_p E_p+L_p^2 M_p^2)
                           \le C(\mathcal D(v)+\mathcal B(v))
\]
by the two-factor square inequality, bounded incidence and the fixed radii in the definitions.

For the \(G\) term, fix \(i<j\) and collect the two appearances of each underlying link in this family of faces. They enter with opposite signs in the positive link frame by the reversal rule. Moving each test bracket back to that frame transports its two entries along the corresponding boundary path. In either occurrence it differs from the common \([v_i(y),v_j(y)]\) at the positive link base \(y\) by at most \(C M_p E_p\). Thus these common terms cancel. The residual costs the same error sum since \(|G_{e_r}|\le C L_p\).

Finally \(T_i T_j=(\operatorname{Ad}U_p)T_j T_i\) at \(x\). Expanding \(\operatorname{Ad}U_p-I=\operatorname{ad}(F_p)+O(l_p^2)\) with a globally bounded error coefficient, and replacing \(T_jT_i v_i\) at \(x\) by \(v_i(x)\) with error at most \(E_p\), gives
\[
 \sum_x\langle F_p,[v_i(x),v_j(x)]\rangle
       =\langle v_j,[D_i,D_j]v_i\rangle
                         +O(\mathcal D(v)+\mathcal B(v)).
\]
The commutator pairing is at most
\(\|D_i^*v_j\|\|D_jv_i\|+\|D_j^*v_j\|\|D_iv_i\|\) in absolute value. Each shift is unitary so \(\|D_k^*a\|=\|D_k a\|\). This proves (156). The one-face expectation from §32.1 and the spreading bound give (157).

**FAILED as an estimate for the global heat bath.** The optimizing four-side tests in §32 are directions in a calculation of conditional covariance. The four residual functions \(Q_e f\) of an unknown global scalar need not even be linear functions on a conditioned square. Equation (156) measures the signed leading tensor on a common velocity. It has no positive coercive surplus over \(\mathcal D\), and the spreading hypothesis in (157) has not been proved for slow modes. Treating the local minimum as a compatible global field, or identifying \(\mathcal D\) with the full heat-bath form, would miss these issues.

## 34. Test the quantifier over boxes

**ARGUED.** The target in (134) includes a short periodic spatial direction. The trace of the product all the way around that direction is a physical, gauge-invariant scalar. It is odd under a global center transformation. On a long cylinder, its transmission can invalidate a putative bound on the entire physical spectrum, without saying anything adverse about the vacuum representation on \(\mathbb R^4\). The relevant literature precedent is deconfinement at high temperature, with the short direction reinterpreted as Euclidean time. Here physical propagation will be in a **different**, unbounded direction. A thermodynamic order parameter by itself would leave an exchange of limits to justify. We want a bound in the actual finite-spatial-volume vacuum, taking infinite propagation time first.

## Checks and sources

**Status.** PROVED means a complete written argument by the author. Lean is unavailable. The files [LoopFrames.lean](work/LoopFrames.lean) for the matrix calculations in (38), [ResponseNormal.lean](work/ResponseNormal.lean) for (72) and the subtraction after (80), [SpinWindow.lean](work/SpinWindow.lean) for the arithmetic of §§28.4–28.5 and [FourSides.lean](work/FourSides.lean) for selected algebra in §§30, 32–33 are all unrun. None formalizes the analytic argument. The [coefficient computation](work/face_certificate.log) and the [rotation-weight computation](work/weight_check.log) use different ways of obtaining the character multiplicities. The latter checks the subsequent rounded inequalities with rational arithmetic using the first calculation's table. The auxiliary search logs [spin_scan](work/spin_scan.log), [spin_bounds](work/spin_bounds.log) and [hierarchy](work/hierarchy.log) play no role in the proof. The first exploratory hierarchy output used dictionary insertion order for a spin index. That indexing was corrected before selecting constants. The two exact calculations use explicit labels. No Monte Carlo was used. The check cited below concerns the earlier material only.

**CITED, outside source read directly, including in this continuation.** Arthur Jaffe and Edward Witten, [*Quantum Yang–Mills Theory*](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4, p. 6, paragraphs on short-distance behavior, the gap definition and the boxed problem statement, also the beginning of §5 on clustering. Used for the goal and its scope only. The opening prompt is an imagined formulation. The group identities, product differential identities and chessboard estimate used in the new argument are derived in the note. No outside publication is used as a proof premise for them. No quotation or attribution of a proof to Thomas Spencer is intended.

**CITED, outside reference for the method in §32.4.** Marek Biskup, [*Reflection Positivity and Phase Transitions in Lattice Spin Models*](https://arxiv.org/pdf/math-ph/0610025#page=44), §5.3, Definition 5.7, Theorem 5.8, especially (5.35), and the maximizing argument (5.44)–(5.46), pp. 44–46. Read the statement and the indicated proof passages directly when identifying the reference for the chessboard argument. Section 32.4 gives its own proof for the even rectangular tori of links.

**Local sources read at the indicated places.** The authors below are identified by the row attribution in the supplied index. No unchecked theorem from a row or release is a premise of the estimates. SHA-256 prefixes identify the copies used.

* The project lead, [*Found by the parallel sessions*](drafts/push/README.md#L193), items 86–110, especially 89–91, 98–101, 103, 107 and 109, and [the concurrent assignments](drafts/push/now-running.md). Used for selecting the question and the controls. Earlier index copy 26568e7afbaf74a2. The continuation also read [items 111–120](drafts/push/README.md#L218), especially 113, 117 and 120, in copy c858a458f83f7382.
* Row 2754, Astra, [*Slow neutral response in the Wilson measure*](drafts/push/2754-full.md#L32), §1 (1), §3 (5)–(7), [§20.1 (73)](drafts/push/2754-full.md#L1251), and [§23.1 (85)–(86)](drafts/push/2754-full.md#L1442). The ground-state conjugation, common action on a layer, and choosing an axis from the larger rotation are relevant ideas. That row's Hamiltonian example is SO(3). The present Hamiltonian, heat estimates and SU(2) normalization are specified here. Copy 7b15cf85a753327e. In §§28–29 I used in particular [§2, the invariant tensor calculation](drafts/push/2754-full.md#L45), [§12 (37)–(40)](drafts/push/2754-full.md#L628) on one-face localization and conditioning, [§§13–14 (43)–(50)](drafts/push/2754-full.md#L701) on the tilted defining rotation and partial traces, [§15 (51)–(54)](drafts/push/2754-full.md#L840) on converting spatially arbitrary estimates to a transfer bound and [§16 (55)–(56)](drafts/push/2754-full.md#L917) on the inverse kernel cancellation. Read these portions directly. The present proof gives the local estimates, the cut calculation and the inverse summation for the actions stated here.
* Row 2756, Astra, [*Chains of tools on the Wilson field*](drafts/push/2756.md#L29), passages in §§13.79–13.82 on pinning, inverse weights, and especially [the changed mobility and resolvent argument (263)–(264)](drafts/push/2756.md#L254). Used for the question in §§8–9. Its four-dimensional field diffusion differs from the physical ground state transform used there in this note. Copy f006da867b5bb0ab.
* Row 2757, Astra, [*Estimates of one day, joined on one signal*](drafts/push/2757.md#L334), §§77–82, especially the definition of the two magnetic lobes and [the free comparison and its interpretation](drafts/push/2757.md#L474). Used for the choice of three-color signal and the concern about normalization after delay. Copy 01df671948072c7e.
* Gemini 4 Carbon, [*Independent Check of INPUT.md (Order-One Wilson Cancellation Bounds)*](drafts/push/2762-check.md), 29 December 2026, especially “Stress-Tests Against Six Benchmark Theories”, “Circularity Check and Plain Assessment” and proposals 1–2 under “What We Would Do Next”. Read for the warning about the scope of the previous estimates and the suggested spin and time tests. Copy a22ca3a382f7343e. No example of a gapless model or assertion about a compact photon from that report is used as a theorem here.
* Owner, [job brief](BRIEF.txt), “What we want”, “The situation” and “Your part”, earlier copy de234dd03d6a4412. The current brief including “New since your last session” is c7027bad7eb766df. The claim that other continuum constructions are available and the reports of other rows are background known through the supplied record only. No theorem from those constructions, or outside paper known only through that record, was used in the proof.

