# Coordinate ergodicity and a nontrivial phasewise time representation

OpenAI Codex scalar worker, 15 December 2026. Conditional working construction in the isotropic pure Wilson SU(2) law under (J9.1), the local and skew-quotient comparisons in local9 and physical16, and the diagonal test (D17.4) in [scalar17](scalar17.md). This removes a vacuum-uniqueness obstruction by selecting a translation-ergodic phase of a local scaling limit. It does not prove uniqueness of the unconditioned scaling limit, identify an interacting theory or give a positive physical spectral lower edge.

Take passing couplings and sides in a sequence with L/n tending to infinity. Use any time units t tending to infinity with t/L tending to zero. Allow a countable list of uniformly bounded gauge-invariant mark families in individual fixed physical boxes of side O(t), including the unit. Require closure of the list under finite rational complex linear combinations, products, rational spacetime translations, and the signed permutations of coordinate axes. These closures remain countable. Each operation on lattice marks uses the actual geometric image in the same Wilson sample. Include only finite support operations. First obtain a raw stationary scaling law as follows.

## Rational translations without assuming spatial continuity

There is a small but useful rounding issue for arbitrary varying bounded marks. A single lattice step need not tend to zero in their raw L2 norm. Thus blindly adding rounded translations can fail in the raw law. Choose integers d_t divisible by every positive integer up to an index tending to infinity, with d_t=o(t). For example choose the largest factorial <=sqrt(t). Replace t by the largest integer multiple t' of d_t not exceeding t. Then t'/t tends to one, and for every fixed rational translation h in four dimensions t'h is an integral lattice vector eventually. All finite group identities among these shifts and signed permutations hold exactly thereafter. This does not require a spatial-continuity assumption.

After extracting a single subsequence, the joint laws of the countable bounded mark values and their group transforms converge on the product of their compact value ranges. Finite-dimensional identities of products and rational linear combinations persist, since these are closed relations and hold eventually. Equivalently keep a coordinate for each group-transformed original family and realize algebra operations as ordinary functions. The product is standard Borel, and the law is invariant under the countable group actions induced by permuting the labels. Denote its expectation by P. It is a raw Euclidean random field of countable bounded readings, using translations by rational vectors only. Let U_j(h) be the corresponding unitary translation by h in coordinate j of the raw L2 space. Every bounded function of finitely many coordinates can be approximated in raw L2 by continuous functions, and by polynomials in real and imaginary parts. The dense bounded local algebra in the proof below consists of these finite continuous cylinder functions. Such functions are also valid bounded marks before the limit, with the union of their finitely many supports in a fixed physical box. We can enlarge the countable algebra to include a uniformly dense polynomial list in each cylinder. Ordinary time reflection positivity passes to the raw state by the finite transfer, and the skew comparison transfers diagonal reflection positivity for every finite list of marks strictly on its positive side. The translations preserve the raw norm exactly.

## Equality of all coordinate invariant algebras

Let P_{i,1} denote the raw orthogonal projection onto the fixed space of U_i(1), and P_{i,Q} the projection onto the vectors fixed by U_i(h) for every rational h. Let I be the joint translation-invariant sigma algebra and P_I its conditional expectation projection in the raw L2 space.

For distinct axes i,j and fixed rational h>0, take any bounded finite cylinder reading F. It suffices to treat real F and then its parity components in the three axes transverse to j. Apply [scalar17](scalar17.md) to the fourth difference G=(I-U_j(h))^4F. In the finite-lattice proof there use s=h t', integral eventually. Although the original formulation used s>=t, the proof (D17.2)--(D17.4) only needs s/t bounded above and away from zero at each fixed h. For h<1 the constant depends also on the ratio of the support width to ht', which is fixed. The same calculation applies when a spatial coordinate j is exchanged with time, by isotropy and local9. Thus in the raw scaling law for a fixed parity component
$$
       |\langle G,U_i(a)G\rangle|\le C(F,h)(1+|a|)^{-4}
            \qquad(a\in\mathbb Z).                              \tag{P17.1}
$$
Each fixed a uses its own finite cutoff margin in the comparison, and the constant is independent of a by (D17.4). For general F, use parity decomposition with the squared triangle inequality on the **averages** below, which avoids having to estimate cross-component correlations. In particular
$$
 \left\|\frac1N\sum_{a=0}^{N-1}U_i(a)(I-U_j(h))^4 F\right\|_2^2
                \le C'(F,h)/N .
