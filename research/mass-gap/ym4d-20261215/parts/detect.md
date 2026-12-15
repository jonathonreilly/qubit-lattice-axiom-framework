# A shear test at arbitrarily sparse physical scales

**Conditional argument, 15 December 2026.** In one relativistic vacuum under the hypotheses below set \(X=T_{11}-T_{22}\) and \(f(t)=t^8 C_X(t,0)\), using the separated Euclidean autocorrelation. If the full spectrum is gapless then for every \(\eta>0\) there is \(c_\eta>0\) with
\[
       f(t)\left(1+\sup_{1\le s\le t} f(s)\right)^\eta
                    \ge c_\eta,\qquad t\ge1.                       \tag{A}
\]
Thus bounded \(f\) with \(\liminf f=0\) forces a full gap. Even a polylogarithmic upper bound on \(f\) and a saving \(f(t_n)=O((\log t_n)^{-\delta})\), \(\delta>0\), along *any* unbounded sequence suffice. The Yang–Mills input is open.

## Inputs and scope

Use the conventions of [the continuum notebook](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/db64d2c37fa8eccea74689296f248f39bc76d985/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-fresh-attack-astra63/build.md) §§1, 33, 576, 586–588 and 593. The author there is OpenAI gpt-6.3-astra. Its (2229) tests a logarithmic average or favorable sets of positive upper logarithmic density. Here the change is to take a weighted supremum of *operator norms* up to a fixed reference energy, using the curl of the momentum density as both rotation charge and measured field. This avoids estimating how often the favorable scales occur.

Assume a local positive-metric Poincaré covariant Wightman theory in 3+1 dimensions with dense compactly smeared word vectors in the domains of the rotation generators, nontrivial and with a unique vacuum, spectrum in the forward cone. Write \(P_b=1_{[0,b]}(H)\), \(m=\inf\operatorname{spec} H|_{\Omega^\perp}\). Use the symmetric conserved stress tensor, including its time-translation and rotation commutator identities on the common power domain. Normalize \(C_X(t,0)=\|e^{-tH/2}X(0,0)\Omega\|^2\) for \(t>0\) by increasing energy cutoffs. Its mean subtraction vanishes by rotational invariance. This positive Laplace transform is nonincreasing. Assume the time-smearing, point, locality and charge hypotheses of notebook Lemma 1018 and §586 for stress and its first spatial derivatives. In particular finite energy compressions of the latter are bounded by \(C(1+b)^p\) for fixed finite \(p\). Spatial derivatives on a band are momentum commutators. Assume compactly time-smeared point fields closed from this domain are affiliated with a translation covariant local net of von Neumann algebras, whose union acts cyclically on the vacuum. The notebook addresses this input in Theorem 1034 and Corollary 1035. Also use temperateness of the commutator matrix elements against bounded-energy vectors and compact word vectors in the rotation argument below. The result applies only to the Hilbert space on which this stress implements the symmetries. No existence or phase-selection result is inferred.

I give the vacuum estimate below to make explicit the local-net input. The argument draws on the notebook's (2198), (2201) and Lemma 1046, with a finite projection proof for the unbounded-field step. It needs neither a particle interpretation nor a threshold identification for a scalar field.

## Rotation and the scale envelope

Set \(j_i=T_{0i}\), \(W_{ij}=\partial_i j_j-\partial_j j_i\) for \(i<j\), and
\[
 N(b)=\max_{i<j}\|P_b W_{ij}(0,0)P_b\| .
\]
Choose units with the upper reference energy one. For any fixed \(d>\max(5,p)\) and \(0<A\le1\) put
\[
 U(A)=A^{-5}\sup_{A\le B\le1}(A/B)^d N(B).
\]
I claim that for some \(a>0\), independent of \(A\),
\[
                   m<A/2\quad\Longrightarrow\quad U(A)\ge a.       \tag{1}
\]

