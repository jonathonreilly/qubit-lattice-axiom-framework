# R 2516 | What would force a trace signal?

**Proposed prompt in the style of David Brydges** (my choice and wording, not a quotation)

> Build a scale-by-scale estimate for the physical stress directly from the gauge measure. First isolate what the signed average actually detects. Spectral positivity alone permits radiation, a finite-volume gap can disappear in the limit, and the proposed trace allowance may hide the hard step. Find the least dynamical input that rules out the bad spectrum, test it on controls, and prove it or expose exactly where the argument fails.

**ARGUED | Question before method.** No owner purchase or account appears necessary. I see no logical defect in asking for a nontrivial continuum theory with a gap for each compact simple group. To make the target testable one must specify the local observables, continuum normalization, selected vacuum and Hilbert space in which the gap is claimed. Suppression of one averaged stress channel cannot by itself give a lower spectral edge for all states. I would ask what property of the *specified gauge measure* prevents arbitrarily light spin-two spectral weight from building up faster than the trace in the same vacuum. R earns a trial as an obstruction to radiation, with a separate obligation to rule out soft spectra of low weight. I start with the given SU(2) witness. I assume no freedom to add sectors or choose endpoints after seeing the other measurement.

**Criteria fixed before the tests.** Refute R only by showing failure for every finite allowance on the relevant actual witness (and distinguish a universal from an existential claim). Reject a proposed sufficient principle as a general theorem if it applies unchanged to a positive radiative, traceless stress with a nonzero logarithmic coefficient. A summable soft tail without a gap should pass R. Check whether the principle distinguishes a pure phase from a convex combination and the physical stress from an operator blind to a sector. A transfer argument must say at which volume and in which order its bounds hold. I will count a reduction as useful only if it supplies a proved bound, a distinct sufficient input or a genuine obstruction beyond a spectral relabeling.

**Finding | R remains open.** The Wilson estimate I can prove, (10), suppresses propagation through the interiors of growing boxes conditional on their common face histories. At each fixed positive separation those histories occupy a fraction of links tending to zero. Yet the surviving terms can reproduce the full reflected response, (19)–(21). This is why the small fraction by itself gives no restriction on radiation. The unresolved question (24) is whether the sum of all three diagonal responses escapes cancellation on a fixed share of the signal. It is equivalent to R. Independently, (4) and (8) control both signs of the error in replacing stress by equal finite scalar pairs. The proofs below are written arguments by Codex, pending a separate check. The kernel scope is in §9.

## 1. Scale, witness and first test

**CITED as inputs.** Write N for `_releases/OpenAI-YM-20261104/lean/YangMills`, and PLAN for `.claude/science/physics-loops/ym4d-hard-route-20261030/library/next-plan-2514-astra63.md`. The proof below is conditional on the specified matching data. I have not verified their construction. Fix any one run with its MatchedRun, a strictly increasing period sequence and the refinement supplied on it. Use the hierarchy of this refinement and only its selected character. Use physical length unit \(b>0\), write distances in units of \(b\), and give dimension-four fields their corresponding factor \(b^4\). Changing units changes the two endpoints together. An additive contribution from a compact interval is finite and \(\log(bT)/\log T\to1\).

* N/PerturbativeMatching.lean:17–59 and WilsonProof/Construction.lean:55–103 bind the run, hierarchy, matching frame and laws. N/Existence.lean:20–37 and WilsonLattice.lean:19–33,54–77 give the finite law and ordered limits. The latter read the **unselected** table.
* N/CorrelationHierarchy.lean:24–49,80–88,117–158,177–197, StressTensor.lean:57–92 and VacuumReconstruction.lean:17–40,50–87,92–149 specify the separated correlations, one Ward stress \(J\), its continuation, and the selected subtraction \(D\). I write \(X=J_{11}-J_{22}\) and \(Y_i=J_{ii}-J_{44}\). Expectations below use that vacuum unless indexed otherwise. I assume the translation-invariant, smooth separated readings with the given multilinearity and unit. Permutations and orthogonal transformations are those of this hierarchy.
* For the two-point calculation I take as input the connected spectral reading V of PLAN:278–283. In detail, take no origin atom, positive mass-squared measures \(d\rho_0,d\rho_2\) finite down to zero and of polynomial growth at infinity. The rest quadratic form on a spatial symmetric matrix \(Q\) is
\[
 s^2\{|\operatorname{tr}Q|^2d\rho_0+
   (\operatorname{tr}Q^*Q-|\operatorname{tr}Q|^2/3)d\rho_2\}.
\]
  Time entries vanish at rest. Boost tensorially, use the stated Wick signs, waves \(e^{ikx-tE}\), \(E=(s+|k|^2)^{1/2}\), measure \(d^3k/(2E)\), and allow a finite nonnegative multiple of the null \(pp\) square with the null shell measure. PLAN:300–312 gives the related orbit argument. No assumption on the shape of either density, no infinite-volume gap and no infrared conformal assumption enter. The extra inputs for scalar words will be specified separately.

**PROVED under V | Cheap falsifier.** With the Gaussian limit in the question put \(d=Z_{DD}\), \(x=Z_{XX}\), \(K=Z_{Y_1Y_2}\). At rest the matrix on the three \(Y_i\)'s is
\[
 \frac d9{\bf1}{\bf1}^{t}+\frac x2(I-{\bf1}{\bf1}^{t}/3),\qquad
 d(t)=\tfrac92\!\int s^{3/2}e^{-t\sqrt s}d\rho_0,\qquad
 x(t)=\int s^{3/2}e^{-t\sqrt s}d\rho_2 .
\]
The trace reads the sum, the shear the first difference. In particular \(K=d/9-x/6\). To justify the rest evaluation, each boosted massive numerator is bounded by \(C E^4\) against the two measures, since each boosted index costs \(O(E/\sqrt{s})\). The same bound works on the null shell. At each positive time the momentum density is bounded and continuous at \(k=0\) by dominated convergence in mass, with the null part \(O(|k|^3)\). The Fourier transform of the specified spatial weight gives a normalized Gaussian of width \(1/L\), proving the limit. A useful position bound follows by rotating a separated point of length \(w\ge1\) to the time axis. Bounding \(E^3e^{-wE/2}\le Cw^{-3}\) and integrating the other exponential with \(2E\ge |k|+\sqrt{s}\) gives \(Cw^{-6}\) on all stress entries. Thus one can also remove the Gaussian absolutely.

Write \(M_T f=(\log T)^{-1}\int_1^T t^4 f(t)\,dt\). The exact target is
\[
    \exists A\ge2/3,\ A<\infty:\quad
    \limsup_{T\to\infty} M_T(x-A d)\le0,\qquad A=2/3+6c.             \tag{1}
\]
All the signs follow also by testing the matrix on the all-ones vector and the first difference. Putting \(d\rho_2=ds,\ d\rho_0=0\) gives \(t^5x(t)=2\int_0^\infty u^4e^{-u}du>0\), so this *positive* covariance fails (1). A gapped measure passes. So does \(d\rho_2={\bf1}_{(0,1)}s^\epsilon ds,\ \epsilon>0,\ d\rho_0=0\), by the same substitution, although its support reaches zero. Any scalar measure alone passes, including \(d\rho_0=ds\) for which the lower trace mean stays positive. This tests G2. These are spectral examples, with no claim about implementing charges. The exact arithmetic guide in `ym4d-R-2516/Controls.lean` tests the matrix, sign and normalization. Its negative example disproves the general positivity inference, and gives neither bound on Wilson.

**CITED | Why testing R still matters.** PLAN:339–411 argues that a gapless vacuum has \(\liminf M_T x>0\) with substantial extra hypotheses Q (there at 348–352). These include point-form energy bounds, local affiliation, and a rotation charge acting also on products in the full space. N/Wightman.lean:84–114,228–278 and N/VacuumReconstruction.lean:65–87 give domain and compact-test laws. I do not assume they settle Q. Under that additional detector result, (1) contradicts gaplessness if \(\liminf M_T d=0\). I use neither that trace assertion nor Q to estimate (1).

## 2. What Wilson reflection actually gives

**PROVED from the matched data | Separated reflection positivity in the specified character.** For a finite linear combination \(F\) of point words in the open positive half-space, with distinct points within each word, let \(\Theta\) reflect, take the OS adjoint and conjugate coefficients. Then
\[
                    \langle(\Theta F)F\rangle_\chi\ge0              \tag{2}
\]
for **every** character \(\chi\), including the selected one. In particular the reflected Gram matrices below need no extra positivity axiom. Here and below a point word is shorthand for its separated moment. I do not multiply two operators at the same point.

**CITED inputs.** N/LatticeFields.lean:20–27,49–67,72–83, CorrelationHierarchy.lean:12–22,124–134, FiniteVolume.lean:29–42, Existence.lean:20–37, Phases.lean:13–48 and VacuumReconstruction.lean:17–31,92–105,138–149. The character space is compact metrizable with a probability of full support. The finite words distinguish characters. Well-separated trains have the prescribed joint moments including conjugates. A time-reflected token represents the common adjoint in the table. Each of \(D,X,Y_i\) is OS self-adjoint (the Wick factors on both diagonal types are real).

**Proof.** First take tokens representing the labels. Use a plane through the time-zero sites. In a large enough fixed period, round all positive points consistently and use the exact lattice mirror. Each fixed stencil fits in the open half away from both seams on the fine tail. The running and positive one-loop coefficient give \(\beta>0\) there. If the time period in links is even, condition on spatial links in both fixed rows. Reflection identifies the two remaining integrals, giving an absolute square with positive weight on the two rows.

For an odd period the far seam instead cuts temporal links. Gauge those crossing links to identity by changing variables at their disjoint positive endpoints, keeping the link values as parameters for the change on other bonds. Product Haar is invariant, and the marks and plaquette action are gauge invariant. The parameters integrate to one. With fixed row zero the remaining coupling across the far seam is a product over spatial links of
\[
 \exp\{\beta\,\operatorname{ReTr}(UV^*)/n\},
\]
up to positive constants, with \(n\) the matrix size. Each kernel is positive definite by its tensor-power expansion for the real Hilbert–Schmidt inner product. Integrating the conjugate pair of half-densities against this product gives a nonnegative quadratic form. The same change at the distant seam does not move any fixed mark. This proof uses the genuine Wilson Boltzmann factor and works for the prescribed compact matrix groups.

Take the mesh limit first by the fixed-period law on the finitely many separated configurations. Then pass to the chosen periods by pointwise convergence. This proves (2) for the unselected table. That table is translation invariant by the finite translation law and the same rounding argument.

