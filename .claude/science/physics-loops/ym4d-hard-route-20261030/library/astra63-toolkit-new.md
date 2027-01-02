# The tools that came after the sweeps, tried on the field (row 2755, end)

*gpt-6.3-astra max, ended 29 December 2026, 19:19 UTC, at its limit of four sessions, with a next step named (section 40). Written by the author, NOT CHECKED by another model, Lean drafts not run. Summary, sections 20, 26, 29, 33 to 40, sources, and the table of trials. Whole file: library/astra63-toolkit-new-full.md.gz.*

## Current summary and checkpoint

**ARGUED.** Keep [Jaffe and Witten §4](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), including construction, local fields and short-distance identification as well as a positive finite mass. A useful question now is how much the far end of a physical column can add to a neutral prediction once the sides have been seen, and how much of a full wall can be omitted without losing the prediction. I chose SU(2) and the ordinary four-dimensional Wilson law. No purchase, account or owner action was needed. No historical priority claim.

**PROVED on paper under cited inputs, §§33 and 35.** Leave a solid or annular column free. Observe its lateral exterior, and at each of \(n\) pitches independently show a thin additional ring with probability \(0<p\le1/2\). Let \(S_J\) be these data, \(X_0\) the entire starting section, and \(G\) any square-integrable source at the other end or beyond, outside the local comparison cubes. Then
\[
 E_J\|E[G\mid S_J,X_0]-E[G\mid S_J]\|_2^2
 \le \exp[-(7/512)n\min\{p,1/T\}]\operatorname{Var}(G).             \tag{128}
\]
One step is twelve radii. At fixed physical radius and rim, \(T\) is fixed through refinement. The earlier stretched exponential and fourth moment restriction are both removed here. The step carries a conditional standard deviation multiplied by the square root of the conditional second moment of the source. The change in the posterior then pays for rare fields in the true norm. On two forecasting walls the depth for a prescribed set of \(N\) holes is now of order \(\log((2+N)/\delta)\) for error \(\delta\operatorname{Var}(G)\), with the stated sides, (133).

**PROVED under the same inputs, §§36–37.** A different experiment has **no error summed over holes**. Enlarge the two thin walls to slabs of fixed physical thickness. A local randomized decision removes a positive fraction in expectation of prescribed columns through the entire thickness. For any real remote measurement, the ordinary posterior on the remaining slab and the decision mask has at least the squared norm of the prediction on the complete thin walls, (140)–(141). The same comparison holds for every convex score. In the column version the length of sides read has a geometric tail, (134). The masks can have independent Bernoulli laws given the whole remote field. Their joint law with the displayed links is selected. The decision inspects private local links, including boundary links of the comparison cubes. Ignoring this distinction is unjustified, even with low information cost per hole. The finite channel in §38 defeats that inference from the given lists.

**PROVED, controls and scope.** The neutral square of a radial flux of light violates (128). In the annulus even one step of (136) fails for light with any fixed positive probability of stopping, even if the decision inspects the whole field (§36.4). Separately, on the Wilson marginal with entire intervening arms integrated out, a centre reversal of a whole middle window changes probabilities by at most \(C e^{-c n/T}\), (124). The joint calculation (144) suppresses arbitrary sums with many odd crossings in the true second norm. Measurements even at every window escape it.

**CITED, dependencies.** The physical uniformity uses [2615](record/ym4d-opus56-free/snapshots/unwind-20261224.md) §4.5 and Proposition F.2 with the calendar and release hypotheses in §26.1, not independently verified here. At a fixed lattice the local draw also follows directly from the bounded Wilson density at a cutoff-dependent price. The earlier unconditional calculations include the signed turns (66), the angular estimate (70) and the failure at the physical translation (75). §§24–32 develop the field comparisons used in this continuation.

**FAILED as a gap proof.** The prediction from the sides can carry the entire long-range signal. A separate critical field can pass the estimates. For independent holes at constant depth the smaller conditional sign mass on rejected fields in (137)–(138) is uncontrolled. §40 identifies a next calculation. No physical box threshold, continuum construction or gap is proved.

**Checkpoint.** Fourth session, incoming attack SHA-256 06bee507fbdcd74e941edf505f8942e4481e2ee2b47d53569e6952a25875c71b. The first session read the six lists in order. Its notes follow and [the saved sequence](work/continuation.log) locates all 2,311 rows. I continued from §32, without repeating that sweep. [Fourth input inventory](work/sources-4.sha256), [trials](TRIED.md), [exact diagnostic output](work/check_stop.log), [unrun finite algebra](work/Stop.lean). The push index changed during the session. No Lean run. All four Lean drafts are unverified. Sources and reading boundaries are at the end.

## 20. An upper bound on a part of the actual covariance, down to zero scalar frequency

**PROVED.** There is a way to avoid both the count of rare visits and the long-count exit for a more specific part of the response. Fix a direction \(j\) and transport every component, in its **tail frame**, from the translated tail \(x+\hat j\) back to \(x\) with the link \(U_{x,j}\), preserving its orientation label. Call this unitary \(\mathcal U_j\). It acts on coefficient fields by multiplication and permutation, without translating the argument of the field. The following also holds for \(\mathcal U\) of §19, where the shift follows each component's own direction. Use \(\mathcal V\) for either unitary. Write \(P\) for the period in the chosen direction, or the shortest period for the direct sum. Eigenphases are taken on the circle with angular distance in radians.

For a centered invariant scalar \(f\) put
\[
          h_f^t=d e^{-tL} L^{-1/2} f,\qquad t=(1+\beta)^{-1}.
\]
The scalar inverse is on the complement of constants. Thus \(h_f^t=e^{-tA}h_f\) and \(\|h_f^t\|\le\|f\|\); even a scalar frequency arbitrarily near zero is included with factor arbitrarily near one in the isometric coordinate \(h_f\). For two arbitrary such inputs,
\[
 \boxed{\displaystyle
 |\langle h_f^t,\mathcal V^r h_g^t\rangle|
       \le C e^{-c|r|/(1+\beta)}\|f\|\|g\|,
                   \qquad 0<|r|<P .}                                  \tag{67}
\]
For any circular arc \(I\) of length \(\sigma\), let \(P_I\) be the spectral projection of \(\mathcal V\) on that arc. Then
\[
 \|P_I h_f^t\|^2\le C(1+\beta)(\sigma+1/P)\|f\|^2.
\]
For sources on link-index sets at tail distance \(d\), this gives
\[
 \boxed{\displaystyle
 \big|\langle f,g\rangle-
      \langle (I_{\rm op}-P_I)h_f^t,(I_{\rm op}-P_I)h_g^t\rangle\big|
 \le C\left[e^{-cd}+(1+\beta)(\sigma+1/P)\right]\|f\|\|g\|.}             \tag{68}
\]
All constants are absolute. There is no requirement on \(\|df\|\), on the volume, on boundedness of the sources or on the mass of a polynomial scalar window. In particular any fixed range of **physical** longitudinal covariant momenta, \(\sigma=O(a)\), on tori of period at least \(c/a\), contributes at most \(O(a(1+\beta))\) in these units. The same holds for any centre of the arc. This is an upper bound on the neutral overlap in that portion of the field. The frequency is that of a covariant shift of the derivative index. It is not energy of physical time translation and it need not be small for a massless composite.

### 20.1. Two inputs allowed to track the same random transport

**Proof.** We give the estimate in the tail frame. In §2 the derivatives \(D\) used for (1) were opposite to the frame of the gradient. For the tail frame use instead right multiplications as differentiating fields at every link, including in the definition of \(D_A\) in that estimate. The commutator proof and constants are unchanged by interchange of the two invariant frames. Write \(B=1+\beta\).

First, conditional on the exterior of one link, let \(O\) be its adjoint transport or its inverse, possibly with fixed orthogonal changes of frame on either side. Multiplication by \(O\) is an isometry on vector fields over this one-link space. With \(L_e\) the conditional scalar generator, for each fixed \(0<\epsilon\le1\),
\[
 \left\|(1+\epsilon L_e/B)^{-1/2} O
                 (1+\epsilon L_e/B)^{-1/2}\right\|
                    \le 1-c_\epsilon/B .                              \tag{69}
\]
**Proof.** For arbitrary \(a,b\) in the one-link form domain, put \(w=a-Ob\), \(m_s=(D_s O)b\). By the adjoint Casimir, \(\sum_s\|m_s\|^2=8\|b\|^2\). The derivative of \(O\) is a bracket on one side in rotated frames. Its first two derivatives are uniformly bounded. Since \(m_s=D_s a-O D_s b-D_s w\), pairing with \(m_s\) and using the adjoint-square bound of §14.3 gives
\[
 8\|b\|^2\le C\|b\|(\|Da\|+\|Db\|)
       +C\|w\|(\sqrt B\|b\|+\|Db\|).
\]
Absorb by Young's inequality and use \(\|a\|\le\|w\|+\|b\|\). Thus
\(\|a\|^2+\|b\|^2\le C(B\|w\|^2+\|Da\|^2+\|Db\|^2)\).
Normalize each input to have unit squared norm plus \(\epsilon/B\) times its derivative square, meaning that the **sum** of those two terms is one for each input. Rotate one input by a constant phase if necessary. Twice the loss in their pairing through \(O\) is exactly \(\|w\|^2+(\epsilon/B)(\|Da\|^2+\|Db\|^2)\). This proves (69), also on complexification. It is uniform over all Wilson staples.

Consider now any fixed path with a set \(S\) of links each visited exactly once, no two sharing a plaquette. Condition on all other links. The selected links are independent in this conditional law, and the transport is an ordered product of one-link matrices and exterior orthogonal matrices. Write
\(\mathcal R_S=\prod_{e\in S}(1+\epsilon L_e/B)^{1/2}\)
in the conditional space, acting componentwise. The norm of
\(\mathcal R_S^{-1}O_{\rm path}\mathcal R_S^{-1}\)
is at most \((1-c_\epsilon/B)^{|S|}\). Indeed each scalar inverse half factor commutes through every *other* matrix and through the other scalar factors. Move each one to its own matrix on both sides, then apply (69) successively. No independence of the two endpoint coefficients from the path is assumed. In particular the endpoint coefficients can depend on every selected link and on each other.

On a straight segment shorter than its period, all \(|r|\) links qualify, because different parallel links in a face have equal longitudinal coordinate. The conditional norm of \(\mathcal R_S u_e\) squared is the sum over \(A\subset S\) of \((\epsilon/B)^{|A|}\) times the conditional square of \(D_A u_e\). This follows by expanding the product form, or by the joint spectral resolution of the separate conditional generators. Integrate and sum over the starting indices. At the other end reindex by the translation, which is a bijection. In either sum, even though each starting index specifies its own \(S\), every subset occurs at most once per component and can be included in \(\mathcal I_k\) of §2. For \(u=h_f^t\) the analytic form of (1) with \(D=B\) and initial norm \(\|f\|\) yields
\[
       \sum_e \mathbb E|\mathcal R_{S(e)}u_e|^2
          \le \sum_{k\ge0}\big[\epsilon(C_0+1)\big]^k\|f\|^2
          \le2\|f\|^2
\]
at \(\epsilon=1/[2(C_0+1)]\). This uses the elementary multiplier bound
\(\|d L^k e^{-tL}L^{-1/2} f\|\le B^k k!\|f\|\).
Cauchy–Schwarz now proves (67). The argument bounds even the sum of the absolute values of the conditionally integrated pairings, taken after integrating the selected links. It also applies directly to gradients in the scalar band \([0,B]\) with no smoothing, in units of the two gradient norms, by (1). It cannot be applied to a path chosen by an endpoint after reading its own selected links.

### 20.2. From a shift to part of a neutral covariance

For \(m\le P\) use the positive trigonometric polynomial
\[
            m^{-1}\left|\sum_{j=0}^{m-1} e^{ij\theta}\right|^2 .
\]
It is at least \(c m\) on \(|\theta|\le1/m\), by taking real parts termwise. Its Fourier coefficients have absolute value at most one. Integrate its translate to the arc centre against the spectral measure of \(h_f^t\). By (67) the result is at most \(C B\|f\|^2\). For \(\sigma\le1\) take \(m=\min(P,\lfloor1/\sigma\rfloor)\), using \(m=P\) at width zero. The larger arcs use the trivial norm bound. This proves the projection estimate. Cauchy–Schwarz and orthogonality therefore control the removed arc in (68).