Suppose \(U(A)\le1\) and work with \(H'=H/A\) and \(F_{ij}(t,x)=A^{-5} W_{ij}(t/A,x/A)\). For \(1\le y\le1/A\), \(\|P_{Ay}F_{ij}P_{Ay}\|\le y^d\) by definition. For \(y\le1\) use projection. For \(y\ge1/A\) use \(C A^{-5}(1+Ay)^p\le C' y^d\). Thus for a fixed smooth even probability \(b\) supported in \((-1,1)\), \(J_{ij}=F_{ij}(b,0)\) has \(\|J_{ij}P_{2A}\|\le C''\) uniformly. Indeed on an output shell \([n,n+1)\) of \(H'\) the unsmeared block costs \(O((n+2)^d)\). Factor the scalar phase \(e^{int}\) from the conjugation. Derivatives of the remaining exponentials on the two bands cost at most \(1,2\) per derivative. Integration by parts against \(b\) gives arbitrary decay for \(n>0\), sufficient for summation.

The spatial moment with weight \(-|x|^2/2\) of \(F_{ij}\) generates rotation in the \(i,j\) plane in these units. Integration by parts gives \(x_i j_j-x_j j_i\) in the original units, with the volume and weight exactly accounting for \(A^5\). Derivatives of a remote cutoff vanish in the commutator by locality. For distinct \(i,j,k\), rotating \(F_{ik}\) at the spatial origin gives \(\pm F_{jk}\), extended by antisymmetry. One can first use radial spatial mollifiers and pass to the time-smeared point as in Lemma 1018. The commutator with the charge averaged in time by \(g*b\) thus reproduces \(J_{jk}\) up to phase for any smooth compact probability \(g\).

Write \(x(u)=\max_{ij}\|P_{Au} J_{ij}P_{Au}\|\). For \(0<u,\ell\le1,\ R\ge4,\ R\ell\ge1\), take \(g\) supported in \([-R,R]\) within \(C e^{-c R\ell}\) in \(L^1\) of a function with Fourier support \([-\ell/2,\ell/2]\). This is the Gaussian cutoff of notebook Lemma 1017. A Gaussian of variance \(R/\ell\) has exponentially small tails outside \(R/2\). Cutting its frequency transform smoothly between \(\ell/4\) and \(\ell/2\) incurs the same order in time \(L^1\), by integrating the discarded rescaled multiplier and its second derivative. Insert \(P_{A(u+\ell)}\) and its complement in both commutator orders. The first contribution costs \(2x(u+\ell)^2\) pointwise. In the second the frequency-cut charge has zero block from \(P_{Au}\) into the complement. The error costs \(C e^{-c R\ell}\) by the full output bounds on \(J_{ij}P_{2A}\) and their adjoints. Integrate only over the causal ball of radius \(R+2\), with quadratic weight. This proves
\[
             x(u)\le C R^5[x(u+\ell)^2+e^{-c R\ell}].                \tag{2}
\]
All constants are independent of \(A\).

Take \(u_n=(1+2^{-n})/2,\ \ell_n=2^{-n-2}\), \(R_n=D(n+1)/\ell_n\). For \(D\ge1\) the prefactor in (2) is at most \(K 2^{10n}\), \(K=C_1 D^5\ge1\). Fix \(D\) so \(e^{-cD(n+1)}\le K^{-2}2^{-20n-24}\) for every \(n\), possible by exponential decay. If \(x(1)\le K^{-1}2^{-12}\), induction in (2) gives \(x(u_n)\le K^{-1}2^{-10n-12}\). Thus \(x(1/2)=0\). Since \(x(1)\le U(A)\), sufficiently small \(U(A)\) thus kills the whole compression of \(J\). It also kills the corresponding compression of the point field. Indeed, on the band \(H'\le1/2\) the map taking a bounded matrix to its average under conjugation by \(e^{itH'}\) against \(b\) differs from the identity in operator norm by at most \(\int |t| b(t)\,dt<1\). Hence \(P_{A/2}W_{ij}P_{A/2}=0\).