To select, let \(P\) be any polynomial in character readings of separated words and their complex conjugates. Realize each monomial by one word per late train station, using the adjoint flag for conjugates and padding by empty words to a common length. Denote this sum on stations \(1,\ldots,m\) spaced by \(n'\) by \(P_{n'}\). Apply unselected positivity to \(FP_{n'}\). After a common translation the two trains and the single middle word \((\Theta F)F\) are stations \(0,\ldots,2m\). In this argument expand each term, including both choices of middle word, before applying the train law. Reflecting twice restores an original word. The large \(n'\) limit gives
\[
              \int |P(\chi)|^2\langle(\Theta F)F\rangle_\chi
                       \,d\mu(\chi)\ \ge0 .
\]
Stone–Weierstrass applies because these functions separate characters, contain constants and are closed under conjugation. Approximate square roots of continuous nonnegative tests. Continuity and full support force the imaginary part to vanish and the real part to be nonnegative everywhere. This also explains why a positive mixture Gram **alone** would not justify the selection. \(\square\)

**PROVED | Propagation of a small error.** Let \(B\) be a linear combination of the centered or uncentered scalar pairs used below and the diagonal fields, centered as a word at the origin, with time extent in \([-r/2,r/2]\). Let
\[
 g_B(w)=\langle(\Theta B)(-we_4/2) B(we_4/2)\rangle,\qquad w>r ,
\]
where the shifts follow reflection about the word center. For \(w\ge u>r\),
\[
 0\le g_B(w)\le g_B(u),\qquad
 |\langle(\Theta B)(0) C(z,w)\rangle|
          \le \sqrt{g_B(u)g_C(v)}\quad (2w\ge u+v)                 \tag{3}
\]
for spatial \(z\), with \(v\) above the corresponding width. Indeed Cauchy–Schwarz gives \(g_B((s+t)/2)^2\le g_B(s)g_B(t)\). For fixed \(B\) this function is bounded on every late half-line. To see this even for equal-time arms, rotate each of the finitely many terms by a fixed generic orthogonal transformation. Its new time projection separates the distinct points within each cluster and has a positive component along the old time. For large separation there is a fixed positive minimum ordered time gap. Apply permutation, covariance and the slice bound of N/VacuumReconstruction.lean:106–124 to each transformed word. Constants here may depend arbitrarily on \(r\). If \(g_B(w)>g_B(u)>0\), the midpoint inequality applied successively on the arithmetic progression starting at \(u,w\) gives unbounded geometric growth. A zero at \(u\) forces zero later by the same inequality. This proves monotonicity. Split \(w\) across a reflection plane with positive distances at least \(u/2,v/2\) and use (2) and spatial translation invariance. The same argument applies to a complex coefficient on a stress field, with conjugation on reflection. \(\square\)

## 3. A two-sided estimate for equal, finite arms

**PROVED under the specified data and the single-pair input below.** Set
\[
 U_i(r,z)=D(z+r e_i/2)D(z-r e_i/2),\quad
 V_{ij}(r,z)=\tfrac{\pi^2}2\,r^4\log^2(1/r)\,[U_i(r,z)-U_j(r,z)],
 \quad S_{ij}=J_{ii}-J_{jj}.
\]
In particular \(S_{14}=Y_1,S_{24}=Y_2,S_{12}=X\). The following estimate controls the *upper* error left open by using just a mixed Gram inequality. There is a common **real** \(q_r\to1\) such that, for every \(0<\alpha<1\), sufficiently small \(r\), each pair of axes and \(w\ge1\),
\[
                  g_{V_{ij}(r)-q_r S_{ij}}(w)\ \le C_\alpha r^{2\alpha}. \tag{4}
\]
The threshold is in physical units. Both pairs in this norm have length \(r\). There is no factor depending on the clearance between the two points of a second arm.

**CITED | Short-distance input.** I use the single-arm conclusion of PLAN:216–271, equation (1), conditional on U there, with the check in `library/next-plan-2514-astra63-check.md:48–60`. Precisely, testing \(V_{ij}(r)-q(r)S_{ij}\) against each **fixed** exterior word at positive clearance costs \(O_\epsilon(r^{1-\epsilon}\log^2(1/r))\), \(q(r)\to1\). This is the only prior fusion conclusion needed. The important features are the absence of lower channels and equality of the coefficients for all orientations. These come from the signed-axis equivariance, the single simple adjoint color form and the anomaly normalization, with the grade-four stress in the all-radii test. See N/FreeFields.lean:20–56,90–110, ScalingLimits.lean:94–121, PerturbativeMatching/Measurement.lean:21–50, Correlations.lean:31–46 and OperatorProducts.lean:17–26,42–60 in that same subdirectory. I use the content of this input, without assuming any control against a second shrinking pair.

Here is why taking the real part is harmless. By (2) the Gram is Hermitian. At separation one fixed sufficiently small \(w_0>0\) on the time axis, \(\langle S_{ij}(0) S_{ij}(w_0 e_4)\rangle>0\). This follows from the all-radii free limit. At a unit time separation the covariance of the ordered free faces is diagonal with entries \(\pm1/\pi^2\) per color, by the double curl of \(1/(4\pi^2|x|^2)\) in N/FreeFields.lean:58–88. The difference has four coefficients of modulus one and the rest zero. The Wick sum is \(8\dim\mathfrak g/\pi^4\). Both real words \(V_{ij},S_{ij}\) are invariant under reflection of their own time offsets and the diagonal Wick adjoint. Time reflection of the whole configuration and permutation identify the two orders of this mixed Gram entry, so it is real. Testing at \(w_0\) bounds \(\operatorname{Im}q(r)\) by the fixed-spectator error. Thus \(q_r=\operatorname{Re}q(r)\) works in the same input.

### Proof of (4)

**PROVED | Finite-dimensional step.** For a fixed integer \(H\ge4\) let \(P_{ij,H}(r)\) be the physical OPE output through \(H\) at the pair center, in the original coefficient convention, including the normalization and difference in \(V\). Take the original channels, without projecting them onto a presumed covariant basis. Use field inclusion and the table laws when treating the output as one field. For any fixed norm on the finite-dimensional grade \(H\) space,
\[
             \|P_{ij,H}(r)-q_r S_{ij}\|_H\ \le C_{H,\epsilon}r^{1-\epsilon}.    \tag{5}
\]
Here and below \(\epsilon>0\) can be taken arbitrarily small. Indeed fixed separated exterior evaluations detect the grade \(H\) space. Choose finitely many free spectator words giving an injective matrix, by N/FreeFields.lean:108–110 and finite dimension. Translate the distinguished point to zero. In the measuring frame with all positions scaled by a common sufficiently small **fixed** radius, a maximal minor stays nonzero by the mixed limit of N/ScalingLimits.lean:111–121. Freeze these interacting spectator fields and positions. Their evaluations bound any fixed norm by a constant times their maximum modulus. Against each, the grade \(H\) ordinary remainder in N/CorrelationHierarchy.lean:80–88 after normalization is \(O(r^{H-3-\epsilon/2}\log^2(1/r))\). Combine with the cited single-arm estimate, with a smaller loss, to prove (5). The sensing radius is fixed before \(r\) tends to zero. No quantitative condition number uniform in \(H\) is used.

**PROVED | Put the centers temporarily at distance \(u=r^\delta\).** Choose \(0<\delta<1\) so small that \(1-5\delta>\alpha\). Use child cutoffs \(H\), with \((1-\delta)(H+1)>12\), and a root cutoff \(h\) with \(\delta(h+1)>12\). All are fixed before letting \(r\) shrink. For each product of two \(V\)'s, or a \(V\) and a stress, at centers \(\pm u e_4/2\), replace every \(V\) by its \(P_H\). I claim the absolute error in the **whole moment** is \(O(r^3)\).

Use N/PhysicalOPE/Tree.lean:13–65, FusionTree.lean:12–49, OPECoefficientLaws.lean:18–27 and CorrelationHierarchy.lean:80–88. Expand term by term. The root is at zero, with the two centers as children. Give each pair a vertex at its center and radius \(r\), and attach a lone field directly to the root. This tree is occupied, its child shapes have bounded extent and separation one in their own units, and \(r/u\to0\). It satisfies the stated admissibility for any fixed required positive upper ratio eventually. Use empty exterior spectators. Let \(n=1,2\) be the number of pairs and \(l=2-n\) the number of lone stresses. Up to powers of \(1+|\log r|\), the root remainder and the errors on replacing its coefficients through \(h\) by the iterated coefficients are bounded together by
\[
 C r^{-4n}u^{-4l}\left[u^{h+1}+(r/u)^{H+1}\right].                   \tag{6}
\]
Indeed the unnormalized leaf weight is \(8n+4l\). Each child contributes \((r/u)^{-8}\), and the normalization returns \(r^4\) per child. For the coefficient errors the factors \(u^j\) through \(h\) are bounded by one. There are only finitely many root one-point readings.

The iterated sum is exactly the root truncation applied to the inserted child outputs, expanded grade by grade. This follows from the product over vertices, translation and reindexing of coefficient inputs. For a child grade \(j\) the normalized coefficient is \(O(r^{j-4-\epsilon})\) by the single-cluster coefficient bound, absorbing logs. Using the ordinary remainder on the two center fields costs at most
\[
 C r^{-4n-n\epsilon} u^{h+1-4l-\epsilon}
                     \prod_{\rm pairs}(r/u)^{j}.                    \tag{7}
\]
Finite sums cause no loss in the powers. Both (6) and (7) are \(O(r^3)\) because \(4n+4l\delta\le8\) and the cutoff gains exceed 12. This step uses the *large* cutoffs before any difference is taken. Applying two grade-four single-cluster estimates with the other pair as fixed spectators would not supply (6).

**PROVED | Cost after cancellation.** By (5), the contribution through grade four to \(P_H-q_r S\), written in the included grade-four space, costs \(O(r^{1-\epsilon})\) in fixed coordinates. This follows either by using (5) for the grade-four truncation or by removing the higher channels. Above four, the individual grade-\(j\) coefficients cost \(O(r^{j-4-\epsilon})\). At separation \(u\), two fixed fields of grades \(j,k\) cost \(O(u^{-j-k-\epsilon})\) by the ordinary OPE at root cutoff zero, including its remainder. Thus after the substitutions in the four terms of the error norm the bound is
\[
 C r^3+C u^{-\epsilon}
 \left(r^{1-\epsilon}u^{-4}+\sum_{j=5}^H r^{j-4-\epsilon}u^{-j}\right)^2 .
\]
The grade-five term uses \(1-5\delta>\alpha\). Higher grades only improve it. With sufficiently small \(\epsilon\) this is \(O(r^{2\alpha})\). For example \(\alpha=9/10,\delta=1/64,H=13,h=768\) work. In the reflected word the order of a time arm reverses. Permutation and the coefficient reindexing law give the same expansion. The comparison uses ordinary bilinear moments after reflection and needs no assertion that the OPE channels individually commute with adjunction. Finally use (3) at \(u\) to reach every \(w\ge1\). This proves (4). \(\square\)

### A window with an integrable cost in the actual infrared mean

**PROVED.** Use \(L=t^{5/2},\ r=(1+t)^{-10}\) in the fixed units, \(t\) large, and use the question's Gaussian even for the arm products. Write \(W_{ab}(t)\) for the real integrated fourth cumulant using \(V_{a4}, V_{b4}\), including their full coefficients. In each expanded term the cumulant is taken on its four \(D\)'s. For \(a,b=1,2,3\) one has
\[
 \begin{split}
  W_{ab}(t)&= q_r^2 Z_{Y_aY_b}(t)+O(t^{-6}),\\
  W_{11}(t)+W_{22}(t)-2W_{12}(t)&=q_r^2 x(t)+O(t^{-6}).
 \end{split}                                                        \tag{8}
\]
For precision in the second line use the symmetric real part of \(W_{12}\), equal by symmetry. A direct use of the crude pointwise error in (4) would be too large on this window.

**Proof.** The Gaussian spatial average of reflected words is a positive Gram form by (2). For example convolve two copies of a spatial Gaussian of width \(L/\sqrt2\) with a positive constant fixed by the desired normalization. Start with sums on compact spatial supports, then pass to integrals. For each fixed \(t,r\) the reflected point bounds (3) justify removing those supports. By the \(w^{-6}\) bound the stress part has diagonal entries bounded by \(Ct^{-3}\), and its Gaussian error is at most
\[
 C L^{-2}\int |z|^2(t^2+|z|^2)^{-3}d^3z \le C L^{-2}/t .
\]
This last bound alone is borderline at \(L=t^2\). We improve the window below. The diagonal error norm squared in the Gram is at most \(C L^3r^{2\alpha}\), by (3),(4). Each mixed term is at most \(C L^{3/2} r^\alpha t^{-3/2}\). The disconnected within-arm product cancels exactly. The two other pairings cost \(O(L^3r^8\log^4(1/r)t^{-12})\) using the point bound and \(t-r\ge t/2\).

**Window choice for (8).** With the displayed parameters and \(\alpha=9/10\), the four errors just bounded are \(O(t^{-6}), O(t^{-21/2}), O(t^{-27/4})\) and \(o(t^{-6})\) respectively. This proves (8), with an absolutely finite integrated error. At \(L=t^2\) the borderline estimate does not justify (8) as stated.

**PROVED | Exact comparison.** The pure spatial contrast in the second line of (8) is also the fourth cumulant of \(V_{12}\) against itself. Thus at this finite resolution the earlier one-sided comparison (PLAN:327–336) can be made two-sided. On the tail \(1/2\le q_r^2\le2\). Replacing \(K\) by \(W_{12}\) in R, allowing the constant to change, is equivalent. Indeed for \(B=d/9,N=x/6\) and \(1/2\le v\le2\),
\[
     v(B-N)\ge2(B-N)-3B/2,\qquad
     B-N\ge2v(B-N)-3B .
\]
Integrate, using \(t^4O(t^{-6})\) integrable. This respects every late endpoint, even for unbounded positive or negative means. The two-sided estimate is an analytic gain. The resulting sign condition by itself is neither a weakening nor a solution.

## 4. Integrating out a fraction tending to one of the actual Wilson links

**PROVED | Dynamical estimate.** The next argument is at the coupling of the specified run. It concerns the two terms of R, including a signed response, before taking any logarithmic mean. It also applies to the scalar arms. For comparison, the alternating-column calculation in `library/cmten-infrared-stress.md:154–231` conditions on a fixed positive density of links and contracts single-link bridges. Applying the same worst-case oscillation bound to a growing cross-section would cost \(\exp(C\beta\,\#\text{links})\). I use a different estimate, averaged over actual Wilson exteriors. The cost will be \(\exp(Cw^5)\) for spatial boxes of side comparable to \(w\) links, **without the factor \(\beta\) in the exponent**. This permits a growing cross-section at the actual logarithmic running. The bound is on the conditional covariance term. It does not assert decay of the remaining boundary covariance.

### 4.1 Precise finite statement

**Definitions.** Put \(m=1/a\), the integer inverse mesh, in the original November units. Use four even lattice sides with length at least \(m\) in links, and \(c_0\log m\le\beta\le C_0\log m\) for some fixed positive constants. The proof only needs rectangular sides satisfying the indicated fit and the pressure estimate below. The November tori fit by N/CutoffTrajectory.lean:28–39, LatticeFields.lean:49–54 and PerturbativeMatching.lean:44–53. There is no need to restrict a freely chosen period sequence to special multiples of the block size. Write
\[
 H_p(U)=1-\operatorname{ReTr}(U_p)/n
     =\tfrac12 |I-U_p|^2,\qquad |B|^2=n^{-1}\operatorname{Tr}(B^*B).
\]
The metric is bi-invariant on the compact matrix group. Take any fixed faithful unitary realization of a compact Lie group of dimension \(d_G>0\), in particular defining SU(2). Use normalized Haar, no twist, and Wilson exponent \(-\beta\sum_p H_p\).

Partition each spatial circle into integer intervals of lengths in \([w,2w]\) by absorbing the remainder, where
\[
                   w\longrightarrow\infty,\qquad w^5=o(\log m).       \tag{9}
\]
For example take \(\lfloor(\log m)^{1/6}\rfloor\) on the fine tail. Keep all spatial bonds lying in spatial partition faces, and all time bonds at sites on those faces. Call their whole history \(\mathcal S\), with exact Wilson marginal \(\pi\). A spatial bond normal to a face and entering the interior belongs to the interior box. Every plaquette uses hidden links from at most one box. Thus the remaining variables are conditionally independent *between* the spatial boxes. Within a box they form an interacting system on a time circle. The retained fraction of all links is \(O(1/w)\) by counting the sites on the three families of planes.

**PROVED.** Take bounded marks \(A,B\) supported in two time windows. Place each time bond at its lower row, including a padding row when needed. Suppose the two intervening arcs have at least \(D_1,D_2\) empty steps respectively. The following bounds hold for gauge-invariant marks, with \(D_i\ge 4\), on the fine tail. Write \(M_A=\|A\|_\infty,M_B=\|B\|_\infty\), \(n_*\) for the number of hidden boxes met by both marks. Then
\[
 \mathbb E_\pi\big|\operatorname{Cov}(A,B\mid\mathcal S)\big|
 \le C M_A M_B n_*\sum_{i=1,2}
       \left[e^{-cD_i w^3}+\exp\{-cD_i e^{-Cw^5}\}\right].            \tag{10}
\]
Here covariance is bilinear. The same estimate holds for the usual sesquilinear version. Constants may depend on the fixed representation and running bounds. One can use separate arc lengths for each shared box. At \(D_i\ge m^\eta\) for any fixed \(\eta>0\) the right side, for polynomially many boxes and polynomial-size marks, is smaller than every negative power of \(m\). At \(D_i\ge mt\) with \(t\ge1\) it beats \(e^{-Mt}\) for each fixed physical \(M\), with a prefactor going to zero faster than any power for polynomial costs in \(m,t\). The outside average of the **absolute value** is important. The estimate is not uniform over pinned links.

### 4.2 A simultaneous action tail

**PROVED.** For any set of distinct plaquettes \(E_0\),
\[
 \mathbb E\exp\left(\frac{\beta}{8}\sum_{p\in E_0}H_p\right)
                       \le \exp(C|E_0|).                            \tag{11}
\]
To see the price per site, let \(V\) be the number of sites and \(L_4\) the time side. For \(z\ge1\),
\[
 Z(z)\ge e^{-CV} z^{-d_G(3V+1)/2},\qquad
 Z(z)\le (C z^{-d_G/2})^{3V(1-1/L_4)} .
\]
For the lower bound fix a spanning tree to identity, leaving \(4V-(V-1)\) independent Haar coordinates before weighting. Successively using the unique tree path from a root determines the changes of vertex frame. Conditioning on the tree bonds, these left and right translations preserve all remaining product Haar integrals. Restrict the remaining bonds to a ball of radius \(z^{-1/2}\) around the identity. The plaquette distances are at most four times this radius. A Haar ball has measure at least \(c z^{-d_G/2}\) by local smooth coordinates and compactness for radii up to one. For the upper bound fix all time bonds except the wrap to identity along disjoint paths, by the same forest change. Drop all spatial and wrapping plaquette costs. The remaining integrals on the spatial bonds are open chains, with each step costing \(\int e^{-z|I-g|^2/2}dg\le C z^{-d_G/2}\) by the same coordinates and a strictly positive cost off a neighborhood. This proves the bounds. Thus
\[
               V^{-1}\log[Z(\beta/2)/Z(\beta)]\le C
\]
since \((1/L_4+1/V)\log\beta\) stays bounded. This proof does not need a perturbative expression for the pressure.

For a closed unit four-cube \(Q\), set \(F_Q=\exp((\beta/8)\sum_{p\subset Q}H_p)\). All four-cube translates are reflections of the same weight through coordinate site planes. Each plaquette is in four cubes. Hence the full product has mean \(Z(\beta/2)/Z(\beta)\). For clarity, for any set of cubes \(S\), put \(a=(\mathbb E\prod_{\rm all}F_Q)^{1/V}\) and maximize
\(\mathbb E\prod_{Q\in S}(F_Q/a)\) over all subsets. Reflection through any opposite pair of site planes gives an upper bound by the geometric mean for the two patterns obtained by reflecting one half onto the other. This follows by conditioning on both fixed rows as in (2), allowing bonds in the planes. Both reflected patterns of any maximizer are also maximizers. Starting with a single cube, extend a constant pattern in the first direction. Reflect across its end, copying a half that includes the constant segment, doubling its length until it covers a half, then the circle. Repeat on the resulting slab in each other direction, preserving the completed directions. Thus a constant configuration is a maximizer, and its normalized mean is one. This proves \(\mathbb E\prod_{Q\in S}F_Q\le a^{|S|}\) on all the even sizes, including those with odd half-size. Cover each requested face by one incident cube, use \(H_p\ge0\), and apply the pressure bound. This proves (11).

**Consequence.** For any \(D\) consecutive time steps in a box, let \(E_i\) be the sum of all its time plaquette costs on step \(i\) and all its spatial plaquette costs in row \(i+1\), including boundary plaquettes. There are at most \(C D w^3\) distinct plaquettes. For two copies drawn independently conditional on \(\mathcal S\), each has the original law after averaging. With superscripts for the copies, for a sufficiently large fixed \(B_0\),
\[
 \Pr\{\text{fewer than half the steps have }
       \beta(E_i^1+E_i^2)\le B_0 w^3\}\ \le 2e^{-c D w^3}.            \tag{12}
\]
Otherwise one copy has summed cost times \(\beta\) above \(B_0 D w^3/4\). Apply (11) and the exponential Markov bound to that copy, increasing \(B_0\) to dominate the cube-count constant. No independence in time or after averaging the two copies is assumed.

### 4.3 Matching the frames at a cut

**PROVED.** Consider a spatial row of one box, with two spatial connections \(U^1,U^2\) agreeing on its boundary tangential links. Let \(E\) be the sum of both spatial plaquette costs there. If \(w^2 E\) is sufficiently small, there are vertex gauges \(g^1,g^2\) identity at every boundary vertex, chosen measurably and equivariantly under interchange of copies, such that
\[
       \sum_{e\ \rm spatial}|(U^1)^{g^1}_e-(U^2)^{g^2}_e|^2
                              \le C w^2 E.                          \tag{13}
\]
There is no flatness assumption on the exterior. Keeping the gauges fixed on the entire boundary is essential.

**Proof.** Call the first spatial coordinate \(x=0,\ldots,b_1\), the other two together \(y\). Let \(P_x^a(y)\) be the ordered positive transport in copy \(a\) from \(0\) to \(x\) along this line. Write \(B_y^a=P^a_{b_1}(y)\). For any transverse bond \(e:y\to y'\), let
\[
 T_x^a(e)=P_x^a(y)U^a_{x,e}P_x^a(y')^{-1},\qquad U_0(e)=T_0^1(e)=T_0^2(e).
\]
Consecutive \(T\)'s differ in norm by \(|I-U_p^a|\) for the intervening plaquette, by unitary invariance. Denote the sum of these distances, along this strip and in both copies, by \(s_e\). In particular
\[
 |T_x^a(e)-U_0(e)|\le s_e,\qquad
 \sum_e s_e^2\le C b_1 E .
\]
With \(R_y=B_y^1(B_y^2)^{-1}\) the far boundary gives
\(R_y T_{b_1}^2(e) R_{y'}^{-1}=T_{b_1}^1(e)\).
Consequently \(|R_y-U_0(e)R_{y'}U_0(e)^{-1}|\le 2s_e\). On the transverse boundary \(R_y=I\). Sum the last inequality to one side on straight lines in the second direction. Cauchy gives
\[
 \max_y |I-R_y|^2\le Cw^2 E,\qquad
 \sum_y |I-R_y|^2\le Cw^3 E .
\]
For the sum, each strip is charged at most \(2w\) times along its own line.

Use the local Lie logarithm on a fixed conjugation- and inverse-invariant ball about the identity. Powers \(R^\theta=\exp(\theta\log R)\) are uniformly Lipschitz there for \(|\theta|\le1\), commute with conjugation, and \(|I-R^\theta|\le C|\theta|\,|I-R|\) by smoothness. A smaller ball in the matrix metric supplies all these properties (the principal matrix logarithm there is the local Lie logarithm). Define provisional gauges by
\[
  h^1_x(y)=R_y^{-x/(2b_1)}P_x^1(y),\qquad
  h^2_x(y)=R_y^{ x/(2b_1)}P_x^2(y).
\]
They coincide on **every** boundary vertex. On the far face use \(B_y^1=R_yB_y^2\). Multiply both gauges on the left by their common inverse at boundary vertices only. This sets them to identity there without changing any bond discrepancy. Exchange of copies inverts \(R_y\) and exchanges the two gauges. Use identity gauges outside the good neighborhood.

Provisional longitudinal links are \(R_y^{\pm1/(2b_1)}\). Their total squared discrepancy is at most \(C b_1^{-1}\sum_y|I-R_y|^2\). A provisional transverse link is \(R_y^\theta T_x^a(e) R_{y'}^{-\theta}\). It differs from \(U_0(e)\) by at most \(C s_e\), using conjugation equivariance and the strip bound. Summing their squared discrepancies costs \(C(b_1+1)\sum_e s_e^2\). Both totals are \(O(w^2 E)\), proving (13). Spreading the end rotation over the whole line saves a factor of \(w\) in the longitudinal estimate. \(\square\)

### 4.4 Swapping two copies inside a time circle

**PROVED.** On a step satisfying the threshold in (12), the log ratio of original and interchanged **two-copy** crossing weights in the aligned frames has absolute value at most \(C w^5\).

Here are details of the change of variables. Fix the retained history and one box. Take two independent conditional samples there. Retain their original spatial coordinates as integration variables. For each row compute the preceding pair of gauges from the spatial pair. Transform the hidden temporal links from row \(i\) to \(i+1\) by their endpoint gauges. Conditional on all spatial variables, this preserves the product Haar **reference** measure by left and right invariance. Temporal links in the retained faces are unchanged. One can now evaluate all weights, and gauge-invariant marks, on the aligned spatial links and the transformed temporal links. No Jacobian for putting the spatial links in a canonical gauge is being assumed.

A row label exchanges the two original spatial rows and the two outgoing arrays of transformed temporal links. The Haar reference is invariant under any pattern of these exchanges. By the equivariance in (13) the aligned spatial rows simply exchange. Spatial costs cancel in a comparison, and a matched temporal plaquette uses exactly one spatial link from the arrival row. At a change of row label, this link switches to its mate. Its new plaquette distance from identity is at most its old distance plus the arrival discrepancy. Thus the sum of the two changed costs on that step is at most twice their original sum plus \(C\) times the squared discrepancies summed over arrival links. In (12) the arrival rows satisfy
\[
 w^2 E\le B_0 w^5/\beta=o(1).
\]
Use (13) and nonnegativity of both action sums. Multiplying by \(\beta\) gives the stated \(C w^5\) bound. This only requires the **actual** two-copy configurations to be good on the counted steps.

**PROVED | Signs and both arcs.** Average over the \(2^{L_4}\) patterns at fixed underlying arrays with probabilities proportional to their Boltzmann weights. This leaves the weighted expectation invariant. Indeed the denominator of the orbit average is invariant under all label flips, and changes of variables in each summand give the identity, including orbits with stabilizers. Conditional on the arrays the sign weights form a zero-field Ising ring
\[
                \prod_i \exp(J_i\sigma_i\sigma_{i+1}),\qquad
       2J_i=\log(W_i^{\rm same}/W_i^{\rm cross}) .
\]
Only the sign product enters the two-copy crossing factor. There is no ferromagnetic assumption. On a good step \(1-|\tanh J_i|\ge e^{-C w^5}\). Changing representatives of the orbit only changes signs of the \(J_i\). Hence for an empty arc of length \(D\), except on the exceptional set in (12),
\[
       \left|\prod_{i\in\mathrm{arc}}\tanh J_i\right|
                      \le \exp(-cD e^{-Cw^5}).                       \tag{14}
\]

In a single box use the replica identity
\[
  2\operatorname{Cov}(A,B\mid\mathcal S)=
            \mathbb E[(A^1-A^2)(B^1-B^2)\mid\mathcal S].
\]
For several boxes first telescope their conditional product law between one shared draw and independent draws, one box at a time. The other box draws are now fixed parameters: for a shared draw use it in both marks, for an independent one use the respective fixed draw. The changing box contributes exactly its covariance and only a box met by both marks can contribute. Gauge changes supported on its interior preserve each mark. In the replica identity the difference at either window changes sign when all labels on that window are reversed, irrespective of the parameters. Its absolute value is at most twice the mark norm.

On summing out each empty arc the two endpoint factors, up to constants, are \(1+p_i\sigma_{\rm left}\sigma_{\rm right}\), \(p_i\) the corresponding product in (14). This follows by multiplying the two-by-two transfer matrices, or expanding and summing each internal sign. The remaining open windows have independent flip symmetry before these two factors. Only terms linear in a single \(p_i\) contribute to the product of the odd differences. The denominator divided by the open-window normalization is at least \(1-|p_1p_2|\). For \(|p_1|+|p_2|\le1/2\) this bounds the absolute response by \(C M_A M_B (|p_1|+|p_2|)\). Above \(1/2\) the trivial bound gives the same conclusion with a larger constant. The rule also follows for a mark using a temporal link by keeping its two endpoints inside the window. Shrinking an empty arc by one step only changes constants in (10).

Apply the triangle inequality **inside** the exterior average after orbit averaging. Average each exceptional probability by (12), and sum over the shared boxes. The replicas used in a telescoping term, marginalized over the other boxes, still have the original single-copy Wilson marginals. This proves (10). \(\square\)

**Scope of the gain.** The estimate uses positive Wilson reflection, the simultaneous plaquette cost (11), frame matching, and the actual local action under a switch. In contrast, simply bounding an entire crossing by its largest and smallest possible weights would give a guaranteed rate of order \(e^{-C\beta w^3}\) in links. At (9) that rate would be useless even across a fixed physical separation. I have not deduced a mass from (14). The two replicas have the **same** retained links. Independent complete Wilson draws do not have the common boundary transports used in (13).

### 4.5 Local predictions with no time caps

**PROVED.** For a fixed microscopic token \(A\) and fixed placement there is a bounded gauge-invariant function \(f_A\) of just the retained faces of the boxes meeting its stencil, within a collar of \(D=\lceil m^{1/2}\rceil\) steps in both time directions, satisfying
\[
 \|f_A\|_\infty\le M_A,\qquad
 \mathbb E\left|\mathbb E[A\mid\mathcal S]-f_A\right|
          \le C M_A\left(e^{-cD w^3}+\exp\{-cD e^{-Cw^5}\}\right).    \tag{15}
\]
The collar shrinks in physical units. One may enlarge the collection to a rectangular array of the boundedly many boxes around the stencil. Put \(f_A=\mathbb E[A\mid\mathcal S_{\rm local}]\) for these data, including the fixed stencil's own retained links and two spare end layers, **without** the spatial interiors of the two end rows. A gauge-invariant version exists by vertex averaging or directly by change of variables.

**Proof.** Within the local interval, condition additionally on the end spatial rows of the hidden boxes and on the exterior. By plaquette factorization the remaining law is a product of bridges. It depends on the exterior through the two end rows and the local retained links only. If \(\phi\) denotes the conditional mean with these extra data, \(\mathbb E[A\mid\mathcal S]\) is a further average of \(\phi\), and so is \(f_A\) given the local data. It suffices to bound the expectation of the absolute difference of \(\phi\) at two independent draws of the extra data given the local data. Telescope the product of bridges between these draws, one box at a time, with the other endpoint choices held fixed. Only boxes meeting the stencil matter. Each changing box has two bridges with common lateral links and generally different ends. After averaging, **each of these two bridges** with its boundaries has its correct Wilson marginal, even if the other, fixed boxes at that term came from mixed draws. This is sufficient for (12).

Apply the same row-exchange averaging with the two endpoint labels fixed. For this use there is a single odd difference of marks. Integrating the two open arcs to the endpoints gives the factors \(1+p_i\sigma\) on the near endpoints of the window (or the same factors with a fixed sign). Only the linear terms contribute and the identical denominator bound applies. The retained temporal information at the first and last layer is respected by using endpoint gauges identity there, sacrificing at most two steps. The estimate bounds the absolute difference of the *averaged marks given the two endpoints*, not the average of absolute sample differences. Sum the bounded number of terms, then use Jensen for the stated \(L^1\) bound. This proves (15).

**PROVED | Price of the actual November insertions.** Every fixed microscopic token of grade \(j\) obeys
\[
                \sup_{p,x,U}|A_{N,p,x}(U)|\le C_\epsilon m^{j+\epsilon}
                         \quad\text{eventually for each }\epsilon>0. \tag{16}
\]
Here are the inputs and the deduction. N/PerturbativeMatching/NativeLattice.lean:12–36 identifies the native family satisfying Makes. Write Y for the sibling `lean/YM` of N. Y/Extraction/LatticeFamily.lean:20–30 and Source/Construction.lean:24–61 give the literal cylinder. Y/Source/Insertion.lean:73–89 scales the inverse terminal coordinates by the inverse threshold and by \(a^{-j}\). Use the stated coordinate bound of Y/Work/D01.lean:90–125 as a cited theorem, without replaying its construction. For a fixed coefficient vector it costs \(\exp((\epsilon/2)\log m)\) uniformly in \(p\), by Y/Lattice/Scale.lean:92–108. Y/RG/History.lean:65–76,88–99 bounds the reciprocal threshold by the square root of a fixed affine function of \(\log m\), because the exponential monitor is at least one. The scaling of Y/Labels/Reference.lean:58–64 uses finitely many fixed powers of it. Finally the fixed stencil section is linear in coefficients and polynomial in entries and conjugates of unitary matrices of modulus at most one, Y/Source/Local.lean:85–108. The remaining logarithmic cost fits in \(C_\epsilon m^{\epsilon/2}\). This proves (16). One can instead take polynomial boundedness of fixed tokens as a separate input if not using this named release theorem.

**PROVED | Whole separated words.** Fix finitely many distinct physical insertion points and tokens. In any sufficiently large fixed period round the points, and predict each token separately as in (15). Then for every \(P>0\)
\[
        \left|\mathbb E\prod_j A_j-\mathbb E_\pi\prod_j f_{A_j}\right|
                          =O_P(m^{-P}).                              \tag{17}
\]
At distinct spatial points the sets of boxes become disjoint, even for equal times. Points with identical spatial location are separated along the time circle by at least a fixed physical distance. To factor their conditional moment first group by spatial point. Inside a group split off one time window against the product of the others. The latter fit in the complementary connected interval with two gaps of order \(m\) to the first. Apply (10), and repeat for the remaining points. This uses finitely many covariance estimates times products of sup norms. Finally telescope (15) and use (16). The proof also works with uniform clearances, grouping instead by connected components of overlapping spatial supports, since a finite chain of touching boxes has physical diameter tending to zero. All bounds tolerate fixed finite linear combinations.

## 5. Removing the center from the surviving local measurements

**PROVED | Second Wilson estimate.** In (17) one can use predictions depending only on links modulo the finite center, in a thin neighborhood of the retained faces. For SU(2) these can in turn be read from finitely many types of **bounded-length squared fundamental loop traces**. No new Boltzmann law for adjoint links is asserted. The law of the data remains the exact pushforward of Wilson. This is a way to attack one possible source of long memory in the boundary term.

**Setup.** Let \(K_0\) be the full cubical complex consisting of the union of the boundaries of a rectangular array of spatial boxes times the time interval of a local prediction. Here the union includes all interior partition faces. Include any necessary extra rows in that interval. It is simply connected. Indeed it contains the spatial two-skeleton in the cell structure with the boxes as three-cells, and adding the three-cells to this skeleton to fill the rectangular solid does not change the fundamental group. Subdivision and product with the time interval preserve this assertion. The complex is embedded in an unwrapped patch of the torus. Take \(h\to\infty\), \(h=o(w)\), for instance \(\lfloor\sqrt w\rfloor\). Observe the links modulo the center in a cubical neighborhood of radius \(h\) of \(K_0\), in the maximum lattice distance. Include cells meeting that neighborhood. Write \(\mathcal A\) for these data. For a gauge-invariant \(f\) depending only on \(K_0\) and any bounded \(G\) outside twice the neighborhood, one has
\[
 \left|\mathbb E[(f-\mathbb E[f\mid\mathcal A])G]\right|
   \le C\|f\|_\infty\|G\|_\infty (1+|K_0|)\exp(-c\beta h).            \tag{18}
\]
Here \(|K_0|\) counts its elementary cells. Constants need not be uniform in the group. If the center is trivial this is immediate. Otherwise let \(Z\) be that center, finite for the compact connected simple groups in question.

**Proof.** Take two copies independent given \(\mathcal A\), with the full exterior also sampled. Within the observed patch their link ratios are \(z_e\in Z\), with plaquette ratios \(b_p=(dz)_p\), in multiplicative cellular notation. The support of \(b\ne1\) consists of defect faces. At each such face
\[
               H_p(U^1)+H_p(U^2)\ge c_Z>0 .
\]
Indeed the distance of the two plaquette matrices is \(|I-b_p|\) and the minimum nonidentity central distance is positive. Connect defect faces if they belong to a common elementary three-cube. For a fixed set of \(k\) defect faces, at least one copy has cost at least \(c_Z k/2\) summed on this set. By (11) this event costs at most \(2\exp(C k-\beta c_Z k/16)\) in the two-copy law. Each copy has the correct marginal. The number of connected sets of \(k\) faces from a given root is at most \(C_1^k\), by encoding a walk around a spanning tree in this bounded-degree graph. Consequently, except at the cost on the right of (18) without the mark norms, every defect component meeting a plaquette of \(K_0\) has fewer than \(\lfloor h/20\rfloor\) faces, on the late tail. A larger component would contain a connected subset of the threshold size from that root.

On this good event each such component, extended by identity outside itself to the infinite grid, is a closed two-cochain. All faces incident to the relevant three-cubes are in the observed patch, the full curl obeys \(d b=1\), and different components cannot meet the same three-cube. The component has a primitive on edges supported in a slightly enlarged enclosing box still in the observed patch. Here is a direct justification, also for noncyclic finite abelian \(Z\). In the dual grid it is a two-cycle. It bounds a three-chain inside a rectangular dual box containing its cells since this box contracts to a point. Explicitly the cellular chain homotopy in one coordinate sends a vertex to the path from the lower endpoint and an edge to zero. Its boundary plus the homotopy of the boundary is identity minus the collapse onto the lower face. Tensor these successive collapses with the remaining coordinate chains, using the oriented boundary signs. Summing over coordinates gives the contraction, over any coefficient group. Dualizing the filling gives the desired one-cochain. The diameter is bounded by a constant times the component size (successive faces lie within a unit cube), with at most two extra layers needed for the dual cells. Choose the same linear filling rule for a fixed support and its inverse.

Multiply the first copy's edges by the product of these primitives, using \(U^2_e=z_e U^1_e\), and the second by the inverse product. At every selected defect this swaps the two plaquette matrices. All other plaquettes in either copy are unchanged. It preserves \(\mathcal A\), the exterior, and the product weight. This is an involution: the selected ratios invert, the defect supports stay fixed and the primitives invert. For the reference measure, condition on the projective links of the patch. Each lift then has uniform counting measure on its center fiber before weighting, by Haar invariance. The involution permutes the two sets of lift variables jointly. It leaves the unobserved variables alone. Thus it preserves the conditional two-copy probability, including the normalizing factors. No assumption of independence of lift signs under the posterior has been made.

After this operation the first copy relative to the old second has zero center curl on \(K_0\), and likewise with the copies reversed. A closed center one-cochain on \(K_0\) is a vertex gauge by path integration and simple connectivity. Hence \(f^1,f^2\) exchange, while \(G^1,G^2\) stay fixed. The good part of the replica covariance cancels. The bad part is bounded by twice the product of the norms times the exceptional probability. This proves (18). It would be unsafe to use this proof on a winding loop or to drop the flux condition on a noncontractible patch. \(\square\)

**PROVED | SU(2) can use only bounded local loops.** Use the adjoint action of unit quaternions on the imaginary quaternions, giving rotations with kernel \(\{\pm1\}\). The trace of this rotation is \((\operatorname{Tr}_{2}U)^2-1\): for \(U=\cos\theta+\mathbf n\sin\theta\), the axis is fixed and the transverse angle is \(2\theta\). At each vertex choose two differently oriented coordinate plaquettes with no shared links, based there. For their adjoint rotations \(R,S\), take the two skew matrices \(R-R^t,S-S^t\) and their commutator. Identify a vector \(v\) with \([v]_\times\), the matrix for \(v\times{}\cdot{}\). The three vectors form a basis almost surely. Under product Haar the two rotations are independent with continuous axes and their skew parts are nonzero almost surely. The finite Wilson law is absolutely continuous. This holds simultaneously over all vertices needed at each finite cutoff.

For skew matrices from vectors \(u,v\) the Frobenius pairing is \(2u\cdot v\), and the commutator corresponds to \(u\times v\), by the vector triple product. Observe the Gram matrices of the three vectors at each site and the matrices of their pairings across each observed edge, transporting the second triple by that edge. Expanding the skew matrices, their commutators and the traces expresses every entry by traces of adjoint closed words. Each word uses at most four plaquettes and an edge and its inverse, hence length at most 18 in fundamental links. These data determine all the projective links up to vertex rotations. For instance use Gram–Schmidt with the cross product giving positive orientation to put each basis into canonical coordinates. The transported pairings then determine the entire rotation matrix on every edge by inverting the two bases. The conditional expectation in (18) admits a version invariant under all the vertex rotations, by averaging over gauges (every vertex rotation lifts). Evaluate it in these canonical coordinates. All these operations are measurable, and the exceptional null set can be assigned zero. Extra reference plaquettes cost only fixed extra layers. This argument uses SU(2) specifically. The preceding finite-center result needs no quaternionic frame.

**PROVED | Consequence at the named scale.** Use \(f=f_{A_j}\) from (15) on each local complex and put \(a_j=\mathbb E[f_{A_j}\mid\mathcal A_j]\). By (16), (18) and telescoping, for every fixed separated word
\[
               \left|\mathbb E\prod_j A_j-\mathbb E\prod_j a_j\right|
                              =O_P(m^{-P})\quad\text{for every }P.     \tag{19}
\]
The other local predictions and their replacements lie outside the doubled neighborhood of each fixed point eventually. In fact \(w/m,D/m,h/m\to0\) and \(|K_0|\) grows at most polynomially in \(m\). Since \(\beta h/\log m\to\infty\), the error absorbs every fixed product of token costs. The full set of possible observed links over all translations of the **marks on this fixed partition** lies within \(h+O(1)\) layers of partition faces, a fraction \(O((h+1)/w)=o(1)\). It is important to keep the partition fixed while moving the marks. Rotating or translating the whole partition together with the marks would give a different assertion about the union.

The sparse functions depend on the fixed cutoff and its law. This is no scale-independent bound on their sup norms. A spatial shear has not been identified with a *linear* scalar trace insertion. The squared loop traces are scalars in color, with geometric orientations retained. In particular this argument does not supply the lower sign in (1).

## 6. Trying to remove the remaining links

**ARGUED | Test fixed before this step.** There is a possible mistake in treating (10) as infrared progress on the sign itself. One could put the two orientations on different retained sets and hope their negative overlap contracts because the sets occupy so few links. Test that proposal on two disjoint time intervals, with independent choices of the spatial partition. A strict contraction of all centered overlaps in the reflected norm would already be contradicted by a common nonzero reading reproduced from both sets. I also tried to get this test in raw probability norm. That stronger attempt has a problem with the two cuts, explained below.

### 6.1 Two strips on the time circle

**PROVED | Separation by sparse observed strips.** Put a strip of width \(D=\lceil\sqrt m\rceil\) links in each of the two blank time arcs between marks \(F\) and \(G\). Keep only the face histories of §4 in these strips, including the retained spatial links at their endpoints. Call the data \(\mathcal B\). The two spatial partitions can be different. The two components outside the strips can include arbitrary numbers of rows. Use a spare layer for each boundary of a mark. At fixed physical period,
\[
      \mathbb E\left|\operatorname{Cov}(F,G\mid\mathcal B)\right|
               \le C_P m^{-P}\|F\|_\infty\|G\|_\infty
                            \quad\text{for all }P>0.                \tag{20}
\]
This also applies to a bounded function of all spatial links on one outside cut. The estimates here use raw Wilson links in the strips, without the projective replacement of §5.

**Proof.** Draw two independent copies given \(\mathcal B\). Give each whole outside component a single exchange label, including the spatial rows at its two ends. In the interiors of the strips use independent exchange labels on the spatial boxes and rows, using (13) there. The endpoint rows use identity gauges and the labels of the adjacent outside components. Keep all the common boundary links fixed. Each unobserved temporal bond belongs to the departing row of the box or component containing its step. Equivalently, the time bonds of the first step of a strip have its initial endpoint's label. All boundary spatial costs at the strip ends are exchanged together with the corresponding outside component. The only factors depending on differing labels are the internal crossings of the strips, including their first and last steps. This follows plaquette by plaquette, since every unretained plaquette of a strip lies in one box. As before, conditional on spatial data the changes of temporal integration variables preserve Haar. The common retained-link density cancels in the orbit ratios.

Sum over each box chain with the two outside signs \(\sigma,\tau\) fixed. This gives one factor \(1+p_j\sigma\tau\) per chain, with the bound (14) using at least \(D-2\) steps on the good event. Each bad probability is bounded as in (12) because the single-copy marginals are still the original law. The outside differences in the replica formula depend only on their respective signs and change sign with them. The absolute correlation of the two signs is
\[
 \left|\tanh\!\left(\sum_j\operatorname{artanh}p_j\right)\right|
                         \le\sum_j |p_j| .
\]
This follows from the positive addition formula and the triangle inequality. Summing (12),(14) over at most \(C(\text{period}\cdot m)^3\) chains proves (20). With growing volume one must keep that count. No passage through an unbounded volume at fixed cutoff is used. Gauges are identity in the outside components, so a function on an outside cut need not be gauge invariant. \(\square\)

### 6.2 What the two sets share

**PROVED | Near equality of predictors at the reflection cuts.** Work first at fixed, sufficiently large physical period and use the even November time side \(2l\) in links. Put all marks in \(F\) strictly inside rows \(0,\ldots,l\), a fixed positive physical distance from each end. Let \(Z_0\) contain all spatial links of rows \(0,l\), and put \(p_F=\mathbb E[F\mid Z_0]\). For fixed finite sums of separated words from the actual tokens, set \(b_F=\mathbb E[F\mid\mathcal B]\). Then
\[
      \left\|p_F-\mathbb E[b_F\mid Z_0]\right\|_2
                         =O_P(m^{-P}) \qquad(P>0) .                 \tag{21}
\]
as \(m\to\infty\), whenever the two strips lie just inside the positive half near the two ends, at distances between \(D\) and \(10D\) from those ends. The same assertion holds after centering. The number 10 only leaves room for two disjoint placements.

**Proof.** Take \(G=\overline{p_F-\mathbb E[b_F\mid Z_0]}\) in (20), which is allowed since it is bounded by \(2\|F\|_\infty\) and lives on the outside cuts. The projection identity and (16) give
\[
  \|p_F-\mathbb E[b_F\mid Z_0]\|_2^2
    =\mathbb E[(F-b_F)G]=\mathbb E\operatorname{Cov}(F,G\mid\mathcal B).
\]
Use (20) with an arbitrarily high power. This proves (21). The extra projection is exactly the reflected norm since the two halves given the opposite cuts are independent mirror images. \(\square\)

**ARGUED | Failed stronger step.** For raw \(L^2\) convergence of \(b_F-p_F\), I tried conditioning on the full spatial rows \(Z_s\) at \(s,l-s\) with \(s=12D\). The strips are exterior to these cuts. Conditional independence gives \(b_F=\mathbb E[\mathbb E(F\mid Z_s)\mid\mathcal B]\), so \(\|b_F\|_2^2\le\|\mathbb E(F\mid Z_s)\|_2^2\). But these are unequal arcs. The last norm squared uses the ratio of the longer unmarked transfer kernel to the shorter one when squaring the marked kernel. It is not the reflected moment at the original period. Moving both rows forward to keep them opposite would leave one strip inside. I have no raw \(L^2\) estimate from this step.

**PROVED | What disjoint support cannot do.** For two such sparse predictions \(b_F,b'_F\) with disjoint strips, the **reflected** squared norm of their difference is smaller than every inverse power, by (21). For a centered mark with a strictly positive limiting reflected norm, their normalized reflected overlap tends to one. All assertions can be made on each fixed large period with positive limiting norm, then passed to the chosen volume limit. In particular use an unselected shear at a small fixed positive time. Its mean vanishes by symmetry in the continuum, and its reflected square is positive by the marked free limit of N/ScalingLimits.lean:94–114. For the selected table use the filtered Grams below. Thus spatial sparsity and disjointness cannot give any strict contraction of all such overlaps in the norm that enters R. This argument does not address a contraction for a specified pair of *different* orientations after subtracting a trace. That is the remaining issue.

### 6.3 A more specific sign attempt

**ARGUED | Test before use.** The data in §5 suggest trying positive association of increasing functions of squared Wilson loop traces, so as to bound a crossed response by comparing monotone pieces. I will test the hypothesis even for a single spatial plaquette on each of two distinct reflected layers, allowing the same short closed walk to be traversed twice, as in the loop algebra. Any strictly negative covariance there defeats the unrestricted sign rule at that duration. The stress contrasts themselves are not monotone, so even a positive answer would require an additional comparison.

**PROVED | Negative sign on actual finite SU(2) Wilson tori.** Use the defining representation. Fix any \(\beta>0\), any even time length \(2l\), and positions \(\pm j\), \(0<j<l\), on the same spatial plaquette of a nondegenerate spatial torus. Take \(z=(\operatorname{Tr}_2 U_p)^2\in[0,4]\). At all sufficiently small \(\varepsilon>0\), depending on this finite system and separation,
\[
 \operatorname{Cov}\left({\bf1}_{z_{-j}>\varepsilon},\
         {\bf1}_{(\operatorname{Tr}_2(U_{p,j}^2))^2\ge(2-\varepsilon)^2}\right)<0 .
                                                                         \tag{22}
\]
Both events increase in their respective squared trace coordinate. The plaquette and its double traversal have lengths four and eight. The negativity persists as an existence statement for a threshold at arbitrarily large finite separations on the November tori. There is no uniform threshold in this proof.

**Proof.** The double traversal gives \((z-2)^2\). For \(0<\varepsilon<2\) the second indicator is \(L_\varepsilon+H_\varepsilon\), where \(L_\varepsilon={\bf1}_{z\le\varepsilon}\) and \(H_\varepsilon={\bf1}_{z\ge4-\varepsilon}\). The first is \(1-L_\varepsilon\). Let \(dx\) denote product Haar on spatial links. As measures on that row,
\[
  \varepsilon^{-1/2}L_\varepsilon\,dx\ \longrightarrow\ \nu,\qquad
  \varepsilon^{-1/2}H_\varepsilon\,dx\ \longrightarrow\ 0
\]
weakly, where \(\nu\ne0\) is a finite gauge-invariant measure supported on \(z=0\). Indeed for fixed other links use the plaquette itself instead of one link by Haar invariance. In SU(2) its real quaternion coordinate \(s\) has density proportional to \(\sqrt{1-s^2}\) on \([-1,1]\), by slicing the round three-sphere. Its imaginary direction is uniform on the two-sphere and \(z=4s^2\). Integrate a continuous test in these coordinates. The central interval has length \(\sqrt\varepsilon\), while the two end caps have total measure \(O(\varepsilon^{3/2})\). All changes of variables are continuous and preserve the remaining product measure.

Let \(T\) be the symmetric Wilson row transfer, with irrelevant common constants suppressed. On the space of continuous gauge-invariant functions it acts as
\[
               T=D_s\,C\,D_s,\qquad
       C(x,y)=\prod_e e^{\beta x_e\cdot y_e},
\]
where \(D_s\) is multiplication by the strictly positive spatial half-weight and \(x_e,y_e\) are unit quaternions. Indeed integrating temporal links gauges the second row, inserting the vertex-gauge averaging projection commuting with \(C,D_s\). In kernel formulas below \(T\) includes that projection. It has a strictly positive continuous symmetric kernel. Every power \(T^k\), \(k\ge1\), has uniformly dense range on continuous gauge-invariant functions. To prove this for \(k=1\), a nonzero invariant finite signed or complex measure annihilating the range would have zero kernel quadratic form. Multiplication by \(D_s\) preserves invariance and nonvanishing. The product exponential expansion gives a positive coefficient times a squared moment for each coordinate monomial, by absolute uniform convergence. Vanishing of all moments is impossible by polynomial density. A separating functional on the invariant space can always be represented by such an invariant measure by extension and gauge averaging. This proves density by duality. A bounded operator with dense range has dense range for all its positive powers, by successive approximation.

Given the two opposite rows \(x,y\), the conditional mean of the rescaled low indicator converges uniformly to
\[
        h(x,y)=\frac{\int T^j(x,u)T^{l-j}(u,y)\,d\nu(u)}
                         {T^l(x,y)} .
\]
The denominator has a positive minimum on the finite compact product, and the family of continuous numerator tests is compact in uniform norm. The corresponding high mean converges uniformly to zero. The limiting \(h\) is not constant. Otherwise \(T^j(\nu-\lambda\,dx)T^{l-j}\) would vanish as a kernel. Integrating against invariant continuous end tests and using density in both slots says \(\nu-\lambda\,dx\) annihilates all products of invariant continuous functions, hence all invariant functions. Invariance then makes the measures identical, impossible by the support of \(\nu\). The cut law has a strictly positive continuous density proportional to \(T^l(x,y)^2\). Conditional independence of the two halves and reflection give the covariance in (22) divided by \(\varepsilon\) tending to \(-\operatorname{Var}(h)<0\). This proves (22). \(\square\)

**Scope.** The two mark coordinates can be included in the loop observations of §5 at constant extra range. Thus even on the actual Wilson law one cannot equip all those coordinates with unrestricted positive association. This refutes that sign principle only. It does not test a narrower cone excluding repeated walks, a fixed continuum observable, or the R sign itself. In particular one cannot send \(\varepsilon\) through the ordered limits as if a uniform violation were proved.

## 7. The first unpaid estimate in a positive Wilson experiment

**PROVED | Construct the experiment.** Here is one way to pose the residual without a signed integrand, without a guessed exponent, and with a bounded score. It uses the boundary comparison of §6. It also specifies exactly what the positive results do for the selected character. Fix the witness in §1. Set
\[
             s_T=M_T(x+d/3),\qquad g_T=M_T(d/3).
\]
For each fixed \(T>1\), the following prescriptions yield ordinary finite Wilson probability spaces and vectors \(v=(v_1,v_2,v_3)\) on their two reflection cuts. They may be complex. In an auxiliary finite quadrature let the symbol \(\int_*\) include the positive quadrature weights as well as probability on the cuts. Then
\[
  \int_*\sum_i|v_i|^2\ \longrightarrow\ s_T,\qquad
  \int_*\frac{|\sum_i v_i|^2}{3}\ \longrightarrow\ g_T.               \tag{23}
\]

1. At time \(t/2\) in the positive half prepare a spatial smear of \(Y_i\) with the same window for all three \(i\). For a Gaussian spatial reading of width \(L\), let \(\varphi\) be the spatial probability Gaussian with variance \(L^2/2\) per coordinate. Use the multiplier \(((2\pi)^{-3}(2\pi L^2)^{3/2})^{1/2}\) times \(\varphi\). Its autocorrelation is the weight in the question. Use compact truncations and finite quadratures first. Keep all subwords separated. The negative side of the Gram is supplied by reflection. The \(Y_i\) have zero means in the selected phase by rotations.
2. Multiply each such word on the positive side by the same remote train \(P_{n'}\) of §2. Take \(\int |P|^2d\mu=1\). There is a sequence of such polynomials with \(|P|^2d\mu\) converging weakly to the unit mass at the selected character. Indeed take continuous nonnegative bumps in shrinking neighborhoods, normalize their squares using full support, approximate uniformly by the indicated algebra and renormalize. This works also for an atom or a character of zero individual probability. At each finite stage use the actual token representatives, adjoints, translations and finite law. Denote the resulting positive-side marks by \(F_i\). No complex polynomial is used as a change of probability on the original configurations.
3. In the finite problem set \(v_i=\mathbb E[b_{F_i}\mid Z_0]\) using (21). The spatial partitions and strip offsets may differ across \(i\). Thus the scalar products in (23) are genuine overlaps of projections of sparse functions. For fixed \(t,L\), finite quadrature, polynomial and train spacing, take the mesh limit at a sufficiently large fixed period, then the chosen period limit. By (16),(21) replacing \(v_i\) by \(\mathbb E[F_i\mid Z_0]\) costs less than any power on the mesh tail even in these products. Opposite-cut factorization identifies the latter products with the unselected reflected moments. The alternative (19) also works for these separated moments, replacing each token separately including the remote words. One need not apply (18) to a strip winding around space.
4. Now increase the train spacing, then concentrate \(|P|^2d\mu\) as in step 2, with a common filter on both sides. This gives the desired selected Gram at every fixed quadrature. Then remove spatial discretization and truncation, and finally take \(L\to\infty\). Use positive time quadrature with weights for \(t^4dt/\log T\) converging to the integral of the resulting continuous readings on \([1,T]\). Equivalently take a finite time list first and make the preceding limits inner for the whole list. All passages involve separated readings and the bounds of §1. No correlated choice of the volume with a divergent physical separation has been assumed. In this order the diagonal sum is \(x+d/3\), while the all-ones quadratic form is \(d\). This proves (23).

**PROVED | The exact issue.** Size-bias the cut and time experiment by \(S=\sum_i|v_i|^2\), normalizing by \(\int_* S\), and measure
\[
       R_{\rm cut}=\frac{|v_1+v_2+v_3|^2}{3S}\in[0,1]
                   \quad (0\text{ on }S=0).
\]
Write \(\mathbb P_{*,S}\) for this probability. For any \(T\) with \(s_T>0\) the denominator is positive eventually. The probability of an event at a sharp threshold need not converge. Use successive lower limits in precisely the order of (23), denoted \(\underline{\lim}_*\). The first estimate I cannot prove is
\[
 \boxed{\begin{gathered}
 \exists\,\delta\in(0,1)\ \ \forall\,\epsilon>0\ \ \exists\,T_0>1\
 \ \forall\,T\ge T_0,\quad s_T\ge\epsilon\ \Longrightarrow\\
         \underline{\lim}_*\ \mathbb P_{*,S}
              \{R_{\rm cut}\ge\delta\}\ \ge\delta .
 \end{gathered}}                                                     \tag{24}
\]
The same \(\delta\) must work however small the activity floor \(\epsilon\) is. The time sampled here belongs to the whole prefix. The statement asks whether on a fixed positive share of squared diagonal response, the three forecasts avoid nearly complete cancellation. The masks can be fixed in advance. The equivalence below works for any of the indicated choices. The pointwise score is a function of the cut predictions, not of the raw squares of coincident point fields.

**Both directions.** R at a given \(c\) says exactly
\[
         \liminf_{T\to\infty}(g_T-\kappa s_T)\ge0,\qquad
                         \kappa=(3+18c)^{-1}.
\]
Indeed \(M_T(K+cd)=((3+18c)g_T-s_T)/6\). On \(s_T\ge\epsilon\), all sufficiently late ratios \(g_T/s_T\) are then at least \(\kappa/2\). This ratio is the iterated limiting mean of the score. For a variable in \([0,1]\), its mean is at most \(\delta+\Pr\{R_{\rm cut}\ge\delta\}\). Thus \(\delta=\kappa/4\) works. Conversely (24) gives \(g_T/s_T\ge\delta^2\) on those endpoints by the reverse elementary bound. With \(\kappa=\min(1/3,\delta^2)\), on the other endpoints the deficit is at most \(\kappa\epsilon\). Send \(\epsilon\) to zero. This gives R with \(c=(\kappa^{-1}-3)/18\). Neither direction loses a late subsequence. It would be stronger to demand a positive probability for every arbitrarily small nonzero response at each \(T\), or to require a comparison at every individual time.

**ARGUED | Failure after the alternatives.** The switch estimate pays for paths avoiding the retained links, including the two directions around the torus. The center estimate permits local readings to forget the choice of lift. The sparse strip estimate even permits a different partition per orientation. None bounds the relative size of the sum in (24). The exact error in a proposed independence argument is to replace a covariance of the conditional means by the covariance conditional on the data. The two are different summands. Equation (21) gives a test against that mistake for the reflected norm itself. A sign rule on the full squared-trace algebra fails (22), and an estimate from the positive three-by-three Gram alone fails §1. A trace-free direction can have arbitrarily large Gram norm while its sum is zero. A bound specific to the *surviving*, orientation-dependent Wilson response is needed. I do not know how to derive (24), even with a single common partition. Nor have I found an actual witness violating it. This is the stop in the proof. I claim no strict weakening on the Wilson class and no movement of a coupling endpoint.

## 8. Controls and scope

**PROVED | Free Maxwell.** For one color, write \(R^2=1+|y|^2,\ n=(y,1)/R,\ S=I-2nn^t\) here only. The double curl of N/FreeFields.lean:58–75 at \((y,1)\) gives the two-form matrix \((\wedge^2 S)/(\pi^2 R^4)\). Differentiating the scalar kernel gives the Hessian proportional to \(-2I+8nn^t\), and the fourth powers of \(n\) cancel in the two-by-two minors. The shear on the face \(ij\) has coefficient \(A_{ii}+A_{jj}\) with \(A=\operatorname{diag}(-1,1,0,0)\). It is the induced infinitesimal action \(L_A\) on two-forms. Wick contraction gives twice the trace of \(L_A L_{SAS}\) divided by \(\pi^4 R^8\). Only diagonal entries of the second factor contribute, and the sum of the incident coefficients at axis \(i\) is \(2A_{ii}\). Thus
\[
 C_X(y,1)=\frac4{\pi^4 R^8}
       [2-4(n_1^2+n_2^2)+4(n_1^2-n_2^2)^2].
\]
Normalize \(R^{-8}d^3y\) to a probability. Integrating \(\partial_i(y_i R^{-8})\) gives \(\mathbb E n_i^2=1/8\), then \(\partial_i(y_i y_j^2R^{-10})\) gives \(\mathbb E n_i^2 n_j^2=(1+2{\bf1}_{i=j})/80\), with both fluxes vanishing at infinity. The bracket averages to \(6/5\). Hence \(x(t)=c_Xt^{-5}\), \(c_X>0\), by scaling. The trace vanishes identically. R fails for every allowance and its cut score would be zero at positive activity. Substituting zero for the scalar arms in (4) would violate its single-pair input. Maxwell has no such anomaly normalization. This recalculates the sign test of PLAN:414–458. The negative short-distance behavior in the matched theory reported there is compatible with R, since an interval bounded away from zero costs only a finite numerator.

**PROVED with the indicated premises | Weak four-dimensional U(1).** The plaquette estimate and box switching, §§4.1–4.4 and (20), work for compact U(1) too under the named size and running conditions. At fixed positive coupling one can also use the direct crossing bound \(e^{-C\beta w^3}\) with \(w^3=o(\log m)\), since every plaquette cost is bounded and no good-step argument is needed. Full-center removal by (18) fails for a continuum of possible lift differences, where there is no positive minimum central distance. If a four-dimensional infrared reading has \(t^5x(t)\to a>0,\ t^5d(t)\to0\), logarithmic averaging forces \(M_T(K+cd)\to-a/6\) for every finite \(c\). This is the adverse direction. I have not proved those asymptotics for the compact model. The simple-color argument in the angular matching does not automatically cover its invariant linear curvature.

**PROVED with the indicated premises | Five-dimensional SU(2).** A spatial box now has four coordinates. The same strip comparison along one coordinate and the straight path to a transverse side still cost \(Cw^2 E\). The good-step energy now counts \(O(w^4)\) plaquettes. To see the pressure input, replace \(3V+1\) by \(4V+1\), and \(3V(1-1/L_4)\) by \(4V(1-1/L_{\rm time})\). Each face belongs to eight unit cubes, so use \(\beta/16\) in (11). The analogous cost exponent is \(Cw^6\), with \(w^6=o(\log m)\) at logarithmic running, or use \(C\beta w^4\) directly at fixed coupling. Thus the interior argument does not discriminate weak 5D. A homogeneous degree \(-10\) two-point reading with an integrable spatial section scales as \(t^{-6}\) after four spatial integrations. The four-dimensional weight in the question would miss even a nonzero such coefficient. There is a different rest little group, different trace contraction and no supplied November four-dimensional matching on this vacuum. No claim of a measured 5D exponent is needed.

**PROVED and CITED | Coexistence.** The balanced two-stiffness weights in `library/next-plan-astra63.md:431–440` are a particularly close control. For fixed \(\kappa>1\), normalize their value at \(H=0\) to one and write their negative log as \(V(H)\). Then \(b\le V'(H)\le\kappa b\) and \(y/\kappa\le b\le y\), uniformly in the fugacity. At \(y\asymp\log m\), (11) follows again with \(b/8\) in place of \(\beta/8\), as the numerator is bounded using Wilson \(b/2\) and the denominator below using Wilson \(\kappa b\). Site reflection factorization is unchanged. The swap price uses the upper slope \(\kappa b\), while (12) uses \(b\), costing a fixed \(\kappa\). The defect switch interchanges whole plaquettes and so also works here. Hence neither small conditional error nor center removal excludes a macroscopic phase variable. For the narrow well and the projected odd-polynomial variant see `library/gap-select-astra62.md:194–198,233–265`. The uniform two-slope comparison just used is not a consequence of the specified slope at one endpoint or of matching finitely many character coefficients. I do not transfer the running-torus estimate to those varied laws without its hypotheses.

For **any** two coexisting components with different means of a real mark \(F\), mixture covariance equals the weighted within-component covariance plus \(\lambda(1-\lambda)(\langle F\rangle_1-\langle F\rangle_2)^2\) at every translate. This follows by expanding the mixture mean. If it occurs for the trace, its extra term diverges like \(L^3\) under the Gaussian projection. If both stress readings happen to agree, a distinct phase can still be detected by a different word. Such a mixture is not the selected character, by the separated-word condition and the train selection in §§2,7. I do not assume a stress anomaly, a November character space or a continuum limit for the comparison weights.

**PROVED | Hidden spectator.** Tensor a gapped measured factor with a gapless factor and use only \(J\otimes1\). All measured connected readings are unchanged. Commutators of its charges with \(1\otimes B\) vanish, which fails the full action whenever \(B\) transforms nontrivially. Omitting the spectator fields from the generating algebra instead loses cyclicity on the larger space. A full stress for a decoupled Maxwell spectator adds the Maxwell signal, including its negative crossed coefficient. This distinguishes R from the additional charge premise.

**PROVED as a scope check | Slabs and G3.** A fixed positive physical width still fits the growing microscopic boxes eventually. The proof needs the lengths to fit the partition, and for its elementary pressure estimate the time circumference must control \(\log\beta\). For fixed physical time circumference there are no arbitrarily late separations without wrap. With a fixed physical spatial circumference, the four-dimensional infinite-space rotation and Gaussian rest reading no longer follow. A fixed number of links in one spatial direction does not even fit (9). None of these cases sets a lower or upper physical box size in the requested infinite-space experiment.

**ARGUED | G2.** Equation (10) bounds a conditional error, with an outer average over true Wilson boundaries. It gives no full finite-box seed, no uniform covariance decay, no bound on the number of low states, no heat-trace threshold and no trace budget. Equation (24) is signed information expressed as a positive fraction with a common time and cut law. Its equivalence to R does not entail any of those extra requests. In particular the arbitrary scalar test in §1 passes it with a nonzero trace mean. The distinction is at the level of this implication, without asserting independence of all possible Wilson theorems.

## 9. Exact checks and handoff

**CHECKED by the Lean 4.36.0 kernel on the specified machine.** Work is under `ym4d-R-2516/`. I used `~/.elan/bin/lean -j1 -M 4000 <file>` there with the local toolchain pin and the serial preflight in `run.zsh`. The four preflights recorded 67, 68, 66 and 67 percent free respectively and no other Lean or Lake in the user process check. All four jobs succeeded. The following are the verbatim `#print axioms` outputs, one per theorem. There is no compiled decision evaluator or admitted theorem. These checks cover finite algebra only. In particular the kernel did not check the Wilson estimates, fusion, reflection, phase selection, the measure limits, the failure of association as a probability statement, or the mass-gap implication.

* `Controls.lean` checks the rest-matrix coefficients, example signs, allowance and free shear multiplicity.
* `Estimates.lean` checks the exponent margins and window, endpoint multipliers, plaquette multiplicity, link counts, box powers, sign-chain elimination and two-arc identities.
* `Geometry.lean` checks the double-traversal and threshold algebra, quaternion character, skew commutator and inner product, length bound, complement and orientation coefficients.
* `Readings.lean` checks the time-axis curl, norms and incidence, free angular polynomial and rational average, the score identity, its upper and threshold margins, and dimension powers. Polynomial checks over integers are coefficient identities. For the complex sum-of-squares inequality apply the real identity to real and imaginary parts. None of the analytic integrations is replaced by a finite example.

**controls.log**

~~~text
'Crossed.sum_and_shear' depends on axioms: [propext, Classical.choice, Quot.sound]
'Crossed.signs' does not depend on any axioms
'Crossed.allowance' depends on axioms: [propext, Quot.sound]
'Crossed.shear_nonzero' does not depend on any axioms
~~~

**powers.log**

~~~text
'Estimates.nested' depends on axioms: [propext, Classical.choice, Quot.sound]
'Estimates.root_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Estimates.example_parameters' does not depend on any axioms
'Estimates.window' does not depend on any axioms
'Estimates.comparison' does not depend on any axioms
'Estimates.face_multiplicity' does not depend on any axioms
'Estimates.counts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Estimates.box_powers' depends on axioms: [propext]
'Estimates.eliminate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Estimates.cycle' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**geometry.log**

~~~text
'Geometry.threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
'Geometry.traces' depends on axioms: [propext, Classical.choice, Quot.sound]
'Geometry.adjoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'Geometry.cross_commutator' depends on axioms: [propext, Classical.choice, Quot.sound]
'Geometry.pairing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Geometry.lengths' does not depend on any axioms
'Geometry.complements' depends on axioms: [propext, Classical.choice, Quot.sound]
'Geometry.eigen' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**readings.log**

~~~text
'Readings.at_time' depends on axioms: [propext, Classical.choice, Quot.sound]
'Readings.face_norms' depends on axioms: [propext, Classical.choice, Quot.sound]
'Readings.face_incidence' depends on axioms: [propext, Classical.choice, Quot.sound]
'Readings.angular' depends on axioms: [propext, Classical.choice, Quot.sound]
'Readings.angular_average' does not depend on any axioms
'Readings.cut' depends on axioms: [propext, Classical.choice, Quot.sound]
'Readings.norm_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Readings.event_margin' depends on axioms: [propext, Quot.sound]
'Readings.dimension_counts' does not depend on any axioms
~~~

**CHECKED by Codex | Record.** The report is `astra-R.md`. The scratch folder contains the four Lean files, four preflights and four logs above, the toolchain file, launch script, checkpoint, and `verify.py` for matching the 31 theorem names to their receipts and checking the report structure. Its final output is `verification.log`. The inputs are the staged lane at dc30c3a47 and the November definitions identified above. I used the staged outside thread for context, in particular `_astra-thread/research/mass-gap/ym4d-20261215/parts/detect.md:104–123` for the distinction between a shear test and its missing upper bound. I skipped construction verification and replay as requested. No numerical simulation, external fetch, second-model verification of this return, purchase, account, post, change to the record, commit or push. Nothing here changes the recorded bare or effective-action bounds.

RESULT: PROVED in writing the equal-arm norm and integrable errors (4),(8) under the stated inputs, the Wilson conditional estimates (10),(15),(18),(20) and the sparse reconstruction (19),(21) with the stated token bound, and failure of unrestricted increasing squared-loop association (22) on finite SU(2). The raw prediction-norm argument failed at unequal arcs. The interior and center estimates leave the covariance of the boundary predictions. The first unproved step is the uniform positive share (24) for the selected Wilson vacuum at all late physical endpoints, equivalent in both directions to R. No proof or refutation of R, trace budget or Yang–Mills mass gap.
