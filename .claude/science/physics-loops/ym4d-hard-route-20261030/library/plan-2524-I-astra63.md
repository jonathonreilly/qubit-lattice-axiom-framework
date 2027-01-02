**Expert prompt, imagined for David Brydges** (my wording and choice, not a quotation or endorsement)

> Start with a scale-local lower bound from the stress charge and try to saturate it with the smallest possible vacuum signal. A Wilson renormalization group proof wins if it controls that saturation uniformly through the continuum and infrared limits. A three-point upper bound risks assuming the suppression it needs to explain. A Ward identity alone fixes only one signed integral. Find the cheapest falsifier, prove exactly what the consumer needs, and isolate the first estimate that distinguishes the Wilson vacuum from radiation.

# 2526 · Two soft legs of the curl of momentum density

**ARGUED — question and first test.** Keep the Clay existence and gap target. A choice of global group, vacuum, normalization of time translations and content of the observable algebra matters. There is no reason from the wording alone to replace the target by a statement about one stress marginal. Ask first whether the proposed gain already encodes a spectral exclusion. If so, look for a less demanding observable with the same consumer. No purchase, account or upload is needed for the analysis.

**Falsifier declared before testing.** For fixed admissible witnesses with positive weight tending to zero in dimensionless units, a subsequence with one uniformly admissible imaginary test of size at least a fixed positive multiple of the squared signal (for each finite test order) defeats the proposed bound. A guide in which the ratio stays positive points *against* the gain only if the signal tends to zero. For an implication to a gap, also test zero signal with nonzero soft spectrum against full implementation. An example outside the specified law tests the inference only.

**Answer — OPEN on the Wilson witness.** PROVED in writing, pending check, are the bound (1) for the whole ordered distribution with three derivatives, the charge estimates (4) and (21)–(23), and the Wilson decomposition (12)–(15). The bound on the full imaginary part still loses energy powers. In the Wilson integral the third conditional mean gives a gain on a high-probability set. A two-copy covariance and the response on the remaining set are unpaid. For the gap goal my preferred question is whether the two products (25) satisfy §6, with a dip (7) on that same character. The sharper logarithmic cost is a change to what would suffice. It does not prove the needed dynamics.

**Work record.** Local staged snapshot identified in the brief as lane 5f602db41 and November release OpenAI-YM-20261104. Construction is conditional throughout. No base replay. The source binding, proof, limitations and checks follow.

## 1. Scope and controls

**CITED.** The [Jaffe–Witten statement, p. 6, §4 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) also asks for physical local fields and short-distance identification. I would specify the filtered gauge-invariant local field correspondence with renormalization mixing allowed, asymptotic freedom including the stress and operator products, and a unique invariant cyclic vacuum with \(0<\inf\operatorname{spec}(H|_{\Omega^\perp})<\infty\), for each compact simple group including the global form. This precision of the working question is ARGUED. There is no demonstrated defect in Clay. The proposed bound earns its place as a necessary test. Bounding the whole test ball, including at large signal, may be avoidable in its consumer.

**CITED binding.** Write N for _releases/OpenAI-YM-20261104/lean/YangMills, L for .claude/science/physics-loops/ym4d-hard-route-20261030, P and Ck for L's library/next-plan-2524-astra63.md and library/next-plan-2524-astra63-check.md. Statements here are for *each* fixed tuple of the following kind, allowing constants to depend on it. No claim of uniformity across tuples.

* Take any admitted \(g\), its given matrix realization, \(r:\mathrm{Wilson.Construction}\ g\), \(m:\mathrm{MatchedRun}\ r\), and any \(\pi:\mathbb N\to\mathbb N\) with proof \(h\) of strict increase. Set \(l=r.\mathrm{refine}\ \pi\ h,\ \mathcal T=l.\mathrm{hierarchy}\), using \((m.\mathrm{refinement}\ \pi\ h).\mathrm{continuum}\). The family, trajectory, kernels and token rules are those of this run. See N/PerturbativeMatching.lean:17–53, VolumeLimit.lean:9–16 and Existence.lean:18–37.
* Use normalized product Haar tilted by \(\exp[-\beta_{N,p}\sum_\square(1-\operatorname{Re}\operatorname{Tr}U_\square/\dim_{\rm matrix})]\), one oriented representative per site and pair. In defining SU(2) the divisor is two. Use the actual calendar, bare interval and \(\beta_{N,p}\) of \(m.\mathrm{trajectory}\). Take mesh to zero at fixed physical period first and periods to infinity in order \(\pi\circ l.\mathrm{indices}\) second. See N/WilsonLattice.lean:20–57,66–77, CutoffTrajectory.lean:15–39, FiniteVolume.lean:33–42. These limits give unselected readings. If using trains for phase moments, take their separation limit afterwards (N/Phases.lean:40–48).
* Take \(\mathcal T.\mathrm{selected}\) in the reconstruction given by this continuum witness, with its own Wightman theory and ordered boundary. Use \(T_{ab}=-\zeta_a\zeta_b\mathcal T.\mathrm{stress}_{ab}\) through the grade-four map, \(\zeta_0=-i,\ \zeta_i=1\) spatial, last axis called 0. No extra normalization or fit to the two-point function. See N/CorrelationHierarchy.lean:117–152,177–197, VacuumReconstruction.lean:35–149 and Wightman.lean:73–114,127–158,226–277. Compact implementation on *every* field and cyclicity matter in the final inference. Character continuity and full support do not identify the average with the selection.
* Only now fix a positive energy unit. Take the Wightman surfaces before the infrared tests. Put \(W_{ij}=\partial_iT_{0j}-\partial_jT_{0i}\). Use \(px=Et+\mathbf k\cdot\mathbf x\), waves \(e^{-ipx}\) and \(e^{-iqx+irz}\) with the middle letter at the difference origin, all Fourier constants absorbed into \(\nu,F\) as in the brief. Set \(w(b)=\sqrt{\nu(0<E\le b)},\ v(b)=b^{-5}w(b)\). Use precisely the question's \(B_M\), i.e. \(b^{-15}\) times the supremum of the absolute imaginary part for \(23,12,13\) on its real symmetric simultaneous-rotation-invariant tests, with time and spatial radii 1 and 2 on both arguments and Cartesian caps 1 through total order \(M\). Denote the corresponding complex all-component bound by \(A_M\) as in P:41–57. All further limits of cutoffs in the proofs are at fixed physical scale unless explicitly varied. No physical period, slab thickness or crossover coupling is set by the estimates.

**CHECKED inputs (Opus, row 2525).** I use the support and zero-weight observations P:234–244, Ck:84–110,314–320,343–350, the finite-word estimate P:266–318, Ck:361–380, the compact Ward formula and reduction P:320–338,517–536, Ck:112–145,227–250, and the implication from a literal hole \(w(a/2)=0\) to the full gap \(\ge a/16\), P:398–453, Ck:253–312. This last input first propagates an empty frequency strip for the commutator with arbitrary compact words, then uses implementation to kill the rotation action in the low band. Spatial translations there are trivial, incompatible with nonzero positive energy under small boosts. The selected centered trace test excludes a vacuum-only space. I also use the checked equivalence I plus D with the gap (Ck:314–320) for comparisons. All deductions below marked PROVED are written arguments subject to review, conditional on their named premises.

**PROVED controls.** A gap makes both \(w\) and every tested triple zero below it by the two exterior spectral supports. Zero weight at a given \(b\) suffices at that \(b\) by the same argument with smooth cutoffs flat at the faces (or P:297–312). In a massless Maxwell control, the field strength has dimension two from the differentiated massless two-point kernel, the Wick stress four and the curl five. Nonzero timelike shear follows from two counterpropagating waves of equal electric polarization with opposite magnetic polarizations (Ck:408–409). After boosting, a nonzero transverse momentum density gives a nonzero curl on an open patch. Thus \(v\) is a positive constant and the scaled triple is constant as a distribution, finite in a sufficiently high test order on the compact box. I passes, D fails. A scalar stress improvement adds just a spatial gradient to \(T_{0i}\). For a hidden translating factor, the visible charge commutes with every spectator word, whereas a spatial rotation moves some of those words on the vacuum by covariance, cyclicity and nontrivial spatial spectrum. Thus the charge premise fails. For a direct sum of distinct coexisting vacua with nonzero coefficients the translation-invariant subspace has dimension at least two. In particular a weighted average with Maxwell weight \(\epsilon\) and a massive other branch has \(v^2=\epsilon v_{\rm Max}^2,\ B_M=\epsilon B_{M,\rm Max}\) below the massive threshold. Varying \(\epsilon\) changes the witness. Even a very small *fixed* fraction cannot implement the declared falsifier by scaling \(b\).

**ARGUED controls.** Weak 4D U(1) with radiative scaling has the Maxwell obstruction to D, conditional on that infrared behavior. Weak 5D SU(2) is outside the dimension and source hypothesis, and a radiative five-dimensional stress would have dimension five and curl six. Inserting its powers into the four-dimensional normalization would create spurious smallness. A thin slab lacks full 4D boost and rotation symmetry and the assumed infinite-volume order. These are no phase-diagram assertions. No example here refutes I for Wilson.


