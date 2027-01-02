# Expert prompt · David Brydges (my reconstruction, not a quotation)

Build a finite-scale test that can distinguish a massive flow from a massless one, then prove exactly what it buys at larger scales. A uniform local inequality can miss the crossover, two-wall prediction can hide the gap in its input, and a full renormalization group construction asks for too much at once. Test the sharpest candidate on a photon and a shrinking physical box. Do its first calculation. Keep only starts with a clear stopping rule.

## Current summary

**ARGUED · Decision.** Run two starts. Give priority to **A, persistence of an angular change**. Run **B, cancellation by the scalar channel**, independently in parallel. Stop the three diffusion trials in 2719 §15. Leave the bounded two-slice experiment to the existing 2726 assignment. The cut-out plan is at the end. No purchase, account or owner action is needed.

**ARGUED · Question.** Keep the [Jaffe–Witten goal, §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6). A qualifying theory for each compact simple group suffices. The first calculation works for a conserved stress tensor, with SU(2) chosen for the Wilson implementation. A uniform local inequality may be useful in a proof. What needs to distinguish a photon is the surviving physical inference. Item 61 proves vanishing of a transfer gap in **lattice** units on a fixed spatial lattice. It does not prove vanishing in physical units. A fixed number of sites cannot contain the required physical interval as the mesh shrinks.

**PROVED on paper under the inputs of §§1–3.** Use one difference \(X=J_{11}-J_{22}\) of the implementing Euclidean stress. At distance r measure its covariance along axis 1, along axis 3 and on the 12 bisector, calling the answers \(P,Z,-V\). A Ward identity gives
\[
             \lim_{r\to\infty}\frac{4P+2Z}{rV}
                   =\text{lower energy edge seen by the stress}.
\]
Maxwell gives \(P=Z=V\). A positive edge drives \(P/V\) to infinity. A more useful test splits the problem into \(I=7P+Z-8V\) and \(M=P+3Z-4V\). On some arbitrarily short **physical** doubling intervals the supplied trace anomaly forces an actual positive I signal, common to all phases and the unselected law. Its smooth logarithmic average has coefficient \(6\dim\mathfrak g/\pi^4\) in (9). The cancellation that isolates it uses the second log derivative of a bounded ultraviolet pair. No assumption about infrared scale invariance enters.

**GUESS · Missing physics.** With brackets denoting integration against \(r^8\,d\log r\) on \([R,2R]\), keep \(I[R]\ge\delta V[R]\) for some \(\delta>0\) on late doublings, and show \(M[R]>0\) there. Together they force summability of the momentum-density pair by an exact telescope, then a gap by the cited vacuum threshold theorem. In the mixture this gives a gap almost everywhere under its hypotheses, without claiming a common value. A massless scalar passes A. A photon with a massive spectator passes B. Neither inequality alone closes the problem.

**FAILED · No physical persistence or mass gap proved.** Even the sign of B can be a lattice effect. The free weak-box calculation in §4.1 gives both bare signs positive, then reverses both with an insertion change invisible in the continuum. A clover implementation still needs matching. The finite algebra draft is unrun. No new result has had an independent check.

## 1. Which gap, and which length?

**CITED.** [Jaffe and Witten, §§3–5, especially p. 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6) ask for a nontrivial theory meeting the local-field, ultraviolet and axiomatic requirements with \(0<\inf(\operatorname{spec}H\setminus\{0\})<\infty\), for each compact simple group. In particular, at least one qualifying vacuum theory per group. Requiring a cold trace over all sectors on every large torus can impose more. I keep the original question. I would drop both the requirement of a common gap for all constructions and the demand that *each* useful step separate a photon.