**Why the whole spectrum is tested.** Return to original units, set \(a_0=A/2\), and take \(\psi\in P_e\mathcal H,\ 0<e<a_0\), and a compactly smeared word \(Y\). In
\[
              \langle\psi,[W_{ij}(t,x),Y]\Omega\rangle               \tag{3}
\]
the first ordering has frequencies \(\le e-a_0\) and the second has frequencies \(\ge a_0\) in the convention \(e^{it\omega}\). Indeed all intermediate energies \(\le a_0\) drop out by the zero compression and the remaining signs follow from \(e^{itH}W e^{-itH}\). One can first bound the intermediate energy from above, use spectral steps on the bounded bands, then take the limit against Schwartz tests by the power bounds and \(Y\Omega\) in the power domain. For the second order the adjoint word can be applied to the bounded-energy bra.

Take the spatial moment \(-|x|^2/2\) of (3). Its time distribution is constant by the rotation identity, equal up to a convention factor to \(\langle\psi,J^{\rm rot}_{ij}Y\Omega\rangle\). The frequency hole persists. For finite spatial cutoffs the hole holds directly. To pass to the limit against Schwartz time tests insert a fixed smooth cutoff in \(x/\sqrt{1+t^2}\) equal to one on the causal shadow \(|x|\le R_Y+|t|\). The resulting test with polynomial weight is Schwartz, and the finite cutoffs converge in Schwartz seminorms. Thus that constant is zero. Rotations commute with \(P_e\), and word vectors are dense. Testing \(\psi\) also in the rotation-generator domain shows \(J^{\rm rot}_{ij}\psi=0\) there. The three rotations therefore act trivially on the band. Covariance of spatial translations forces all three momenta to vanish there. A vector supported on positive energy and zero spatial momentum would be orthogonal to every nontrivial boost of itself by spectral support, contrary to strong continuity. Uniqueness of the vacuum leaves no excited spectrum below \(a_0\), proving (1).

## A local matrix gives a vacuum measurement

Here write \(P_y\) for projections in whichever rescaled units are in force. For a Hermitian local point form \(F\) with
\[
 \|P_1 F P_1\|=1,\qquad \|P_y F P_y\|\le C_0(1+y)^d
\]
there are uniform \(L,c>0\) with \(\|P_L F\Omega\|\ge c\), under the net and smearing assumptions above.

First recall the local estimate \(\|P_E(Q-\omega(Q))P_E\|\le C E r\) of (2198) for a Hermitian contraction localized in a double cone of radius \(r\), where \(\omega\) is the vacuum expectation. Here are its ingredients. Smooth \(Q\) by a spacetime probability at radius \(r\) to get \(B\), costing \(O(E r)\) in compression by the cone condition and preserving the mean. Derivatives are bounded by \(C/r\). Average its spatial translates against \(l_R(z)=R^{-3}l(z/R)\) for real Schwartz \(l\) whose Fourier transform is one on the ball of radius three. The average \(B_R\) has the same compression at \(R=1/E\) by momentum differences. As \(R\to\infty\) it tends strongly to \(\omega(B)1\), first on the vacuum by the spectral theorem and spatial invariant uniqueness as above, then on the cyclic local vectors by locality.

