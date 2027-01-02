# P · FINISH 2576

**Prompt in the spirit of Jürg Fröhlich** (my wording, not a quotation)

> Start with reflection positivity in both directions. Recover the growth seen by the vacuum from the repeated, heat-smoothed insertion, then test whether changing the reflection plane or scale controls its upper spectral edge. A fixed moment estimate loses rare high amplitudes, a global operator norm can count invisible sectors, and the proposed pair comparison needs a reason the edge follows the mean. Try first to force the infimum to vanish without that comparison. Keep the witness and limit order fixed, test radiation, and identify the exact Wilson estimate that carries the proof.

**ARGUED · Question.** Keep the Clay target including nontriviality and the field-theoretic axioms. For this step, ask whether there are physical spacings and positive transverse separations, fixed through each length limit, along which the dimensionless growth tends to zero. The requested comparison asks for more uniformity and would still need E. A proof for one defining SU(2) witness would not by itself treat all compact simple groups.

**First test, criterion set before the test.** Determine whether the release bounds the actual full separated array by a finite exponential in its length, for fixed physical parameters, using one common choice through the physical limits. If so, record the dependence on spacing and count as progress only a genuine improvement at unbounded late spacings or stronger. Reject a proposed edge estimate if it would suppress a fixed large amplitude by its tiny positive weight alone, or would force dimensionless decay for scale-invariant free radiation.

**Outcome · P OPEN.** The release already pays for fixed-spacing finiteness. **PROVED here, subject to check**, the selected length root improves from the direct differentiated slab bound \(O(t^4)\) to \(o(t)\), with a square-summable bound for the suprema of \(l(t,\rho t)/t\) over successive octaves at one fixed aspect ratio. Equations (6.2), (7.1) and (8.1) compare every finite root, uniformly in length, to earlier selected pairs, the current pair, and a single pair at a controlled delay, respectively. They imply P if the pair amplitude is bounded on a late tail. Neither that boundedness nor \(\inf l=0\) is established. A gapless phase would have to obey the lower bound (8.2) even at its deepest dips. The work ends under PLAN §3 rule 3 with both attempts in §9 unsuccessful at removing the remaining loss.

## 1. What is being bounded

**CITED · Notation and scope.** Write L for the staged lane, B for L/library, PLAN for B/next-plan-2569-astra63.md, 0 for its check, E and CE for B/plan-2569-E-astra63.md and its check. N and YM denote the YangMills and YM directories in the November release's lean directory. Line numbers refer to the staged copies. PROVED denotes a paper proof here, subject to the one assigned check. No new author result below has yet been checked by another model. No owner input needed.

**CITED · Choice.** Work on the defining SU(2) instance of N/WilsonProof/PublishedLattice.lean:11–22, with a matching witness from N/WilsonProof/Construction.lean:26–103 and **any** strictly increasing period sequence, held fixed. For a single choice take the identity sequence. This subfamily suffices under the brief. The same proof applies whenever the selected hierarchy has the slab realization below. I do not identify an arbitrary abstract MatchedRun with that realization. E:17–32, checked by Claude Opus 5.6 in CE:45–54,130–140,198–209, includes this choice and supplies no dip assumption.

**CITED · Binding.** Use this construction, its matching data, its refinement, the resulting hierarchy, its selected character and its own continued stress implementing the actions on all fields. See N/PerturbativeMatching.lean:17–53, VolumeLimit.lean:9–16, Existence.lean:18–37, CorrelationHierarchy.lean:24–49,117–143, VacuumReconstruction.lean:35–149, StressTensor.lean:57–91, Wightman.lean:84–114,127–158,166–201,226–277. The law is product probability Haar weighted and normalized by
\(\exp[-\beta_{N,p}\sum_P(1-\operatorname{ReTr}(U_P)/2)]\)
on its own trajectory. Fix each finite word, take the mesh limit at fixed period, then the refined period limit. In train language take station separation to infinity next and localize at that character (E:24, by separation of characters, continuity and full support). Take derivatives at separated physical sites. Only then take the length root limit at fixed \(t,r\), then the infimum in \(r>0\), then vary \(t\). See N/WilsonLattice.lean:20–78, CutoffTrajectory.lean:30–39, FiniteVolume.lean:33–42, Phases.lean:13–48. No change of the character with scale, length or direction.

**Definitions.** Time is the last axis, denoted 0. Use \(T\) for the Minkowski stress,
\(W=\partial_2 T_{03}-\partial_3 T_{02}\), \(D=i(\partial_2T^E_{03}-\partial_3T^E_{02})\).
Take \(F_n\) with \(x_1=r,\ x_2=x_3=0\) and times \(\pm(2j-1)t,\ 1\le j\le n\). Set
\[
 c(2t)=\langle D(-t,0)D(t,0)\rangle,\quad d_n=\langle(\Theta_1F_n)F_n\rangle,\qquad
 l(t,r)=t^5\liminf_n d_n^{1/(4n)},\qquad l(t)=\inf_{r>0}l(t,r),
 \qquad y(t)=t^5\sqrt{c(2t)}.
\]
Use the stress-word space \(\mathcal K\) of PLAN:219–258, the vacuum \(\Omega\), Hamiltonian \(H\), band \(P_b=1_{[0,b]}(H)\), and the symmetric one-letter prefix \(A_t\) on that space, with \(p(t)=\|A_t\|\). Energies and lengths below use one fixed system of units. All unspecified constants may depend on the choice and units.

**PROVED · Two controls.** For an amplitude \(M>0\) present with probability \(h>0\), zero otherwise, the pair costs \(M\sqrt h\) but the length root is \(M h^{1/(4n)}\to M\). The test excludes any use of positivity and a few moments alone to discount this sector. It is no Wilson counterexample. For a positive constant spin-two density in E:26–32, the changes \(k\mapsto tk,\ s\mapsto t^2s\) give \(y^2\) a finite strictly positive constant (the integral in E:36–40). Free Maxwell has this scaling by homogeneity of the field-strength pair and Wick multiplication, with nonzero shear, see PLAN:211–217 and 0:69–77. Thus a bound allowing \(l\ge y>0\) can be consistent with radiation. Weak U(1) is a control conditional on such a radiative contribution. All bounds below include excited states, even ones with very small coupling to the vacuum. No mixing of characters. A stress acting only on one tensor factor would commute with fields in the other and would fail the implementation premise for a translating spectator.

**PROVED · Maxwell upper test.** At any fixed aspect ratio rescale to \(t=1\). Each curl is a fixed finite sum of normal-ordered bilinears in free field strengths with one derivative. The absolute contraction of any leg with a leg on another vertex is at most \(C_\rho(1+|i-j|)^{-4}\), with \(i,j\) the time-level indices. Indeed the field-strength covariance has degree \(-4\), derivatives increase the decay and distinct sites have fixed minimum separation. Each level has at most two vertices. Summing the contraction over partners of a given leg therefore costs a constant independent of the row length. Pick one remaining leg, sum over its partner, and apply the same bound recursively to the remaining legs. Each contraction removes two legs, so the number of such steps is the number of vertices. The sum over types of bilinear costs another fixed factor per vertex. Restoring the homogeneity of the curl gives \(d_n^{1/(4n)}\le C_\rho t^{-5}\). Together with the positive pair lower bound this gives bounded positive dimensionless growth. An argument forcing it to vanish from general locality and scaling would fail this test.

## 2. First test on the release

**CITED and PROVED from the cited declarations.** For this run, finiteness at fixed geometry is already available. Here is my source chain, independently of omitted checker arguments.

* N/WilsonProof/PublishedLattice.lean:11–12 defines the run by \(\mathrm{issued.runs}\). YM/Integration/WilsonGraphPaperCorrelations.lean:120–127 makes it the pre-elected publication with publicPick. N/WilsonProof/NativeSupport/ContinuumConstruction/PreElectedPublication.lean:48–52 gives exactly the hierarchy of \(F=V.\mathrm{pupil.last}\) with its reader \(V.\mathrm{pupil.P}\), at the order of the chosen sequence. N/WilsonProof/Hierarchy.lean:10–28 takes a Final, uses \(F.\alpha.\mathrm{atPoint}\), the corresponding spectator and \(F.\mathrm{sector.energy}\). See also N/WilsonProof/NativeSupport/CorrelationMatching/Construction/PhysicalHierarchy.lean:14–23.
* YM/OPE/Eye/Views.lean:26–29, Euclid/Lift.lean:56–72 and Euclid/Words.lean:93–105 identify the selected separated reads with raw expectations on the ensemble at that point, using the fixed linear representatives. YM/Spec/Closed.lean:50–52,69–78 and Phase/Mixture.lean:124–145 supply its own spread and \(F.\mathrm{phase.phase.goes}\), including its cap. Alternatively YM/EveryPhase/Pack.lean:117–132,157–206 constructs spreads and gives the uniform cap. We only need the chosen one. This is the November argument. The corresponding October input is recorded in B/cmtej-mixed-growth.md:59–93, checked by Claude Opus 5.5 in B/cmtek-checkmixedgrowth.md:14–70 (FINISH:2382,2390). The fixed-order bounds of the public PhaseSource alone would not justify it.
* YM/OS/Slabs.lean:19–31,101–121,151–162 and Space/Configurations.lean:50–51,68–70 give on a slab with both face distances and all cube separations at least \(u\in(0,1]\), for fixed degree and raw norm caps, the bound \(C^m(m/u)^{Am}\) for \(m\) letters, with \(C,A\) chosen before the word, width or positions. The operator prefixes the word, empty slabs insert heat, and adjoining slabs compose. YM/Phase/Mixture.lean:30–40 and OS/Schwinger.lean:84–87 give the expectation as a unit vacuum matrix element. Position derivatives may equivalently be taken using the grade-five Ward labels by N/StressTensor.lean:57–65 and permutation. Every label needed here has a fixed representative, with the Wick factors and linear combinations included.

Use one width \(2t\) slab with a pair at time \(t\), positions \(\pm r e_1\), labels \(-D,D\). The minus sign is conjugation under \(\Theta_1\), with no tensor or derivative index 1. Time reflection gives \(+D\). Repeat this same slab \(2n\) times and translate to the center. Its vacuum read is exactly \(d_n\), nonnegative by reflection (PLAN:258–278, checked by Claude Opus 5.6 in 0:41–51). Thus
\[
 0\le d_n\le [C^2(2/u)^{2A}]^{2n},\qquad
 l(t,r)\le C t^5(2/u)^A,\qquad u=\min(1,t,2r).                     \tag{2.1}
\]
In particular the \(m\) in the slab estimate is two, never \(4n\). Finiteness earns no credit here.

