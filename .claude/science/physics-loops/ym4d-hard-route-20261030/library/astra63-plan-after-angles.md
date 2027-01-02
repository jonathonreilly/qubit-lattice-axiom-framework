**Expert prompt — my reconstruction for David Brydges**

> Start with a separating example. Find a finite change of scale whose cost distinguishes pure Yang–Mills from a massless theory, then prove exactly what iterating it buys. Stress spectral tests lose the dynamics, strong coupling loses the continuum trajectory, and a direct renormalization group construction risks assuming the infrared estimate it needs. Keep a gapless counterexample alive at every intermediate step. Compute the cheapest decisive test before assigning another session.

# 2740 · Which estimate should come next?

**ARGUED · Decision.** Keep the Clay statement with the field and ultraviolet requirements. First work on one qualifying vacuum of ordinary SU(2). The practical question is how a rotation of a momentum density is transmitted across two physically different parts of a surface. A test of the total alone risks asking for the full gap. Ask for two signed upper estimates, each allowed by an actual massless field and each violated by a photon. I recommend **two parallel starts**, with the wall-force calculation first in priority. Keep ordinary neutral exchange (2738) as reserve. No owner input, spending, account or outside action is needed.

**PROVED on paper, given the stated hypotheses.** The surface consists of a short cylinder of radius R behind the source and a smaller one of radius R/16 in front. Its flat annulus carries A and the two end caps and sides carry B. Exactly
\[
 A+B=Z= -R^8\langle J_{02}(0)J_{02}(2R e_0)\rangle.
\]
Only separated stress triples enter. For one free photon \(2/7<A/Z<1/3\). The conformal scalar gives less than \(4/15\). Two different improvements of a real massless scalar even give opposite signs for the two parts. Each of the proposed estimates therefore has a gapless control. For the spin-two Weyl addition both estimates fail at free order. No quantitative bound at its proposed fixed point is assumed.

**GUESS.** Average in \(dR/R\) from one to L and divide by \(\log L\). Bound the lower limit of the mean of \(A-4Z/15\) and the upper limit of the mean of \(B-3Z/5\) by zero. Together this makes the lower limit of the mean of Z zero. The cited vacuum threshold theorem then gives a gap under its energy and charge hypotheses, almost everywhere for a mixture. The first estimate tests the covariance of a prediction with a two-point insertion on one time slice. The second tests how much a local perturbation turns a two-component prediction. Both can tolerate large pointwise errors with signed cancellation.

**PROVED, finite Wilson work.** Equations (9)–(11) localize the first integral to a range of observation noise. The leading large-noise cutoff is sharp for unrestricted gauge-invariant wall priors. Equation (17) evaluates the one-link force with strict radial ordering. Equations (13)–(16) remove radial changes of the second prediction and exhibit the remaining signed response. A massive scalar invalidates an attractive pointwise strengthening of the second target.

**FAILED.** Neither estimate at order-one and larger physical sizes, the full bridge from the public release to the threshold hypotheses, nor any Yang–Mills gap is proved. These are written arguments only. One [Lean draft](work/Flux.lean) is unrun. No independent model check. The [source fingerprints](work/sources.sha256) identify the local inputs. §7 decides all nine rows. The final section is the handoff.

## 1. What the decision has to respect

**CITED.** [Jaffe and Witten, §§3–4, pp. 5–6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) require a nontrivial theory with the local and ultraviolet identifications and a positive spectral gap for each compact simple group. I see no fatal ambiguity. The short Hamiltonian formulation alone leaves the identification open. Aim first at a single qualifying vacuum for SU(2). No common bound over groups, uniqueness of all limits, gap to a winding sector or string tension is needed in that statement. I retain the ordinary action to have a specified neutral observable and its normalization. The analytic test below is group independent.

**CITED, scope.** The local [October description](_releases/OpenAI-YM-20261028/README.md) and [November description](_releases/OpenAI-YM-20261104/README.md) give different interfaces. I take neither as a verification of a mass gap. Use one November family. In [CorrelationHierarchy](./_releases/OpenAI-YM-20261104/lean/YangMills/CorrelationHierarchy.lean) distinguish `none` (mixture) from `some T.selected` (selected theory). [StressTensor](./_releases/OpenAI-YM-20261104/lean/YangMills/StressTensor.lean) gives the exact rotation window, [FreeFields](./_releases/OpenAI-YM-20261104/lean/YangMills/FreeFields.lean) the minus sign of Euclidean stress, and [ShortDistance](./_releases/OpenAI-YM-20261104/lean/YangMills/ShortDistance.lean) the marked Maxwell comparison. I use the statements as inputs, without comparator replay.