$$
For this estimate one uses at most eight components for the three transverse coordinate reflections. If F has support in an asymmetric box, enlarge that box to an integral-centered symmetric box first. In the raw space the mean ergodic theorem now implies
$$
                    P_{i,1}(I-U_j(h))^4F=0 .
$$
Translation projections commute with the other translations, and the fourth power of I-U_j(h) has exactly the same kernel as I-U_j(h) by the spectral theorem for a unitary. The bounded local algebra is dense. Hence
$$
       \operatorname{ran}P_{i,1}\subset \operatorname{ran}P_{j,Q}
                     \qquad(i\ne j).
$$
In particular for each i choose any j distinct from i and use the same inclusion with i and j interchanged. This gives invariance also under all rational shifts in axis i. Since joint translation invariance implies each unit-step invariance, the result is
$$
                P_{i,1}=P_{i,Q}=P_I\qquad(i=0,1,2,3).           \tag{P17.2}
$$
This is sharper than excluding a particular momentum atom in a selected mark. It is an equality on the entire raw local sigma algebra generated by the chosen families. It does not say P_I has rank one.

## Conditioning preserves reflection positivity

Let J be any of the four coordinate reflections or any coordinate-swap diagonal reflection of physical16. Both sign choices of a plane follow by conjugation with a coordinate sign flip. Every such reflection normalizes the rational translation group and acts isometrically on the invariant algebra. Every invariant square-integrable variable c admits L2 approximation by bounded local cylinder functions, with uniform supremum if c is bounded. Translate an approximant sufficiently far into the positive half of the plane. Its L2 error remains unchanged because c itself is invariant, and its finite support lies strictly in the positive half. Consequently every bounded invariant variable has positive-half approximants for **each** of these planes.

For a bounded real invariant c the difference c-Jc is invariant and odd under J. Applying reflection positivity to positive-time approximants to this difference and passing by L2 continuity gives
$$
                   -\|c-Jc\|_2^2=\mathbb E[J(c-Jc)(c-Jc)]\ge0 .
$$
Hence every such J acts identically on the invariant algebra. In particular all signed permutations act trivially on it, because the coordinate sign flips and swaps generate the full group. For every nonnegative bounded invariant B, approximate sqrt(B) in L2 by uniformly bounded positive-half functions B_l. For a bounded F in that positive half,
$$
  \mathbb E[B\,\overline{JF}F]
       =\lim_l\mathbb E[\overline{J(B_lF)}B_lF]\ge0 .             \tag{P17.3}
$$
The error tends to zero by Cauchy--Schwarz and the uniform bounds. We need no quasi-invariance of separately normalized finite-volume twisted ensembles for this step. The averaging and conditioning take place in the same raw limit law.

Since the underlying probability space is countably generated modulo null sets, so is its invariant subalgebra modulo null sets (use separability of its indicator metric). Choose a countable set of invariant generating variables and disintegrate over their joint values. Regular conditional probability laws P_z exist on the underlying standard Borel space. The positivity (P17.3) for every indicated plane, stationarity under all rational translations and all signed permutations hold on almost every conditional law for the chosen countable dense algebra. One checks these assertions by testing the relevant conditional expectation against all bounded invariant B. Countability makes the simultaneous exceptional set null. Reflection positivity extends to bounded finite local functions by the same approximation and L2 continuity in each conditional law. This is a conditional ergodic phase construction within the local scaling data. It does not assert any corresponding finite-volume phase selection weight or identify an infinite-volume interacting Yang--Mills state.

For each bounded cylinder F the global mean ergodic limit of the unit translations in each coordinate direction is P_I F by (P17.2). Its squared L2 difference from the phase mean, integrated over phases, tends to zero. In each phase that same mean ergodic average converges in L2(P_z) to the invariant projection of the indicated unit-coordinate translation of F. The integrands are uniformly bounded by 4||F||_infinity^2. Dominated convergence therefore shows that for almost every z the latter projection equals the constant E_z F. Apply this to a countable algebra dense in L2(P_z). Hence every such phase is ergodic even for the **unit translation in each coordinate direction** in the raw probability representation.

## Clustering in each phase