## 2. A boosted bound for the actual ordered distribution

**PROVED.** For each fixed integer \(l\ge2\), \(\theta=2^{-l}\), the witness above satisfies
\[
 B_M(b)\le A_M(b)\le C_l\, b^{-2-6\theta}v(b)^{2-\theta}
       \qquad(0<b\le1,\ M\ge3).                                      \tag{1}
\]
Constants need not be uniform in word length. For \(M\ge5\) and the same \(\theta\), this gains \(b^{2-2\theta}\) over the checked P (5.3). There is no enlargement of the energy on the right. I give the proof for complex tests without the symmetry restrictions. The saving comes from boosting the *same* null component many times in the top moment while charging the growth of the outside tensor only once.

**Fixed frequency box.** Use a test's multiplier meaning its integral against the wave with the specified sign. Denote its inverse-transform \(L^1\) norm by \(\|\cdot\|_{\mathcal A}\). On multipliers in a fixed compact box the vacuum word of any fixed number of *stress* components is bounded by a constant times the product of these norms. In fact the unit imaginary gaps of N/VacuumReconstruction.lean:110–136 give a bounded word on all real translates. On the Fourier support multiply each inverse height shift by a fixed smooth plateau first. The inverse transforms of those factors have bounded \(L^1\) norm, so convolution proves the assertion exactly as in P:280–282,310 (Ck:364–369,376–378). The inverse shift is justified by the compact-frequency Cauchy–Riemann argument there. Taking adjoints or reversing wave signs preserves the norm. Composing the multiplier with any nonsingular real linear map also preserves it by substitution. No derivatives of a narrow transformed support are being charged.

**One middle component.** For separated exterior multipliers \(x(q/b),y(r/b)\) supported in the two time windows and a fixed spatial box, the matrix element is \(\langle X\Omega,BY\Omega\rangle\). Use the appropriate conjugation at the bra. Give the middle letter a fixed smooth real even multiplier in \((q-r)/b\) equal to one on a neighborhood of all differences, which is exact by translation covariance. Each term of its curl is a spatial derivative times \(T_{0i}\). Write
\[
             T_{0i}=\tfrac14[T(n_+,n_+)-T(n_-,n_-)],
           \qquad n_\pm=e_0\pm e_i .
\]
For now keep just one term, leaving out its numerical coefficient. Thus \(B\) is Hermitian on the common domain, a derivative of \(T(n,n)\) tested by the plateau. In multiplier form the derivative contributes a linear frequency, with the appropriate factor of \(i\), and \(\mathcal A\) norm of the resulting multiplier is \(O(b)\). The derivative can always be put on the test *before* changing frame.

Choose the boost \(\Lambda\) with \(\Lambda n=b n,\ \Lambda n_{\rm opposite}=b^{-1}n_{\rm opposite}\), fixing the transverse plane. The tensor law N/VacuumReconstruction.lean:56–59 then gives exactly \(b^2 T(n,n)\) for its label. In contrast a label of the exterior tensor costs at most \(C b^{-2}\) in this frame. By N/Wightman.lean:193–201,255–265 the tests have been pulled back and all their momentum supports still lie in a fixed box, since the starting radii are \(O(b)\) and both linear map norms are at most \(b^{-1}\). The change of frame has determinant one. The exterior curl derivative costs \(C b\|y\|_{\mathcal A}\) by multiplying by a linear coordinate times a plateau on the original box before the pullback. This avoids separately estimating boosted derivative components.

Put \(m_j(y)=\|B^jY\Omega\|\), \(N_l=2^l\). Expanding the squared norm in the boosted vacuum and using the fixed-box bound gives
\[
           m_{N_l}(y)\le C_l b^{3N_l-1}\|y\|_{\mathcal A}.          \tag{2}
\]
There are \(2N_l\) identical middle components and two end components in the square. No mixed null directions occur because the split was in the original **linear** functional. The bound at the other endpoint, in the original frame, is
\[
        m_0(y)^2\le \int |y(r/b)|^2\,d\nu(r),\qquad
        \|X\Omega\|\le w(b)\|x\|_\infty.
\]
By adjunction \(m_j^2\le m_0m_{2j}\), hence \(m_1\le m_0^{1-\theta}m_{N_l}^\theta\). This does not require a self-adjoint extension or a domain for sharp energy projections. In particular the separated-test cost, with both sup norms and \(\|y\|_{\mathcal A}\) bounded by one, is
\(C_l w(b)^{2-\theta} b^{3-\theta}\).

**Only three test derivatives.** Partition only the first time argument of a joint test \(\phi\) into an interior piece and dyadic collars \(j\ge1\) of thickness and boundary distance comparable to \(2^{-j}\). As in P:297–302 a bounded number per level suffices, and \(\phi_j\) has \(C^3\) norm \(O(1)\) by Taylor vanishing at that face, even after mixed differentiations. Its first-argument support has volume \(O(2^{-j})\). Include the interior as \(j=0\). Expand just the first four-vector on a fixed larger cube,
\[
                    \phi_j(u,z)=\sum_{n\in\mathbb Z^4}
                         e^{i c n\cdot u} y_n(z)
\]
with \(c\) fixed by the cube. Multiply the waves by an enlarged smooth first-argument collar and spatial cutoff, one on the support and of sup norm at most one, keeping first time strictly inside the box. This gives the \(x_n\). Every \(y_n\) is smooth, has the original support in the second argument and needs no collar there.

Let \(\langle n\rangle=(1+|n|^2)^{1/2}\). Plancherel first at each fixed \(z\), then in the joint integral, gives
\[
\begin{split}
  \sum_n\langle n\rangle^6 m_0(y_n)^2&\le C2^{-j} w(b)^2,\\
  \sum_n m_{N_l}(y_n)^2&\le C_l b^{6N_l-2}\sum_n\|y_n\|_{H^3(\mathbb R^4)}^2
                           \le C_l b^{6N_l-2}2^{-j}.
\end{split}                                                         \tag{3}
\]
The first uses the uniform bound in \(z\) on the first-variable squared \(H^3\) norm integrated over the collar, then positivity. The second uses (2) and \(\|y_n\|_{\mathcal A}\le C\|y_n\|_{H^3}\) by Cauchy–Schwarz since \((1+|x|^2)^{-3}\) is integrable in four dimensions. These use separate third derivatives, never six derivatives of the test. Hölder on the two sums after interpolation bounds
\[
 \left(\sum_n\langle n\rangle^{6(1-\theta)}m_1(y_n)^2\right)^{1/2}
      \le C_l 2^{-j/2} w(b)^{1-\theta} b^{3-\theta}.
\]
Since \(6(1-\theta)>4\), Cauchy–Schwarz pays the absolute sum over \(n\). Multiply by the bra bound \(w(b)\), sum \(j\) and restore all the finitely many middle terms. Fourier expansion at each fixed \(j\) converges in every smooth norm on compact support, and the collars sum in those norms by using one extra Taylor order at each desired order, as in P:312. This legitimizes both operations for distributions. Division by \(b^{15}\) proves (1).

**PROVED consequences and failure.** Even without the gain, (1) rules out some large-signal failures of I. On \(v(b)\ge b^{-\kappa}\), fixed \(\kappa>0\), one may take \(p\ge (2+6\theta)/\kappa\) there. For \(0<v(b)\le1\) it misses the proposed bound by the upper-estimate factor
\[
             b^{-2-6\theta} v(b)^{-\theta} L_*(v(b))^\lambda,
       \qquad L_*(s)=1+\max(0,\log(1/s)).
\]
Even formal omission of the losses proportional to \(\theta\) leaves \(b^{-2}\). The null boost supplies two tensor powers and the curl supplies one. A fourth and fifth power for the middle letter do not follow from the fixed-box \(L^1\) argument. Rescaling narrow Fourier support has invariant inverse-transform \(L^1\) cost. The bound also leaves large loss on moderate positive signals. This is a better upper estimate on the witness, with no inference of a divergent actual ratio.


## 3. Localizing the cost of the charge