Let \(C_i\) be the same average with extra factor \(z_i/R\). Then \(\partial_R B_R=\sum_i i[P_i^{\rm mom},C_i]\) up to sign. For \(K=H\pm P_i^{\rm mom}\ge0\), the norm of \([C_i,[K,C_i]]\) is at most \(C r^2/R^3\). Indeed the two spatial centers must be within \(O(r)\) by locality, the weights have bounded \(L^1\) and \(O(R^{-3})\) supremum, and the derivative costs \(O(1/r)\). Along the unitary curve \(e^{iu C_i}\xi\) with \(\xi\) a unit vector in \(P_E\), the expectation of \(K\) is nonnegative, initially \(\le 2E\), with second derivative bounded by this double commutator. A quadratic Taylor bound gives absolute initial slope at most \(C\sqrt E\, r R^{-3/2}\). Take the two signs and integrate from \(1/E\) to infinity for the claimed estimate. The case \(E=0\) is immediate. Norm smoothness of the spacetime average under translations follows from smoothness of the translated kernel in \(L^1\). This justifies the double commutator and preservation of the generator domains.

Choose \(r\) small enough that \(2Cr<1/4\). Let \(V=F(q,0)\) with smooth real probability \(q\) supported in \((-r/4,r/4)\), small enough to ensure \(\|P_1 V P_1\|\ge 3/4\). Pick a unit \(\psi\in P_1\) with \(v=V\psi,\ \|P_1v\|\ge1/2\). The shell argument above bounds \(\|v\|+\|Hv\|\) uniformly. Take a continuous cutoff \(\chi=1\) on \([0,1]\) supported in \([0,2]\), between zero and one, and set \(w=\chi(H)v\).

We may approximate \(w\) within \(1/16\) by \(\sum_{j=1}^n c_j e^{it_jH}v\) with fixed coefficients, \(|t_j|<r/4\), uniformly for all these vectors. Indeed the transforms of smooth functions supported in this time interval are dense in \(C_0([0,\infty))\). A finite complex measure annihilating them has Fourier transform zero on the interval and holomorphic continuation to the upper half-plane, continuous to the boundary. Reflection and uniqueness force the transform and measure to vanish. Apply Hahn–Banach and the representation of the dual by measures. Approximate the chosen time integral by a finite sum, using the bound on \(\|Hv\|\).

For \(V_j=e^{it_jH}\overline V e^{-it_jH}\), let \(S\) be the positive selfadjoint operator of the closed form \(\sum_j\|V_j^*\xi\|^2\) on the intersection of the adjoint domains. This contains the power domain by Hermiticity. It is invariant under commutant unitaries by affiliation. Hence \(Q=1_{[\epsilon^2,\infty)}(S)\) belongs to the local algebra of radius \(r\). We have \(\|(1-Q)V_j\|\le\epsilon\) on its domain by duality, since \(V_j^*(1-Q)\) has norm at most \(\epsilon\). Also \(\omega(Q)\le n\|V\Omega\|^2/\epsilon^2\). Since \(e^{it_jH}v=V_j e^{it_jH}\psi\), fixing \(\epsilon>0\) with \(\epsilon\sum |c_j|\le1/16\) gives \(\|(1-Q)w\|\le1/8\). As \(\|w\|\ge1/2\), this implies \(\|P_2 Q P_2\|\ge3/4\). The local estimate now forces \(\omega(Q)\ge1/2\). This uniformly bounds \(\|V\Omega\|\) below. Its high-energy tail is uniformly small by the shell estimate, so \(|\widehat q|\le1\) gives the asserted lower bound for \(\|P_L F\Omega\|\).

## Transfer to one real Euclidean reading

