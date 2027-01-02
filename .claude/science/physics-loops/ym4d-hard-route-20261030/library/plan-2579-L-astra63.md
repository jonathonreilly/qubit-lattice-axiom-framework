# 2581 · The two trace sources in the selected Wilson vacuum

**ARGUED · Expert prompt. My reconstruction in the spirit of Arthur Jaffe**

> Use spectral projection on the full physical translation space. Extract a lower bound that survives destructive interference and both ends of the ordered integral. A direct proof of a spectral gap would win outright. A short-distance coefficient loses its size under rescaling, a block can be cancelled, and an unspecified infrared fixed point would beg the question. First break the argument on a photon. Then find the property of the pure Wilson state that changes that computation.

**ARGUED · Formulation and resources.** No owner action needed. Keep the Clay goal with the identification requirements in PLAN 15–27. The short version needs that identification and a common vacuum. I see no reason to change the group for the present step. There is an asymmetry in the question. Even a failure of L for *one* common choice would exhibit a gapless physical vacuum. Success on that choice would still need U or a direct gap. The useful question for a lower estimate is which part of the pair, after summing signed amplitudes, supplies a non-summable squared norm at small timelike mass. I keep the stated L and test this question on the same data.

**CITED · Scope.** PLAN and 0 mean the staged LANE/library/next-plan-2579-astra63.md and next-plan-2579-astra63-check.md respectively. LANE is .claude/science/physics-loops/ym4d-hard-route-20261030. N is _releases/OpenAI-YM-20261104/lean/YangMills. Imports only as in 0:492–505. All new proofs concerning the run are conditional on those inputs, with no base replay. This is the second ordinary lower round, PLAN 183–191.

**ARGUED · First test, criterion stated in advance.** Reject a mechanism if it implies a positive late L cost for free Maxwell or for a photon tensor a massive sector with the total implementing stress. In particular test the outgoing projection *after* inserting the trace twice. A distinction has to survive the zero of that projection.

**ARGUED · Verdict after the calculations.** L is open. The lower bound is (22), strengthened by (30), with the entire missed sum in (23). The first unexcluded case is soft shear with a rapidly vanishing scalar spectrum. In particular (12) would imply \(A_j=O(t^{-2})\) even for the complete nearly null experiment. This is a conditional estimate, not evidence that (12) holds. The local Wilson calculation gives both signs at the scale \(\beta^{-2}\) in (26). The missing quantity is the size of a *connected*, filtered response of the selected vacuum. The proofs below await the independent check.

## 1. Photon, witness and target

**CHECKED by Claude Opus 5.6, 0:298–306, PLAN:204–208. PROVED application.** With back-to-back photons on the third axis linearly polarized on the first, the electric product in direction one and magnetic product in direction two have opposite signs. Subtraction in the shear adds them. The nonzero shear persists on an open set, and scaling gives constant \(S_j>0\). The Maxwell trace is zero already in \(X\). With a decoupled photon tensor a massive sector, the centered trace pair leaves the photon vacuum unchanged. Its remaining vacuum component is removed by \(\chi\), and every other output has energy bounded below independently of \(j\). On the support of \(\chi(tP)\) energy is at most \(C/t\), so eventually \(B_{j,\epsilon}=0\) for every \(\epsilon\). Taking \(\delta\) below the photon shear disproves L on these controls. Weak U(1) has this verdict **conditional** on that behavior. A hidden translating tensor factor omitted from the stress violates N/VacuumReconstruction.lean:50–87 by commuting with the charge despite a nonzero translation derivative. If included it must face the same response test. Two coexisting characters cannot supply different sides of a single inequality at the selected character.

**CITED hypotheses and choices.** Take the defining SU(2) run of N/WilsonProof/PublishedLattice.lean:11–22, the matching of N/WilsonProof/Construction.lean:26–103, the refinement for periods \(n+1\) in N/PerturbativeMatching.lean:17–53 and the selected theory with its given continuation, implementing stress and adjoints in N/VacuumReconstruction.lean:35–147. Use the full Wilson law and order of limits of PLAN:27. No proof about the mixture is substituted for one about this character. Use exactly PLAN:31–54, signature \(+---\), centered trace, \(g=n_1^2-n_2^2\), the indicated boost, spatial integration first and no added contact. For specificity take \(\chi\) on future timelike vectors to be the product of smooth steps in \(\sqrt{q^2}\) (up on \([1/3,1/2]\), down on \([1,3/2]\)) and in \(|\mathbf q|\) (down on \([1,3/2]\)), zero elsewhere. Use affine rescalings of the step \(a(x)/(a(x)+a(1-x))\), \(a(x)=\exp(-1/x)\) for \(x>0\), zero otherwise. Use \(f\) proportional to \(a(w-5/4)a(7/4-w)\) with integral one. Fix arbitrary \(t_*>0\), use it as unit of length and write \(t=2^j\). Constants may depend on this unit and all the fixed data.

**CITED and PROVED.** Write \(b_j=\liminf_{\epsilon\downarrow0}\|B_{j,\epsilon}\|\) so \(\sqrt{A_j}=\min(\sqrt{S_j},b_j)\), including \(b_j=\infty\). For every \(\delta>0\) we seek a positive constant and a finite start index depending also on \(\delta\) for (L) on *all* later \(S_j\ge\delta\). Failure on this choice would require a fixed \(\delta\) and arbitrarily late such shells with ratio \((1+j)A_j/\log(1+S_j)\) tending to zero, hence a gapless selected SU(2) vacuum since a gap makes the cutoff empty eventually. Failure of the existential version would require excluding every eligible choice. For sufficiency with exceptions I use the checked (W) and 0:106–110, not any pointwise positive lower bound on \(S_j\).

## 2. How much stress can be certified with a sign?

**PROVED below.** Here is an improvement on the radii of relative calibration. There is a finite \(M\ge0\) such that, for \(h\) sufficiently small, \(\ell_h=\log(1/h)\),
\[
 \left\|\frac{t^2\ell_h^2}{c_0m_2(\epsilon)h^2} B_{j,\epsilon}^{<h}-Z_j\right\|
 \le o_h(1)\sqrt{S_j}+C t h^2(1+\ell_h)^M.                       \tag{1}
\]
This holds for \(t\ge1\), uniformly in \(0<\epsilon<1/4\), with the same \(c_0>0\) and \(m_2(\epsilon)=\int(1+\epsilon w)^2 f(w)\,dw\) as PLAN:335–360. In particular \(h=t^{-1/2}(1+j)^{-D}\) works on sufficiently late \(S_j\ge\delta>0\) for any \(2D>M\). The real part of the component along \(Z_j\) is then positive after the signed angular integration. No sign is asserted at larger radii. There are two gains. One uses the actual field content through degree five. The other transports the **error tensor** to the same masses at bounded energy.

### 2.1 The field content in the angular difference