**CITED, conditional throughout.** In the supplied [November release](./_releases/OpenAI-YM-20261104/README.md), put Y = [_releases/OpenAI-YM-20261104/lean/YangMills](./_releases/OpenAI-YM-20261104/lean/YangMills). Use [Existence.lean](./_releases/OpenAI-YM-20261104/lean/YangMills/Existence.lean), ContinuumLimit and Construction.Realizes, the separated, symmetric tensor with divergence zero and orthogonal covariance in [StressTensor.lean](./_releases/OpenAI-YM-20261104/lean/YangMills/StressTensor.lean), StressWardLaws, and the Wick factors and implementing tensor in [VacuumReconstruction.lean](./_releases/OpenAI-YM-20261104/lean/YangMills/VacuumReconstruction.lean), ContinuedStress. I use one prescribed refinement and one qualifying vacuum, or the integral of the phase pair functions where specified. I take the reflection-positive spectral representation and the charge and polynomial domain hypotheses of [VT §3.1](record/library/opus56-free-e.md#L132) as inputs. In particular the norm bounds between energy cuts need justification beyond a pointer to the public theorem. For a sector found by selection, check all required Yang–Mills properties in **that** sector. No construction or comparator replay here.

**PROVED as a distinction of units.** [2722 §7](drafts/push/2722.md#L189) bounds \(\Delta_{\rm lat}\) by \(C N^2\log\beta/\beta\) at fixed spatial side N in sites, long time, electric flux included. Thus \(N\Delta_{\rm lat}\to0\). Both the physical side \(Na\) and the unit of Euclidean time \(a\) tend to zero. The estimate gives no vanishing upper bound for \(\Delta_{\rm lat}/a\) on an exponentially small mesh. Indeed even the numbers \(\Delta_{\rm lat}=a\) satisfy that upper estimate. A target \(\Delta_{\rm lat}\ge m a\) could survive that test. The check rules out a uniform positive bound in lattice units or in units of the inverse side there. A counterexample using a winding flux need not say anything about a local stress insertion. The torus and the local vacuum questions have different quantifiers.

**ARGUED.** There are two ways length can enter. A constant with the right scaling can act on boxes selected by a running coupling, with a proof they reach the requisite regime. Or one can force a change in a *dimensionless shape* on moving out through physical distances. The latter could use no numerical value of the physical length at all. The order is mesh at fixed physical period and finitely many fixed noncoincident positions, then the prescribed volume limit, then large distance. On the former route see [one-coupling §0](drafts/one-coupling.md), including its additional inputs and uncomputed thresholds. I choose the latter route. It can address the neutral sector directly and avoids the diffusion clock as an extra hypothesis.

**CITED.** [2719 §15](drafts/push/2719.md#L891) pursued a signed launch, a power cutoff and a mixed cost. Their endpoints are respectively [2723 §24](drafts/push/2723.md#L526), [2724 §18](drafts/push/2724.md#L525), [2725 §33](drafts/push/2725.md#L627). A signed payment per unit arriving leaves the arrival unknown. The cutoff with a logarithmic exponent above 24 still permits escape below every power. An order-one mixed coefficient at other ranks still leaves the scalar fraction at physical age one. Even a pass there could leave a photon at later ages. [2722 §§3,5,7](drafts/push/2722.md) controls a compression on field space. None of these supplies the physical Hamiltonian bound.


## 2. A way to see a physical energy in the shape at a single radius

**PROVED on paper under the stated spectral and Ward hypotheses.** The following calculation uses no spin decomposition, no assumption about an infrared fixed point, no scale-setting prescription, no trace sum rule and no null-energy inequality. In particular, the measure \(\tau\) of [run 2456, (2460)](record/ym4d-method-transfer-astra63/transfer.md#L43833) is a transverse measurement involving a null-energy insertion. I do not replace it by the ordinary trace two-point function. The counterexample in [2718 §1](drafts/push/2718.md#L90) to dropping a time difference matters here.

Use continuum Euclidean indices \(0,1,2,3\), with 0 time, and write connected pairs \(G_{ab,cd}\) at \(r e_0\), \(r>0\), centered separately in the vacuum. For a mixture, integrate those pairs. Let
\[
 X=J_{11}-J_{22},\qquad G(x)=\langle X(x)X(0)\rangle,\qquad
 P=G(r e_1),\quad Z=G(r e_3),\quad V=-G(r(e_1+e_2)/\sqrt2).
\]
The one-point function of X vanishes in each invariant phase. In particular P, Z and V require the **same insertion**, just three displacements. Write
\[
 A=G_{00,00},\quad C=G_{00,11},\quad D=G_{11,11},\quad
 F=G_{12,12},\quad B=-G_{01,01},\qquad H=B+A/3 .
\]
H denotes a scalar function below, never the Hamiltonian. Rotation and reflection give
\[
 P=A-2C+D,\quad Z=4F,\quad V=4B,\qquad
 G(r(\cos\theta\,e_1+\sin\theta\,e_2))
  = P\cos^2(2\theta)- V\sin^2(2\theta).                         \tag{1}
\]
Indeed rotate the ray onto the time axis. The contraction becomes a sum of \(J_{00}-J_{11}\) and \(2J_{01}\) with coefficients \(\cos 2\theta,\pm\sin 2\theta\). Their cross term is odd under a spatial flip. For Z rotate the two spatial indices by 45 degrees, leaving the ray fixed. Reflection positivity with the time-index signs makes \(A,B,P,Z\) nonnegative Laplace transforms in r. Here and below positivity of a transform means its representing measure is positive, after removing the vacuum. Projection onto the traceless spatial part gives
\[
 P\ \ge\ \|J_{11}-(J_{11}+J_{22}+J_{33})/3\|_r^2=Z/3.           \tag{2}
\]
The norm is the reflected pair at r. The two scalar directions are orthogonal to the traceless part by rotation. For the equality, the three diagonal components have equal squares and equal off-diagonal pairings.

**PROVED.** There is a useful bound, including after arbitrary positive spectral weights,
\[
                        0\le A\le3B,\qquad B\le H\le2B.          \tag{3}
\]
On the positive-energy joint spectral measure use \(E T_{00}\Omega=\pm\sum p_i T_{i0}\Omega\) and \(|p|\le E\). Cauchy–Schwarz and integration give the bound since the three time-space norms coincide for weights depending on E alone. For general weights use their sum in place of \(3B\). Equivalently take the Gram matrix measure of heat-buffered insertions, divide out the heat factors locally in energy and apply the inequality to its density with respect to the trace. See [run 2456 (839)](record/ym4d-method-transfer-astra63/transfer.md#L15506) for this convention. The unique vacuum removes the origin atom. All differentiated transforms at r are controlled by undifferentiated ones at \(r/2\).

**PROVED.** Set \(K=(4P+2Z)/V\). Then
\[
 \boxed{\quad -r H'=P+\tfrac12 Z+6B=(K+6)B,\qquad
              (K+6)/2\le -r(\log H)'\le K+6 .\quad}             \tag{4}
\]
To check the counting, differentiate the conservation equations with the other insertion fixed. A transverse derivative \(r\partial_k\) at the axis acts on **all four** displayed indices by the rotation replacing \(0\mapsto-k,\ k\mapsto 0\) in index notation (the latter 0 is the time index), giving zero on other indices. In \(\sum_\mu\partial_\mu G_{\mu0,00}=0\) each spatial term after multiplying by r gives \(A-C+2B\). Thus \(-rA'=3(A-C+2B)\). In \(\sum_\mu\partial_\mu G_{\mu1,01}=0\), the spatial sum gives \(-4B-D-2F+C\). The term \(k=1\) gives \(-2B-D+C\), and each other term gives \(-B-F\). Hence \(-rB'=4B+D+2F-C\). Add one third of the first identity. No contact term is sampled. If B vanishes at a positive r, the representing measure vanishes, so (3) and (4) force all readings to vanish identically. Exclude that case by nonzero stress. Thus every ratio used here is defined.

### 2.1 An energy from one angular ratio

**PROVED.** Let \(\mu\) be the bottom of the energy support of H. Then
\[
               \boxed{\displaystyle\lim_{r\to\infty}
                    {4P(r)+2Z(r)\over r V(r)}=\mu .}              \tag{5}
\]
For a positive Laplace transform its negative log derivative is a decreasing weighted mean of E with derivative minus the variance. It tends to the support edge. Indeed a fixed interval just above the edge has positive mass, and energy-weighted contributions above any larger interval are exponentially smaller, reserving a fixed heat factor for integrability. So (4) proves the limit for \(\mu=0\). If \(\mu>0\), the lower edge of B is the same by (3). Each nonzero four-momentum in the joint support of the **whole centered tensor** has invariant mass at least \(\mu\). Here is why. An open positive-energy region missing from H is missing from \(T_{00}\) by (3). On a smaller relatively compact region it is missing from every sufficiently small boost of that entry. Contractions with \(v\otimes v\) for an open set of unit timelike v span all symmetric tensors, by homogeneity of a quadratic polynomial. Hence the whole tensor is missing there. The reverse implication is immediate. This is also the support argument of [2713 §3.1](drafts/push/2713.md#L38). Lorentz invariance then permits approach to rest for timelike momenta and to zero for any null orbit. For a mixture the same argument applies almost everywhere by using a countable base, or by covariance of the integrated positive measure.

Consequently the Cauchy–Schwarz bound for A gains the factor \(|p|^2/E^2\le1-\mu^2/E^2\), which vanishes at the edge. Splitting at \(\mu+\delta\), then taking \(\delta\downarrow0\), gives \(A/B\to0\). Substitute in (4). This proves (5) also for a continuum of masses accumulating at threshold. By the same support argument the spatial traceless stress has the same lower energy edge. Indeed if \(T_{11}-T_{22}\) vanishes below M then so do its rotations. Small boosts along 1 with both signs give \(T_{01}=0,\ T_{00}+T_{11}=0\) on smaller intervals, and conservation gives \(T_{00}=0\). Let the boost shrink.

**CITED for the physical implication.** The gap \(\Delta\) obeys \(\mu/2\le\Delta\le\mu\) with the extra implementing, locality, analytic continuation and domain inputs of [2714 Theorem B, steps 2–4](drafts/push/2714.md#L133) or [2713 §§3.1–3.2](drafts/push/2713.md#L38). Alternatively \(\mu>0\) gives a gap directly by [VT, Corollary 3](record/library/opus56-free-e.md#L198), since \(B\) is exactly the momentum-density vacuum pair with the Wick sign reversed. This alternative requires the VT hypotheses. Only the angular statement through (5) is needed for the energy of the stress channel itself. No identification with a single glueball mass is implicit.

**PROVED, controls.** A free Maxwell field has \(P=Z=V>0\), hence \(K=6\) at every radius. To see this, differentiate the Euclidean propagator proportional to \(|x|^{-2}\) at both ends and antisymmetrize to get a curvature covariance proportional to \(|x|^{-4}\wedge^2(I-2nn^\top)\) at \(x=rn\). Wick contracting the trace-free quadratic stress then pairs \(D_*=\operatorname{diag}(0,1,-1,0)\) against its conjugate by \(I-2nn^\top\), with a positive coefficient times \(r^{-8}\). The coefficient is direction-independent by rotation of the two-form indices, and nonzero by the nonzero quadratic. Conjugation preserves \(D_*\) for either axis here and negates it on the bisector. Compare [2718 §11](drafts/push/2718.md#L145). A Maxwell infrared leading term with smaller corrections has \(K\to6\). In a gapped phase (2) and (5) force \(P/V\to\infty\) even if the lightest visible state has spin two. The sign at \(3:2\) is
\[
       G\big(r(3e_1+2e_2)/\sqrt{13}\big)=(25P-144V)/169.           \tag{6}
\]
It starts negative in the Maxwell ultraviolet limit and must eventually turn positive in a gapped vacuum. The shape of the zero is also constrained. In \(0<\theta<\pi/4\), \(\tan^2 2\theta=P/V\) at the zero. By (2), \(K/10\le P/V\le K/4\). For a positive edge the angular distance of the zero from the diagonal is therefore of order \(1/\sqrt{\mu r}\). This is a statement about angle. The physical distance from the diagonal grows as \(\sqrt{r/\mu}\).


## 3. Separate starting the change from keeping it

The single sign in (6) asks for a large effect. The next calculation lowers the required gain to **any strictly positive margin**, and splits it into two questions with different counterexamples. These are the proposed starts.

Write \(d=-r\,d/dr\). To avoid confusing the field J with a reading, use the following notation throughout the plan:
\[
 \begin{array}{ll}
 I=7P+Z-8V, & M=P+3Z-4V,\\
 U=P+Z-2V, &10U=I+3M .
 \end{array}                                                       \tag{7}
\]
All are zero for Maxwell at every length. All use the *same* shear difference. Put \(T=\langle\operatorname{tr}J(r e_0)\operatorname{tr}J(0)\rangle_c\) and \(L=G_{00,\operatorname{tr}}=A+3C\). The letter T in this section denotes a pair, not a transfer matrix.

### 3.1 Two Ward identities that remove unwanted terms

**PROVED.** Under §2,
\[
 \begin{split}
 (d-4)L&=-T,\qquad 6B=(d-4)A+L,\\
 I&=\tfrac23(d-8)^2 A-\tfrac13(T+28L),\\
 U&=(d-8)W,\qquad W=(24B-4A+L)/15,\qquad V/5\le W\le2V/5 .
 \end{split}                                                       \tag{8}
\]
For the first row contract the second slot with the trace. The three transverse derivatives give \(3L-(T-L)\). The other equality is the first equation in the proof of (4). For the slot 11 the transverse derivatives give \(dC=3C-3D+4F-2B\), since \(G_{22,11}=D-2F\). Combine with \(dB=4B+D+2F-C\):
\[
 Z=\tfrac25((3d-10)B+d C),\qquad P=dA/3+(d-6)B-Z/2 .
\]
Substitution of \(3C=L-A\) and the first row gives the two identities in (8). This algebra explains the coefficients 7 and 8. In I the first derivative of the scale-normalized energy pair cancels. In U both types of homogeneous dimension-four spectrum cancel, even if the trace is nonzero.

Here is the positivity check for W. Use the positive conserved stress shell representation [run 2456 (839)–(841)](record/ym4d-method-transfer-astra63/transfer.md#L15506), as an explicit additional **CITED** input. With \(s\) the invariant mass squared, \(q=|\mathbf p|^2,\ E^2=s+q,\ \eta=\operatorname{diag}(1,-1,-1,-1)\), the two kernels are \(R_{ab}R_{cd}\) and \((R_{ac}R_{bd}+R_{ad}R_{bc})/2-R_{ab}R_{cd}/3\), \(R=p p^\top-s\eta\), against positive measures in s times \(e^{-rE}d^3\mathbf p/(2E)\). Include a longitudinal null mass in the first. The Wick signs give L as the contraction with \(\eta\) in the second slot. Since \(\operatorname{tr}_\eta R=-3s\) and \(\mathbb E_{\rm ang}p_1^2=q/3\), the contributions after spatial angular averaging are
\[
\begin{array}{c|cc}
       &0&2\\ \hline
 A&q^2&2q^2/3\\
 B&(q^2+sq)/3&(2q^2+5sq)/9\\
 L&-3sq&0\\
 T&9s^2&0\\
 15W&4q^2+5sq&(8q^2+40sq)/3
\end{array}
\]
For example the mixed spin-two square before averaging is \(q(s+p_1^2)/2+E^2p_1^2/6\). Each column gives \(12B\le15W\le24B\). This proves (8), including positivity as a Laplace transform. No scalar improvement or almost massless component has been thrown away.

### 3.2 An actual starting signal, including the coefficient

**PROVED conditional on the stated inputs.** In the selected hierarchy put \(u=\log(1/r)\), with the units of the construction, \(b=3\dim\mathfrak g/\pi^4\). If \(\phi\ge0\) is smooth, compactly supported in \(1<v<2\) and has integral one, then
\[
 \boxed{\displaystyle
 \lim_{h\to\infty}\int\phi(v)\,(hv)^2 r^8 I(r)\,dv=2b,\qquad
                          r=\exp(-hv).}                           \tag{9}
\]
The finite distances inside any fixed such interval are physical distances. This is a small ultraviolet effect. It does **not** locate the onset of the gap.

**CITED.** Use [CorrelationHierarchy.lean, TraceTest.shortDistance](./_releases/OpenAI-YM-20261104/lean/YangMills/CorrelationHierarchy.lean#L177) giving \(u^2 r^8 T\to b>0\) in the **selected** vacuum, and [ShortDistance.lean, MaxwellLimit.mixed](./_releases/OpenAI-YM-20261104/lean/YangMills/ShortDistance.lean#L98) giving convergence of \(r^8 A,r^8 V\) to finite constants with the latter positive. In [FreeFields.lean](./_releases/OpenAI-YM-20261104/lean/YangMills/FreeFields.lean#L61) normalization put \(v_*=8\dim\mathfrak g/\pi^4\). Indeed on a transverse axis the four distinct squared curvature components in X have Wick squares \(2/(\pi^4 r^8)\) per color each, with zero cross terms, by the double curl. Thus \(r^8 V\to v_*\), \(r^8 A\to 3v_*/8\) by (4) for the homogeneous limit. The latter also follows by summing the six squares with coefficients of modulus \(1/2\). The trace amplitude has **not** been assumed for every phase.

Proof of (9). From (8), \(r^4 L(r)=r_0^4L(r_0)-\int_r^{r_0}s^3T(s)\,ds\) for any fixed \(r_0>r\). Consequently \(u^2 r^8 L\to-b/4\), by integration of \(s^{-5}(\log(1/s))^{-2}\) near zero or differentiation of the comparison primitive. Hence the last term of I contributes \(2b\). For \(f(u)=r^8 A(r)\), \(r^8(d-8)^2 A=f''(u)\). Integrate twice by parts in v. Its integral becomes \(\int(v^2\phi(v))'' f(hv)\,dv\), which tends to zero because f tends to a constant. This works even when differentiating a little-o remainder would be illegal.

**PROVED.** Write \(Y[R]=\int_R^{2R}r^8Y(r)\,d\log r\). There are arbitrarily small **whole doubling intervals** with \(I[R]/V[R]\ge c/\log^2(1/R)>0\), common to every phase and to the ordinary mixture. Start with the selected phase. Put \(a=\log2,\ R=\exp(-u-a)\). On \([u,u+a]\) the integral is
\[
 I[R]=\tfrac23(f'(u+a)-f'(u))+(2b+o(1))a/u^2 .
\]
If \(I[R]<ba/u^2\) for every sufficiently large real u, then \(f'(u)-f'(u+a)\ge c_1/u^2\). The first-derivative version of MaxwellLimit.mixed gives \(f'(u)\to0\), since the limiting homogeneous pair has degree \(-8\). Summing the derivative differences from each u to infinity would give \(f'(u)\ge c_2/u\) throughout that tail, contradicting convergence of f. The start R is freely chosen. This does not assert the sign on every short interval.

For the common start use a quantitative clause separate from the trace test. [ShortDistance.lean, FixedFieldLaws.phaseBound](./_releases/OpenAI-YM-20261104/lean/YangMills/ShortDistance.lean#L42) supplies [FieldMeasurements.lean, PhaseBound](./_releases/OpenAI-YM-20261104/lean/YangMills/FieldMeasurements.lean#L19). Apply it to the two fixed grade-four X labels, the three unit displacements and exponent loss \(1/2\). The change of any of \(r^8P,r^8Z,r^8V\) between the selected sector and **any** character or the unselected law is at most \(2\sqrt r\) for all sufficiently small r. Hence the change in \(I[R]\) is at most \(32a\sqrt{2R}\), negligible against \(ba/u^2\). Also \(V[R]\to av_*\) uniformly. For instance one can take \(I[R]/V[R]\ge b/(4v_* u^2)\) on the good tail of the chosen intervals. This argument transfers (9) as well. It does not need to transfer a claim about the trace expectation or the infrared limit.

**FAILED as a physical argument.** This recovers a non-Abelian signal in a combination of traceless pairs without identifying a bare trace plaquette. It is consistent with all that signal disappearing at larger distances. In particular it does not follow that M is positive, or even that I stays positive, from the trace anomaly alone.

### 3.3 What would suffice, with two genuinely different failure modes

**PROVED relative to VT and (8).** Take \(R_j=2^jR_*\), \(j\ge0\), any \(R_*>0\), in the same qualifying phase. The following two tail estimates together give a gap:
\[
 \begin{array}{lll}
  \text{I.}& I[R_j]\ge\delta V[R_j] &\text{for some }\delta>0,\\
  \text{II.}& M[R_j]>0. &
 \end{array}                                                       \tag{10}
\]
Only eventual validity is needed. For \(w(r)=r^8W(r)\), (7)–(8) give exactly
\[
 w(R_j)-w(2R_j)=U[R_j]\ge (\delta/10)V[R_j].
\]
Summing shows \(\int^\infty r^8V(r)\,d\log r<\infty\). Since V decreases, the integral on \([r/2,r]\) bounds \(r^8V(r)\) from below up to a positive constant. Hence \(r^8 B(r)\to0\). Apply VT Corollary 3. Equivalently the common proof may use the mixed X pairs, with no centering ambiguity. In that case assume the cited spectral inputs for the phase integral, apply Tonelli to the positive V integral, and then apply VT separately in almost every phase. Check that the necessary identification holds there. A claim for the selected sector cannot simply be substituted for a claim about a mixture, in either direction.

**PROVED, slack.** In (10) one can replace the second bound by \(M[R_j]\ge-\delta V[R_j]/6\), or allow summable additional absolute errors in the two integrated bounds. One can also use a tail of finite initial sums with the same starting index and a bounded debt independent of the last index. The proof is the same telescope. Under a physical gap (5) and (2) give \(P/V\to\infty\) and \(Z\ge0\), so both strict tests pass with arbitrarily large fixed margins eventually. They fail for a photon, which has exactly \(I=M=0\). Strictness in II is useful as a control, not logically needed with I.

**PROVED, separate counterexamples.** Neither estimate alone is equivalent to the desired conclusion in the class of stress laws.

* A canonical free massless scalar has \(P:Z:V=10:2:6\). Differentiate its propagator, replacing the transport \(1-2nn^\top\) in the Maxwell calculation by \(1-4nn^\top\) on its gradient. The trace part of the canonical stress cancels in X. The contraction is proportional to \(2-8 n^\top D_*^2 n+16(n^\top D_*n)^2\), giving the three values above. It passes I with \(\delta=4\), while \(M/V=-4/3\). A nonzero positive scalar component can mask a photon for I.
* A product of a nontrivial gapped stress theory (a free massive scalar suffices) and a free photon has \(M>0\) eventually, entirely from the massive summand, and \(I/V\to0\). It passes II, even with a true positive sign. It fails I. This is also a counterexample to taking a finite successful window as a proof. Adding enough massive copies gives any fixed finite list of strict successes available for that massive model, without removing the photon.

These are controls, not alternative pure gauge constructions. The strict first tests in (10) exclude an exact free Maxwell law. The pair, including the margin, is needed against emergent light. An assumption of a traceless infrared limit is unnecessary.


## 4. How to put the tests on the Wilson law

**PROVED, geometric conversion.** Define \(C_{34}=G(r(3e_1+4e_2)/5)\). Then \(625C_{34}=49P-576V\), and
\[
 \begin{split}
       72 I&=455P+72Z+625C_{34},\\
      144 M&=95P+432Z+625C_{34}. 
 \end{split}                                                       \tag{11}
\]
Thus use three integer displacements of equal length \((5n,0,0),(0,0,5n),(3n,4n,0)\) in spatial coordinates, with no change to the box, action or detector. This is also an operational definition of the lattice tests. There is no claim of continuous rotations on the lattice. In particular the value inferred for V is an extrapolation until the ordered limits. At fixed radii first use finite quadratures in the continuum statements, with lattice positions rounded on the three rays, then improve quadrature last. This needs only separated point convergence. The alternative direct positive-cost construction below is preferable for inequalities between V and the other readings.

**CITED, two distinct interfaces.** The primary route now uses the **ordinary mixture**. The common short-distance start in §3.2 permits this choice. The unselected readings can use one grade-four token representing X after a hierarchy is fixed. See [CorrelationHierarchy.lean, Reconstructed.represents and mixture](./_releases/OpenAI-YM-20261104/lean/YangMills/CorrelationHierarchy.lean#L117), [LatticeFields.lean, finiteMoment](./_releases/OpenAI-YM-20261104/lean/YangMills/LatticeFields.lean), and [WilsonLattice.lean, WilsonData and AdjointOn](./_releases/OpenAI-YM-20261104/lean/YangMills/WilsonLattice.lean). A convenient **additional hypothesis**, only for the bare version, is separated-pair matching with a common real nonzero factor per insertion for the clover
\[
 X_{\rm pl}=\beta\sum_{b=0,3}(p_{1b}-p_{2b}),\qquad
 p_{ib}(x)=\text{average of }1-\operatorname{Re tr}U_p/2
              \text{ over the four }ib\text{ faces at }x .
\]
See [run 2456 CXVII.6, (799)](record/ym4d-method-transfer-astra63/transfer.md#L14834) for the older replacement argument and [2714 near Theorem B](drafts/push/2714.md#L133) for its status on this interface. A common square cancels in comparisons at the same cutoff. Symmetry by itself proves neither a nonzero matching coefficient nor the error bound. Work with the same mixture for both estimates. For a phase by localization, the relevant input would be the joint law of the finite list of separated pairs via products of far translates, as in [2718 §18](drafts/push/2718.md#L380), followed by a support argument. Conditioning a finite lattice directly on a continuum character is unjustified.

### 4.1 What happens if the box is held fixed?

**PROVED relative to [2667 §2.4b, Theorem F, fixed-box part](drafts/push/2667.md#L307).** For the bare version the first lattice artifact favors **both** tests. An equally local modification can reverse both signs. This is why a finite weak-box sign, even for the right action, is an insufficient deliverable.

Here are the quantifiers. Choose a large but finite list of radii \(r=5n\) in lattice steps, then a sufficiently large fixed even side N in sites, then take \(\beta\to\infty\) with N fixed. Choose n large before N. This is an iterated test of uniform claims. No unbounded sequence of physical annuli fits inside this one box. In particular it is not a counterexample to a theorem using the matched order of limits. The fixed-box input gives the free lattice curl plus constant modes. For moment convergence at each fixed N the partition asymptotic in [2667 §2.2, step 3](drafts/push/2667.md#L145) bounds \(E\exp(\beta S/2)=Z(\beta/2)/Z(\beta)\), with S the unscaled nonnegative action. In the limiting free law the constants vanish in moments as N grows (the transverse Gaussian in step 3 has scale \(1/\sqrt{N^4}\) in the rescaled commutators). Equivalently take that moment conclusion as part of the fixed-box input. It suffices to compute in the infinite free lattice law at each fixed n first and preserve strict signs by choosing N large enough.

**PROVED, calculation.** Divide the covariance of \(X_{\rm pl}\) in this law by \(\dim\mathfrak g/(2\pi^4)\). With r in sites the coefficients of \(r^{-8}\) and \(r^{-10}\) are as follows. The second coefficient includes the offsets of the four face centers.
 
| displacement or combination | leading | lattice curl correction | face centers | total second |
|---|---:|---:|---:|---:|
| P | 4 | 40 | 12 | 52 |
| Z | 4 | 40 | 20 | 60 |
| \(C_{34}\) | \(-2108/625\) | \(-370168/78125\) | \(-6324/625\) | \(-1160668/78125\) |
| inferred V | 4 | \(1068/125\) | 12 | \(2568/125\) |
| I | 0 | \(31456/125\) | 8 | \(32456/125\) |
| M | 0 | \(15728/125\) | 24 | \(18728/125\) |

Derivation. Use unit vector n here for direction. The center-to-center Fourier symbol for the two derivatives is \(\hat k_i\hat k_j/\sum\hat k_l^2,\ \hat k_l=2\sin(k_l/2)\). For the \(ib,jc\) curl entry take \(\delta_{bc}T_{ij}+\delta_{ij}T_{bc}\), since \(i,j\in\{1,2\}\), \(b,c\in\{0,3\}\). In units omitting \(\pi^{-2}\), \(T=r^{-4}T^0+r^{-6}T^1+O(r^{-8})\) where with \(Q=\sum n_i^4\)
\[
 T^0_{ij}=\delta_{ij}/2-2n_i n_j,\quad
 T^1_{ij}=(-3/2-3n_i^2+4Q)\delta_{ij}
       +(9-40Q)n_i n_j+12(n_i^3 n_j+n_i n_j^3).
\]
Indeed the degree-two symbol correction is
\[
 -\frac{k_i^3k_j+k_i k_j^3}{24|k|^2}
     +\frac{k_i k_j\sum k_l^4}{12|k|^4}.
\]
Fourier invert by differentiation of \(1/(4|x|^2)\) and \(-\log |x|^2/16\), the Green and iterated Green kernels with \(\pi^{-2}\) removed. The first constant follows from radial flux on the three-sphere, the second by applying the negative Laplacian. Polynomial ambiguities at zero momentum are removed by the displayed derivatives (equivalently use the radial homogeneous extension up to a delta for \(|k|^{-4}\)). Localize near zero with a smooth cutoff. Away from it the full phase-adjusted integrand is smooth periodic in lattice coordinates, giving arbitrary inverse powers by integration by parts. For the homogeneous terms the removed high-frequency part also has rapid decay away from the origin by taking sufficiently many integrable derivatives. On dyadic momentum shells of radius \(\lambda\) the remaining Taylor error costs \(C_m\lambda^8(1+\lambda r)^{-m}\), since the degree-four remainder has derivatives of order j bounded by \(C_j\lambda^{4-j}\). Sum with \(m>8\). This justifies the expansion also at the finitely many shifted centers.

Let \(K^j\) be the curl combination of \(T^j\) including its radial power. For each \(ib,jc\) use sign \(+1\) for \(i=j\) and \(-1\) otherwise. By Wick's formula sum, with this sign, the following three expressions evaluated at unit n:
\[
 (K^0)^2,\qquad 2K^0K^1,\qquad
                 \tfrac18\sum_{l\in(i,b,j,c)}\partial_l^2 (K^0)^2.
\]
The last sum counts repetitions. The two independently averaged face centers have signed offsets \(1/2\) on each of their two axes. The odd terms vanish. To give details of the substitutions, for n in the 12 plane put \(m=n_1^2 n_2^2\). The first two sums give \(4(1-8m)\) and \(4[(1-4m)(10-80m)+4m(-19+80m)]\). For the third use \(K^0=\delta_{ij}\delta_{bc}|x|^{-4}-2(\delta_{bc}x_ix_j+\delta_{ij}x_bx_c)|x|^{-6}\) and \(\partial_l^2 |x|^{-p}=p(p+2)n_l^2-p\) at unit length. The sum is \(12(1-8m)\). On the transverse axis exchange the two index sets in the kernel, retaining the sign on i,j, giving \(4,40,20\). Insert \(m=144/625\) and (11). Errors in the table are \(O(r^{-12})\).

**PROVED, stencil control.** Replace \(X_{\rm pl}\) by \((1+c\Delta_{\rm lat})X_{\rm pl}\), here \(\Delta_{\rm lat}\) means the nearest-neighbor second difference summed over four axes, unrelated to the spectral gap of §1. In a separated continuum limit with the common normalization this leaves X unchanged, by continuity and the fixed finite number of shifts. In the table it adds \(2c\) times the Laplacian of the leading homogeneous covariance to the second coefficient. That covariance is \(r^{-8}[4-8(n_1^2+n_2^2)+8(n_1^2-n_2^2)^2]\). Its Laplacian on the unit sphere is \(160-256(n_1^2+n_2^2)+192(n_1^2-n_2^2)^2\), evaluating the full ambient Laplacian there. This adds \(128c\) to I and \(384c\) to M. Taking \(c=-3\) reverses both signs. Consequently a fixed **positive margin** for I fails on sufficiently large finite windows of the fixed-box control. A **strict sign** for M need not fail there with the clover. It is positive at this order, tends to equality relative to V as n grows, and reverses on the modified stencil. These results also hold on a finite quadrature of a doubling with positive weights by taking all its nodes sufficiently large, then N sufficiently large. This says nothing about a sign at arbitrary fixed fractions of the period.

**CITED, reproducibility.** [Exact rational jet evaluation](work/angles.py) and [output](work/angles.log) implement the three sums. [Initial output](work/angles-initial.log) failed the exact-arithmetic requirement because an empty kernel sum was divided as an integer by 4. I changed the multiplier to an exact fraction and ran the corrected calculation once. The initial decimals are unused. The analytic expansion above carries the proof. The script is a bookkeeping check, not independent certification.


### 4.2 Calculation for I. The sign needed when the anisotropy is small again

**PROVED.** Put \(Y=7P+Z\) and \(a(R)=Y[R]/V[R]\). In the continuum \(a\) is smooth. For a reading B use the notation
\[
 B_\pm[R]=\int_R^{2R}r^8 B((1\pm h)r)\,d\log r
         =(1\pm h)^{-8} B[(1\pm h)R],\quad 0<h<1/2 .
\]
The subscript indicates a shifted argument with the **old** weights. Fix \(\lambda>8\) and a physical \(R_0\) with \(a(R_0)>\lambda\). In the selected vacuum a small such margin exists by (9) and the interval argument. To keep it sufficient to the right it would suffice to prove the following **only at a proposed contact** \(R>R_0,\ a(R)=\lambda\):
\[
              Y_-[R]+\lambda V_+[R]<2\lambda V[R]
                  \quad\text{for some }h=h(R)>0 .                 \tag{12}
\]
For the proof put \({\cal E}(B)=\int_R^{2R}r^8(-rB'(r))\,d\log r\). By positivity of each spectral measure and \(1-e^{-x}\le x\le e^x-1\),
\[
 (V[R]-V_+[R])/h\le{\cal E}(V),\qquad
                {\cal E}(Y)\le (Y_-[R]-Y[R])/h .
\]
Hence \(d a/d\log R=(\lambda{\cal E}(V)-{\cal E}(Y))/V[R]>0\). A first contact from above would have nonpositive derivative. Conversely a strictly positive derivative at contact gives (12) at sufficiently small h. In particular (12) is a first-derivative test. A tangency can defeat this tactic without defeating (10). The tactic can be restarted beyond a dip if there is an independent later anchor. No monotonicity everywhere is called for.

**PROVED, why this is delicate.** In Maxwell at its own level 8 the left side divided by \(8V[R]\) is \((1-h)^{-8}+(1+h)^{-8}>2\). The test must overcome the positive curvature cost. At contact the two quantities to compare at first order are the **mean \(rE\)** in the two ordinary positive channels Y and V, with respective heat and \(r^8\,d\log r\) weights. The second order cost is half the sum of the corresponding second moments times \(h^2\) after normalization. This follows by Taylor expansion under the exponentially damped integrals. The two means are both 8 for Maxwell. An error of order one per normalized channel is useless.

**PROVED, finite implementation.** Take time perpendicular to a spatial wall on the original even periodic lattice, with a second wall half a period away. In one arm use the three labels
\[
 J_{00}-J_{11},\qquad J_{11}-J_{22},\qquad 2J_{01}.
\]
Use reflection *and conjugation*, with the Wick sign on the third entry. The continuum reflected squares give P, Z, V at the same radius. At a fixed separation r, place the insertion at the nearest allowed height to \(r/2\) and denote by \(p_r^i\) its conditional mean given the two complete spatial walls. On the finite law \(\|p_r^i\|^2\) equals the reflected pair, since after pinning those walls no plaquette meets both open arms, and the two conditional laws are mirrors. This needs stencils inside the arm and the reflected partner prescribed by the lattice adjoint. No marginal regularity of an arbitrary orbit is required. Use the direct sum \((\sqrt7\,p^1,p^2)\) for Y and \(p^3\) for V. Quadrature makes (12) a comparison of three sums of norms on **one probability law**. Use separate continuum phase hypotheses when the desired law is selected. This application of [2710 (4)–(6)](drafts/push/2710.md#L193) has no time difference on the insertion and does not set the second wall to its vacuum value at finite period.

There is a more specific Wilson calculation to try here. For each channel place two copies of its insertion in the **same** bridge, one at each of \(s=(1-h)r/2\) and \(s+hr/2\). Write \(X_s\) for the spatial slice, D for the pinned walls, \(\sigma=(s+s')/2\) for an intermediate cut with \(s'=s+hr/2\), and \(m_i=E[F_i\mid X_\sigma,D]\), for an insertion \(F_i\) on either side. Then \(p^i=E[m_i\mid D]\) and
\[
 \|p^i\|^2=E|m_i|^2-E\operatorname{Var}(m_i\mid D).              \tag{13}
\]
The same formula applies to the forward pair. For a trial function of \(X_\sigma,D\), eliminate the variable \(X_\sigma\) last. Its conditional weight is the product of the two continuing Wilson kernels divided by their convolution. For the variance use two independent draws with that same weight. This retains the normalization for each actual bridge. The useful comparison is of the **difference** of the costs for the odd temporal entry and the two even entries. Bounds identical for all three can reproduce the Maxwell answer. Equation (13) alone makes no gain.

### 4.3 Calculation for II. What a negative answer would have to carry

**PROVED.** A useful separation of responsibilities is
\[
                I-2M=5(P-Z).                                    \tag{14}
\]
Where \(P[R]\le Z[R]\) any positive I already does the job. In the other region a fifth of I has to cover the excess of P over Z. The derivatives in (8) used neither the sign nor the smallness of this excess. A light scalar is an actual danger.

Here is a second calculation that locates the cost in the unmodified law. In the shell notation of §3.1 put \(z=q/E^2\in[0,1]\). Divide each of the two shell kernels for M by \(E^4\):
\[
 m_0(z)=1-\tfrac{14}3 z+z^2,\qquad
 m_2(z)=(60-160z+84z^2)/9 .                                     \tag{15}
\]
For verification, the kernels for P before division are
\[
 s^2+\tfrac83 sq+\tfrac{28}{15}q^2,\quad
 \tfrac23s^2+\tfrac49 sq+\tfrac{56}{45}q^2,
\]
and those for Z are \(4q^2/15,\ 2s^2+4sq/3+8q^2/45\). Contract the two tensors of §3.1 with the corresponding differences. The time-space signs make P the norm of the sum of the Minkowski 00 and 11 entries. Use the spherical means \(p_1^4=q^2/5,\ p_1^2p_2^2=q^2/15\) under averaging, from a uniform direction cosine and the square of the sum of the three squared components. Subtract \(4V=16B\) from \(P+3Z\). This proves (15).

Both signs are strictly favorable up to \(z=1/5\) and strictly adverse from \(z=3/5\) through 1. The intermediate interval cannot be ignored. For Maxwell the spin-two mass-squared density is constant by homogeneity, and the scalar sector is absent. In fact with \(s=E^2-|\mathbf p|^2\) the measure \(ds\,d^3\mathbf p/(2E)\) becomes \(2\pi E^3\sqrt z\,dE\,dz\) after angular integration. Thus at **each energy**
\[
             \int_0^1 \sqrt z\, (60-160z+84z^2)\,dz
                          =40-64+24=0 .                          \tag{16}
\]
The homogeneity statement follows by scaling the positive measure on the half-line, since the kernel has degree four and the shell measure degree two. There is no null pole at degree eight. It is therefore insufficient to show just that some slow spatial velocities arrive. One needs a comparison of positive and negative contributions with the weight in (15).

**PROVED, implementation without separating spins.** Multiply the **actual reflected combination** \(P+3Z-4V\), angularly averaged, by the same bounded function of \(E,\mathbf p\) in every entry. For any partition of unity in z this gives exactly the corresponding split of (15); it does not require division by \(s^2\) near the light cone. Here is a bounded approximation using only finite Wilson pairs. At fixed r reserve half the heat, \(e^{-rE/2}\). Cut away \(rE<\epsilon\) and \(rE>B_0\) continuously. The price is bounded by the same discarded weights in the **positive** \(P+3Z+4V\), vanishing as the cutoffs are relaxed at fixed R (no zero-energy weight). On the compact cone remaining, use polynomials in \(e^{-rE/4}\) times spatial translation factors \(e^{ir p\cdot y}\). To control outside the compact, first extend the residual continuous function of \(e^{-rE/4}, r\mathbf p\) by a radial momentum cutoff to a larger periodic cube, setting it to zero beyond the energy support. Choose the cube so no periodic image is met at energies in support. Approximate uniformly on the product of the interval and torus by the self-adjoint algebra separating points. This gives errors bounded by the uniform tolerance times \(P(r/2)+3Z(r/2)+4V(r/2)\). Every term is an ordinary pair at a positive time and a spatial translate. Equivalently use a polynomial square for nonnegative weights. Pass the lattice limits for the finite list before improving accuracy. No estimate on the translated covariance itself comes from this approximation.

**ARGUED, optional weak-scale check for II.** There is a rather small cancellation even at the first perturbative order that could pay for this comparison. In [Zoller and Chetyrkin, (1.13), (4.1)–(4.3)](https://arxiv.org/pdf/1209.1516#page=11), for pure glue the relative first correction to the tensor coefficient derivative is \(-5 C_A a_s/9\) with \(a_s=\alpha_s/\pi\), and the scalar coefficient starts at second order. Running at one loop gives \(a_s\simeq 6/(11 C_A u)\). **GUESS as a matching input here.** Suppose the separated W obeys
\[
   r^8 W=(3v_*/10)\big(1-10/(33u)+o(1/u)\big).
\]
This needs a conversion of the tensor coefficient and contact subtractions to the specific hierarchy. I have not established it. **PROVED conditional arithmetic.** Average as in (9), now integrating by parts once in \(r^8 U=\partial_u(r^8 W)\). The coefficient in units of \(v_*\) is \(1/11\), while (9) gives \(3/4\) for I. Thus the analogous coefficient of M would be \((10/11-3/4)/3=7/132\). This predicts a favorable small sign and no persistence. Neither the perturbative conversion nor the sign is used for (10). If the coefficient fails, keep the exact identities and abandon any all-scale inference from this guide.


### 4.4 A calculation on Wilson's weight, before any limits

**PROVED, finite.** Here are two ways to start work on (11) which actually use the action. They are exact for the clover. The continuum use of this specific insertion has the matching obligation in §4.

1. Use axis 1 as the transfer direction. Let \(\mathcal B\) multiply by the half spatial weight and \(\mathcal K\) be the tensor product of the independent one-link convolutions by \(e^{-\beta(1-\operatorname{tr}U/2)}\). On slice gauge invariants the transfer is \(D=\mathcal B\mathcal K\mathcal B\). Indeed integrating the time links averages a gauge transformation on the next slice, the orthogonal gauge projection. The central convolutions commute with this projection. On the SU(2) representation of dimension d the eigenvalue of a single convolution is
\[
 c_d=\frac{2e^{-\beta}}{\pi d}\int_0^\pi e^{\beta\cos t}\sin t\sin(dt)\,dt
                  =2e^{-\beta}\mathrm I_d(\beta)/\beta .
\]
The first equality is the class integral of the character divided by d (the Haar radial density on the unit three-sphere is \(2\sin^2t/\pi\), and the symmetric power of degree \(d-1\) has character \(\sin(dt)/\sin t\)). For the second integrate by parts, with \(\mathrm I_d=\pi^{-1}\int_0^\pi e^{\beta\cos t}\cos(dt)\,dt\). Positivity follows also by expanding \(e^{\beta(z+1/z)/2}\) on the unit circle. A marked time face \(\beta p\) on that link replaces \(c_d\) by \(-\beta c_d'\), so the insertion relative to the unmarked convolution is exactly
\[
              b_d=\beta+1-\beta\,\mathrm I_d'(\beta)/\mathrm I_d(\beta).
                                                                    \tag{17}
\]
Keep the d-independent part until the full traceless sum has been assembled. This is not a large-spin approximation. Use the product \(\mathcal K b_d\), which is bounded as the marked convolution, rather than an unbounded ratio by itself.

For X take the clover above, and for the Z experiment exchange axes so that the insertion is the clover for \(J_{22}-J_{33}\), still with time 1. Let \(B_X\) be the signed sum of just its spatial face terms at the middle slice, and \(D_X=\mathcal B\mathcal K\sum_e w_e b_{d_e}\mathcal B\). Sum over the temporal faces on the outgoing step of that slice. Each weight is the sign in X times \(1/4\) for each incident clover face, with d the representation on its spatial link. The incoming step has the identical list by reflection. The exact two-step marked operator is
\[
                  N_X=D B_X D+D_X D+D D_X .                      \tag{18}
\]
This follows by separating the middle and the two adjoining time steps in the path integral. The expected clover vanishes by permutation symmetry of the cube. For period L and \(2\le k\le L-2\) the pair at time k and spatial shift y is
\[
 { \operatorname{Tr}\left(N_X D^{k-2}\tau_y N_X\tau_y^{-1}D^{L-k-2}\right)
                       \over \operatorname{Tr}D^L}.
\]
In a joint translation and transfer eigenbasis each term has a nonnegative weight times \(\cos((p_i-p_j)\cdot y)\), by pairing conjugates. The square is **of the sum (18)**. In (11) use \(k=5n,5n,4n\), with \(y=0,0,3ne_2\) respectively. The last equality uses exchange of 1 and 2, changing the sign of both X's. This is an exact finite common normalization with the actual magnetic weight retained. A trace bound without the marked matrix elements would lose the comparison.

2. A local alternative keeps every spatial action term and has no spin truncation. In the clover expand separately over \(b=0,3\) and the two b-links at the marked site. For each such unoriented link, use its positive orientation and write the quaternion as u. Let \(S_1,S_2,S_c\) be the sums of the two neighboring unit staples for each of the three other axes (c denotes the remaining spectator). Orient the staples so that the normalized real trace is \(u\cdot s\). Conditional on the other links the density is proportional to \(\exp(\beta u\cdot S)\), \(S=S_1+S_2+S_c\). Replace that link's contribution to X by
\[
 -\frac{\beta}{4}\frac{g(\beta |S|)}{|S|}
       \big(|S_1|^2-|S_2|^2+S_c\cdot(S_1-S_2)\big),\qquad
 g(t)=\frac{d}{dt}\log\int_{S^3}e^{tu_1}\,du .                  \tag{19}
\]
The continuous quotient at zero is \(\beta/4\), by the variance \(1/4\). Indeed the conditional mean of u is \(g(\beta|S|)S/|S|\), and the constants cancel in the difference. Every face is counted once with its clover weight. At two well separated endpoints expand both sums before conditioning. In each term the two marked links are conditionally independent and do not occur in one another's staples. Hence the pair is exactly the correlation of the two sums of (19). Neighboring links within the *same* insertion were not presumed independent. This formula isolates a cross term in which the other spectator direction is active. No triangle inequality has been taken across that term.

**FAILED as bounds.** (17)–(19) locate candidates for the signed comparison. I do not have its sign. Keeping the exact spatial factor in (18), or the relative directions of the three sums in (19), is essential to these trials. The alternative law in [2721 §21](drafts/push/2721.md#L1032) is a warning about retaining only the temporal convolutions. The modified laws reported in items 12, 26 and 60 do not give the full homogeneous Wilson conditional \(e^{\beta u\cdot S}\) on every link with these unit staples. That is a difference available to exploit, not evidence of the desired sign. Against the transfer-only examples of item 16, (18) uses the same field in two directions and (19) uses exact conditional independence for disjoint plaquette stars.


## 5. Allocation of the 65 findings

**CITED as reports, ARGUED as decisions.** The source of the numbered disposition is [the supplied index](drafts/push/README.md), with direct references above where results enter the mathematics. This is a triage of the reports, not a claim that 65 proofs have been audited.

| Items | Decision | Reason |
|---|---|---|
| 6, 44, 53, 59, 61 | Use now | Take the weak-box control, exact reflected prediction, single stress detector, ordered limits and the fixed-side correction. The angular computation uses the stress part of 59. Its shell count is a separate fallback. |
| 1, 30, 32, 35, 47 | Keep as alternative exits | A cold box, an actual speed through order-one coupling, a twisted-to-periodic transfer, a physical relaxation estimate or a multi-box budget would matter. Stop sharpening the sufficient constants. The program still lacks an action bound at the chosen size. |
| 2, 3, 14, 19, 23, 27, 33, 39, 42, 45, 46, 50, 57 | Close the current information and exchange trials | Keep the finite identities and the rule to retain signs and normalization. A finite price, a relative saving, a reduced range of observation strengths or a wall integral does not estimate its own remaining part. Almost all of the decisive loss can be late. |
| 4, 5, 28, 34, 41, 48, 55, 58 | Stop local proxies for whole signals | Keep rare-weight comparisons and the distinction between color and singlet detection. Thin strings, small patches, linkwise averages, shallow rotations and reconstruction of a charged sign can miss the neutral signal. |
| 7, 8, 11, 16 | Keep as control tools | S3 is useful for finite-size regularity and the memory lower bound is useful against diffusion proposals. Neither excludes an emergent neutral field. Preserve the single-field and conditional independence tests in 16. |
| 10, 13, 15 | Do not start | Helicity can be accidental. Real-time recurrence without the mixed list estimate assumes the spectral separation at issue. A few dyadic trace ratios are insufficient. Keep the analytic zero obstruction. |
| 17, 18, 20, 21, 22, 25, 31, 38 | Park the charged and special-geometry searches | Keep these as photon tests. Reopen with a way to beat the area cost or control neutral heat together with a cheap twist. Suppressing one type of photon or measuring an odd flux does not control uncharged stress. |
| 9, 12, 24, 26, 29, 36, 37, 40, 43, 49, 51, 60, 64 | Retain as falsifiers | Respect the exact action, the one-site translation law, the spatial weights and rare channels. Endpoints, a near-vacuum marginal, shape transport, an absolute seam estimate and a universal electric–magnetic sign can all mislead. An action proof needs to say which example it defeats. |
| 52, 54, 56, 62, 63, 65 | Retire the three starts and the old one-step trials | Keep the stable-bit alternative, physical band targets, mixed incidence tests and the checked compression. Do not optimize their microscopic powers. Reopen only for a lower bound on actual transported weight or a new estimate of the relative losses in (12). |

**ARGUED, five assignments already in progress.** Based on the [09:50 snapshot](drafts/push/now-running.md), leave 2726 its bounded two-slice test (175), independent of the present comparison. If it passes ask exactly where the weight lands on the physical clock. Do not duplicate it. Let 2717 finish its normalized two-region test, which is closest to a useful comparison between channels. Let 2727 finish the full-cover experiment only to the point of deciding whether the missing unrestricted rank has been bounded. Bank 2716's compensated prices and 2720's short-distance powers. Extra simultaneous holes or a larger power of beta at fixed stencil would not change this ordering. A bound on suppression of the *entire* transmitted space at physical width would put 59 ahead of a failed angular trial. Nothing here changes a running job or queue.

**ARGUED, reversals that would change my decision.** If (12) is defeated by a Wilson calculation at a real contact, keep I only if a later independent anchor is available or a signed sum of the losses stays affordable. If II alone fails, first use the slack in §3.3. If neither has a physical bound, put the next effort into an independent measurement of the full shell rank of 59, conditional on progress from 2727. Do not start a third set of diffusion exponents or infer a reason to change the group from these failures. The continuum identities do not depend on rank. SU(2) earns the first trial because (17) and (19) are explicit and the supplied controls are strongest there.

## 6. Evidence, limits and checkpoint

**CITED.** [Input fingerprints](work/sources.sha256) identify the local snapshot of the main sources. The full earlier books are not premises by reference. The sections and precise additional assumptions used here are specified above. The dated local releases are inputs supplied for the task. I have not verified their distribution, analytic construction or kernel receipts. The calculation at fixed N uses the fixed-box weak limit, not a uniform approximation at physical separations. The coefficient estimate after (16) uses a proposed matching, not a proof of II.

**PROVED means a written derivation**, with assumptions where specified. [Angles.lean](work/Angles.lean) is an **unrun** Mathlib draft for finite identities, the shell bounds, constants, a one-step comparison and the debt calculation. No Lean executable was used, no kernel result is claimed and nothing in this job has been independently refereed. The shell representation, the continuum limit, the Wilson signs and the functional analysis are not certified by that file. The only numerical work was small serial rational algebra with no BLAS and no simulation. No peak memory measurement. No external submission, record change, repository edit or account action.

**Checkpoint.** Source revisions in the manifest. The question of allocation is finished. The obstruction is the pair of physical inequalities in (10). Failed routes include direct microscopic coercivity, the sign of an unsubtracted lattice artifact, using a trace moment with its time difference removed, and inferring a late sign from the short-distance coefficient. The next decision is whether a signed Wilson comparison survives in (12) or (15) on actual physical intervals. The plan follows.


---

## Cut here · two starts for the next six to eight hours

**Decision.** Run A first if there is one worker. With two, start A and B together. No third mathematical start. Reserve another model for checking results before use. These are assignments, not launches. Use the house rules in BRIEF.txt, one numerical process total across workers, one BLAS thread and at most 200 MB. Both jobs can be done analytically. Stop early on a stated failure. Write in the assigned job folder only.

**Shared definitions.** Use pure periodic SU(2) Wilson theory at the prescribed November couplings on one refinement. Take mesh to zero at each physical period, volume to infinity along the refinement and only then large distance. Use the unselected mixture for both jobs. Use \(X=J_{11}-J_{22}\), the actual implementing Euclidean stress. The bare alternative in §4 needs separate matching. Use the covariance G of X with itself. At each radius r take
\[
 P=G(r e_1),\quad Z=G(r e_3),\quad V=-G(r(e_1+e_2)/\sqrt2),\quad
 B[R]=\int_R^{2R}r^8 B(r)\,d\log r
\]
for any reading B. All positions are separated. For lattice calculations use the three integer displacements and (11) of this note, or the reflected labels in §4.2. Quadrature accuracy goes to zero last. Take the same sequence \(R_j=2^j R_0\), starting at a short physical interval of §3.2 where \((7P+Z)[R_0]/V[R_0]>8\). Alternatively prove the tail for every sufficiently large R so the choice is immaterial. No knowledge of a numerical strong scale is presumed.

**Why this pair.** \(I=7P+Z-8V,\ M=P+3Z-4V\). On the hypotheses of §§2–3,
\[
       (I[R]+3M[R])/10=R^8 W(R)-(2R)^8 W(2R),
       \qquad V/5\le W\le2V/5 .
\]
A fixed positive margin for I and a favorable sign for M make the integral of \(r^8V\) finite in logarithmic distance. The vacuum threshold theorem then gives a gap almost everywhere, conditional on its inputs. A common gap on the mixture, or a gap in a single phase when testing that phase, gives \(P/V\to\infty\) by (2) and (5). A gap in one exceptional phase need not make the unselected tests true. For a free photon \(P=Z=V,\ I=M=0\). The fixed-box test below always means an analogue on finitely many large lattice radii well inside a sufficiently large **fixed** cube, then \(\beta\to\infty\). Physical annuli cannot stay in that cube.

### A · First priority. Can the angular response disappear again?

**GUESS A, exact first statement.** For some \(\delta>0\) and all sufficiently large j,
\[
           (7P+Z)[R_j]\ \ge\ (8+\delta)V[R_j].
\]
Begin with the contact inequality (12). Pick \(8<\lambda<a(R_0)\) where \(a(R)=(7P+Z)[R]/V[R]\). At a putative first return \(a(R)=\lambda\), try to show, for some \(0<h<1/2\),
\[
 \int_R^{2R} r^8\{(7P+Z)((1-h)r)+\lambda V((1+h)r)\}\,d\log r
                   < 2\lambda V[R].
\]
The backward and forward bounds in §4.2 exclude a return. This is a suggested sufficient tactic. A gapped theory could have an intermediate dip. A theorem starting later is acceptable with a justified later anchor. A is strictly weaker as a detector than the joint conclusion. A canonical massless scalar passes it with margin 4. It fails for Maxwell. The fixed weak cube fails any uniform positive margin as the test radii are chosen large, even though the bare sign can be positive.

**First calculation, hours 0–2.** Read §§3.2, 4.2, 4.4 and [2710 (4)–(6)](drafts/push/2710.md#L193). Use the common walls and the three actual conditional functions in §4.2. For a fixed quadrature and contact, subtract the forward loss of V and backward increase of \(7P+Z\) with their contact weights **before bounding them**. In each difference use \(\operatorname{Re}\langle p_s+p_{s'},p_s-p_{s'}\rangle\) with the same pinned walls. Integrate one intermediate slice by the exact bridge (13), retaining the signed difference of the two conditional variances. Use the temporal convolution and spatial half weights, with (17)–(18) if on the clover formulation. Output the coefficient of h after division by \(\lambda V[R]\), and a bound on the finite-h remainder or the exact finite-h inequality. The continuum coefficient needed is the V mean of \(rE\) minus the Y mean. Reproducing the equality 8 against 8 for a photon is a control only.

**Decision, hours 2–6.** Seek a strictly positive lower bound at contact from the joint Wilson terms, allowing h and the margin to depend on R. Do not differentiate a bare coupling along an unspecified refinement. If the only result at hour two is channel-independent contraction, try once with the shared spatial weights retained. Stop by hour four if it still permits the Maxwell equality, needs a power of the mesh to be fixed, or simply postulates the ordering of the two spectral means. A proved harmful contact refutes this tactic, not A. Hours 6–8 on a pass are for the passage through the contact level, phase coverage and error bounds. If B fails, state the separate result only.

### B · Parallel. Can scalar transmission cancel the gain?

**GUESS B, exact first statement.** For all sufficiently large j prove
\[
              (P+3Z)[R_j]>4V[R_j].
\]
Equivalently \(5(P-Z)[R_j]<I[R_j]\). Concentrate on \(P[R_j]>Z[R_j]\) if using A as an explicitly labeled hypothesis. The proof should first seek the independent inequality. A product of a photon and a massive theory passes B with a strict sign eventually and no gap. Pure Maxwell fails by equality. A canonical massless scalar fails by a finite amount. A gap forces B as above. **The raw strict sign need not fail at fixed N.** The clover passes in the weak control and \(X_{\rm pl}-3\Delta_{\rm lat}X_{\rm pl}\) fails. Require a sign in the normalized ordered limit or a quantified debt covered by A. Do not count the \(r^{-10}\) lattice artifact as the gain.

**First calculation, hours 0–2.** Read §§4.1, 4.3, 4.4 and [2718 §§1,11](drafts/push/2718.md#L60). With (15) split the heat-weighted response at \(z=|\mathbf p|^2/E^2\) in three parts, below \(1/5\), between \(1/5\) and \(3/5\), and above \(3/5\). Use continuous approximations with the same multipliers on all components. Evaluate the signed comparison for a fixed finite translation filter as in §4.3. For the clover version apply (11) **to the original unfiltered angular pair** or rotate the filters with the rays and keep track of the time axis. A spatial velocity filter is not invariant under rotations mixing space and time. For the unfiltered test put
\[
              95P+432Z+625C_{34}
\]
on the same transfer using (18). In parallel on paper expand the two marked ends by (19), separating the staple-length difference and the spectator dot product. The proposed action estimate is that the sum of the favorable part and the signed middle covers the adverse part. Try to pay for the latter by the spectator term jointly with the length difference. A useful partial result is a strict improvement on the Maxwell cancellation (16) in a named velocity range with a proved bound on the remaining signed error.

**Decision, hours 2–6.** Keep a common denominator. Test any loss from absolute values against the exact zero (16) and the scalar counterexample. Stop if the comparison needs uniformity in arbitrary frozen staples, depends on dropping the magnetic factor, has errors larger than the proposed difference, or can see only a fixed lattice stencil at diverging beta. If B fails pointwise, try once to bound the negative contribution summed over doublings by less than a third of the earned I sum with bounded additional debt. In hours 6–8 pass a surviving bound to the ordered limits and specify whether it is independent or conditional on A. Stop if all that remains is the original signed comparison.

### Checks and release order

1. **Before using the reduction**, have another model derive (4), (7)–(9) and the telescope from the shell projectors rather than from the component Ward equations. Check time-index signs, the \(28L\) subtraction, the uniform PhaseBound step, the positivity bounds for W and the hypotheses of VT in the phases used. This is the highest-value check. [Angles.lean](work/Angles.lean) is unrun.
2. **Before any bare-lattice result is treated as physical**, independently check the lift of the actual November stress to \(X_{\rm pl}\), including normalization, separation, lattice orientations and order of limits. For the fixed-box correction check the curl calculation by direct lattice Green differences, and (18) by the original Haar path integral. Do not require a bare matching proof of a worker using only the actual tokens.
3. **At the first claimed Wilson gain**, before allocating a second round, use another model to try to break it on the scalar, massive-plus-photon and modified-stencil controls, then rederive the new signed inequality directly from the action. Check a promised error against the very same normalized margin. If either calculation has only a reformulation, close it. A final gap claim would additionally require the analytic reconstruction and sector-identification checks and kernel verification. No checking session has been launched by this job.


RESULT: PROVED on paper under the stated inputs the angular Ward identities, the common short-distance signal and the two-test implication, with a weak-box counterexample to trusting bare signs. FAILED to prove a mass gap. The first unproved step is persistence of \(I[R]\ge\delta V[R]\) for some \(\delta>0\) on late physical doublings. \(M[R]>0\) remains independently open. No Lean kernel check.