**ARGUED.** The useful question is which part of a conserved rotation can still get to a distant stress insertion. The total response already tests the gap. Individual directions of its transport may have quite different signs. Look for a split admitting explicit gapless theories on opposite sides. Compare with the three-point readings in [2456, (2468)–(2478)](record/ym4d-method-transfer-astra63/transfer.md#L44052), which depend for their infrared interpretation on much more than the elementary Ward identity. Avoid assuming an infrared fixed point, a spectral line or a conformal classification.

**CITED, control.** [Poppitz and Ünsal, §§2.2–2.3, (2.29)–(2.31) and footnote 10](https://arxiv.org/pdf/0910.1245#page=13) discuss SU(2) with a single massless colour-spin-two Weyl fermion. The one-loop coefficient in their convention is 2/3 (pure 22/3). The weak infrared fixed point is a prediction, not an established counterexample. The total stress includes the matter stress. The gauge marginal is weighted by a fermion integral, so pure link conditional identities require rederivation. The common centre symmetry and asymptotic freedom do not make all identities identical.

**ARGUED.** In [2732 §§2–3](drafts/push/2732-now.md#L66) the log budget is an upper bound, not a characterization of feasible schedules. For one-sided optimal redraws an unbounded excess that tends to infinity suffices under its hypotheses, and a gap gives such an excess. No converse for an arbitrary prescribed update follows. Even the identity update loses zero in a gapped theory. The slab caveat is explicit in §3.7. The extra cylinder limit H1 is a hypothesis. The mobility issue in §6 is perturbative. In §4.6 convergence to a correlated Gaussian pair forces unbounded pin cost, without specifying its rate. A power lower bound on a coupling-dependent interval is a different statement.

## 2. An exact split on compact, separated sets

**PROVED on paper given the Euclidean Ward, symmetry and regularity laws above.** Write time first, \(e=e_0\), \(p_i=J_{0i}\) in **Euclidean** conventions. All positions below are multiplied by a physical length \(R\). Use real parts throughout. Use one phase, or the unselected table with the same insertions. Set

\[
 Z(R)=-R^8\langle p_2(0)p_2(2Re)\rangle=R^8 S(2R),
\]
where \(S\) is the positive reflected momentum pair. For \(y=t e+u e_1\) define
\[
 D_a(t,u;R)=R^{12}\Big\langle J_{a2}(Ry)
 \big[p_1(0)p_2(2Re)-p_2(0)p_1(2Re)\big]\Big\rangle,\quad a=0,1 .
\]
All one-point means of the displayed entries vanish by reflection. No contact extension is used.

Take \(c=1/16\). Form a closed surface in scaled coordinates. On the past side take the half cylinder of spatial radius one from time \(-1\) to zero. On the future side take the half cylinder of radius \(c\) from zero to \(c\). The part of the boundary at time zero is the flat annulus \(c\le u\le1\). Put \(k=4\pi/3\), and suppress \(R\) on the right.

\[
\begin{aligned}
 A(R)&=-k\int_c^1 u^3 D_0(0,u)\,du,\\
 B(R)&= k\int_0^1 u^3 D_0(-1,u)\,du
       -k\int_0^c u^3 D_0(c,u)\,du\\
     &\quad-k\int_{-1}^0 D_1(t,1)\,dt
       -k c^3\int_0^c D_1(t,c)\,dt,\\
 &\hspace{18mm}\boxed{A(R)+B(R)=Z(R).} \tag{1}
\end{aligned}
\]

To see the signs, rotate 1 toward 2 with \(L_{21}=1,\ L_{12}=-1\). This sends \(p_1\) infinitesimally to \(p_2\). With the first source at the origin there is no orbital term. The Ward formula for this window gives the **outward** integral of \(n_aJ_{ab}(Ly)_b\) against \(p_1(0)p_2(2Re)\), equal after scaling to \(-Z\). Indeed the gradient of a smoothed indicator converges to minus the outer normal times surface measure. Convolution with a compact smooth probability mollifier is an allowed window at sufficiently small width. On these faces the integrand is smooth away from the insertions, so the surface limit follows by the divergence theorem face by face, or by moving the convolution onto the integrand in a collar. The stress index contraction with \(Ly\) kills any trace in the flux.

For the angular integral put \(\mathbf y=u v\) with \(|v|=1\). The temporal or radial row, with spatial column \(b\) and endpoint labels \(i,j\), is an \(O(3)\)-covariant tensor. Modulo terms proportional to \(v_b\) it is \(a v_i\delta_{bj}+b' v_j\delta_{bi}\). This follows by fixing \(v=e_1\) and using the two transverse reflections and interchange. The coefficient \(a-b'\) is precisely the difference defining \(D\), since a radial row at \(e_1\) is row 1. For \(i=1,j=2\) contraction with \(Lv\) gives \(a v_1^2-b'v_2^2\). Each square integrates to \(4\pi/3\). The extra \(u\) of the rotation and \(u^2\) of area give \(u^3\). This proves (1), including the positive sign of the past cap after reversing the flux. The same calculation follows from the antisymmetric part in \(i,j\) without any classification of stress triples. The factor \(R^4\) from area and rotation length accounts for the difference between 12 and 8.

**PROVED, a local version.** With \(D=(D_0,D_1)\), 
\[
 \partial_t(u^3D_0)+\partial_u(u^3D_1)=0\qquad(u>0). \tag{2}
\]
Apply the same flux computation to any rectangle off the axis, using conservation and symmetry. In particular the outgoing sheet in A may be deformed to the graph \(t=h(u)\) with fixed ends, replacing \(D_0(0,u)\) by \(D_0(h(u),u)-h'(u)D_1(h(u),u)\). The difference is a closed flux without a source. This permits a true time separation or an average over nearby graphs away from the endpoints. Moving a sheet without a quantitative bound on the new terms produces no saving.

**CITED, physical implication.** I use [VT, §§3.1–3.2, especially Corollaries 3 and 6](record/library/opus56-free-e.md#L131) conditionally. In particular assume the relativistic spectrum and clustering, a dense local field domain, bounded point corners of momentum on energy cuts with polynomial growth, and local implementations of translations and rotations there. The point-corner bound and the identification of the Wick-rotated pair in each relevant phase are obligations, not consequences inferred here just from the word “Ward”. Write
\[
 [F]_L=\frac1{\log L}\int_1^L F(R)\frac{dR}{R}\quad (L>1)
\]
in the chosen physical units. If \(\liminf_{L\to\infty}[Z]_L=0\), there is a gap under those inputs. Indeed in a gapless phase Corollary 6 bounds the lower limit by \(2^{-8}c_1>0\), by \(s=2R\) and dropping a fixed initial interval. In a mixture, Fatou along a minimizing sequence, applied to the **nonnegative total**, excludes positive weight of gapless phases even with phase-dependent positive constants. No conclusion about a particular zero-weight phase or a common gap. For a Clay witness one must be able to take the construction properties in a gapped phase. Alternatively use just the chosen qualifying phase and prove the estimates there.

**PROVED under the energy bounds specified here, converse for the individual readings.** Assume polynomial energy bounds between cuts for the tensor entries used, and the ordinary heat representation of ordered Euclidean products. In a gapped phase both A and B go to zero exponentially up to powers. At each of these triples there is a time direction in which both consecutive projected gaps are at least \(\delta R\) for a common \(\delta>0\). A direction outside three great spheres works at each point and compactness gives a finite cover. Rotate the tensor indices as well. Center every entry, which leaves the original off-diagonal product unchanged. In the heat representation the two outside vectors are orthogonal to the vacuum, so both gaps may give up half their heat for exponential decay. The rest bounds the product uniformly for \(R\ge1\). Explicitly, decompose the two intermediate energies into unit bands \(j,k\ge0\). The corner bounds give a fixed polynomial in \(1+j+k\) on each matrix element times \(e^{-\delta(j+k)/2}\), summable. Spatial translations have norm one and preserve the bands. This is a one-phase statement. The mixture converse would require control of the integrated tails. No inverse direction from a gap to small worst-case boundary densities is needed.


## 3. The first calculation, including a massless theory on each side

**PROVED in writing.** Use \(g=1/(4\pi^2)\), \(x=u^2\), \(d=x+4\). The following are the *actual equal-time integrands*, before integrating the Ward identity. Units are \(R=1\). The table gives \(Z/g^2\) and \(D_0(0,u)/g^3\).

| field | pair | difference |
|---|---:|---:|
| one Maxwell | \(32/256\) | \(-32/(u^3 d^3)\) |
| one real massless scalar with improvement \(b\) | \(H_b/256\) | \(-4P_b(x)/(u^5 d^4)\) |
| one free Dirac | \(16/256\) | \(-8(7x+4)/(u^3 d^4)\) |

Here
\[
 H_b=12-56b+84b^2,\qquad
 P_b(x)=(b^2-4b+3)x^2+(16b^2-36b+12)x+16b(1-3b).
 \tag{3}
\]

**Derivation.** Use Wick ordering. Strip one \(g\) from each line. For Maxwell, writing \(E_i=F_{0i}, B_i=\epsilon_{ijk}F_{jk}/2\), the insertion is \(p_i=-(E\times B)_i\). Double differentiation and antisymmetrization of \(\delta_{\mu\nu}/|q|^2\) give \(4(I_{ac}I_{bd}-I_{ad}I_{bc})/|q|^4\) between \(F_{ab},F_{cd}\), with \(I=1-2qq^\top/|q|^2\). On the time axis the E and B matrices have signs minus and plus, no mixing, giving the pair by two products. Between 0 and \(u e_1\) the E matrix has signs \((-,+,+)\) and the B matrix the opposite. Each triangle uses just one line on each edge. For endpoint labels \(1,2\) none survive. For \(2,1\), in the order (origin, sheet, far), the contracted indices \(l\) in \(-\sum_l F_{0l}F_{il}\) are \((1,1,2),(3,3,3)\). Each gives \(16/(u^3d^3)\) with the vertex signs included. The off-diagonal entry \(I_{01}\) on the slant edge \(u e_1-2e\) is \(4u/d\). Subtracting gives the stated minus.

For the scalar take
\[
 J_{ab}=-\partial_a\phi\,\partial_b\phi+
 \tfrac12\delta_{ab}|\partial\phi|^2+
 \tfrac b2(\partial_a\partial_b-\delta_{ab}\partial^2)\phi^2 .
\]
The improvement is identically conserved. Its rotation charge vanishes by partial integration, since the contracted first derivative of the rotation vector is antisymmetric. Equivalently integrate its flux on a closed surface as the divergence of an antisymmetric tensor, using smooth tests. It changes neither translations nor the representation. The free scalar Ward identity for the first two terms follows by \(-\partial^2(g/|q|^2)=\delta_0\) in Wick contractions, or by varying the quadratic action by a compact rotation equal to a rigid one at the first insertion and zero near the others. The off-diagonal vertex is
\(a\,\phi_0\phi_i+b\,\phi\phi_{0i}\), \(a=b-1\), with subscripts denoting derivatives. On the time axis the negative pair coefficient is \(12a^2+32ab+40b^2=H_b\).

For reproducibility the triangle sum for the difference, multiplied by \(u^5d^4\), is
\[
 (b-a)\{-12a^2xd+4abx(x-20)+4ab d^2+32 b^2d\}.
\]
In detail, with vertex choices written in order (origin, sheet, far), the four contributions **before** multiplying vertex coefficients are
\[
\begin{array}{c|cccc}
(1,2)&aba&abb&baa&bab\\
 &-12xd&4x(x-20)&-4d^2&-32d\\
(2,1)&aaa&aab&bba&bbb\\
 &-12xd&4x(x-20)&-4d^2&-32d .
\end{array}
\]
Each entry follows by assigning one leg from each slot to its successor and the remaining leg to its predecessor. For derivative lists \(I,J\) at positions \(q,q'\) the line is \((-1)^{|J|}\partial_{I+J}|q-q'|^{-2}\). All choices with odd total differentiation in direction 2 on an edge vanish. Subtract the two rows with their indicated monomials to obtain (3). In particular \(b=0\) gives exactly the same **fraction** as Maxwell. Treating the fraction as a particle counter would be wrong.

**Dirac calculation, auxiliary to the matter check.** With Euclidean Clifford generators use \(-(\bar\psi\gamma_0\overleftrightarrow{\partial_i}\psi+\bar\psi\gamma_i\overleftrightarrow{\partial_0}\psi)/4\) and kernel \(-\gamma\cdot\partial |q|^{-2}\). For specificity the following finite sum gives the last row. At each vertex choose which index is on the gamma, the other is the derivative. For each directed cycle on the vertices send each derivative to its incoming or outgoing line, with sign minus for incoming. On the edge \(v\to w\) take the scalar line rule above with one more derivative \(\mu\) at \(v\) and a minus, and insert \(\gamma_\mu\) after the vertex gamma. Trace the resulting word using \(T(\varnothing)=4\), \(T(i_0\cdots i_{2k-1})=\sum_{j=1}^{2k-1}(-1)^{j+1}\delta_{i_0 i_j}T(\text{delete }0,j)\). Multiply by \(-(-1/4)^n\) for a loop of length \(n\). For two vertices at unit time this gives \(-16\). For the antisymmetric difference at three vertices the two cycles give equal contributions, each \(-4(7x+4)/(u^3d^4)\). This is an auxiliary written Wick computation. The spinor convention and the finite sum particularly warrant external checking before numerical use. The two bosonic controls suffice for all logical separations below.

### The fractions and what they buy

Set \(a_\gamma=A_\gamma/Z_\gamma\). Equation (1) and the photon row give
\[
 a_\gamma=\frac{4}{3\pi}\int_{1/16}^{1}(1+u^2/4)^{-3}du,
 \qquad \boxed{\frac27<a_\gamma<\frac13}.                         \tag{4}
\]
For a proof, put \(s=u^2/4\). Taylor bounds are \(1-3s+6s^2-10s^3\) below and \(1-3s+6s^2\) above, by the sign of the next derivative. Their integrals lie respectively above \(73/100\) and below \(77/100\) by integrating monomials. With \(31/10<\pi<22/7\) this suffices. The elementary bounds on \(\pi\) also follow by four and five alternating terms for each arctangent in \(\pi/4=\arctan(1/2)+\arctan(1/3)\). Thus the *other* exposed faces carry strictly more than two thirds. By the marked ultraviolet comparison on these compact separated shapes both tests below fail at short physical radii on the Yang–Mills trajectory itself, with ratios tending to (4). The common colour multiplicity cancels.

For the scalar,
\[
 \frac{A_b}{Z_b}=\frac{1024}{3\pi H_b}
              \int_{1/16}^1\frac{P_b(u^2)}{u^2(u^2+4)^4}\,du.       \tag{5}
\]
At \(b=1/2\), \(P_b=5x^2/4-2x-4<0\) on \([0,1]\). At \(b=1/6\), \(H_b=5,\ P_b=85x^2/36+58x/9+4/3\). Just the interval \([1/16,1/4]\) gives a fraction above \(1024\cdot16/(15\pi\cdot273)>1\) since \((65/16)^4<273\). Thus either A or B may even be **negative** in a genuine gapless example with implementing stress. Both improvements act on the same scalar spectrum. The controls can use the even field algebra generated by Wick polynomials. Pairs of arbitrarily soft quanta still occur. These examples test logical strength in the stress setting. They are not alternative Yang–Mills stress definitions. Fix the Ward tensor of the chosen construction.

At the conformal choice \(b=1/3\), replace the integrand in (4) by \((2/3)(1+x)(1+x/4)^{-4}\). In the Dirac case it becomes \((1/2+7x/8)(1+x/4)^{-4}\). Both fractions are strictly below \(2/7\), already by replacing the last factor by \(1-4s+10s^2\), integrating and using \(\pi>31/10\). Thus the first test can admit even a conformal stress. The second example passing the other test uses an improvement. I have not shown that it survives extra restrictions on the possible infrared stress of pure Yang–Mills.


To leave margins use slightly stronger numbers. **PROVED.** With \(s=x/4\), for \((1+s)^{-m}\) use its alternating Taylor polynomials through degrees 3 and 4 as lower and upper bounds (Taylor remainder). Multiply by the prefactors just given. Writing \(q_j\) for the coefficients of the prefactor in \(x\), their integrals before \(4/(3\pi)\) are
\[
 I_n(m,q)=\sum_{i=0}^n\sum_j
 \frac{(-1)^i{m+i-1\choose i}q_j(1-16^{-2(i+j)-1})}{4^i(2(i+j)+1)} .
\]
The finite comparisons are \(I_3(3,1)>74/100,\ I_4(4,(2/3,2/3))<61/100,\ 1/2<I_3(4,(1/2,7/8))\le I_4(4,(1/2,7/8))<57/100\). Consequently
\[
 31/100<a_\gamma<1/3,\qquad a_{1/3}<4/15,\qquad 1/5<a_D<1/4.
\]
The conformal scalar is an important control because the improvement with a negative answer for B need not be the choice in a conformal theory.

**PROVED at zero coupling only.** The fractions of decoupled sectors average with weights \(Z\) because off-diagonal means vanish. One Weyl spinor contributes half the parity-even Dirac answer. The parity-odd part vanishes on this configuration by reflection in unused axis 3 (equivalently its epsilon tensor needs index 3). At free-field order for three gluons and five Weyl components the annular fraction is
\[
 a_{\rm free\ matter}=(12a_\gamma+5a_D)/17,\quad
 118/425<a_{\rm free\ matter}<1/3 .
\]
The lower number follows from \((12\cdot31/100+1)/17\). **ARGUED.** Both tests with the working margins below therefore fail at free order. At a putative infrared fixed point this persists if the change of the fraction from free order has magnitude below \(118/425-4/15\). No bound on that change is established. An interacting gapless theory satisfying the Ward and VT hypotheses must fail at least one test whatever the correction is. I would not infer which one from the beta function. In a theory with an added independent Maxwell field and a gapped sector, the massive terms drop out of the large-\(R\) answers, so both tests still fail.

## 4. Size of the two steps

**GUESS for the homogeneous Wilson law.** In the same phase or on the same periodic table seek
\[
 \begin{array}{ll}
 {\rm A} & \displaystyle\liminf_{L\to\infty}[A-\tfrac4{15} Z]_L\le0,\\[2pt]
 {\rm B} & \displaystyle\limsup_{L\to\infty}[B-\tfrac35 Z]_L\le0 .
 \end{array}                                                      \tag{6}
\]
One may instead prove both along the same unbounded sequence with vanishing upper errors. The first sign can use a favorable subsequence. Two unrelated lower limits do not suffice. No cutoff or volume is simultaneous with the \(L\)-limit. An arbitrary change on a fixed bounded physical interval is harmless provided the integral there is finite.

**PROVED conditional on §2.** Adding at a common good \(L\) gives
\[
 \tfrac2{15}[Z]_L=[A-\tfrac4{15}Z]_L+[B-\tfrac35 Z]_L.
\]
Thus (6) suffices. Each test separately is strictly weaker in the one-phase class with the energy bounds of §2. In addition to the gap implication, (5) gives explicit massless examples with opposite verdicts. The margins are choices, not predictions. Any upper shares \(\alpha,\beta\) with \(\alpha+\beta<1\) suffice, with the corresponding control comparisons to be redone.

**ARGUED, why this could be worth trying and why it could fail.** The estimands are signed third moments of separated insertions. A two-point spectral measure, even with its normalization, does not fix them. The flat part is an equal-time product with a spatially odd weight. The curved part requires stress transmission through a side, with a different time ordering on the two sides of the source. Neither must be small in absolute value and no update speed is involved. Yet as *numbers*, B is exactly \(Z-A\). Dividing by a nonzero averaged \(Z\) gives incompatible bounds on a single fraction. There is no gain from proving two rearrangements of (1). The case for spending two sessions depends entirely on exploiting **different Wilson operations on the disjoint faces**. The analytic implication alone is not progress on the dynamics.


## 5. A Wilson calculation for A

### 5.1 Two wall predictions, with a reason for using two rays

**CITED interface.** In the November [Existence statement](_releases/OpenAI-YM-20261104/lean/YangMills/Existence.lean) take Construction.Realizes and ContinuumLimit as hypotheses. Use [WilsonLattice](_releases/OpenAI-YM-20261104/lean/YangMills/WilsonLattice.lean), [CutoffTrajectory](_releases/OpenAI-YM-20261104/lean/YangMills/CutoffTrajectory.lean) (periodFour), [FiniteVolume](_releases/OpenAI-YM-20261104/lean/YangMills/FiniteVolume.lean) (fixedPeriod), [LatticeFields](_releases/OpenAI-YM-20261104/lean/YangMills/LatticeFields.lean) (reflection, translate, covers and respects), and [VacuumReconstruction](_releases/OpenAI-YM-20261104/lean/YangMills/VacuumReconstruction.lean) (TableLaws, wickAxis, stressAdjoint, commonAdjoint). Use fundamental SU(2). Write \(a\) for mesh, \(P\) for physical period, \(2H=P/a\). Lift \(p_i\) to fixed gauge-invariant local tokens. The reflected conjugate token represents \(-p_i\) in continuum Euclidean correlations because \(i p_i\) is Hermitian. Do not assume the lift is real or is any chosen clover. The wire and stencil hypotheses only need to hold on the late tail.

**PROVED conditional on these inputs.** Pin complete spatial walls at times nearest \(R\) and half a period farther on. Call the combined field \(X\). Use \(P>10 L\) for \(1\le R\le L\), with additional room as needed for stencils, and work in the arm containing zero. Round each insertion to a nearest mesh point, reflecting the rounded sites exactly. With tokens understood define
\[
 F=R^4p_2(0),\qquad
 G=kR^8p_1(0)\int_c^1u^3\{p_2(Ru e_1)-p_1(Ru e_2)\}\,du,
 \qquad q=\mathbf E[F\mid X],\quad w=\mathbf E[G\mid X].
 \tag{7}
\]
Use exact piecewise-constant integration after rounding or a refining quadrature. Swap axes 1 and 2 in the **second continuum triple** of A. This gives the second ray in (7). No exact finite covariance of the chosen lifts under that swap is needed.

The two unpinned arms are independent mirrors given \(X\). Each plaquette lies in one closed arm and the common tangential links are fixed. Thus for arm observables \(U,V\),
\[
 \mathbf E\{\overline{\mathbf E[U\mid X]}\,\mathbf E[V\mid X]\}
      =\mathbf E[(\Theta U)V]
\]
where \(\Theta\) is geometric reflection with conjugation. It follows that, in the mesh limit at fixed sufficiently large period followed by the chosen volume limit,
\[
       \|q\|^2\longrightarrow Z,\qquad
       \mathrm{Re}\langle q,w\rangle\longrightarrow A.              \tag{8}
\]
Here and below these are unselected values. In particular the minus in A comes from \(\Theta F\). Even \(\|w\|^2\) stays bounded at fixed \(L\) in the ordered limits. Its four sites are separated since each arm has two marks at distance at least \(cR\) and the arms' marks are \(2R\) apart in time. No square of a point field appears at a coincident site in this argument. Compact separated convergence is uniform over the nodes, including varying \(R\) in the fixed interval. The mean of F tends to zero. The mean of G stays bounded but need not vanish because its second ray contains a like-component pair. Center both forecasts at finite cutoff for all covariance statements below. This does not change (8) in the limit.

### 5.2 The actual signed force and a restricted range of noise

**PROVED, finite Wilson law.** Put independent heat on every link of \(X\) and call the output \(Y_s\), with generator \(\Delta/3\) on each unit quaternion sphere. Let \(M\) be the total number of wall links. Write \(q_s=\mathbf E[F\mid Y_s]\), \(w_s=\mathbf E[G\mid Y_s]\) with means removed. Index left multiplications by a link and a unit imaginary quaternion, collectively \(\ell\), with derivative \(\partial_\ell\). Put
\[
 \sigma_\ell=-\beta\partial_\ell S_{\rm Wilson},\quad
 C_\ell(U;s)=\operatorname{Cov}(U,\sigma_\ell\mid Y_s)
\]
with unscaled action and real \(\sigma_\ell\). For \(\alpha=4/15\) the exact finite answer is
\[
 \mathrm{Re}\langle q,w-\alpha q\rangle =
 \frac23\int_0^\infty
 \mathbf E\sum_\ell \mathrm{Re}\{\overline{C_\ell(F;s)}
                         C_\ell(G-\alpha F;s)\}\,ds.                \tag{9}
\]
On a specified lattice the sum includes all three tangent directions. In fact differentiate the conditional quotient by left-translating the true link and the observed link together. Haar and central heat are invariant, and F and G miss the walls. This gives \(\partial_\ell q_s=C_\ell(F;s)\) and the analogous formula for G. If \(\rho_s\) is the density of \(Y_s\), each of \(\rho_s,\rho_s q_s,\rho_s w_s\) solves the heat equation. Differentiating \(\int\rho_s\bar q_s w_s\) and integrating by parts on the product group leaves \(-2/3\) times the gradient pairing. At infinite heat the centered means vanish. Compactness and smooth positive densities justify the finite operations. Compare the two-wall heat method in [2686, last experiment](drafts/push/2686-check.md#L332) and the quotient calculation in [2716, (360)–(363)](drafts/push/2716.md#L192). The cross term here can have either sign.

Here is a localization that does not assume a norm bound on a point token uniform in the mesh. Use \(K=\max(1,\|F\|_\infty,\|G\|_\infty)\) at the particular finite experiment, \(D=1+\log K\). There is no demand that K be uniform. Up to an error going to zero in (8), one may restrict (9) to
\[
 \boxed{\quad
 s_-=\frac{1}{M(1+\beta)^2 D^2\log(3+M)}
 \ \le s\le\
 s_+=\tfrac18\log M+\log\log(3+M).
 \quad}                                                          \tag{10}
\]
The estimates below bound even the integrals of the absolute gradient **products** on the discarded pieces. Cancellations in the remaining piece have to be kept.

**Small heat, proof.** Let \(f(X)=\mathbf E[U\mid X]\) for either uncentered arm variable. Along one wall link, the weight is an exponential of a linear combination of sine and cosine with coefficients bounded in absolute value by \(6\beta\) each, because exactly six plaquettes meet the link. For \(|z|\le 4h,\ h=1/(1000(1+\beta))\), the change of the complex exponent from its real value at zero has modulus less than \(1/4\) (use the exponential series). The denominator of \(f(e^{z\ell}X)\), defined by integrating the continued weight over the interiors, then differs from its real value at zero by less than half that value. The numerator is bounded by \(2K\) times that real value. Thus on this disk \(f\) is analytic and bounded by \(4K\), without extending the arm observables at all.

On \([-1,1]\), \(f(e^{h v\ell}X)\) has a Taylor polynomial \(P_n(v)\) whose error and first derivative error are at most \(C K(n+1)4^{-n}\) by Cauchy's formula. Choose \(n=\lceil 4D\rceil\). Both errors are bounded by an absolute constant. For every polynomial of degree at most n,
\[
 \int_{-1}^1(1-v^2)|P_n'|^2\,dv\le n(n+1)\int_{-1}^1|P_n|^2\,dv .
\]
Indeed the operator \(-((1-v^2)P')'\) is symmetric by integration by parts and triangular on monomials with diagonal \(j(j+1)\). Restrict the derivative integral to the central half, average over X, and change variables by the real link rotation. The density ratio lies between \(e^{-6\beta h}\) and \(e^{6\beta h}\) by the six faces. The derivative of the exact function is \(h\partial_\ell f\) at the rotated argument. Hence
\[
 \|\partial_\ell f\|_2^2\le C(1+\beta)^2D^2(1+\|f\|_2^2).
\]
At positive s, the conditional derivative also equals
\(\mathbf E[\partial_\ell f(X)\mid Y_s]+\operatorname{Cov}(f(X),\partial_\ell\log\rho_0(X)\mid Y_s)\).
The last score is bounded by \(6\beta\) by differentiating the marginal. Jensen and the bound just proved give the same estimate up to constants at every s. Sum over \(3M\) derivatives, use Cauchy–Schwarz and integrate to \(s_-\). The cost is at most \(C(1+\|q\|^2+\|w\|^2+|\mathbf EF|^2+|\mathbf EG|^2)/\log(3+M)\). This is why mere continuity and possibly very large microscopic representatives are sufficient for (10).

**Large heat, proof.** Use the gauge invariance of the forecasts and the wall prior. The noisy channel can first randomize X by independent Haar transformations at the vertices of the two walls. This leaves its joint law with either forecast unchanged. Against product Haar on the observed links, a single heat density is \(1+\ell_s\) with mean-zero remainder of squared norm at most \(C e^{-2s}\) for \(s\ge1\), uniformly in the starting link. To see the bound, the restrictions of degree-j harmonic polynomials on \(\mathbb R^4\) have eigenvalue \(j(j+2)\) for \(-\Delta\) by polar coordinates. Their dimension is \({j+3\choose3}-{j+1\choose3}=(j+1)^2\) by removing multiples of \(|x|^2\). This decomposition follows inductively by applying the Laplacian to \(|x|^{2k}\) times a homogeneous harmonic, which gives a nonzero multiple of \(|x|^{2k-2}\) times that harmonic for \(k>0\). Polynomial restrictions are dense. The diagonal projection kernel is constant by rotation invariance and integrates to the dimension. Summing \((j+1)^2 e^{-2s j(j+2)/3}\) for \(j\ge1\) gives the bound.

Expand the product in subsets of observed links and average at the vertices. Distinct supports are orthogonal in product Haar, since every selected link has mean zero in its observation. A support with a degree-one vertex vanishes by the integral over that vertex, at either orientation. For spatial periods of at least five sites each nonempty connected component must therefore have at least four links. The squared norm for a support with \(j\) links is at most \((Ce^{-2s})^j\) by Jensen. There are at most \(C M 6^{2j}\) connected j-link sets, by walking twice over their edges in a doubled connected graph from a chosen vertex. Dropping disjointness when summing over components gives the uniform bound for the randomized row \(k_s(X,\cdot)\)
\[
 \delta_s:=\sup_X\int|k_s(X,y)-1|^2dy
       \le \exp(C'M e^{-8s})-1                                   \tag{11}
\]
for sufficiently large s. Indeed the sum for one component starts at \(j=4\), and the sum for unordered collections is bounded by the exponential series.

For a centered invariant f, let \(\rho=\mathbf E k_s(X,\cdot)\). On \(\rho\ge1/2\), Cauchy–Schwarz applied to \(\mathbf E f(X)(k_s-1)\) bounds the output squared prediction norm there by \(2\delta_s\|f\|^2\). The exceptional set has Haar measure at most \(4\delta_s\). Its probability in any randomized row is at most \(4\delta_s+\sqrt{4\delta_s^2}\), so conditional Jensen on this set costs at most \(6\delta_s\|f\|^2\). At \(s_+\), \(M e^{-8s_+}=\log^{-8}(3+M)\). Apply the squared version of (9) from this time on and Cauchy–Schwarz in link, probability and heat to finish (10). No independent-link assumption on the input was used.

**PROVED, sharpness of the leading large-heat coefficient for this argument's class.** Choose order M vertex-disjoint plaquettes on a single large cubic wall by spacing starting points three sites apart, away from the wrap. On two link configurations set each of those plaquette products respectively to \(+1\) and \(-1\), by changing one edge of each. Mix the two with equal weight and gauge randomize. The common sign is gauge invariant. Each noisy half trace has conditional mean \(\pm e^{-4s}\), because degree-one coordinates decay by \(e^{-s}\) per link, including inverse links. Given the starting configuration the chosen measurements are independent with variances at most one. Their average classifies the sign with error \(O(e^{8s}/M)\) by Chebyshev, even after gauge randomization. At \(s=(1/8-\eta)\log M,\ 0<\eta<1/8\), this tends to zero. This prior is not Wilson's. Improvement of the leading coefficient requires more than arbitrary gauge-invariant priors and readings.

**FAILED.** This calculation removes two ends without a loss in the physical limit. It produces no infrared sign on the retained interval. Even the gauge support argument applies to a compact abelian field after fixing the same one-link decay convention. A shorter heat range alone is not evidence for (6).


## 6. A different Wilson operation for B

### 6.1 A change in direction with the walls fixed

**PROVED conditional on the same interface.** Keep the mirror at \(R\), so every point on all four remaining faces is strictly in the arm containing zero. Put \(F_i=R^4 p_i(0)\) and \(m_i=\mathbf E[F_i\mid X]\), **uncentered**. Write \(f_a(t,u)=R^4 J_{a2}(R(t e+u e_1))\), again using tokens. Define the single signed arm insertion
\[
 U=k\left\{-\int_0^1u^3 f_0(-1,u)du+\int_0^c u^3 f_0(c,u)du
       +\int_{-1}^0 f_1(t,1)dt + c^3\int_0^c f_1(t,c)dt\right\}.
 \tag{12}
\]
The signs are opposite to the D coefficients in B because the distant momentum will be reflected. At finite cutoff form
\[
 N_i(\lambda,X)=\mathbf E[F_i e^{\lambda U}\mid X],
 \quad r_i=N_i'(0,X),\qquad J_*(m_1,m_2)=(m_2,-m_1).
\]
Use the unnormalized conditional numerator, without dividing by \(\mathbf E[e^{\lambda U}\mid X]\). The derivative exists by compactness at each cutoff. A complex insertion is handled by linear differentiation at zero or two real sources. Never interpret a complex weight as a new probability.

The ordered limits of the following finite expressions are as indicated, using the real scalar product on \(\mathbb C^2\).
\[
  \mathbf E|m|^2/2\longrightarrow Z,\qquad
  \mathbf E (J_*m,r)_{\mathbb R}
       =\mathrm{Re}\,\mathbf E[\bar m_2 r_1-\bar m_1 r_2]\longrightarrow B .
                                                                    \tag{13}
\]
Indeed unfold the two terms through the mirror. In the first, the far label is \(-p_2\), in the second \(-p_1\). Combining gives exactly (1). All three sites are separated, including at \(u=0\) on the caps. Even the full \(\mathbf E|r|^2\) stays bounded on compact physical intervals after the ordered limits, by unfolding four separated marks. No two points on the *same* face of a single arm have to be multiplied. This matters when estimating a candidate inequality.

If \(m\ne0\), the readout per unit \(|m|^2\) is
\[
 \omega(X)=\left(J_*\frac{m}{|m|},
       \left.\frac{d}{d\lambda}\frac{N(\lambda,X)}{|N(\lambda,X)|}
                      \right|_{\lambda=0}\right)_{\mathbb R}.
 \tag{14}
\]
At zero set \(\omega=0\). This is just differentiation of a unit vector, since \((J_*m,m)_{\mathbb R}=0\). An arbitrary real multiple of \(m\), even dependent on X, is invisible. On \(|m|\le h\) the integrated contribution is bounded in modulus by \(h(\mathbf E|r|^2)^{1/2}\). A pointwise bound on the ratio at near zeros would add a spurious difficulty. The B question is the *signed* mean of \(|m|^2(\omega-3/10)\). It uses no A data. A computation that puts \(Z-A\) back into this formula would lose the reason for the second start.

### 6.2 Which Wilson updates can contribute?

**PROVED, finite calculation.** Given X, let \(\mu\) be the probability of the arm. Set \(H_m=\bar m_2F_1-\bar m_1F_2\). In the following all covariances are bilinear. Then
\[
 (J_*m,r)_{\mathbb R}=
 \mathrm{Re}\{\mu(U)\mu(H_m)+
  \sum_{e\ {\rm interior}}\int_0^\infty
   \mu\,[\operatorname{Cov}_e(U,e^{-t\mathcal L}H_m)]\,dt\},\quad
 \mathcal L=\sum_e(1-P_e).                                        \tag{15}
\]
Here \(P_e\) is the conditional Haar integration on link e tilted by its Wilson staples. A link incident on a pinned slice belongs to the sum if it is free. Only links read by U have nonzero terms. In particular the terms can be grouped by the four faces of (12). Conditional on the other links, each incident plaquette contributes \(\beta\operatorname{Re}(u v_p)\), up to a constant, after orienting e forward and taking scalar quaternion part. Hence this tilt is exactly \(\exp(\beta\,b\cdot u)\) on the unit 3-sphere for the sum b of the six corresponding unit vectors. If \(b\ne0\), the coordinate \(z=u\cdot b/|b|\) has density proportional to \(\sqrt{1-z^2}e^{\beta |b|z}\) on \([-1,1]\), and the direction orthogonal to b is uniform. This follows from the spherical volume element. At \(b=0\) use Haar without choosing a preferred axis.

For (15) each \(P_e\) is self-adjoint and fixes constants. The kernel of \(\mathcal L\) consists of constants, since a zero quadratic form forces independence of each free coordinate as a function, and the finite law is equivalent to product Haar (use Fubini). The spectral theorem gives convergence to the mean. Integrate \(-\frac d{dt}\mu[U e^{-t\mathcal L}H_m]\) and condition at e. Absolute integrability for each link follows also from the finite positive lower bound on the gap of this update at any fixed volume and cutoff. To see this last fact, with positive probability in unit time the independent rate-one clocks visit all links once in one prescribed order. Every replacement dominates \(e^{-12\beta}\) times Haar. Product Haar in turn dominates a positive multiple of the conditional law. This supplies a minorization and a strict contraction on centered \(L^2\) by Jensen. Nothing uniform is inferred from it. For real lifts the first product in (15) vanishes. For general complex lifts \(\mu(H_m)\) is purely imaginary and the real part of the product must be **kept**.

One may remove a short initial part even before estimating any tilt. Let \(d\ge1\) be the graph distance from the free links in U to those in the \(F_i\), joining distinct links of a common plaquette. Maximum degree is at most 18. Then
\[
 \left|\sum_e\int_0^{d/(72\,{\rm e})}
     \mu[\operatorname{Cov}_e(U,e^{-t\mathcal L}H_m)]dt\right|
 \le C\,|\operatorname{supp}U|\,d\,4^{-d}\|U\|_\infty\|H_m\|_\infty .
 \tag{16}
\]
Here \({\rm e}\) denotes Euler's number, and support counts links. Couple two chains differing initially only at e by the same rate-one clocks and the same new value when the neighbouring links agree. A disagreement reaching a mark by time t needs a path of \(j\ge d\) successive neighbouring sites in increasing clock order. For each path the expected count of ordered events is \(t^j/j!\), including repeated clocks by the factorial moments of a Poisson process. Thus the probability is at most \(\sum_{j\ge d}(18t)^j/j!\le (4/3)4^{-d}\) on the indicated interval, using \(j!\ge(j/{\rm e})^j\). This bounds the oscillation in e of the evolved observable by twice its sup norm times that probability. Use the two-copy identity for a one-link covariance and integrate. The edge distance is of order at least \(cR/a\) on this geometry because one plaquette moves the link base by at most two lattice steps. Disconnected supports give zero propagated term. With subexponential growth in d of the prefactor (16) vanishes. Without such control retain the interval, or shorten it using the actual finite norms. No polynomial bound on a token was inferred from locality.

**FAILED.** This time is an integration variable of a conditional covariance, with no identification as a physical relaxation time. The first unknown is the late signed response of the actual arm. Local decorrelation up to (16), pointwise score bounds and the first-order radial cancellation in (14) leave it open.


## 7. Which competing targets still earn time?

**PROVED, a qualification to the pin proposal.** A Gaussian limit alone cannot price a pin at order \(R^2\). Fix \(0<\rho<1\). Restrict a standard bivariate normal pair of correlation \(\rho\) to \([-b_R,b_R]^2\), then normalize. Its optimal four-density log ratio is exactly
\[
 K_R=4\rho b_R^2/(1-\rho^2).
\]
Indeed the endpoint squares and the normalizer cancel, leaving \(\rho(x-x')(y-y')/(1-\rho^2)\). This is even a positive semidefinite symmetric kernel, by expanding the exponential of the cross term with positive coefficients. Dividing each row by its integral gives a reversible positive transition with this stationary pair. The distributions tend in variation to the correlated Gaussian whenever \(b_R\to\infty\), by the discarded probability bound. Take \(b_R=\sqrt{\log(2+R)}\). This is a family of pair laws, not a local gauge model, and addresses only the rate inference. If a light theory gives the Gaussian four probabilities at opposite displaced windows of size \(M_R\) to log error \(o(M_R^2)\), then one really does obtain a cost of that order. For example use width-one windows centered at \(\pm M_R\). Evaluating the Gaussian exponents costs \(O(M_R)\) within each window. Integrating the pin inequality over the four windows gives the same lower bound, provided the two reports are independent conditional postprocessings of their own pins. A power-two obstruction needs \(M_R\) comparable to R or a different mechanism.

**CITED.** The exact statement in [2678, Proposition 4 and Limits](drafts/push/2678.md#L332) is for **Villain** U(1), \(\beta\ge60,\ 27\le r\le e^{\beta/6}\). The limitation on r is explicit. The all-size linear result there involves other geometries or the additional twisted experiment. [S3](record/ym4d-opus56-free/snapshots/unwind-20261224.md#L725), [reader's check §1](drafts/push/2685-check.md#L11), controls all temporal pins, in calendar units with periodic spatial directions. A vacuum-sector gap gives decay of matrix elements between fixed finite-norm preparations. This alone provides no estimate uniform after division by arbitrarily small pin probabilities. The exponent in S3 is worth improving for a specified channel, but neither direction needed for a general photon versus vacuum-gap test has been established at \(o(R^2)\).

**PROVED, a second sorting rule.** Tensor any candidate theory with an independent neutral Maxwell field on which all centre operations are trivial. Every ratio of partition functions at identical shape with different twists is unchanged, since the untwisted neutral factor cancels. Exchange of the full field has a multiplicative purity \(\operatorname{Tr}(T^{2l})/(\operatorname{Tr}T^l)^2\) by factorization of traces. At zero electric flux the projector is still the original projector tensored with the identity, so the extra heat survives. Likewise a conserved total stress gives additive centered pairs and additive off-diagonal triples. Hence the two singlet routes have an advantage. This comparison does not construct a second Wilson law. It tests what a measurement can distinguish.

**ARGUED, decisions.** I used the full [findings index](drafts/push/README.md) and [nine summaries, snapshot of 11:36 UTC](drafts/push/now-running.md) for triage. Entries below report the stated scope of the jobs, with no presumption their unpublished claims have been verified. The four-dimensional order-one estimates are the priority. “Bank” means preserve the result and release the slot, with no change to any live job made here.

| Row | Decision for the next allocation | Evidence, scope and condition for more time |
|---|---|---|
| [2726](drafts/push/now-running.md#L4) | Bank the cumulative grid inequality. | The budget survives its massive test but the single-step strengthening fails. The proposed gain must treat collectively many **unobserved** products at wire length of order \(\beta\). A distinct history-averaged estimate there would reopen this. A logarithmic mobility correction alone does not decide that budget. |
| [2727](drafts/push/now-running.md#L26) | Stop the sparse and single-plaquette count. | [2718 §27.4–5](drafts/push/2718.md#L1034) distinguishes the normed simultaneous count from its positive integral. The summary reports excess even at zero count. Require an actual many-direction estimate in the original norm before resuming. |
| [2728](drafts/push/now-running.md#L40) | Bank as topology. | A fixed-rank result about changing or reading \(Q\) can be substantial. A redraw radius still shrinking physically and a bound diverging per physical volume give no neutral propagation estimate. Reopen on a lower bound on overlap with a propagating neutral state, or an order-one density theorem with a stated use. |
| [2729](drafts/push/now-running.md#L111) | Stop as a separate sign project. | Matching a bare mark is useful if another proof needs it. The reported negative small-window value probes \(sK=o(\beta^{1/24})\). Its target at \(s=d_N\) is already sufficient, and its physical sign is unproved. Use implementing tokens for (7), (12). |
| [2731](drafts/push/now-running.md#L139) | Bank the magnetic exponent. Keep the ordinary-pressure question with 2738. | [The supplied longer copy, §18](drafts/push/2731-now.md#L799), gives the reason to change experiment. The \(5/3\) exponent in **shrinking** widths is a later summary claim. The longer copy ends at §31 and cannot verify its later steps. No inference through fixed width, twist removal or opening all axes follows. |
| [2732](drafts/push/now-running.md#L166) | Finish the caveat, stop new redraw criteria. | Keep the budget and the perturbative warning with [§6](drafts/push/2732-now.md#L209). Do not turn the bare-clock objection into a theorem. Use the explicit wall time in (9) as observation noise only. |
| [2735](drafts/push/now-running.md#L180) | Bank the small-\(\beta\) theorem pending a check of its (22). | The reported oblique sign is meaningful. The trajectory has \(\beta\to\infty\). Reopen only on an estimate of the averaged overlap at physical separation with the running action, or transfer of its tilt to that action. Another threshold for [one-sign](drafts/push/one-sign.md) has low value. |
| [2738](drafts/push/now-running.md#L196) | First reserve. Preserve the ordinary zero-flux exchange calculation. | Of the finite-box projects this is my first choice for further work. It actually sees a decoupled neutral field. Require an equal-aspect comparison **on the same ordinary history** at the large end of the calibrated window with an error smaller than the change. Changing time only, a mixed magnetic exchange or another leading shrinking-box coefficient is insufficient. Check the neutral projection, common clock and window errors before relying on the result. |
| [2739](drafts/push/now-running.md#L213) | Keep only the witness calculation if already under way, then bank unless it succeeds. | Require an all-large-size lower bound on the ordinary geometry for the specified light control or a quantitative growing-amplitude tail hypothesis, with a mechanism available on the pure side. A better power for the short-time bound can be useful mathematics in its own right. It has no demonstrated path to a general electromagnetic exclusion as posed. |

**ARGUED, scope across the index.** I would also leave cold-box threshold improvements, separate seam averages and unsigned overlap costs parked (items 1–4, 31–33, 37, 39–42, 45–51). Earlier comparison laws, notably [2686, scope of 14 and 15](drafts/push/2686-check.md#L254), warn against arguments using local similarity alone. Here the six-plaquette force and the conditional independence of the two *complete* arms are used separately. The former changes under a nonlinear face law, the latter can fail with extra cell interactions. Gauge invariance, arm independence and smoothness still hold in many light controls. Equations (9) and (15) identify where the quantitative pure action must do more. Microscopic gains and fixed-box color tests (items 6, 28, 34, 55–56, 61–65, 68) give no such inference at \(R\ge1\) by themselves. The spectral returns in [2733 §9](drafts/push/2733.md#L569) and [2734 §14](drafts/push/2734.md#L651) are counterexamples at the level of positive two-point measures. They do not supply these three-point operations. I would not pay for a reparametrization of [2730's two starts](drafts/push/2730.md#L388).


## 8. Limits of the proposed attack

**PROVED, a massive falsifier for a tempting strengthening of B.** Do not demand \(B(R)\le(3/5)Z(R)\) eventually without additive slack. For the ordinary free scalar of mass \(m>0\) with canonical stress, the flat triangle has a long extra edge, so \(A/Z\to0\) and \(B/Z\to1\). To verify this, rotate any displacement onto time. The Euclidean propagator there is
\[
 G(r)=\int\frac{d^3p}{(2\pi)^3\,2\sqrt{m^2+p^2}}\,
                     e^{-r\sqrt{m^2+p^2}}.
\]
The functions \(G,-G',G''\) are between positive multiples of \(r^{-3/2}e^{-mr}\) for \(r\ge1\). On \(|p|\le1\) use \(\sqrt{m^2+p^2}-m\asymp |p|^2\), restricting to \(r^{-1/2}\) for the lower bounds. Outside, the difference is bounded below by a positive multiple of \(|p|\). On the axis \(Z=R^8G''(2R)(-G'(2R)/(2R))\), by differentiating at opposite ends, since the mixed covariance vanishes. Each triangle has a differentiated propagator on each of its three edges. The total length is \(R(2+u+\sqrt{4+u^2})\ge(4+c)R\). Rotating the radial Hessian gives the stated exponential advantage after any fixed power. The free massive stress obeys (1). Thus this failure is an exact warning about relative estimates **even with a gap**. A universal monotonic increase of the B saving through the massive regime would pursue a false goal.

**PROVED, domain check for the scalar examples.** The massless improvements use finite linear combinations of Wick quadratics with at most two derivatives. On energy \(\le E\), normal-ordered point corners can restrict every created and annihilated momentum to \(|p|\le E\). An annihilation smeared with \(f\) has norm on that band at most \(\sqrt E\|f/\sqrt{|p|}\|_2\) by Cauchy–Schwarz in the annihilated momentum and the energy sum. For creation add \(\|f\|_2\) by the commutator. Each truncated field coefficient is bounded by \(C(1+|p|)^2/\sqrt{|p|}\), so both integrals converge at zero in three spatial dimensions and grow polynomially. After one creation the intermediate energy is at most \(2E\). These bounds give the point corners and, on smearing, the usual smooth energy domain bounds by summing unit energy bands with rapid decay in energy difference from a smooth time test. The Wick fields are local by the free commutator and generate a cyclic representation on the indicated subspace. One can also keep the original scalar field and full Fock space. The improvement adds zero to the local translation and rotation actions since the integrations by parts put derivatives on a constant or antisymmetric rotation, with cutoff derivatives spacelike to the tested word. The examples do not rely on decoupling an invisible sector.

### Scope of negative conclusions

**ARGUED, no general no-go claimed.** The exact negative checks here have small domains.

| Question tested here | Witness and resolution | Still open |
|---|---|---|
| Does Gaussian convergence alone require a power-two pin cost? | §7, a single reversible pair, all pins. | A flux argument or a growing-window estimate on an actual gauge law. |
| Does gauge invariance alone push the heat cutoff below \(1/8\) in the convention of §5? | §5.2, gauge-randomized signs on a whole spatial wall. | Wilson equilibrium and its particular forecasts. |
| Does a gap give the pointwise relative cap on B? | §8, one massive canonical scalar vacuum, at arbitrarily large radii. | The signed logarithmic mean in (6), or an estimate on scales carrying significant weight. |
| Does either half alone imply a gap in the stated stress class? | §3, massless scalars with different improvements, all radii. | One specified pure action could satisfy additional restrictions on its infrared improvements. |

**ARGUED, strongest objection.** All canonically conformal free controls computed here fail B, and under substantially stronger hypotheses the large-distance curl triples of [2456, (2466)–(2478)](record/ym4d-method-transfer-astra63/transfer.md#L44012) are claimed to lie in a positive three-parameter cone. A proof controlling the missing scalar improvements of the **undifferentiated** stress could make B alone sufficient in that narrower class. This would change the order of work. It would require a bound on the actual unsmeared longitudinal contributions to (12) in the same scaling limits, and a check of the cited long argument. A free comparison tensor or an identification of a curl does not supply it. The example \(b=1/6\) explains what must be tested. Conversely a signed Wilson estimate confined to a subcollection of the heat range could be counterbalanced elsewhere. Keep the remainder with its sign or prove it small. No logical independence of two Yang–Mills conjectures is asserted.


## 9. The first link integral inside the retained range

**PROVED at finite cutoff, including a sign and a failed stronger estimate.** In (9) integrate out the differentiated true wall link \(v\) itself. Given the other true links its staple vector \(b\) is the one from (15). Put \(\lambda=\beta|b|\), \(z=\widehat b\cdot y\) for the noisy observed link y, and write
\[
 f(s,z)=\int h_s(y,v)e^{\lambda\widehat b\cdot v}\,dv,\qquad
 w_\lambda(s,z)=\partial_z\log f(s,z).
\]
Here \(h_s\) has the convention of §5.2. Replace \(\sigma_{e,j}\) in **both** factors of (9) by
\[
           w_\lambda(s,z)\,\widehat b\cdot(\mathbf i_j y),           \tag{17}
\]
zero when \(b=0\). The observation and the staple are retained. In fact neither arm mark reads v. Conditional integration of its score gives precisely the observed left derivative of \(\log f\), by changing v and y together. The remaining law carries f itself. The three products summed over j amount to the dot product of the tangent projections of the two staple directions at the *same* y, with these scalar weights, after conditional centering. In particular the dot product is \(\widehat b\cdot\widehat b'-(\widehat b\cdot y)(\widehat b'\cdot y)\), since \(\mathbf i_j y\) are an orthonormal frame. Individual positive radial factors cannot determine the sign.

There is a useful ordering valid for the actual exponential single-link law. For \(\lambda>0\) and \(s>0\),
\[
        w_\lambda(s,z)>0,\qquad \partial_z w_\lambda(s,z)<0 .
\]
Indeed the sphere Laplacian on a function of \(z\) is \((1-z^2)\partial_z^2-3z\partial_z\) by polar coordinates. Writing \(a_z=1-z^2\), one has \(3 f_s=a_z f''-3z f'\). The derivative \(g=f'\) satisfies \(3g_s=a_z g''-5z g'-3g\), with initial data \(\lambda e^{\lambda z}\), hence \(g\ge\lambda e^{-\lambda-s}\) by the minimum principle. All derivatives in z extend to the poles by smooth zonal symmetry (in geodesic distance the smooth functions are even there, and \(1-\cos\theta\) is a smooth coordinate in \(\theta^2\)). For \(w=g/f,\ v=w'\), differentiation gives
\[
 \begin{split}
 3w_s &= a_z w''+(-5z+2a_z w)w'-3w-2z w^2,\\
 3v_s &= a_z v''+(-7z+2a_z w)v'+(-8-8zw+2a_z v)v-2w^2 .
 \end{split}
\]
Initially \(v=0\) and \(3v_s=-2\lambda^2\). At a first zero maximum from below, the derivative terms are nonpositive even at a pole because the first-order drift points inward and the second-order coefficient vanishes there. The last term is strictly negative. This proves the ordering. The same endpoint argument applies to the minimum principle above by multiplying g by \(e^s\) and using an arbitrarily small strict time barrier. Nevertheless at \(z=-1,s=0\) one has \(3w_s=2\lambda^2-3\lambda>0\) for \(\lambda>3/2\). **FAILED** to bound this scalar by its initial value on all pins. The full tangent vector in (17) has length at most \(\lambda\) by averaging the true score, which vanishes in the radial direction at alignment after averaging. A proof based on the stronger scalar bound would discard the wrong configurations.

**ARGUED, first use.** With two independent conditional draws of the hidden links, centre each mark given \(Y_s\). Contract their weighted staple directions by the displayed tangent dot product. Equivalently, use two further independent copies to express both covariances as half the product of two differences. Integrate the relative endpoint gauge labels with the spatial plaquettes left in the density. The antisymmetric two-ray mark must be kept inside this operation. This calculation concerns the coefficient in (9) on the original measure. It gives a strict radial ordering but has yet to control the conditional directions.


## 10. Evidence and check order

**CITED for provenance only.** [Local input fingerprints](work/sources.sha256) identify the brief, indices, papers and relevant declarations consulted. I read the findings and running summaries as reports and used specific sections for the actual comparisons. I did not audit the 74 proofs or execute the earlier jobs. [The exact sheet calculation](work/annulus.py) uses [bosonic contractions](work/rotation.py) and [Clifford traces](work/dirac.py). Its output is [annulus.log](work/annulus.log). The other scratch variants in work explore different polarizations. They are not used as evidence. No simulation or floating-point input enters a proof. [Flux.lean](work/Flux.lean) covers selected polynomial reductions, rational integrals and elementary comparison algebra. **Unrun.** It does not certify the Wick expansion itself, the analytic estimates, the continuum bridge or the releases. No kernel replay, independent review, remote execution, repository change or publication.

**ARGUED, request for a different model before downstream reliance.**

1. **Before spending a second round on either sign**, derive (1) by integrating conservation in cylindrical coordinates with an independently normalized small-sphere rotation. Recompute the equal-time contractions from electric and magnetic propagators and independently from an improved scalar propagator. Check the angular factor, Wick signs, \(b/2\), \(2R\), and the numerical **inequalities**. Check the Weyl weight before using the perturbative comparison. The two starts may use these as conjectural targets meanwhile.
2. **On the first claimed nonzero Wilson gain**, check the finite identity actually used, including common endpoint conditioning, the factor of two in (9) or (13), signs under mirror conjugation, the endpoint terms of (15), and the retained errors. For (11) use a representation expansion instead of the link-support proof. For (17) differentiate the spherical integral directly. Require Lean kernel replay for the relied-on finite reductions before promoting them. A second execution of the same symbolic contraction is not independent.
3. **Before inferring a physical gap**, check the pointwise limits and ordered compactness, VT's actual domain and point-corner hypotheses on the chosen family, phase selection and the identification of all required fields in that phase. Check the original VT proof rather than counting summaries. A promising sufficient input for the corner bound is a uniform operator estimate \(\|e^{-tH}p_j(0)e^{-tH}\|\le C t^{-d}\) on the reconstructed space for \(0<t\le1\). Compress to energies through E and undo both heat factors at \(t=(1+E)^{-1}\) to get \(e^2 C(1+E)^d\). This elementary implication still needs compatible operator forms and a proof of the heat estimate. A bound on vacuum moments alone cannot be inserted at that step.
4. **Only if reopening reserves**, independently check the shifted ordinary histories and full classical cost of 2731, the projected heat and common dilation errors of 2738, or the precise all-size light witness of 2739. Verify the relevant later manuscripts when available. The snapshot of running summaries is insufficient to build on their new equations.

## Cut here · two starts for six to eight hours

**Common brief.** Use [2740 §§2–6 and 9](attack.md), the November declarations linked there, and only the ordinary fundamental SU(2) Wilson law on one prescribed refinement. Physical time is axis 0. Lift the implementing \(p_i=J_{0i}\) and \(J_{12}\). All limits are mesh at fixed period, then the specified volumes, then large physical distance. Work in the periodic mixture unless you can realize a qualifying individual phase. The two jobs must use the same table. In each job write what is PROVED, CITED, ARGUED, GUESS or FAILED. No inference from numerical guides. Use one single-threaded numerical process under 200 MB at most, no external actions or record changes. Provide unrun Lean for exact finite steps that need it.

The average \([f]_L\) means \((\log L)^{-1}\int_1^L f(R)dR/R\). Let \(Z=-R^8\langle p_2(0)p_2(2Re_0)\rangle\). The rotation surface in (1) gives **two separately measurable** pieces, \(A+B=Z\). Keep the signed averages. Do not assume the gap, a uniform mass on tori, a bare-clover normalization, or a fixed-point classification. In a gapped phase under the stated energy bounds all three readings decay. Maxwell gives \(31/100<A/Z<1/3\). The free-order spin-two Weyl addition gives \(118/425<A/Z<1/3\), with corrections at the proposed fixed point unknown. Both first targets fail for both of these free controls. A fixed number of lattice sites at growing bare coupling cannot contain the interval being tested.

### Start A · first priority, two momentum measurements in one slice

**GUESS · first theorem to seek.** Prove \(\liminf_{L\to\infty}[A-4Z/15]_L\le0\). In lattice terms use exactly the signed integral (9) on (10), then take the indicated ordered limits. This is weaker than a gap even for conformal stress. A massless conformal scalar passes. The two-ray insertion (7) is spatially antisymmetric, with no scalar trace measurement required.

**First calculation.** Pin the walls at \(R,R-P/2\), lift F and G of (7), and blur the walls. Use the single-link calculation (17), already done here. At a common report draw two independent hidden configurations. Compute the scalar product of the two tangent projections, multiplying by the centered F in one copy and the centered \(G-4F/15\) in the other, with the radial weights in (17). Retain the real part and the two rays together. First integrate one pair of adjacent wall links sharing a spatial plaquette, keeping its four factors, the six staples for the first link and the actual residual law for the second. Concretely, condition on their exterior in each copy. The two-link weight has a term \(\beta\,\operatorname{Re}(v C w^{\pm1}D)\) after orienting the first link, two remaining linear staple sums and two heat factors. Condition first on w and apply (17) to v, including its normalizer in the w integral. Separate the component parallel to the F response from the perpendicular one. Compare to deleting the shared plaquette. Count only a gain that survives averaging the exterior and summing links at the physical scale. A smaller absolute local force with an unchanged projected coefficient earns nothing.

**Stop.** In the first two hours test whether the signed comparison survives the shared face and a nontrivial range of noise. Stop at the first uncontrolled replacement of the posterior by independent directions, a bound uniform in the pins contradicted at antipodal tilt, or a proof that gives the same coefficient for Maxwell. In the remaining time require either the signed estimate or a rigorously costed interval with a bound on what was omitted. If all gains move to one of the discarded tails, bank the calculation. Do not extend just to improve the coefficient \(1/8\) in (10).

### Start B · parallel, the direction of the prediction

**GUESS · first theorem to seek.** Prove
\[
 \limsup_{L\to\infty}
 \left[\,\lim_{\rm ordered}\mathbf E
          \{(J_*m,r)_{\mathbb R}-\tfrac3{10}|m|^2\}\,\right]_L\le0 .
\]
This is the bound on \(B-3Z/5\). Use the two caps and two sides of (12), with no flat-sheet insertion. The massless scalar at \(b=1/6\) gives B negative, so this step alone allows light. It is an angular response to a perturbation inside one arm. It ignores arbitrarily large real rescalings of the prediction. A positive fixed fraction lost by a redraw is not the requested estimate.

**First calculation.** Form \(H_m\) and (15). For the two side faces take the *same* interior heat-bath evolution of \(H_m\). For a link on a side use the one-sphere conditional integration in §6.2 on the difference between the evolved response and its conditional mean. Integrate the \(J_{12}\) insertion with its sign before taking any norm. Compare the side plus its adjacent cap under a small rectangular displacement of their joint edge. Equation (2) gives exact cancellation of artificial seam terms in the continuum. Compute the residual with the genuine Wilson conditional law. Test whether a subtraction along \(m\) or a deformation gives a one-sided bound on the averaged tangential part. Keep the complex mean term of (15) unless its vanishing is proved. The initial interval (16) is already priced under the stated prefactor condition.

**Stop.** After two hours reject a variation that only restates conservation, or a universal relative saving, which fails the massive scalar in §8. Reject an argument that needs a rate of relaxation on the bare diffusion clock. Spend the balance only on a signed estimate coupling a cap and side, with a controlled error after the volume limit. If the only usable bound is the product of separate unscaled point norms or \(B=Z-A\), stop. A counterexample to a pointwise version should not be called a counterexample to the stated mean.

### Decision after these starts

**ARGUED.** Run the calculations concurrently. Check A first if both return gains. A strict reduction on a bounded interval alone is insufficient. A weaker pair of upper shares is enough if their sum is below one, the accumulated errors are sublogarithmic, and the good lengths coincide. If both succeed, add the estimates *before* dividing by any response, then follow §10. If only one succeeds, retain its exact allowance and seek the other one only with a new calculation. If neither finds a signed gain, do not iterate this split. Give the next slot to ordinary neutral exchange in 2738 subject to the comparison in §7. This completes the decision job. The open work belongs to the two named experiments.

RESULT: PROVED on paper the conditional rotation split, free-field separations and Wilson response identities with noise bounds. FAILED to prove either infrared inequality or the Yang–Mills gap. The first unproved dynamical step is the signed bound (6A) on the retained Wilson integral (9)–(10), with (6B) in parallel. The threshold assumptions still need verification on the same construction. No new Lean result was run.