**PROVED.** Fix \(0<\alpha<1\), integer \(M\ge0\), \(m=5+M\). For \(s\ge1,\ 0<b\le1\) set
\[
    u_n=b(1+(n+4)/s),\quad n=0,1,\ldots .
\]
For any fixed \(0<b_* \le 1\) there is a sufficiently high \(M'\ge M\), \(m'=5+M'\), such that
\[
 v(b)^2\ \le\
 C s^m\!\!\sum_{u_n\le b_*} e^{-c(n+1)^\alpha} B_M(u_n)
 + C s^{m'}\!\!\sum_{u_n>b_*} e^{-c(n+1)^\alpha} B_{M'}(u_n).
                                                                        \tag{4}
\]
The same inequality holds with specific subfamilies of tests below. The second sum with its prefactor is \(O(\exp[-c'(s b_*/b)^\alpha])\) when \(b\) is a sufficiently small fraction of \(b_*\). In this estimate \(s\) denotes a dimensionless localization radius, unrelated to squared mass.

The distinction from using the whole tail of P (5.7) at comparable or larger dyadic energies is the cost of the **excess above the bra**, in units \(b/s\). Use compact time support from the start. No joint spectral regularity or total variation enters.

**Proof.** In units \(b\), apply P (5.6) with its degree-two \(P_0(X)=-|X|^2/2\) in three spatial variables, and use the dimensionless normalization of P:353. Use a nonnegative real smooth compact bra multiplier \(\psi_s(q)\) equal to one on the forward cone through energy one, supported in \(|q_0|\le1+1/s,\ |\mathbf q|\le 1+1/s\). It may be chosen radial in space, with derivatives of order \(k\) bounded by \(C_k s^k\). For instance take smooth steps of \(s(|q_0|-1)\) and \(s(|\mathbf q|-1)\), constant through zero in the step argument. Sum over the three choices of bra component, so the two-point side dominates \(v(b)^2\).

Take a real even smooth probability \(g\) supported inside \((-1,1)\) with
\[
                   |\widehat g^{(k)}(h)|\le C_k e^{-c_k |h|^\alpha}.
\]
For completeness, convolve the uniform probabilities on centered intervals of half-width \(\varepsilon j^{-1/\alpha}\), \(j\ge1\), choosing the sum of the widths below one. The laws converge by absolute summability of the displacements. For complex arguments within one of a large real \(h\), the product of sinc functions gains a factor \(\le1/2\) over the bound by the exponential of the imaginary argument on each of at least \(c |h|^\alpha\) factors, since their real arguments have modulus at least two. The exponential costs have bounded product. Fourier inversion gives a smooth compact density, and Cauchy on the unit circle gives the derivative estimates. This is the construction in P:409 with the exponent free here.

Take \(s^{-1}g(T/s)\) for the charge time test. By exact causal support the spatial factor may be \(P_0(X)\chi(X/s)\) with real radial smooth \(\chi\) compact and one near the closed unit ball. Make this replacement on the commutator, then split. In the two orderings the transformed weights at \(\ell=q-r\) or \(\ell=r\), now with both variables dimensionless, are
\[
           K_s(\ell)=s^5\widehat g(s\ell_0)
                       \widehat{P_0\chi}(s\boldsymbol\ell).
\]
This uses the two spatial powers plus the three-volume. The time scaling costs no additional power. Only fixed-order derivative bounds of the spatial transform are needed.

Choose an even smooth nonincreasing-in-radius plateau \(\vartheta\) equal to one through 1 and zero from 2. Split in the single variable \(h=s\ell_0\) by \(\eta_0(h)=\vartheta(h)\) and
\(\eta_n(h)=\vartheta_n(h)-\vartheta_{n-1}(h)\), with \(\vartheta_n(h)=\vartheta(\max(0,|h|-n))\) for \(n\ge0\). Thus \(\eta_n\) for \(n\ge1\) has \(n\le |h|\le n+2\), and all fixed derivatives are bounded independently of \(n\). On either spectral support the resulting product requires \(0\le r_0\le1+(n+3)/s\) and \(|\mathbf r|\le r_0\). Insert a real compact cutoff \(\kappa_{n,s}(r)\) equal to one on an open neighborhood of this part of the cone and supported in \(|r_0|,|\mathbf r|<u_n/b\), of order-\(k\) derivative cost \(C_k s^k\). Such a cutoff is a product of steps with transitions in the spare \(1/s\), radial in space. This insertion is exact for distributions, including shell terms. Before insertion the series converges in Schwartz tests for fixed \(s\), by compactness in \(q\) and rapid decay in \(\ell\).

Here are the promised actual tests. Start with
\[
                \psi_s(q)\,\eta_n(s\ell_0)\,K_s(\ell)\,\kappa_{n,s}(r)
                 \quad (\ell=q-r,\ r\text{ respectively}).           \tag{5}
\]
Rescale both arguments from units \(b\) to \(u_n\) by precomposing with multiplication by \(t_n=u_n/b\). Symmetrize under exchange. They are real and simultaneously rotation invariant. By the signed-permutation and adjoint argument of P:526–534 (Ck:227–250) this preserves the required imaginary part up to the ordering sign. A derivative of total order \(k\le h_0\) of the rescaled product is bounded by
\[
          C_{h_0} t_n^{h_0} s^{5+h_0}\exp[-c_{h_0}(n+1)^\alpha] .
\]
Indeed all factors together receive just \(k\) derivatives, and the time factor keeps the exponential even after differentiation. Divide the symmetrized test by its maximum Cartesian norm through \(h_0\) (omit a zero test). Write \(J_{h_0}(u)\) for the same supremum as \(B_{h_0}(u)\) but only over these normalized shapes with \(u=u_n\), for all \(b,s,n\) as above and both choices of \(\ell\), for the fixed cutoff choices and \(\alpha\). Empty suprema here are zero. The factor \(t_n^{15+h_0}\) including normalization is absorbed by decreasing \(c_{h_0}\), since \(t_n\le n+5\). Taking \(h_0=M\) or \(M'\) proves (4), even with \(J_M,J_{M'}\). Temperedness gives \(B_{M'}(u)\le C_{b_*}(1+u)^k\) for \(u\ge b_*\) at a sufficiently high order. On this tail \(n+4>s(b_*/b-1)\). For small \(b/b_*\), spend half the exponential on summation of the polynomial and absorb \(s^{m'}\) into the other half with a smaller exponential rate. This proves the tail assertion.

**PROVED diagnostic.** In Maxwell the left side is a strictly positive constant, so (4) forces nonzero projected imaginary tests, since the rescaled distribution is independent of \(u\) and the high tail tends to zero at fixed \(s\). Thus even the restricted test family detects the radiative control. In particular the linearly weighted Maxwell contribution in the coexistence test is real evidence about the *size* of the imaginary functional. Averaging over characters cannot create a power gain uniformly in that fraction.


## 4. Lower logarithmic cost and a shorter infrared observation

**PROVED conditionally.** Let \(0<\beta<\alpha<1\). Use the subtests \(J_M\) at \(\alpha\) in (5), or use \(B_M\). Suppose for some \(M\ge0,\ p\ge0,\ C,b_*>0\)
\[
 J_M(u)\le C v(u)^2(1+v(u))^p L_*(v(u))^{-\lambda}
          \quad(0<u\le b_*),\qquad
                       \lambda>(5+M)/\alpha .                     \tag{6}
\]
Adopt zero at zero and shrink \(b_*\) to at most one. A sufficient dip is
\[
 \liminf_{a\downarrow0} \sup_{a\le u\le1}
                e^{-d (u/a)^\beta}v(u)=0\qquad(d>0\ \text{fixed}). \tag{7}
\]
In fact at a sufficiently low \(a\) it suffices that the supremum be bounded by one fixed finite constant \(K\) and \(v(a)\) be sufficiently small depending on it. The conclusion is \(w(a/2)=0\), hence the full gap \(\ge a/16\). In particular, using \(B_M\) one can take **any \(\lambda>5+M\)** by choosing \(\alpha\) sufficiently near 1. P uses \(\lambda>2(5+M)\). At the derivative order in (1), any exponent above eight now suffices.

**Proof.** Take \(a\) small with the indicated envelope, and \(v(a)>0\), since otherwise we are done. Write \(R_0=\log(1/(2^5 v(a)))\) and take it large. In \([a/2,a]\) monotonicity of \(w\) gives \(v\le e^{-R_0}\). For \(b\in[a/2,3a/4]\) with \(v(b)>0\), write
\[
 R=\log(1/v(b))\ge R_0,\qquad
                1/\alpha<\tau<\lambda/m,\quad s=R^\tau .
\]
We claim some \(u_n\) in (4) has
\[
 n+1\le D_0 R^{1/\alpha},\quad u_n\le a,\qquad
       \log(v(u_n)/v(b))>\delta(n+1)^\alpha                      \tag{8}
\]
for fixed \(D_0<\infty,\delta>0\), independent of \(a,b,R_0\).

Indeed the high part of (4) is \(o(e^{-2R})\) uniformly since \(\tau\alpha>1\). For \(u_n\le b_*\) we have \(J_M(u_n)\le C_K \exp(C_K(1+n)^\beta)\) by (6), the envelope above \(a\), and monotonicity below \(a\). Thus after absorption by \(\alpha>\beta\), the sum with \(n+1>D_0 R^{1/\alpha}\), including \(s^m\), is at most \(C_K R^{\tau m}\exp(-c_1 D_0^\alpha R)\). Choose \(D_0\) sufficiently large first. The remaining \(u_n\) are at most \(a\) because \((n+4)/s=O(R^{1/\alpha-\tau})\) uniformly. Choose \(\delta\) with \(\delta D_0^\alpha<1/2\) and \(2\delta<c\) of (4). If no jump (8) occurs then all remaining \(v(u_n)\le e^{-R/2}\), and these terms together are bounded by
\[
 C R^{\tau m-\lambda} e^{-2R}
      \sum_{n\ge0}\exp[-(c-2\delta)(n+1)^\alpha]=o(e^{-2R}).
\]
This contradicts (4). All little-oh bounds are uniform as the minimum \(R_0\) tends to infinity with \(K,d\) fixed.

Suppose \(v(a/2)>0\). Starting at \(b=a/2\), jump to \(b'=u_n\) from (8) while \(b\le3a/4\). Then \(R'=\log(1/v(b'))\ge R_0\), \(R-R'>\delta\). The distances satisfy, for \(\sigma=\tau-1/\alpha>0\),
\[
 \log(b'/b)
 \le (n+4)R^{-\tau}
 \le C(R-R')^{1/\alpha}R^{-\tau}
 \le C(R-R')R^{-1-\sigma}
 \le C\int_{R'}^R t^{-1-\sigma}\,dt .
\]
Here \(R-R'\le R\). Their sum up to and including the first crossing is at most \(C R_0^{-\sigma}/\sigma<\log(3/2)\) for large \(R_0\). Crossing is impossible, and infinitely many jumps are impossible because \(R\) starts finite and drops by at least \(\delta\). This proves the hole. It also explains why it is important to use the excess frequency of **each** term. An estimate charging the worst comparable-scale weight to the first discarded frequency cannot make (8) pay for its distance.

**PROVED comparisons on the same witnesses.** The question's I implies (6) for any compatible \(\alpha\) since \(J_M\le B_M\). Its D, \(\liminf_{a\downarrow0}\sup_{a\le u\le1}(a/u)^d v(u)=0\) for some \(d>0\), implies (7) for every choice of its parameters by boundedness of \(x^d e^{-d' x^\beta}\) for \(x\ge1\). Both pairs imply the gap, which implies both pairs including the large-signal clauses on a sufficiently small tail. Thus on witnesses satisfying D, (6) implies I as well. On witnesses satisfying I, (7) implies D as well. Without the partner I have no converse from (6) to I or (7) to D in this class. There is no strict Wilson separation claimed. For fixed \(d,\beta\), (7) can equivalently be taken with just a bounded envelope and \(v(a_j)\to0\) along the same sequence if one allows a change in the damping constant and radii. Indeed choose \(L_j\to\infty\) so slowly that \(L_j^5 v(a_j)\to0\) and set \(a'_j=a_j/L_j\). Between these radii use monotonicity, and above \(a_j\) use \(K\exp[-d(L_j^\beta-1)]\) for the new weighted bound. This even keeps \(d\) fixed.

**PROVED single-reading variant.** If \(B_M\) satisfies (6), one can dispense with control of neighbors for sufficiently deep dips. For any \(\gamma>m/\lambda\), it suffices that along \(a\downarrow0\),
\[
              0<v(a)\le \exp[-(\log(1/a))^\gamma].
\]
Choose \(\alpha,\tau\) with \(1/\alpha<\tau<\lambda/m,\ \gamma\tau\alpha>1\). Repeat the proof through (8). In the range \(u_n\le a\) nothing changes. For \(a<u_n\le b_*\), necessarily \(n+4>s/3\). On that fixed low interval (6) and \(v(u)\le w(1)u^{-5}\) cost at most \(C a^{-5(2+p)}\). The sum is negligible because \(R^{\tau\alpha}\) dominates both \(R\) and \(\log(1/a)\). This proves the same hole. For this particular single-reading test and \(B_M\), even the part of (6) at \(v>1\) can be dropped **if** \(M\ge3\), using (1) there in place of that polynomial. In fact one needs (6) only for \(v\le v_*\), any fixed \(v_*>0\), by the same argument and the \(v\le 2^5v(a)\) bound through \(a\). For smaller \(M\), estimate the terms above \(a\) separately at a sufficiently high tempered order as in (4), paying a fixed power of \(1/a\) and \(s\) there. A gap supplies zero readings instead. With that alternative included, a single-reading premise of this depth and (6) are again jointly equivalent to the gap. D supplies no such rate in this proof.

**PROVED thin-tail test.** For \(d\rho_2(s)=e^{-1/s}ds\) at small positive squared mass \(s\), P (5.1) gives \(0<v(a)^2\le C e^{-1/a^2}\) by integrating \(|k|^4/(2E)\) through energy \(a\) at cost \(C a^6\) and integrating \(s\) through \(a^2\). Thus if this were an implementing vacuum, even the small-signal-only version in the preceding paragraph would fail. No assertion of existence with such a spectrum is made. This test does not prove (6) or refute I on a matched witness.


## 5. Where the third overlap goes in the Wilson integral

**PROVED.** There is an actual three-overlap estimate for one part of the answer. Below is a construction with the Wilson law in which the remaining parts are an explicit conditional covariance and a contribution on an event of small *selected* probability. Only one reflected time cut and its periodic mate are used. There is no bound assumed for arbitrary functions on that cut. Keeping the rare contribution is essential. The construction also gives a positive test for what must go wrong on a deep dip if the theory is gapless.

### 5.1 Which multipliers to use

Start with the product tests from the two time collars and Fourier expansion P:297–312, Ck:373–378. Each exterior multiplier \(x(q/b),y(r/b)\) is a character times smooth cutoffs of sup norm at most one, with uniformly bounded \(\mathcal A\) norms by dilation and translation. The first and second have time distance at least \(c_0 2^{-j},c_0 2^{-k}\) from the faces in scaled units. Use components \(23,12,13\) in this order. Put \(v=v(b)>0\). For the middle insertion use a scaled real even multiplier \(z((q-r)/b)\) with a fixed bounded spatial plateau through all differences and time plateau through \(1-\epsilon\), supported in \([-1,1]\), where \(0<\epsilon=c_1 2^{-\max(j,k)}\) with \(c_1\) small. The spatial factor can be chosen in \([0,1]\) and radial. Both exterior energies are nonnegative. Therefore \(|q_0-r_0|/b\le 1-2\epsilon\) on the relevant support. This explains why the third *vacuum* overlap, when present, can be limited to precisely \(w(b)\). The multiplier is one on a neighborhood of the relevant differences. Its temporal factor can be taken as a convolution of the indicator of \([-1+\epsilon/2,1-\epsilon/2]\) with a smooth probability supported within \(\epsilon/4\). Its inverse transform is bounded by \(C\min(1,1/|t|)(1+\epsilon |t|)^{-2}\), so \(\|z\|_{\mathcal A}\le C(1+j+k)\).

Divide each curl insertion by \(b^5\) in the following experiment. In Wightman notation call the resulting smeared letters \(X,B,Y\), choosing the multiplier of \(X\) on the vacuum to be \(\bar x\), so the bra test is \(x\). The identity to realize is
\[
     b^{-15}\langle dF_{23,12,13},x(q/b)y(r/b)\rangle
              =\langle X\Omega,BY\Omega\rangle .                   \tag{9}
\]
Only \(B\) is required to be Hermitian. We have \(\|X\Omega\|,\|B\Omega\|,\|Y\Omega\|\le v\). With \(l\ge2,\ \theta=2^{-l}\), the argument for (2), interpolated on each null component before adding, gives
\[
         \|BY\Omega\|\le C_l(1+j+k)b^{-2-6\theta}v^{1-\theta}.       \tag{10}
\]
Indeed the top moment gains at most \((C(1+j+k))^{N_l}\) in its norm. The end \(y\) still costs bounded \(\mathcal A\) norm. After taking the \(1/N_l\) power and restoring both normalization factors one obtains (10). This is an estimate on the specified vectors.

### 5.2 Euclidean realization without an inverse on a sharp band

**PROVED.** The four vectors in (9)–(10) and the vacuum can be tested by finite linear combinations of *separated* positive Euclidean time words in the following precise sense. The limits used below give their Gram matrix. This is needed since pointwise convergence of Euclidean readings alone would not license a uniform inverse Laplace transform.

For a right word at \(0<t_1<\cdots<t_h\), the energy multipliers in its pairing with a reflected left word are exponentials of the successive positive gaps. This follows by continuing the Wightman boundary in the ordered imaginary heights, as in P:280 using compact frequency tests, then removing the frequency cutoffs on the cone. In difference momenta, an exponential in each adjacent nonnegative energy times smooth spatial smears can be extended to a Schwartz test by fixed smooth cutoffs equal to one on a neighborhood of the cone. For instance restrict each energy below by \(-1\) and use the rapid spatial decay. To identify point times, the spectrally damped Fourier integral is smooth there at strictly positive gaps, using also \(|\mathbf p|\le E\) on the support. The distributional equality with the continued wave thus gives equality at each time by continuity. Euclidean spatial derivatives can be taken on smooth spatial tests. Hermitian reflection on the other side agrees with the adjoint by N/LatticeFields.lean:74–83, VacuumReconstruction.lean:96–105,115–118 and the phase source. In particular the \(i\) in the time-space stress label is included before reflection. These statements need no convergence on a collision set.

Here are details of the approximation. Each of \(x,y,z\) separates into its energy and spatial factors. Use physical time intervals inside \((1/b,2/b)\) for \(B\) and \((3/b,4/b)\) for \(X,Y\). A right pair \(B(t)Y(u)\) has multiplier
\[
                      e^{-t(p_0-r_0)} e^{-u r_0}
\]
where \(p\) is the outgoing momentum of the pair and \(r\) the momentum of the inner state. For \(B\) alone the variable is \(p_0\). First approximate the energy factor of \(z\) on \([-2b,\infty)\) by finite sums of \(e^{-t h}\) in its variable \(h\) from the first time interval. Use convergence with all derivatives and polynomial weights on that half-line. For each fixed such sum approximate the energy factor of \(y\) on \([0,\infty)\) by finite sums of \(e^{-u r_0}\) from the second interval, with the additional weight \(e^{5r_0/(2b)}\). This last limit is taken first. Use the second interval also for \(X\), conjugating on the bra.

To see density, take the Schwartz restriction space on a closed half-line with its quotient topology. An annihilating continuous functional lifts to a tempered distribution supported on that half-line. Its Laplace transform is analytic for positive real part, using a smooth step to the left of the endpoint. Vanishing on the open interval implies vanishing throughout that half-plane. At fixed positive real part Fourier uniqueness gives the exponentially damped distribution zero and then the original distribution zero. Hahn–Banach gives density. For the exponential weight apply this to the weighted target with the shifted positive interval of exponents. Quotient convergence permits extensions converging in the needed Schwartz seminorms (choose successive approximants controlling the first finitely many seminorms). For the external energy edge at zero one can also use a half-line starting a short distance below zero to keep a neighborhood of the support.

In a norm square for the pair, the two transfer factors have arguments \(p_0-r_0,p_0-r'_0\) with the same nonnegative \(p_0\). For fixed transfer sums, the extra external weight pays for both growing exponentials separately and positive damping remains in \(p_0\). Once \(y\) is compactly supported, \(r_0,r'_0\le b\), so only the stated half-line of transfer convergence matters. The same reasoning applies to single words and (9), and products converge in Schwartz seminorms near the cone, since all linear changes are fixed and the adjacent spatial variables are controlled by the individual spatial multipliers or the cone. This proves convergence of all these pairings. At each finite sum approximate the spatial smears by compact smooth ones before taking the time approximation limits. Those inner approximations are valid in Schwartz norms. No bound on the coefficients of the exponential sums is presumed. Taking absolute values term by term in those sums would lose the estimate.

### 5.3 Wilson reflection and the phase selection

**PROVED.** At fixed smears and finite sums use tokens projecting to the indicated labels (N/CorrelationHierarchy.lean:122–123, N/LatticeFields.lean:74–83). Spatial integrals can first be approximated by finite quadratures on the separated configurations. Pass to the limit of those quadratures after the construction limits, by smoothness and compactness. For the phase selection, use a polynomial \(h\) in finitely many separated-word signatures and their conjugates, normalized by \(\int |h|^2d\mu=1\) where \(\mu=\mathcal T.\mathrm{phaseMeasure}\). Choose these polynomials to make \(|h|^2d\mu\) tend weakly to the selected point mass. Indeed the signatures are continuous and separate characters by N/Phases.lean:15–24,43–48 and N/CorrelationHierarchy.lean:124–134. The self-conjugate unital algebra is uniformly dense by Stone–Weierstrass. Approximate continuous bumps in shrinking metric neighborhoods, nonzero in \(L^2(\mu)\) by full support, with uniform error small compared with their \(L^2\) norms, and normalize. No atom is required.

Realize \(h\) by a right-hand train \(H_h\) at positive integral multiples of a large separation, using reflected clusters for conjugates and empty slots for padding. Use the **same** train on each right word, including the empty word. In a reflected product, train slots on the left give conjugate readings, and the two central words make one separated cluster at slot zero. Translate the finite list of slots to start at zero, using translation invariance of the unselected continuum readings (also immediate from common lattice translations and the point limits). N/Phases.lean:30–48 now gives the central reading integrated against \(|h|^2d\mu\). This uses linear combinations of train limits, not factorization at fixed separation. Take the volume limits first. At fixed central words the bump limit gives precisely the selected reading by character continuity.

Here is the use of the **actual Wilson dynamics**. At finite mesh and period put \(S\) equal to the spatial links on time planes zero and half the period. Conditional on \(S\), the open halves with their incident temporal links are independent and reflected copies. In fact every plaquette lies on the planes or uses off-plane links of only one half, the prior is product Haar and the density is the exponential of the sum of these three types of terms. Reflection reverses temporal links, preserving Haar, and preserves the real plaquette trace by reversal and cyclicity. The period is even by N/CutoffTrajectory.lean:35. At fixed times and train separation, take periods sufficiently large for both halves and meshes sufficiently fine for all stencils (N/CorrelationHierarchy.lean:12–22). The finite adjoint rule N/LatticeFields.lean:55–66 identifies the reflected word with the conjugate under this reflection on the fine tail. In particular one may choose reflected lattice nodes exactly. With \({\cal P}\) the finite probability and \(E_S\) this conditional expectation, write
\[
 D=E_S H_h,\quad f=E_S(H_h X),\quad g=E_S(H_h Y),\quad
 z_1=E_S(H_h B),\quad G=E_S(H_h BY).                                \tag{11}
\]
Here \(X,B,Y\) inside the averages denote the finite right Euclidean representatives just constructed. \(BY\) uses the ordered product of the two finite sums. For any two such random words \(A,C\) including their trains, the reflected integral is **exactly**
\(\int\overline{E_S A}\,E_S C\,d{\cal P}\)
by conditional independence. No transition density is inverted.

In order from inner to outer take mesh, refined periods, train separation, selection by \(h\), spatial quadratures and compact-smear approximation, then the external exponential approximations with the fixed transfer sum, and last the transfer approximation. All are at fixed \(b\) and fixed product test. Write \(\mathcal L\) for the resulting limit on inner products, and \(\mathcal L^+\) for successive upper limits of nonnegative costs in that order. The fixed-period and volume hypotheses are for each fixed finite word. None is used uniformly in degree, coefficients, supports, \(b\) or train separation. Equations (9)–(11) give
\[
 \mathcal L\|D\|_2^2=1,\quad
 \mathcal L\|f\|_2^2,\ \mathcal L\|g\|_2^2,\ \mathcal L\|z_1\|_2^2\le v^2,
 \quad\mathcal L\|G\|_2^2=\|BY\Omega\|^2,\quad
 \mathcal L\int\bar f G\,d{\cal P}=\langle X\Omega,BY\Omega\rangle.   \tag{12}
\]
The norms here are ordinary probability norms. The phase train need not be positive. In particular \(E_S(H_h\,\cdot)/D\) is in general a complex linear functional, even where \(D\ne0\).

### 5.4 A part with a genuine gain, and the cost of the rest

**PROVED.** Set \(\kappa=v^{1/2}\) and let
\[
 \mathcal E=\{D=0\}\cup\{|z_1|>\kappa |D|\}.
\]
Then
\[
 \mathcal L^+\int_{\mathcal E}|D|^2d{\cal P}\le v,\qquad
 \mathcal L^+\int_{\mathcal E^c}|f|\,|z_1 g/D|\,d{\cal P}\le v^{5/2}.   \tag{13}
\]
These follow from (12), Chebyshev and Cauchy–Schwarz. Thus the ordinary product of the conditional one-letter readings on the good set pays a power gain with **the same external radius**. The two remaining nonnegative costs are
\[
 \begin{split}
  U&=\mathcal L^+\int_{\mathcal E^c}|f|\,|G-z_1 g/D|\,d{\cal P},\\
  V&=\mathcal L^+\int_{\mathcal E}|f|\,|G|\,d{\cal P}.
 \end{split}                                                       \tag{14}
\]
On the good set \(D(G-z_1g/D)\) is the determinant of conditional moments for \(1,B\) against \(1,Y\). It also equals
\[
 \tfrac12 E_{S}^{\otimes2}
    [H_h^{(1)}H_h^{(2)}(B^{(1)}-B^{(2)})(Y^{(1)}-Y^{(2)})],
\]
with two independent right halves given the same links on the planes, by expansion. This specifies the conditional covariance, including its weight and the possible complex signs. On the bad set even a vanishing \(D\) does not justify cancelling the other conditional means. The actual product-test estimate is
\[
 |\langle X\Omega,BY\Omega\rangle|\le v^{5/2}+U+V,\qquad
 U+V\le v^{5/2}+2 C_l(1+j+k)b^{-2-6\theta} v^{2-\theta}.           \tag{15}
\]
The second bound follows by Cauchy–Schwarz and (10) separately for the two upper limits. Thus both costs are finite even if the Euclidean filter coefficients explode. The first inequality improves the part in (13) only. In particular summing the second bound cannot give I.


### 5.5 Paying the consumer and detecting a failure

**PROVED.** Here is one precise positive sufficient test. At every sufficiently small physical \(b\) with \(v(b)>0\), require, for the product tests above,
\[
       U+V\le C (1+j+k)^h v^2(1+v)^p L_*(v)^{-\lambda}             \tag{16}
\]
for some fixed finite \(h,p\ge0\). A common construction of the approximants as above suffices, and different approximants are allowed for different product tests. This is a specific two-copy calculation and a tail estimate on one reflected probability space. It is *unproved*. For \(\lambda>20\) it gives I at \(M=5\). For \(\lambda>10\) it gives the gap with (7), choosing \(\alpha\) as in §4. To verify this, absorb \(v^{5/2}\) by increasing \(p\) if necessary. For each collar pair the sum of absolute coefficients of a joint \(C^5\)-capped test is at most \(C2^{-(j+k)/2}\) by P:297–310, Ck:373–378, so every indicated polynomial is summable. Apply (15) first to each product and then take the imaginary part. The collar and Fourier convergences in smooth tests are those of P:312. If \(v=0\), the original triple vanishes and the limiting norms of \(f,g,G\) vanish, so this case needs no ratio test.

**PROVED reverse diagnostic.** A gap implies (16) on a small tail. With D as in P, I implies the gap and hence (16). With (7) the same is true by §4. Without a dip there is no proved converse from I to (16). In particular the signs discarded in (14) and the larger family of product tests make this a possible extra cost. On the same class with the dip the joint conditions remain gap-equivalent. There is no claim of strict relaxation. Absolute conditional estimates for fixed microscopic terms *before summing the Laplace approximants* would impose still more requirements, none used here.

A more local necessity illustrates the scale. Suppose there is **no gap** and a sequence of deep readings \(0<v(a)\le\exp[-(\log(1/a))^\gamma]\) with \(\gamma>10/\lambda,\ \lambda>10\). Fix \(\lambda_1\) strictly between \(\max(10,10/\gamma)\) and \(\lambda\), and any fixed \(h\ge0\). Then for every sufficiently small such \(a\) there is a \(b\in[a/2,a]\) and a product test for which
\[
             U+V>(1+j+k)^h v(b)^2 L_*(v(b))^{-\lambda_1}.         \tag{17}
\]
Otherwise take the single-reading proof with \(M=5,\lambda_1\) using (15) and the summation above on \([a/2,a]\) alone. In that proof use (1) above \(a\) through one and the tempered tail beyond. Zero weight through \(a/2\) would give a gap. The constants are uniform over the sequence if (17) fails on the whole interval. In fact for any fixed prefactor on the right of (17) the assertion holds sufficiently far along. Such a sequence has not been proved for Wilson.

On the branch where \(V\) exceeds half that threshold, (10)–(12) give the further necessary estimate
\[
 (\mathcal L^+\|1_{\mathcal E}f\|_2^2)^{1/2}
 \ \ge\ c_l (1+j+k)^{h-1}\,
     b^{2+6\theta}v^{1+\theta} L_*(v)^{-\lambda_1}.                \tag{18}
\]
It follows by Cauchy–Schwarz before the upper limits. Thus a bad response can be localized to the determinant or to an explicit lower bound for the bra on a rare set. Smallness of the *weighted probability* in (13) alone does not pay (18). For example on a probability space take a set of probability \(t\), \(D=1\), \(z_1=v\,1_{\rm set}/\sqrt{t}\), \(f=G=v\,1_{\rm set}/\sqrt{t}\), \(g=0\), and \(0<t<v<1\). The probability inequality and the individual upper norm bounds permit \(V=v^2\) despite arbitrarily small \(t\). This is a counterexample to a deduction from those norm bounds alone, with no claim that these data are the image of the Wilson construction.

### 5.6 What single-link cancellation buys

**PROVED at finite volume.** For the determinant there is an alternative exact expansion. With \({\rm cov}_S(A,C)=E_S(AC)-E_S A\,E_S C\), bilinear without conjugation, on \(D\ne0\)
\[
 G-z_1g/D
    ={\rm cov}_S(B,H_hY)-(g/D){\rm cov}_S(B,H_h).                 \tag{19}
\]
This follows by cancellation of \((E_S B)g\). For each fixed finite representative, the support of \(B\) is separated from that of either second entry by order \(1/b\) or more in physical time. This is an opportunity to use the plaquette dynamics. A direct uniform estimate by resampling one link at a time fails in a checkable place, even before paying for the ratio in (19) and the time-approximation coefficients.

Here is the test and the estimate it would have supplied. For the unfixed right-half links let \(c_{ef}\) be the maximum (supremum) total variation change in the conditional law of link \(e\) when changing only link \(f\), all other links frozen, \(c_{ee}=0\). Write \(r=\max_e\sum_f c_{ef}\), and let \(\Delta_e A\) be the pointwise oscillation under changing link \(e\). If \(r<1\), for separated support sets \(I,J\) and bounded continuous functions of these supports,
\[
 |{\rm cov}_S(A,C)|\le \|C\|_\infty
       \sum_{e\in I}\Delta_e A\ \frac{r^{\,{\rm dist}(I,J)}}{1-r}. \tag{20}
\]
Use graph edges for sharing a plaquette. To prove this, freeze two boundary values on \(J\), sample the two conditional laws off \(J\), and update the same uniformly chosen free link at each step in both samples using maximal coupling of the two single-link densities. Such a coupling uses their pointwise minimum followed by independent sampling from the two normalized remainders when needed. Each marginal stays stationary by conditional integration. Conditional mismatch probability at an updated site is bounded by the sum of \(c_{ef}\) over disagreements, changing the differing coordinates one at a time. On averaging in step number and taking a convergent subsequence of the finite list of average mismatch probabilities, the endpoint differences divided by the step count tend to zero. Thus \(p_e\le\sum_f c_{ef}p_f\) off \(J\), \(p_f\le1\) on \(J\). Iterate until first hitting \(J\), bounding terms at length \(n\) by \(r^n\) and the unhit remainder by the same geometric bound. Telescoping \(A\) over differing coordinates bounds the oscillation of its conditional expectation given \(J\). Center this conditional expectation by its average and integrate against \(C\) to get (20).

**PROVED failure on the running defining SU(2) law.** An interior link has six staples by N/WilsonLattice.lean:20–33. Its conditional density is proportional to
\[
               \exp\!\left[\beta\,{\rm ReTr}(U S_0^*)/2\right]
\]
where \(S_0\) is the sum of the oriented three-link alternatives, by flipping or cycling the trace as necessary. Choose a link far from both planes and all its other neighbors the identity. Change just the opposite parallel link in one plaquette to \({\rm diag}(i,-i)\) or its inverse, choosing orientation. It enters just that staple. Thus \(S_0\) changes from \(6{\bf1}\) to \(5{\bf1}+{\rm diag}(i,-i)\). The maximizing matrices are respectively \({\bf1}\) and the second sum divided by \(\sqrt{26}\), distinct elements of SU(2). Indeed \(S_0\) is a positive multiple of the displayed maximizing group element, and the normalized real trace of an SU(2) matrix is at most one with equality only at identity. Even the normalized trace of a *different*, unchanged-staple plaquette tends to distinct values, 1 and \(5/\sqrt{26}\). For each density, mass outside an arbitrary open neighborhood of its maximizer goes to zero as \(\beta\to\infty\). Compactness gives a strictly smaller maximum on the complement and a smaller open neighborhood with positive Haar volume above that value. Comparing the two integrals proves exponential suppression. Therefore the total variation change tends to one. This holds for each of the six different opposite links. The finite law has full support and continuous conditionals, so open neighborhoods work also for essential suprema.

N/LatticeFields.lean:50–54 gives \(\beta_{N,p}/\log({\rm mesh}_N^{-1})\to 2\,{\rm wilsonOneLoop}>0\) uniformly in period. Consequently the row sum is already greater than one on the fine tail of each suitable period, for interior links regardless of the fixed cut data. The estimate \(r<1\) fails at the required quantifiers. A lower bound on a worst-case row does **not** give a lower bound on (14). A link common to two local conditional experiments is not a freely averaged Haar link. For example the opposite-link change just calculated changes the expectation of the unchanged-staple plaquette. Integrating the two replica differences separately to zero would erase precisely the covariance in (19).

**ARGUED.** Even a favorable sign of (19) for a few Euclidean monomials would still have to survive their time-filter sums, the factor \(g/D\) or its two-copy replacement and the exceptional set. The failure above uses no gap assertion or comparison with a bare strong-coupling endpoint. The same concentration issue occurs in weak U(1) with a rotated staple and in five dimensions with more staples. The single-link route would not distinguish those radiative controls. A slab with a thick interior admits the same local test but still lacks the continuum symmetry premise. The coexistence and spectator tests of §1 attack different steps. No resampling contraction, cylinder estimate, pressure estimate, retained-state count or assumption about a seed has been inserted in (1), (4), (12) or (15).


## 6. How narrow can the obstruction be made?

**PROVED.** A further optimization gives an almost endpoint version and points to two much more specific Wilson experiments. Write
\[
 R(v)=1+\log^+(1/v),\quad L(R)=\log(e+R),\quad S_\xi(R)=R L(R)^\xi.
\]
Here \(e\) is the base of natural logs. Either of the following suffices with (7), without any independent block or operator bound.

1. For some \(M\), \(m=5+M\), and \(\xi>2\), the bound
\[
 B_M(u)\le C v(u)^2(1+v(u))^p S_\xi(R(v(u)))^{-m}
                  \qquad(0<u\le b_*).                            \tag{21}
\]
2. A bound with \(m=5\) on just the two normalized product readings specified below, in place of \(B_M\) in (21). Fix \(1<\eta<\xi-1\) for the time function and require the bound at \(u=u_n\le b_*\) for all \(0<b\le1\), \(s\ge1\), \(n\ge0\) and the indicated orderings. Take \(1<\eta<\xi_0-1\) when choosing the intermediate \(\xi_0<\xi\). A positive sufficient condition for this second version is (21) with \(m=5\) on \(U+V\) for those products at positive \(v(u)\). No bound on all product characters is needed for this version.

There is also an **unconditional implication on the matched witness**. Suppose there is no gap and for some small \(a\) one has \(v(a)\le a^\kappa\) with \(\kappa>0\) fixed. For any fixed \(\xi_0>2\), choose \(1<\eta<\xi_0-1\). For every sufficiently low such \(a\) there exist \(a/2\le b\le 3a/4\), \(R=R(v(b))\), \(s=S_{\xi_0}(R)\),
\[
        0\le n\le C R L(R)^\eta,\qquad
        u=b(1+(n+4)/s)\le a,\qquad R/2\le R(v(u))\le R+C,           \tag{22}
\]
and one of the two readings \(\mathcal P\) below for which
\[
 \boxed{\quad
   |\operatorname{Im}\mathcal P|\ge c\, v(u)^2 s^{-5},\qquad
   \max(U,V)\ge c'\,v(u)^2 s^{-5},\qquad
   B_M(u)\ge c_M v(u)^2 s^{-(5+M)} .
       \quad}                                                       \tag{23}
\]
The last inequality holds for every fixed \(M\), with constants allowed to depend on \(M\). These are conditional lower bounds, with **no assertion that the antecedent occurs**. In the second ordering one end energy is at most \(b(n+2)/s\). In the first ordering the absolute transfer energy is at most that amount. The spatial transfer or end has a Schwartz weight of width \(b/s\), not a hard support assertion of that width. Thus \((u-b)/b=O(L(R)^{\eta-\xi_0})\) tends to zero. The phenomenon cannot be explained solely by the behavior of arbitrary tests far from both regions.

### 6.1 The two products and the improved time cutoff

Use the proof of (4), replacing the interval half-widths in the construction of \(g\) by
\[
                 \varepsilon/[j L(j)^\eta],\qquad \eta>1 .
\]
The sum converges by the integral test. For large \(|h|\), all initial \(j\le c |h|/L(|h|)^\eta\) have the required size of argument on the unit disk, by decreasing \(c\). Hence the Fourier decay with fixed derivatives is \(C_k\exp[-c_k |h|/L(|h|)^\eta]\). Write \(P_n=(n+1)/L(n+1)^\eta\). In (4) one can now use \(\exp(-c P_n)\) throughout, since \(P_n\) dominates every fixed multiple of \(\log(n+2)\) eventually. In particular the tail of any fixed polynomial times this weight beyond \(N\) is at most \(C\exp[-c' P_N]\), by eventual monotonicity and summability after spending half the exponent.

For clarity keep the original two orderings \(K,I,J\) and \(K,J,I\) of P:338 with the three possible choices of \(K\) as in P:353. Put \(q=Q/b,\ r=P_{\rm ket}/b\). In (5) separate the factor
\[
       H_{n,s}(\ell)=
       \frac{\eta_n(s\ell_0)\widehat g(s\ell_0)
                    \widehat{P_0\chi}(s\boldsymbol\ell)}
            {C_0\exp(-c_0 P_n)} .                                 \tag{24}
\]
Choose \(C_0\) sufficiently large and \(c_0>0\) small for sup norm at most one and bounded \(\mathcal A\) norm uniformly. For the latter use the translated time supports of bounded length in the argument \(s\ell_0\), the derivative estimates through order two and integration by parts twice. The spatial factor is the transform of a fixed integrable function followed by dilation. Multiply the spatial factor also by a fixed smooth radial plateau in \(\boldsymbol\ell/t_n\) equal to one through radius three and supported through four, costing a constant in \(\mathcal A\). Here \(t_n=u/b\). This has no effect near the spectral support with the exterior cutoffs. The denominator in (24) is the same for the two products. For any fixed higher order the *unnormalized* derivatives have exponential decay as before. In fact one can keep the exponential constant independent of derivative order by the unit-disk Cauchy estimate and decrease it once for the bounded shifts in the time annuli.

The products, expressed in these variables but **normalized by \(u^{-15}\)**, are
\[
\begin{array}{c|ccc}
 &\text{bra multiplier}&\text{middle multiplier}&\text{ket multiplier}\\ \hline
 1&\psi_s(q)&H_{n,s}(q-r)&\kappa_{n,s}(r)\\
 2&\psi_s(q)&Z(q-r)&\kappa_{n,s}(r) H_{n,s}(r).
\end{array}                                                        \tag{25}
\]
Here \(Z\) is a middle plateau as in §5.1 in units \(u\), with time transition width a sufficiently small constant times \(1/(s+n+4)\). Indeed choose the spare transition on the ket in §3 to end by \(1+(n+3+3/4)/s\). Both exterior energies are then strictly inside the box by at least \(1/(4s)\) in units \(b\). In product 1 the middle frequency is already restricted by \(n+2\). In both products all three single-letter vectors on the vacuum cost at most \(v(u)\). These are real even middle multipliers with separated temporal and spatial factors. All calculations of §§5.2–5.4 apply, since at fixed \(s,n,b\) these are smooth compact multipliers. In particular (13) and the first inequality of (15) hold exactly with \(v(u)\) for (25), independently of how large the cutoff seminorms become. We do not use a uniform version of (10) for these products.

Denote by \(P(b,s,n)\) the maximum absolute imaginary part of these normalized readings. For \(u_n\le b_*\) the bound in (4) can be replaced, term by term, by
\[
                  C s^5 e^{-c P_n} P(b,s,n).                      \tag{26}
\]
Indeed \(s^5 C_0 e^{-c_0 P_n}\) restores (5), and \(t_n^{15}\) is absorbed into the exponential. This is why the power in (26) is five even though the full distribution may be of positive order. For \(u_n>b_*\) retain the high tempered order. In the region \(t_n\le 2\), \(P(b,s,n)\le C_M s^M B_M(u_n)\), by the product rule, simultaneous rotations and symmetrization of the exterior test, with the plateau \(Z\) simply removed against the spectrum. The derivatives of (24) in the original variables cost at most \(C_M s^M\) through order \(M\), using the uniform choice of \(c_0\) above.

### 6.2 Proof of the claims

For either version of (21) choose \(2<\xi_0<\xi\) and \(1<\eta<\xi_0-1\), and use the time test just constructed. In the power-dip necessity claim use the stated \(\xi_0,\eta\) directly. The following selection uses only positivity, monotonicity and absence of the hole. For \(b\in[a/2,3a/4]\) put \(R=R(v(b))\), \(s=S_{\xi_0}(R)\). All \(R\) are large if \(v(a)\) is small. Fix \(D_0\) large. The indices
\[
              n+1\le D_0 R L(R)^\eta                              \tag{27}
\]
all have \(u_n\le a\), uniformly for sufficiently small \(v(a)\). At **some** \(b\) in this interval,
\[
                 v(u_n)\le v(b)\exp(\delta P_n)
                   \quad\text{for every index in (27)}            \tag{28}
\]
for any fixed small \(\delta>0\), once the threshold is sufficiently low. Otherwise, starting at \(a/2\) as in §4, jump whenever (28) fails. With \(R'=R(v(u_n))\) the drop exceeds \(\delta P_n\), bounded below by a positive constant. Since \(L(n+1)\le C L(R)\) in (27),
\[
 \log(u_n/b)\le
 C (R-R')/[R L(R)^{\xi_0-\eta}].
\]
The sum is bounded by \(C\int_{1+\log(1/(2^5v(a)))}^\infty dt/[t L(t)^{\xi_0-\eta}]\), tending to zero since \(\xi_0-\eta>1\). The contradiction is exactly the finite-distance argument of §4. By eventual monotonicity, \(P_n\le C D_0 R\) on (27) for large \(R\). Choose \(\delta\) after \(D_0\) so small that (28) gives \(R(v(u_n))\ge R/2\) there, and \(2\delta<c\) in the weights being used. The opposite bound \(R(v(u_n))\le R+5\log t_n\) follows by monotonicity of \(w\).

For sufficiency under (7) take the tail \(n+1>D_0R L(R)^\eta\). Through \(b_*\) the low input in (21) is bounded by \(C\exp(C(n+1)^\beta)\) as in §4, absorbed by a fraction of \(cP_n\). Above \(b_*\) the tempered majorant costs a polynomial in \(s,n\) and the indices are outside (27). At the lower limit of the tail \(P_n\ge c_\eta D_0 R\) for large \(R\) with \(D_0\) fixed, since \(L(D_0 R L(R)^\eta)/L(R)\to1\). Consequently the total tail is \(o(v(b)^2)\) for sufficiently large \(D_0\). On (27), substitute (28) and the applicable version of (21) in (4) or (26). After division by \(v(b)^2\) this costs at most
\[
       C L(R)^{-(\xi-\xi_0)m}\sum_{n\ge0}e^{-(c-2\delta)P_n}
                 =o(1)
\]
with \(m=5+M\) or 5. This contradicts positive weight at \(a/2\), proving the claimed consumer. The positive-cost variant follows by absorbing \(v^{5/2}\) as before.

For (22)–(23) **do not assume (21) or (7)**. Now \(R\ge1+\kappa\log(1/a)-5\log2\). Use (4) on the tail with \(M=3\) through one, inserting (1) at \(u_n\ge a/2\). The cost before the exponential, aside from polynomial factors in \(s,n\), is at most \(C a^{-K}\) for a fixed \(K\), using \(v(u_n)\le w(1)u_n^{-5}\). The tempered bound applies beyond one. Thus the same large choice of \(D_0\), now depending also on \(\kappa\), again makes the tail \(o(v(b)^2)\). Use (26) in (27). If every \(P(b,s,n)< c_* v(u_n)^2/s^5\), (28) makes their total at most
\(C c_* v(b)^2\sum_n e^{-(c-2\delta)P_n}\), impossible for a sufficiently small fixed \(c_*>0\). This proves the first inequality of (23). Since \(s^5 v(u_n)^{1/2}\to0\) uniformly on this range, (13)–(15) give the second. The test norm comparison after (26) gives the third. This proves all claims including the near-diagonal scale.

**PROVED comparison.** The original I implies (21) at its \(M\) since the extra power of \(R\) absorbs any fixed power of \(L(R)\). For the product version one has the \(s^M\) conversion near (27), which does not give an unconstrained bound uniformly in \(s\). On witnesses satisfying (7), I and each sufficient criterion in §6 imply one another through the gap, including the positive-cost criterion understood only at \(v>0\). In the absence of (7) no reverse implication to I from the restricted products is established. Under power dips with arbitrarily small \(a\), exclusion of just (23) at its specified apertures suffices. Conversely the gap excludes that scenario with positive readings and yields I. There is no proof that the power dips occur, nor any assumed independence of the two intervals. The lower bound in (23) is weaker than a constant times \(v^2\) but already defeats the **stated logarithmic exponents** along such a gapless sequence. It gives a quantitative obstruction on that conditional branch, not a counterexample in the requested class.


## 7. Cross-checks, limitations and kernel record

**PROVED by a separate free-field calculation.** The scale in §6 survives a sharper Maxwell check. Expand ordered vacuum words of the normal-ordered free Maxwell stress by pairings of field strengths. Orient a contracted line from its earlier to its later slot in word order. Its momentum belongs to the forward light cone. The sum of energies crossing each cut is the energy of the intermediate state there. Every line crosses some cut. For (9) both cut energies are bounded by the exterior support. For the norm square of \(BY\Omega\), the exterior energies are bounded by the unit cutoff in scaled variables and the inner one by the sum of an exterior cap and a transfer cap. Consequently every line energy is bounded by a fixed constant in these variables, uniformly also for (25). Each field-strength contraction has a quadratic momentum numerator on the massless measure \(d^3k/(2|k|)\), integrable in absolute value on bounded sets. Curl derivatives multiply by components of sums of line momenta. The finite Wick integrals are therefore absolutely bounded with just sup norms of the multipliers. Homogeneity pays the normalization exactly. This independently checks that the middle transfer window need not give a vanishing response for radiation, and that (10) can be very loose. In any reflected realization giving (12) for this control the positive costs (14) are bounded by Cauchy–Schwarz and this fixed fourth-word bound. The necessary dip still fails. A radiative 5D scaling inserted into the *wrong* powers would give \(v\sim b,\ B\sim b^3\) by dimensions, so even the conjunction of smallness and a relative gain in those wrong units would be unsafe. The four-dimensional spatial volume in the moment is essential.

**PROVED internal check on (1).** For \(l=2\) use \(m_1^4\le m_0^3m_4\) directly. The top word has eight middle letters, each costing \(b^3\), and two end letters costing \(b^{-1}\) each, so \(m_4\) costs \(b^{11}\). Inserting \(w=b^5v\) gives \(m_1\) at most a constant times \(b^{13/2}v^{3/4}\) for unit product tests in the indicated norms. Multiplication by the bra and scaling gives \(b^{-7/2}v^{7/4}\). This is an arithmetic check, not independent validation of the analytic proof.

**ARGUED conclusion on scope.** No example supplied here realizes a small nonzero signal sequence and a failing triple on the selected four-dimensional Wilson law. The proof has no estimate excluding the alternatives in (23) there. For the exact question I, the first unproved step on the Wilson route is an upper estimate such as (16) after the stated limits, or the needed bound on its signed sum with cancellations retained. For the gap goal one can concentrate on (25), with the weaker price (21) at \(m=5\) and the separate dip (7). The physical time intervals in the Euclidean representatives of (25) are of order \(1/u\); the spectral resolution in (22) is of order \(b/s\), and its conjugate charge radius is \(s/b\). The gapless power-dip branch forces a response on that scale. A uniform bound for the finitely many raw insertions at one mesh, a contraction at a fixed bare coupling, or a signed charge identity supplies none of the missing uniform gain. This is a continuum conditional improvement and a failure of one resampling method. There is no new named-coupling gap result, no proof of strict weakening on Wilson vacua, no verification of the base, and no resolution of the separate all-group and identification obligations.

**CHECKED by the Lean 4.36.0 kernel.** Files are in ym4d-I-2526/. The final command was zsh kernel.zsh 5, running
~~~text
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 Soft.lean
~~~
Both actual Lean runs reported 79 percent system-wide free memory in the immediately preceding memory check. The earlier 12-theorem run is in kernel4.log, with identical prefix of the final axiom output. The final 16-theorem source equals source5.txt. The first two preflight scripts stopped before Lean because a process-list command within the script was denied. A redirected diagnostic was also denied. The standalone count displayed zero, but the failed pipelines' count files are not evidence of process absence. The memory gate remained in the script. See memory1.log, memory2.log, memory4.log, memory5.log, pre4.log, pre5.log, source4.txt, source5.txt and kernel4.log, kernel5.log. No base replay, numerical simulation or external posting. I consulted the public Clay statement online when its packet copy was absent at the indicated local subpath. No external paper is used for any new estimate. The written analysis has not undergone the scheduled non-author check.

Verbatim output from kernel5.log follows. These are finite algebra, margins, powers and dimension checks. They do not formalize the Wightman, Wilson or asymptotic arguments.

~~~text
'Soft2526.nullExpansion' depends on axioms: [propext, Quot.sound]
'Soft2526.boostBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soft2526.weightedSum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soft2526.normalization' does not depend on any axioms
'Soft2526.excessWindow' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soft2526.jumpDistance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soft2526.jointPlateau' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soft2526.timeMargins' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soft2526.productBudget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soft2526.replicaDifference' depends on axioms: [propext, Quot.sound]
'Soft2526.obstructionPowers' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soft2526.stapleGeometry' does not depend on any axioms
'Soft2526.reserveInQuarters' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soft2526.boostFourthMoment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soft2526.radiativePowers' depends on axioms: [propext, Classical.choice, Quot.sound]
'Soft2526.thresholdMargins' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

RESULT: PROVED in writing under the stated witness hypotheses — the boosted three-derivative bound (1), the sharper charge consumer (4), (6)–(7), (21), the Wilson split (12)–(15) and the conditional lower bound (22)–(23). Sixteen finite Lean checks passed. FAILED — fixed moments still lose two energy powers even in the formal limiting exponent, and single-link contraction fails on the running defining SU(2) law. FIRST UNPROVED — the same-radius nonlinear upper bound on the remaining two-copy covariance and rare response, or sufficient cancellation in their sum, at physical energy u tending to zero. I is neither proved nor refuted on a Wilson witness. The dip and mass gap remain open.