**PROVED · What differentiating the ordinary slab bound buys.** Each single stress component has a bounded prefix with padding \(s\) on \(\mathcal K\), of norm at most \(C\min(1,s)^{-A}\). Here is a proof that avoids even identifying the chamber with the Wightman space. Use (2.1) with that single continued letter in place of D and its spatial reflection on the other row, at fixed \(r=1\). Its Wick coefficient makes it self-adjoint under time reflection. The spatial sign may differ but the two labels are still fixed. For a word X in the opposite spatial half, spatial Schwarz as in PLAN:260–276 bounds the fourth power of the norm of an n-fold prefix on X by the resulting array times the squared norm of the paired end word. The latter is bounded independently of n by time contraction. For a finite sum of such words take the sum of the corresponding norm bounds. Symmetry of the prefix gives log-convex norms of its powers, hence taking nth roots removes the end cost. Density and symmetry give the stated extension. This uses just the chamber evaluation of closed words. The resulting band forms obey
\[
 \|P_b T_{\mu\nu}(0) P_b\|\le C(1+b)^A.                              \tag{2.2}
\]
Use PLAN:282–297, checked in 0:53, with the individual letter instead of the curl. Between compact-frequency stress words the imaginary gaps give \(e^{-sH}\) on both sides. Removing them on the band costs at most \(e^{2sb}\), and \(s=(1+b)^{-1}\) suffices. The argument uses a bounded prefix, with no field on unsmoothed arbitrary vectors. Spatial derivatives of band forms are commutators with bounded spatial momenta, of norm cost at most \(2b\) per derivative by the forward cone. Thus the direct unboosted estimate for \(P_b W(0)P_b\) is \(O(b)\) at zero. Below this gives \(p(t)=O(t^{-1})\) and \(l(t)=O(t^4)\). I use this stronger baseline for comparison.


## 3. A bound on the whole band

**PROVED (main estimate).** In this realization, for all sufficiently small \(b>0\),
\[
               \boxed{\ \|P_b W(0)P_b\|\le C b^4.\ }                 \tag{3.1}
\]
The direct differentiated bound above costs \(b\). A null boost alone improves that to \(b^3\). For the fourth power, use the transverse size of the region on which two translates can fail to commute. The argument is on the whole band in \(\mathcal K\). In particular it does not require that one-letter vectors span that band.

### 3.1 Justifying the locality estimate on energy bands

**PROVED.** Use real translations \(U(x)\) with waves \(e^{ipx}\), where \(px\) denotes the coordinate pairing (including the spatial sign in the momentum variable). For any fixed real stress polarization \(S\), define \(S(f)=\int f(x)S(x)\,dx\) initially as forms between bounded bands, by (2.2) and covariance. Use \(\widehat f(q)=\int e^{iqx}f(x)\,dx\), so the transfer is output minus input. In particular, spectral test multiplication on a translated operator corresponds to multiplication by \(\widehat f\) on its transfer. On bounded spectral sets these identities follow by approximating the spectral resolutions by finite steps, or by the compact-frequency word argument of PLAN:282–297. If a multiplier vanishes on a neighborhood of the differences of the two sets, the block is zero. A further smooth multiplier whose inverse transform is integrable costs at most that \(L^1\) norm by translation averaging. These facts concern bounded operators between bands. They do not presume that a kernel on two spectral variables has bounded variation.

For each fixed \(B<\infty\) there are a finite integer \(m\) and \(C_B\) such that
\[
       \|S(f)P_B\|\le C_B\sum_{j=0}^m\|\partial_0^j f\|_1.          \tag{3.2}
\]
To see this, sum over unit intervals of the output energy, using (2.2), which costs at most a fixed polynomial in the left endpoint \(k\). If \(k>2B+2\), the time transfer lies in \([k-B,k+1]\). Replace the test there by its \(m\)-th time derivative with the inverse derivative multiplier, cut off smoothly on the scale \(k\) away from zero and equal to the inverse on a neighborhood of the interval. Its one-dimensional inverse transform has \(L^1\) norm \(O(k^{-m})\) by rescaling. Take \(m>A+2\), and use the original test on the finitely many remaining intervals. This proves (3.2) with absolute norm convergence. It also identifies the operator with the ordinary smeared field on compact-frequency word vectors. In fact the latter gives the same inner products against the dense compact-frequency words, by the single-insertion identity, and belongs to \(\mathcal K\). Compact joint tests in frequency may be approximated by finite sums of product tests with the same slightly enlarged supports, using smooth cutoffs and Fourier series. Joint continuity follows by the doubled tempered vacuum word as in PLAN:243–256.

Consequently for tests of spacelike separated supports,
\[
       P_B [S(f),S(g)] P_B=0                                      \tag{3.3}
\]
as a form, with each product paired as the inner product of two once-smeared vectors, conjugating the left test. This follows from N/Wightman.lean:93–114,264–277 on compact-frequency product words and then (3.2) and density, allowing a slightly enlarged exterior band for the approximants. For arbitrary supports the form norm costs at most twice the product of the bounds (3.2). With compact transfer the operators carry each bounded band into a bounded band, so the forms are ordinary block products. These steps allow localization of the tests in position without asserting compact transfer for the localized pieces.

### 3.2 A thin transverse transfer with one sign of energy

**PROVED.** In a frame with one distinguished spatial direction write coordinates as \((x_0,x_\parallel,x_\perp)\), \(x_\perp\in\mathbb R^2\). Take \(0<\delta\le a\le a_0\) with \(a_0\) fixed. Let
\[
 f_{a,\delta}(x)=a^2\delta^2 f(a x_0,a x_\parallel,\delta x_\perp),
 \qquad Z=S(f_{a,\delta}),
\]
where \(f\) is Schwartz with smooth compact Fourier support and \(\widehat f\) supported where \(q_0\le-c<0\). Constants can be taken uniformly for any fixed finite list of these tests and polarizations. For fixed \(B>0\),
\[
 \begin{split}
 \|P_B [Z,Z^*]P_B\| &\le C_B(\delta/a)^2,\\
 \|Z P_B\| &\le C_B(\delta/a)a^{-1/2}.                             \tag{3.4}
 \end{split}
\]
The adjoint here is understood on bounded bands.

For the first inequality partition the test into smooth translates of a unit box partition of unity with bounded overlap, indexed by \(z\in\mathbb Z^4\), of uniformly bounded support diameter. By differentiating the product, the cost in (3.2) for box \(z\) is at most
\[
 h_z=C_B a^2\delta^2(1+a|z_0|)^{-M}(1+a|z_\parallel|)^{-M}
                 (1+\delta |z_\perp|)^{-M},
\]
for any fixed sufficiently large \(M\). This bound is summable uniformly, also after multiplying by \(1+a^2 z_0^2\), by comparison with integrals. It applies also to the conjugate test. For a box pair \(z,w\), (3.3) discards everything with
\(|z_\perp-w_\perp|>|z_0-w_0|+C_0\)
for a fixed support constant. Given \(z,w_0,w_\parallel\), at most \(C(1+|z_0|+|w_0|)^2\) transverse centers remain. Sum \(h_w\) over these by dropping just its transverse decay factor. Summing in \(w_0,w_\parallel\) then costs at most
\(C_B\delta^2 a^{-2}(1+a^2 z_0^2)\).
Multiply by \(h_z\) and sum. All localized products and the passage to the full form are justified by absolute convergence from (3.2). This is the two-dimensional volume gain.

For the second inequality put \(F(E)=\|ZP_E\|^2\) for \(0\le E\le B\), zero for \(E<0\). The output of \(ZP_E\) is in \(P_{E-ca}\). Thus
\[
 F(E)=\|P_E Z^* P_{E-ca}\|^2
 \le \|Z^*P_{E-ca}\|^2
 \le F(E-ca)+ C_B(\delta/a)^2 .
\]
The last step subtracts the two norm squares on the **same** vector by the commutator estimate. Iterating down past zero costs at most \(1+B/(ca)\) steps. This proves (3.4). For a positive transfer use the adjoint on a compressed block. No energy spacing or bound on the number of states has been used.

### 3.3 Applying (3.4) to a curl