All coordinate and diagonal reflection positivities now hold within almost every phase. Consequently the diagonal proof of (D17.3) in scalar17 can be run directly in the phase on the rational translation group. No skew law comparison is needed at this point. For the monotonic axial modulus step use the discrete positive contraction semigroup in axis i constructed by reflection and translation invariance as in the next section, without taking any time-continuity limit. The reflected boundary pair of a mark of definite i-parity gives its axial covariance at rational separations beyond its width, with the parity sign and a positive contraction. Its modulus is nonincreasing. Tangential shifts are commuting unitaries in that axis's reflected space. Cauchy--Schwarz thus gives the same axial modulus bound for any tangential offsets. All local supports can be padded to rational symmetric boxes. By translation invariance and the exact rational group action all the RP statements also hold at rationally shifted planes. With a fixed phase-local bounded reading F of definite spatial parities in the directions transverse to j and G=(I-U_j(1))^4F, this gives
$$
 |\mathbb E_z[\overline{G}\tau_v G]|
       \le C(F)(1+|v|_\infty)^{-4}
$$
when i is an axis distinct from j attaining the maximum of the rational displacement v. Complex readings are allowed by using conjugation in the reflected Cauchy--Schwarz inequality. For the off-diagonal pair of distinct readings G,G' of possibly different parities one can apply reflected Cauchy--Schwarz in axis i beyond both widths. This bounds the pairing by the square root of the two axial modulus bounds at the remaining positive transfer separation. To see the geometry, center both supports at zero and pad them into a common symmetric i-interval [-d,d] of rational endpoints. Fix a positive rational buffer eta. Let V=(d+eta)e_i and denote the reflected vectors prepared by tau_V G and tau_V G' in that axis's positive-half space by g,g'. If G has parity sigma_G=+1 or -1 under the i-reflection, then for v=r e_i+v_perp with r>=2(d+eta) the exact pairing is
$$
 \langle g,T_i(r-2(d+\eta))U_\perp(v_\perp)g'\rangle_i
                 =\sigma_G \mathbb E_z[\overline G\,\tau_v G'].
$$
Here T_i is the rational positive contraction semigroup in axis i (the argument of the next section applies to axis i as to time), and U_perp is unitary by invariance and commutation with the i-reflection. There is no use of raw translation continuity. Cauchy--Schwarz in the positive form of T_i(r-2(d+eta)) bounds the modulus by the square root of the two autocorrelation moduli at r. Each follows from the same formula with G'=G or vice versa. Negative v_i follows by reversing the placement and exchanging the marks. Taking the finite parity decomposition and summing yields covariance decay for general pairs of temporally differentiated readings too; no same-sign assumption is made about cross-component correlations.

In each such phase the range of (I-U_j(1))^4 is dense in the centered raw L2 space: its orthogonal complement is the kernel of the adjoint difference to power four, precisely the constants by coordinate ergodicity and the spectral theorem. Local bounded cylinder functions are dense, and the fourth difference is bounded. Thus one can approximate any centered pair of raw readings in L2(P_z) by these differences of local bounded readings. For each possible maximizing axis i choose a fixed j distinct from it and perform the approximation once, to any prescribed precision. Cauchy--Schwarz and unitarity bound the errors uniformly in v. The displayed decay handles the approximating pair. Only four choices of axis are needed, so this proves raw clustering for arbitrary rational four-dimensional displacements with norm tending to infinity. It has no general quantitative rate, since the norms and supports of the approximants can grow without control as the approximation precision increases. The fourth-moment concentration at moving filter scales in witness15 remains unresolved.


## Positive time semigroup and the phase vacuum

For almost every z form the reflection inner product of the positive-time words,
$$
               \langle F,G\rangle_z=\mathbb E_z[\overline{JF}G],
$$
quotient null vectors, and complete. Positive rational shifts T_z(s) in time are well defined contractions. To see the contraction directly, for bounded F use reflection and time invariance to get
$$
    \|T_z(s)F\|_z^2=\langle F,T_z(2s)F\rangle_z
                       \le \|F\|_z\|T_z(2s)F\|_z .
$$
Apply the same inequality successively at 2s,4s and so on, with the uniform raw supremum bound ||T_z(2^j s)F||_z<=||F||_infinity. If ||F||_z=0 the first inequality already gives zero. Otherwise taking the iterative geometric powers proves ||T_z(s)F||_z<=||F||_z. Symmetry follows from reflection and time invariance, and positivity from T_z(s)=T_z(s/2)^2. All rational semigroup identities are exact.

There is also phasewise strong continuity, despite possible discontinuities of raw shifted marks. Each positive-time word has a fixed strictly positive buffer. For the unconditioned reflected norm at the lattice cutoff its vector is R^b v with b>=c t' and bounded norm v. For 0<=x<=1, integers j,b>=0,
$$
                         x^b(1-x^j)\le j/(b+1).
$$
As in local9 this gives continuity of the global reflected pairing at rational time zero. To pass it to a phase, the function a_z(s)=<F,T_z(s)F>_z is nonincreasing on nonnegative rational s by the positive contraction law. Thus the nonnegative gap ||F||_z^2-a_z(s) has a limit as s decreases to zero through positive rationals. Its integral is the unconditioned gap, which tends to zero by the buffer estimate. Dominated convergence gives zero limit for almost every z, simultaneously for the countable dense positive-time words. The inequality
$$
             \|T_z(s)F-F\|_z^2\le2(\|F\|_z^2-a_z(s))
$$
then gives strong continuity at zero on that span. Contractivity extends this to the completion and the positive real semigroup, with a nonnegative self-adjoint generator H_z.

Let Omega_z be the unit word. The OS projection onto its time-one fixed space has squared norm on F equal to the limit of the Cesàro reflected pairings. The raw unit-time invariants in that phase consist only of constants. Reflection also preserves the phase mean. Therefore
$$
 \left\|\mathbf1_{\{0\}}(H_z)F\right\|_z^2
   =\lim_{N\to\infty}\frac1N\sum_{j=0}^{N-1}
                      \mathbb E_z[\overline{JF}U_0(j)F]
   = |\mathbb E_z F|^2
   = |\langle\Omega_z,F\rangle_z|^2 .                           \tag{P17.4}
$$
The equality between the time-one invariant projection and the kernel of H_z uses positivity of the semigroup. Passing by density proves that its kernel is precisely the vacuum line in this phase's entire reflected word space. This is a phasewise statement; the unconditioned space can have more than one invariant direction.

If a divergent passing sequence has the nontrivial time-difference witness of [band14](band14.md) at selected scale t, include it among the countable word families, using the exact rational shifts at t'. Replacing the integer buffers 2t,6t by 2t',6t' is harmless for its reflected norm by the same contraction buffer inequality and t'/t tending to one. The supports remain strictly positive, and the witness is now an exact rational time difference. Its unconditioned squared reflected norm has a strictly positive limit. Disintegration shows that its squared norm is positive in a set of phases of positive measure. Its conditional mean is zero in every phase by stationarity. Such phases therefore have a nontrivial time representation and a one-dimensional kernel, even if t/n tends to zero and the unconditioned invariant sigma algebra is nontrivial. The same argument applies to any independently supplied bounded time-difference witness with a positive reflected limiting norm.

## Controls and what is missing

The [finite checks](phase17.py) exercise the exact rational rounding, the unitary kernel argument and an elementary phase mixture. A global fair sign gives extra invariant directions in the unconditioned state. Each phase is vacuum-only. To retain a nontrivial phase, attach independent sign readings with a positive-time Markov transfer of eigenvalues one and r in (0,1). Their nontrivial difference stays orthogonal to the invariant labels. This tests the projection inference in an elementary finite-state stationary process. The Gaussian massless continuum control in scalar17 has one vacuum direction and excitations approaching zero. It shows that no strictly positive threshold follows from (P17.4). The use of rationals and the countable raw mark family does not prove reconstruction of Euclidean rotations or spatial continuity of arbitrary cutoff-dependent readings. The whole construction and the existence of a nontrivial phase still require the passing trajectory and matching assumptions described above. It makes no claim for general gauge groups.

No fresh field samples enter these conditional projections. The norm of each ergodic average is normalized by its number N of translates. Its pairwise cost is the actual covariance row sum from (P17.1), not N independent replicas. Independent sampling would artificially delete the global invariant component and cannot justify a phase selection.

The remaining scalar gap estimate must exclude arbitrarily low **positive** energy in one nontrivial matched phase. Ergodic disintegration has removed the possible joint invariant atom, but provides no rate of phasewise convergence and cannot exclude a gapless continuum.