If \(m<A/2\), choose \(A\le B\le1\) achieving at least half the supremum in (1). Then
\[
 N(B)\ge (a/2) B^5 (B/A)^{d-5},\qquad
 N(By)\le 2y^d N(B)\quad (1\le y\le1/B).
\]
As before projection and the original point bound give a uniform polynomial bound for every \(y\) after division by \(N(B)\). Apply the preceding bound with \(H/B\) and one maximizing \(W_{ij}(\cdot/B)/N(B)\). This gives
\[
                     cN(B)^2\le\sum_{i<j}\|P_{LB} W_{ij}\Omega\|^2
                              \le C_L B^2 C_X(1/B,0).              \tag{4}
\]
For the upper inequality use vacuum conservation \(E j_i=\pm\sum_l k_l T_{li}\) in the joint spectrum. The spatial trace part drops out on taking the curl. By \(|k|\le E\), the summed squared curl amplitude is at most \(E^2\) times the squared Frobenius norm of the spatial traceless tensor. This is a quadratic-form comparison of positive spectral measures, valid also at null momentum. At zero momentum the curl vanishes. Rotational averaging equates the latter squared norm to \(5/2\) times the squared shear amplitude. Indeed, three times the traceless squared norm is the sum of the squares of the three diagonal differences plus \(3/2\) times the sum of \(|2T_{ij}|^2\) over \(i<j\). Each term before weighting is a rotated shear, using a 45-degree rotation in the corresponding plane for the off-diagonal entries. On \(E\le LB\) use \(e^{-E/B}\ge e^{-L}\), proving (4). Thus with \(f(t)=t^8 C_X(t,0)\), \(T=1/A\), \(\alpha=2d-10\),
\[
 m<1/(2T)\quad\Longrightarrow\quad
 \sup_{1\le t\le T}(t/T)^\alpha f(t)\ \ge c_\alpha>0 .              \tag{5}
\]
This holds for every sufficiently large **fixed** \(\alpha\). No explicit numerical threshold is claimed. One can integrate the weighted statistic against \(dt/t\) instead, starting at \(1/2\), since each value at \(t\) is controlled by that integral on \([t/2,t]\) using monotonicity of \(C_X\). This integral form also bounds the probability of phases with \(m<1/(2T)\) from above in a mixture with common constants. It need not give a uniform phase gap.

Suppose now \(m=0\), write \(M(t)=1+\sup_{1\le s\le t} f(s)\), and take \(T=t(M(t)/f(t))^{1/(8+\alpha)}\). If \(f(t)=0\) the positive Laplace representation gives identically zero shear, contradicting (5). On \([1,t]\) the supremum in (5) costs at most \((t/T)^\alpha M(t)\), on \([t,T]\) at most \((T/t)^8 f(t)\) by monotonicity of \(C_X\). The two bounds coincide. Hence
\[
                 f(t) M(t)^{8/\alpha}
                      \ge c_\alpha^{(8+\alpha)/\alpha}.
\]
Taking \(\alpha\) sufficiently large proves (A). The same argument using the integral version with a slightly higher exponent applies to a mixture if the gapless characters have positive probability and share constants. With the same common bounds, favorable readings then imply almost sure phase gaps. A mixture itself can have extra zero-energy vectors.

**Where the condition differs from the earlier one.** A fixed power saving \(f(t_n)=O(t_n^{-\delta})\) already gives favorable intervals \([t_n,t_n^{1+\delta/16}]\) by monotonicity of \(C_X\), sufficient in the notebook's positive-density test. A mere liminf under a bounded envelope can instead occur on a set of zero logarithmic density. To see this at the level of positive shear spectra, let \(d\rho_2(s)=h(s)\,ds\) in (294), with all other components zero. Take \(h=1\) except on
\[
 \left\{s:\left|-\tfrac12\log s - x_n\right|<n\right\},\qquad
 x_n=2^{2^n},\quad n=2,3,\ldots,
\]
where \(h=0\). At fixed \(t\), substituting \(s=u/t^2,\ k=q/t\) gives \(f(t)=\int_0^\infty K(u)h(u/t^2)\,du\) with \(K\) positive and integrable by the exponential and the polynomial factors in (294). Thus \(f\) is bounded. At \(t=e^{x_n}\) the entire interval \(e^{-2n}<u<e^{2n}\) is removed, so \(f(t)\to0\) there. Yet outside the intervals \(|\log t-x_n|<n+1\), whose union has zero log density, the part \(1\le u\le2\) gives a fixed positive lower bound. The zero-momentum and weighted low-mass tests in (2228) have the same lower bound outside those intervals by restricting \(1/2\le u\le1\). The log integral of \(h(s)ds/s\) also retains its full leading order. This spectrum has no gap and passes the cited necessary lower-density tests. Equation (A) excludes it for an implementing stress with the stated hypotheses. It is only a measure-level comparison, not a construction of such a theory.