**PROVED.** Let \(n=e_0+u\) with \(u\) a spatial unit vector and \(\bar n=e_0-u\). For \(0<b\le1\) take the boost \(\Lambda n=b n,\ \Lambda\bar n=b^{-1}\bar n\), identity on \(u^\perp\) in space. The tensor \(S_n=T(n,n)\) transforms at zero into \(b^2 S_n\). The boosted states have momenta \(p'=p\circ\Lambda^{-1}\) by translation covariance. In particular the original band through \(b\) goes into a fixed band through 1, and for a transfer \(q\)
\[
 q'_0=\tfrac12(b^{-1}q(n)+bq(\bar n)),\quad
 q'_\parallel=\tfrac12(b^{-1}q(n)-bq(\bar n)),\quad
 q'_\perp=q_\perp .                                                  \tag{3.5}
\]
These transformations follow from N/Wightman.lean:166–201,250–265 and VacuumReconstruction.lean:50–60, first on compact-frequency words then on the band forms by (2.2). Both states are transformed unitarily. The fixed-frame estimate already gives \(O(b^2)\) for the null stress on \(P_b\). The difference of \(S_{e_0+e_i}\) and \(S_{e_0-e_i}\) is \(4T_{0i}\), so taking the derivative before boosting gives \(O(b^3)\) for the curl. For the null-component idea see also B/plan-2524-I-astra63.md:33–56 and its check:71–89. That fixed-order calculation is not needed as an estimate here.

To gain a further power, the direction \(u\) must avoid small \(q(n)\). We can do this even for differences of momenta almost equal in energy. For any nonzero \(q\), the open set on the unit sphere with \(q(e_0+u)\ne0\) is dense. The real span of the symmetric tensors \(n\otimes n\) for these directions contains every \(e_0\otimes e_i+e_i\otimes e_0\). Indeed the span is closed in finite dimension, hence contains the omitted directions too, and taking the difference for \(u=\pm e_i\) gives the claim. Choose a finite basis from the allowed directions at each point of the compact annulus \(1/2\le |q|\le 2\) (Euclidean coordinate norm). On small neighborhoods the chosen \(q(n)\)'s have fixed signs and magnitudes bounded below. A finite subcover and smooth partition give patches with fixed real expansions for the mixed components. Shrink a common \(c>0\) if necessary. On the patch at scale \(\delta\), every direction used has \(|q(n)|\ge c\delta\).

The transfers between states through \(b\) have \(|q|\le 2\sqrt2 b\). Use a smooth dyadic partition away from zero with radii \(\delta=4b\,2^{-j}\), \(j\ge0\), on this ball. For example telescope a smooth low pass equal to one through unit radius and zero beyond radius two. Each patch of either term of the curl has the form of a multiplier
\[
                  \delta\, m(q/\delta)\quad\text{on }S_n,          \tag{3.6}
\]
with \(m\) from a fixed finite list of smooth compactly supported functions, including the appropriate linear derivative factor, scalar coefficient and cutoffs. The part at zero entails no division by a transfer. The low pass left after truncation, with its derivative factor, has inverse-transform \(L^1\) norm \(O(\delta_{\rm last})\) and tends to zero in operator norm on the band by (2.2). This also treats zero transfer with arbitrary spectral multiplicity.

Set \(a=\delta/b\le4\). By (3.5), for \(b\) sufficiently small depending only on the patches, the transformed support is in
\[
  c' a\le |q'_0|\le C a,\qquad |q'_\parallel|\le C a,\qquad
                      |q'_\perp|\le C\delta
\]
with one sign of \(q'_0\). Choose a smooth plateau equal to one on a neighborhood of this box with that sign, supported off zero time transfer in the same sign. It is a fixed cutoff in \((q'_0/a,q'_\parallel/a,q'_\perp/\delta)\). The plateau alone gives the operator of (3.4) or its adjoint, compressed to the boosted band. **Apply the remaining multiplier only after this bound.** Its inverse-transform \(L^1\) norm is at most \(C\delta\), since an invertible real linear substitution preserves that norm. In particular we never estimate a position test with the narrow width of the opposite null transfer by the spacelike box count. Band projections commute with the translation averaging. Including the tensor factor, each term thus costs at most
\[
 C b^2 \delta\,(\delta/a)a^{-1/2}
                  = C b^4\sqrt a .                                  \tag{3.7}
\]
The square roots sum geometrically. This proves (3.1), uniformly over all exterior vectors of norm one. Using only a boost along a fixed finite set of coordinate axes without a patch argument would leave transfers near a zero of \(q(n)\) unpriced.


## 4. Paying the length root