**PROVED.** Use \(U_r\) of PLAN:257–262. For any fixed \(b<\infty\) there is a common scalar \(Q(r)\to a_0=2/\pi^2\) such that uniformly in directions, with the null equators omitted,
\[
 \|P_b\{ r^4\ell_r^2(U_r(u)-U_r(u'))-
   Q(r)(J_{uu}-J_{u'u'})(0)\Omega\}\|\le C_b r^2(1+\ell_r)^M.        \tag{2}
\]
Only a measurable choice is needed. We prove the order of the error anew. In this proof let \(\mathcal V_d\) denote the physical label space through grade \(d\). It is nested and finite dimensional with injective presentation by N/VacuumReconstruction.lean:14–31, N/CorrelationHierarchy.lean:24–52,117–134 and N/PerturbativeMatching/Measurement.lean:40–50. Choose the Ward action witnessing frame equivariance in the latter file, lines 21–34. It respects the inclusions. Indeed separated exterior correlations in the selected phase separate each \(\mathcal V_d\). Choose finitely many separating free probes by N/FreeFields.lean:99–110, using finite dimensionality. The same full-rank minor in frames at one sufficiently small fixed scale is nonzero by N/ScalingLimits.lean:87–121. Freeze this scale. Rotating both presentations with arbitrary such exterior tests gives identical readings by multilinearity, covariance and equality of labels. This also identifies the stress action at grade five. We use N/StressTensor.lean:57–82.

For an orthogonal coordinate pair \(e_1,e_2\) take the difference of the two configurations with points at \(\pm r e_i/2\), normalized by \(r^4\ell_r^2\). Use the OPE through five at zero. Its output \(D_5\in\mathcal V_5\), tested on fixed separated probes, represents the difference with error \(O(r^2(1+\ell_r)^M)\) by N/PhysicalOPE/SingleCluster.lean:14–27. A new finite \(M\) can be used each time. For every independent axis reversal, the interchange of axes 1 and 2 and the interchange of the two remaining axes, \(D_5\) transforms to this accuracy respectively with signs \(+,-,+\). Indeed the *pair* so transforms by covariance, permutation and scalarity. Test before and after rotation on the fixed detecting words and use their bounded left inverse. Averaging over this signed subgroup with the character just specified projects onto the exact symmetry space with that same error. This proof does not use covariance of individual coefficients.

That symmetry space is one-dimensional. To see this, take one frame at grade five sufficiently far in the signed-axes regime, using N/PerturbativeMatching/Measurement.lean:29–34 and the definition in lean/FormalConversion.lean:28–36 relative to the November release. In the free polynomial model of N/FreeFields.lean:20–56,99–107, inversion kills weight five and every other odd weight since an order-\(j\) jet acquires \((-1)^j\). There is no invariant single jet. Its color part would be an invariant linear form in the adjoint, which vanishes on brackets and hence on the simple algebra. The shell conditions are colorwise. Constants are killed by antisymmetry. The only possibility is quadratic in undifferentiated curvature. Independent sign flips require both two-form entries to have the same unordered index pair. For each such pair the invariant symmetric color form is a multiple of the metric. Indeed its real and imaginary symmetric parts have invariant eigenspaces, hence ideals, so each is scalar. This uses connected simple color. These arguments apply to the polynomial coordinates since real shell coordinates vary freely, and equality there is polynomial equality. Interchanging 1 and 2 kills the edges fixed as unordered pairs. The remaining coefficients are equal on the edges from 1 to the other two axes and their negatives on the edges from 2. Thus the line is spanned in the interacting theory by \(J_{11}-J_{22}\). This tensor has the required symmetries and is nonzero by the stress scaling limit, N/ScalingLimits.lean:108–114 and N/FreeFields.lean:90–96 (one can turn on curvature in a single plane containing 1 and excluding 2).

Transporting the test to any orthogonal pair gives the same scalar \(Q(r)\) times \(J_{uu}-J_{u'u'}\), to the same accuracy in fixed coordinates. This follows by rotating the detecting tests, using the compact-orbit version of the remainder in SingleCluster and expanding rotated labels in finite bases. A common perpendicular then treats arbitrary differences. The coefficient can be made continuous for positive small \(r\) by reading the normalized coordinate difference against a fixed detecting test nonzero on \(J_{11}-J_{22}\) and dividing by that reading of the stress. This changes the approximation only within its error. Nothing requires that this choice be real.

### 2.2 From grade estimates to a band estimate

**PROVED.** We give details to avoid losing a small power in (2). Use the ket OPE through grade eight instead of five. For a single direction let \(C_8(r,u)\) be this output after the same normalization. The extra three grades together cost \(O(r^2(1+\ell_r)^M)\) in fixed coordinates by SingleCluster. I claim
\[
 \|P_b(r^4\ell_r^2 U_r(u)-C_8(r,u)(0)\Omega)\|=O_b(r^2).              \tag{3}
\]
The unit is retained here. For any fixed label the one-point vector on a band is defined by first giving it positive heat and then undoing that heat on the band. To justify use of additional labels, the doubled joint Schwartz norm is continuous by N/VacuumReconstruction.lean:89–136 and the adjoint rule N/Wightman.lean:85–99,238–242. Product tests extend by density to joint tests by this norm. Translating a suffix gives forward support for its total frequency by N/Wightman.lean:219–236,245–265. On compact frequencies the ordered imaginary-time multiplier is the exponential of minus the sum of the ordered time gaps times suffix energies, by the Cauchy–Riemann equation along the height ray with its distributional boundary. More explicitly one cancels this multiplier on compact tests before going to the boundary, using uniform boundedness of the converging distributions. At strictly positive gaps the multiplier, cut off smoothly just outside the forward cones, is Schwartz in suffix variables. Its inverse transform agrees pointwise by continuity with the ordered correlation. Thus the heat Gram rule applies also to these finitely many labels, with the adjoint label in the reflected slot. This is the argument for stress words in LANE/library/next-plan-2569-astra63.md:243–257 applied here directly to the stated source. Equal spatially separated time ties can be omitted in the angular integral.

Let \(L\ge8\) bound the grades needed for all adjoints of the center fields through eight. Such a bound exists by finite dimension and coverage of labels, N/CorrelationHierarchy.lean:117–125. No equality of OPE coefficients under adjunction is needed. Take \(z=r^\gamma\), \(0<\gamma\) so small that \(\gamma(L+10)<1/4\). Compute the squared difference with heat \(z/2\) on the output. In the following calculation use raw products before multiplying the two normalizations. Every term is a pair or a center field on each side, at centers \(\pm ze_0/2\). The raw center coefficients of grade \(k\le8\) are \(O(r^{k-8}(1+\ell_r)^M)\). On the bra side the adjoint of the center approximation is used. A crude raw cost \(O(r^{-8}(1+\ell_r)^M)\) on that side would lose the estimate, so first cancel the unit term as follows.

For each individual pair one may instead center both the pair and its approximation by subtracting their respective vacuum means. The difference of the means after normalization is \(O(r^5(1+\ell_r)^M)\) by SingleCluster with empty exterior. In the resulting covariance any center contribution through grade three is identically zero, including after adjunction, because those fields are multiples of the identity by the single-jet argument above and Measurement:35–39. Consequently the normalized **nonconstant** bra coefficients cost at most powers of \(1+\ell_r\), even when written in the adjoint basis. This deletion also works for a pair after its expansion in the covariance.

Here is the simultaneous expansion used for the remaining products. Choose large finite child and root cutoffs \(H_c,H_o\) with both \((1-\gamma)(H_c+1)\) and \(\gamma(H_o+1)\) greater than \(60+4L\). Apply N/PhysicalOPE/Tree.lean:13–65, FusionTree.lean:12–49 and N/OPECoefficientLaws.lean:18–27 with root zero of scale \(z\), pair children of scale \(r\) and single centers attached directly. The shapes have fixed bounds and clearance at each vertex, and \(r/z\to0\). With \(n\) pairs and total grade \(l\) of the lone fields, the root and iteration errors together, up to log powers, are at most
\[
 C r^{-8n} z^{-l}\{z^{H_o+1}+(r/z)^{H_c+1}\}.
\]
For each set of child grades \(k\), passing from the iterated sum to actual moments of the centers costs at most
\(C r^{-8n} z^{H_o+1-l}\prod (r/z)^k\) up to log powers, by SingleCluster at zero and translation of the child coefficients. All these errors are \(O(r^{10})\) even allowing a factor \(r^{-8}\) per explicit center coefficient before normalization. Products of means obey the same required accuracy by the single-pair expansion through \(H_c\) with empty spectators and the raw one-point bounds. There is no moving-spectator use of the ordinary remainder.

After these replacements the ket subtraction cancels **all** its grades through eight exactly. The remaining ket of grade \(k\ge9\) costs \(r^{k-4}\) times logs, and the bra has either an explicit adjoint of grade at most \(L\) with at most log cost or a reflected expansion of grade \(k'\ge4\) with cost \(r^{k'-4}\) times logs. The two-center covariance costs at most \(C z^{-k-k'}\) times log powers by SingleCluster at zero cutoff, with \(k'\) replaced by the actual grade in the explicit case. Since \(r/z<1\), summing this finite list costs at most
\(C r^5 z^{-9-L}(1+\ell_r)^M=O(r^4)\).
The squared mean error is smaller. Taking square roots and removing heat on \(P_b\) proves (3). This one-sided high truncation avoids a reflection law for the center coefficients. Subtract (3) for two directions and use §2.1 and the fixed band norms through grade eight. This proves (2) apart from the limit of \(Q\). Comparing with the imported (5.5) on any band detecting the stress contrast gives \(Q(r)\to a_0\). Such a band exists by the marked scaling limit. At nonzero purely temporal separation the free curvature kernel is diagonal on unordered planes, with a common nonzero absolute value by differentiation of the Green function in N/FreeFields.lean:58–75. In the Wick square of the contrast the two cross-contractions for each contributing plane add with the squared coefficient and squared kernel. Thus the limit is nonzero. Exhaust the heat norm by bounded bands and tilt the two spatial directions slightly off the equator, preserving detection by continuity of the stress array.

### 2.3 Transport the error before paying the scale factor

**PROVED.** In the angular integral write
\(R_r(u)=r^4\ell_r^2 U_r(u)-Q(r)J_{uu}(0)\Omega\)
and subtract its spherical mean, using even extension to the full sphere. Denote this mean-free array of vectors by \(R_r^0(u)\). It has fixed-band norm \(O_b(r^2(1+\ell_r)^M)\) by (2). The subtraction costs exactly zero, since the mean of the centered kernel \(K'_\epsilon\) vanishes at each radius (PLAN:300–304,343, or integrate its even powers using \(a\cdot a=-s/4\) for \(a=(v^0,i\mathbf v)\)). For \(l=2,4\) form
\[
 D_l=\int_{\tau>0,\,r<h}(D_E y)^{\otimes l}
                      r^{-4}\ell_r^{-2}R_r^0(u)\,d^4y,
 \qquad D_E=\mathrm{diag}(1,i,i,i).
\]
Then \(\|P_KD_l\|\le C h^{l+2}(1+\ell_h)^M/\ell_h^2\) for fixed \(K\). The extra letter here is local stress, so the same boosts as in (5.11) apply with comparison radius 1. To verify this extension, cut off the inner radius first. Under simultaneous real rotation of both centers and internal variables the scalar pair, spherical mean and \(J_{uu}\) transform as the same scalar expression by the tensor law. Under time reflection and conjugation the bra has reflected \(u\) and conjugate \(Q\), by the Wick signs. The even tensor indices cancel the extra reflection and conjugation signs exactly as at PLAN:434–442. Thus the two-center transform has the covariance used to derive (5.12), including both cross terms. It has the requisite exponential moments for center padding greater than 1 by the heat proof of (3), the bounded heat norms of the center fields and subtraction of the angular mean. Alternatively apply the transport and boost comparison first with the inner cutoff and take the band limit. The proof via differentiation in the center chamber, uniqueness after damping and the orbit estimate PLAN:444–459 gives (5.11) for these arrays. In particular the constants do not deteriorate as \(h\) shrinks.

Expand \(K'_\epsilon\) to fourth order. The two errors after multiplying by \(t^4\) are bounded by
\[
 C t^{-1}(h^4+h^6)(1+\ell_h)^M/\ell_h^2
\]
by the rank-two and rank-four gains respectively. The remaining Taylor error is \(O(t^{-2}h^8(1+\ell_h)^M/\ell_h^2)\) directly by (2). In the main stress term all higher even powers \(2m\) after the sphere integration give just \((a\cdot a)^{m-1}J(a,a)\) times constants, up to the killed scalar. Indeed differentiate the integral of \((a\cdot u)^{2m+2}\) twice in \(a\). Its scalar coefficient before differentiation is bounded by the sphere area on real unit vectors, and the polynomial identity extends to the complex axis. The factorials give uniform convergence. The surviving test is \(T(v,v)\) with the same sign as PLAN:353–358. Hence all powers beyond the quadratic in this term together cost \(O((h/t)^2)\) relative to \(h^2\sqrt{S_j}/(t^2\ell_h^2)\), using the band bound for \(s\). The quadratic gives the coefficient of (5.6) with \(a_0 q_r\) replaced by \(Q(r)\to a_0\), by the same radial integral. This proves (1).

**PROVED · first lower estimate with the signed debt.** On \(S_j>0\) put \(z_j=Z_j/\sqrt{S_j}\), \(u_j=h^2 c_0/(t^2\ell_h^2)\), and
\[
 I_j(h)=\limsup_{\epsilon\downarrow0}
    -\operatorname{Re}\langle z_j,B_{j,\epsilon}-B^{<h}_{j,\epsilon}\rangle .
\]
With \(x_+=\max(x,0)\), (1) gives
\[
 \sqrt{A_j}\ \ge\
 \min\{\sqrt{S_j},[u_j((1-o_h(1))\sqrt{S_j}
            -C t h^2(1+\ell_h)^M)-I_j(h)]_+\}.                    \tag{4}
\]
This only charges interference along one vector. The other directions can increase the answer. The estimate uses \(m_2(\epsilon)\to1\) at fixed \(j,h\). For \(h=t^{-1/2}(1+j)^{-D}\), \(2D>M\), the positive term is asymptotic on \(S_j\ge\delta\) to \(u_j\sqrt{S_j}\), of order \(t^{-3}(1+j)^{-2D-2}\sqrt{S_j}\). Even setting the interference to zero would leave a summable norm by (5.2). An absorbing contribution has to enter with the other sign in \(I_j\) or in the perpendicular components. This is where the simple-color distinction has so far paid. It is a statement about the selected theory, and does not create a long-distance coupling.

## 3. Estimate on the complete response from bounded separations

**ARGUED · Test.** A favorable sign on a compact piece cannot certify an on-shell cost if the neglected spacelike-to-null limit is singular. I test whether an *absolute error in norm* can be obtained by a measurement on the scalar vacuum leg. The criterion is to take \(\epsilon\) to zero **after** estimating the difference from a compact integral, without an inverse power of \(\epsilon\) in the error apart from a specified sum of measured masses. In particular a sufficiently rapidly vanishing scalar spectrum should make this a genuine two-sided approximation. This test prices the interference even in the direction opposite the stress. It does not assume rapid vanishing in the actual state.

### 3.1 Result and scales

**PROVED below.** Use dimensionless variables for each shell, \(Q=tP\) in this section only, \(p\) a value of \(Q\), \(a=tk^0,\ b=t\mathbf k\) from (D) on this patch, \(\Phi=t^4\Theta(0)\). Now \(x,\tau\) denote position and Euclidean time divided by \(t\). Both \(a,b\) are bounded and \(|b|>|a|\). In these units (D) has the same form without the external \(t^4\) and with both letters replaced by \(\Phi\). Write \(M_\Theta\) for \(M\) of (5.9) and use
\[
 F_j=t^4 M_\Theta(1/t),\qquad
 L_j(d)=\sum_{l\ge0}2^{-Bl}
       \sqrt{\mu((0,C_1 2^l d/t^2])},\qquad d=2^{-n},\quad n\ge0.      \tag{5}
\]
Here \(\Phi\) is a band form, \(\mu\) is the positive scalar measure in PLAN:327–331,397–403, and \(C_1\) is a sufficiently large fixed geometric constant. Only the scalar vacuum norm formula is used. Equivalently use the positive measure giving \(s^2 d\mu(s)\,d^3q/(2E)\) on that leg. It is finite on bounded mass-squared intervals down to zero and grows at most polynomially. For the latter assertion compare the norm through energy \(2b'\) with the mass bin \(b'^2/4\le s\le b'^2\), \(|\mathbf q|\le b'\), and use (5.4). Fix \(B\) arbitrarily large above that growth order plus ten. Constants below may depend on \(B\) and on the polynomial bounds. All uses of (5.9) are on the stress-word space.

Let \(\varphi\) be a fixed smooth compact spatial taper equal to 1 on \(|x|\le1\) and zero for \(|x|\ge 2\), specified below. For dyadic \(R\ge1\) take \(T=\sqrt R\) and set
\[
 C_{j,\epsilon}(R)=\int_0^T\!\int \varphi(x/R)
 \{\chi(p)[e^{a\tau+i b\cdot x}]\}_{p=Q}
             \Phi e^{-\tau Q^0-i\mathbf Q\cdot x}\Phi\Omega\,d^3x\,d\tau.
\]
At \(\epsilon=0\) this is defined by substitution. For fixed \(j,R\) it is the norm limit of these compact integrals by (5.5), the cancellation in \(K'\), and the separated bound (5.8) or the fixed-band slab estimate on compact sets away from zero. Given any \(N>0\), there is a constant \(C_N\) independent of \(j,R,\epsilon\) such that
\[
\begin{split}
 \|B_{j,\epsilon}-C_{j,\epsilon}(R)\|
 &\le C_N t F_j\left[
 \sum_{\substack{d\le1\\d\ge c\epsilon}}
       d^{-2} L_j(d)(1+Td)^{-N}
       + R^2 L_j(1/R)\,\mathbf1_{\epsilon\le C/R}
       + {\cal H}_{j,\epsilon}(R)\right].                         \tag{6a}
\end{split}
\]
For clarity, the following proof uses the simpler **untruncated** error
\[
 \boxed{\quad E_j(R)= C_N tF_j
                \sum_{d\le1} d^{-2}(1+\sqrt R\,d)^{-N} L_j(d).\quad} \tag{6}
\]
Here and below sums over \(d\) are dyadic. The precise truncation in (6a) is given in §3.4. Infinity in (6) gives the trivial bound. There is no interchange of lower limits. In particular with \(b_j(R)=\|C_{j,0}(R)\|\),
\[
 \min\{\sqrt{S_j},[b_j(R)-E_j(R)]_+\}\ \le\ \sqrt{A_j}\
 \le\ \min\{\sqrt{S_j},b_j(R)+E_j(R)\}.                             \tag{7}
\]
For each finite right-hand error, this follows from the triangle inequality before sending \(\epsilon\) down and continuity on the compact piece. The first inequality in (7) is a lower bound on the **full** (D). A second version below localizes the missing measurement more closely. The constants are estimates in terms of the given state, not numerically evaluated Wilson measurements.

### 3.2 An odd temporal multiplier on the two orderings

**PROVED.** For a time interval \([\sigma,T]\) or \([T,\infty)\) with \(\sigma>0\), space first on all of \(\mathbb R^3\) sets the intermediate spatial momentum \(q=b\), including the ordinary Fourier normalization in both formulas. Denote the intermediate dimensionless energy by \(E\), and write
\(\omega=E-a\). Then \(\omega\ge |b|-a\ge c\epsilon>0\), uniformly by (D). The temporal multiplier is respectively
\[
 (e^{-\sigma\omega}-e^{-T\omega})/\omega,\qquad e^{-T\omega}/\omega .
\]
Use even smooth dyadic cutoffs in \(\omega\) forming a partition off zero, supported on \(d/2\le|\omega|\le2d\), now also allowing \(d>1\). Extend each piece **oddly** to all energies. For fixed regulator and \(\sigma>0\) these full-space substitutions are exact. Indeed the pushed density is smooth with compact spatial support as in PLAN:311–325. The cutoff below \(c\epsilon\) is immaterial, and exponential suppression controls large energies with all needed derivatives. These identities can be tested with the output momentum held as a smooth parameter and then applied by Fourier expansion on compact bands. No joint measure of operator matrix elements is being assumed.

Here is the use of oddness. Let \(m\) be any such smooth odd piece with
\(m(\omega)=\int \psi(u)e^{iu\omega}\,du\). Include a smooth spatial test \(h(x)\). Its vector is
\[
 \int du\,d^3x\ h(x)\psi(u)
 \{\chi(p)[e^{-iau+i b\cdot x}]\}_{p=Q}
                  \Phi e^{iu Q^0-i\mathbf Q\cdot x}\Phi\Omega .     \tag{8}
\]
One may replace the ordered product here by half the commutator
\([\Phi(0),\Phi(u,x)]\Omega/2\), with dimensionless translations. In the reverse product the additional output wave is \(e^{ip^0u-i\mathbf p\cdot x}\) and the intermediate wave is reversed. Replace \(u,x\) by \(-u,-x\) and \(n\) by \(-n\). The incoming vector becomes \((p^0-a,\mathbf p-b)\) under that angular change, \(g\) is even and \(\psi\) is odd. Thus the reverse term gives the negative of the original, for **even** \(h\) as used here. The same holds after multiplying \(\psi\) by any smooth even temporal cutoff. This is an identity for the original ordered vector with these multipliers. There is no factor of two to be added to (D).

Consequently on a spatial annulus \(|x|\ge L\) one may first remove \(|u|< L/2\) smoothly, with the cutoff already 1 by \(3L/4\), and then return to the ordered vector. Locality follows from the band form of spacelike commutation in LANE/library/plan-2569-P-astra63.md:67–81 (checked scope of 0:504) or directly from N/Wightman.lean:101–114,267–277. To fix one insertion at zero, smear the common translation of the two points with an approximate identity and use continuity of translations on the outgoing bounded band. The relative translation has a tempered vector distribution there by (5.4) and the spectral theorem, summing polynomial bounds against decreasing time-frequency tests. For an output-dependent smooth multiplier first expand its dependence on \(p\) on a larger box. The coefficients are Schwartz relative tests with summable required seminorms, and any common vanishing on the causal cone is preserved. This proves the locality assertion also for (8). The use of locality is away from the diagonal.

### 3.3 Size of a dyadic piece

**PROVED.** Three estimates are useful.

1. From (5.9) the norm of \(\Phi\) between bands through \(K\) in the new units costs at most \(C (1+K)^D F_j\) for \(D\) as in that estimate, increasing \(D\) if needed. On the vacuum input, through energy \(K\) and squared mass at most \(v\), the norm is at most
\[
                       C t K v\,\sqrt{\mu((0,v/t^2])}.               \tag{9}
\]
Indeed \(s\le v/t^2\), the spatial invariant volume is at most \(C K^2/t^2\), and the letter has factor \(t^4\). There is no null term for this trace.

2. For a fixed time \(u\) and output \(p\) the angular wave in (8) has absolute value at most
\[
                     C(1+|A_p x-c_p u|)^{-1},
\]
where \(A_p\) is the spatial boost block and \(c_p\) its time row restricted to space, up to the common factor \(\sqrt{p^2}/2\) which is bounded above and below. Indeed for each \(w\) differentiate the spherical integral \(\sin |z|/|z|\) twice in the two axes to produce \(g\), and use the bounded range of \(\lambda\). The singular values of \(A_p\) and their inverses are uniformly bounded. The squared envelope integrates over a ball of radius \(L\ge1\) to at most \(C L\), uniformly even in the displacement of the ball. Intersect with a ball about the peak of twice the transformed radius if the peak is close, and otherwise bound directly by inverse distance squared.

Suppose now \(|h(x)|\le C_h(1+|x|/L)^{-8}\), \(L\ge1\). If intermediate energy and mass are restricted as in (9), (8) costs at most
\[
 C C_h L^2\|\psi\|_1(1+K)^D F_j\,t K v\sqrt{\mu((0,v/t^2])}.        \tag{10}
\]
In fact pair with a unit output vector. Apply Schwarz in \(x\) with weight \(|h|\) at each \(u\). The norm for the adjoint outgoing angular multiplier costs \(C C_h^{1/2}L^{1/2}\) by the preceding estimate, summing spatial shells. The other vector costs \(C C_h^{1/2}L^{3/2}\) times the band and vacuum bounds. This use of the squared angular wave precedes taking the output supremum. A pointwise supremum inside the spatial integral could lose this gain.

3. Here are the support restrictions and tail estimates needed to apply (10). For a smooth temporal piece of scale \(d\le1\) with bounds
\(\|\partial^k m\|_\infty\le C_k W d^{-1-k}\) and support \(|\omega|\le C d\), its inverse transform has \(L^1\) cost \(C W/d\) by scaling and two integrations by parts. After the causal time cutoff on an annulus of radius \(L\) with \(Ld\gtrsim1\), the new symbol in \(\omega/d\) has every Schwartz seminorm bounded by \(C_{k,P} (W/d)(1+Ld)^{-P}\). This follows by differentiating the scaled inverse transform, now restricted to \(|du|\gtrsim dL\), before transforming back. Split this symbol by smooth cutoffs into \(|\omega|\lesssim 2^m d\), \(m\ge0\), with the parts beyond the first lying on comparable annuli. The inverse-transform \(L^1\) bounds retain the displayed cost times \(C_P2^{-Pm}\) for any \(P\), by using sufficiently many initial seminorms. Without the causal cutoff use just \(m=0\). Here \(m\) as an index is distinct from the multiplier.

Take \(h\) a smooth ball or annulus rescaled by \(L\), with profiles in a bounded set of smooth compactly supported functions. Partition its Fourier transform at widths \(2^l/L\), \(l\ge0\). Each piece satisfies the hypothesis on \(h\) in (10) with \(C_h\le C_P 2^{-Pl}\) by rescaled Fourier inversion, including eight derivatives of the split transform. The resulting test in the two spectral variables vanishes unless
\[
             |q-b|\le C2^l/L,\qquad |E-a|\le C2^m d
\]
for some angle and profile parameter. This support assertion can be applied **before** (10), by enlarging the indicated intermediate spectral regions a little. On compact bands it follows by smooth Fourier expansion or approximation by spectral steps, since a test identically zero near the product of the two spectral sets gives zero there. For unbounded bands first sum in energy intervals, justified by (5.4) and rapid decay. Thus sharp spectral restrictions are only used outside the smooth multiplier.

For \(L\gtrsim1/d\), \(d\le1\), we may use
\[
                 K=C2^{l+m},\qquad v=C 2^{2(l+m)}d .
\]
Indeed \(E\ge |q|\) and \(a\le |b|\) give \(0\le E-|q|\le C(2^md+2^l/L)\), then multiply by \(E+|q|\). All powers of \(2^{l+m}\) in (10) and the change in \(L_j(d)\) are absorbed by taking \(P\) large in terms of \(B,D\). For example \(\sqrt{\mu((0,C 2^{2(l+m)}d/t^2])}\le C 2^{2B(l+m)} L_j(d)\). Therefore a whole spatial ball of scale \(1/d\), or a smooth annulus at \(L\gtrsim1/d\) after the causal cutoff, costs at most
\[
 C_P\,t F_j W\,d^{-2} L_j(d)
 \begin{cases}
  1&\text{ball},\\
  (1+Ld)^{-P}&\text{annulus}.
 \end{cases}                                                       \tag{11}
\]
The factor \(L^2\) was paid by two extra orders of the annular decay. The \(d\) in (9) pays for \(1/d\) in the time integral. This is an estimate on both spectral arguments, unlike a bound on a single null leg. On all space use one ball and sum doubling annuli. At fixed \(\epsilon\) the integral with this partition equals the space-first calculation by exhaustion. For a fixed dyad the temporal symbol is smooth compactly supported, the intermediate energy is bounded before the causal cutoff and the spatial annular pushforward is smooth at fixed regulator. Equivalently spatial truncation convolves that pushforward times the temporal symbol with a smooth approximate identity converging with all derivatives on compact bands. This justifies the equality even when the uniform estimate is very large.

For \(d>1\) the same proof uses an inner ball of radius 1, \(K=C d 2^{m+l}\), \(v=C d^2 2^{2(m+l)}\), and \(L_j(1)\) at the expense of a fixed polynomial in \(d\). On exterior annuli one retains arbitrary decay in \(Ld\). On the inner ball only the temporal tail for \(T\ge1\) will be needed at these frequencies, and it gives exponential decay in \(Td\).

### 3.4 Compact spatial cutoff, including the negative frequencies

**PROVED.** In (6a) one can take
\[
            {\cal H}_{j,\epsilon}(R)=
                  R^2 L_j(1/R)(1+R\epsilon)^{-N}.
\]
In fact one can omit the separate indicator term by increasing \(C_N\). The proof of this assertion matters because an odd extension valid on all space need **not** equal the ordered integral on a spatial ball.

Use a real even taper with Fourier transform and its first eight derivatives bounded by \(C e^{-c|\xi|^{2/3}}\). Here is one construction. Convolve the indicator of the ball of radius \(3/2\) with an infinite convolution, on each axis independently, of uniform probability intervals centered at zero of half widths \(c' m^{-3/2}\), \(m=1,2,\ldots\), with \(c'\) small enough to keep the smoothing support inside radius \(1/4\). The random series converges absolutely. In the largest frequency coordinate, a constant times \(|\xi|^{2/3}\) factors have sinc modulus at most \(1/2\) for large \(|\xi|\). For up to eight derivatives, split the factors by index into nine residue classes. At least one entire class remains undifferentiated with the same type of decay and all other derivatives are bounded by compact support. Fourier inversion gives a smooth taper with the required plateau. Its spatial Fourier pieces in §3.3 consequently allow \(C_h\le C\exp(-c 2^{2l/3})\), decreasing \(c\) to absorb fixed powers. Only this one compact-ball comparison needs the faster decay.

Split the full vector first at time \(T\). For \([T,\infty)\) apply (11) to every odd temporal dyad with \(W=C_N(1+Td)^{-N}\) by differentiating the exponential. Dyads below \(c\epsilon\) give exactly zero on all space. The \(d>1\) sum is bounded by the \(d=1\) term with the desired decay by the last paragraph of §3.3.

For \([\sigma,T]\), \(0<\sigma<1\), use the odd extension only after multiplying by a smooth even cutoff \(\eta(R\omega)\), zero through absolute argument 1 and one from 2 onward. The omitted full-space low frequencies cost the dyads \(c\epsilon\le d\le 4/R\) in (6a), with \(W\) bounded since \(Td\le4\) there. If \(1<d\le4/R\), both \(R\) and \(d\) are bounded, so charge these finitely many pieces to \(d=1\) by the polynomial version of (11). All symbol bounds on the remaining dyads are uniform in \(\sigma,T\), with \(W\) bounded. The omitted large-space part of this high-pass test, weighted by \(1-\varphi(x/R)\), costs by (11)
\[
 C_P t F_j\sum_{c'/R\le d\le1}
    d^{-2}L_j(d)(1+Rd)^{-P}(1+\epsilon/d)^{-P}
\]
plus \(C_P tF_j L_j(1)R^{-P}\) for \(d>1\). Indeed on each spatial annulus the two support restrictions also imply
\(c\epsilon\le |b|-a\le C(2^m d+2^l/L)\),
so the last power is available by spending extra orders of the Fourier tails. For \(d\ge c'/R\) use \(L_j(d)\le C(1+Rd)^B L_j(1/R)\) by shifting the index in (5), and \(1+R\epsilon\le(1+Rd)(1+\epsilon/d)\). Choosing \(P\) sufficiently large charges all this to \({\cal H}\). These bounds permit passage to \(\sigma\downarrow0\) on these terms. One can also pass in the final norm inequality without claiming separate ultraviolet convergence of any high-pass full-space term.

It remains to compare **on the ball** the odd high-pass test to the ordered temporal symbol
\[
 m_{\rm ord}(\omega)=\int_\sigma^T e^{-\tau\omega}d\tau
\]
at *all* real \(\omega\). At \(\omega\ge2/R\) they agree. On \(|\omega|\lesssim1/R\) the smoothly localized difference has inverse-transform \(L^1\) cost \(O(R)\) by rescaling. Use (10) with \(L=R\), \(K=C2^l\), \(v=C2^{2l}/R\). Necessarily \(1+R\epsilon\le C 2^l\) on the contributing spatial Fourier pieces. This costs at most \(C_N tF_j{\cal H}\).

On negative dyads \(\omega\asymp-d,\ d\gtrsim1/R\), only \(d\lesssim1\) up to a fixed geometric factor can occur since \(E\ge0\) and \(a\) is bounded. A smooth partition can be used across the transition just treated. The inverse-transform cost is at most \(C R\exp(C T d)\) by scaling each dyad and differentiating twice. But
\[
              c\epsilon+c'd\le |b|-E \le |b-q|\le C2^l/R.
\]
Thus \(Td\le C\sqrt{2^l}\) since \(T=\sqrt R\) and \(d\) is bounded. The taper decay beats the resulting exponential with arbitrary powers to spare. Also \(E-|q|\le |b-q|\) and \(E\) is bounded. The preceding \(K,v\) again work, and only \(O(1+l)\) negative dyads occur at fixed \(l\). Applying (10) and summing gives the same \({\cal H}\) bound. This step explicitly pays for the growing Euclidean exponential on the wrong side of the frequency cut. Near \(\omega=0\) there was a smooth ordered function, with no principal value operation.

All identities on the compact spatial ball for \(\sigma>0\) follow by integration with the gap heat, with the high energy tail summable by (5.4). Send \(\sigma\downarrow0\) using the checked full integral and compact local integrability. This proves (6a). Since \(T/R\le1\), the \(d=1/R\) term of (6) covers the entire extra spatial error, up to a constant. This proves (6) and (7). No use has been made of a scattering amplitude, dispersion relation, or contact subtraction.

### 3.5 What the estimate decides

**PROVED.** There is also a useful version of (7) using only \(C_{j,0}(1)\). Keep every \(d\) in (6a) from \(c\epsilon\) through 1 in the deficit before taking the lower limit. Even if its infinite sum diverges, cancellations *within each dyad* were already made before using norms. If
\[
             \sum_{n\ge0} 2^{2n}
                    \sqrt{\mu((0,C_1 2^{-n}])}<\infty,              \tag{12}
\]
then for every \(j\) the series in (6) is finite and \(E_j(R)\to0\). In fact the complete \(B_{j,\epsilon}\) then has a strong limit at zero regulator. For the convergence of the error series interchange the positive sums in (5) and (6), shifting \(n\) by \(l\). Positive shifts into high mass are harmless by polynomial growth and the choice of \(B\), and the remaining factor is summable like \(2^{-(B-2)l}\). For fixed \(j\) use dominated convergence in the dyads. The Cauchy criterion for the full vector then follows from compact convergence and (6). This is a sufficient condition, **not** an import or an assertion that (12) holds.

Here is a test on the very countercase in which one might hope that eliminating interference would save the Wilson lower estimate. Keep the physical \(\mu\) as a variable in all estimates. Put
\[
 a_j=\sum_{n\ge0}2^{2n} L_j(2^{-n}).
\]
If (12) holds then \(a_j\le 2^{-4j}a_0^{\rm sum}\), where \(a_0^{\rm sum}\) denotes this sum at \(j=0\), by inserting the shifted dyads \(n+2j\) there. In particular \(\sqrt{\mu((0,x])}\le C x^2\) for small \(x\). We may use \(D>7\) in (5.9), increasing it beyond the band exponent. Then \(w_\Theta(b)\le C b^7\) at small \(b\) by PLAN:397 and \(F_j\le C t^{-3}\) by taking the discounted supremum in (5.9), handling \(b\) bounded away from zero by (5.4). The entire noncompact error in (7) with \(R=1\) is at most \(C t^{-6}\). This argument uses \(a_0^{\rm sum}\), not the stress OPE constant \(a_0\).

The compact integral with \(R=1\) contains the full ball of dimensionless radius 1. On its complement it costs \(C F_j^2\) uniformly in \(\epsilon\). Indeed the kernel is bounded, the region has bounded volume and separation at least one in these units. In the reflected norm with fixed output padding the four mutual distances are bounded below. Rotate the four-point configuration so that the time gaps have a fixed lower bound and apply (5.9) to the four letters just as for (5.8), PLAN:407. Undoing the output heat costs a constant. On the ball itself (5.8)–(5.11) give
\[
 \sup_\epsilon \|B^{<t}_{j,\epsilon}\|
       \le C t^{-1}\sum_{0\le i\le j}2^{3i}d_i,\qquad
 d_i=2^{-2i} F_i^2\ (i\ge1),\quad d_0=1                         \tag{13}
\]
by the three Taylor costs of PLAN:464–475. Under (12) this is \(O(t^{-1})\). Thus we have the implication **on the selected data**
\[
 (12)\quad\Longrightarrow\quad
    \sup_{0<\epsilon<1/4}\|B_{j,\epsilon}\|\le C/t,\qquad
                    A_j\le C/t^2 .                                  \tag{14}
\]
In particular if there is no scalar trace vacuum weight below some positive mass, (14) holds. It also holds for the much weaker example \(\mu((0,x])=O(x^{4+\nu})\), \(\nu>0\). No exact vanishing of either leg was used. In the gapless alternative (W) forces infinitely many \(S_j\ge\delta\) for some fixed \(\delta>0\), since otherwise the prefix average would tend to zero. On those indices (14) would disprove L. Equivalently a successful L would force either a gap or divergence of (12). I do **not** infer that a scalar gap exists, that these two spectra coexist, or that the Wilson vacuum is gapless. This is a test of the lower estimate on a remaining case. In particular a gap in the trace spectrum alone cannot just be inserted in place of a lower response.

## 4. A lower bound using the actual Wilson interaction

**ARGUED · Test.** The possible smallness in (14) motivates going back to the law at the bonds that transmit the response. I will try to extract a sum of squares from *changes of conditional means* of the entire signed experiment. The target size for that sum is \(\log(1+S_j)/(1+j)\) after all limits. A variance of the bare insertions can be much larger than the physical norm and gives the wrong inequality. Changes on successive time cuts must be charged without overlap. I will calculate the action terms, their normalization, and whether the Ward and Haar identities force the required size.

### 4.1 Radii and an approximation by positive-time words

**PROVED.** The following choices remove even the need to assume finiteness in (6). The \(d\ge c\epsilon\) sum in (6a) is bounded by
\[
 C L_j(1)\epsilon^{-2}(1+c\sqrt R\,\epsilon)^{-N}.
\]
The spatial error is at most \(C L_j(1) R^2(1+R\epsilon)^{-N}\). Take the first dyadic \(R\ge\epsilon^{-4}\), and for example \(N=12\). At every fixed \(j\) this makes the norm error go to zero with \(\epsilon\) even for an arbitrarily slow finite scalar tail. This bound compares to a **growing** compact measurement, with no conclusion about convergence of the latter. Its time height in physical units is \(t\sqrt R\), and its spatial radius at most \(2tR\).

For the lower measurement delete a whole radial ball. One can choose it adaptively without paying a divergent sum. With \(d_i\) of (13), put
\[
 H_m=\sum_{i=0}^m2^{3i}d_i,\qquad
 m_j=\max\left(\{\lfloor j/3\rfloor\}\cup
       \{0\le m\le j:H_m\le 2^j/(1+j)^2\}\right),\qquad h_j=2^{m_j}.
\]
The second set uses integer \(m\). By the proof of (13) with an earlier stop,
\[
 e_j:=\sup_{\epsilon,\ h\le h_j}\|B^{<h}_{j,\epsilon}\|
       \le C\,2^{-j}H_{m_j},\qquad \sum e_j<\infty.                 \tag{15}
\]
Indeed the part through \(\lfloor j/3\rfloor\) sums by reversing the two sums, since \(\sum d_i<\infty\), and the extra part costs at most \(C/(1+j)^2\). A fixed multiple of the cube-root radius could always be used instead (PLAN:473–486). If \(F_i\) is bounded, then \(H_m\le C2^m\), so the removable region includes a constant times \(t/(1+j)^2\) for all sufficiently late \(j\). Under (12) one may remove through \(t\) itself. These last two statements have their respective additional hypotheses. In physical units multiply each length by \(t_*\). I seek the lower signal only at \(r\ge h_j\). I also give a version retaining the entire ball so (15) need not be used in a pointwise claim.

Denote by \(V\) the vector \(C_{j,\epsilon}(R)\) minus the full inner ball of physical radius \(t_* h_j\). The taper is identically one there. Alternatively take \(V=C_{j,\epsilon}(R)\). For fixed \(j,\epsilon,R\), \(V\) can be approximated in Hilbert norm arbitrarily well by a finite linear combination \(F\) of separated ordered words of positive Euclidean times made from the physical trace. Here are details because a momentum filter on a finite lattice would be a different operation.

* Exclude an arbitrarily small neighborhood of \(\tau=0\) by norm integrability on the outgoing band. This uses (5.5) and the signed kernel if the ball was retained. On the remaining compact region approximate the integral by finite sums in norm using continuity and boundary sets of measure zero.
* For each term, put unit outgoing heat in dimensionless units on the ordered word and multiply the desired compact output function by \(e^{p^0}\) to compensate. The heated word is a Hilbert vector by (5.4). On the forward cone every continuous compactly supported output multiplier is uniformly approximable by finite sums of \(e^{-u p^0-i\mathbf p\cdot z}\), \(u>0\). These functions vanish at infinity, separate points, are closed under conjugation and multiplication and vanish simultaneously nowhere, so the locally compact Stone–Weierstrass theorem applies. Equivalently adjoin the constant on the one-point compactification and subtract its value at infinity. Acting with each exponential just translates the heated pair, still strictly inside the positive half-space. The approximation is on the *whole* cone.
* Keep all complex coefficients and the same physical centering in \(F\). No positivity of the coefficients is used. Denote any sequence so obtained with norm error tending to zero by \(F_\nu\). These approximations enter after phase selection in the iterated limits below. In particular a spectral cutoff need not be reconstructed from a single finite-volume measurement.

### 4.2 Exact change at a time cut

**PROVED at finite mesh.** Work first with any such finite combination, possibly multiplied by positive-side trains for phase selection. Write \(Y\) for the resulting random variable using its actual tokens on the full periodic Wilson law, and \(\theta\) for reflected conjugation. Use even period in lattice units by N/CutoffTrajectory.lean:28–40. Round all fixed positive sites into the open half-period. At sufficiently large period and sufficiently fine mesh their entire insertion stencils are inside that half, by N/CorrelationHierarchy.lean:11–22. Use the adjoint tokens on the reflected half by N/LatticeFields.lean:49–83. Denote the two boundary time slices by 0 and \(b_*\) in lattice units. Let \(U_i\) be the spatial links on slice \(i\).

Expose the exterior of the open forward slab from \(-i\) to \(b_*\), including both spatial boundary slices and all bonds in the complementary slab. Write \({\cal E}_i\) for that sigma field. Let
\[
                   G_i=\mathbb E[Y\mid{\cal E}_i].
\]
The fields decrease as the slab grows. Use \(0\le i\le m\), with \(m\) the rounded number of spacings in a length \(t\) (in \(t_*\) units), taking the period large enough to leave at least two exterior layers. By plaquette locality, \(G_i\) depends just on \(U_{-i},U_{b_*}\). Conditional on these, no factor involves interior links of both slabs. At \(i=0\) the two halves are reflected copies. Product Haar measure, invariance under link inversion and the real trace plaquette potential therefore give
\[
 \mathbb E[(\theta Y)Y]=\mathbb E|G_0|^2
    =\mathbb E|G_m|^2+\sum_{i<m}\mathbb E|G_i-G_{i+1}|^2.           \tag{16}
\]
The last equality is orthogonal projection for nested conditional expectations. The far boundary stays fixed. There is no assumption that translating one cut gives a finite torus vacuum semigroup.

Use the unit-quaternion realization of defining SU(2), so \(\operatorname{ReTr}(U)/2\) is the real quaternion part, product Haar is normalized round volume on the unit 3-spheres, and \(A\) runs through an orthonormal imaginary quaternion basis. Write \(X_{e,A}\) for left multiplication of \(U_e\) by \(\exp(uA)\) differentiated at zero. They form an orthonormal tangent frame with zero divergence. On the near cut let \(e\) range over **all** its spatial links. Write \(\nabla_i\) and \(\nabla_i^2\) for gradient and covariant Hessian in these sphere variables with their product metric. In the future conditional integral only one time-like plaquette \(P_e^+\) per link depends on \(U_e\) through an interior bond. Plaquettes lying in the cut itself cancel from the quotient. Neither the marks nor their coefficients depend on the cut links. Thus in this frame
\[
 X_{e,A}G_i =
 \beta\left(\mathbb E_i^+[Y W_{e,A}]
       -G_i\mathbb E_i^+[W_{e,A}]\right),\qquad
 W_{e,A}=X_{e,A}\operatorname{ReTr}(U_{P_e^+})/2 .                  \tag{17}
\]
Here \(\mathbb E_i^+\) is the normalized future integral with these two cut configurations fixed. The sign follows from the Wilson weight \(+\beta\operatorname{ReTr}/2\) in its log. All derivatives exist by compact integration at fixed mesh and strictly positive denominator. Continuity of the marks suffices. In particular (17) is a **connected** reading with the full signed two-mark insertion. For the Hessian, let \(D\) be the log of the future weight with pure boundary terms removed, \(W=\nabla_i D\), \(\bar W=\mathbb E_i^+W\). Direct differentiation gives
\[
       \nabla_i^2G_i=
       \mathbb E_i^+[(Y-G_i)\{\nabla_i^2D+
                           (W-\bar W)\otimes(W-\bar W)\}].          \tag{18}
\]
This includes the derivatives of the conditional normalizer. The part \(\nabla_i^2 D\) has only the same-link blocks, each minus the corresponding \(\beta\operatorname{ReTr}(U_{P_e^+})/2\) times the metric. For fixed other links a plaquette is a linear coordinate on the round sphere.

### 4.3 A sum of positive terms without choosing a sign for a Wilson three-point function

**PROVED.** Set
\[
 D_i^{(1)}=\mathbb E|\nabla_iG_i|^2,\quad D_i^{(2)}=\mathbb E|\nabla_i^2G_i|^2,
 \qquad
 J(Y)=\sum_{i<m}
 \frac{(D_i^{(1)})^2}{D_i^{(2)}+(2+24|\beta|)D_i^{(1)}}            \tag{19}
\]
with a zero numerator contributing zero. Real and imaginary parts contribute their squared norms. In the full Wilson distribution let \({\cal L}_i\) be the Laplacian in these links plus the gradient of the log weight dotted with the gradient in the same links. With all other links fixed, integration by parts gives zero mean to \({\cal L}_iG_i\). Thus it is orthogonal to \(G_{i+1}\), which does not use these links, and
\[
 (D_i^{(1)})^2\le \mathbb E|G_i-G_{i+1}|^2\,\mathbb E|{\cal L}_iG_i|^2 .
\]
There is a dimension-independent bound for the last factor. For a real function \(g\) and log weight \(V\), differentiating \(\tfrac12{\cal L}_i|\nabla g|^2\) in a normal frame gives \(|\nabla^2 g|^2+\nabla g\cdot\nabla{\cal L}_i g+(\mathrm{Ric}-\nabla^2 V)(\nabla g,\nabla g)\). The curvature term comes from commuting the contracted two derivatives of the gradient. On a unit 3-sphere it is twice the metric because the shape operator is the identity up to orientation, so both planes containing a fixed tangent direction have sectional curvature one. On the product the expression adds over factors. Integrating once and integrating the middle term by parts gives
\[
 \mathbb E|{\cal L}_iG_i|^2
  =D_i^{(2)}+2D_i^{(1)}-\mathbb E\,\nabla_i^2 V
                     (\nabla_i\overline{G_i},\nabla_i G_i).
\]
On a geodesic varying the links with tangent lengths \(v_e\), the second derivative of the normalized real trace of a plaquette has absolute value at most \((\sum_{e\in P} v_e)^2\). This follows by differentiating the four unit quaternion factors, including inverses, with derivative norms \(v_e,v_e^2\). Bound this by \(4\sum_{e\in P}v_e^2\) with zero for unvaried links. Each link lies in six plaquettes. This proves the bound by the denominator in (19). Combining with (16) proves
\[
                         \mathbb E[(\theta Y)Y]\ \ge\ J(Y).        \tag{20}
\]
This uses no estimate exponential in the inverse mesh or in the size of a cut. Charging every link separately by the full variance of \(G_i\) would not give (20). The common Hessian cost retains simultaneous variation on a whole cut. In particular the bare \(\beta^2\) visible in (17) cannot be counted as a gain without paying (18) and the curvature term.

### 4.4 Can the Hessian up to the microscopic cutoff be dispensed with?

**PROVED.** One can retain a positive part without that cost. On each cut partition the spatial links into six classes by positive direction and the parity of the sum of the two transverse spatial coordinates of their base points. Periodicity respects this. Two distinct links of one class never belong to the same plaquette. Fix one class \(I\), and condition on all lattice variables except its links on that slice, writing \(\mathbb E_I\) for integration over the remaining ones. For \(e\in I\) the variables are conditionally independent, each with density
\[
      Z_e^{-1}\exp(\beta\,u_e\cdot h_e)\quad\text{on }S^3,\qquad
               |h_e|\le6,
\]
where \(h_e\) is the sum of the six oriented staples in the real inner product convention. Let \(s_e\) be the three entries \(X_{e,A}V\). They have conditional mean zero. For any pure imaginary quaternion \(A\), integration by parts gives
\[
 \mathbb E_I|X_{e,A}V|^2=-\mathbb E_I X_{e,A}^2 V
       = |A|^2\,\lambda_e,\qquad
 \lambda_e=\beta\,\mathbb E_I(u_e\cdot h_e)\ \in[0,6|\beta|].
\]
Use \((\exp(vA)u_e)''|_{v=0}=-|A|^2u_e\) and polarize. Thus all these score components are conditionally orthogonal, including between distinct links in \(I\). Also \(\mathbb E_I[G_{i+1}s_e]=0\) and \(\mathbb E_I[G_i s_e]=-\mathbb E_I\nabla_e G_i\) in this frame. Bessel's inequality gives another lower bound on the *same* increment in (16),
\[
 Q_{i,I}(Y)=\sum_{e\in I}\mathbb E
       \frac{|\mathbb E_I\nabla_e G_i|^2}{\lambda_e}
              \ \le\ \mathbb E|G_i-G_{i+1}|^2.                    \tag{21}
\]
The numerator is zero when \(\lambda_e=0\). Here \(\nabla_e\) inside the average means the three frame components. In particular the conservative cost \(6|\beta|\) suffices even if the conditional staples nearly cancel. Use the **maximum**, at each \(i\), of (19)'s summand and the six values (21), and denote their sum over \(i\) by \(J_*(Y)\). This is still a lower bound in (20). There is no lower estimate of \(Q_{i,I}\) from an unsigned individual plaquette expectation. For instance the score is odd in the component transverse to \(h_e\) that it reads. Any purely radial dependence on \(u_e\cdot h_e\) has zero such projection, although its variance can be positive. This is an exact test of (21), not a model of the Wilson output.

### 4.5 Selection and a lower bound on \(A_j\) including exceptional shells

**PROVED.** The following prescription defines a number from (17)–(21) without requiring a continuum law for individual link derivatives. For each \(\nu\) lift the labels of \(F_\nu\) using N/LatticeFields.lean:72–83. Use a polynomial \(P\) of finitely many character signatures and conjugates to localize the phase. Multiply each term of the positive word by the polynomial implemented with separate positive stations, using the actual reflected tokens for conjugate signatures. Distribute all products into a single linear combination \(Y\). Keep the first station at fixed positive times. Place the other stations at positive integer multiples of a separation going to infinity. On reflection about time zero they give conjugate stations at negative multiples. The two first words at station zero form one separated word. One can pad a train with empty words and translate the whole list before applying the law.

Take successively the mesh limit, refined period limit and station separation limit of \(\mathbb E[(\theta Y)Y]\). These give
\[
       \int |P(\xi)|^2\ \|F_\nu(\xi)\|^2\,d\pi(\xi),
\]
where \(\pi\) is the given character measure, and the fixed centering constants of our selected experiment are retained in every phase. This follows term by term by N/FiniteVolume.lean:33–42, Existence.lean:20–37, Phases.lean:13–48, CorrelationHierarchy.lean:117–143 and the heat Gram rule. Rounding sites is covered by the fixed-period compact convergence. There are no products of coincident marks. Normalize by \(\int |P|^2 d\pi>0\). Take polynomials approaching continuous bumps at the selected character and then shrink the neighborhoods. This yields its own \(\|F_\nu\|^2\) by continuity, full support, separation of characters and complex Stone–Weierstrass, as in LANE/library/plan-2569-E-astra63.md:19–24. In particular the finite positive experiment is not a signed change to the Wilson probability.

Define \(J_{j,\epsilon}\) by the **iterated upper limits** of \(J_*(Y)\) in precisely this order, with the same denominator at the polynomial stage, then \(\nu\to\infty\). Use the deleted version of \(V\) for now. Any fixed approximations as specified in §4.1 suffice. The upper limits require no joint subsequence and are legitimate since (20) holds before any limit and the right comparison \(\|V\|^2\) is obtained by ordinary limits. Thus \(0\le J_{j,\epsilon}\le\|V\|^2\). Set
\[
 P_j=\min\left\{\sqrt{S_j},\liminf_{\epsilon\downarrow0}
                           \sqrt{J_{j,\epsilon}}\right\}.
\]
Call the corresponding number without the ball deletion \(P_j^{\rm all}\). The growing cutoff error in §4.1 tends to zero at fixed \(j\). Therefore
\[
 \boxed{\quad
 \sqrt{A_j}\ \ge\ \max\{P_j^{\rm all},\ (P_j-e_j)_+,\ 
       \sup_{R\ {\rm dyadic}}\min(\sqrt{S_j},[b_j(R)-E_j(R)]_+)\}.
 \quad}                                                           \tag{22}
\]
One can also include (4). The lower limit is taken *after* forming each full signed mark and the positive sums, never on each mark separately. (22) is valid without (12), without any smallness of a Wilson Hessian and without a hypothesis that the lower measurements are comparable to the norms. One may evaluate (19) using just the integral of (17) and (18) against the two cut marginals. Computing (21) also uses the adjacent plaquettes on the other side. These are specified by the original product Haar density, N/WilsonLattice.lean:20–57. The physical timelike cutoff has entered via the entire filtered experiment, not a low block in place of that experiment.

**PROVED · accounting.** For \(0<c\le1\), let \(q_j^2=c\,\mathbf1_{S_j\ge\delta}\log(1+S_j)/(1+j)\). In particular \(q_j\le\sqrt{S_j}\). Write \(D_j=(q_j-P_j)_+\). Then
\[
 \sqrt{\sum_{j\le n} A_j}\ \ge\
 \left[\sqrt{\sum_{j\le n}q_j^2}-
       \sqrt{\sum_{j\le n}D_j^2}-\|e\|_2\right]_+.                 \tag{23}
\]
This follows from \(q_j\le\sqrt{A_j}+D_j+e_j\) and the finite Euclidean triangle inequality. The exceptional \(j\) with \(P_j\ge q_j\) but \(\sqrt{A_j}<q_j/2\) cost at most \(4\|e\|_2^2\) in total \(q_j^2\). The remaining deficiency includes **all** missed shells, with the logarithmic weights even at arbitrarily tall peaks. Choose \(\delta\) as in 0:106–110 in the gapless alternative. If the upper limit of \(\sum D_j^2/\sum q_j^2\) were less than one, (23) would more than suffice for the required strictly positive lower limit. The bound actually obtained so far permits this ratio to be one.

## 5. Testing the Wilson lower measurement

### 5.1 The radial part of a link and a test of its sign

**PROVED.** There is a further positive reading in the same experiment. With \(H=|h_e|>0\), \(n=h_e/H\), write \(u_e=x n+v\), \(v\perp n\). For \(\lambda=\beta H\) the conditional density of \(x\) is proportional to \(e^{\lambda x}\sqrt{1-x^2}\) on \([-1,1]\) by spherical slicing. Given \(x\) the transverse direction is uniform. Write
\[
    b_\parallel=\operatorname{Var}_I(x),\qquad
    b_\perp=\mathbb E_I(1-x^2)/3 .
\]
For \(H=0\) use any axis and the uniform law. Add to the readings for class \(I\) the option
\[
 \widetilde Q_{i,I}=
 \sum_{e\in I}\mathbb E\left[
 \frac{|\mathbb E_I[(x-\mathbb E_I x)G_i]|^2}{b_\parallel}
       +\frac{\|\mathbb E_I[v G_i]\|^2}{b_\perp}\right].            \tag{24}
\]
Again this is bounded above by the increment in (16) by conditional orthogonality. The second term alone recovers (21) at \(\beta H\ne0\), because the three \(X_{e,A}V\) are a common scalar times the three transverse coordinates in an orthonormal frame. Use (24) also in the maximum defining \(J_*\) hereafter. This test does not discard a small radial variance merely because the tangential test is zero.

A possible way to obtain the sign from the Wilson interaction would be to propagate a nonnegative correlation between the future time plaquette and another plaquette sharing the cut link, conditioning the other bonds. The following test evaluates that step including the scale of the exceptional configurations. Use **any fixed two distinct plaquettes** \(a,b\) of the six around a link \(e\) of given orientation, for instance the future one in (17) and one of the spatial ones. Denote the six oriented staples by \(h_l\) so \(h_e=\sum_l h_l\) and the plaquette readings are \(p_l=u_e\cdot h_l\). The choice of orientation puts \(u_e\) first, using cyclicity and real trace of an inverse. Let \(K_e\) be the covariance of \(p_a,p_b\) when **only \(e\)** is integrated.
\[
 K_e=b_\parallel(n\cdot h_a)(n\cdot h_b)
       +b_\perp(P_{n^\perp}h_a)\cdot(P_{n^\perp}h_b).              \tag{25}
\]

**PROVED · actual Wilson law, including conditional boundary data.** At large positive \(\beta\), in a four-dimensional box of \(N_b=\lceil\beta\rceil\) vertices per side, average over base points with distance at least four lattice units from the faces. There exist \(c,c'>0\), independent of the exterior, period and large \(\beta\), such that
\[
  \operatorname{avg}_e\Pr(\beta^2 K_e\ge c\mid\mathrm{outside})\ge c',
 \qquad
  \operatorname{avg}_e\Pr(\beta^2 K_e\le-c\mid\mathrm{outside})\ge c'.       \tag{26}
\]
One can require in both events that **all six** plaquette defects \(1-p_l\) are at most \(C/\beta\) for a fixed \(C\). Outside means fixing all bonds except the ones with both endpoints in the box. The estimate holds whenever the box with a collar fits without identifications. It therefore applies on the matched trajectory at fixed physical period by N/LatticeFields.lean:49–56, since \(\beta\) grows only logarithmically with the inverse mesh. In particular the box can be kept clear of any prescribed finite separated train for the experiment. The test is at the scale of the actual changing bare parameter. It is not a calculation at a strong-coupling endpoint.

**Proof, uniform energy control.** Put \(s=N_b\) and let \(V\) be the sum of the plaquette defects meeting an internal link. At fixed exterior retain exactly this action. For the normalized product Haar prior on the internal bonds write \(Z(b)=\int e^{-b V}\). There are \(4(s-1)s^3\) internal links and at most \(C s^3\) touched plaquettes that are not entirely internal, each costing at most two. For a lower bound on \(Z(\beta)\), gauge-fix a spanning tree for the purely internal plaquettes. This step just integrates the tree variables first with the corresponding changes of variables on the other links. At fixed tree links the latter are left and right Haar translations determined by transport along the tree from a fixed root. The boundary cost has already been bounded uniformly. Restrict each of the remaining \(m=4(s-1)s^3-s^4+1\) links after this change to a ball of radius \(\beta^{-1/2}\) about the identity. It has Haar volume at least \(c\beta^{-3/2}\) by the round volume element. All internal plaquette defects are \(O(1/\beta)\) by the triangle inequality on the group and \(1-\cos r\le r^2/2\). Thus
\[
 Z(\beta)\ge e^{-C(s^4+\beta s^3)}(c\beta^{-3/2})^m .
\]
For the upper bound on \(Z(\beta/2)\) discard everything except internal plaquettes containing the time direction. Hold time bonds fixed. Each spatial base edge has a chain of spatial copies at successive times. Integrating these from the last copy backward costs one identical single-link factor per retained plaquette by Haar invariance. Each factor is at most \(C\beta^{-3/2}\) by integrating \(e^{-(\beta/2)(1-\cos r)}\sin^2 r\) and using the quadratic lower bound on \(1-\cos r\) on \([0,\pi]\). There are \(m'=3(s-1)^2s^2\) such plaquettes. Hence, by Jensen under the conditional Wilson law,
\[
 \tfrac{\beta}{2}\mathbb E_\beta V
   \le \log\frac{Z(\beta/2)}{Z(\beta)}
   \le C(s^4+\beta s^3)+(3/2)(m-m')\log\beta
   \le C' s^4 ,
\]
since \(m-m'=2s^3-3s^2+1\). This use of a tree in the lower bound avoids a spurious full-volume logarithm.

For each interior \(e\) take the finite neighborhood of all plaquettes containing \(e\) or either of the two opposite parallel links in \(a,b\). Its overlap over the chosen base points is bounded. The volume estimate and Markov's inequality give a fixed \(C_0\) for which, averaged over \(e\), with probability at least \(1/2\) every defect in this neighborhood is at most \(C_0/\beta\). Call this the good event. In particular \(|h_l-u_e|\le\sqrt{2C_0/\beta}\).

**Proof, the transverse covariance.** As \(\lambda\to+\infty\),
\[
          \lambda^2 b_\parallel\to3/2,\qquad
          \lambda b_\perp\to1 .
\]
Indeed \(z=\lambda(1-x)\) has density proportional to \(e^{-z} z^{1/2}(2-z/\lambda)^{1/2}\) on \([0,2\lambda]\). Dominated convergence for the first two moments and integration by parts give limiting mean \(3/2\), second moment \(15/4\). Use \(1-x^2=2z/\lambda-z^2/\lambda^2\) for the other limit. Write \(X_l=\sqrt\beta P_{u_e^\perp} h_l\) and \(\bar X=\sum_l X_l/6\). On the good event, or with any fixed larger constant in that event, \(H\to6\) and
\(\sqrt\beta P_{n^\perp}h_l=X_l-\bar X+O(\beta^{-1/2})\) uniformly, by expanding a unit vector about \(u_e\). Thus (25) gives
\[
          \beta^2 K_e=\frac1{24}
             +\frac16(X_a-\bar X)\cdot(X_b-\bar X)+o(1).          \tag{27}
\]

Now hold \(u_e\) and all links except the two opposite parallel links fixed. Each \(h_a,h_b\) uses just its own one of these, by left and right translations and possibly inversion. They do not occur in the other four staples. The transformations
\[
       h_a\mapsto e^{A k/\sqrt\beta}h_a,\qquad
       h_b\mapsto e^{\pm A k/\sqrt\beta}h_b
\]
for a fixed unit imaginary quaternion \(A\) are conditionally Haar preserving. Take \(k\) large and fixed. The changes to \(X_a,X_b\) on the good event are \(k A u_e,\ \pm k A u_e\) up to \(o(1)\), uniformly as \(\beta\to\infty\). In the plus case the centered dot product in (27) has leading term \(4k^2/9\), and in the minus case \(-k^2\), with errors \(O_{C_0}(k+1)+o(1)\). Choose \(k\) first so these force the two strict bounds, then \(\beta\) large. Each moved link travels distance \(k/\sqrt\beta\). The only affected plaquettes were covered by the good event, so their new defects are at most \(C(C_0,k)/\beta\) by the same group distance bound. The ratio of Boltzmann weights on the image to the original is at least \(e^{-C'(C_0,k)}\). Injectivity and integration give (26). This estimate tolerates arbitrary exterior configurations, and hence arbitrary nonnegative reweighting confined to the exterior with positive finite normalization.

**PROVED · consequence for this attempt.** The transverse contraction in (25) can defeat the radial one even on plaquettes within a constant times the weak fluctuation scale. A rule throwing away all unfavorable signs for individual conditioned plaquette pairs as a vanishing fraction of weak cells is false at this scope. The positive sign also occurs. The estimate is about frequencies in the gauge law and supplies neither a lower nor an upper fraction of the squared *filtered* mark on these cells. In (17) the other entry is the full signed \(Y\), and the covariance is over the future, not over just \(e\). Replacing that covariance by (25), or deleting the unfavorable cells in a norm without estimating the change of the projection, would be unjustified.

### 5.2 Can the Ward terms drive these variations?

**PROVED.** There are two different identities to test. On each Wilson slice \(G_i\) is invariant under lattice gauge transformations on that slice. This follows by the same change of variables in numerator and denominator of its future integral, using the invariance of all marks and the ability to extend arbitrary boundary gauges. Infinitesimally, with left gradients \(C_e\) of (17), at every site \(z\) on the near cut this gives
\[
        \sum_{e\,:\,\mathrm{tail}=z} C_e
       -\sum_{e\,:\,\mathrm{head}=z}\mathrm{Ad}_{U_e^{-1}} C_e=0.
\]
The expression follows by differentiating \(U_e\mapsto g_z U_e\) or \(U_e\mapsto U_e g_z^{-1}\). Thus summing the gradients against a gauge change gives exactly zero. In particular this identity has no source term proportional to the shear. Even an unconditional vector average of a single \(C_e\) is zero by adjoint invariance at its base. The conditional means in (21) must be taken before squaring as written. There is room for a nonzero divergence-free response.

In the continuum, the implementer concerns **spacetime** translations and rotations. An integrated translation or rotation enclosing an entire pair gives zero on its vacuum expectation by common translation invariance or scalar rotational covariance. With a window around one mark, N/StressTensor.lean:41–55,83–91 gives a derivative of the two-point function for translation. It includes the part of the window separating the marks. It would be necessary to recover the stress on the outgoing side alone with the right transverse polarization. On that side the tensor is conserved. In the rest frame the divergence fixes time components, whereas the desired reading pairs the spatial traceless part with \(G\). This leaves a specific question about varying the transverse part even when the one-mark source term has been kept.

**PROVED · test at the level of the three-stress Ward equations only.** One can vary that very on-shell reading in a homogeneous solution, even imposing permutation symmetry, Euclidean covariance and convergence of the relative integral. Here is the calculation to check for a possible extra zero from the two trace contractions. Use Euclidean bilinear momenta and suppress the total delta function. For momenta \((-p,k,p-k)\) put
\[
 \begin{split}
 Q(p)&=p^2 I-pp^t,\qquad
 C(p,k)=3(Q(p)k)(Q(p)k)^t-Q(p)(k^t Q(p) k),\\
 D(k,p)&=(k\cdot p)^2 I-(k\cdot p)(kp^t+pk^t)+k^2 pp^t .
 \end{split}
\]
Then \(C\) is transverse at \(p\), traceless and invariant under \(k\mapsto p-k\). The matrix \(D\) is transverse at \(k\) with trace \(2(k\cdot p)^2+k^2p^2\). These follow by multiplication using \(Q^2=p^2Q\). Add to a formal three-tensor correlator
\[
 C(p,k)\otimes D(k,p)\otimes D(p-k,p)
        \ f_m(p) g_M(k) g_M(p-k)
\]
and the two cyclic choices of the distinguished leg. Here fix \(t=1\) by choice of units for the test, \(1/2<m<1\), \(M>20\),
\(g_M(k)=(k^2+M^2)^{-20}\), \(f_m(p)=g_M(p)/(p^2+m^2)\).
The position kernel with any fixed small number of derivatives needed here is an ordinary function by absolute integration. Every divergence vanishes, including distributionally, and the angular momentum flux vanishes by symmetry of the indices. Thus it adds zero to the Ward fluxes, without changing the two-point source. Tracing the two incident tensor slots kills both cyclic additions and leaves the first term with the two traces displayed above.

To check the ordered reading, take the center time separation positive, Fourier variables \(p_4\) for that separation and \(u=k_4-p_4/2\) for the relative time, with phases \(+i p_4\) and \(+iu\) times their respective times, and negative spatial phases. For \(|\mathbf p|\le2\), shifting \(p_4\) at fixed real \(u\) to imaginary part 4 crosses just the outgoing pole \(p_4=iE_m\), \(E_m=\sqrt{m^2+|\mathbf p|^2}\). The other factors have masses at least \(M\) and the powers justify the contour shift. The remainder decays at least as the exponential of minus four times the center separation at fixed relative coordinates. Test the coefficient of this isolated pole. Its relative Fourier kernel is analytic in \(|\operatorname{Im}u|\le4\) with integrable derivatives of more than sufficient order also in the spatial relative frequency. Hence its relative time transform decays at least as \(e^{-4|\tau|}\) with integrable spatial decay. The centered angular multiplier is even under simultaneous negation of time and space and so is this pole coefficient by interchange of the scalar slots. The ordered integral is half the bilateral one. Fourier inversion and the convergent bilateral Laplace transform evaluate it at \(k_4=i k^0\), incident spatial momentum \(\mathbf k\) of (D), with \(p_4=iE_m\). This uses only the explicit rational kernel.

At the null limit \(p^2=-m^2,\ k^2=(p-k)^2=0,\ k\cdot p=-m^2/2\). Each traced \(D\) gives \(m^4/2\). In the outgoing rest frame the spatial \(C\) is \(3m^4(\mathbf k\mathbf k^t-I|\mathbf k|^2/3)\). Its signed average is a strictly positive multiple of \(G\). Neither the scalar factors nor the residue vanish. The overlap with the outgoing shear is nonzero on a patch, with a choice of overall sign. Equivalently transport by the complex orthogonal matrix obtained by Wick conversion of the rest boost, since all contractions are polynomial tensor contractions times functions of invariants. There is no angular zero forced on this component at equal virtualities. Changing the sign changes this part of the reading with no change of Ward source. This tests only a proposed inference from the Ward equations, **not** positivity, the Wilson OPE or the existence of another quantum state. It explains exactly why the uncompensated derivative of a scalar two-point function cannot be booked as the missing signed shear.

### 5.3 Apply the estimates to the surviving case

**PROVED implications, GUESSED case.** A concrete remaining possibility to test is
\[
  S_j\text{ bounded above and bounded away from zero at late }j,\qquad
                 \mu((0,x])\le Cx^5\quad(0<x<1).                   \tag{28}
\]
For the first part a constant spin-two density \(d\rho=a\,ds\), \(a>0\), on a neighborhood of zero gives precisely a constant by (5.1), with no null contribution needed. The two spectral conditions here refer to different rotation types. This is numerical spectral behavior, **not** an asserted spectrum of any Wilson state. The question is whether the new bounds would exclude a state with this behavior.

Take \(D>8\) also above the required polynomial exponents. Under the scalar bound in (28), \(F_j\le Ct^{-4}\) by (5.9) as in §3.5. The tail definition in (5) gives \(L_j(d)\le C(d/t^2)^{5/2}\) by splitting at \(C_1 2^l d/t^2=1\), taking \(B\) large as specified. Consequently (6) at \(R=1\) is \(O(t^{-8})\), since the dyads now sum as \(\sum d^{1/2}\). The same is true for the part of \(C_{j,\epsilon}(1)\) outside the full ball of radius \(t\) by the separated four-point bound. Thus on this case one has the stronger localization
\[
  \sup_\epsilon\|B_{j,\epsilon}-B^{<t}_{j,\epsilon}\|\le Ct^{-8},
 \qquad
 \sup_\epsilon\|B^{<t}_{j,\epsilon}\|\le C/t .                       \tag{29}
\]
The second estimate is (13). In fact the sum of the individual annular norm bounds in (13) is of that order. All these estimates permit the calibrated short part (1). They imply \(m_j=j\) eventually, \(P_j\le Ct^{-8}\) and \(P_j^{\rm all}\le C/t\) by (20)–(22), including (24). In particular every lower experiment far enough out to pay the accumulated comparison is then small even **after** recovering the longitudinal single-link fluctuation. This uses the inequality in the reverse diagnostic direction, bounding the extracted squares by the true squared norm. The local frequencies (26) survive, but their contribution to (17) is multiplied by a connected conditional difference that the frequency bound does not bound below. The gauge divergence permits zero, and the three-stress Ward source did not determine the transverse part.

For \(q_j\) of (23) positive on all these late shells, \(P_j/q_j\to0\) and the deficit ratio tends to one. The upper scale in (29) would give \(\sum A_j<\infty\) and \((1+j)A_j/\log(1+S_j)\to0\). This case passes (5.1)–(5.3) as size bounds with suitable constants, (W), the upper and lower estimates here and the short-distance **cost** on these shells. It is not a construction satisfying the field equations or matching. Establishing (28) on the selected state would prove that this vacuum is gapless and refute L for this choice. I have proved neither of its two infrared assertions. The more general unresolved case already includes any gapless alternative satisfying (12), without regularity of \(\rho\) or a pointwise floor. No physical conclusion about weak U(1) follows unless the stipulated decoupling or appropriate quantitative behavior is proved for it.

### 5.4 Combining the two lower readings without a sign loss

**PROVED.** There is one last way to use (1) in the presence of the Wilson squares. For \(S_j>0\) and either choice of \(V\) in §4.1 take
\[
       d_{j,\epsilon}=\langle z_j,V\rangle,\qquad
       V_\perp=V-d_{j,\epsilon}z_j.
\]
Use the inner product linear in the second slot. The scalar here requires only a stress and a pair on a bounded separation set with the outgoing filter. It can be obtained by the same heat multiplier approximation and polarization of finite Gram expressions. In particular \(z_j\) itself has the approximation of §4.1 with a single stress and its smooth tensor multiplier. Apply (17)–(24) to the *difference* of the two word approximations for \(V_\perp\), multiplying the whole difference by the phase polynomial. Call its lower reading before the null limit \(J^\perp_{j,\epsilon}\). Then
\[
   L_{j,\epsilon}^2=
   \max\{J_{j,\epsilon},\ |d_{j,\epsilon}|^2+J^\perp_{j,\epsilon}\}
   \ \le\ \|V\|^2 .                                                \tag{30}
\]
This is orthogonality in the selected Hilbert space after (20), with no assertion of orthogonality at finite cutoff. For \(S_j=0\) set the clipped lower measurements to zero. In both versions of (22) and in (23) replace \(\sqrt{J_{j,\epsilon}}\) by \(L_{j,\epsilon}\). This retains every proved lower term and can use the stress and a different outgoing component on the same shell. In the undeleted version the small-radius part of \(d_{j,\epsilon}\) has the sign and size of (1). The rest is added as a **complex amplitude**. In particular (30) does not add that positive contribution in quadrature with the larger radii. On (28), (29) and the growing cutoff comparison bound even this strengthened deleted measurement by \(Ct^{-8}\) after the lower limit, and the undeleted one by \(C/t\). Thus neither the longitudinal link component nor the component perpendicular to \(Z_j\) has removed the deficit.

## 6. Scope of the return

**ARGUED · What distinguished the theory.** The simple-color field space and the matched trace coefficient buy (1), including its sign. The product photon misses the photon stress there. The second genuinely law-dependent step is the future-plaquette derivative (17) with its price (18)–(24). At a fixed cut this is the response to rotating actual boundary links of the normalized Wilson integral. The weak-coupling calculation (26) tests a local attempt to make that response have a specified sign. Neither an unweighted action variation nor bare gauge invariance supplies a surviving signed response after the projection and the soft limit. The translation Ward identity alone leaves the part calculated in §5.2 free at the level of the flux equations.

**ARGUED · Exhaustion at the scope of PLAN:187–191.** I have not proved L, refuted it on the witness or proved a direct gap. I report exhaustion of the specified calculations in this author job, subject to the independent check. There is no resource interruption. The outstanding physical inequality is still
\[
 \forall\delta>0\ \exists c_\delta>0,\ J_\delta<\infty\
 \forall j\ge J_\delta:\quad S_j\ge\delta\ \Longrightarrow\
 (1+j)\min\{S_j,\liminf_{\epsilon\downarrow0}\|B_{j,\epsilon}\|^2\}
                         \ge c_\delta\log(1+S_j).
\]
For the signed conditional approach the precise unpaid quantity is the size of (17), after combining all the relative placements in \(Y\), relative to the simultaneous variations (18) or to the conditional projections (24), together with the stress projection in (30). For example even the sufficient strict deficit bound following (23) is unpaid. No proved lower number independent of these remaining measurements improves zero on every occupied shell. Finiteness of the scalar sum (12) would work in the opposite direction under gaplessness. I have neither a mechanism ruling out that combination nor an evaluation establishing it. Even divergence of (12) would not bound the desired absorption below. The ordered integral calculation, derivative and curvature bounds, radial and transverse projections, sign test, Ward test and combined estimate have all been applied to the remaining case. I have no further specified calculation that discriminates it. This is a limitation of the methods tried. It gives no no-go statement about Yang–Mills and no exact-scope negative verdict on L.

**CITED · Disposition.** Hold U under PLAN:188–191. No change to the yardstick of LANE/FINISH.md:73 and PLAN:25. The signed bare SU(2) endpoint on the specified even tori of minimum period 26 is \(816009490/10^9\). The effective classes have no certified weak handover. The weak endpoint remains existential \(y_F>2^{2800}\). The local large-\(\beta\) statement (26) is not a band endpoint or a bound on the crossover. No other group, central form, existence, identification, UV or nontriviality obligation is discharged by this return. It makes no strict-weakening claim. No further job is dispatched here.

## 7. Verification record

**CHECKED by the Lean 4.36.0 kernel, finite algebra only.** The file is ym4d-L-2581/Lower.lean. The script run.zsh in that directory pins the toolchain and runs one thread with the requested 4000 memory flag. Before each invocation memory_pressure gave 80% free and the validated lsof process inventory had zero other Lean processes. See preflight.log and the two empty inventory diagnostic logs. The first invocation L01 failed to elaborate a total-order split in the deficit check and had an unused hypothesis warning. Its diagnostic axiom listing for that failed declaration is invalid. I replaced the calculation by homogeneous integer inequalities after clearing denominators and removed the unused premise. I added algebra checks for the transverse tensor and quaternion second derivative. L02 exited zero, with 20 declarations and the axiom reports below. The final source has no admitted proof or native decision procedure.

These checks cover finite weight and symmetry calculations, exponent accounting, the deficit inequality after clearing denominators, reversal and centering algebra, plaquette and boundary counts, quaternion algebra, limiting constants and polynomial tensor contractions. They do not check continuum arguments, conditional expectation estimates, the underlying construction, L or the gap. The written proofs are my own and have not received C(L).

**CITED · Runs.** All L01 and L02 source copies, exit files, logs and the single checkpoint are in ym4d-L-2581/. A git revision probe failed because the staged folder has no git metadata. Source digests identify these copies instead. No SSH, external reading, numerical scan, base verification, repository edits, commits, pushes, messages to others, account creation or spending. No unreviewed checker additions used.

**CITED · L01.log, failed run, verbatim**

~~~text
'WilsonLower.jet_weights' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.edges' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.residual_orders' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.boost_costs' depends on axioms: [propext, Classical.choice, Quot.sound]
Lower.lean:29:44: warning: Variable name `hk` is not explicitly referenced.

Hint: The binding can be removed (if unused) or named `_` (if used implicitly). Alternatively, prefix the name with `_` to silence this warning:
  [apply] _hk

Note: This linter can be disabled with `set_option linter.unusedVariables false`
'WilsonLower.dyadic' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.taper_slack' depends on axioms: [propext, Quot.sound]
'WilsonLower.mass_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.adaptive' depends on axioms: [propext, Classical.choice, Quot.sound]
Lower.lean:48:8: error: Function expected at
  le_total
but this term has type
  ?m.51 ≤ ?m.52 ∨ ?m.52 ≤ ?m.51

Note: Expected a function because this term is being applied to the argument
  0
Lower.lean:48:2: error: Tactic `cases` failed: major premise type is not an inductive type
  ?m.54

Explanation: the `cases` tactic is for constructor-based reasoning as well as for applying custom cases principles with a 'using' clause or a registered '@[cases_eliminator]' theorem. The above type neither is an inductive type nor has a registered theorem.

q p a e : Rat
he : 0 ≤ e
ha : p - e ≤ a
x✝ : ?m.54
⊢ q ≤ a + max 0 (q - p) + e ∧ (p ≥ q → 2 * a < q → q < 2 * e)
'WilsonLower.deficit' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]
'WilsonLower.reversal' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.centered' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.plaquette' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.cut_counts' does not depend on any axioms
'WilsonLower.tree_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.rotor' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.weak_constants' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.transverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.incoming' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**CHECKED · L02.log, successful run, verbatim**

~~~text
'WilsonLower.jet_weights' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.edges' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.residual_orders' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.boost_costs' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.dyadic' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.taper_slack' depends on axioms: [propext, Quot.sound]
'WilsonLower.mass_shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.adaptive' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.deficit' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.reversal' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.centered' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.plaquette' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.cut_counts' does not depend on any axioms
'WilsonLower.tree_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.rotor' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.weak_constants' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.transverse' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.incoming' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.tensor_leg' depends on axioms: [propext, Classical.choice, Quot.sound]
'WilsonLower.second_turn' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

RESULT: PROVED in writing conditional on the stated inputs, pending check, a sharper short-radius calibration, a bound on the full response error down to the null boundary in terms of scalar spectral weight, a positive Wilson lower estimate with interference and exceptions, and both signs for the local conditioned plaquette covariance at weak coupling. The estimates still admit the full deficit. L and the gap are neither proved nor refuted. The first unproved step is a sufficient long-distance spin-two response to the two traces on the occupied shells of this selected SU(2) vacuum. Author calculations exhausted under PLAN §3 rule 3. Hold U.