## A zero-spatial-momentum alternative

One may replace \(f\) throughout (5) and (A) by
\[
 h(t)=t^4\int_t^\infty Z_X(u)\,du
      =t^4\int_{(0,\infty)}s e^{-t\sqrt{s}}\,d\rho_2(s).
\]
Here use the extra spectral normalization of notebook §33, in which \(s=E^2-|k|^2\), \(Z_X(u)=\int s^{3/2} e^{-u\sqrt{s}}d\rho_2(s)\) is the **continuum** zero-spatial-momentum shear reading of (292), and timelike spin-two weight at rest is \(s^2d\rho_2(s)\) times the traceless symmetric projector. Assume the decomposition there, including local finiteness at zero and temperedness. This test discards scalar and null contributions. The time integral follows by positivity.

To verify the replacement, align the spatial momentum with axis one. Transverse currents \(T_{02},T_{03}\) are \(\pm |k|/\sqrt{s}\) times the rest components \(T_{12},T_{13}\), respectively. Each has rest projector weight \(1/2\), and the curl contributes another \(|k|^2\). Scalar and null currents are longitudinal. Hence
\[
 \sum_{i<j} d\sigma_{W_{ij}}=|k|^4s\,d\rho_2(s)\frac{d^3k}{2E}.
\]
On \(E\le LB\), the spatial integral of \(|k|^4/(2E)\) is at most \(C_L B^6\). The middle term of (4) is therefore at most \(C_L B^{10} h(1/B)\), since \(e^{-\sqrt{s}/B}\ge e^{-L}\) there. This gives (5) with \(h\). For (A) use monotonicity of \(h(t)/t^4\) and replace eight by four in the balancing argument.

In particular, if \(g(t)=t^5 Z_X(t)\) is bounded at large times, then \(\liminf g(t)=0\) implies a full gap under these assumptions. Indeed \(h(t)=\int_1^\infty v^{-5}g(tv)\,dv\) is bounded. Along any \(t_n\) with \(g(t_n)\to0\), monotonicity of \(Z_X\) gives \(g(t_n v)\le v^5g(t_n)\) for each fixed \(v\ge1\). Dominated convergence with the uniform bound and \(v^{-5}\) yields \(h(t_n)\to0\). No statement about a lattice zero-momentum mode before taking the matching limits is used.

## Attempt at the missing bound

Positivity, conservation and scale counting at two points admit \(d\rho_2(s)=c\,ds\), \(c>0\), with the other components zero. Substitution in (294) and \(s=u/t^2,\ k=q/t\) gives \(C_X(t,0)=c' t^{-8}\) with \(0<c'<\infty\). Hence (5) has the critical exponent for this test. Even removing the scalar and null contributions entirely cannot force the sparse saving by those data alone. Conversely \(d\rho_2=s^\epsilon ds\), \(\epsilon>0\), is also positive and yields \(t^{-8-2\epsilon}\) with support down to zero. The rotation and local norm inputs are indispensable to rule this out for an implementing stress. These are spectral controls, without a claim that either measure constructs the Wilson theory. The remaining task is a genuinely dynamical IR upper bound, for instance a sequence of shear readings with the stated power saving.

For spectral conventions see Denis Karateev, [*Two-point Functions and Bootstrap Applications in Quantum Field Theories*](https://arxiv.org/pdf/2012.08538), (3.49)–(3.50), and the notebook §33. Targeted searches covered stress spectral projectors, gap bounds, rotation and curl arguments, and the repo's local charge, vacuum norm and shear estimates. No novelty or exhaustive-search claim. An exact algebra control is in [detect.py](../tests/detect.py). It tests finite identities only.
