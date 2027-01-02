# 25 December 2026 · What survives a change of scale?

**ARGUED · Proposed expert prompt in the spirit of Antti Kupiainen, written for this scan**

Build a dated census from primary records, then test each promising theorem against the first inequality it would have to prove. Keyword searches miss transferable ideas, citation rankings miss new work, and a list of AI-assisted papers tells us little about which estimates survive a change of scale. Teach the mechanism, track every constant that depends on the cutoff, and give the cheapest decisive counterexample or test. Separate a quiet publication day from a gap in coverage.

**ARGUED · Question to put first.** Keep the Clay target. “One estimate left” can describe a particular route only. Which estimate on a specified class of gauge-invariant observables survives both removal of the regulator and passage to infinite volume, and which independent witness prevents the limit from becoming trivial? Test SU(2) first where the record gives quantitative ways to fail. A single group cannot discharge the universal quantifier.

**CHECKED · Best lead.** [Boston's updated half-shift argument](https://raw.githubusercontent.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/ecfd02bb316d5c9abec0ad3da2c6ea2a5952bf52b9373dbe080f7411e0563957/The%20mass%20gap%20of%20four-dimensional%20Yang-Mills%20theory%20from%20the%20Wilson%20lattice%20-%20Edwin%20Boston%20III%20-%202026-12-12.md) in §15 lets the team aim for a larger error. A bound of \(1/10\) on the full fold at \(D\) gives the November route's \(1/46\) at \(32D\) and the SA route's \(1/100\) at \(64D\), at the same coupling. Observe the respective size restrictions. Sections 5 and 10 propose two ways to supply that input. Equation (10) gives a signed plaquette test along a single sequence of couplings. **I found no proof of the missing cutoff-uniform Wilson estimate.** No paid access or new account was needed for these results.

**CHECKED · The most direct find is about the question itself.** [Ohta, §§III–V](https://arxiv.org/pdf/2612.40437#page=5) gives a route to the finite upper end of the mass condition for the accepted October construction. The open end is strict positivity. Do not infer either end just because a boundary-value integral evaluates to zero. I would make linearity in each field argument explicit in the specification, and ask separately for the bound on the entire vacuum representation.

**CITED · Target.** In [Jaffe and Witten, §4 and footnote 1](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) a solution must identify Yang–Mills through renormalized local curvature fields, short-distance physics, stress tensor and operator products. For each compact simple group fix the theory, units, vacuum and Hamiltonian. Require
\[
       E_H((0,\infty))\ne0,\qquad E_H((0,m_*))=0\quad\text{for some }m_*>0 .
\]
The infimum of the nonempty positive spectrum is then finite and positive. No isolated pole is required. A proof for one phase needs that phase to support the required fields and axioms.

**Reading key.** PROVED attributes a result to a paper within its stated hypotheses. CITED gives external or lane inputs. CHECKED identifies my reading, comparisons and algebra. ARGUED marks a proposed transfer or inference. None is a new Lean receipt. The [cards](tools/) give reusable statements. The [queue](work/ai-papers.tsv) concerns provenance, independently of my recommendations.

## Which inequality would change the answer?

**CITED · Use the December 25 roadmap.** See `ROADMAP.md` §§1–2, `library/pressure-check-carbon.md` §§4.6, 5, 6.1 and `library/one-coupling-check-carbon.md` §3. A finite-volume question permits a loss proportional to spatial volume. That makes it a better first test for an extensive estimate. Fix the November construction and its tuning. For time extent \(n=u/a_K\), spatial side \(l=L/a_K\), use *untwisted* Wilson partition functions at the same matched \(b_K\). Write
\[
 p_K(u,L)=2\log Z(n,l^3)-\log Z(2n,l^3)
         =-\log\operatorname{Tr}\rho_n^2,\qquad \rho_n=T^n/\operatorname{Tr}T^n .
\]
Here \(p_K\) is dimensionless. It differs from thermodynamic pressure per unit volume. With positive transfer operator, \(M_n=\operatorname{Tr}(T/\lambda_0)^n\), one has \(\log M_n\le p_K\le2\log M_n\) since \(1\le M_{2n}\le M_n\). This counts every sector with multiplicity.

**CITED · A concrete sufficient budget.** In the notation of that check, fix admissible \(\varepsilon,D,S^*\) and \(0<\mu<1\). At one admissible depth \(K\ge K_1(D)\) and \(u,L\in4\mathbb N\) require
\[
 u\ge\max(u_0^{\rm BB},l_{\rm adm},\mu^{-8/\varepsilon}),\quad L\ge4u,\quad
 uL^3+u^{4+\varepsilon}\le c_1a_K^{-D},\quad
 p_K\le c_0(L/u)^3u^{-\varepsilon}. \tag{1}
\]
Here \(c_0=c_{\rm BB}\mu^8/13,\ c_1=\min(c_0/(8C),1/(4C))\) use that comparison's constants. Under the recorded hypotheses, including the two-cutoff estimate, box axioms and construction inputs, the phase weight with spectrum in \((0,u^{-1-\varepsilon})\) is below \(\mu\). This suffices to obtain a phase. The check relies in part on readings of construction prose. I have not certified those inputs. A bound of the order of \(T_{\rm phys}^4\) alone still allows radiation. The last factor \(u^{-\varepsilon}\) in (1) matters.

**CITED · Also keep the sharper trace test.** On the Sussman–Alpöge (SA) family fix the common construction constants and \(0<g_0<\delta\), then one integer \(r\ge1\). At infinitely many prescribed cutoffs \(k\), set \(D=rL_{\rm SA}^k,\ \beta_k=\mathrm{betaAt}(L_{\rm SA},M,k,g_0)\). Seek
\[
 h=2\log Z(D,(2D)^3)-\log Z(2D,(2D)^3)\le 1/100. \tag{2}
\]
Haar probability per link, weight \(\exp[-\beta\sum_p(1-\operatorname{ReTr}U_p/2)]\). Existence of such a side is equivalent up to one doubling to the cubic \(\Phi_2\) seed. A sufficient split asks for neutral excited trace at most \(1/2\) and average twist ratio at least \(3/4\) at the same time \(u'\ge3,\ 16u'\le D\). October's single-phase neutral route and November's cube and link criteria have their own hypotheses. See `committee-Y/BRIEF-2483.txt` L16–37 and `library/cmtey-crux-fable-check.md` §8.3.

**CITED · Tests for a false saving.** The strong result in `FINISH.md` L73–75 covers bare \(|\beta|\le0.816009490\), even periods at least 26 and arbitrary signs. The weak threshold \(y_F>2^{2800}\) is existential. The effective-action allowance near the strong endpoint is extremely small. The old twist comparison pays transverse area, the surface bound needs nonwrapping, flat-field curvature is not typical curvature, and the corrected pure-electric example retains a volume of excitations. See `library/cmtey-crux-fable.md` §§3,8, its check §8, `library/cmtey-crux-neon.md` §4 and its check §§8,10. `library/opus56-no-new-light.md` §§0,5.3 warns that a centre test can miss a photon seen by adjoint observables. Its later claims of short-distance bounds are unreviewed. Count a neutral spectator, keep all phase labels, and track losses out to order \(\exp(3\pi^2\beta/11)\) spacings on the SA scale.

## 1 · [A zero-field test for finite mass](tools/zero-slot-mass.md)

**PROVED · [Shigemi Ohta, III.1–III.3, V.2](https://arxiv.org/pdf/2612.40437#page=5).** A centred trace field has a strictly positive normalized two-point amplitude as the time separation shrinks. If inserting zero gives zero, this field cannot vanish. If there were no positive energy, the forward cone would put the entire momentum spectrum at the origin. Every state would then be translation invariant. Uniqueness of the vacuum leaves one dimension. Centring makes the field operator zero there. Faithfulness and injectivity contradict its nonzero label.

**CHECKED · Where to look in the formal statement.** At [319ecd52, ChallengeSpec](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/ChallengeSpec.lean#L24-L48), the label embedding is linear. The correlation takes a tuple of dependent pairs and returns a number. Its type alone does not impose linearity. [The boundary clause](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/ChallengeSpec.lean#L134-L144) contains a limit of integrals without a separate integrability premise. I traced [the solution](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/Solution.lean) to [the actual constructor](https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/submission/HierarchyBridge.lean#L27-L42). I rely on V.2 for its multilinearity. The [formal files](https://doi.org/10.5281/zenodo.25511230) and the paper's axiom report were not replayed.

**PROVED · Why the shortcut fails, IV.3.** At two insertions the time difference \(w\) lives in a half-plane. At a dense sequence of spatial and real-time centres \((p_k,x_k)\), choose
\[
 A_k(w)=i\epsilon_k/(w-x_k)+i\epsilon_k/(w+x_k)-1,\qquad
 0<\epsilon_k\le\min(|x_k|/2,1/(k+1)).
\]
Use spatial factors \(\exp(A_k(w)/|s-p_k|^2)\), set to zero at the centre. On the positive imaginary axis the real part of \(A_k\) is at most \(-1/2\), so the factors are flat there at the centre. Near \(x_k\) at small positive height it can exceed one. Only finitely many centres can be active at each height. Rapidly decreasing positive coefficients preserve smoothness on the Euclidean section. A single active centre forces nonintegrability on any fixed nonzero product test once the height is small enough. An integral defined as zero on that failure then returns a spurious zero boundary value. The one-insertion case has no such boundary in its time variable.

**ARGUED · Decision.** Keep the explicit zero-slot test for each new construction. Do not reopen finite mass on the cited hierarchy merely because this uniqueness route fails. The example refutes an analytic inference. It leaves the implication from the full axioms open. The hard question is still how to exclude weight *arbitrarily close* to zero.

## 2 · [Keep both terms when changing the width](tools/finite-size-excess.md)

**PROVED · [Richardson, §§1–3](https://github.com/richardsondx/yang-mills-one-box/blob/04f6fce9c833651acf2d68b0580b257b439f9780/ONE-BOX.md).** The public release is dated the 25th, the note the 22nd. Suppress two fixed widths. Assume interchangeable periodic axes and a positive trace-class transfer in either direction. Write \(X(a;t)=\log M_t\) for spatial width \(a\), time \(t\), and \(g(a)=\log\lambda_0(a)\). Then
\[
 C(a)=g(a)-a\lim_b g(b)/b=\lim_b X(b;a)/b\ge0,\quad
 X(b;a)-X(a;b)=bC(a)-aC(b).
\]
Indeed \(\log Z(a,b)\) is convex in either length by the trace expansion. Division by \(b\) and passage to the limit give convexity of \(g\). Axis exchange and \(X\ge0\) bound \(g(b)/b\) above, so its limit exists. Exchange once more to obtain the first equality. This also makes \(C\) decreasing in the weak sense. Thus \(Y=X(4a;a)\le4X(2a;a)=4X\). The useful feature is that the ground energy cancels between *different* widths.

**CHECKED · A saving in the [companion's §1](https://github.com/richardsondx/yang-mills-one-box/blob/04f6fce9c833651acf2d68b0580b257b439f9780/THRESHOLD.md).** It bounds \(Y-2X\) by \(X(4a;2a)\). Keep the last subtraction. Exactly
\[
 Y-2X=X(a;4a)-2X(a;2a)+\tfrac12[X(4a;2a)-X(2a;4a)].
\]
The first difference is nonpositive. With \(F(y)=\log(1+(e^y-1)^2)\), squaring each excited weight gives
\(Y\le 2X+\frac12 F(Y)\le 2X+\frac12 F(4X)\).
This needs no root choice or grid monotonicity. As a check, the combination \(2aC(2a)-aC(4a)\) is exactly half the exchange at \((2a,4a)\). Ground multiplicity is counted after selecting a single top vector.

**ARGUED · Decision.** Keep as a comparison. The direct method below eliminates the top eigenvalue altogether. The release does not deliver small \(X\) on the tuned four-dimensional lattice. An exactly degenerate vacuum already costs \(\log 2\). Reject any version putting only the propagating states into \(X\).

## 3 · [Half-period translations and purity](tools/half-shift-purity.md)

**PROVED · [Trowbridge, §§2–3](https://github.com/aarontrowbridge/YangMills/blob/ded8bcc84ac2ef405f64bb86e6502f3c60439f50/threed/sector_tests.tex#L42-L89), ordinary periodic sector.** Put a translation through half of any even side into the time trace. These commuting involutions split it into positive sector sums by a finite Fourier transform. In three dimensions four sectors each carrying at most \(x\) in excited weight, in units of the leading weight, give at most \(4x^2\) after time doubling. Combining them first would allow \(16x^2\). The geometry is unusually good. With periods \(u=(t,a/2,hb/2),v_1=(0,a,0),v_2=(0,0,b)\), \(h=0,1\), the periods transverse to the new time are generated by \(2u-v_1-hv_2\) and \(v_2\). Thus the new time is \(a/2\), the widths \(2t,b\), and the shift \(t,hb/2\). Arbitrary translations would change the family of shapes.

**CHECKED · A four-dimensional version requiring no fitted vacuum.** Use no magnetic or electric twists here. The same subtraction works with one more transverse side. On even spatial widths write \(Z_t(v)=\operatorname{Tr}(T^t\tau_v)\) for the eight choices of half shifts \(v\in\mathbb F_2^3\). Let \(w_i=\lambda_i^t/Z_t(0)\). Compute
\[
 s_g=\tfrac18\sum_v(-1)^{g\cdot v}Z_t(v)/Z_t(0),\qquad
 q_g=\tfrac18\sum_v(-1)^{g\cdot v}Z_{2t}(v)/Z_t(0)^2 .
\]
These are precisely \(\sum_{i\in g}w_i,\sum_{i\in g}w_i^2\). Set \(q=\sum_gq_g=e^{-p(t)}\). Then
\[
 e^{-p(2t)}\ \ge\ 
 \frac{1}{q^2}\sum_g\left[q_g^2-\tfrac12(s_g^2-q_g)^2\right]_+ .\tag{3}
\]
Subtract the distinct pairs from each square \(q_g^2\). Their cost \(2\sum_{i<j}w_i^2w_j^2\) is at most twice the square of \(\sum_{i<j}w_iw_j\). All sums are within one sector. No large-volume limit enters. The right side uses \(t,2t\), never \(4t\). It is a lower bound on purity, hence an **upper** bound on the requested logarithm.

**CHECKED · Independent check of direction and sharpness.** For two weights in a sector the subtraction is exact. For weights \(1-\eta,\eta/m,\ldots,\eta/m\) in distinct sectors, \(m\le7\), (3) gives exactly
\[
 \frac{(1-\eta)^4+\eta^4/m^3}{((1-\eta)^2+\eta^2/m)^2}.
\]
The leading new cost is \(2\eta^2/m\). Merging the sectors loses the divisor \(m\). A massive particle at rest and a lone near-vacuum excitation in the trivial sector give no gain. Always take the better of coarse and refined estimates. Small differences of shifted partition functions need certified errors.

**CHECKED · A usable consequence even with all sectors merged.** Here is my hand calculation, with no novelty or formalization claim. Put \(d_i(s)=2\log Z(s)-\log Z(D_i s)\), where \(D_i\) doubles period \(i\). By (3) with one sector, if \(x=d_i(s)\le 0.167\), then
\[
 d_i(D_i s)\le-\log(1-(e^x-1)^2/2)\le B(x):=\frac{2x^2}{4-4x-x^2}.
\]
Use \(e^x-1\le x/(1-x/2)\) by the power series and \(-\log(1-y)\le y/(1-y)\). To pass between axes use the lane's exact identity
\(d_i(D_j s)=2d_i(s)+d_j(D_i s)-2d_j(s)\)
from `library/cmtew-crux-fable-5-2.md` §2.2. All drops are nonnegative. On a cube start with \(z=h(D)\), take \(b_0=z,\ b_{j+1}=2b_j+B(b_j)\) three times. Then \(h(2D)\le B(b_3)\). Indeed each time a width doubles the extra drop has that axis already at twice the original time. With \(j\) other widths enlarged it costs at most \(B(b_j)\) by induction and permutation symmetry.

For \(z=1/50\) the successive upper bounds are \(0.0403,\ 0.0815,\ 0.167\), then \(B(0.167)<0.017\). These decimal endpoints are rational outward bounds by multiplication. Since \(B(x)/x^2\) increases, scaling \(z\) by \(r\le1\) scales each intermediate bound by at most \(r\) and the output by at most \(r^2\). Thus
\[
 \boxed{h(D)\le1/50\quad\Longrightarrow\quad
 h(8D)\le (1/50)(17/20)^7<1/100.} \tag{4}
\]
This reaches (2) with a single new fixed integer \(8r_{\rm SA}\) on the same subsequence. It does not change the exponential dependence on the cutoff. The numerical improvement here is over the *quoted entrance* in (2). I have not established a best constant.

**ARGUED · Decision after checking the later repository release.** For Wilson boxes go directly to §15. Equation (4) is useful when only rectangular traces are available and there is no geometry for shifted traces. If there are additional quantitative data on shifts, especially at times \(D,2D\) on \((4D)^3\), substitute (3) in the last step. Stop if the only controlled shifts are centre twists, the errors swamp the small sectors, or the work already assumes small pressure on a larger box. A photon remains visible to the full trace.

**CITED · Provenance of the unshifted step.** The pair bound itself is already in the 22 December library card `coupled-purity.md`, following [the periodic chain calculation](https://arxiv.org/html/2610.17090v1). The changes here are the sector-wise subtraction and the four-axis budget. They do not establish a new mass-gap theorem.

## 4 · [Read the excess from a cut](tools/cut-excess.md)

**PROVED · [Lara, G24, theorem and cut identities](https://github.com/Jehu-Lara/yang-mills/blob/128eead22451eaf123e01aa6a4a3ad0e70166c7b/G24/paper/uniform-gap-excess.tex#L45-L72).** This is a converse. In a two-dimensional nearest-neighbour model take real symmetric, positive definite, strictly entrywise positive \(q\times q\) horizontal and vertical weights \(w,k\). On an \(L\)-ring put \(K=k^{\otimes L}, V(x)=\prod_i w(x_i,x_{i+1}), T_L=K^{1/2}VK^{1/2}\). A gap \(\lambda_1/\lambda_0\le e^{-m}<1\) along unbounded even \(L\) forces the excess \(E(L)=\log\lambda_0(L)-Lf\) to tend to zero, \(f=\lim \log\lambda_0(L)/L\). If \(w=k\) and every even ring is gapped uniformly, the paper obtains exponential decay and a successful two-direction test at some fixed aspect ratio.

**PROVED · [The mechanism](https://github.com/Jehu-Lara/yang-mills/blob/128eead22451eaf123e01aa6a4a3ad0e70166c7b/G24/paper/uniform-gap-excess.tex#L128-L149).** In \(n\) consecutive rows, split a bond into two matrix square roots and leave the middle indices open. Normalize and send the time length to infinity at fixed \(L\). The cut matrix \(\sigma_n\) is a density matrix by reading across the ring. Its square closes the two rings crosswise for those rows. With \(\Omega=\Omega_L\) the normalized leading vector,
\[
 \operatorname{Tr}\sigma_n^2=
 \lambda_0(L)^{-2n}\langle\Omega^{\otimes2},T_{2L}^n\Omega^{\otimes2}\rangle
 \le e^{-n(2E(L)-E(2L))}.
\]
At two opposite cuts the corresponding square trace is at least the squared purity of a half ring of \(\Omega\), by projecting onto \(\Omega^{\otimes2}\) after a half-ring swap. The two-cut matrix need not be positive. With decoupling for **fixed** \(n\) and a lower bound on the largest Schmidt coefficient, one can let \(L\) grow and then \(n\) grow. Positive limiting excess is incompatible with these two bounds. The hard lower bound uses [deletion of a column and the Gibbs inequality](https://github.com/Jehu-Lara/yang-mills/blob/128eead22451eaf123e01aa6a4a3ad0e70166c7b/G24/paper/uniform-gap-excess.tex#L162-L204). Inserting the inverse of the free column matrix identifies the two sites and cancels a duplicated vertical weight.

**CHECKED · Failure test.** Tensor \(N\) copies of a fixed model. The gap stays put, the excess multiplies by \(N\), and purity is raised to the \(N\)-th power. A box size deduced from the gap alone cannot be universal. A transverse Wilson plane treated as one spin has growing complexity and no fixed finite \(q\). This converse assumes a gap and cannot be run backwards to produce (1). Take the gluing operation seriously even where the converse fails.

## 5 · [Recover the boundary cost from two ensembles](tools/projected-seam.md)

**ARGUED · Try 2, my first choice for the open estimate.** In `library/opus56-pressure-run.md` §3.2, the slope of a mixed free energy works after sending one spatial length to infinity. In a permitted finite box its intercept includes two expensive cuts. Instead of estimating that intercept as an error, subtract a distinguishability measured *on the cuts*. The following variational test needs no estimate in infinite volume.

**CITED · Geometry.** For (1) use a spatial axis as transfer direction, with even length \(l\) in lattice units. On the same product Haar space of slice links use the two time circles of length \(n\), or join them into one of length \(2n\). In the notation of §3.2 set \(B=P_n\otimes P_n,\ A=P_{2n}\), \(F(w)=\operatorname{Tr}B^{l-w}A^w,\ R(w)=\log(F(0)/F(w))\). Keep the projectors inside the kernels. The common space is the unreduced link space with consistent seam labelling. The physical subspaces need not coincide. Then \(R(l)=p_K\). The older tangent bound is \(R(w)+(l-w)[R(w+1)-R(w)]\), with no subtraction of the intercept.

**CHECKED · Algebra for real, symmetric, strictly positive square-integrable half kernels.** Let \(a,b\) be the kernels of \(A^{l/2},B^{l/2}\) on a pair of boundary slices, with product reference measure \(d\nu\). Then
\[
 F(0)=\int b^2,\quad F(l/2)=\int ab,\quad F(l)=\int a^2 .
\]
Let \(P=b^2d\nu/F(0)\), \(M=ab\,d\nu/F(l/2)\). For a statistic \(J\) of the slice pair, start with finite bins. Omit null bins. Then
\[
 \boxed{\displaystyle p_K\ \le\ U_J
 =2R(l/2)-\log\sum_j\frac{M(J=j)^2}{P(J=j)}.}\tag{5}
\]
Indeed for \(r=a/b\), \(\mathbb E_P r^2=e^{-p_K}\). The squared norm of the conditional expectation is at most this, and equals \(e^{-U_J}\). Equivalently the subtraction is the order-two Rényi divergence of the two observed laws. With all variables retained it is exactly \(2R(l/2)-p_K\). Increasing the observed information decreases the upper bound. A negative certified \(U_J\) would contradict transfer positivity and signals an error in normalization or intervals.

**CHECKED · What one has to exhibit.** A single square-integrable real function \(g\) of the cut data with nonzero overlap suffices. For budget \(\delta=c_0(L/u)^3u^{-\varepsilon}\), ask for
\[
 \frac{(\int ab\,g)^2}{(\int b^2)(\int b^2g^2)}\ \ge\ e^{-\delta}. \tag{6}
\]
Cauchy–Schwarz proves sufficiency. This is also a way to check (5) without dividing by probabilities of rare bins. The optimal \(g\) on the chosen information is proportional to \(\mathbb E_P[r\mid J]\). For fixed independent trial functions \(g_i\), the best left side in their span is \(v^\top G^{-1}v\), with \(v_i=\int abg_i/F(0),\ G_{ij}=\mathbb E_P g_i g_j\), after removing null combinations. To certify a lower bound it suffices to give one coefficient vector, a lower bound on the absolute linear form and an upper bound on its quadratic form. Only the unjoined and half-joined boxes occur on this side of the test.

**CHECKED · How precise?** The lost logarithm is exactly
\[
 U_J-p_K=\log\!\left(1+\frac{\mathbb E_P\operatorname{Var}(r\mid J)}
 {\mathbb E_P[(\mathbb E_P[r\mid J])^2]}\right).
\]
For a diagnostic take \(m\) independent boundary coordinates, \(r=\prod_i r_i>0\), \(\mathbb E r_i^2=1,\ \mathbb E r_i=c<1\). The true cost is zero. Retaining \(j\) coordinates costs \(2(m-j)\log(1/c)\), even though the coordinates have **zero** correlation length. A product trial \(g=\prod_i r_i\) recovers everything. For imperfect local trials the normalized squared overlaps multiply, so the negative logarithms of their individual efficiencies add. This distinguishes a missing extensive counterterm from slow bulk mixing. A bounded number of global labels alone is a poor bet without additional structure.

**ARGUED · First experiment on paper.** In (6) try a product of local factors in a collar around *each* of the two reconnections on both boundary slices, with shared coefficients under transverse translations. Keep the link identifications in the mixed geometry. Average only over gauge transformations preserving both gluings, or work directly with the positive link kernels. Start with a decoupled array of identical transverse cells where the exact single-cell ratio is available. Check cancellation cell by cell, then bound the cost of coupling adjacent cells by expanding the **normalized quotient** in (6). Stop if a fixed positive loss per cell survives, even at second order, or if the proposed factor needs the full joined kernel to compute. At \(L=4u\) the entire allowed cost is \(64c_0u^{-\varepsilon}\). A neutral independent photon still contributes its true pressure even with perfect boundary recovery. No inequality controlling those interacting residuals was found. Full conditioning simply recodes the target. A useful trial must be local enough for both integrals to be bounded separately.

**CHECKED · A sharper rejection test for that experiment.** Write the coupling of cells as \(s\). Suppose \(a_s,b_s,g_s\) are positive, twice differentiable with dominated derivatives in a finite box and \(a_0=b_0g_0\) after rescaling. Write \(U_g\) for minus the logarithm on the left of (6), \(dQ_0=a_0^2d\nu/\int a_0^2\). Then
\[
 U_g(s)-p(s)=s^2\operatorname{Var}_{Q_0}
  \big[\partial_s\log a_s-\partial_s\log b_s-\partial_s\log g_s\big]_{s=0}
 +o(s^2).
\]
Normalize the vectors \(a_s,b_sg_s\) separately in \(L^2(d\nu)\). The squared distance between them is twice one minus their inner product. Their derivatives at coincidence are the common unit vector times the centred log derivatives. This proves the coefficient including its factor of one. A log derivative of a kernel is the conditional mean of the differentiated log weight in that half box. Project the difference of these two scores onto the span of proposed local log factors, constants included. The squared residual is the best possible quadratic coefficient. An extensive residual rules out a volume-uniform termwise estimate with that ansatz. This test alone says nothing about cancellations at the final coupling or uniform control of the remainder.

## 6 · [A local inverse-transfer sum rule](tools/inverse-row-sum.md)

**PROVED · [Lara, sum lemma](https://github.com/Jehu-Lara/yang-mills/blob/128eead22451eaf123e01aa6a4a3ad0e70166c7b/G24/paper/uniform-gap-excess.tex#L110-L126).** In §4 at a gapped length, normalize \(T=T_L/\lambda_0(L)\). Take real local matrices \(b_j\) all symmetric or all skew, with each interval enlarged by one site on either side missing all the other intervals. Then
\[
 \left\|\sum_j (b_j-\langle b_j\rangle)\Omega\right\|^2
 \le\frac{\sum_j\|b_j\|\,\|T^{-1}b_jT\|}{2\sinh m}.
\]
Use \(T^{-1}-T\). It kills the leading vector and is at least \(2\sinh m\) on its complement. Conjugating by the product of site and bond factors expands support by one site. Transposition and commutation identify the two cross terms exactly. Thus one pays for the diagonal alone without summing a decay estimate over distances.

**CHECKED · Kill test.** Even before gauge projection consider convolution on a circle with \(e^{\beta\cos\theta}\), \(\beta>0\). Multiplication by \(e^{i\theta}\) shifts Fourier modes. The inverse conjugate has weights \(I_j(\beta)/I_{j+1}(\beta)\sim2(j+1)/\beta\), from the leading factorial series term at fixed \(\beta\). A cosine has the same obstruction in one component. In a projected link space the inverse also has a kernel problem. Require a domain and a uniform bound on this conjugation before importing the trick. It already assumes a spectral separation.

## 7 · [Keep the disjoint contacts in the square](tools/spectator-reserve.md)

**PROVED · [Seidel and Tang, (32)–(47), Theorem 1](https://arxiv.org/pdf/2612.41373#page=18).** In the bosonic Moore–Read problem \(H=\sum_{|I|=3}P_I\) counts triple contacts. Mark one triple, project its relative oscillators to vacuum and retain its centre and the other \(N-3\) particles. Scale by \(\sqrt{\binom N3}\) to form \(B\). Symmetry gives \(B^*B=H\). Work on the range of \(B\), since a vector annihilated by \(B^*\) could falsely give zero in the auxiliary inequality. With \(V\) the sum of spectator contacts,
\[
 B^*VB=D=\sum_{I\cap J=\varnothing}P_IP_J,\quad
 H^2\succeq (2/15)H+(9/125)D .
\]
The pairs are ordered. The bound is on the planar lowest Landau level and for sufficiently large spherical flux uniformly in particle number. It is a gap above the kernel, with no need to enumerate zero modes.

**CITED · The work in the estimate.** Relative oscillator degree diagonalizes signed exchange factors, including \((-2/3)^k\) for a contacting pair against the tag. Reduced matrices retain degrees and symmetries. One route isolates bad pair channels 5 and 7. Positive squares and local occupation estimates give the stronger direct bound with a finite certificate. The paper separates the search for multipliers from rational and interval verification. I did not run that verification.

**CHECKED · Transfer test.** If an approximation loses \(\epsilon(H+D)\), both positive coefficients absorb it for \(\epsilon<9/125\). A lower bound only in \(H\) cannot pay for arbitrarily many disjoint terms. This is relevant to a proposed sum of local penalties on a physical gauge slice. First demand an exact kernel and a comparison with \(1-T/\lambda_0\) in physical units. Individual plaquette minima in the Wilson action do not supply annihilators of the transfer vacuum. A gap of a heat bath would be for a different operator. Stop there.

## 8 · [Use the shorter side of a symmetry word](tools/shorter-word.md)

**PROVED · [Artymowicz, Lemmas 4.2–4.5 and Proposition 4.7](https://arxiv.org/pdf/2612.40063#page=11).** Take \(H=-\sum_i g_i\) for commuting Pauli checks of weight at most \(w\), each site in at most \(\ell\) checks. In \(\|X\|_\rho=\|X\rho^{1/2}\|_{\rm HS}\) for \(\rho\propto e^{-\beta H}\), right multiplication by a unitary \(P\) can cost \(\|\rho^{-1/2}P\rho^{1/2}\|\). Write a check as single-site \(X,Z\) letters, splitting \(Y\) up to phase. For any suffix \(P\) this cost is at most
\[
 e^{\beta\ell\lceil w/2\rceil}.
\]
Only anticommuting checks contribute. Since the whole word commutes, the prefix flips the very same checks. The two support sizes sum to at most \(w+1\), so charge the smaller one. Telescoping commutators then compares dephasing by whole checks with single-site thermal moves. The comparison separates the invariant algebra from faster modes.

**ARGUED · Transfer test.** Track the *intermediate* energy of a loop operation. The final operation can be free while a partial surface has a long boundary. With \(w\) growing with the cutoff the displayed constant fails even before dealing with noncommutation. Exact Pauli flips have no demonstrated counterpart for the Wilson transfer. This tool diagnoses a loss in a proposed comparison. Its Davies gap is a rate for dissipative dynamics.

## 9 · [Rotate the mirror pairs before making a cut](tools/mirror-collar.md)

**PROVED · [Del Vecchio, Fröhlich and Pizzo, Definition 2.4, Lemma 2.5 and Appendix A](https://arxiv.org/pdf/2612.39955#page=10).** On a one-dimensional mesh \(\epsilon\) pair sites at equal distances to either side of the cut. Rotate the two values \(v_p\) by \(\theta_p=(\pi/4)(1-p/m)\) for \(0\le p\le m\). The central difference becomes one coordinate, so the bond belongs to one cell. The error comes from neighbouring rotations failing to agree. For collar width \(d=m\epsilon\), squared norm \(M=\sum_{p<m}\|v_p\|^2\) and gradient energy \(K=\sum_{p<m}\|v_{p+1}-v_p\|^2/(2\epsilon^2)\),
\[
 |\Delta K|\le \frac{\sqrt2\pi}{4d}\sqrt{KM}+\frac{\pi^2}{32d^2}M
 \le\left(\frac{\pi}{4\sqrt2\,d}+\frac{\pi^2}{32d^2}\right)(K+M).
\]
This is a physical-width estimate. The perturbation per cell of length \(\ell\) costs order \(|t|\ell\), so \(\ell\sim |t|^{-1/2}\) balances the leading costs when \(d\) is comparable to \(\ell\).

**CHECKED · Kill test.** Removing \(M\) is fatal. Take identical constant pairs along the collar with the second entry zero. The reference gradient and assigned central term vanish while the varying rotations have positive gradient cost. This is a stability theorem around a massive reference. Adding two group elements linearly would also leave SU(2).

## 10 · [Transport only the boundary variables](tools/collar-transport.md)

**ARGUED · Try 3, as a competing choice of trial in §5.** Preserve the norm by changing variables on the cut data. For a smooth invertible map \(\phi\) of the boundary link product and positive Jacobian density \(J_\phi\) relative to Haar measure use
\[
 b_\phi=(b\circ\phi)\sqrt{J_\phi},\quad
 p_K\le -2\log\frac{\int a b_\phi}{\int b^2} . \tag{7}
\]
Unlike an unnormalized product trial, this has a known denominator. Try flows supported on the reconnection collars with left-invariant vector fields and scalar coefficients depending on nearby links. Start with the symmetry of the common labelling. The map need not send one physical state space into the other to give a variational inequality on the common unreduced space.

**CHECKED · What can never be recovered by such a flow?** Split variables into collar \(x\) and fixed exterior \(y\). With \(Q=a^2d\nu/\int a^2\) and \(P\) as before, the excess of (7) over \(p_K\) is at least
\[
 -2\log\int \sqrt{dQ_y\,dP_y} . \tag{8}
\]
Indeed the squared transformed kernel retains the entire exterior marginal. Apply Cauchy–Schwarz on each fibre and integrate in \(y\). Equality requires proportionality on almost every fibre. An exterior event with probabilities \(u,v\) already bounds the affinity above by \(\sqrt{uv}+\sqrt{(1-u)(1-v)}\). Thus any exterior event giving a loss greater than \(\delta\) rejects this collar, regardless of the quality of the local map. Equation (8) is a diagnostic only, since \(Q\) uses the joined ensemble.

**CHECKED · Local design test.** If \(a_0=b_0\), the new tangent contribution from a smooth flow with velocity \(V\) is
\[
 V\cdot\nabla\log b_0+\tfrac12\operatorname{div}_\nu V
 =\frac{\operatorname{div}_\nu(b_0^2V)}{2b_0^2}.
\]
Project the centred score difference of §5 onto these divergences for a small set of local fields. Each has zero conditional mean given the exterior, by integration by parts on the compact link group. The exterior component is therefore an unavoidable part of the quadratic residual, in agreement with (8). A coordinate-free test of local cancellation is available before invoking any continuum limit. There is no bound here on the exterior component for Wilson links.

## 11 · [Condition on the replica overlap](tools/overlap-filter.md)

**PROVED · [Goel, Lemma 2.2](https://hexagonmath.org/pdf/2612.07009v1#page=4).** For two independent critical Ising samples \(\sigma,\tau\) on a finite free box at zero field, every nonnegative filter \(F(\sigma\tau)\) preserves the sign
\[
 \mathbb E[(\sigma_X-\tau_X)F(\sigma\tau)(\sigma_Y-\tau_Y)]\ge0
\]
for spin monomials. The filter need not be increasing. The point is to condition *before* filtering.

**CHECKED · Short proof and extension.** For any finite sign system with density proportional to \(\exp\sum_A J_A\sigma_A\), \(J_A\ge0\), fix \(\omega=\sigma\tau\). The conditional couplings are \(J_A(1+\omega_A)\ge0\). Each difference equals \((1-\omega_X)\sigma_X\), and the remaining spin product has nonnegative mean by expanding each factor as \(\cosh J(1+\sigma_A\tanh J)\). This covers a ferromagnetic sign gauge model with plaquette interactions. The much larger claims about the three-dimensional continuum theory in the paper are outside this check.

**CHECKED · A Wilson counterexample even without a filter.** At \(\beta=0\) take two edge-disjoint petals based at one vertex, with independent Haar SU(2) holonomies \(U,V\). Both \(f=\operatorname{tr}(UV)/2\) and \(g=\operatorname{tr}(UV^{-1})/2\) are gauge invariant. Write the unit quaternions as \((u_0,\mathbf u),(v_0,\mathbf v)\). Then \(f,g=u_0v_0\mp\mathbf u\cdot\mathbf v\) have zero means, and
\[
 \mathbb E fg=(1-3)/16=-1/8 .
\]
Each coordinate has second moment \(1/4\), with zero mixed moments. Thus two-replica differences give \(-1/4\) for \(F=1\). Equivalently \(f+g=2u_0v_0\) and both second moments are \(1/4\). This kills the transfer to unrestricted Wilson loop products, even at small positive coupling by finite-volume continuity. It does not exclude a smaller cone of observables. Conditioning on representatives modulo the centre gives signed plaquette couplings unless their signs can be removed consistently.

## 12 · [Project a disorder tilt onto disjoint cuts](tools/tilted-cut-order.md)

**PROVED · [Yan Ru Pei, Theorem 1](https://hexagonmath.org/pdf/2612.07437v1#page=1).** On a finite zero-field Ising graph with independent centred Gaussian bonds of variances \(v_e\), tilt disorder by \(Z(J)^n\) and sample the spins at \(\beta\ge0\). For pairwise edge-disjoint cuts \(C_i\), let \(w_i=\sum_{C_i}v_e\). The vector of absolute sums of \(Y_e=J_e\sigma_x\sigma_y\) on the cuts is bounded in increasing stochastic order by independent \(|N(\beta w_i,w_i)|\) for real \(n<1\). Equality holds at one and the order reverses above one.

**PROVED · Mechanism.** Gauging the spins into \(J\) costs one power of \(Z\). After whitening, the cut directions are orthogonal. Factoring out the tilted product Gaussians leaves a fibre integral containing \(Z^{n-1}\). Below one use log concavity under marginalization. Above one use Hölder for log convexity. A shore flip changes just the chosen cut sign. The remaining factor is therefore separately even and monotone on the positive orthant. Fold signs and use association of a product law.

**CHECKED · Decision.** A single bundle has residual weight proportional to \(\cosh(\beta b)^{n-1}\), fixing the direction. Wilson coupling is fixed. Also a sign sheet removable by a change of links gives an exact coboundary. A twist pairing nontrivially with a closed two-cycle cannot be that coboundary. Reject a proof of twist suppression using this evenness. Orthogonality of several arbitrary sheets is also unavailable.

## 13 · [Resolve inverse collisions by exchanging cuts](tools/reflection-matching.md)

**PROVED · [Samuel Korsky, Theorem 1.2 and Lemmas 2.1, 3.1](https://hexagonmath.org/pdf/2612.07705v1#page=2).** For a uniform \(n\)-step square-lattice self-avoiding walk from zero, let \(R\) be the largest distance attained and \(D\) the final distance. The proof gives \(\Pr(R\ge16r)\le65^2\Pr(D\ge r)\). Thus packing \(n+1\le9R^2\) yields \(\mathbb E D\ge\sqrt n/(48\cdot65^2)\). The statement that this ratio to \(\sqrt n\) diverges remains open.

**PROVED · The useful part is the matching.** For walks visiting left, right, bottom in order, allow an earlier prefix maximum in place of reflecting at the rightmost point. Process cuts in chronological order within each vertical direction. Suppose an earlier cut of one walk takes the reflected image reserved by a later suffix maximum of a second walk. Commuting the two tail reflections gives an alternate image. Planarity proves the alternate walk is simple, using paths leaving opposite sides of a hypothetical Jordan polygon. The alternate image was free at the start of that round. This gives at most two preimages for fixed axes and direction of traversal. Ordinary and diagonal axes, signs, swaps and reversal cost \(32\). A preliminary reflection if necessary costs a second factor \(1+64\).

**ARGUED · Decision.** This could reduce a volume count of possible inverse surgeries on positive planar contours. For four-dimensional character surfaces, test a single branching or self-intersection first. There is no separating Jordan polygon, and a bounded number of inverse images would still need comparable positive weights. Do not transfer the count to signed foams.

## 14 · [Recover persistent labels from an entropy deficit](tools/reflected-labels.md)

**PROVED · [Pei, Lemma 3 and Theorem 1](https://hexagonmath.org/pdf/2612.07446v1#page=3).** For a \(q\times q\) probability table \(p\) with marginals \(x,y\), use entrywise \(B_{ij}=\sqrt{p_{ij}}\), and let \(\lambda\) be the eigenvalues of \(BB^*\). With natural-log entropy let \(\Delta=H(x)+H(y)-2H(\lambda)\), \(\alpha\) the least marginal mass, and \(e\) the minimum mismatch after permuting the labels. Then \(e\le2q^3\Delta\) and, for \(\alpha>0\), \(\Delta\le8e/\alpha\). Diagonalizing one two-row block gives \(\Delta\ge (BB^*)_{ij}^2/(x_i+x_j)\) for distinct rows with positive denominator. The entries exceeding \(2q\Delta\) must form a matching. Otherwise a heaviest edge and its neighbour violate that inequality or its transpose.

**PROVED · How to avoid a false phase.** For a Markov chain on finite, possibly growing sets, assume its one-step conditional expectations eventually have singular value \(q+1\), counting the constant, uniformly below one. For fixed \(q\ge2\), summable optimal \(\Delta/\alpha\) over classifications of endpoints two steps apart is equivalent to exactly \(q\) positive future tail atoms. The paper uses bits, which rescales the summability criterion by a constant.

**CHECKED · Decision.** If \(X_i=(U_i,U_{i+1})\) with independent fair bits, every adjacent pair shares an exact bit. Two steps later the endpoints are independent. Before identifying block labels with continuum phases, check an actual Markov coupling across scales, rare-label normalization and the missing singular-value bound. Even exact label transport cannot exclude continuous spectrum within a phase. Neither the hypotheses nor the final within-phase estimate are supplied by a twist ratio.

## 15 · [A one-tenth entrance from three changes of axis](tools/turned-doubling.md)

**PROVED · [Boston, §§2.3, 10.2–10.4](https://raw.githubusercontent.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/ecfd02bb316d5c9abec0ad3da2c6ea2a5952bf52b9373dbe080f7411e0563957/The%20mass%20gap%20of%20four-dimensional%20Yang-Mills%20theory%20from%20the%20Wilson%20lattice%20-%20Edwin%20Boston%20III%20-%202026-12-12.md).** This is the strongest propagation result I found. The manuscript is an update in the December 25 release. Its [dated record](https://raw.githubusercontent.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/ecfd02bb316d5c9abec0ad3da2c6ea2a5952bf52b9373dbe080f7411e0563957/README.md) dates item 2459 to the 24th. The comparison is precisely the \(h\) of (2) with Boston's unnormalized trace coupling set to \(\beta_k/2\) for the fundamental SU(2) representation. The per-plaquette constant cancels by volume. For a compact group, a continuous finite-dimensional unitary representation, nonnegative Wilson coupling and positive integer \(D\), the source gives
\[
 h(D)<21/200\quad\Longrightarrow\quad h(2D)\le(19/2)h(D)^2. \tag{9}
\]
**CHECKED · Scope.** I inspected [the Lean source](https://raw.githubusercontent.com/edwinboston1-svg/Clay-Complete-Yang-Mills-III/ecfd02bb316d5c9abec0ad3da2c6ea2a5952bf52b9373dbe080f7411e0563957/Aperanton/FifteenDoublesOfABoxAndTheBarOneTenth4D.lean) at lines 309–318, 563–573, 2133–2156, 2175–2184 and 2266–2275. The named declaration `swapDefect4D_double_le` uses a strict premise. The argument passes from polynomial weights by convergence. I did not replay the library, check its imports transitively or obtain a new kernel receipt. The author reports a kernel check. The code's 1/80 consequence is enough after one more step, but using its displayed invariant is sharper. Starting at \(h(D)\le1/10\), six steps give
\[
 h(64D)\le (2/19)(19/20)^{64}<1/100.
\]
Indeed \((19/20)^{16}<1/2\). Hence requesting \(h(D)\le1/10\) on the **same tuned family** suffices for the recorded entrance (2), with fixed integer \(64r\). No shifted boxes have to be supplied as extra data. In contrast, a cold side growing arbitrarily fast with the bare coupling need not give a physical gap.

### A separate derivation using Frobenius normalization

**CHECKED · Hand calculation conditional on the indicated transfer identities.** This is a check of the mechanism by a different scalar estimate. It bypasses the polynomial approximation for ordinary positive Wilson kernels. Take \(T_k\) to be the **\(D\)-th power** of the transfer on a section with \(k\) sides \(4D\), the rest \(2D\), \(0\le k\le3\). For each list divide eigenvalues by its largest. Call the sum over the remaining entries \(R_k\) and their sum of squares \(Q_k\). Count other top vectors if present. Choose the distinguished top invariant under half shifts. For a nonnegative kernel one may take the absolute value of a maximizing eigenvector and average its translates. The average is nonzero and remains a maximizer.

**CITED · Geometric inputs, §§10.2–10.3.** Let \(Y=T_{k-1}, X=T_k\). Axis exchange and positivity in the doubled width give
\[
 \operatorname{Tr}X^2=\operatorname{Tr}Y^4,\qquad
 \operatorname{Tr}X\le(\operatorname{Tr}Y)^2 .
\]
For each nonzero combination of half shifts on the \(k\) long sides, read one shifted side as time as in §3. The turned trace of \(X\) is a signed sum of eigenvalues of \(Y^2\). There are \(m=2^k\) combinations including the identity. This is stronger than generic commuting symmetries. It rules out a collection of nearly degenerate states with unconstrained parities in the enlarged section.

**CHECKED · Scalar argument.** Set \(R=R_{k-1}, Q=Q_{k-1}\). Normalize the new list by \(\|X\|_{\rm HS}\), so the list has sum of squares one. Let its top be \(x=1-y\). Put \(C=(1+R)^2,\ c=C-1,\ d=Q+Q^2/2\). Its sum is at most \(C\), hence \(x\ge1/C\). The nontrivial shifted sums after this normalization lie between \((1-Q)/\sqrt{1+Q^2}\) and \(1+Q\). This uses the invariant top of \(Y\) and the bound on the sum of fourth powers off the top by \(Q^2\). Their distances from one are at most \(d\) in the range \(Q\le1\) used below.

Remove the top and average the squared signed sums over the shifts. Orthogonality of the characters keeps every diagonal square and possibly nonnegative cross terms. Consequently
\[
 1-x^2\le\frac{(c+y)^2+(m-1)(d+y)^2}{m},\qquad
 2y(1-B-y)\le A,
\]
where \(A=(c^2+(m-1)d^2)/m,\ B=(c+(m-1)d)/m\). The normalization makes the small-root choice explicit through \(y\le1-1/C\). Recover
\[
 R_k\le(c+y)/(1-y),\qquad Q_k=(1-y)^{-2}-1 .
\]

Put \(a=R_0\). If \(h(D)\le0.105\), then \(a\le e^{h(D)}-1<0.12\), and
\(h(D)=2\log(1+a)-\log(1+Q_0)\ge2a-2a^2\), since \(Q_0\le a^2\). Thus \(a\le0.0557\) and \(a^2\le0.003103\). The case \(a=0\) follows directly at each step. All entries in the table are rational upper bounds.

| \(k\) | \(c/a\) | \(d/a\) | \(A/a^2\) | \(B\) | \(y/a^2\) | \(R_k/a\) | \(Q_k/a^2\) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2.056 | .056 | 2.116 | .059 | 1.13 | 2.127 | 2.28 |
| 2 | 4.507 | .128 | 5.091 | .0682 | 2.76 | 4.702 | 5.63 |
| 3 | 10.637 | .317 | 14.24 | .090 | 8.10 | — | — |

To check a row with proposed fifth numeric entry \(t\), use \(2t(1-B_{\max}-0.003103t)>A_{\max}/a^2\) with the displayed bounds. The quadratic is increasing up to \(y=0.38\), and \(1-1/C<0.38\) even in the last row. For example \(2(2.76)(1-.0682-.003103(2.76))>5.091\). For the next two entries use \((c/a+.0557t)/(1-.003103t)\) and \(2t/(1-.003103t)^2\). Finally
\[
 h(2D)\le 2\log(1+Q_3)=-4\log(1-y)
 \le\frac{32.4}{1-8.1(.003103)}a^2 < 9.4h(D)^2
\]
for \(a>0\), using \(h(D)\ge1.8886a\). The slightly different endpoint and coefficient are hand estimates only. For use with the record I would take the strict published statement (9) and the clean 1/10 entrance.

**ARGUED · Try 1.** Use the one-tenth entrance. Only look for measured shifts in §3 if the original fold is still too large. Try (5) or (7) with \(n=D,\ l=2D\) and budget \(1/10\) on the SA family. An overlap ratio of at least \(e^{-1/20}\) in (7) would suffice. This gets rid of a top-eigenvalue computation and sets the scale of the local approximation problem. It does not change (1), which is a different construction with its own required loss. The missing datum is a lower bound on the **unnormalized mixed overlap divided by the unjoined norm squared**. A high fidelity after dividing by the unknown joined norm is insufficient.

### A signed, finite-step version of the warming question

**CITED · Interface cross-check.** For the *other* construction, the same rectangular ratio is the \(p(r;\beta)\) of `ym4d-opus56-free/snapshots/onecoupling-20261224.md` L9–27, Theorems 1–2, and `library/one-coupling-check-carbon.md` §3.2. At \(1/10\), **five** doublings already give \(h(32D)\le(2/19)(19/20)^{32}<1/46\), since \((19/20)^8<2/3\). Allow the factor 32 in the admissible side *before* choosing the coupling threshold. The November comparison has additional construction and scheduling assumptions. In particular the larger range of side lengths uses the two-cutoff input. No explicit sufficient coupling has been computed.

**CHECKED · A precise question one could put to an estimate on the measure.** In conventional SU(2) units write \(u_s(\beta),v_s(\beta)\) for the mean normalized plaquette trace averaged over sites and orientations on \(s\times(2s)^3\) and \((2s)^4\). Differentiating the finite integrals gives \(h_\beta'(s)=96s^4(u_s-v_s)\), as in `library/carbon-slope.md` §0. Let \(D_0\ge4\) be any fixed even integer, \(D_j=2^jD_0,\ \beta_j=j/4\). Ask only when \(h_{\beta_j}(D_j)\le1/19\) for
\[
 \boxed{\quad 96D_{j+1}^4
 \int_{\beta_j}^{\beta_j+1/4}
 [u_{D_{j+1}}(\beta)-v_{D_{j+1}}(\beta)]\,d\beta
 \ \le\ 1/38 .\quad} \tag{10}
\]
The box in the integrand has **already doubled**. Only an upper bound on this signed integral is needed. At zero coupling \(h=0\). The loss after doubling is at most \((19/2)(1/19)^2=1/38\), so induction pays the increment and keeps \(1/19\). This is exactly the maximum of \(z-(19/2)z^2\). Boston §10.4 states the additive step. The grid and size check here make it usable by the lane. The conventional quarter step is an eighth step in the unnormalized trace convention.

**CHECKED · Why the side condition survives.** After five extra doublings, \(\log(32D_j)/\beta_j\to4\log2<3<9\pi^2/22\). Thus \(\sigma=3\) works eventually, giving the antecedent of the recorded Theorem 2, subject to the inputs just described. This inference uses neither monotonicity in coupling nor a pointwise absolute slope bound. It is a sufficient condition along one sequence. It is not the assertion that all cold boxes imply (10).

**ARGUED · Falsifier.** If that conditional gap conclusion fails, every fixed even starting side has a first failed step of (10) with the preceding bound intact. Somewhere on that quarter interval \(96D_{j+1}^4(u-v)>2/19\). This is a quantitative test against any proposed local cancellation. With the opposite sign there is no problem on that step. A bound leaving a positive power of the side, as at the stop in `library/carbon-slope.md` §6.2, still misses it. The argument gives no reason yet for that signed cancellation in SU(2).

## Sources, decisions and limits of the census

### Research groups first

**CHECKED · Institutional sweep.** I found no new December 25 mathematics paper attributable to OpenAI or Anthropic as an institution in the checked releases. Use of one of their models is much more frequent than institutional authorship. I did not infer employment from a citation. [The queue](work/ai-papers.tsv) starts with selected links to their models and work, then model-name hits, then the other disclosures. The [side table](work/ai-evidence.tsv) identifies the source or search excerpt for each row. This is a reading priority, not an institutional byline.

| Source checked | What changed relative to the requested baselines |
|---|---|
| [OpenAI mathematics](https://github.com/openai/math/commit/25d68c071b4859f800ddbe07a3d51f37830104d2), [organization](https://github.com/orgs/openai/repositories), [research](https://openai.com/research/index/), [news feed](https://openai.com/news/rss.xml) | The 20 December pin 25d68c071b is still the head observed. The organization search returned 38 recently pushed repositories. The latest site items seen were dated the 23rd. No new mathematics release identified. |
| [Yang–Mills group](https://github.com/orgs/yang-mills-group/repositories) | All 11 repository heads checked were in November. The useful new item concerning their October interface is Ohta's independent paper in §1. |
| [Anthropic mathematics](https://github.com/anthropics/formal-math/commit/6bb031d7ecd6f25331359cd20e5d4333f389da9b), [organization](https://github.com/orgs/anthropics/repositories), [research](https://www.anthropic.com/research) | 29 recently pushed repositories in the organization search. The formal-math pin is still 6bb031d7ec of the 2nd. For crypto-notes I checked publication history only, a9d52cd52f of the 22nd, no newer release observed. [David Jordan's library article](https://www.anthropic.com/research/tools-for-a-golden-library) and [quantum-topology code](https://github.com/formal-math-library/quantum-topology/commit/4934c65b02a1a91fbdcd7ddc4a69bfd1e335ccbf) date to the 23rd. |
| [Levent Alpöge](https://alpo.ge/) and [Andrew Sutherland](https://math.mit.edu/~drew/) | The former matched the prior saved page. A November podcast link in the latter and a December 21 FLT contest notice are outside the day. No fresh paper identified there. I also searched the author lists and indexed body passages for personal and affiliation leads. Affiliations are not a field in most of these listings. |

**CHECKED · A live source moved.** After 3932084a9b82 the [December 24 change](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/commit/0507d38d206d678d1fb02133271697bf437178c9) points to [Sussman's QFT](https://github.com/ethanwsussman/QFT/tree/d4fb85792c77f6ee6948da85433e9ea25e289ece). The [v256q change](https://github.com/ethanwsussman/QFT/commit/3309ed1a0e2adff01d5fd0a953e48910e1cc9ed1) is dated the 25th UTC. This is LLM-generated code under the supervision described in the repository. I counted no additional paper for it.

**CHECKED · Why it matters.** The [public specification](https://github.com/ethanwsussman/QFT/blob/d4fb85792c77f6ee6948da85433e9ea25e289ece/YM4_general_v1/Challenge.lean#L143-L169) takes a nontrivial closed connected unitary subgroup with simple real Lie algebra and normalized real trace. It asks for common diagonal and volume-first subsequential limits of separated centred energy moments, an OS decomposition with a nonzero connected four-point witness almost surely, and nontrivial moments of the mixture. [The ultraviolet clause](https://github.com/ethanwsussman/QFT/blob/d4fb85792c77f6ee6948da85433e9ea25e289ece/YM4_general_v1/Challenge.lean#L195-L211) fixes a unique continuous cumulant profile for allowed tests across admissible roundings and couplings. I distinguished the placeholders in the challenge from the [two declarations in the submitted solution](https://github.com/ethanwsussman/QFT/blob/d4fb85792c77f6ee6948da85433e9ea25e289ece/YM4_general_v1/Solution/GaugeGroups/WilsonLimits.lean). Neither statement asserts an infrared gap. For any proposed use, check that the state in which the spectral estimate holds is actually represented by these limits. A four-point witness alone cannot transport the estimate to all sectors.

**CITED · Examples of independent work involving the labs' models.** [Guo, Hou and Xie](https://arxiv.org/pdf/2612.40979) describe proof development with GPT-6.3. [The Delaunay work in Ramulus](https://arxiv.org/pdf/2612.41435) reports a mathematical result, so it qualifies even though its title describes an AI system. [Huang and collaborators](https://hexagonmath.org/pdf/2612.07706v1#page=39) describe using ChatGPT as well as building on earlier work by OpenAI. [The agentic q-series paper](https://arxiv.org/abs/2612.40125) reports mathematical identities and formalizations. [The Paz length paper](https://arxiv.org/abs/2612.41381) reports model-generated proof ideas. These are provenance statements. None is a verification of a headline result.

### Other direct hits and controls

**CHECKED.** Of the four new primary [hep-lat papers](https://arxiv.org/list/hep-lat/2026-12), the remaining three concern [a two-dimensional Schwinger transition](https://arxiv.org/abs/2612.40704), [heavy-quark QCD zeros at fixed temporal extent](https://arxiv.org/abs/2612.40821), and [finite-size chiral QCD](https://arxiv.org/abs/2612.41134). [Meurice's tensor roadmap](https://arxiv.org/pdf/2612.06189) was an older cross-listing. Exact tensor regrouping and the proposed studies of Fisher zeros in a two-dimensional spin model leave the required bound on truncation and its volume dependence open. A zero-free estimate on the physical family would change that assessment.

**CITED.** [Khan's finite-box paper](https://github.com/zainkhan20078-spec/yang-mills-mass-gap-attempt/blob/1d284b2a4f3fb6a4ffd0407a2b10fc3101ee3d98/Zain-Khan-Yang-Mills-paper.pdf) reports a strong-coupling result and simulations, and leaves the physical estimate open. [The correction to Review 111](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/8c5786057c3ba0b20e68865172a7de3d2a390091/docs/certificate-atlas/NOTE-YM4-CORRECT-R112-20261225.md) is a useful warning about the factor of two between trace conventions. [Review 114](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/8c5786057c3ba0b20e68865172a7de3d2a390091/docs/certificate-atlas/NOTE-YM4-REPAIRS-R114-20261225.md) leaves its tightened target open. I found partial work on [ultraviolet stabilization](https://github.com/DavetheSlayer/pc-141-yang-mills/blob/a70c2631ab30d75d9c63aa905357190e691c7b8a/ym-d2/proof.md), [scheme identification](https://github.com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/paper/main.tex) and [local field identification](https://github.com/bochencs/pc141-ym-d15-conventional-local-fields-identification/blob/f4a15fbd6ccb1d14a49932be5439842e36df45c8/paper/main.tex). None supplies (1), (2) or (10). These last three items had no affirmative assistance declaration in the material checked.

**ARGUED.** Keep the [four-dimensional XY result, Theorem 1.2](https://hexagonmath.org/pdf/2612.07484v1) as a control for a different danger. The authors obtain Gaussian scaling limits under their state assumptions. A beautiful construction and control of all scales can still leave an inappropriate continuum theory. Preserve the nontriviality check alongside the lower gap estimate. A classical chaos result for spatially homogeneous fields or a single finite-system spectral gap would answer different questions.

### What the numbers mean

**CHECKED · Count by dated record.** The [screened inventory](work/screened.tsv) counts distinct records in the following five collections. Screening used titles, subjects, abstracts or release text, followed by targeted reading of statements, proofs and disclosures. The count is not a count of complete paper readings. I excluded ancillary source pages, older cross-listings, mirrors identified as the same paper, and code-only updates. A dated version or first public repository release can include older mathematics. Day means the Friday announcement for arXiv, the displayed date for the publication sites and the UTC change date for GitHub. No claim of first-ever discovery is intended.

| Collection | Screened | In AI queue | Day rule and checks |
|---|---:|---:|---|
| [arXiv mathematics](https://arxiv.org/list/math/2026-12), physics and other archives | 1,688 | 572 | 21 lists gave 1,783 new rows. IDs 2612.39770 through 2612.41457 without a hole. The separate cross and replacement sections had 17 additional older IDs and 991 replacement IDs. |
| [Hexagon](https://hexagonmath.org/search) | 610 | 606 | 20 cursor pages bracketed the date. 557 first versions, 53 later versions. 360 records tagged primarily generated, 249 mixed, one unmarked. Excluded the unmarked record, two historical editions and one pure AI study. |
| [MathPreprints, Dave Goel](https://mathpreprints.org/u/davegoel/) | 24 | 24 | Day's new records on this author page with PDF disclosures. This is a targeted author sweep. |
| [World Research State](https://worldresearchstate.com/research/) | 14 | 0 | Dated mathematical items in the checked feed. No affirmative model-use statement found in the extracted texts. I did not assign authorship from publication frequency. |
| Public repositories | 42 | 39 | Manuscripts, separately readable mathematical supplements, revisions and research notes. Merged duplicate postings including five Hexagon matches. The one-box companion is part of the same entry. |
| **Total** | **2,378** | **1,241** | No exact duplicate IDs, URLs or normalized titles in the counted inventory. |

**CHECKED · Retrieval and second count.** I read the lane copy identified as 003e96e64, including the December 22–23 scans and the updated roadmap. I checked the tool index and related purity cards. [The first inventory](work/screen.log) used listing blocks. [A separate parser](work/reconcile.py) counted arXiv abstract anchors within the new section and Hexagon PDF anchors by date. Both ID sets agreed. [The reconciliation log](work/reconcile.log) also checks the three-column queue against the inventory, site versions, and local copies of the linked repository texts. A different parser checks transcription, not source completeness.

**CHECKED · Disclosure pass.** I searched indexed passages or extracted text for 1,644 of the 1,688 arXiv IDs, including all 1,090 in the initial focused selection. This means term queries against available text, sometimes only returned snippets. Forty-four received metadata screening only. I included mathematical work with reported help in proof search, verification, code, writing, translation or editing. I included mixed-topic work with an independently identifiable mathematical or physical result. A paper merely evaluating AI, citing a model's paper or thanking a provider for access does not qualify. Some inclusions rest on a disclosure heading, context or repository statement. The tags give no uniform information about human checking.

**CHECKED · Independent discovery path.** I compared the [Postcutoff arXiv list](https://postcutoff.com/e/2026-12-25-arxiv-ai-disclosures-december-25-listing/) and [second part](https://postcutoff.com/e/2026-12-25-arxiv-ai-disclosures-december-25-listing-part-2/) with the day set. These lists include older IDs and some papers without a disclosure. The comparison recovered two missed declarations, [2612.39936](https://arxiv.org/pdf/2612.39936) and [2612.40979](https://arxiv.org/pdf/2612.40979), confirmed in their PDFs. Conversely [2612.40888](https://arxiv.org/pdf/2612.40888) has a disclosure heading and explicitly disclaims AI generation. I also compared the [Hexagon list](https://postcutoff.com/e/2026-12-25-hexagon-results-december-25-listing/) and [continuation](https://postcutoff.com/e/2026-12-25-hexagon-results-december-25-listing-part-2/). Its date coverage differs. Neither comparison proves recall. I treated [Palomar](https://data.palomar-registry.org/browse/2026.json) as a formal-work lead list, with 250 version rows on 244 IDs, outside the count.

**CHECKED · Residual limits and failures.** The [repository searches](work/discovery.log) covered 21 queries and 1,212 distinct candidates at the discovery stage. I probed 184 named heads including a prior list of 171, investigated 132 supplementary histories and obtained 51 baseline comparisons. These overlap. Three head probes were unresolved. Tree access reached a quota after 59 successful trees. I used pinned raw paths, repository descriptions and change lists to recover specific manuscripts, including Boston's 64-character snapshot. There is no complete archive-wide diff. [Older and ambiguous releases](work/outside-day.tsv) are separate leads. The first Python TLS requests failed, then succeeded with the system CA bundle. I used PyMuPDF for PDF text. A catalogue path and several manuscript paths needed correction. The queue builder was renamed after an import collision. [Retrieval log](work/retrieval.log), [indexed search log](work/index.log), [source hashes](work/source-sha256.tsv) and [checkpoint](work/checkpoint.md) preserve the audit trail. Search indexing, caps, missing affiliations, revisions under changed titles and undisclosed assistance can cause omissions or false positives. I excluded cryptanalysis research from the tool and follow-up work. No proof jobs, kernel runs or numerical experiments were started. I did not change the lane, commit or post. I could not independently verify the requested model variant and effort setting.

**ARGUED · Priority for the next mathematical decision.** Start with the projection in (6). Test its quadratic residual against the norm-preserving alternative (7), with (8) as an early rejection test. Score either against the one-tenth entrance (9) on the proper family. If using a coupling comparison instead, target the signed integral (10) on the already enlarged box. The three recommendations are §5, §10 and §15. The first two compete to supply the same missing input. The third propagates it. None establishes a new coupling endpoint or a continuum mass gap.

RESULT: 2378 papers screened, 15 tools taught, 3 I would try on the Yang–Mills problem.