**PROVED.** If a polynomially bounded band form \(W(0)\) satisfies \(\|P_b W(0)P_b\|\le C b^\gamma\) for small \(b\), \(\gamma>0\), then \(p(s)\le C' s^{-\gamma}\) for \(s\ge1\). Indeed split the energies into \(I_j=[j/s,(j+1)/s)\), \(j\ge0\). On the block \(I_j,I_k\), \(A_s\) is bounded by
\[
  C e^{-j-k}s^{-\gamma}(1+\max(j,k))^{\gamma+D}
\]
for some fixed \(D\), by using \(b=(1+\max(j,k))/s\) and enlarging the low bound to \(Cb^\gamma(1+b)^D\). The sum over both indices converges. Equation (7) of PLAN identifies the blocks and the bounded prefix. The high-band polynomial for the curl follows from (2.2) and the single derivative. No convergence uniform in word length is needed to identify a block.

**CHECKED input** (Claude Opus 5.6, 0:80–94). PLAN:401–418,491–508,531–535 gives constants \(L_0>1,C_0<\infty,\rho>0\) for which
\[
 d_n(L_0s,\rho L_0s)^{1/(4n)}\le C_0 p(s)\quad(n\ge1).              \tag{4.1}
\]
It uses the actual simultaneous spacelike pair and then the symmetric prefix powers. We do not multiply single-letter bounds with zero time padding. The lower estimates are PLAN:219–239,260–278 and 0:37–53.

**PROVED · Change on this Wilson family.** Apply (4.1) with \(s=t/L_0\). The unboosted, boosted, and transverse commutator estimates have \(\gamma=1,3,4\), respectively. The last gives
\[
 \boxed{\quad
  0\le d_n(t,\rho t)\le (C/t^4)^{4n},\quad
  y(t)\le t^5p(t)\le l(t)\le l(t,\rho t)\le C t
       \qquad(t\ge t_0,\ n\ge1).\quad}                              \tag{4.2}
\]
Thus the bound on the actual length root improves from \(O(t^4)\) using one derivative with the slabs, through \(O(t^2)\), to \(O(t)\). Even the last estimate allows order \(t\) amplification in dimensionless units when \(y\) is small. None of the three is P.

**PROVED · Location of the missing estimate.** Write \(P^\circ=1-|\Omega\rangle\langle\Omega|\) on \(\mathcal K\). In the block matrix of \(A_t\), the vacuum diagonal is zero, the two off-diagonal blocks together have norm \(t^{-5}y(t)\), and the remaining block \(P^\circ A_tP^\circ\) costs at most \(Ct^{-4}\) by (3.1) and the sum just given. In particular this last cost is a bound on everything in the stress-word space, not an average with small vacuum weights. By PLAN:538–546, checked in 0:91–92, in a gapless case the dimensionless cost of that block would have to stay above \(s_*-y(t)\). F is now available on this family, so PLAN:510–527 and 0:89–94 make E together with P equivalent here to a gap. CE:56–71 gives no E. I next try to lower the excited-block cost itself.


## 5. Comparing a band to a vacuum measurement

**PROVED below.** In the same space \(\mathcal K\), consider a continued Hermitian curl \(F\), with common changes of spacetime units and any real scalar normalization. Use the Hamiltonian and projections in those units. If
\[
    \|P_1 F(0) P_1\|=1,\qquad
    \|P_u F(0) P_u\|\le C_*(1+u)^d\quad(u>0),                       \tag{5.1}
\]
then there are \(L_*>1,c_*>0\) depending only on \(C_*,d\) and fixed test choices such that
\[
                         \|P_{L_*}F(0)\Omega\|\ge c_* .             \tag{5.2}
\]
Here and below point vectors with an energy cutoff mean the corresponding band forms applied to \(\Omega\).

**CITED · Scope and method.** B/next-plan-2514-astra63.md:348–352,372–389 and its check:89–105 (Claude Opus 5.5, row 2515) give a comparison with extra hypotheses including affiliation of closed fields to a local net. See also B/plan-2514-repair-T-fable-check.md:212–223. I use the local averaging and short time approximation ideas. I do not assume Q there. For provenance the time-averaged inverse idea appears in L/ym4d-fresh-attack-astra63/build.md:34152–34234 and the projection approach in _astra-thread/research/mass-gap/ym4d-20261215/parts/detect.md:53–69. Neither is a premise. Here one inverse itself gives the needed contraction. I give the domain proof, including a weighted integration-by-parts estimate, and use neither a field spectral projection nor a theorem on strong commutation of closures.

### 5.1 The domain and a bounded local inverse

**PROVED.** Write \(B_0=1+H\), \(\mathcal D=\bigcap_{k\ge0}\operatorname{Dom} B_0^k\) in \(\mathcal K\), with the power norms. For \(V=F(q,0)\), a time smear at spatial zero with a real smooth compactly supported \(q\), \(V\) preserves \(\mathcal D\) continuously and is symmetric there. In fact between energy intervals \([j,j+1),[k,k+1)\) the bound is
\[
             C_{q,M}(1+j+k)^d (1+|j-k|)^{-M}                       \tag{5.3}
\]
for every fixed \(M\). Extract the phase of \(j-k\) from the time translate. The remaining left and right generators on these bands have norm at most one. Integrating by parts gives (5.3). This sums with any fixed output power and a sufficiently large input power by Cauchy–Schwarz on the input shells. The same proof applies to spacetime smears of every stress component by (2.2). It bounds spatial mollifications converging to the time-only test uniformly, and they converge on \(\mathcal D\) in every power norm by the shell bound and continuity on each pair of bands.

These extensions have ordinary locality on \(\mathcal D\). For compact spacetime smears use (3.3) for all stress components, including mixed pairs by the same proof. On bounded-band bras and kets the forms now agree with the products on \(\mathcal D\), by symmetry or formal adjunction. Approximate in all powers by bounded-band vectors. Then use the spatial mollifiers for time-only insertions whose supports have strict spacelike clearance. The dense compact real stress words on \(\Omega\) used below are the usual ones. For example, for a joint Schwartz word cut off each frequency smoothly at increasing radii. The vectors converge in all power norms by temperedness of the doubled word with powers of total momentum, and compact-frequency products agree by the band argument. Continuity in (5.3) therefore identifies finite products on \(\Omega\) with the Wightman words. Compact position tests are dense there by Schwartz approximation.

Write \(V_s=e^{isH}Ve^{-isH}\). Choose a fixed open time interval \(J\) around zero of finite length and a positive smooth weight \(g\) on it, of integral one, zero outside, flat at the ends. Take the normalized exponential of minus the reciprocal of the product of distances to the ends on \(J\). Then
\[
             |(g^\theta)^{(k)}|\le C_{\theta,k,\epsilon}
                         g^{\theta-\epsilon}
      \quad(\theta,\epsilon>0)
\]
in the interval, by differentiation and exponential decay. On \(\mathcal D\) put
\[
      S=\int g(s)V_s^2\,ds,\qquad Q=1+\lambda S,\qquad \lambda>0.
\]
All integrals here exist in each power norm on \(\mathcal D\). The operator \(Q\) is symmetric and at least 1. The following property is needed even if a positive self-adjoint extension is already known. There is a bounded positive contraction \(R\) that maps \(\mathcal D\) continuously into itself and inverts \(Q\) on \(\mathcal D\) on both sides.

Here are details. Choose \(d_1\) with \(\|V\xi\|\le C\|B_0^{d_1}\xi\|\), and an arbitrary integer \(m>d_1\). For smooth Hilbert-valued \(v\) on the closed interval let
\[
          I_j=\int_J g^{j/m}\|v^{(j)}\|^2,\qquad 0\le j\le m.
\]
Integrate by parts once for \(1\le j<m\). The endpoint terms vanish. The undifferentiated weight is the geometric mean of the two adjacent weights. Its derivative costs at most \(C_m g^{(2j-1)/(2m)}\). Hence
\[
           I_j\le\sqrt{I_{j-1}I_{j+1}}+C_m\sqrt{I_{j-1}I_j}.
\]
Consequently \(I_j\le\epsilon I_{j+1}+C_{m,\epsilon} I_{j-1}\) for any \(\epsilon>0\), by absorbing part of \(I_j\). By upward induction \(I_j\le\epsilon I_{j+1}+C'_{m,\epsilon}I_0\) for arbitrary \(\epsilon>0\), first using half the requested coefficient and then absorbing the \(I_j\) coming from the preceding index. Iterating yields \(I_j\le\epsilon I_m+C''_{m,\epsilon}I_0\) for every \(j<m\).

Apply this with \(v(s)=V e^{-isB_0}\xi\), \(\xi\in\mathcal D\). Set \(X=I_m^{1/2}\). For \(1\le k\le m\), \(|g^{(k)}|^2/g\le C_m g^{(m-k)/m}\), so
\[
 \|(g^{(k)}/\sqrt g)V_s B_0^{m-k}\xi\|_{L^2(ds)}
        \le \epsilon X+C_{m,\epsilon}\|B_0^{d_1}\xi\| .
\]
The \(k\)-fold commutator of \(B_0\) with \(S\) is \(\int i^k g^{(k)}(s)V_s^2\,ds\) by time differentiation and integration by parts. Expanding \(B_0^m S\) by the product rule, the term with no commutator contributes \(X^2\) to \({\rm Re}\langle B_0^m\xi,B_0^m S\xi\rangle\). The others in absolute value cost at most the sum of the last displayed bounds times \(X\) and their binomial coefficients. Choose \(\epsilon\) sufficiently small and absorb the mixed product. With constants allowed to depend on \(\lambda,m,V,g\), this gives
\[
 {\rm Re}\langle B_0^m\xi,B_0^m Q\xi\rangle
 \ \ge\ \|B_0^m\xi\|^2-C\|B_0^{d_1}\xi\|^2
 \ \ge\ \tfrac12\|B_0^m\xi\|^2-C'\|\xi\|^2.                         \tag{5.4}
\]
The last step uses \(d_1<m\) in the spectral theorem. Uniformity in the normalization of the field is unnecessary in (5.4).

On \(P_j\mathcal K\) solve \(P_j Q P_j\xi_j=P_j\phi\) for \(\phi\in\mathcal D\). The compression is bounded and at least 1, so \(\|\xi_j\|\le\|\phi\|\). Since \(P_j\) commutes with \(B_0\), (5.4) bounds every power norm of \(\xi_j\) by a continuous seminorm of \(\phi\), uniformly in \(j\). Then \(Q\xi_j-\phi\) is bounded in every power norm and supported above \(j\), hence tends to zero in each such norm by one more power. Apply (5.4) to differences using \(\|\xi\|\le\|Q\xi\|\) to see \(\xi_j\) is Cauchy in every power. Its limit \(R\phi\in\mathcal D\) solves \(QR\phi=\phi\). Injectivity gives the reverse identity. This proves the claimed continuity. Symmetry, positivity and contractivity of the inverse on the dense domain give the stated bounded extension.

**PROVED · Locality of this one inverse.** Any continuous endomorphism of \(\mathcal D\) commuting with \(Q\) there commutes with \(R\) there, by the inverse identities. In particular this applies to spacelike separated stress smears, and to the \(Q'\) built from a spacelike separated translate of the construction. Applying the same argument to \(Q'\) and \(R\) shows that \(R\) commutes with its spacelike separated translates as bounded operators. Localization uses the full support of the smearing plus the translation interval. This argument requires no affiliation assumption.


### 5.2 A small local test and a low energy vector

**PROVED.** For \(D_0=1-R\) supported inside a double cone \(|x_0|+|\mathbf x|<r\), we have
\[
 \|P_E(D_0-\omega(D_0))P_E\|\le C E r,\qquad
 \omega(D_0)=\langle\Omega,D_0\Omega\rangle.                         \tag{5.5}
\]
Here \(C\) is numerical. I give the argument adapted to the one inverse so that no net or cyclicity of a bounded algebra has to be imported.

Smooth its translates by a fixed real smooth spacetime probability supported in the double cone of radius \(r\), rescaled from radius one, obtaining \(D_1\). The compression changes by at most \(C E r\) by the forward cone, and the mean is unchanged. Translation derivatives are bounded in operator norm by \(C/r\) at first order, by differentiating the kernel. Take a real Schwartz \(h\) on space with transform one on the ball of radius three, and \(h_R(z)=R^{-3}h(z/R)\). In this paragraph \(R\) as a scalar subscript or radius denotes a positive length. Put \(B_R=\int h_R(z)D_1(z)\,dz\) for spatial translates. Its compression at \(R=1/E\) agrees with that of \(D_1\) by the momentum differences.

As \(R\to\infty\) this average tends strongly to \(\omega(D_0)1\). On the vacuum this follows from the spectral theorem, in every power norm since \(D_1\Omega\in\mathcal D\). Spatial momentum zero has only the vacuum. A vector there with strictly positive energy would be moved to disjoint spectral support by arbitrarily small nontrivial boosts, contradicting strong continuity. On compact stress words acting on \(\Omega\), commute the word through the average. Only a bounded region of centers can contribute to the error, by §5.1, and on this region all required norms on the vacuum are bounded by power-domain continuity and translation invariance of the power norms. Its weight tends to zero. Apply the word to the vacuum limit in the power norms. Density and uniform operator norms finish the strong limit.

Let \(C_i\) be the same average with weight \((z_i/R)h_R(z)\). Differentiation and integration by parts express \(\partial_R B_R\) as a sum of \(i[P_i^{\rm mom},C_i]\), up to sign. For \(K_\pm=H\pm P_i^{\rm mom}\ge0\),
\[
                \|[C_i,[K_\pm,C_i]]\|\le C r^2 R^{-3}.
\]
Indeed each weight has bounded \(L^1\) and supremum \(O(R^{-3})\). Two centers must be within \(O(r)\) by locality of the translates including infinitesimal displacements, and the derivative costs \(O(1/r)\). For unit \(\xi\) in \(P_E\), the nonnegative expectation of \(K_\pm\) on \(e^{iuC_i}\xi\) starts at most \(2E\) and has second derivative bounded in modulus by this same estimate. The derivatives are justified by bounded commutators, or the norm-smooth translation orbit and the exponential series on the generator domain. The quadratic Taylor upper bound must be nonnegative for both signs of \(u\), so the initial slope has modulus at most \(C\sqrt E\,r R^{-3/2}\). Subtract the two signs, sum the spatial components and integrate from \(1/E\) to infinity. Taking the supremum of absolute diagonal entries proves (5.5), with \(E=0\) immediate.

**PROVED · Using the inverse to test \(F\).** Fix \(r\) small enough that (5.5) at \(E=2\) costs at most \(1/4\). Choose \(q\) a real smooth probability supported in \((-r/4,r/4)\) so narrow that \(\|P_1 V P_1\|\ge3/4\), by conjugation on the unit band and (5.1). Use \(J=(-r/4,r/4)\). Take a unit vector \(\psi\in P_1\) with \(v=V\psi\) satisfying \(\|P_1v\|\ge1/2\). From (5.3), \(\|v\|+\|Hv\|\) has a bound uniform under (5.1). For a continuous cutoff \(0\le\chi\le1\) on \([0,\infty)\), one through 1 and zero from 2 on, set \(w=\chi(H)v\), so \(\|w\|\ge1/2\).

There exists a single \(f\in C_c^\infty(J)\) such that
\[
                  \left\|w-\int f(s)e^{isH}v\,ds\right\|\le1/16
\]
uniformly. Indeed the transforms of these tests are dense in \(C_0([0,\infty))\). A finite complex annihilating measure would have a Fourier transform vanishing on \(J\), continuous to the boundary and holomorphic in the upper half-plane. Reflection across \(J\), uniqueness and injectivity of the Fourier transform make the measure zero. Use Hahn–Banach, representation of the dual by measures and the common bound on \(\|v\|\).

For unit \(\xi\in\mathcal D\),
\(\int g(s)\|V_sR\xi\|^2ds\le1/\lambda\)
by \(QR\xi=\xi\). Pairing against \(\xi\), moving \(V_s\) by symmetry since \(e^{isH}v=V_s e^{isH}\psi\), and using Schwarz yields
\[
       \left\|R\int f(s)e^{isH}v\,ds\right\|
                 \le \lambda^{-1/2}\|f/\sqrt g\|_2 .
\]
Choose fixed \(\lambda\) so this is at most \(1/16\). Then \(\|Rw\|\le1/8\), hence on the normalized \(w\) the expectation of \(D_0\) is at least \(3/4\). By (5.5) its vacuum expectation is at least \(1/2\). On the other hand
\[
                  \omega(D_0)\le\lambda\langle\Omega,S\Omega\rangle
                                 =\lambda\|V\Omega\|^2 .
\]
For the inequality use \(\lambda S-(1-R)=(Q-1)R(Q-1)\) on \(\mathcal D\). This gives a uniform lower bound on \(\|V\Omega\|\). The high-energy tail is uniformly small for large fixed \(L_*\) by (5.3), and \(|\widehat q|\le1\) gives (5.2). All uniform choices here precede the band scale at which the lemma is applied.


## 6. A measured upper bound at all spacings

**PROVED.** Put \(N(b)=\|P_b W(0)P_b\|\), \(w(b)=\|P_bW(0)\Omega\|\), and \(Y(t)=\sqrt{c(2t)}=t^{-5}y(t)\) (here \(Y\) denotes a square root). Pick any \(d\) greater than 5 and the high-energy polynomial exponent for \(N\). For \(a>0\) set
\[
             M_d(a)=\sup_{b\ge a}(a/b)^d N(b).
\]
This is finite by (2.2). If nonzero, choose \(b\ge a\) giving at least half that supremum. With energy in units of \(b\) and the field \(F(x)=W(x/b)/N(b)\), we have (5.1) with \(C_*=2\), by compression for \(u\le1\) and the defining supremum for \(u\ge1\). In particular the large-energy polynomial constant does not enter (5.1). Therefore
\[
 N(a)\le M_d(a)\le C_d\sup_{b\ge a}(a/b)^d w(L_d b) .               \tag{6.1}
\]
This holds trivially also in the zero case. No single-scale assertion about the maximizer was made.

For \(s>0\), apply the energy interval sum of §4, using
\(N((1+\max(j,k))/s)\le(1+\max(j,k))^d M_d(1/s)\).
It gives \(p(s)\le C_d M_d(1/s)\). Take \(s=t/L_0\) in (4.1). The spectral theorem gives \(w(L_d b)\le e^{L_d}Y(1/b)\). With \(v=1/b\) we obtain
\[
 t^5 d_n(t,\rho t)^{1/(4n)}
       \le C_d\sup_{0<v\le t/L_0}(v/t)^{d-5} y(v)
             \qquad(n\ge1,\ t>0).                                  \tag{6.2}
\]
The supremum as \(v\downarrow0\) is finite. For example the band polynomial and the exponential vacuum weight show \(Y(v)=O(v^{-p})\) there, with \(p<d\) a polynomial exponent for \(N\). At late times, for **any** \(D>0\) we can increase \(d\) as needed, yielding for \(t\ge t_*>0\)
\[
 \boxed{\quad y(t)\le l(t)\le l(t,\rho t)\le
 C_{D,t_*}\left[(t_*/t)^D+
             \sup_{t_*\le v\le t}(v/t)^D y(v)\right].\quad}          \tag{6.3}
\]
In particular, the whole array inherits any fixed polynomial upper bound on the pair amplitude with the same power, including negative powers when \(D\) is chosen sufficiently large. The constants are not claimed uniform as \(D\to\infty\).

**PROVED · An actual summable improvement.** Let \(t_j=2^jt_*\) and
\[
 z_j=\sup_{[t_j,t_{j+1}]}(y(t)/t)^2,\qquad
 b_j=\sup_{[t_j,t_{j+1}]}(l(t,\rho t)/t)^2.
\]
By E:46–87,108–114, checked by Claude Opus 5.6 in CE:130–142, \(\sum_{j\ge0}z_j<\infty\) on this choice, with tail from \(j=k\) bounded by \(C[B(t_{k-1})-B(\infty)]\) in E's notation. Use (6.3), \(D>0,\ \theta=2^{-2(D+1)}\). For \(t\) in octave \(j\) and \(v\) in octave \(i\le j\), the extra \(v/t\) from dividing by \(t\) changes the weight to \((v/t)^{D+1}\). Bounding a maximum of nonnegative squares by a sum gives
\[
 b_j\le C\left[\theta^j+\sum_{i=0}^j\theta^{j-i} z_i\right],
 \qquad
 \sum_{j\ge k} b_j\le C'\left[
 \theta^k+\sum_{i<k,\ i\ge0}\theta^{k-i}z_i+B(t_{k-1})-B(\infty)\right].
                                                                         \tag{6.4}
\]
Here the constants may include the reference units. In fact the same inequalities hold with the supremum over finite \(n\) of the left side of (6.2) in place of \(l(t,\rho t)\). In particular
\[
             \sum_{j\ge0} b_j<\infty,\qquad
                   l(t)\le l(t,\rho t)=o(t).                       \tag{6.5}
\]
For every \(1\le h\le n\) there are \(h\) consecutive octaves within \([t_n,t_{2n}]\) on which the supremum of \(l(t,\rho t)/t\) is \(o(\sqrt{h/n})\). Split into \(\lfloor n/h\rfloor\) disjoint runs and take the smallest sum, using the vanishing tail. In particular the **length root** is \(o(t/\sqrt{\log(t/t_*)})\) in dimensionless units throughout at least one whole octave there. These estimates control every sector retained by the length limit. They are stronger than (4.2) and have no assumption that \(y\) has a dip. Conversely \(y\le l\) prevents improvement of this weighted summability to a stronger weight without improving the corresponding pair information.


## 7. Suppression by the pair at the requested spacing

**PROVED.** Here is a stronger use of the inverse. Constants below are independent of scale. Fix \(d\) as in §6 and choose \(C_1\) sufficiently large. Put
\[
       M(t)=C_1\sup_{0<v\le t}(v/t)^{d-5}y(v).
\]
Then, on the same witness,
\[
 \boxed{\quad l(t,\rho t)\le C M(t)
       \exp\{-c[\log(M(t)/y(t))]^{1/3}\} .\quad}                     \tag{7.1}
\]
This estimate holds also for the supremum of the finite roots in (6.2). The ratio in (7.1) is dimensionless. If \(y(t)=0\) at any positive time, spectral positivity kills the vacuum measure at all times and (6.1) gives zero throughout. Otherwise \(y>0\). The gain in (7.1) beats every fixed inverse power of the logarithm of the ratio. It does not remove \(M(t)\).

**Normalization.** Use \(H'=tH\), lengths in units of \(t\), and
\(F(x)=t^5 W(tx)/M(t)\). In this section alone omit primes on the scaled generators and band projections. By (6.1), \(t^5 M_d(1/t)\le M(t)\), on taking \(C_1\) large enough. Consequently
\[
  \|P_u F(0)P_u\|\le(1+u)^d,\qquad
  \|e^{-H}F(0)\Omega\|= e^{-\Lambda},\qquad
                 \Lambda=\log(M(t)/y(t)).                           \tag{7.2}
\]
The proof uses just these inequalities and the locality already established. Bounded \(\Lambda\) is covered by §6. Take \(\Lambda\) sufficiently large, put \(k=\Lambda^{1/3}\), and take \(r=\varepsilon/k\) with \(\varepsilon>0\) fixed sufficiently small for (5.5) on \(P_k\) to cost at most \(1/16\).

### 7.1 A short real-time test

**PROVED.** Choose a real smooth probability \(q\) supported in \((-r/4,r/4)\) such that for \(V=F(q,0)\)
\[
              \|VP_k\|\le C(1+\Lambda)^p,\qquad
              \|V\Omega\|\le C e^{-c r\Lambda}.                     \tag{7.3}
\]
Here \(p\) is a finite constant. To construct it, take \(m=\lfloor r\Lambda\rfloor\) identical convolutions (i.e. the law of a sum of \(m\) variables) of a fixed smooth probability supported in \((-1/8,1/8)\) scaled to width \(1/\Lambda\). At \(|\omega|\ge\Lambda/2\) the transform of each factor has modulus bounded by a fixed number below one, by strictness of the triangle inequality and decay at infinity. Keep one factor for rapid decay in \(|\omega|/\Lambda\). The polynomial band bound and summation over unit shells now give the exponential tail in the vacuum norm, absorbing all polynomial losses into the exponent. Up to \(\Lambda/2\) the norm costs at most \(e^{-\Lambda/2}\) by (7.2). For the first inequality each fixed time derivative has \(L^1\) cost at most the corresponding power of \(\Lambda\) times a constant, by differentiating one factor. In (5.3) sum the input shells through \(k\) and all output shells with a fixed derivative order larger than \(d+2\). This gives (7.3).

Use the inverse \(R\) of §5 with this \(V\), \(g\) a scaled copy of a fixed weight supported on \([-r/4,r/4]\), and
\(\lambda=\exp(c_2 r\Lambda)\) with \(c_2>0\) sufficiently small. Its vacuum cost for \(1-R\) is at most \(\lambda\|V\Omega\|^2\le1/16\) at large \(\Lambda\). Equation (5.5) implies
\[
        \|(1-R)P_k\|\le 1/2                                        \tag{7.4}
\]
by \(0\le(1-R)^2\le1-R\). The inverse argument is applied at each finite \(\Lambda\). There is no need to bound (5.4) uniformly as \(\lambda\) grows.

### 7.2 A one-sided analytic estimate

**PROVED.** Let \(\psi\) be any unit vector through energy \(k\), \(v=V\psi\), and \(\xi\in\mathcal D\) a unit vector. For \({\rm Im}\,z\ge0\), put
\(f(z)=\langle\xi,R e^{izH}v\rangle\)
with the inner product linear on the right. It is bounded by \(A=C(1+\Lambda)^p\), taken at least one, continuous up to the boundary and holomorphic inside. Yet
\[
             \int g(x)|f(x)|^2dx
               \le\int g(x)\|V_xR\xi\|^2dx\le\lambda^{-1}.
\]
In fact \(e^{ixH}v=V_x e^{ixH}\psi\). Thus on \(I=[-r/8,r/8]\) the unweighted mean square is at most \(C/\lambda\).

Fix \(a=1/L_0>0\) as in (4.1). The Poisson measure at \(ia\) of \(I\) is at least \(c_a r\), with conditional density there bounded by \(C_a/|I|\). Taking the logarithmic mean therefore gives
\[
            |f(ia)|\le A e^{-c_a' r^2\Lambda}
                 \le C e^{-c_3 k}.                                  \tag{7.5}
\]
For detail, map the disk to the upper half-plane with center going to \(ia\). Apply the subharmonic mean inequality to \(\log(|f|^2+\delta)\) on concentric circles. For fixed \(\delta>0\) pass to the boundary by bounded convergence, ignoring the single point mapping to infinity. Use concavity of the logarithm on the conditional mean over \(I\), and the bound \(A^2+\delta\) elsewhere, then let \(\delta\downarrow0\). The resulting upper bound on \(\log |f(ia)|\) is \(\log A\) minus at least a constant times \(r\log\lambda\) for large \(\Lambda\). Finally \(r^2\Lambda=\varepsilon^2 k\). This proves (7.5) uniformly in \(\xi,\psi\).

Set \(z_0=e^{-aH}v\). Its high part above \(k\) has norm at most \(Ae^{-ak}\). By density and (7.5), \(\|Rz_0\|\le C e^{-c_3 k}\). Split \((1-R)z_0\) at energy \(k\) on the input and apply (7.4). Absorbing \(\|z_0\|/2\) proves
\[
                         \|e^{-aH}V P_k\|\le C e^{-c_4 k}.          \tag{7.6}
\]
Thus for a sufficiently small fixed \(0<\beta<1\) the compression of \(V\) through \(\beta k\) has norm at most \(C e^{-c_4 k/2}\), by removing the one heat factor on that band. There the time average differs from the unsmeared compression by at most \(2\beta k(r/4)\) times the norm of the latter, by differentiating conjugation. This factor is below \(1/2\) by the choice of constants. Hence the same exponential estimate, up to a constant, holds for \(P_{\beta k} F(0)P_{\beta k}\). In \(e^{-aH}F(0)e^{-aH}\), the other blocks have at least one end above \(\beta k\) and cost at most \(C e^{-c_5 k}\) together by the polynomial in (7.2) and the unit shell sum. Restoring units in (4.1) proves (7.1).

**PROVED · Scope.** This is suppression of the length root relative to a measured earlier maximum. It is a same-spacing small-\(y\) bound whenever \(M\) stays bounded. For instance if \(y\) is bounded on a late tail, \(M\) is bounded there and (7.1) gives the requested uniform implication. In that case even the power version of P follows. If \(y\) stays away from zero use boundedness. Otherwise (7.1) gives \(\inf l=0\), and PLAN (1), (23) give a gap and then the power version, with F from §2. No boundedness assumption on \(y\) was used in (7.1). The case of growing earlier maxima requires a further argument.


## 8. Propagating a single measurement to every sufficiently late row

**PROVED.** The loss of using a later spacing can be quantified substantially better than taking repeated applications of (6.3). For constants independent of \(t,T,n\), with \(M\) as above, one has
\[
 \boxed{\quad
  T^5 d_n(T,\rho T)^{1/(4n)}
       \le C (T/t)^5 y(t)\quad\text{if}\quad
  \log(T/t)\ge C'\sqrt{1+\log(M(t)/y(t))} .\quad}                    \tag{8.1}
\]
The simultaneous use of *all* heat heights in the proof is important. For instance, in a gapless phase this implies, for all \(t\ge t_*>0\),
\[
 y(t)\ \ge\ c\exp\{-C\sqrt{1+\log^+ M(t)}\}
       \ \ge\ c'\exp\{-C'\sqrt{1+\log(t/t_*)}\}.                    \tag{8.2}
\]
This is a restriction on actual dips under the gapless alternative. It does not assert that a dip of the excluded size occurs.

### 8.1 One field for the iteration

**PROVED.** Work in the units of §7 but use \(F=t^5 W(t\,\cdot)\) **without** dividing by \(M=M(t)\). Write \(y=y(t)>0\), \(A=1+\log(M/y)\ge1\). Thus the band bound is \(M(1+u)^d\) and \(\|e^{-H} F(0)\Omega\|=y\). Choose a real smooth probability \(q\) given by cutting off a fixed Gaussian on the time axis with a nonnegative smooth cutoff one through \(|x|\le K\sqrt A/2\), zero from \(K\sqrt A\), and normalizing. Here \(K\) is fixed large, and \(r_0=K\sqrt A\). The time smear \(V=F(q,0)\) satisfies
\[
  \|VP_1\|\le C M,\quad \|V\Omega\|\le C_v y,\qquad
                \int |x| q(x)dx\le C .                              \tag{8.3}
\]
Indeed all fixed derivative \(L^1\) norms are uniformly bounded, and the difference from the full normalized Gaussian costs \(C_j e^{-2A}\) in each of the finitely many such norms needed in (5.3), by choosing \(K\) large. The Gaussian transform on positive energy is bounded by \(C e^{-E}\), and \(M e^{-2A}\le y\). This proves (8.3). All locality arguments use the compact test.

For every \(r\ge4 r_0\), use the inverse \(R_r\) of §5 for this same \(V\) with weight supported in \([-r/4,r/4]\) as in §7. Take \(\lambda=c_0/y^2\) with fixed small \(c_0>0\). Thus \(\omega(1-R_r)\le1/32\), and
\[
 \|(1-R_r)P_{h_0/r}\|\le 1/4,\qquad
 \frac1r\int_{-r/8}^{r/8}
   |\langle\xi,R_r e^{ixH} V\psi\rangle|^2\,dx\le C y^2                \tag{8.4}
\]
for a numerical \(h_0>0\) small enough, and any unit \(\xi,\psi\) with \(\psi\in P_1\). Use (5.5), and the same Schwarz estimate as in §7.2 with density for \(\xi\).

Write
\[
     G(s)=\|e^{-sH}VP_1\|,\qquad Z(s)=\log^+(G(s)/y).
\]
Use zero for the positive log at zero. Both are nonincreasing and \(0\le Z(0)\le C A\). The task is to bound the heat height at which \(Z\) is bounded by a numerical constant. Constants may depend on \(d\).

### 8.2 An analytic disk to keep the cost of earlier heights

**PROVED.** For \(s\ge r\ge4 r_0\), put
\[
     J(s)=\int_0^1 [Z(su)-Z(s)]\,u^{-1/2}\,du.
\]
If \(Z(s)>0\) and \(\|R_r e^{-sH}V P_1\|\ge G(s)/2\), then
\[
                    (r/s) Z(s)\le C [1+J(s)].                       \tag{8.5}
\]
In contrast to the real-axis estimate in §7, most of this analytic boundary sees **positive** heights, so only recent changes of size incur full cost.

To prove it take unit vectors giving scalar modulus at least \(G(s)/3\) at \(is\) in the bounded holomorphic function \(f(z)=\langle\xi,R_r e^{izH}V\psi\rangle\) with \(\psi\in P_1\). Choose \(\mu=c_1 r/s\) for a small absolute \(c_1>0\), and on \(-\pi\le\theta\le\pi\) set
\[
    h(\theta)=s c_\mu (|\theta|-\mu)_+^2,
       \qquad \frac1{2\pi}\int h=s .
\]
For \(\mu\le1/4\) the constants \(c_\mu\) are bounded above and below by positive absolute constants. Use the analytic map
\[
       \Phi(z)=\frac{i}{2\pi}\int_{-\pi}^{\pi}
           \frac{e^{iu}+z}{e^{iu}-z}\,h(u)\,du
               \qquad(|z|<1).
\]
Its imaginary part is the positive Poisson integral of \(h\), and \(\Phi(0)=is\). The boundary values are continuous, for example by absolute summability of the Fourier coefficients from piecewise integration by parts twice (the periodic first derivative has bounded variation). On \(|\theta|<\mu\) the boundary is real. Its coordinate \(x(\theta)\) is the integral of \(\cot((u-\theta)/2)h(u)/(2\pi)\), zero at \(\theta=0\) by evenness. Its derivative there and throughout the open arc is the integral of \(\tfrac12\csc^2((u-\theta)/2)h(u)/(2\pi)\). Consequently
\[
                         s/2\le x'(\theta)\le C s .
\]
For the upper bound, \(|u-\theta|\ge |u|-\mu\) on the support, and \(|u-\theta|\le\pi+1/4\), so the quadratic zero pays the singularity. Fix \(c_1\) so the image lies within \([-r/8,r/8]\).

The mean of \(\log|f\circ\Phi|\) on this arc is at most \(\log(C y)\), by (8.4), the derivative bounds and Jensen's inequality. On the remaining arc its pointwise upper bound is \(\log y+Z(h(\theta))\). Use the subharmonic mean inequality at the center, with the regularization of §7.2. Subtract \(\log y+Z(s)\). The real arc costs at most \(-(\mu/\pi)Z(s)+C\), while the positive excess on the rest is at most \(C J(s)\) by the substitution \(u=h(\theta)/s\) on each side up through height \(s\). Higher heights contribute no positive excess. The center is at least \(-\log 3\) after subtraction, proving (8.5).

### 8.3 Summing the changes

**PROVED.** Write \(Z_j=Z(2^j)\) for \(j\ge0\), \(Z_{-1}=Z(0)\) in this paragraph (the zero-height reading), \(d_j=Z_j-Z_{j+1}\) for \(j\ge-1\), and \(q_*=2^{-1/2}\). Define
\[
    D_j=\sum_{i=-1}^{j-1}q_*^{j-1-i}d_i,\qquad S_j=Z_j+D_j .
\]
Thus \(D_j\ge d_{j-1}\), \(D_{j+1}=q_*D_j+d_j\), and
\[
                   S_j-S_{j+1}=(1-q_*)D_j.                          \tag{8.6}
\]
In particular \(0\le S_j\le S_0=Z(0)\le C A\). Also \(J(2^j)\le 2D_j\). Indeed for each increment \(d_i\) it suffices to include \(u\le2^{i+1-j}\), with \(u\le2^{-j}\) for \(d_{-1}\), by monotonicity. Integrate the weight there.

Let \(s=2^j\ge C_2 A^{3/2}\) with \(j\ge1\). Take
\[
                 r=\frac{c_3 s}{1+d_{j-1}} .
\]
Choose \(c_3\le1\) small in terms of \(h_0\), then \(C_2\) large so \(r\ge4r_0\) always. If \(Z_j>0\), then \(G(s/2)=G(s)e^{d_{j-1}}\). The part of \(e^{-sH}V P_1\) above \(h_0/r\) has norm at most
\[
          e^{-s h_0/(2r)}G(s/2)\le G(s)/4 .
\]
By (8.4) the cost of \(1-R_r\) on the low part is at most \(G(s)/4\). Hence (8.5) applies. We have proved
\[
                Z_j\le C(1+d_{j-1})(1+D_j)\le C(1+D_j)^2
\]
also when \(Z_j=0\). Thus while \(S_j\) is above a fixed constant we have \(D_j\ge c\sqrt{S_j}\). Equation (8.6) forces \(\sqrt{S_j}-\sqrt{S_{j+1}}\ge c'>0\) on every such step, by dividing by the sum of square roots. After at most \(C\sqrt A\) more steps \(S_j\) is bounded. The initial wait in the index for \(2^j\ge C_2 A^{3/2}\) is \(O(1+\log A)\), absorbed in \(C'\sqrt A\). Monotonicity between samples yields
\[
                         G(s)\le C y\quad
                 (s\ge\exp(C'\sqrt A)).                             \tag{8.7}
\]

### 8.4 Return to the rows

**PROVED.** With \(s=T/(L_0t)\) in (8.7), the part of \(e^{-sH}V e^{-sH}\) on both ends through a small fixed energy \(e>0\) costs at most \(C y\). On this block the time average acts on the already damped compression by averaging conjugations. It differs from the identity by norm at most \(2e\int |x|q(x)dx<1/2\) for a fixed small \(e\). Thus the corresponding damped \(F\) block also costs at most \(C y\). All other blocks together cost \(C M e^{-s e/2}\) by (7.2) in the new normalization and the shell sum. Increase the constant in the starting height so this is at most \(C y\) for all \(A\ge1\). Equation (4.1) gives (8.1) after restoring units. Notice that the factor \(T/t\) is chosen once for **all** lengths.

In a gapless case the checked (1) gives \(l(T,\rho T)\ge\kappa\) for every \(T\). Choose equality in the logarithmic condition of (8.1). Then
\(\log^+(1/y)\le C+C'\sqrt{1+\log^+ M+\log^+(1/y)}\).
Absorb the square root of the last term into the left hand side to obtain the first inequality of (8.2). The second follows from \(M(t)\le C_{t_*}(1+t/t_*)\) by (6.3)'s small-time polynomial argument and (4.2) on late \(y\). In particular, if a sequence has
\[
          \frac{\log^+(1/y(t))}{\sqrt{1+\log^+M(t)}}\longrightarrow\infty,
                                                                         \tag{8.8}
\]
then \(\inf l=0\) directly by (8.1), hence a gap and P. This includes any power dip in \(t\), and much slower losses. Condition (8.8) is **not** established by E's checked estimates. The actual result is the upper bound (8.1), not just a criterion.


## 9. The remaining comparison

**ARGUED · Two tests after exploiting the paid bounds.** First try to close the estimate by applying the bounds at *every* earlier and later spacing, retaining the full positive spin-two momentum kernel. This would fail as an inference from the resulting scalar bounds if those bounds allow arbitrarily late shallow dips together with a positive floor for the row. Second, use the microscopic conditional law in each marked slab. A bound has to survive both the mesh limit and the root. I will test the cost of the parts of the conditional response that disappear on projecting to one cut, including their repeated action. The two tests concern the same missing sector.


### 9.1 Can the earlier measurements be eliminated by spectral shape?

**PROVED at the scalar scope only.** Here is the scale calculation. Use E:26–32,54–64 and put
\[
 h(z)=z^2\sqrt{I(z^2)/3},\qquad
 I(x)=2\pi\int_{\sqrt x}^\infty(q^2-x)^{5/2}e^{-2q}\,dq .
\]
A mass \(1/u\) with weight \(1/u\) in \(\rho\) at \(s=u^{-2}\) contributes \(u^{1/2} h(t/u)\) to \(y\) in quadrature. For \(z\le1\), \(h(z)\) is between positive constants times \(z^2\), by bounding \(I\) above at zero and below at one. For \(z\ge1\) it is bounded above by \(C e^{-c z}\) by integrating \(q^5e^{-2q}\) over the tail.

Choose \(u_1\) large and
\[
           u_{j+1}=u_j^{4/3}(\log u_j)^2 .
\]
Use all these positive atoms and add \(ds\) above \(s=1\) for the short-distance scale. Total weight below one is finite and growth polynomial. Write \(y\) temporarily for this formal reading. On \([u_j,u_{j+1}]\), the next term alone is at least
\[
                   c(t/u_j)^2/(\log u_j)^3
\]
since \(u_{j+1}^{3/2}=u_j^2(\log u_j)^3\). At \(t=K u_j\log u_j\) for a sufficiently large fixed \(K\), it is \(O(1/\log u_j)\), and later terms together cost the same order or less, by the geometric bound on \(\sum_{i>j}u_i^{-3/2}\). The earlier terms through \(j\) cost at most \(C\sqrt{u_j} e^{-cK\log u_j}\) by summing \(\sqrt{u_i}\) and using the tail bound. The high continuum is exponentially small. Thus there are arbitrarily late dips to zero. On the other hand \(y(u_j)\ge c\sqrt{u_j}\).

To test all the scales together take a formal row size \(l_{\rm test}=(1+y^2)^{1/2}\). Its square divided by \(t^{10}\) is a positive Laplace transform too, since \(t^{-10}\) is one. It has the required gapless lower floor. It is consistent with (6.2) as an inequality on the root, for each fixed discount exponent, and with (7.1) and (8.1) for suitable constants. Here are the details.

* The part \(y(t)\) is controlled in (6.2) by \(v=t/L_0\) and monotonicity of \(y(t)/t^5\). It is controlled in (7.1) because \(x\exp(-c(\log x)^{1/3})\) is bounded below for \(x\ge1\), taking \(x=M/y\). It is controlled in (8.1) again by monotonicity.
* Where \(y(t)\ge1\) this suffices. Where \(y(t)<1\) in a late interval, \(t/u_j\le C(\log u_j)^{3/2}\). Taking \(v=u_j/L_0\) in (6.2) or \(v=u_j\) in \(M(t)\) gives at least \(c\sqrt{u_j}/(C\log u_j)^{C_d}\). Also \(y(t)\ge c/(\log u_j)^3\) there. The upper bound \(M(t)\le C(1+t)\) follows directly from finite weight below one, boundedness of \(z I(z)\), and the high continuum. Hence the exponential discount in (7.1) still leaves a diverging upper allowance. The required \(T/t\) in (8.1) is at least \(\exp(c\sqrt{\log u_j})\) there, enough to pay for the constant. The short-time and remaining compact ranges cause no problem by continuity, positivity and the high continuum at zero.
* Even (6.1) permits the corresponding scalar size \(N_{\rm test}(b)=\max(w(b),b^5)\). In the curl integral restricted to energy \(\le 2/v\), a mass \(1/u\le1/v\) gives \(v^5 w(2/v)\ge c v^2 u^{-3/2}\) by integrating over \(1/(2v)\le|k|\le1/v\). For \(t=1/a\in[u_j,u_{j+1}]\), take \(v=t,u=u_{j+1}\) if \(t/u_j\ge(\log u_j)^{3/2}\), and \(v=u_j,u=u_j\) with the discount otherwise. This pays \(a^5\) in (6.1) for each fixed \(d\), with \(L_d\ge2\). At small \(t\) integrate the added continuum over masses between \(1/(2t)\) and \(1/t\), giving the same power by scaling. Intermediate compact ranges use positivity.

Thus even the simultaneous inequalities leave a scalar failure of P. The growing peaks would force \(\alpha=1\) and the dips would rule it out. This does **not** realize a local stress, an operator algebra, a row of Wilson measurements or a matched phase. It tests only the attempted elimination using the indicated scalar inequalities, even keeping the spin-two shell shape. I have no K1 against the physical question.


### 9.2 Can the Wilson conditional second moment pay the missing part?

**PROVED · Computation on the actual measure.** Instead of controlling an energy envelope, integrate **signed pairs** inside successive time intervals at the microscopic level. In this test use \(K\) for the unmarked interval kernel. Write \(A\) for the mark consisting of the two insertions \(-D,D\) at one time at \(-r,+r\). Use fixed representatives for the grade-five derivatives including the linear combination. This calculates the same continuum derivatives after selection by N/StressTensor.lean:57–65, CorrelationHierarchy.lean:117–134 and VacuumReconstruction.lean:14–31. No derivative of a bare coupling or identification of a microscopic rotated tensor is involved.

At fixed \(n,t,r\) and sufficiently large period take \(2n\) adjacent intervals each of \(2h\) lattice steps, with \(h\) the rounding of \(t\) in lattice units. Round \(r\) once and use opposite sites. Center the union at zero and leave the rest of the periodic direction unmarked. Each center mark is interior for all sufficiently fine meshes by N/CorrelationHierarchy.lean:11–22 and LatticeFields.lean:50–83. Condition on the spatial links \(X_j\) on the \(2n+1\) bounding slices. Include half the spatial plaquette energy at each end in each interval weight. Every temporal plaquette belongs to exactly one interval including the closing interval. Product Haar and N/WilsonLattice.lean:20–57 give conditional independence of the interiors including all temporal links. Integrate an interval with endpoints \(x,y\) to give \(K(x,y)>0\), taking product Haar as the endpoint reference measure. Write \(a(x,y)\) for its conditional expectation of the mark. These are continuous functions at each finite cutoff by compactness and the strictly positive weights. The unselected finite moment is exactly
\[
            \widetilde d_n=\mathbb E\prod_{j=1}^{2n}a(X_{j-1},X_j).
\]
The expectation includes the closing interval weight and the partition function. There is no claim that a cutoff moment so written is positive.

Now integrate the odd slices. For fixed consecutive even slices \(x,z\), let
\[
   d\nu_{xz}(y)=\frac{K(x,y)K(y,z)\,dy}{\int K(x,u)K(u,z)\,du},
   \qquad L(y)=a(x,y),\qquad J(y)=a(y,z).
\]
Here \(dy,du\) denote the reference probability. Each pair of intervals gives **exactly**
\[
 g(x,z)=\int LJ\,d\nu_{xz}
        =\nu_{xz}(L)\nu_{xz}(J)
          +\tfrac12\iint(L(y)-L(u))(J(y)-J(u))\,d\nu_{xz}(y)d\nu_{xz}(u).
                                                                    \tag{9.1}
\]
This second term is the conditional response lost by replacing the two marks by their separate projections. In particular it can occur at every factor in the resulting product of \(n\) functions \(g\). Schwarz, now retaining its entire cost, gives
\[
 |\widetilde d_n|\le U^n,\qquad
 U=\sup_{x,z}\max\{\nu_{xz}(|L|^2),\,\nu_{xz}(|J|^2)\}.             \tag{9.2}
\]
Only the marked quantity is estimated. No contraction of the law on arbitrary functions of a slice is required.

**PROVED · Transfer of this particular upper bound.** For each fixed word the limits of the left side before absolute value are the unselected continuum \(d_n\), by N/FiniteVolume.lean:33–42, Existence.lean:18–32, PerturbativeMatching.lean:17–53. Write \(U_*\) for the iterated lower limit of \(U\), first mesh then refined periods, at fixed \(t,r\). It is independent of \(n\) since (9.2) uses just two adjacent intervals at the given cutoff. If finite, it would give \(l(t,r)\le t^5 U_*^{1/4}\) in the selected phase. To check this, in *each* character \(d_n\ge0\) and \(d_n^{1/(4n)}\) is nondecreasing, by the pair prefix proof PLAN:243–278 using N/VacuumReconstruction.lean:92–149 and the common Ward law. All these finite readings are continuous in the character and their averages are the unselected readings, by the grade-five realization and N/CorrelationHierarchy.lean:117–134. If at some finite order the selected root exceeded \(b>U_*^{1/4}\), on an open neighborhood of positive measure \(p\) every later root would exceed \(b\). Thus \(p b^{4n}\le U_*^n\) for all later \(n\), impossible. This argument transfers a common upper bound only. It does not replace a selected pair by a mixture, or take the physical limit of a long word in one step. The supremum in (9.2) could be too expensive even with a perfectly good selected row.

**PROVED · Failure of the absolute second-moment estimate.** A natural way to bound \(U\) is to replace \(|a(x,y)|^2\) by \(\mathbb E[|A|^2\mid x,y]\), and likewise in the opposite slot. It loses an exact subtraction. For conditionally independent interior copies \(A,A'\) with the same cuts,
\[
 |a(x,y)|^2=\mathbb E[|A|^2\mid x,y]
                      -\tfrac12\mathbb E[|A-A'|^2\mid x,y].
\]
The majorant obtained by dropping this subtraction diverges in the ordered limits, even for fixed \(t,r\). In fact averaging its first slot over the actual even endpoint marginal gives the unconditioned \(\mathbb E|A|^2\). For every fixed \(s>0\), translate the very same mark to times \(\pm s\) rounded symmetrically. Translation invariance of the law, N/LatticeFields.lean:55–57 and ordinary Schwarz give
\[
 \mathbb E|A|^2\ \ge\ |\mathbb E[A(-s)A(s)]|
 \ \longrightarrow\ \int d_1(s,r;\chi)\,d\mu(\chi)
           \ \ge\ \int c_\chi(2s)^2\,d\mu(\chi),                   \tag{9.3}
\]
where the arrow applies only to the middle quantity. The last step is PLAN:278 with empty ends. Here the two-time test uses two **separated** copies, with no coincidence limit used to evaluate a microscopic square.

For completeness the last integral is unbounded as \(s\downarrow0\). The selected vacuum has nonzero curl pair by PLAN:394–399 and its nontriviality input. At a fixed positive \(s\) this gives an open set of positive phase measure with nonzero pair. In each such character the positive energy measure giving \(c_\chi(2s)\) has infinite total mass. Here is a direct argument to avoid requiring uniform short-distance estimates on that open set.

If its total mass were finite, the distribution \(W(x)\Omega\) would be a continuous translate of a finite vector \(v\) at zero. Indeed apply smooth compact spectral cutoffs increasing to one, using the positive two-point measure to take the norm limit, then translate and smear to identify the distribution. For the measure construction one can also glue the spectral measures of \(W(f)\Omega\) on compact frequency sets with test transform one there. Multiplication by a second cutoff is translation averaging, so these agree on overlaps, and the damping argument of PLAN:243–256 gives the pair. By Lorentz covariance the orbit of \(v\) would span a finite-dimensional space. To see this even if some individual stress derivatives have no point vectors, every orbit translate \(x\mapsto U(x)U(\Lambda)v\) is a linear combination of the finitely many derivative tensor distributions on the vacuum. The map taking a vector to its translation distribution is injective. The span of the orbit is invariant under Lorentz transformations. On it take the trace of the compression of the joint momentum spectral measure. This finite positive measure is Lorentz invariant by covariance. On the forward cone either null coordinate \(E\pm p_1\) scales under boosts by arbitrary positive factors. The disjoint dilates of \([1,2)\) in that coordinate have equal measure, hence zero. Thus both coordinates vanish almost everywhere, forcing momentum zero. The unique invariant vacuum and the zero mean of a derivative give \(v=0\), a contradiction. This uses the translation, spectrum, vacuum and Lorentz laws of N/Wightman.lean:166–201,226–277 in each N/VacuumReconstruction.lean:92–149 source. Monotone convergence now proves the assertion about (9.3). As \(s\) was arbitrary, even the iterated lower limit of the majorant is infinite.

**ARGUED · Residual of this attack.** The signed conditional square in (9.2) may still be finite and small. The argument gives no estimate on the *difference* of the two copy terms with the precision needed uniformly in the cuts, or on the repeated covariance in (9.1) after actual endpoint averaging. The simpler estimate fails before testing late-time decay. This is a failure of the stated method only. There is no claim that a supremum over pinned cuts is necessary for P and no lower bound on the desired growth from the divergent majorant.


## 10. Cross-checks and scope of the return

**PROVED · Two ways to the band comparison.** A separate way to verify the step (5.1) to (5.2) bypasses the density of short Fourier tests used in §5.2. If the uniform implication failed, for integers \(j\to\infty\) one could choose \(F_j\) obeying (5.1) with \(\|P_j F_j(0)\Omega\|\le 1/j\). The common polynomial and the unit shell sum imply \(\|e^{-H}F_j(0)\Omega\|\to0\). Divide each \(F_j\) by a common constant \(\max(1,C_*)\). We now have the two bounds of (7.2) directly, with the vacuum norm **at most** \(e^{-\Lambda_j}\) for some \(\Lambda_j\to\infty\). Use §§7.1–7.2 from that point up to the estimate on the \(\beta k\) compression, with any fixed \(a>0\). This part needs only the upper version of (7.2), the power-domain inverse and (5.5). It shows the norm through energy one tends to zero, contradicting (5.1). There is no use of (6.1) in getting (7.2) in this verification. The two derivations share the locality and inverse steps.

**PROVED · A second route to the low-energy power.** In (6.1) the vacuum bound \(w(L_d b)\le e^{L_d}b^5 y(1/b)\) is \(o(b^4)\) at zero by the checked E octave sum. The supremum remains \(o(a^4)\). Below any sufficiently small fixed cutoff the quotient by \(a^4\) costs an arbitrarily small constant times \((a/b)^{d-4}\). Above the cutoff it tends to zero by the polynomial and \(d>5\). Thus \(N(a)=o(a^4)\) also follows without the transfer patches or the lowering iteration. Only the slab polynomial, §3.1, §§5–6 and the checked two-point result are used in this derivation. Conversely the direct \(O(b^4)\) in §3 needs neither the local inverse nor an infrared estimate of the pair. The two paths share the extraction of band forms. Neither constitutes the requested non-author check.

**ARGUED · Remaining obligation and stop.** One can see the loss directly at the tested spacing. For \(y>0\), (7.1) allows a factor
\[
               C\exp\{\Lambda-c\Lambda^{1/3}\}
                 \quad\text{above } y,\qquad \Lambda=\log(M/y).
\]
At a later spacing with equality in the condition of (8.1), the allowed factor above that same \(y\) is \(C\exp(5C'\sqrt{1+\Lambda})\). The first unproved step is control of the excited-to-excited contribution when the earlier measured maximum is unbounded relative to a shallow dip. In particular nothing here makes either allowed size tend to zero along *every* possible sequence \(y\to0\). Nor is there a late uniform power comparison for arbitrary unbounded readings. The \(o(t)\) bound with (6.4) is unconditional on the specified class under the release premises. No strict weakening at the physical witness level is certified.

**ARGUED · Disposition.** The improvements through §8 have been exploited. The two attempts on the residual after (8.1) are §9.1, elimination by the positive spectral shape across scales, and §9.2, a signed Wilson interval calculation with the conditional variance estimated by absolute second moments. Both end without a further improvement in the bound for the actual root. The negative statements are about these particular inferences (K3), with the scalar counterexample confined to its stated class. No physical refutation, no interruption for resources, no new attempt requested. Under PLAN:193–198 and the corrected P brief this is exhaustion of the second ordinary row. The single assigned C(P) check is still due. Even P alone would leave E.

## 11. Verification record

**CHECKED by this author in the Lean 4.36.0 kernel.** All job paths here are under `ym4d-P-2576/`. Input `P.lean`, snapshot `P01.source`, exit 0, one invocation. The preflight script is adapted from L/ym4d-plan-2569/E-2574/preflight.zsh, with finite algebra style as in L/ym4d-plan-2569/Iteration.lean and Rows.lean. `preflight.log` records 78 percent free and zero other Lean processes, with empty `P01-inventory.log`. Command in that folder

~~~sh
ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000 P.lean
~~~

The kernel checks the counts and integer exponents (lines 10–29), polynomial identities for null stresses, boosts, transfer costs, inverse slack, weights, history, independent copies and the example (34–99), the cone inequality and finite lowering induction (105–128), quadratic and absorption inequalities (131–151) and square-root descent for an arbitrary number of iterations (154–187). For the inverse slack the commutative identity is applied to \(Q,R\) which commute on the power domain. For the slope test the premise is the cleared evaluation of the nonnegative quadratic at the minimizing argument. For the descent the decrease of the squared quantity is a hypothesis of the kernel lemma. All analytic, probabilistic and operator estimates, the verification of the hypotheses, and the limiting arguments are paper proofs. There is no kernel claim for the continuum comparison. The staged construction is a premise. No base replay, simulations, fitted constants or external data.

**Verbatim output of all axiom queries** from `P01.log`

~~~text
'RowsP.counts' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.weights' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.run_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.null_stress' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.boost' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.patch_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.inverse_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.discount' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.analytic_gain' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.history' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.two_copies' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.next_atom' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.boosted_band' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.lowering' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.quadratic' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.slope' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.fractions' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.root_drop' depends on axioms: [propext, Classical.choice, Quot.sound]
'RowsP.descent' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

**CHECKED by the author · Records.** `inventory.zsh` records the staged source revisions by SHA-256 in `sources.sha256`. The answer and the scratch folder are the only outputs. The earlier discovery of the toolchain source tree by glob failed, and a niceness change on a text-edit command was denied. The text edit completed. Neither affected the kernel invocation. No outside transmissions, git changes to the record, purchases or accounts.

RESULT: PROVED on the specified matched SU(2) publishedRun under the staged premises, pending check, the uniform finite-root bounds (6.2), (7.1), (8.1) and the octave square sum (6.4), giving l(t) = o(t). Both final attempts failed to eliminate the earlier-scale or delay cost. P, E and inf l = 0 remain open. First unproved is suppression of the surviving excited contribution at shallow dips after unbounded earlier readings.