For completeness the cost of smoothing is exponentially small **between separated sources**. For smooth inputs the omitted term equals
\[
        \int_0^{2/B}\langle df,e^{-s A}dg\rangle\,ds .
\]
Write \(A=D+V\) with \(D\) its diagonal in single link indices. This use of \(D\) is an operator. Then \(D\ge0,\ \|V\|\le C\beta\), with \(V\) of range at most two. The diagonal heat factors preserve link-index support. For \(0<s\le2/B\),
\[
    \|e^{-sD}df\|\le C s^{-1/2}\|f\|.
\]
Indeed test against a unit vector, use \(|\langle df,y\rangle|\le\|f\|\sqrt{A[y]}\), and \(A\le D+C\beta\). In the iterated heat integral with \(k\ge1\) insertions of \(V\), bound the first and last heat intervals \(a,b\) by these two estimates and all interior ones by contraction. The integral over interval lengths with total at most \(2/B\) of \(a^{-1/2}b^{-1/2}\) equals \(\pi(2/B)^k/k!\), by integrating at fixed \(a+b\) first. Terms with \(2k<d\) vanish. The diagonal term vanishes for \(d>0\). The bounded-perturbation expansion follows by iteration of the heat equation with remainder bounded at fixed \(s\) by the exponential series on smooth data. The integrated estimate is thus \(C\sum_{k\ge d/2}(2C)^k/k!\le C' e^{-c d}\) in units of the two norms, by multiplying terms by \(e^k\). For \(d=0\) use contraction. Finally approximate on the given link sets as in (21). This proves (68).

**PROVED, control.** For the transverse Maxwell slice wave of §11.1, use the shift in direction 1, in which the coefficients of the wave are constant. Adjoint transport is identity in the abelian theory. The gradient of either centered slice square has only that polarization and is fixed by this shift. Scalar smoothing and the isometric gradient coordinate preserve it: in the Gaussian law the linear span of the temporal translates of the wave is invariant under the precision, and the generator preserves quadratic polynomials in these coordinates. Thus even the arc consisting just of angle zero removes the entire overlap. For \(P=D,\ \beta=\log D\), (68) would incorrectly force the strictly positive limiting correlation to vanish. The same failure with identity transport occurs for the common mode of (59), by taking that slice wave in the free marginal. No charged source has been inserted into either observable.

### 20.3. No smoothing at all on the walls

**PROVED.** The original wall question permits a stronger result. Use \(\mathcal V=\mathcal U_{\rm time}\), moving **every** coefficient index in the time direction. Suppose the support of the scalar \(f\) uses links with tails on a union of at most \(q\) time slices, with no spacing or separation requirement. Then for the **unaltered** isometric response \(h_f=dL^{-1/2}f=A^{-1/2}df\),
\[
 \boxed{\displaystyle
          \|P_I h_f\|^2\le C(B+q)(\sigma+1/P)\,\|f\|^2 .}               \tag{70}
\]
In particular \(q=2\) works for the receding forecasts, irrespective of the initial insertion, and one can use any coordinate in place of time. This bounds both inputs of the exact covariance with no \(e^{-cd}\) remainder even when the two walls coincide. For a nested forecast \(g\) on further walls of the same type it gives, for example,
\[
 \big|\|g\|^2-\langle (I_{\rm op}-P_I)h_f,(I_{\rm op}-P_I)h_g\rangle\big|
       \le C(B+2)(\sigma+1/P)\|f\|\|g\|.
\]
The inequality is simultaneous over arc centres. The covariant momentum is a fixed operator, not selected by the measured field. This statement costs a number of slices, independent of the number of links on any of them.

**Proof.** The part \(h_f^t\) was estimated in §20.2. We first show that the remainder \(v=(1-e^{-tA})h_f\) has norm at most \(C\|f\|/R_0\) on indices at time distance at least \(R_0\ge1\) from the support slices. Use smooth \(f\) first. By the integral of the scalar exponential,
\[
 v=\pi^{-1/2}\int_0^\infty
   [s^{-1/2}-{\bf1}_{s>t}(s-t)^{-1/2}]e^{-sA}df\,ds
\]
with the second term interpreted as zero before \(t\). We have \(\|e^{-sA}df\|\le C s^{-1/2}\|f\|\) from \(df=A^{1/2}h_f\). Above \(s_0=cR_0/B\), for \(R_0\ge 2/c\), the integral thus costs \(C t/s_0\) by the mean-value theorem. For smaller \(R_0\) use \(\|v\|\le\|f\|\).

Up to \(s_0\) use the same diagonal expansion as §20.2, now with just one source. For \(k\ge1\) the integral over ordered insertion times for the heat kernel, with the source heat interval \(b\) first, costs at most
\[
   (C\beta)^k C\|f\|
   \int_0^s b^{-1/2}(1+\sqrt{B b})\frac{(s-b)^{k-1}}{(k-1)!}\,db
   \le C\|f\|\,s^{-1/2}(1+\sqrt{Bs})\frac{(CBs)^k}{(k-1)!}.
\]
Here the longer-interval diagonal estimate uses \(A\le D+C\beta\). Necessarily \(k\ge R_0/2\). After multiplication by either absolute weight in the integral for \(v\), integration up to \(s_0\) costs at most \(C(1+\sqrt{B s_0})(CBs_0)^k/(k-1)!\) in units of \(\|f\|\), by integrating \(s^{k-1}\) or bounding \(s^{k-1/2}\) by its maximum and integrating \((s-t)^{-1/2}\). With \(c\) small this tail is \(O(e^{-c'R_0})\); insert \(e^k e^{-R_0/2}\) and sum. This proves the asserted localization.

For an arbitrary coefficient vector \(u\) supported on \(p\) time slices,
\(\|P_I u\|^2\le C p(\sigma+1/P)\|u\|^2\).
Indeed from a single slice the translated vectors are mutually orthogonal through shifts \(0,\ldots,P-1\) by disjoint index supports. The trigonometric polynomial proof of §20.2 then costs just the zeroth coefficient. Sum over the \(p\) slices by Cauchy–Schwarz. Decompose \(v\) into the source slices and dyadic annuli of time distances \([2^k,2^{k+1})\). The annulus uses at most \(C q 2^k\) slices and has norm at most \(C2^{-k}\|f\|\). Summing projected norms costs \(C\sqrt{q(\sigma+1/P)}\|f\|\) since \(\sum 2^{-k/2}<\infty\). Add the smoothed part and approximate \(f\) on its own support. This proves (70).

**PROVED, photon comparison in the time direction.** Use the normalized centered square on one slice of §11.1 and the temporal zero Fourier coefficient \(Z\) of that same nonzero spatial polarization, standardized to variance one. The squared correlation of the linear slice variable with \(Z\) is
\[
 \frac{1/\lambda}{\sum_{j=0}^{D-1}1/(\lambda+4\sin^2(\pi j/D))}.
\]
It is bounded below independently of \(D\), since \(\lambda\asymp D^{-2}\) and the sine chord bound makes the denominator at most \(C D^2\sum_{j\ge0}(1+j^2)^{-1}\). The centered normalized squares have correlation equal to this fraction. The response of \((Z^2-1)/\sqrt2\) lies entirely at temporal shift angle zero: it is an eigenfunction of \(L\) and its gradient has constant temporal polarization. By isometry and Cauchy–Schwarz, the projection of the original response onto that angle therefore has norm bounded below. The right side of (70) tends to zero for \(\sigma=0,\ P=D,\ \beta=\log D\). This test also works for (59) with the identity shift in its common light coordinate. The conclusion concerns the exact zero-angle projection as well as arcs containing it.

## 26. Starting with **complete** walls. Many holes with a thin rim

Here is a way to avoid assuming that the sparse observations captured anything to start with. It uses more about the Wilson field than (76). We pay for observations off the wall only in thin rings. The number of holes grows faster than any fixed power of the logarithm of the wall area. This number is smaller than the square root of the number of possible locations for large walls. Unlike §37 of 2752 the input can use **every link on both walls**, including all links touching a deleted patch. The output below is an approximation of a joint law and works also for rapidly varying signals.

### 26.1. Precise input and geometry

**CITED, hypotheses for this section.** In addition to the physical shell hypothesis of §24.1, I use the comparison in [2615](record/ym4d-opus56-free/snapshots/unwind-20261224.md) Appendix F.2, Proposition F.2, including the tower locality in its setup, the size bounds of §4.4 Step 2 (ii)–(v), (24), and the availability of that comparison at the same coupling on one **fixed physical reference torus**. This last condition is via (I7), with (I8) when varying the calendar. All the physical claims below are conditional on these inputs. I need neither a uniform cross ratio in the presence of common pins nor a bound on a slab that touches those pins. It matters that F.2 compares expectations for tests of the original common list, not arbitrary tests of the entire enlarged tower.

**PROVED from those inputs.** Take \(N_0\) candidate positions in total on the two new walls of §24.1, with a fixed physical separation. At each position choose three concentric four-cubes inside the outer arm of respective radii \(r,3r,4r\), rounded with slack. The closed largest cubes are pairwise disjoint, strictly inside that arm, with no other wall through any of them. Here \(r>0\) is fixed. Write \(X_i\) for the spatial wall links based in radius \(r\). Choose a fixed positive physical number \(\zeta<r/20\), sufficiently small for the comparison, and \(h_0=\lfloor\zeta a_0\rfloor\) in lattice units. At erased position \(i\) we allow the following data:

* the original wall outside \(X_i\), subject also to the other erasures;
* the field within distance \(h_0/5\) of the list \(Z_i\) of the remaining wall locations at distance at most \(2h_0\) from \(X_i\).

Here distances between lists use their base sites in the maximum norm. We can round the enlargement out by two links. It leaves the concentric wall cube of radius \(r/2\) completely unobserved for sufficiently fine lattice. Thus this is a hole of **fixed physical radius**. Its rim extends into both time directions. In particular this is not a theorem for a punctured plane alone.

Denote the complete pair of new walls by \(A\), the field on and outside the boundaries of all the largest cubes by \(W_*\), and the observations just specified for a mask \(D\) of holes by \(O_D\). A mask is independent of the field. Use \(P\) for the actual Wilson law. For any fixed \(0<\alpha<1\), there is a constant \(c>0\) and a family of local probability kernels, using only \(D,O_D\), with the following property. Make holes independently with probability \(\pi=m/N_0\), and reconstruct \(A'\) by the kernels, leaving the other wall links unchanged. For all sufficiently large \(N_0\) one can use
\[
   1\le m\le\exp[c(\log N_0)^{1-\alpha}],\qquad
 \boxed{\quad
   \sup_{w_*}\|\mathcal L(A'\mid W_*=w_*)-
                 \mathcal L(A\mid W_*=w_*)\|_{\rm TV}
       \le C\exp[-c(\log N_0)^{1-\alpha}]=:\Delta_{N_0}.
       \quad}                                                       \tag{86}
\]
The supremum uses the Gibbs conditional distributions. The mask is **averaged out** on the left. The estimate does not give the full joint law of the missing links with their locations marked. In contrast, the predictor in (90) below knows which sites were deleted. All constants are independent of the cutoff after the geometric and reference hypotheses hold, with \(\alpha,r,\zeta\) fixed. One can choose \(\zeta\) small for the given \(\alpha\). No change in coupling on a particular plaquette is made.

### 26.2. A local replacement estimate

**Proof.** Work at one site, suppress its index, and first work on the reference torus with law \(P_0\), large enough for these cubes. In the cube of radius \(3r\) retain the tangential boundary \(B\) and the patch of wall inside, including all spatial links in the cube, denoted together by \(H_0\). Any wall links crossing the boundary of the cube are counted outside it. Use \(X,Z\) as above and let \(Y\) contain the boundary \(B\) and the rest of this wall list apart from \(X,Z\). The lists of base points of \(X,Y\) have distance at least \(h_0\). One can include all directions at these base points in applying F.2, testing only the specified links, and using the enlarged read set for \(Z\). At the wall use tangential links in the test. There is no observation of \(Y\) required by the replacement kernel.

For each parameter \(\Lambda\ge1\), draw the tower of F.2 for \(Z\) by its local kernel and draw a new \(X\) from the reference conditional distribution given that tower. Only \(Z^{+h_0/5}\) is read. The tower includes the original common list, so, jointly with the unchanged \(Y,Z\), the output has exactly the projection of the comparison law \(q_N\) of F.2. This is the same use of the kernel as in F.3, Lemma F.4. In particular it is **not** an assertion about the joint law with all the links read to make the tower. If \(Q_0\) denotes its law on \(H_0\) after replacement, we have, for any event \(E\) on this list,
\[
 Q_0(E)\le C\left(P_0(E)+e^{-4\Lambda}\right)^\theta,\qquad
                        \theta\ge c_\alpha(1+\Lambda)^{-\alpha}.    \tag{87}
\]
Here and below the kernel may depend on \(\Lambda\).

For the parameter check use \(h=h_0\) in the cited step. Then \(b(h)\) is large but bounded in terms of \(\zeta\). The index \(m\) of that step (unrelated to the number of holes) has \(b(h)\le b_m\le b(h)+C\log b_m\), hence bounded \(b_m\). Its lattice spacing \(a_m\ge h/(C b_m^{2001})\) bounds the number of coarse links in the whole fixed reference torus, hence also \(C_0\) of F.2. We choose \(b(h)\) large enough that the levels used are available, \(\log\mathcal P\le b_m^2\), and \(\log(1000)/\log l_m<\alpha/2\), using the uniform growth of the block sizes. Since \(b_{m'}\le 2b(h)+C+2g\log\Lambda\) and \(n\le\log(C b_{m'}^{93}\Lambda)/\log l_m\), the reciprocal bound \(C(n+1)1000^n b_{m'}^2\) of F.2 is at most \(C_\alpha(1+\Lambda)^\alpha\), absorbing powers of the logarithm. These estimates also cover a final level with no fine steps. No power of the circumference of the **actual** torus appears.

Pass to the true law in the large cube given any \(w_*\). On the \(3r\) cube, before dropping any links, this law and \(P_0\) have bounded density ratios in both directions by §24.1, since the extra \(r\) of padding is unobserved. Indeed both are mixtures or instances of the same conditional law with pins at \(4r\). This comparison passes through the same local randomization, which reads only inside \(3r\). With \(P_*,Q_*\) the two laws on \(H_0\) before and after substitution, (87) thus holds with \(P_*,Q_*\) and a changed constant uniformly in \(w_*\). Conditioning instead on **the very boundary \(B\)** at this step would not be justified.

Set \(T=e^\Lambda\). Split \(Q_*\) into a submeasure \(R_*P_*\) and a positive remainder, with \(0\le R_*\le T\), by keeping the part of the absolutely continuous density at most \(T\) and discarding the rest and any singular part. The discarded set has \(P_*\)-measure at most \(1/T\). Thus
\[
                1-E_{P_*}R_*\le C e^{-c\Lambda^{1-\alpha}}=:\eta_T,
                  \qquad E_{P_*}R_*^2\le T.                          \tag{88}
\]
The split is only in the proof. No simulator needs the pin \(w_*\), a likelihood ratio or an accept/reject decision.

### 26.3. Summing over the actual deleted locations

Condition on \(W_*\). The largest cubes are independent, including their independent local randomizations. The pre- and post-substitution distributions on the retained lists \(H_{0,i}\) are therefore products, the latter with individual laws \((1-\pi)P_{*,i}+\pi Q_{*,i}\). On the original product retain just the subdensity
\[
       D_*=\prod_i[1-\pi+\pi R_{*,i}].
\]
It has missing mass at most \(m\eta_T\), and \(E D_*^2\le(1+\pi^2 T)^{N_0}\le\exp(m^2 T/N_0)\), using \(E R_{*,i}\le1\) in the first order term. Cauchy–Schwarz bounds total variation by
\[
         m\eta_T+\sqrt{\exp(m^2T/N_0)-1+2m\eta_T}.                   \tag{89}
\]
All the original wall links outside the \(3r\) cubes can be put back at this point, with the same kernel under the two laws. In fact, in each largest cube given \(B_i\), these exterior links are independent of the whole open \(3r\) cube by the plaquette factorization, also with \(W_*\) fixed. \(B_i\) was kept and is unchanged. This explains the extra middle boundary in \(H_{0,i}\). We may then forget these boundaries. With \(\Lambda=(\log N_0)/2\), \(T=\sqrt{N_0}\), the right side of (89) has the form (86) by choosing \(c\) small enough. In particular one must truncate the **local** laws before multiplying. Applying (87) successively to a rare global event would raise its probability to a power approaching zero exponentially in the number of holes.

### 26.4. A direct bound on the neutral prediction

**PROVED, same hypotheses.** Let \(G\) be any square-integrable function of \(W_*\). For \(A\) the full walls put \(Y=E[G\mid A]\) and \(v=E Y^2\). For \(M>0\), write \(Y_M\) for \(Y\) clipped to \([-M,M]\). Then
\[
 \boxed{\quad
 E_D E|E[G\mid O_D]|^2
   \ \ge\ v-\|Y-Y_M\|_2^2-(4M E|G|+2M^2)\Delta_{N_0}.
       \quad}                                                       \tag{90}
\]
Indeed test the conditional mean by the randomized estimator \(Y_M(A')\) in \(2E[G Y_M(A')]-E[Y_M(A')^2]\). Given \(D,O_D\) its private randomness is independent of \(G\). Replacing \(A'\) by \(A\) costs at most the displayed error by (86) for each \(W_*\), since \(\|\cdot\|_{\rm TV}\) denotes the supremum over events. The expression with \(A\) equals \(v-\|Y-Y_M\|_2^2\). This argument compares a signed prediction and recomputes the posterior. A squared error on a simulated sample has not been identified with the conditional variance on the observed links.

For example, normalize \(v=1\) and suppose \(E G^2\le K_0,\ E Y^4\le K_0\) for a fixed \(K_0\). Taking \(M=\Delta_{N_0}^{-1/4}\) bounds the deficit in (90) by \(C(K_0)\sqrt{\Delta_{N_0}}\). This applies to slow signals with that moment control. Alternatively any bounded \(G\) uses \(M=\|G\|_\infty\), without a fourth-moment premise. In the nested setting \(G=f_s,\ Y=f_{s+d}\), **any** observed predictor on the left has squared norm at most \(v_s\). The mean squared error for reproducing \(G\) from it is bounded above by \(v_s-v_{s+d}\) plus the two explicit errors of (90). Thus even when there is essentially no loss between the two walls, a signal needing all the original sites separately cannot be responsible under these hypotheses.

For a fixed count rather than a Bernoulli number, let \(m\to\infty\) in (86). The number lies between \(m/2\) and \(2m\) with probability at least \(1-4/m\). By exchangeability and nonnegativity of the prediction error for \(G\), at **some** count in this interval the same bound on the error for \(G\) holds divided by \(1-4/m\) for uniform holes of this count. No monotonicity in the mask is needed. Adding an erased site also adds a rim, so plain monotonicity would be a mistake here.

**FAILED, scope.** The argument does not show that the extra rim can be replaced by its intersection with the wall. Nor does it allow \(m\) proportional to \(N_0\). Even with an absolute density cap of two the second moment in (89) need not stay bounded at that rate. For instance a product of independent unbiased signs, each tilted to be positive with probability one on replacement, has exactly \((1+\pi^2)^{N_0}\) for that moment. This is a failure of this method of comparing laws, not of optimal prediction for a particular Wilson signal.

## 29. A tube in which light fails (100)

**PROVED under §26.1 for SU(2), unconditional calculation for the comparison field.** It matters which spatial region is left free. Insert a fixed inner conductor in the geometry of §27, in the following precise sense. Work at outer spatial maximum radius \(R\) lattice units with \(R/a_0\) at a fixed positive physical size, taking \(R\) a large multiple of 12. Use as spatial region
\[
             R/3\le |x|_\infty\le R .
\]
Put the spatial links in the inner cube, the exterior links and the tangential links at **both** boundaries in \(S\). Put there also the temporal links based on or beyond these two boundaries. The remaining spatial links in the annulus, including the links joining either boundary to its interior, form the free section. Leave free the temporal links at strictly interior spatial sites. Use this rule through a time interval, fixing everything else as in §27. It is permissible for the first and last measured sections to lie well inside this interval. With given \(S\) the factors beyond these sections just provide terminal weights after integration. At each middle time use the same narrow extra rings as before, now near **both** spatial boundaries. Take \(h_0\) small enough that all additional links avoid the middle third of the annular thickness with two steps to spare.

For this geometry (91) and (100) hold unchanged with new constants. Indeed:

* The two fixed components still leave every time section separating. This follows face by face and does not require connectedness of the fixed spatial region.
* In §27.2 take \(X\) to be the sites carrying free section links, \(Z\) the sites carrying fixed data within \(2h_0\) of them. At sites of overlap keep the fixed links, drawing the remaining ones by the conditional kernel. Put the remaining fixed data in the \(3r\) cube and its boundary in the distant list. The \(Z\)-enlargement is now thin around both sides. The number of coarse links in the whole reference torus still bounds \(C_0/b_m\) up to the same comparison constant. Thus the identical accepted-draw bound holds. In particular the exceptional event is tested **before** conditioning on the values inside the conductor.
* The disjoint \(4r\) cubes still have the ordinary unpinned specifications when we estimate (93). The subsequent proof up to (106) uses only these facts. No extra boundary comparison with touching pins has entered.

This includes arbitrary gauge-invariant functions formed by closing paths through \(S\). The application is not a claim about a charged propagator.

### 29.1. Free Maxwell field, with the same observations

Take real oriented link potentials with density proportional to
\(\exp(-\beta\|dA\|^2/2)\), where \(dA\) is the oriented sum around each plaquette. Use the gauge quotient. For precision on a finite torus, fix a spanning tree, first spanning the connected fixed graph in \(S\), and fix the four fundamental periods on exterior loops in \(S\). These loops can be chosen when the tube is strictly inside a larger torus with space and time left outside. This is the free Gaussian with its flat modes removed using exterior representatives. A curl-free difference with zero periods is a gradient: integrate along paths, commuting adjacent coordinate steps by the zero plaquette sums and removing winding by the periods. Fixing the tree makes the gradient zero. Thus the quadratic form on the chosen linear space is positive definite. Equivalently one can use a contractible box with free boundary far outside this experiment and no periods. The fixed graph here includes both ends **joined through the portions outside the free time interval**. Initial and terminal time links leading to the fixed part can be included in \(S\); include the resulting attached vertices when spanning it.

The raw side reports in a gauge experiment should not acquire information from a gauge choice elsewhere. The following argument works even with the extra ring links read in one fixed tree gauge. Choose the tree after spanning \(S\) by attaching the remaining vertices in the free time interval with **temporal** edges only, down each interior column from its first attached vertex. If both ends of the column are attached, omit an edge to avoid a cycle (one can attach all the strictly intermediate vertices from below). The tree then contains no free radial spatial edges. In particular the test direction used below is exactly zero on the tree. The terminal observable will itself be gauge invariant. Revealing only invariant data on the rings would also preserve the linear direction used in the lower bound.

Choose times \(s,t\) with \(D=t-s=12Rn\). Allow the field to be free also on each side for a further \(L=MD\) steps, with \(M\) a large fixed integer. Keep one step of slack beyond those distances. Denote the observed data by \(S_J\) exactly as above. For each of the \((2R/3+1)^2=N_R\) transverse sites in the face \(x_1=R/3,\ |x_2|,|x_3|\le R/3\), take the straight path in direction 1 to \(x_1=R\). Close it by an arbitrary fixed path in the connected observed graph \(S\). Write \(A_u^\circ\) for the average of these closed line integrals at time \(u\). It is known from \(S,X_u\). The closures need not be short or equal at different times.

Here are two elementary conditional variance bounds, uniform in every mask. For a Gaussian with positive quadratic precision, conditioning on linear reports leaves a translated Gaussian on the kernel of the reports with the restricted quadratic precision. This follows by completing the square there. Thus the conditional variance of a linear reading \(a\) is the supremum of \(a(B)^2/(\beta\|dB\|^2)\) over nonzero admissible differences \(B\) in that kernel, by Cauchy–Schwarz with equality along the inverse precision applied to the functional. In particular it does not depend on the reported values.

1. For either conditioning on \(S\) or on \(S_J\), and \(u,v\) in the interval,
\[
      \operatorname{Var}(A_u^\circ-A_v^\circ\mid\text{reports})
                \le \frac{|u-v|(2R/3)}{\beta N_R}
                \le \frac{2|u-v|}{\beta R}.                          \tag{107}
\]
   Telescope the line differences by the temporal plaquettes. Boundary temporal terms and all the closures vanish on the allowed differences. There are \(|u-v|(2R/3)N_R\) distinct plaquettes with coefficient of modulus \(1/N_R\). Cauchy–Schwarz proves this bound on the quadratic quotient. Taking \(v\) on the first completely fixed slice also gives
\(\sigma^2=\operatorname{Var}(A_t^\circ\mid S)\le 2(L+D+3)/(\beta R)\).

2. Put \(\psi(x)=0\) for \(|x|_\infty\le R/2\), \(\psi(x)=1\) for \(|x|_\infty\ge 3R/4\), and interpolate linearly in the radius in between. As a trial difference use
\[
       B_{x,i}(u)=a_u[\psi(x+\hat i)-\psi(x)]\quad(i\text{ spatial}),
       \qquad B_{x,0}(u)=0 ,
\]
   where \(a_u=1\) on \([s,t]\) and falls linearly to zero over the \(L\) steps on either side, zero elsewhere. This vanishes on **all** the possible rings, the tree and \(S\), and has zero exterior periods. Its spatial curls are zero, and its temporal curls square to a total at most \(2 C_1 R/L\): indeed \(\sum_{x,i}|\nabla_i\psi|^2\le C_1 R\) since at most \(3(2R+1)^3\) differences are nonzero, each at most \(4/R\). One may take \(C_1=1296\). Each averaged line at \(s,t\) reads one by telescoping. Hence
\[
         \operatorname{Var}(A_u^\circ\mid S_J)\ge L/(2 C_1\beta R),
                             \quad u=s,t .                            \tag{108}
\]
   This direction is spatially a gradient, but as a space-time potential it has nonzero electric energy. It cannot be removed by a gauge change that also keeps its temporal links zero.

By (107) and (108) the conditional covariance between the two lines is at least
\(L/(2C_1\beta R)-D/(\beta R)\ge L/(4C_1\beta R)\) if \(M\ge4C_1\). Fix such an \(M\). In particular the correlation survives in units of \(\sigma^2\), uniformly in the cutoff and the distance in physical units.

### 29.2. The neutral square and the original posterior

Use the terminal function
\[
            G=\frac{(A_t^\circ-E[A_t^\circ\mid S])^2}{\sigma^2}-1 .
\]
This is a square of a centered flux reading. It is gauge invariant and even under \(A\mapsto-A\). The subtraction uses only the always observed \(S\), never the random mask. Its fourth moment is \(60\), by the Gaussian even moment recursion \(E Z^{2k}=(2k-1)E Z^{2k-2}\) for a standard normal \(Z\). For the conditional law given \(S_J\) write \(c_J=\operatorname{Cov}(A_s^\circ,A_t^\circ\mid S_J)\) and \(v_J=\operatorname{Var}(A_s^\circ\mid S_J)\). Predicting even from \(S_J,A_s^\circ\) alone gives
\[
       \|E[G\mid S_J,X_0]-E[G\mid S_J]\|_2^2
                          \ \ge\ \frac{2c_J^4}{\sigma^4 v_J^2}
                          \ \ge\ c_*>0 .                              \tag{109}
\]
Indeed use the centered conditional square of \(A_s^\circ\) as a test. Its conditional variance is \(2v_J^2\) and its conditional covariance with \(G\) is \(2c_J^2/\sigma^2\) by writing the second centered normal as a linear multiple of the first plus independent noise. The possible shift of its mean after observing the rings contributes only a linear term, orthogonal to the test. Apply (107) to bound \(v_J\) from above as for \(\sigma^2\). This proves (109) for every mask. Clipping \(G\) at a sufficiently large **fixed** level leaves a positive lower bound by its uniform fourth moment and contraction of the difference of nested projections. Thus even the bounded version of (100) fails.

**ARGUED, distinction.** In a simply connected straight tube the sides alone can suppress free light. In the annular experiment the two boundary components can have different constant electric potentials. A change between them costs only a slowly varying time envelope in (108). A neutral function of the resulting flux continues to be predictable. The Wilson estimate excludes this transmission with random side observations at fixed physical width and arbitrarily great length. The inputs about the Wilson field are the actual three-list and shell comparisons, not an assumption that a photon is absent. This is a more specific statement than a gap. It makes no claim about what happens if the width increases with the length.

## 33. An exponential rate through the cylinder

**PROVED on paper, conditional on the local inputs of §26.1.** The floor in (105) can be removed. For the same terminal functions, cylinders and sides as (100), at each step let the probability of showing the additional ring be \(0<p\le1/2\), independently. Take \(T\ge1\) from §27.2 for rejection mean \(\eta\le1/256\). Uniformly even when the geometry varies within those hypotheses, put
\[
               k=\tfrac1{64}\min\{p,1/T\}.
\]
Then
\[
 \boxed{\quad E_J\|E[G\mid S_J,X_0]-E[G\mid S_J]\|_2^2
                \le 2^{4/3}\exp(-kn/2)\|G\|_4^2 .\quad}             \tag{116}
\]
In particular the rate in the number of physical steps is **exponential** at fixed width, rim and positive observation probability. The result applies also to the annulus, so (109) contradicts it for light. For a bounded reading of absolute value at most one the right side can be replaced by \((1-k)^n\). The rate is proportional to the lesser of the reveal frequency and the inverse local comparison cost. There is no restriction \(T\le n^{1/4}\).

**ARGUED, what changes.** The variable to propagate is a conditional standard deviation, averaged *after* taking the square root and with the conditional mass restored. The price of concentrating the remaining variance on a small part of the observed data is then visible. This is useful precisely where the exceptional probability in a second sample could be large. It allows a product of local weights for the *original* field. There is no mask-dependent weight to exchange at a later step. Compare [conditional-overlap](_math-tools/tools/conditional-overlap.md) and Xu, Lemma 6.1, at the conditional probability of the bad readings. Here that conditional probability need not be small.

### 33.1. A one-step inequality with two different announcements

Use the notation of §28.1, but fix only the future mask \(K\subset\{j+1,\ldots,n-1\}\). Put \(A=S_K,\ V=V_j,\ M=M_j,\ b=b_j\) and \(F=F_{j+1}(K)\). For a positive bounded weight \(w\), bounded away from zero, put
\[
 {\cal D}_w(F;A)= E\big[E[w\mid A]\ {\rm sd}_w(F\mid A)\big],\qquad
 h(b)=1-k+32kb .                                                    \tag{117}
\]
The subscript uses the normalized weighted conditional law. For the step take \(w\) to be a function of the field up to \(X_j\) and \(S\), using inside the current comparison cube only \(S\). The empty product and the product of the earlier \(h(b_i)\)'s qualify. The claim is
\[
 \begin{split}
 &(1-p){\cal D}_w(F_j(K);A)
     +p{\cal D}_w(F_j(K+j);A,V)\\
 &\hspace{38mm}\le {\cal D}_{w h(b)}(F;A) .                          \tag{118}
 \end{split}
\]
The two functions on the left are the ordinary predictions. The weight only changes how their fluctuations are measured.

**Proof.** Condition on \(A\) and use the probability \(\mu\) proportional to \(w\) there. Denote its expectation by \(\mu\) as well. The ordinary forecasts on the left are the \(\mu\)-conditional means of \(F\) on \(X_j\) and on \((X_j,V)\), respectively. At \(X_j\) the weight uses the past only, and \(V\) uses the future only. Separation at \(X_{j+1}\) first removes the rest of the future. Likewise \(M\) separates \(F\) from \(X_j\) under \(\mu\), without \(V\) given. Subtract \(\mu F\) and divide by its standard deviation to obtain \(f\) of mean zero and second moment one. In the zero-deviation case both left deviations are zero. Put
\[
 u=\mu(f-\mu[f\mid M])^2,\qquad d=\mu\,{\rm sd}_\mu(f\mid V),
 \qquad e=\mu b,\qquad r_*=\mu(b f^2).
\]
After removing the common mass and the original standard deviation, the left of (118) is at most
\[
                   (1-p)\sqrt{1-u}+p d .                            \tag{119}
\]
This follows by conditional Jensen first through \(M\) in the missing branch and then, at each \(V\), on revealing \(X_j\) in the other branch.

For this *same* conditional law we have
\[
 1\le 2T u+\mu(\mu[f\mid V]^2)+2\mu[(b+\mu[b\mid V])f^2].            \tag{120}
\]
Here are details on the use of the field comparison. Write \(a(M)=\mu[f\mid M]\). The accepted integral of \((f-a(M'))^2\) under substitution for \(M\) is at most \(T u\). Indeed the test can be multiplied by \(w\) and any nonnegative function of \(A\) in property 1 of §27.2, since \(K\) uses cubes exterior to this one, \(F\) uses only \(A,X_{j+1}\), and \(A\) includes only the original fixed list in the middle cube. Divide by the conditional weighted mass. This does **not** condition the comparison on \(V\). Now take two independent originals given \(V\) under \(\mu\), using one proposed draw \(M'\) for both, possible because its kernel depends only on \(S,V\). On joint acceptance, integrate the bound of the squared difference by twice the two squared discrepancies from \(a(M')\), costing \(4Tu\). Joint rejection or rejection by either sample costs at most \(4\mu[(b+\mu[b\mid V])f^2]\) by bounding the pair square by twice the sum of squares. The total pair square is \(2(1-\mu(\mu[f\mid V]^2))\). This proves (120).

Write \(q=\mu[f^2\mid V]\). By Jensen and the conditional variance identity
\[
  \mu(\mu[f\mid V]^2)\le 1-d^2,\qquad
  \mu(\sqrt q-1)^2=2(1-\mu\sqrt q)\le 2(1-d).
\]
Consequently \(\mu(\mu[b\mid V]q)\le 2e+4(1-d)\), by \(q\le2+2(\sqrt q-1)^2\). In particular (120) implies
\[
                 1\le 2T u+10(1-d)+4(e+r_*).                        \tag{121}
\]
This step keeps the effect of changing the posterior even if its mean barely moves.

The square of the normalized right side of (118) at this value of \(A\) is
\[
 \begin{split}
    \mu(h)\mu(h f^2)-\mu(h f)^2
      &=(1-k)^2+32k(1-k)(e+r_*)\\
      &\quad +(32k)^2(e r_*-\mu(b f)^2).
 \end{split}                                                        \tag{122}
\]
The last parenthesis is nonnegative by Cauchy–Schwarz. For \(e+r_*\ge1/8\) the first line is at least one, paying even for (119) equal to one. Otherwise (121) gives \(2Tu+10(1-d)\ge1/2\). The deficit of (119) from one is at least
\[
       (1-p)u/2+p(1-d)\ge \tfrac12\min\{(1-p)/(4T),p/10\}\ge k .
\]
Now (122) is at least \((1-k)^2\). Restore the mass and the standard deviation and integrate over \(A\). This proves (118).

### 33.2. Actual field weights

Put \(w_0=1,\ w_{j+1}=w_j h(b_j)\). Average (118) over the future masks and proceed from left to right. On the right the current mask has disappeared, so the next step uses exactly the same function on its two branches as required by (118). This gives
\[
 E_J{\cal D}_1(F_0(J);S_J)\le {\cal D}_{w_n}(G;S)
     \le (E w_n)^{1/2}(E w_n^2)^{1/4}\|G\|_4 .                       \tag{123}
\]
For the last inequality discard the centering, use Cauchy–Schwarz in \(S\), then in the field. For \(|G|\le1\) the bound \(E w_n\) suffices. Given the exterior of all comparison cubes the factors are independent. Their first moments are at most \(1-7k/8\), and their second moments are at most
\((1-k)^2+(64k+1024k^2)/256\le1-k\) since \(k\le 1/64\) and \(b^2\le b\). Thus (123) costs at most \(e^{-11kn/16}\|G\|_4\) using these two estimates alone. In fact the second moment is at most \(1-3k/2\) by the same inequality. This gives \(e^{-13kn/16}\|G\|_4\).

Let \(D={\rm sd}(F_0(J)\mid S_J)\), including mask randomness in the outer expectation. Its second moment is the left of (116), by the tower property. Jensen gives \(E D^4\le E|G|^4\). Interpolation \(E D^2\le(E D)^{2/3}(E D^4)^{1/3}\) proves (116), even with constant one. For bounded \(|G|\le1\), \(D^2\le D\). To get exactly \((1-k)^n\) with the chosen \(k\), run (117)–(122) with \(2k\) in place of \(k\). The last deficit in §33.1 is at least \(2k\), (122) still suffices and the conditional first moment is at most \(1-7k/4\). No second moment of that enlarged weight is needed. Truncation or direct integration gives the fourth-integrable case. All weights here are finite products at fixed length.


## 34. A whole piece of the true marginal becomes invariant under a centre change

**PROVED on paper under the same local inputs.** For a second application there is **no extra observation, random mask, or subtraction of a side forecast**. It is a total variation assertion, with the modulus taken *after* integrating out the interiors of the two long arms. It is restricted in what symmetry it tests.

Take the annular column of §29, with integer spatial radius \(R\) a large multiple of 12, from time \(-12Rn\) to \(12Rn\). Use the entire complement \(S\) as there. Thus the core \(|x|_\infty\le R/3\), the region from radius \(R\) outwards, and the fields beyond the two ends are available. The spatial sections of the open annulus at times \(12R i\) are \(X_i\), \(-n\le i\le n\). The two end sections may also be supplied. Let \(c\) on one spatial section multiply by \(-1\) all links across the boundary of the cube of radius \(2R/3\). This is the spatial gauge transformation with site sign \(-1\) inside that cube and \(+1\) outside it. It is the identity on the fixed links of the section. Put \(O=(S,X_{-n},X_0,X_n)\) and let \(c_0\) apply \(c\) to \(X_0\) **only**. Then for the ordinary Wilson law
\[
 \boxed{\quad
 \|\mathcal L(O)-\mathcal L(c_0 O)\|_{\rm TV}
              \le C e^{-c_1 n/T} .\quad}                            \tag{124}
\]
Here total variation is the supremum over events, \(C,c_1>0\) are numerical, and \(T\) is as in §33. In particular *every* real function \(H\) of these data with \(|H|\le1\) and \(H(c_0 O)=-H(O)\) satisfies \(|E H|\le C e^{-c_1 n/T}\). This covers decisions using all the available SU(2) links at once, including the trace of any closed line passing from the core to the exterior once at time zero and returning through the observed field. The rest of the observable can use an arbitrary even dressing. The claim is averaged over the **actual** law of both end fields and of all the side data. It is not uniform in arbitrary pins.

One can open a thick central window between two such arms. Supply its *entire* field and apply the same spatial change throughout that window, leaving its time links unchanged. The same conclusion holds. No cost for the length of the window. The rate is uniform in physical units at fixed physical cross section, with the dependencies and calendars in §26.1. At a single finite cutoff the proof also works with Haar substitution at the price in the last paragraph of the proof of (110).

### 34.1. Seeing the two orientations before taking the modulus

For one interval between consecutive sections write \(a,b'\) for the two end fields, \(m\) for its middle section, and \(K(a,b')\) for the transfer density through the interval at the given side data. All integrations are finite products of Haar probabilities. Split the spatial plaquettes of shared sections by halves. By the single-step range in time,
\[
 K(a,b')=\int L(a,m)P(m,b')\,dm,\qquad
 L(ca,cm)=L(a,m),\qquad P(cm,cb')=P(m,b').
\]
Indeed on a whole time strip the site transformation constant in time leaves the temporal links unchanged and rotates no fixed spatial link. This argument also gives \(K(ca,cb')=K(a,b')\). No reflection or reality of a transfer eigenfunction is needed.

Let \({\cal B}\) consist of \(S\) and **all** the sections at the integer pitches, without the middle sections. Write \(\mu_j\) for the conditional law of \(m\) given \({\cal B}\) in interval \(j\), thus with density \(L(a,m)P(m,b')/K(a,b')\). With \(b_j\) the local rejection probability in §27.2, put \(d_j=E[b_j\mid{\cal B}]\). We claim
\[
 \frac{K(a,cb')}{K(a,b')}
   \ \ge\ \int\sqrt{d\mu_j\,d(c_*\mu_j)}
   \ \ge\ \frac{(1-2d_j)_+}{T}.                                     \tag{125}
\]
For the first inequality the numerator of the affinity, before division by \(K(a,b')\), is
\[
       \int\sqrt{L(a,m)P(cm,b')\,L(a,cm)P(m,b')}\,dm.
\]
Each of the two cross products integrates to \(K(a,cb')\), by the change of variables \(m\mapsto cm\) and invariance of the second half. Apply Cauchy–Schwarz.

For the second inequality the substitute of §27.2 is used privately in the proof. Its **unrejected proposal**, conditional on the input, is \(c\)-invariant. On the reference torus make the radial gauge change at all times. It leaves unchanged every link needed to produce the tower on the common list. Indeed the only links moved are across radius \(2R/3\), and the tower reads no farther than the two narrow rings. The reference measure is invariant. Consequently the reference law of the middle section given this tower is invariant. A version symmetrized by \(c\) on all tower values may be used, since the actual local input has a density with respect to the reference input. This is where locality of the **kernel making the tower** is used, in addition to the comparison of tests in F.2. In particular \(V_j\) is never supplied to the observer.

Conditionally on \({\cal B}\) the mixture of proposals is still invariant, say \(\nu\). Its accepted submeasure \(\sigma\) has mass \(1-d_j\) and \(\sigma\le T\mu_j\). To see the domination, multiply the test in property 1 of §27.2 by any nonnegative function of \({\cal B}\). The pitch sections are outside the comparison cube. No other free link inside it besides the middle section is in the test. Both \(\sigma,c_*\sigma\) are dominated by \(\nu\), so their pointwise minimum in \(\nu\)-density has mass at least \(1-2d_j\). Divide by \(T\) to get a common submeasure of \(\mu_j,c_*\mu_j\), which bounds the affinity from below. This proves (125).

### 34.2. A sign calculation with arbitrarily biased end weights

Give the orbit \(\{x,cx\}\) of each pitch section to an observer. Condition also on \(S\) and the actual two end sections. Call this information \({\cal C}\). Representatives can be chosen by a fixed ordering of the real matrix entries. The involution is free and Haar preserving. The conditional density on the remaining signs is proportional to the product of the interval weights, by the factorization just used. For each edge \(j\), let \(K_+,K_-\) be the two possible values according to the relative sign in these representatives. Put
\[
       t_j=\frac{K_+-K_-}{K_++K_-},\qquad
       l_j=\frac{\min(K_+,K_-)}{\max(K_+,K_-)} .
\]
These parameters are \({\cal C}\)-measurable, even though the true orientation need not be. Call an edge poor if \(l_j<1/(2T)\). At a poor edge where the **larger** weight occurs, (125) implies \(d_j\ge1/4\).

For any two poor edges, simultaneously toggling their relative signs preserves both ends, by reversing every intervening section. This is a bijection between the assignments with both smaller weights and those with both larger weights. Each image has at least the original weight. Thus the conditional expected number using the larger weight in this pair is at least one. Pair up the poor edges in one arm. If there are \(m_*\) such edges, then
\[
          E\Big[\sum_{j\ {\rm in\ arm}} b_j\ \Big|\ {\cal C}\Big]
                             \ge (m_*-1)/8 .                         \tag{126}
\]
It would be incorrect to infer from (125) that the edge is good when the *smaller* weight occurs.

For \(n\ge 4\), \(m_*\ge n/2\) implies that the left side of (126) is at least \(n/32\). By conditional Jensen applied to its exponential, and then the conditional independence on disjoint comparison cubes from §27.2, the probability of this is at most
\[
               \exp[-n/32+(e-1)\eta n]\le e^{-n/64}.
\]
Both arms except for a set of probability at most \(2e^{-n/64}\) therefore have sign transmission of modulus at most
\[
       \left|\prod_{j\ {\rm in\ arm}}t_j\right|
                    \le (1-1/(2T))^{n/2}\le e^{-n/(4T)} .           \tag{127}
\]
Indeed \(1-|t_j|=2l_j/(1+l_j)\ge l_j\). After summing the internal signs in an arm its relative weight is proportional to \(1+\sigma_{\rm start}\sigma_{\rm end}\prod_j t_j\), by multiplying the two-term expressions and summing each free sign. At zero the conditional mean sign thus has the form
\[
                        (v+w)/(1+vw)
\]
where \(v,w\) are the two products including their respective fixed end signs. This normalization is essential. For \(n\ge4T\) on the good event the absolute value is at most \(4 e^{-n/(4T)}\). Elsewhere use one. Total variation under the flip of a binary conditional law is exactly its absolute mean. Keep the orbits, integrate, and then forget any unused observations, proving (124) with increased \(C\) for \(n<4T\).

For the thick window keep its orbit under simultaneous change of all its sections, including the two sections at which the arms meet it. Its internal factors are invariant, including all temporal plaquettes. There is one sign for that orbit, so the same calculation applies. The internal field can be included in \({\cal B}\) for (125) as it is exterior to the comparison cubes.

**Scope.** This is a real gain on a restricted marginal. [2703](drafts/push/2703.md) §§30–31 treats a different centre experiment and explains why taking absolute values *with* the adjoint continuation fixed can cost almost everything. Here even the orbits of all intermediate pitch sections are admissible, while the intervening fields are integrated. A function formed only from small closed loops in the middle window is invariant under its simultaneous gauge change. Nothing in (124) attenuates such a function. For light the already established discrepancy for the unrestricted conditional prediction is (109), (116). A comparison for the new sign experiment needs a specification of the charge, since the real additive gauge group has no element of order two.


## 35. A relative bound for the neutral response, including rare inputs

**PROVED on paper under §26.1.** The fourth norm in (116) can be removed for a remote source, without cutting off its tails. Let \(G\) be any square-integrable real measurement beyond the terminal section, or on that section. Require separation from the preceding column by \(S,X_n\). It may also use any of \(S\) exterior to all the \(4r\) comparison cubes. Write \(W_*\) for the exterior of all those cubes, including their tangential boundaries. In particular \(G\) is \(W_*\)-measurable. Then
\[
 \boxed{\quad E_J\|E[G\mid S_J,X_0]-E[G\mid S_J]\|_2^2
          \le (1-7k/8)^n\,E|G-E[G\mid C]|^2,\qquad
                        C\subset S\cap W_* .\quad}                   \tag{128}
\]
Here and below containment of observations means containment of sigma fields. In particular one may take *all* common exterior observations in \(C\). The norm is for the actual normalized prediction. No bound on a density of the source relative to the vacuum or on the number of patches used by the source is needed. The same result holds conditional on \(C\), almost surely, for each such \(G\). The first geometric restriction matters. An arbitrary refitting using all the side data inside the comparison cubes is covered by (116), not by this statement.

### 35.1. A second weight carried by the source

**Proof.** Subtract \(E[G\mid C]\) from the start, so it will do to put \(EG^2\) on the right. Keep \(F_i(K)=E[G\mid S_K,X_i]\), including when the raw \(G\) is beyond \(X_n\). The first section can be far from the support of any part of the source. Define for \(A,w\) as in (117)
\[
 {\cal N}_w(F;A)
    =E\left[\sqrt{ E[wG^2\mid A]\
                     \inf_{a} E[w(F-a)^2\mid A]}\right].             \tag{129}
\]
The pointwise minimum uses a real \(A\)-measurable center, the weighted conditional mean of \(F\). The first factor always uses the **original** source. The step (118) holds for \({\cal N}\).

Indeed condition on \(A\), normalize by \(w\), and use \(f,\mu,u,r_*\) as in §33.1. Also take \(g=G^2/\mu(G^2)\), \(z=\mu[g\mid V]\), \(\gamma_*=\mu(bg)\). A zero denominator gives zero on the left. In place of \(d\) in (119) use
\[
            d_*=\mu\big[\sqrt z\ {\rm sd}_\mu(f\mid V)\big].
\]
The conditional masses of both factors agree on each branch, which gives this precise expression after conditioning on \(V\). Conditional Jensen still bounds the first deviation, and \(G^2\) is unchanged on the missing branch. In (120) the test does not use \(g\). With \(q=\mu[f^2\mid V]\), Cauchy–Schwarz and \(\mu z=1\) give
\[
 \mu(\mu[f\mid V]^2)\le1-d_*^2,\qquad
 \mu(\sqrt q-\sqrt z)^2=2-2\mu\sqrt{qz}\le2(1-d_*).
\]
Hence \(\mu(\mu[b\mid V]q)\le2\gamma_*+4(1-d_*)\). In particular
\[
                  1\le2T u+10(1-d_*)+4(r_*+\gamma_*).              \tag{130}
\]
The exceptional probability that was conditional on the whole changed posterior now costs a multiple of the probability on the source square itself.

For \(a=1-k,\ l=32k,\ e=\mu b\), the square on the right of the normalized step is
\[
 \begin{split}
  &(a+l\gamma_*)\left(a+l r_*-\frac{l^2\mu(bf)^2}{a+le}\right)\\
  &\qquad\ge(a+l\gamma_*)\left(a+\frac{a l}{a+l}r_*\right)
         \ge a^2+\tfrac12 a l(r_*+\gamma_*).                        \tag{131}
 \end{split}
\]
Use \(\mu(bf)^2\le e r_*\), \(e\le1\) and \(l\le a\). If \(r_*+\gamma_*\ge1/6\), the rightmost expression is at least one. Otherwise \(2Tu+10(1-d_*)\ge1/3\), so (119) with \(d_*\) is at most \(1-\min\{(1-p)/(4T),p/10\}/3\le a\). This proves the step by restoring the common factors. No inequality under the source-tilted law was needed for the acceptance test.

At the start, \(\operatorname{Var}(F_0(J)\mid S_J)\le E[G^2\mid S_J]\), so its expectation is bounded by (129). At the end \(w_n\) uses only the field up to \(X_n\) and \(S\). Thus
\(E[w_n F_n(\varnothing)^2\mid S]\le E[w_n G^2\mid S]\)
by separation and Jensen, even for a source beyond the terminal section. Iterating gives the more general bound
\[
 E_J\|E[G\mid S_J,X_0]-E[G\mid S_J]\|_2^2
                  \le E\left[G^2\prod_{j<n}(1-k+32kb_j)\right].      \tag{132}
\]
Only now use that \(G\) is measurable on \(W_*\). Conditional on that exterior the product has expectation at most \((1-7k/8)^n\). This proves (128). Multiplying the centered \(G\) by any indicator in \(C\) proves the conditional version. The proof by truncation also works for Hilbert-valued readings by summing scalar (128) over a basis. In particular the bound holds without an effective dimension loss for joint lists of tests with finite summed variance. Taking the operator norm separately at each mask has not been justified.

**PROVED, light still violates (128).** In §29 take the closing paths through one fully observed end and along the two fixed boundaries. To avoid using the side paths inside the cubes in the remote source, one can also use the following argument. Take the *linear* radial path average at \(t\) without its closure, in the stated fixed tree gauge. Its conditional deviations equal those of the closed line. For a gauge-invariant remote version, continue both endpoints **forward** to a completely fixed slice after \(t\) along the fixed sides and close there. This loop is wholly beyond \(t\) except for its radial paths at \(t\). Its variance is at most \(2(L+3)/(\beta R)\) by the same plaquette sum as (107), now with no conditioning, including the full end path in the loop. Use its centered square divided by \((L+3)/(\beta R)\). Subtraction of the mean or use of this scale does not change the lower bound argument in §29.2 except for a fixed constant. Specifically the test gives \(2c_J^4/(v_J^2 ((L+3)/(\beta R))^2)\), bounded below, and the unconditioned input has bounded second norm by Gaussianity. Thus this even neutral violation uses only a remote source.

### 35.2. Applied to entire walls

Use the paired columns of §31.2. Write \(T_{\rm pair}=T^2\), starting with mean rejection at most \(1/512\) for each half. Here the local rejection test must be confined to the observed sides and the open column, as detailed below. Define \(k_{\rm pair}=\min\{p,1/T_{\rm pair}\}/64\). For **any** square-integrable \(G\) behind the older cuts, for example the slow forecast \(f_s\), (115) becomes
\[
 \boxed{\quad E_{\rm masks}\|E[G\mid D]\|_2^2
    \ge \|E[G\mid A]\|_2^2-N_0(1-7k_{\rm pair}/8)^n
                                  \operatorname{Var}(G).\quad}       \tag{133}
\]
The only geometry needed for each use of (132) is the paired separation, with \(G\) itself beyond the terminal pair and exterior to the comparison cubes. No fourth norm of a forecast conditioned on one of the other columns enters. Add the missing sections one by one as in §31.2, conditioning on the other masks, and take \(C\) trivial in (128). Each improvement is bounded by the indicated fraction of the same original variance. In fact one may use a different \(C\) for each term and the corresponding expected residual variance, for instance after using all the other observations exterior to the current comparison cubes. With a fixed pitch and \(p>0\), depth \(O(\log((2+N_0)/\delta))\) suffices for error at most \(\delta\operatorname{Var}(G)\) for \(0<\delta<1\). The **number of columns** still enters this price. A proof that charges the same variance only once would need control on the residuals across the different partial observations.

**PROVED, localization for the limited collar.** This detail matters because \(w_n\) must not read an unobserved link on the source side of the separator. At a middle cube of radius \(3r\), keep for the test only the following sublist of the original comparison list:

* the free middle section \(M\),
* the two free spatial sections at the time faces of that cube, and
* the lateral interface and the fixed exterior collar of width \(r\) during this segment, including the fixed data for the local proposal.

The last two entries form a list \(B^0\). Confine the fixed collar to this time interval, including spatial links at both ends. This really is a sublist since the free caps are on the cube boundary. The proposal reads \(B^0,V\), where \(V\) is internal. Project (87) to \(B^0,M\) and do (88) on *that* list under the reference law, choosing the threshold large enough to pay the shell comparison for the required rejection mean. Given \(B^0\) the original law of \(M,V\) is the same on the reference torus, on the actual torus and conditional on the remaining exterior of this cut segment. This follows by factoring the plaquettes of the free segment with all its spatial and lateral boundaries supplied. The law of the proposed \(M'\) given \(B^0\) is therefore the same too. The accepted density bound disintegrates at \(B^0\), since the two marginal laws of \(B^0\) in the reference experiment agree. It now holds in all the tests of (120) including \(S\), the other rims, and earlier weights and later sections, which use only \(B^0\) inside this segment. Null exceptional values of \(B^0\) transfer by the ordinary shell comparison. The mean rejection given any outer \(4r\) boundary is small by that comparison on the whole \(3r\) cube. The resulting \(b_j\) uses only \(B^0,V\). Thus the weight is indeed on the explored side. For paired sections take independent proposals and use the union of the rejection events. This proves the localization with the same price bound (110), enlarging constants as necessary. Merely dropping the unobserved exterior variables in the original rejection function would not have justified (132).

**PROVED, parameters.** With \(p=1/2\) and the price (110), (128) is at most \(\exp[-c n\exp(-C_\epsilon L^{3+\epsilon})]\operatorname{Var}(G)\). In particular \(T\le n^{1-\delta}\) is enough for an exponent of order \(n^\delta\) on single columns, \(0<\delta<1\). Even when \(p\) tends to zero one only needs \(np\) and \(n/T\) both tending to infinity. If the kernels differ by interval, use \(k_j\) given by that interval's parameters and replace the constant power in (128) by the product of \(1-7k_j/8\). Disjoint comparison cubes, separation at each cut and the respective local tests suffice.


## 36. Erasing from a complete wall with no sum of errors

**PROVED on paper under §26.1.** Here is a different trade, with an exact inequality. The depths need not grow at all with the area. Allow a local test of the actual field to decide *where the side observations stop*. The decision is public. Its distribution can be made independent of the original wall, all the other possible pitch sections and the distant target together. Its joint law with the new observations matters. In particular this is not a result for imposing an independent geometry and then reading the usual field there.

Take the setting of (133), \(N_0\) prescribed disjoint columns, and the same positive integer maximum depth \(n\) at each. Use enough spatial separation for all comparison cubes and side collars to be disjoint across columns. Use a fixed physical radius and rim. There is a number
\[
                      \alpha=1/(8T_{\rm pair})>0
\]
independent of the cutoff, number of sites and depth, with the following rule.

* Remove **all** the designated central spatial sections. Keep the rest of the wall \(A\). At each column progress away from the wall in paired steps of pitch \(12r\), showing the sides for just the steps taken. For this experiment include exterior links through spatial radius \(5r\) from the column centre during each explored segment.
* At the first stop show the pair of narrow additional rings of that interval only. No closing transverse section is shown. If none of the \(n\) steps stops, show the pair of complete end sections. Report which case and the location. The mask tests read additional local fields privately, specified below. No part of the central free section is used by those tests.
* The stopping indices in the different columns have independent geometric laws, cut off at \(n\), with continuation through \(m\) steps of probability \((1-\alpha)^m\) for \(0\le m\le n\). This holds even conditional on the entire exterior of all \(4r\) comparison cubes. In particular the expected number of steps whose sides are read in one column is at most \(1/\alpha\), and the expected fraction needing any end sections is \((1-\alpha)^n\). With \(n=1\) a fixed positive fraction in expectation requires just the short sides and the two rings. With fixed larger \(n\) the expected fraction needing end sections can be made arbitrarily small. These constants need not be practical.
* Let \(D_{\rm stop}\) be all public data, including the locations. For any integrable real \(G\) behind the older cuts and every convex function \(\Phi\) with the displayed quantities finite,
\[
 \boxed{\qquad
   E\Phi(E[G\mid A])\ \le\ E\Phi(E[G\mid D_{\rm stop}]) .
                    \qquad}                                        \tag{134}
\]
The rule does not use \(G\) or \(\Phi\). In particular \(E\operatorname{Var}(G\mid D_{\rm stop})\le E\operatorname{Var}(G\mid A)\) for a square-integrable \(G\). There is **no additive error** even for arbitrarily many columns at constant physical depth. The inequality tests the ordinary normalized prediction on the joint law of the Wilson field and the stated random experiment. It allows all orders of dependence on the wall.

The statement also holds with a single growing arm in the setting of §27, using \(\alpha=1/(8T)\) when the fixed sides are already supplied and the target is at or beyond the last cut. It holds for the annulus. It is useful to give the one-step calculation first.

### 36.1. An overlap calculation for each decision threshold

Write \(C\) for the public history and the ordinary sides up to and including this step, \(X\) for the current section, \(M\) for the middle section, \(Y\) for the next section, \(V\) for the additional rim. Each can be a pair. Suppress the index. Work on a continuing branch, with its probability. Given \(C\), the order is \(X,M,Y\) with \(M\) separating. The source is beyond \(Y\), conditionally independent of everything on the inside given \(C,Y\). Use the proposal \(M'\) drawn from \(C,V\) in §27.2, with acceptance test depending on the proposed list, the common fixed data and the local boundary. Write \(t=T\) or \(T_{\rm pair}\). We need precisely these facts:

1. For every nonnegative test of \(C,Y,M\), replacing \(M\) by \(M'\) and restricting to acceptance costs at most \(t\) times the true expectation. This does not allow additional dependence on \(V\).
2. The conditional chance of rejection given the whole field, denoted \(b\), has mean at most \(1/256\) given the exterior of the current comparison cubes. It is a local function of the raw field, including the data needed to draw the proposal. In the paired case take \(b\) to be the probability of at least one rejection.
3. The decision to stop is made with conditional probability \(\pi\) on the original field, using a fresh independent coin. It uses only the inside of the advancing section \(Y\), including the side observations and local cube boundaries. Require
\[
                 0\le\pi\le (4t)^{-1}{\bf1}_{\{b\le1/4\}}.          \tag{135}
\]
One need not actually make the proposal. The number \(b\) is calculated by integrating just its kernel against the rejection test. It is **not** a check on whether the observed physical middle section would pass the test.

Show \(V\) on stopping, \(Y\) on continuing, and the decision in both cases. Call the new observation \(D_1\), including \(C\). Then
\[
              E\Phi(E[G\mid C,X])\le E\Phi(E[G\mid D_1]) .           \tag{136}
\]

**Proof.** It suffices first to prove this for \(\Phi(z)=(z-s)_+\). Put \(U=E[G\mid C,Y]-s\). For a real \(u\) use \(u_+=\max(u,0),\ u_-=\max(-u,0)\). The shortfall of the forecast at \(M\) relative to the reading at \(Y\) is
\[
 L=E U_+-E(E[U\mid C,M])_+
      = E[U_+(1-a(C,M))+U_-a(C,M)]
\]
where \(a={\bf1}_{\{E[U\mid C,M]\ge0\}}\). The forecast at \(X\) has shortfall at least \(L\) by separation and Jensen. In the expression for \(L\) substitute the proposal and restrict to acceptance. By property 1 the resulting expectation is at most \(tL\). The test uses the real source only through \(C,Y\). Let
\[
       d(C,V)=\Pr\{a(C,M')=1\mid\text{original field}\}
\]
before rejection. For \(b\le1/4\), if \(d\ge1/2\) then acceptance with decision one has probability at least \(1/4\). If \(d<1/2\), acceptance with decision zero has probability at least \(1/4\). These alternatives are common to all original fields with the same \(C,V\). Thus for \(E_0=\{b\le1/4\}\),
\[
  4t L\ \ge\
      E\min\left\{ E[{\bf1}_{E_0}U_+\mid C,V],
                    E[{\bf1}_{E_0}U_-\mid C,V]\right\}.              \tag{137}
\]
The full \(V\) is used in this last conditioning only *after* applying property 1.

The exact shortfall of \(D_1\) is
\[
             E\min\{ E[\pi U_+\mid C,V], E[\pi U_-\mid C,V]\}.       \tag{138}
\]
Indeed on continuing \(U\) is known, and on stopping the numerator of the signed conditional forecast at this threshold is \(E[\pi U\mid C,V]\). Its denominator cancels the mass of that branch when evaluating the positive part. All decisions depend only on fields separated from the source by \(C,Y\), so \(U\) is the correct reading also in this computation. From (135), (137), the loss (138) is at most \(L\). This proves (136). Affine tests give equality. Finite convex piecewise linear functions are affine plus positive sums of these hinges. For finite convex functions on the line use increasing maxima of finite lists of supporting lines at a dense set, subtracting one fixed supporting line for monotone convergence. In particular there is a simultaneous statement about every scalar posterior threshold, with no range factor for a rare event.

### 36.2. The calibration and iteration

Let \(P_*\) be the law in the current \(4r\) cube conditional on its tangential boundary, the product of the two such laws for a pair. Put \(g_*=P_*(b\le1/4)\). This is an ordinary local partition integral, not a conditioning on the sides. Property 2 gives \(g_*\ge63/64\) by Markov's inequality. Use
\[
            \pi=\frac{1}{8t}\,\frac{{\bf1}_{\{b\le1/4\}}}{g_*}.     \tag{139}
\]
This satisfies (135). The whole calculation uses the links of the \(3r\) comparison cube needed for \(b\) and the \(4r\) boundary for \(g_*\), with the indicated two copies for a pair. Since each middle cube has time clearance \(6r\) to either pitch section, no decision touches a pitch section. These are field-dependent probabilities, not a computational efficiency assertion. Conditional on the common exterior the cube interiors and coins are independent. Each decision has conditional mean \(1/(8t)\), proving the independence assertions, by sampling even the unused decisions in advance.

For clarity, the growth of the observed region does not require knowing the future sides. Initially take the full wall. At a column append the first paired side segments and collars to the observations. Jensen can only increase their predictive value. Use (136) with \(X\) the single central section. Freeze the stopped branches. On the continuing branch the data now include the next paired section instead of the original one. Add just the next two side segments, use (136) there, and repeat. The sides and collars include the fixed links on the bounding spatial surfaces of the column and **all** the fixed links needed for the tower in that step. No temporal links crossing a new open end need be supplied. At the two end times only spatial sections are used to cut. Temporal plaquettes in successive intervals meet on spatial links. The two new sections and the sides therefore separate the explored part from the rest, even if the rest connects both ends. The fixed collar has no links in the open column. A collar of width \(r\) as in §31.2 would leave private links from (139) on the exterior side of the separator. That would not justify (138).

Here is the precise convention that ensures the stated conditional independence. In this stopped construction use a fixed exterior collar **through the full spatial projection of the comparison cubes**, e.g. spatial maximum radius \(5r\) from the column centre, for the duration of each explored segment. Increase the spacing of columns accordingly. A boundary link at the temporal joins is included if used by the collar. Then every link used by (139) in the exterior of the column is in \(C\). Inside the column all such links are on the explored side of \(Y\). For the annulus include the core as well. With this convention, \(C\) inside the current comparison cube still consists only of fixed data. The local test of §27.2 includes exactly such data, through the boundary of its \(3r\) cube, and allows arbitrary exterior tests. This proves properties 1 and 2 with the original constants. The dependence on the previous decisions is an exterior weight at this step. It does not change either property: multiply the accepted integral test by the previous branch probability and use the unmodified local specification conditional on the exterior. Other columns' public reports and their laws may likewise be included. No conditional estimate given the new side values has been made.

Now apply this procedure successively to the prescribed columns, with the other public observations held in common. Keep the *same* remote input. All unused and previously processed columns are external during the current test. On replacing any branch integrate (136) with its true probability. Summing the branches and then iterating gives (134). All the estimators can be the ordinary conditional means on exactly the reports stated, because the only rule for a branch is continuing until the first success. This also proves the single-arm version with already observed sides and a terminal reading of \(S,X_n\). The case where the sides are enlarged as one advances requires a remote source as stated above.

**PROVED, a smaller public record.** The wide collar convention just given is necessary for that particular step-by-step proof *unless the private tests are changed*. It is not necessary to publicly supply the whole collar. In a step, append only the links of the lateral interface, the fixed exterior links needed by the tower, and the exterior portions of the \(3r\) and \(4r\) tangential boundaries together with any exterior links used to evaluate the rejection test. More precisely the test of §27.2 uses the fixed data in the \(3r\) cube along with its boundary. It can be left as that entire exterior portion plus the exterior part of the \(4r\) boundary. All already calculated probabilities, including the unobserved failures, are then functions of the public lateral data and the explored interior. No private exterior link on the far side of the lateral interface remains. The preceding proof works verbatim for this specified list. The full \(5r\) collar is the simple version used in (134).

**FAILED, independence that would be too strong.** Given a specific stop, the public links in its cube need not have the ordinary marginal. For one step, conditional on the common exterior, their law on success is the projection of \({\bf1}_{E_0}P_*/g_*\). Even with an exact independent geometric distribution of lengths conditional on the old wall, it is generally incorrect to simulate the data by first drawing independent lengths and then showing those links of an untouched independent field. No information about the remote input is available from the lengths alone, but the lengths can change the meaning of other reports. The argument uses exactly (138), including this effect.

### 36.3. Without continuing along the sides

**PROVED, another geometry.** There is a flat version of the single step with the construction of §26. At each site use the original wall patch \(X\) **as \(M\)**. Keep the wall observations outside this patch as common data. On the nonstopping branch show the entire tangential boundary of its \(3r\) cube instead of \(X\). On stopping show only \(V\), the additional narrow rim of §26.1, and no such boundary. In both cases announce the decision. Use disjoint \(4r\) cubes. Here calibration (139) using the outer boundary would introduce dependence on the remote side of the \(3r\) surface. One can instead simply use
\[
                   \pi=(4T)^{-1}{\bf1}_{\{b\le1/4\}} .
\]
The probability of the decision is a function of this \(3r\) boundary, the common wall and the rim only. In fact rejection under the reference test of §26.2 checks the proposed patch against the unchanged part of the list there. The actual free links of the hole away from the rim are not used. The source conditioned on the \(3r\) boundary and the common exterior is independent of the inside. This proves the hinge argument with \(Y\) that boundary, and \(L\) now the exact loss at the original section. Proceed one site at a time. Thus (134) holds with these data as well. The probability of a rim alone at a candidate position conditional on the common \(4r\) exterior is at least \(63/(256T)\), independently across sites conditionally, by the bound on \(g_*\). The geometric gain on the rim-only sites is the absence of long sides or a surrounding surface. The other sites pay for a larger boundary of fixed physical size. One can retain the entire original arrangement at any independently chosen subset of sites, by applying the inequality only to the remainder. This includes a vanishing prescribed density of changed positions if desired.

### 36.4. Light fails even if the decision may inspect the entire field

**PROVED.** Use the annulus with the **already given** sides \(S\) and just one step from \(s\) to \(t=s+12R\). Keep the additional free lengths \(L\) in §29 and let \(L/(12R)\) tend to infinity. Write \(B_u=A_u^\circ-E[A_u^\circ\mid S]\), \(Q=L/(\beta R)\), and take \(G=B_t^2/Q\). This is a neutral terminal reading. The original \(S,X_0\) prediction has mean squared error tending to zero. Indeed \(B_s^2/Q\) is available there. By (107) the centered Gaussian \(B_s-B_t\) has variance at most \(2(t-s)/(\beta R)\), and \(B_s+B_t\) has variance at most \(C Q\) for large \(L\). Cauchy–Schwarz on the product and the Gaussian fourth moment bound the error by \(C(t-s)/L\).

On a stop only \(S,V\) and the fact of stopping are reported. Given \(S,V\), the conditional linear reading \(B_t/\sqrt Q\) is Gaussian of arbitrary mean with variance at least \(1/(2C_1)\), by the trial direction (108). This is a bound **before** any decision. Its density is bounded above by a fixed number. The set of \(x\) with \(|x^2-a|\le\delta\) has length at most \(2\sqrt{2\delta}\) for any real \(a\), by subtracting the two square roots or truncating at zero. Thus for any real estimator \(a(S,V)\) the unconditional probability of \(|G-a(S,V)|\le\delta\) is at most \(C\sqrt\delta\). This holds for the function used *on the successful branch*, regardless of how that branch was obtained. With stopping probability at least \(\alpha>0\), take \(\delta=(\alpha/(2C))^2\). The contribution to squared error from that branch alone is at least \(\alpha\delta^2/2\). No observation on the other branch can remove the difference. Consequently (136) for the square fails at any fixed positive stopping probability, even if the decision may use the entire Maxwell field. No extra numerical side channel on success is allowed, just as for Wilson.


## 37. Holes through a slab of fixed thickness, with no public links off the slab

### 37.1. The comparison in the original field

**PROVED on paper, same inputs.** In §36.3 move the fallback observation out by one shell. This allows calibration. It also gives a particularly simple observation to use with the slowly moving walls.

Center a thick slab on each of the new walls of §24.1. Allow thickness \(10r\) about each, with positive fixed physical \(r\), and the disjoint \(4r\) cubes of §26.1 embedded there. Give rounding slack at both ends. All this must be exterior to the old cuts. At each candidate site one possible hole removes the entire vertical column of spatial maximum radius \(r/2\) through the slab. More precisely in that slab discard the links meeting that spatial cube, using the same rule at the edges of the slab. Allow no links outside the slabs. Write \(D_J\) for all remaining links for holes \(J\), with \(J\) reported. Start with the old complete **thin** pair \(A\) of sections in the middle of the slabs.

For every \(0<\eta\le1/256\) use the local price \(T=T(\eta)\) of §27.2 at that rejection mean in the *flat* geometry of §26.2. There is a law of the holes on this very field with
\[
 \begin{split}
  &\mathcal L(J\mid W_*)={\rm Bernoulli}(\alpha)^{\otimes N_0},
          \qquad \alpha=1/(8T),\\
  &\boxed{\quad E\Phi(E[G\mid J,D_J])\ \ge\ E\Phi(E[G\mid A])
          \quad\text{for every integrable real }G=G(W_*) .\quad}     \tag{140}
 \end{split}
\]
Here \(W_*\) is the complement of the open \(4r\) cubes and \(\Phi\) is as in (134). In particular this applies to arbitrary distant signed modulations. All the private information needed to decide which columns to omit lies **inside the slabs**. No target-dependent encoding is used. Only the mask, no numerical likelihoods or test outputs, accompanies the punctured slabs. The first line does **not** say that \(J\) is independent of \(D_J\) in the sense of first fixing a mask and taking the ordinary marginal on that list.

**Proof.** In the single-step flat calculation use as \(Y\) the tangential boundary of the \(4r\) cube. Use as \(C\) the remaining observations, including all the links of \(A\) outside the patch currently replaced and not already treated. At this site the current observation is \(C,M\), with \(M=X\) of §26.1. By the shell factorization, given \(C,Y\), the remote input is independent of the interior of that cube. Acceptance property 1 for tests of \(C,Y,M\) holds by §26.2 and §27.2. In particular \(Y\) is **outside** the \(3r\) test cube. The ordinary wall just outside the patch and up to the \(3r\) boundary is on the comparison lists. The local proposal reads, besides \(C\), only \(V\) in the thin rim of §26.1, entirely outside the smaller omitted column by the slack in the radii.

Apply (139). Its dependence on the \(4r\) boundary is now harmless since \(Y\) itself is that boundary. On success replace the patch by \(V\), on failure by \(Y\), recording the choice. Equations (137)–(138) prove (136) with \(C,M\) on the left. All previously processed sites, including their private randomizations, are exterior in the next test. This proves the comparison jointly. The smaller record so obtained is a function of \(J,D_J\). For a hole, neither \(Y\) nor the actual middle patch need be reported. At a retained site the slab supplies \(Y\). The old wall links outside the tried patches and all reported rims are still present. Append the rest by Jensen. Given \(W_*\), multiply the independent conditional probabilities (139) to get the first line of (140).

**PROVED, moving walls.** For the application fix a centered \(G=f_s\) behind the old cuts. Suppose the full slab data \(B\) lie beyond intermediate cuts \(A_-\) between these slabs and the old cuts. With the patches in the interior of the slabs the bits can be generated from \(B\) and private coins. Hence
\[
 \|E[G\mid A]\|_2^2
       \le E|E[G\mid J,D_J]|^2 \le \|E[G\mid B]\|_2^2
       \le \|E[G\mid A_-]\|_2^2.                                     \tag{141}
\]
The middle upper bound follows by revealing \(B\) before using the independent coins. The last one is separation. In particular the cost in mean squared prediction of removing this positive spatial fraction through the **whole thickness** is at most the actual loss between two nearby full walls. No absolute error is multiplied by the area or by the reciprocal norm of the signal. In the common probability space the squared distance of the two posterior means for \(B\) and for \(J,D_J\) is just the difference of their squared norms, by conditioning also on the private coins. Translations of the candidate grid and anisotropic target functions are allowed. There is no claim that an arbitrary slab has a large or a small forecast to begin with.

### 37.2. Quantifying the selection and its limit

**PROVED.** Compare this experiment with doing the same deletion independently with the very same parameter \(\alpha\). The following bound measures the selection cost in the law of the *entire field and the marks*, which is stronger than measuring the public data alone. In natural logarithms, conditional on \(W_*\),
\[
 D_{\rm KL}({\rm adaptive}\Vert{\rm independent})
                        \le 16\eta\alpha N_0 .                       \tag{142}
\]
Indeed for one site the conditional law given the field is Bernoulli with probability \(\pi\) in (139), with \(g_*\ge1-4\eta\). The expected squared deviation from \(\alpha\) is \(\alpha^2(1-g_*)/g_*\). The relative entropy from Bernoulli \(x\) to Bernoulli \(y\) is at most \((x-y)^2/[y(1-y)]\), by \(\log u\le u-1\) on each nonzero mass. Sum over independent coins given the field and average. The same calculation applies to the single flat step without first conditioning on \(W_*\). The price **per expected hole** can be made arbitrarily small, with a corresponding decrease in the guaranteed positive density. One must keep that dependence.

A direct coupling uses the same uniform random numbers for both thresholds. The probability of any discrepancy conditional on \(W_*\) is at most \(\min(1,8\eta\alpha N_0)\), by \(E[|\pi-\alpha|\mid W_*]=2\alpha(1-g_*)\). For \(|G|\le1\), use the adaptive optimal estimator, bounded by one, also on the independently marked data, with an arbitrary bounded extension where necessary. Its squared error can increase by at most four times this probability. Thus a genuine independent version of (140) for the quadratic forecast follows with additive loss at most \(32\eta\alpha N_0\). This is useful only in a restricted range. It fails to give the area-independent conclusion at fixed parameters. One cannot replace \(\eta\) by \(1/N_0^2\) here and keep the same \(T\).

**FAILED inference from small cost per hole.** To see the normalization problem even with an exactly independent mask law given a target, take a fair sign \(G\). Given \(G\), let \(N\) independent signs \(Z_i\) be fair. Mark each sign with probability \(\alpha(1+\delta GZ_i)\), conditionally independently, \(0<\alpha<1/2,\ 0<\delta<1/2\). Show the marks and \(Z_i\) at marked positions. Given \(G\) the marks are independent Bernoulli \(\alpha\). Relative entropy per expected mark against independent marking is at most \(2\delta^2\) by the calculation above. But the signed sum of the displayed \(Z_i\)'s has conditional mean \(N\alpha\delta G\) and variance at most \(N\alpha\). Its sign is wrong with probability at most \(1/(N\alpha\delta^2)\). With independent marking the posterior mean of \(G\) vanishes. This example is only about the claimed inference. The Wilson decisions are local and never read \(G\). The comparison (140) at fixed density must retain the chosen experiment.


## 38. Why the loss on independent holes can be real for the local comparison argument

**PROVED counterexample, not a Wilson model.** The previous toy sign used the target in the rule. Here is a stronger obstruction. It includes a buffered local law, actual conditional resampling given extra common data, a two-sided event comparison, and even perfect decoupling at one of the buffers. It shows why these facts on the lists used by the argument, by themselves, cannot remove the selection at fixed positive density. It is **not** a specification satisfying the release hypotheses on all sets.

Fix \(0<\varepsilon<1/2\). Use the following binary experiment at each of many disjoint sites. Products of signs are ordinary multiplication. All noises and fresh fair signs are independent across sites, including within a group given its common fair exterior sign \(W\). Let \(N_x\) denote a fresh sign of probability \(x\) of being negative at each occurrence, and \(0<e<1/8\). Put
\[
 \begin{array}{lll}
 Y_4=W N_\varepsilon, &Y_3\ \text{fresh fair},&
          Z_{\rm out}=Y_4Y_3 N_{e^2},\\
 Z\ \text{fresh fair},& X=Y_3 Z N_{e^2}, & V=X N_e .
 \end{array}                                                        \tag{143}
\]
The two noises of rate \(e^2\) are independent. The old wall is \(Z_{\rm out},Z,X\). For a hole read \(Z_{\rm out},Z,V\). At every position without a hole allow **all** the local variables, including \(Y_4\). This is the strongest fallback available here. The target uses only the \(W\)'s.

* The whole inner law of \(Y_3,Z,X,V\) is independent of \(Y_4\) and the remote exterior. The noise \(Z_{\rm out}\) is in the intervening buffer. Given \(Y_3\) the inner variables \(Z,X,V\) are independent of the rest. Even \(X\) itself is fair given \(Y_3\). The restriction to the inner lists thus has conditional density one at the outer boundary. The full local record given \(W\) also has bounded density ratios for the two \(W\)'s, by the fixed \(\varepsilon\).
* Make the proposal by keeping \(Z,V\) and drawing another \(X\) from its actual conditional law given those two signs. It is \(V N_e\) because \(X\) is fair conditional on \(Z\). Test on \(Y_3,Z,X\) and the exterior but not \(V\), as for the common-list comparison. Conditional on \(Y_3,Z\), the true error probability relative to \(Y_3Z\) is \(e^2\). The proposal's is \(e^2+(1-2e^2)2e(1-e)\), between \(e^2\) and \(3e\). Write \(P,Q\) for the tested laws. Then \(Q(E)\le 2P(E)+3\sqrt{P(E)}\) for every event, by separating the two outcomes and using Cauchy–Schwarz on the set of other coordinates for which the erroneous outcome is selected. Also \(P(E)\le 2Q(E)\). The bounds are uniform in \(e\), work for \([0,1]\)-valued tests by the same split, and imply the form (87) even with no additive floor. To obtain the acceptance properties with rejection mean \(\eta\), reject just the proposed erroneous outcome when \(3e\le\eta\), and otherwise keep everything at density cost at most \(9/\eta+2\). The rejection mean has the same bound given the outer boundary. The calibration never needs the target. The two observations \(Z_{\rm out},Z\) in common with the original wall are important.

Now impose holes at any **independent** fixed probability \(p>0\) at every site, with marks public. For \(x,y\in[0,1/2]\) put \(x*y=x+y-2xy\), the error of two consecutive flips. The sufficient reading of \(W\) on the old wall is the product of its three signs with error \(x=\varepsilon*e^2*e^2\). On a hole the error is \(x*e\). At an intact site it is \(\varepsilon\). Indeed the two masking signs appearing in each three-sign reading are uniform and independent of the net error and of \(W\), by summing the fresh signs. At an intact site use the Markov property at \(Y_4\).

Set \(b(y)=2\sqrt{y(1-y)}\). For a single sign the sums of geometric means of the two likelihoods at one site are
\[
             b_A=b(x),\qquad b_D=(1-p)b(\varepsilon)+p b(x*e).
\]
For every prescribed \(p>0\) one can fix \(e>0\) so small that \(0<b_A<b_D<1\). At zero the derivative of \(b_D-b_A\) in \(e\) is \(p(1-2\varepsilon)b'(\varepsilon)>0\). In particular the local comparison constants can be kept uniform while making this choice.

Read each \(W\) at \(l\) independent sites in its group. Its optimal binary error from the original observations is at most \(b_A^l/2\), by bounding the minimum of the two likelihoods by their geometric mean. For the new observations it is at least \(b_D^l e^{-C\sqrt l}/4\). To see this, normalize the per-site geometric mean to a probability. Under its product the log likelihood ratio \(L\) is a sum of independent bounded centered variables, by sign symmetry. Thus \(|L|\le 2C\sqrt l\) with probability at least \(1/2\) for suitable \(C\), by the variance bound. The minimum is the geometric mean times \(\exp(-|L|/2)\). This proves the assertion also with the random mark among the observations.

For \(k=\lfloor(b_A b_D)^{-l/2}\rfloor\) independent groups take the product of the \(k\) exterior signs. As in §32.1 a single sign's posterior mean \(U\) with optimal error \(d\) satisfies \(2d\le1-EU^2\le4d\). The posterior means of the product factor. Thus the old squared prediction tends to one, while the independent punctured prediction tends to zero. This is a bounded target of variance one, in a setting where the adaptive comparison on the indicated lists works with uniform constants. It rules out a universal passage to independent holes from just those comparisons. In particular, control of the field *jointly with the observed links running through the buffer* would use information the example has not supplied. The example does not refute independent deletion for Wilson.


## 39. An unconditional bound on many simultaneous centre crossings

**PROVED on paper, physical constants conditional as before.** Take \(N\) annuli as in §34, with all their comparison cubes disjoint, and the same \(n\) steps on each side of each middle window. Supply the joint exterior, both ends of each annulus and the actual whole middle windows as in (124). For each window there is a commuting involution \(c_i\). Let \(H\) be any square-integrable real function of these data with the following cancellation. For every \(D\subset[1,N]\) of size less than \(d\), averaging \(H\) over all the changes outside \(D\) gives zero, almost surely. Here \(1\le d\le N\). This is a finite average under independent **fair** signs, not conditional centering under the Wilson law. Then for \(n\ge 16 T\),
\[
 \boxed{\qquad
 |E H|^2\ \le\
  \min\{1,\,2 {N\choose d}\exp(-c_2 n d/T)\}\ E|H|^2 ,
 \qquad c_2=1/256\ \text{suffices}.\qquad}                           \tag{144}
\]
The expectation and second moment are in the original field. There are no side predictions to subtract. For example take any signed sum of closed-loop products, each having odd crossing number at at least \(d\) windows, with arbitrary factors invariant in all the windows. For each term, at least one odd index remains in any average in the hypothesis. This includes different sets of odd indices in different terms without adding the absolute values. One may also multiply by any bounded function of the joint exterior. If \(d=N\), the exponent counts the sum of the lengths in physical steps. For \(d\ge \rho N\), \(0<\rho\le1\), one can fix the depth large enough in terms of \(T,\rho\) to obtain exponential decay in \(N\), using \({N\choose d}\le2^N\). The estimate does not require a lower bound on the norm of an individual loop. Ordinary gauge-invariant closed polynomials confined to a single window can be even at every index.

**Proof.** Condition as in §34.2 on the joint exterior, actual ends, and every pitch and window orbit. The remaining signs in the different columns are independent, by plaquette factorization. Write \(m_i\) for the conditional mean of the single middle sign. For any prescribed \(d\) columns,
\[
                        E\prod_{i\in D}|m_i|
                             \le 2 e^{-c_2 n d/T}.                  \tag{145}
\]
Indeed call a column deficient when one of its arms has at least \(n/2\) poor edges. If at least \(d/2\) are deficient, the conditional expectation of the sum of the \(b_j\)'s on *both* arms of all \(d\) columns is at least
\[
                    (d/2)(n/2-1)/8\ge 7nd/256
\]
by (126) and \(n\ge16\). Apply conditional Jensen and the exponential moment bound of §34.2 on all \(2nd\) cubes. The probability is at most
\(\exp[-7nd/256+2(e-1)\eta nd]\le e^{-nd/256}\).
Otherwise at least half have \(|m_i|\le4e^{-n/(4T)}\le e^{-n/(8T)}\) by (127) and the normalized two-arm calculation. This proves (145). No independence of the conditional means was used.

Under the conditional law a sign can be sampled by using its preferred value with probability \(|m_i|\) and a fair sign otherwise. Use independent choices given the orbits. Whenever fewer than \(d\) preferred choices are used, the conditional expectation over the other fair signs vanishes. By the union bound and (145) the probability of the remaining event is at most \(2{N\choose d}e^{-c_2 nd/T}\). Cauchy–Schwarz against this event uses the **true** second moment, proving (144). The disintegration is harmless at null sets since all finite sign assignments have strictly positive conditional probabilities. This uses the sign summation of §34 followed by the conditional subset idea of [2752](drafts/push/2752.md) (137). Leaving the full intervening adjoint fields in the conditioning would lose (125).

## 40. Limits, checks and the remaining physical question

**PROVED, controls.** The annular Maxwell square violates (116), (128) and even one step of (136), with the respective observations specified in §§29, 35.1 and 36.4. For a limitation, append the independent bounded local spin factors of §32.2 at fixed physical spacing. At each substitution use the product of the Wilson proposal and a uniform middle-spin draw with the same exterior. Its additional density price is bounded there, the Wilson rejection test is unchanged, and the paired separation still holds. The proofs of §§33, 35–37 therefore still work. The centre changes of §§34, 39 leave the added spins unchanged, and conditioning also on those spins does not alter the sign weights. Thus these bounds can hold in the presence of a separate critical sector. The counterexample of §38 is about fixed lists, and makes no claim about the full Markov specification. As in §32.2, the long-range hidden signs and the singular grid of [2732](drafts/push/2732.md) are different tests. I have not obtained the necessary uniform comparisons on that grid. No two-point choice of stress tensor in [2744](drafts/push/2744.md) supplies the measurement laws for these estimates.

**FAILED as a mass-gap proof.** The shrinkage in (128) concerns the extra information over the sides. An extended neutral mode could be read there. In (141) the thickness has a cost, and the mask is a function of private information. The basic physical question has still not been answered for the ordinary mode with no side data. No inference that an \(SU(2)\) construction meets all the Clay axioms, or that a gapped construction exists for any group, is made.

**GUESS, next calculation.** Work with the thick slab in (140) first. For one site, given the other public data, write \(U=E[G\mid C,Y]-s\) as in §36.1. The exact independent loss is the minimum in (138) with a constant \(\pi\). In (137) the two sign masses are restricted to the good set. The problematic contribution is the **smaller posterior sign mass rescued by the rejected fields**. The relay through \(Z_{\rm out}\) in (143) shows why even unconditional independence at a shell does not bound it. Test a new two-copy exchange in the *observed portion of the buffer between the two cube boundaries*, keeping its actual tangential wall fixed in both copies. A useful gain would pay that sign mass by the true decision loss at the old section, uniformly under the posterior from the other sites. This is open. A further improvement of the rate in a straight column alone would not address it.

**Checks and failures.** [work/Stop.lean](work/Stop.lean) records finite scalar steps only, unrun, no kernel verification. [work/check_stop.py](work/check_stop.py) constructs the joint binary law (143) directly with exact fractions. The example uses \(e=1/2048,\ \varepsilon=1/5,\ \alpha=1/16\). It tests the accepted law by summing the two proposed values, normalizes the conditional posteriors from scratch, and compares the piecewise linear threshold values at the eleven knots and sentinels. The independent version gives strictly lower squared prediction than the old reading, the calibrated version strictly higher. The program also sums over all internal binary signs in 1,360 pinned two-arm examples and evaluates 13,122 weighted minima directly. [work/check_stop.log](work/check_stop.log) has the results. They are finite diagnostics only. No numerical calculation supplies a proof step. The DOI access and the first metadata request for the new paper failed, the direct record and PDF succeeded. The local [fourth inventory](work/sources-4.sha256) tracks inputs. There was no new sweep, independent review of the release, Lean execution or repeat of the old tests.


## Sources and reading boundaries

**CITED, external primary material.** These papers supplied leads. No theorem of a paper listed here is required for the new finite calculations. The conditional physical comparisons from the local record are listed separately below.

* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §§3–5, especially §4 p. 6, statement and requirements. I use the problem as posed, without assuming an existence proof.
* John Wyrwas, [How many channels can light have in a photonic crystal? A bound for every shape: in the mean for all periods, for every plane at short periods](https://doi.org/10.5281/zenodo.25651741), proof of Theorem 1, pp. 3–5, (3), (4), (12). Simultaneous normalized mode and derivative, via two-field-occupancy. The initial trial is the identity \(\langle d f_i,d f_j\rangle/\sqrt{\lambda_i\lambda_j}=\delta_{ij}\) for orthonormal positive eigenmodes. Bessel on a test subspace only gives its dimension, equally for Maxwell.
* Brandon Yates, [Conditioning a Gibbs measure on a typical extensive event changes the low spectrum of the heat bath by an exponentially small amount](https://doi.org/10.5281/zenodo.25555998), Theorem 1, Lemmas 4–5 and 7, Corollary 8, pp. 2, 4–6, 10–11. Conditional tests under low-mode weight, via defect-localization.
* Guy Zyskind, [Reed–Muller Hashing Achieves the Shannon Rate for Bernoulli Sources](https://hexagonmath.org/2612.09654v1), §§4.1–4.2, (4.1)–(4.4). Keeping the original measure while summing over subsets, via slice-filters.
* Yusuke Watanabe, [When Belief Propagation Converges to the Wrong Decision. Face closure and marginal probabilities in Ising graph covers](https://hexagonmath.org/2612.07532v1), §2, Theorem 2.1 and proof, pp. 5–6. Local assembly, via the library's plaquette-pinning extension.
* requirebuzz, [All-direction projections of planar Liouville quantum gravity. Absolute continuity and the sharp Hölder exponent](https://hexagonmath.org/2612.07530v1), §§3 and 5, pp. 4 and 8. Separated tests, via the same extension.
* Shiva Kintali, [A Logarithmic-Seed Pseudorandom Generator for Ordered Width-Three Branching Programs at Constant Error](https://hexagonmath.org/2612.09721v2), §3, Lemma 8, especially the successful-section operator norm argument on pp. 18–19. Ordered signed averages before norms, via signed-packets and spin-memory.
* Kévin Rémondière, [Two plaquettes on a common link. A loss of correlation uniform in the coupling for SU(2), and none for U(1)](https://doi.org/10.5281/zenodo.25690991), (4.5) on p. 5 and §6, (6.1)–(6.2) on p. 7. One-link cap geometry, via sparse-plaquette-paths.
* Kévin Rémondière, [Electric screening in the SU(2) Wilson model with one periodic time step](https://doi.org/10.5281/zenodo.25694870), §6, pp. 11–12. Shared links and screening, via two-slice-angles.
* Shuyang Xu, [A superquadratic time scale for magnetization in the critical three-dimensional Ising model](https://doi.org/10.5281/zenodo.25650533), §§6.2–6.3 pp. 10–11, proof of (6.2) and the projection sweep for (6.3). Read directly for this continuation via [moving-predictors](_math-tools/tools/moving-predictors.md). I used moving sections and the squared-error budget. The local substitution, posterior exchange and block estimate are calculations here. I also read the relevant passage of Zyskind above, §§4.1–4.2, pp. 7–8, via [slice-filters](_math-tools/tools/slice-filters.md), and Jaffe and Witten §4 directly. The earlier session's primary reading places above are retained. No inference about priority follows.

**CITED, local work read directly in the supplied record.** The record supplies job identifiers in lieu of personal author attribution. The following are the places used, with the dependence indicated.

* [Push index](drafts/push/README.md), items 1, 61, 82–87, for the brief's position. [2732](drafts/push/2732.md) §§4.9–4.10 and 5.4 for the hidden sign and tube challenges. [2744](drafts/push/2744.md) §14.3, (B71), for the two-point ambiguity. I know the critical-model and stress claims here only through the record. I use them as challenges, without invoking the external Ising results or any continuum identification.
* [2746](drafts/push/2746.md) §§25–27 and 29–30, for the full posterior response and the open slow part. [2719](drafts/push/2719.md) §§2–3, in particular (11)–(13), §§5–7, (30), §7.2, §§10–14, (43)–(45), (48), (53)–(57), (62), for the gauge cancellation, wall forecasts, two-field control, clock obstruction and the scope of the earlier compression. I have not used a release theorem, the prior proof of (57), or any numerical status of a construction.
* The six [reading lists](work/tools-new/) in order, with the shortlists above. [Library scan](./_math-tools/coverage/scan-2026-12-27.md) §§2 and 12 and the eight tool entries named in [the input inventory](work/sources.sha256), in particular [the pinning extension](./_math-tools/tools/plaquette-pinning-2026-12-25-b32.md). Its static connection problem motivated §6. The projected derivative of the actual force and its slow weighting are derived here. [TRIED.md](TRIED.md) distinguishes trials from ideas that were only shortlisted.


**CITED, continuation.** I checked the local source [2719](drafts/push/2719.md) §§2.1–2.4, (2)–(10), §3.1, §5.1 (21), §§5.3–5.4 (27)–(28), §6.1 (30), §§7.2–7.3 (33)–(36), §§10–11 (43)–(47) and §15, for the opposite-link insertion, the conditional deletion estimate, the two moving walls, the comparison spring and the open upper bound. The calculation of the older SU(2) compression in §14 is not used as a lemma. I also consulted [2746](drafts/push/2746.md) §§29–30 for its stopping point, [2753](drafts/push/2753.md) opening summary for the distinction between bare, wall and bulk coefficients, and the local [signed-packets](_math-tools/tools/signed-packets.md), [defect-localization](_math-tools/tools/defect-localization.md), [two-field-occupancy](_math-tools/tools/two-field-occupancy.md) and [pinning](_math-tools/tools/plaquette-pinning-2026-12-25-b32.md) entries. Primary source reading locations in the list above refer to the first session. The continuation used the local written calculations and local entries. It did not re-read those primary papers, rely on further outside results from the record, or undertake a historical novelty search.

**CITED, direct local reading for §§24–32.** The following are the specific transfers of results and ideas.

* [Row 2752, What to try next](drafts/push/2752.md), §§35.3–35.4, 36, 37–38, especially (137)–(140) and the Bernoulli derivative at the checkpoint. It supplied the deletion question, the tilted-law warning and the comparison with additive observations. Its fourth-moment result is not assumed. [Row 2719](drafts/push/2719.md) §6.1, (30), supplies the nested forecast geometry. [Row 2732](drafts/push/2732.md) §§4.1–4.10 supplies the comparison questions, the cross-ratio idea in §4.3 and the negative controls. The assertions that the added critical models lack a gap are known to me here only from the record, not used to prove any field estimate. I did not use a result on critical Ising exponents.
* [Row 2615, Unwinding, (K-unif) and the mass gap](record/ym4d-opus56-free/snapshots/unwind-20261224.md), by Claude Opus 5.6 and the contributors credited there. Read directly the input statements in §4.4 (I0)–(I6), Step 2 (22)–(24), §4.5 definition of shell comparison, Theorem S′, (I7)–(I8), S1(b)–S2(b), Appendix F.1 and F.2 including the five steps of the three-list proof and F.3 through Lemma F.5. I use the comparison and locality as cited hypotheses. I consulted Appendix C.4–C.5 on putting back observed links, Appendix D.1 (R1)–(R2) and Corollary C5 for the limit of an extension to extra tower tests. I did not prove that extension, verify the chain inputs against their formal sources, or use the theorem on arbitrary periodic slabs to infer a theorem with pinned sides. The underlying release and notebook are known here through 2615.
* [Push index](drafts/push/README.md) items 82–83, 85–87 and 89–95 for context. [Row 2746](drafts/push/2746.md) §§29–30 for the residual posterior term. The library entries [marginal-kernel](_math-tools/tools/marginal-kernel.md), [conditional-hoeffding](_math-tools/tools/conditional-hoeffding.md), [erased-prediction](_math-tools/tools/erased-prediction.md) and [collar-thinning](_math-tools/tools/collar-thinning.md) were inspected as leads only. I did not use the papers behind them or count the inspections as trials.

**CITED, fourth session, §§33–40.** External and local reading for this continuation follows. The earlier session lists above remain the attribution for their calculations. No source theorem about Ising correlations has been applied to Yang–Mills.

* Shuyang Xu, [A matching field scale for the Kertész line in the three-dimensional Ising model](https://zenodo.org/records/25649165/files/Kertesz_Line_in_Three_Dimensions.pdf#page=24), §6, Lemma 6.1, pp. 24–25, in particular the common submeasure and the conditional estimate on bad observations. Read pp. 24–26 directly from [the local PDF](work/25649165.pdf), via [conditional-overlap](_math-tools/tools/conditional-overlap.md). The standard-deviation calculation, weighting by the source and the stopped threshold comparison here require different arguments. The preliminary DOI fetch and API metadata request failed. The [record](https://zenodo.org/records/25649165) and direct PDF were accessible.
* Arthur Jaffe and Edward Witten, [Quantum Yang–Mills Theory](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6), §4 p. 6 including the paragraph preceding the displayed problem. Read directly this session. The original construction sources are known here through row 2615. The moving-predictor idea in the previous continuation is used through §§27–28 and [the local entry](_math-tools/tools/moving-predictors.md). Its external source, Xu on Ising magnetization, is listed above and was not reread in this session.
* Claude Opus 5.6 and contributors credited in [row 2615, Unwinding, (K-unif) and the mass gap](record/ym4d-opus56-free/snapshots/unwind-20261224.md), §4.4 Step 2 (22)–(24), §4.5 through S1–S2, Appendix F.1, F.2 and F.3 through Lemma F.4 and (F.7), read directly. The F.2 hypotheses, availability and shell comparisons remain cited inputs. The argument here uses the marginal law of a test of the original common list. No comparison on a test of its whole tower is assumed.
* Astra, [row 2752, What to try next](drafts/push/2752.md), §§37–38 especially (137) and (140), and [row 2703, A changed measurement for the centre sheet](drafts/push/2703.md), §§30–31.1 and the distinction at (131), read directly. [The push index](drafts/push/README.md) items 82–83, 95, 97–101 provided context. Its item 101 appeared during the work. No claim in that new item enters these calculations. The actual controls and the earlier reading boundaries on rows 2732 and 2744 are in §§32.2, 40 and the list above. No additional published estimate or novelty claim is used.


## Table of trials: Job 2755 | calculations on the SU(2) Wilson field

The labels describe written arguments. No kernel check. Formulas and proofs are in attack.md. The six candidate lists there are distinct from the trials here.

| Library tool or combination | Calculation | Outcome and first loss of control |
|---|---|---|
| two-field-occupancy | Pair low scalar modes with their gradients divided by the square root of their positive eigenvalues. For a unit test on link components, Bessel bounds the sum of squared overlaps by one. | **FAILED** as a count. Summing over a test space costs its dimension and the same estimate holds for transverse photons. Keep the gradient normalization. |
| defect-localization and slice-filters | Differentiate a low scalar in one direction at every member of a set of free links, no two cofacial. Bound the sum of squares of these mixed derivatives of its gradient by commuting through the full scalar generator, (1). | **PROVED** with exponential cost in derivative order and no volume factor. The choice of a distinguished member costs exactly the factor recovered by erasing that mark. Repeated derivatives on a common face would differentiate the commutator. |
| plaquette-pinning, sparse-plaquette-paths, two-slice-angles | Replace a test on a fixed axis by a small singular value of four quaternion normals. Integrate the corresponding belts under the squared gradient of an arbitrary slow mode using (1)–(4). | **PROVED** even for a root chosen by the gradient and a path chosen by the whole field. Conditional small probabilities by themselves do not justify this change of law. |
| signed-packets with the four-normal estimate | Compose actual normalized mixed force blocks between parallel links. At the first fourth vertex, retain the suffix starting at the earliest last visit among the first three, (5)–(7). | **PROVED** exponential contraction in transverse distance divided by \(1+\beta\), uniform over returns, path selection and scalar signs. Summing branches here costs their absolute weights. |
| signed-packets with all mixed Wilson blocks | Allow paths to turn between any link directions. A triangle on the same face rotates its undamped two-plane through an irrational angle almost surely. | **FAILED** for the supremum over ungrouped paths of arbitrary length. Triangles can match a line in the next plane as accurately as desired, so the supremum equals one. |
| signed-packets, last exits within a face | Pair each closed excursion with its reverse before taking norms. Only a simple path of at most three moves sets the phase, then the axes at three distinct faces force loss, (8)–(9). | **PROVED** for exact sums with fixed run data at every length. Individual products obey a weaker estimate when their length divided by distance is bounded. The cost of adding different run data must still be paid. |
| plaquette-pinning, defect-localization and two-field-occupancy | Use both signs of the actual same-direction hopping matrix at diagonal scale six. Prove coercivity on boxes with a density of good trees, then cover the powers by finite propagation and (4). | **PROVED** stretched exponential (10) through diffusive orders on slow gradients. This calculation freezes the field and uses the flat diagonal. |
| Full frozen signed sum | Evaluate the full force derivative divided by the flat diagonal at the even-torus configuration with every face negative central. Perturb along the transverse highest frequency and test the gradient of the action. | **FAILED** for general invariant inputs. A positive eigenvalue 5/3 persists above one on an open set. This probe was not restricted to low scalar frequencies. |
| Directional splitting, gauge variation on a matching | Rotate both endpoints of a link while fixing its layer. The squared commutators are paid by derivatives on fourteen other links, (13)–(16). | **PROVED** with 4/7 for round SU(2) and the adjoint Casimir divided by 14 for compact simple Lie algebras. Applies to equivariant fields with arbitrary coefficient dependence. Already 2719 (57) reports a larger compression in SU(2). |
| Directional splitting and signed-packets | Use all four diagonal blocks with the exact gauge term, then average one and two signed turns with weights 3/4 and 1/4. Bound the full signed curvature on slow gradients, the integrated response and the cost of iterating, (18)–(25). | **PROVED** including the exact evolving-field diagonal. An upper bound of order one on signed curvature and a positive frequency window do not follow. |
| Spatial cut and repeated turns | Subtract the zero source term in the localized energy. Normalize the observed slab by its compressed inverse, and factor the covariance across successive slabs, (23)–(31). | **PROVED** for arbitrary intervening bands, with global coefficients. The location of the output is fixed, the locations of the individual turns are free. |
| Signed sum in dual energy | Twist (30) in space. Use imaginary phases to bound the first variation, absorb its skew part and compare the partial sum to a shifted inverse in both endpoint energies, (32)–(35). | **PROVED** exponential error for retaining at least m signed turns between exact separators with no polynomial prefactor. The remaining transfer can still have norm near one. |
| Negative controls | Compute normalized quadratic transverse slice correlations first for Maxwell, then for one light and three heavy combinations of four fields, §11. | **PROVED** Maxwell violates the turn estimates. The shared light mode passes them, so inferring a gap from them **FAILED**. |
| two-field-occupancy, defect-localization and the opposing-link calculation of 2719 §2.2 | Differentiate the already summed corner force on the opposite link and test by a smoothed adjoint derivative. Bound both ends of the exact intervening diagonal spectrum, (37)–(44). | **PROVED** a positive reading inside a pair of actual turns through each qualifying direction on low directional energy inputs with controlled nearby deficits. Using a bare derivative without paying for the input derivative loses the second term of (43). |
| The same test under the response weight | Follow a coefficient along its own column using the directional gauge energy, then sum plaquette deficits on columns with the true Wilson deletion inequality. | **PROVED** (48)–(49) on polynomial scalar windows, with a growing threshold and an exponentially small error for bounded inputs. This does not put any positive scalar mass in those windows or bound the integrated curvature from above. |
| Saturating the defect and counting signed returns | Mask the test before resolvent smoothing and extract two tapered counts from a weighted inverse, (50)–(54). | **PROVED** the bound including zero scalar frequency. The first marks come from diagonal stays, and a curvature visit can be paid on an atypical field. |
| signed-packets with a derivative inside the pair | Split the actual inverse between two corners by the squared derivative of the summed input force. Use two copies of the coefficient space to charge the middle solve, (55)–(58). | **PROVED** that the retained covariance requires many genuine turns, repeated curvature defects or many pair readings through at least three orientations. All long terms are grouped by length and the coefficients need not be positive. |
| Shared light control and a nonlinear force control | Test the full count on the common polarization of a Gaussian spring, then add private pairs of stiff variables coupled through two trigonometric channels, (59)–(62). | **PROVED** the old control fails the pair estimate even for centered squares. **FAILED** to extract a gap from it because the nonlinear example pays for the opposite-link derivatives while the light marginal is free. |
| Column transport with both endpoints adapted | Differentiate on all interior links of a straight segment and sum the weighted divergences before taking a norm, (63)–(65). Combine this cost with the pair count in (66). | **PROVED** a second requirement on the signed covariance without exempting rare-field terms. The example (59) with identity transport fails the joint estimate in §19.3. |
| slice-filters and signed-packets on transported slow gradients | Sandwich each adjoint rotation between two one-link inverse square roots. Use the mixed derivative sum at both endpoints, then a positive trigonometric polynomial and localization of the omitted part of the inverse square root, (67)–(70). | **PROVED** exponential suppression of transported overlaps and an unsmoothed bound on any narrow interval of covariant shift angles for wall responses. The temporal zero angle alone disproves the latter for the neutral photon square. The physical energy of a singlet is not its covariant shift angle. |
| Noncommuting transport in the nonlinear control | Build two perpendicular rotations from the interacting private variables of three copies of (59) and check the column cost, simultaneous marks and arc removal in §21. | **PROVED** that these estimates can coexist with an exactly free massless marginal. **FAILED** to control the remaining neutral overlap. The comparison transport does not have Wilson's relation to the differentiated link and the face law. |
| Interacting rotations in place of an identity shift | In three copies of (59), take the rotations on two perpendicular axes from two variables of the actual interaction. Compare the spatial difference energy and test the simultaneous count using the two private derivatives at each site, §21. | **PROVED** that the gapless example can now pay (66) and (70). **FAILED** to deduce neutral contraction. The comparison rotation is chosen from the interacting variables but lacks the Wilson gauge identity. |
| Exact finite diagnostics | Check the original slot insertions against (39) on rational unit quaternions and the lifted inverse (58) against direct elimination on noncommuting rational matrices, work/check_column.py. | The first fixture failed unit normalization and was corrected. The checks in work/check_column.log passed on the stated cases only. Neither Lean file has been run. |
| Same-link field and index translation | Write the shift with the compensating gauge rotation explicitly on the Wilson variables, (71). Estimate unequal shifts and then differentiate both factors on the same temporal link, (72)–(75). | **PROVED** the exponential estimate off the common line and the angular bound in Euclidean translation windows. **FAILED** on the line that actually gives physical translation, where the two skew derivatives cancel pointwise at every separation. |
| slice-filters and a signed estimate from the remaining patches | Expand the centered Bernoulli masks of an unbiased estimator, then compare the squared mixed differences with orthogonal decompositions at each fixed exterior, (77)–(79). | **PROVED** fixed-density deletion on the same wall for sums of arbitrary functions of at most k patches each. The price grows exponentially in k and recovery at low order is open. |
| Buffered shell comparison and independent deletion | Replace each conditional channel by either a common draw or a draw requiring the outer boundary. Recompute the posterior when changing one channel and group surviving observations at each parent, (80)–(84). | **PROVED** for unrestricted functions, even under exterior reweighting, with a rare neutral Maxwell violation (85). The kept observations are larger surfaces and the survival recursion need not become small with branching. |
| Three lists of 2615 and the random substitution of 2752 | Make a hole in a complete wall by drawing its links from a local tower. Truncate only the proof density, mix masks first, and use disjoint larger cubes, (86)–(90). | **PROVED under the comparison inputs** for a growing number of fixed physical holes. Extra links in a narrow rim are read and (89) loses control for a fixed density. |
| moving-predictors and a common draw on the middle section | Tilt by information beyond a cut, use the same replacement in two samples and test only after dropping the rejected part, (94). | **PROVED under the inputs** with a local exceptional term and its posterior average. **FAILED** with every coefficient at most one because a large signed value on the exceptional set can cancel the conditional mean. |
| Backwards weights and fractional subtraction | Choose the weights from the far end and propagate actual conditional means in the other direction, (95)–(99). | **PROVED under the inputs** a stretched exponential residual with a bounded sum of the side norms. A fixed subtraction would leave growth exponential in the number of steps against a probability exponential only in block length. |
| moving-predictors, slice-filters and the changing posterior of 2752 §38 | In one block interchange missing and observing a rim after moving the conditional expectation to a common endpoint square, (101)–(106). Iterate with each previous mask empty on the right. | **PROVED under the inputs** stretched exponential decay of the additional prediction from the end section, (100). **FAILED** to get a pure exponential from (105), since the posterior exceptional probability can depend on all future masks. |
| Annular cylinder and neutral Maxwell square | Keep the two boundary components observed. Test temporal curls with an average of parallel paths and use a radial gradient with a long temporal envelope for the lower variance, (107)–(109). | **PROVED** even a bounded neutral reading of light violates the Wilson conclusion. An independent critical system on a fixed physical grid can pass, as discussed in §32. |
| Growing-width comparison and varying the ordinary side | Count coarse links in a thickened section only, then telescope the cost of dropping every additional rim over nested transverse placements, (110)–(113). | **PROVED under the inputs** for widths up to a small power of the logarithm of the length. The smooth-side bound is an average over placements for a single common terminal observable. |
| Biased masks and paired moving cuts | Sum exceptional terms over the actually revealed positions. Place paired cuts in both directions and add deleted sections successively, (114)–(115). | **PROVED under the inputs** for sparse rings and prescribed columns. Deleting a fixed area fraction in this way requires long observed sides, whose predictive value is uncontrolled. |
| Boundary of the observed region | Enlarge each revealed rim to a short indentation and cancel the exterior plaquette factors before projecting, §31.3. | **PROVED** that for endpoint measurements the separating surface suffices. Any extra side data used by the target itself must still be supplied. |
| Same-patch deletion with no order bound | Repeat one hidden sign in each group through a bounded noisy channel, then predict the product, §32. | **FAILED** for the general conditional product model. A fixed density of missing positions can destroy a nearly perfect bounded prediction. This does not settle deletion on a Wilson plane. |
| Exact finite diagnostics | Enumerate the mask and section projections in rational chains, and count the trial gradient edges independently by layers, work/check_rim.py. | The listed cases passed in work/check_rim.log. These are checks of algebra, not evidence of a field bound. work/Rim.lean is unrun. |
| conditional-overlap and moving-predictors, with a weighted conditional standard deviation | Carry the mass times the conditional standard deviation through a missing or observed ring. Use its loss to bound how much conditional second moment can move onto the rejected readings, (117)–(123). | **PROVED under §26.1** exponential decay (116) in place of the block estimate's stretched exponential. The additional gain is over observed sides and independent rings. |
| The reference draw and radial centre symmetry | Split an annular transfer at its middle, compare the two actual middle distributions by affinity, then sum the two possible orientations under both end pins, (124)–(127). | **PROVED under §26.1** exponential insensitivity in total variation to reversing one entire middle window. Summing with the full intervening field fixed would lose the common part. |
| conditional-overlap with the source square | Weight the standard deviation by the conditional second moment of the original input, and move the rejection contribution onto that same square, (128)–(133). | **PROVED under §26.1** a relative bound even for arbitrarily rare remote signals. The limited collar requires projecting the test onto the two local caps and fixed sides. The many-column error still counts columns. |
| conditional-overlap at every threshold, with a random stopping position | Test the sign of the projected excess over each threshold. Charge the smaller stopped sign mass to the loss at a middle section, and normalize the success probability using the outer cube, (134)–(139). | **PROVED under §26.1** the exact convex comparison with geometric observation lengths and no sum of errors. Even a rule allowed to inspect the whole Maxwell field fails in the annulus. Stopping affects the meaning of the reports. |
| A calibrated hole in a thick wall | Replace a central patch by the narrow rim or the outer boundary. Apply the threshold inequality one position at a time, then reveal the remaining slab links, (140)–(142). | **PROVED under §26.1** prediction at least as strong as from the old thin walls at positive hole density and fixed thickness. The mask is independent of the remote source but its joint law with the displayed field is selected. The cost of ignoring this distinction can grow with the number of holes. |
| Independent deletion from the same comparison | Evaluate a chain of masked signs with an independent inner law, a true conditional redraw and a two-sided comparison of events. Repeat each sign and take their product, (143). | **FAILED** for the general inference from those lists. An almost perfectly predicted bounded sign becomes invisible even with full information at retained sites. This model does not settle the Wilson case. |
| Centre changes in many annuli and the conditional subset expansion of 2752 | Pair the orientation choices within arms and estimate the total number of poor intervals across all selected columns by a single exponential moment. Split each remaining middle sign into a fair part and a preferred value, (144)–(145). | **PROVED under §26.1** suppression in the actual norm for arbitrary sums with cancellation under fewer than d fixed signs. A neutral measurement invariant in each window has no such cancellation. |
| Exact diagnostics for the fourth session | Enumerate the source, pins, proposal and two mask laws directly, sum the full two-arm sign chains and minimize weighted quadratics, work/check_stop.py. | The listed cases passed in work/check_stop.log only. Work on the field is on paper. work/Stop.lean has not run. |

