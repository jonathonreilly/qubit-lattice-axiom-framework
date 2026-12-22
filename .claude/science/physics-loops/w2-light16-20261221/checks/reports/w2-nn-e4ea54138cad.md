b771ada10e811c8c955301c01f278d06cc03a85c661c90e812376a16f0f7dd7c  GOAL.md
643224276d58f96274d2010c40c7c9719136fdd5bb2b990c8ea458b9e41a450e  w2-finite-range.md
a5fb23a1efaf51a12341f651c5d391479fb74fad84fbef3c7af2ce36203dbadc  w2-nn.md
595a1e2e001ef93a62f5ae821ad8d5d7f932baec08c33adf4fde01d87e000c90  w2h.md
cf32b09d6f7f03cd49931e1b381d3155a16e891cb32d4b6f258f7eae80b6cf02  chain_check.py

# Independent check of the nearest-neighbour argument

Line numbers without a filename refer to `w2-nn.md`. I read both base texts in full. I take A–D and Lemmas 1–8 as premises, including the actual constructions and estimates in their proofs. I use no verdict from the check histories. The contract here is the supplied S16 Hamiltonian on finite even tori and the sum of gate generators. The P16 test at fixed K, a tick-invariant vacuum, and passage to an infinite-volume state are separate questions.

I write \(N_s\) for the product-site defect count and \(N_g\) for the positive inverse square root of the graph Gram matrix. Every spectral comparison below uses separately centred operators. I fix \(a>0\) in the given interval, the smooth profiles (with the support and plateau of \(\theta\) in D), and \(K,Q\) as in the bases. The finite-order estimates concern decompositions into balls as in `w2h.md` 165–166. Only the orders used need to be fixed in advance. Norms of extensive scalar subtractions are controlled by spreading them over the sites.

## Encoding and starting comparison (39–51) — right

The good local summand is the register representation on the one-particle subspace. On its orthogonal complement the map is the vector state of the invariant constant times the identity. This direct sum is unital completely positive, even and equivariant, including on tensoring with the fermion algebra. Use the induced exterior-power action on the register Fock space. In a sector \(J\), embed the other registers as one-particle states and insert the constant vector at every \(j\in J\). The resulting operator is precisely the compression in line 49 tensored with the spectator bad spaces, plus \(M|J|\). The fermions at the bad sites remain present. This proves the lower bound and isolates the all-good ground line for \(M>0\). There is no projection on the kinetic energy. The same compression holds at the joined start before the later graph normalization.

Here is a direct way of checking the deletion estimate, which otherwise risks an extensive error. D, lines 71–72, supplies \(U^*(H'-E)U\ge bN_s\) with the product ground vector and uniform rapid generators on a bounded interval. This uses C(e,f), including the last stability transport. Let \(U_J\) omit generator terms whose balls hit \(J\). Compare conjugations of the **same** \(H'\) by replacing the dynamics at one intermediate time. The derivative is a unitary conjugate of a commutator of the omitted generator with a remaining-time evolution of \(H'\). Lemma 8 bounds the latter interaction in any required fixed order. The sum of its terms meeting a radius-\(r\) ball has norm bounded by \(C(1+r)^3\) in absolute sum. Sum over generator centres within \(r\) of a bad site and then over \(r\), using, for instance, order 8 on the generator. The integrated cost is \(C'|J|\), uniform in \(n\). Deleting and restoring Hamiltonian terms as in line 50 costs the same type of bound. Comparing two global unitaries in norm and multiplying by \(\|H'\|\) would fail here.

\(U_J\) commutes with insertion at the bad sites. Compress the comparison, discard the nonnegative old defects there, and add the penalty. The new count on this sector is \(N_{s,J^c}+|J|\). The stated \(M\) suffices. Globally one can implement all these frames at once by encoding each generator term on its ball and multiplying by the good projections throughout that ball. This preserves support and the norm bound. The all-good product lies at the centred zero and has definite local parity, even when the extra occupied mode makes it odd. Constants in this argument can be set using a fixed neighbourhood of D's limiting joined start in finitely many norms. For each subsequently chosen Taylor order one can enter that neighbourhood by increasing \(r,D\). Thus the penalty need not track the growing chain system.

## Chain, filtered legs and hopping (53–71) — right

Choose scalar paths on the copy index, tensored with the identity on spin and internal indices, with separate paths for different uses of a root. Write the constraint matrix as \(L=[u,B]\). The path part \(B=1-D_0\) has a finite geometric-series inverse because \(D_0\) is strictly lower triangular. All entries after the first link are bounded independently of \(\epsilon,\Delta,p,n\), so \(LL^*\ge BB^*\ge c_0^2\). The off-diagonal Hermitian matrix has nonzero eigenvalues equal to the signed singular values times \(\Delta\), and kernel \((X,0)\), where \(X=(1,-B^{-1}u)^t\) denotes column stacking. In particular \(N_g=(X^*X)^{-1/2}=1+O_{r,D,R}(\epsilon^2)\), with smooth-symbol bounds as well. This includes the cases of vanishing difference links and repeated copies.

For \(z_i=e^{ip_i}\), clear negative powers by a monomial unit. The local coordinate change at \(1\) has invertible differential, so the resulting polynomial has no terms of degree below \(R\) in \(z-1\). Factor out \(R\) differences from each remaining monomial, expand the rest into shifts, and undo the unit. Use one path per summand, with the first link scaled just once. Use the same construction for shifted filters. This gives exact identities on the unnormalized graph. A path step is on-site or crosses a single coarse edge, including the seam with its prescribed sign. The \(f\) shifts use the coarse grid. Choose mirror partners and cubic orbits before assigning the final linear combinations.

In (69), index 0 is the **unfiltered zero-displacement copy**, made with a first link \(\epsilon I\). The four matrix units on the graph give \(\epsilon^2(e^{ipd}-e^{-ipd}-e^{-ipd}+e^{ipd})\). The coefficient therefore gives precisely the desired sine with the stated sign. On canonical graph modes the answer is sandwiched by \(N_g\). Using the root for index 0 would leave an erroneous factor \(1/\epsilon\). The construction only requires existence of the indicated paths and combinations, and the choices above have that property.


## Light block and end amplitudes (Lemma 9, 73–80) — right

Work on the whole momentum torus, including \(p=0\) by smooth extension. Suppress the copy of the identity on the 16. Write \(H_0=\left(\begin{smallmatrix}0&L^*\\L&0\end{smallmatrix}\right)\), \(V=V_{\rm kin}\) on the \(a\) block, \(t=1/\Delta\). Separate the near-zero cluster of \(H_0+tV\) by a fixed circle, taking \(t\|V\|\) sufficiently small compared with \(c_0\). The spectral projection is smooth in \(p\), analytic in \(t\) with bounds on each fixed number of derivatives by compactness, and the light-heavy separation in \(h\) is at least \(c_0\Delta/2\). If \(I_0\) inserts the root, \(A=P I_0(I_0^*P I_0)^{-1/2}\) exists uniformly since its value at \(t=0\) is \((XN_g,0)\). This fixes the basis even at crossings within the light cluster. One need not select smooth Weyl eigenvectors.

For an independent slope calculation set \(W=V|_a\). At \(p=0\), \(X^*WX=-\sigma\cdot\kappa_r(0)=0\), so the exact unnormalized null column is
\[
 Z_0=(X,-t(LL^*)^{-1}LWX)^t .
\]
Indeed \(L^*(LL^*)^{-1}L\) projects off the graph. Extend this formula to nearby \(p\). Then \(Z^*hZ=X^*WX\) identically since \(LX=0\). On differentiating at zero the terms with a derivative of \(Z\) vanish. The derivative is \(-\sigma_i\) by the Taylor condition in D. The Gram matrix \(Z_0^*Z_0=\gamma I\) is scalar by cubic spin covariance and the internal identity, with \(\gamma\ge1\) since the root coordinate is \(I\). The polar basis at zero is \(Z_0/\sqrt{\gamma}\). Thus the slope is \(-\sigma_i/\gamma\) and the squared field overlap is \(1/\gamma\), strictly positive.

Mirror exchange with the \(b\) sign carries the polar basis at \(-p\) into the one at \(p\) and negates the compressed Hamiltonian. Complex conjugation at \(-p\) followed by \(J\) on spin carries the links to themselves and reverses both the imaginary coefficient and the Pauli matrix in the hopping. In the root basis this makes the scalar Pauli coefficient even, hence zero by the mirror identity. This argument needs no real structure intertwining the complex 16. Cubic covariance and oddness leave the stated linear term and cubic error. To check the \(\Delta\) power, the sign on \(b\) alone sends \(h(\Delta)\) to \(h(-\Delta)\). The effective block is analytic at \(t=0\) after removal of the apparent pole since \(H_0 A(0)=0\) there (here 0 denotes \(t=0\)). Its constant coefficient is \(N_g X^*WX N_g\). Both this block and the \(a\)-rows of \(A\) are even in \(t\). This gives the claimed second-order errors, also after fixed symbol derivatives.

On a filtered path write \(A_k,B_k\) for the rows and \(D=h_{\rm eff}\). The two row equations are
\[
 A_k-T_k A_{k-1}=t B_k D,\qquad
 B_k-T_{k+1}^*B_{k+1}=t A_k D
\]
with the final next term zero. Substitute the second backwards. Given the solved tail as linear maps of \(A_k\), the first becomes \((1-t^2\mathcal L_k)A_k=T_k A_{k-1}\), with bounded smooth \(\mathcal L_k\). The inverses are smooth perturbations of identity of order \(t^2\). Thus they do not bypass any difference link. The last combination divided by \(\epsilon\) equals \(\phi_r N_g\) at \(t=0\) and its correction still contains all \(R\) zeros. For shifted legs include the same phase in the main term. Differentiation loses at most one zero per derivative, giving (b). This argument uses filtered paths free of the copy hopping, as specified in the construction.

**Numerical cross-check only.** The scalar runner uses a different hopping from (69). Its two extra copies give graph slope \(1+1.2\epsilon\) and the squared norm at zero is \(1+2\epsilon^2+2(0.3/\Delta)^2\). Each pair contributes \(4(1-\cos l)\) to the end transfer, with one overall \(\epsilon\). Thus the slope tends to \(1.24/1.0872\) and successive amplitude ratios to \(4,16,64\). The added real link gives a nonzero graph compression \(0.6\epsilon\) at zero, which precludes an exact zero there. These are algebraic predictions. The following is the output of the supplied runner for comparison, with one numeric process and single-thread settings.

```text
R = 2
  l=0.20000  E/l=1.12963284  amp=1.534e-02  ratio=-
  l=0.10000  E/l=1.13785771  amp=3.836e-03  ratio=3.9984 (2^R=4)
  l=0.05000  E/l=1.13987542  amp=9.590e-04  ratio=3.9996 (2^R=4)
  l=0.02500  E/l=1.14037741  amp=2.398e-04  ratio=3.9999 (2^R=4)
  l=0.01250  E/l=1.14050275  amp=5.994e-05  ratio=4.0000 (2^R=4)
R = 4
  l=0.20000  E/l=1.12960991  amp=1.228e-03  ratio=-
  l=0.10000  E/l=1.13785737  amp=7.673e-05  ratio=16.0076 (2^R=16)
  l=0.05000  E/l=1.13987542  amp=4.795e-06  ratio=16.0012 (2^R=16)
  l=0.02500  E/l=1.14037741  amp=2.997e-07  ratio=16.0003 (2^R=16)
  l=0.01250  E/l=1.14050275  amp=1.873e-08  ratio=16.0001 (2^R=16)
R = 6
  l=0.20000  E/l=1.12960976  amp=9.837e-05  ratio=-
  l=0.10000  E/l=1.13785737  amp=1.535e-06  ratio=64.0869 (2^R=64)
  l=0.05000  E/l=1.13987542  amp=2.398e-08  ratio=64.0159 (2^R=64)
  l=0.02500  E/l=1.14037741  amp=3.746e-10  ratio=64.0036 (2^R=64)
  l=0.01250  E/l=1.14050275  amp=5.854e-12  ratio=64.0009 (2^R=64)
E(0), symmetric couplings: 3.0e-109
E(0), oddness broken (control): 0.1101
```


## Lift and partial expectation (84–97, Lemma 10) — right

For self-adjoint, conjugation-compatible angles as used here, rotate the doubled CAR space by the real block rotation with diagonal \(\cos\alpha\) and off-diagonals \(\pm\sin\alpha\). In the exterior symbol the normalized trace kills every component of positive auxiliary grade, proving the contraction formula. Applying substitutions successively composes their one-particle maps. Ordinary products of substituted physical fields would in general include extra scalar contractions.

I checked that one can indeed lift the local symbols with **only whole filtered** \(\ell\) legs. For a centre \(x\), take the list of all legs in its truncated cores, with both adjoints, including register legs after encoding. The CAR algebra of their span contains the finite-dimensional restricted evolutions and the conjugated input. Antisymmetrizing an ordinary word shortens some products by scalar contractions, keeping the other legs in that span. Therefore its exterior symbol lies in the exterior algebra of the listed span. Scalar contractions computed at this stage are retained. Choose representatives in the list before substituting the chain ends. One explicit choice is the minimum-norm right inverse from the span to the formal list, degree by degree via exterior powers, with the list closed under adjoints and symmetry. Equivalently one may retain a labelled expansion. A choice suffices since the theorem asserts existence.

This handles a possible degeneracy when displacements coincide after wrapping or a sampled filter has additional zeros. The list need not be linearly independent. For fixed \(r,D,R\) its size is finite. Above a fixed torus size its Gram matrix is constant up to translation/seam conventions since the filters are polynomials of fixed range. Below that size there are finitely many matrices, so the inverses **on their images** have a uniform bound. The input norm at each centre is bounded by the core bounds and unitary conjugation. In the finite-dimensional span this bounds all symbol coefficients with constants allowed to depend on \(r,D,R,M\). The choice can be made covariantly by translation and compact-group averaging. In particular there is no inverse power of a small momentum of a large torus in the lift. The resulting term is on-site, self-adjoint, even, and invariant. The on-site part of the free chains has its separate linear \(\Delta\) cost.

For (3), the negative heavy projector is \((P_{\rm heavy}-\operatorname{sgn}H_0)/2\) with sign zero on the kernel. The sign is off-diagonal. Hence on the heavy projections of the \(a\)-legs the occupation covariance is half the inner product, and there are no anomalous covariances. The antisymmetric two-leg expectation vanishes, and the quasifree Wick expansion then kills every positive heavy exterior grade supported on those legs. All lifted legs use only \(a\). Projection of each remaining leg onto the canonical graph gives precisely its original smearing followed by \(N_g\), cancelling the first-link scaling. This proves Lemma 10 for the lift of \(P_{\rm int}\). The reference filling here is for (3) alone. The hopping is accounted for in \(q(h)\), and the finite-\(\Delta\) change of heavy state needs an estimate later.

The protection multiplier acts in canonical light coordinates. Its zero ball removes all light legs there, leaving scalar contractions unchanged. Thus both splittings in lines 94–97 hold. In particular \(\Gamma(C)\) on an interaction and replacing the original filter by \(C\phi\) inside an ordinary product are distinct operations.

## Protection derivative (Lemma 11, 99–102) — right

I use a vector-valued filter on doubled fields. Along the linear interpolation of angles put \(u_t=(\phi_r\cos\alpha_t,\phi_r\sin\alpha_t)\). Its derivative is supported on \(\mu/2\le |p|\le2\mu\). Rescale \(p=\mu z\). Through order \(R\), all fixed \(z\)-derivatives of the differentiated filter are bounded by \(C e_r\mu^R\) by D(1). For a symbol with these rescaled bounds through \(h+4\), integrating by parts gives a kernel majorant
\[
 C_h e_r\mu^{R+3}(1+\mu|y|)^{-h-4}.
\]
Its order-\(h\) weighted sum is at most \(C_h e_r\mu^{R-h}\). Twisted periodization can only decrease the bound with torus distances. The same estimate applies to \(u_t-(\phi_r,0)\) using the whole ball. This suffices with \(R\ge h+4\) and is a little stronger than the loss used in line 100.

Here is the uniformity check for the invocation of D. Section 2 of D states the Lipschitz estimate explicitly for the untruncated interaction. For \(I_D\), at each centre the selection depends only on cores. With a vector filter the two-leg kernels obey the same convolution estimates, and a differentiated kernel has one differentiated input. Truncation and averaging preserve the core bounds. Write the derivative of a conjugated centre as the evolved input derivative plus a time integral of commutators of a differentiated generator with the evolved input, followed by further evolution. The proof of Lemma 8 localizes each evolved input about its original centre. A generator ball contributing to the commutator must meet the input ball, so a radius-\(s\) term has at most \(C(1+r+s)^3\) possible centres against radius \(r\). The new support is within radius \(r+2s\) of the input centre. Summing with a few extra moments and applying the rooted evolution estimate again proves a bound in order \(k\) using some finite input order \(h=h(k)\), uniformly in the core selection radius \(D\). The rotation preserves the CAR before taking the trace. Encoding, tensoring with identity, and tracing the copy are local contractions. This proves the \(e_r\) term without a constant growing with the size of the lifted polynomial.

For the correction use \(\Gamma(N_g)\Gamma(C_t)=\Gamma(C_tN_g)\). At fixed \(r,D\), expand as in the lift and telescope the change of legs. One leg pays \(O_{r,D}(\epsilon^2)\) in smooth multiplier norms by the graph formula, possibly the differentiated leg itself. Every differentiated leg retains its \(\phi_r\) and has the rescaled bound above. When estimating the radius of a product one can expand all spatial indices and charge the moment to a single leg, summing the remaining kernels absolutely. This avoids both a degree-dependent power of \(1/\mu\) and any need to differentiate \(\arccos\) at 1. The result is the stated bound with a fixed loss \(P_k\).

The finite-order proviso in line 101 matters. D(1) by itself controls only \(R\) derivatives. All orders needed for the small estimate are chosen before \(R\). If one wants the displayed estimate also at arbitrary higher fixed \(k\), the error sequence in D is existential and can be chosen to cover every fixed derivative. For example let \(a_{j,r}\) be the sup error of order \(j\) on the small ball. Add \(\sum_j 2^{-j} a_{j,r}/(1+\sup_s a_{j,s})\) to \(e_r\), still tending to zero by smooth convergence. For \(j>R\), \(\mu^j\le\mu^R\) then suffices on rescaling. Allowing powers of \(1/\mu\) in the undifferentiated evolution when \(h>R\) only changes \(P_k\) by a fixed amount by Lemma 8. No stipulated rate of convergence of the approximants is needed.


## Pure family (Claim 1, 106–109) — right

At the fixed start compare both cuts to the uncut interaction. For the exterior cut, turn on the angle from zero, with the differentiated filtered leg supported in \(|p|\le1/4\). For D's cut interpolate the scalar filter directly. The preceding local variation argument bounds both differences by \(O(e_r)\). The kinetic discrepancy uses \(\chi_{\mu_0}(\kappa_r-p)\) on the same ball. Graph normalization, including on the encoded penalty, adds \(O_{r,D,M}(\epsilon^2)\) in every needed fixed norm. This uses no bad-sector conservation for \(\epsilon\ne0\). Conjugate by the encoded starting frame and apply Lemma 6. Its lower-bound constant can be chosen independent of the large truncations and of sufficiently small \(\epsilon\).

For the mass step the pure vector is \(d_c=-N_g^2\kappa_r\), not the finite-\(\Delta\) block. It is real and odd. Rotating holes by \(J\) gives opposite particle and hole blocks. The anticommuting mass therefore gives the scalar absolute value in line 109.

**Qualification to line 109.** The wording “once \(N^2\ge1/2\)” as a sufficient numerical test for \(|d_c|\ge |p|/2\) omits the approximation error. Here is a counterexample to that implication taken on its own. Fix \(2q+1\ge R\). Start with D's approximants matching the Taylor polynomial of \(p\) through degree \(2q+1\), and subtract
\[
 \beta_r \left(\sum_i(1-\cos p_i)\right)^q(\sin p_i)_i,\qquad \beta_r>0,\quad\beta_r\longrightarrow0 .
\]
These remain admissible, with the same order requirement and an error sequence tending to zero. The leading correction at fixed \(r\) is \(-2^{-q}\beta_r |p|^{2q}p\), so \(|\kappa_r(p)|<|p|\) throughout a sufficiently small punctured ball. Take a dyadic mass support in this ball together with its centre. On separate scalar paths \(N_g^2=(1+\epsilon^2 F(p))^{-1}\), with \(F\) the sum of squares of path amplitudes after stripping the first-link factor. The unfiltered paths add a positive constant. Choose filtered paths starting with differences in a cubic orbit, so their contribution vanishes at zero and is positive somewhere on the support. Set \(\epsilon^2=1/\max_{\mathrm{supp}} F\). Then \(N_g^2\ge1/2\) throughout the support and equals \(1/2\) at a nonzero maximizer. The claimed velocity bound fails there and by continuity at nearby interior points, including allowed momenta on sufficiently large even tori.

**Why Claim 1 survives.** A sufficient test from D(1) is \(N_g^2(1-e_r|p|^{R-1})\ge1/2\). The stated quantifiers “\(r,D\) large, then \(\epsilon\) small” give both factors at least \(3/4\), so the estimate used is available. Even the weaker numerical premise in the text suffices for the **energy ratio** directly. With \(N_g^2\ge1/2\) and \(|\kappa_r|\ge3|p|/4\), for \(|p|\ge\mu/8\) one has \(|d_c|\ge3\mu/64\), so the old energy is at most \(5|d_c|/3\) and the new one is at least \(|d_c|\). Below \(\mu/8\) both plateaux apply and the mass halves. Thus the edge of the numerical test is inessential to Claim 1. The plateau and support conditions on \(\theta\) in D, line 66, are used here and below. Merely requiring values in \([0,1]\) would allow \(\theta=0\) and would not suffice.

On the entire moving support the mass path has gap of order \(\mu\) on the light block. Rescale the Kato projector there to see that the frame generator costs \(C_k\mu^{-k}\). Its conjugation compares the centred quasiparticle energies mode by mode. The untouched rest is nonnegative after centring. Thus a defect bound \(b_s\mu N_s\) becomes \(b_s(\mu/2)N_s\) before decreasing the protection.

Here is explicit bookkeeping for the second step. Write \(c\) for the order in Lemma 5, \(p(k)=4k+30\) as in D, \(s=p(c)\), and take \(u\ge s+3\) covering the desired generator orders. Write \(\xi=e_r+C_{r,D,M}\epsilon^2\), increasing fixed constants as necessary. At order \(p(u)\) the unjoined interaction is bounded uniformly by the preceding filter estimates for sufficiently large \(R\), then large \(r,D\) and sufficiently small \(\epsilon\). The insertion has norm \(C\xi\mu^{R-H}\) for a loss \(H\) fixed by that order. Its evolution uses just the unjoined operator since the mass is in a disjoint factor. Lemma 8 and the gap-filter moments give
\[
 \|F\|_u+\|Y\|_s\le C\xi\mu^{R-H-p(u)-1},\qquad
 Y=\dot G'+[G',F].
\]
For the commutator one may centre each pair on its larger ball. The smaller centre must be within twice the larger radius, costing three moments. The moving frame has length \(O(1+\log(1/\mu))\) and order-\(s\) generator norm at most \(C\mu^{-s}\) by induction, including the new small \(F\). Conjugating **once** costs at most \(C\mu^{-s-s^2}\). Subtract the ground-energy derivative by site densities. While the gap stays above a fixed small multiple of \(\mu\), the transported ground vector is \(o\) in this frame, so the centred derivative annihilates \(o\). Lemma 5 now bounds its form by \(C\xi\mu^{12} N_s\) once \(R\) covers these losses plus 12. At scale \(\mu/2\) the coefficient loss is at most \(2C\xi\mu^{11}\). The summable losses can be made smaller than half the available margin, closing the first-gap-crossing argument throughout every interpolation. Higher fixed frame orders, if needed just polynomially, follow directly from the filter estimate with the gain discarded. This uses the proof of D with a possibly larger Taylor order, which only improves its small-scale inequalities.

## Stability at a large base (Lemma 12, 115–118) — right

An explicit sufficient choice clarifies which exponent can be independent of the base. Let \(s=p(c)\) as above, take \(u\ge s+3\) also covering any required output generator order, \(q=p(u)\), and \(B=C_1(1+\Delta)\mu^{-P}\ge1\) with \(P\ge0\). Use the base and perturbation assumptions through order \(q\). Along \(A+t d\), \(0\le t\le1\), take \(\lambda\le1\) and absorb \(d\) in \(B\). At gap threshold \(b\mu/4\), the moment bound and the larger-ball commutator estimate give
\[
 \|F\|_u\le C B^q\mu^{-q-1}\lambda,\qquad
 \|d+[A+t d,F]\|_s\le C B^{q+1}\mu^{-q-1}\lambda.
\]
In particular the commutator uses the full path, which is covered by enlarging the constant in line 117. One can take
\[
 L=q+1,\qquad P'=P(q+1)+q+2 .
\]
Then for small fixed prefactor the generator has norm at most one at the required order and the moving-frame centred derivative is bounded in form by \((b\mu/2)N_s\). Here Lemma 8 on the unit interval has bounded cost, the scalar derivative is the vacuum expectation, and Lemma 5 applies as in Claim 1. Integration prevents a first gap crossing and gives the full product comparison and uniqueness. At any prescribed additional finite order the filter bound is polynomial given the corresponding input bounds. No exponent of \(\Delta\) here depends on \(P\). No bound on higher rapid seminorms is inferred merely from a single low-order bound.


## Heavy elimination (Lemma 13, 120–129) — right

I checked this as a finite-order operator identity. There is no need for convergence of an infinite block-diagonalization or for a many-body separation between *all* states with and without heavy excitations.

**Band coordinates.** At \(t=1/\Delta=0\) the normalized graph columns and \((L^*(LL^*)^{-1/2},\pm I)^t/\sqrt2\) are mutually orthonormal and complete. Polar projection of each cluster onto the corresponding cluster of \(H_0+tV_{\rm kin}\) changes them by \(O(t)\) in every fixed smooth norm. No regularity of eigenvectors within a heavy cluster is required. In the negative cluster take holes, so its excitation symbol is the negative transpose at reversed momentum. Up to the filled-sea constant the heavy contribution is \(\Delta B\), \(B=d\Gamma(b)\ge(c_0/2)N_\eta\). Here \(d\Gamma\) denotes the number-conserving quadratic sum and \(N_\eta\) counts heavy excitations. The traceless-lift convention changes a scalar only.

Write the rest as \(W\). In the band coordinates the cut and mass act on the light \(c_\ell\) coordinates, independently of the heavy vacuum. At \(t=0\), normal ordering \(W\) in the heavy coordinates and retaining its grade zero gives \(G'\) exactly, up to a scalar, by Lemma 10 and the graph hopping calculation. At finite \(t\), changing a band matrix in a leg or a Wick contraction costs \(O(t)\) in every fixed smooth norm before the cut. The light kinetic change is \(O(t^2)\). Thus the grade-zero error is \(O(t\mu^{-a})\) in the required per-site norms. The leading term uses \(C_\mu N_g\) because the cut acts on the retained legs, leaving the heavy contractions unchanged.

**Degree versus powers of the scale.** One must distinguish the product of weighted norms in line 125 from the radius estimate in line 129. It would generally be false that the product of all \(k\)-weighted norms costs just \(\mu^{-k}\). Here is a way to implement the last sentence of the proof. Expand smeared fields into point fields, retaining an anchor at each translated centre. Use nonnegative majorants for the absolute coefficients at offsets \(u_1,\ldots,u_d\), uniform over translates, and let \(D_k\) be their sum over labels and offsets weighted by
\[
 (1+\max_i |u_i|)^k .
\]
Use radius zero for constants. These sums dominate the given ball norms by grouping by radius. The volume-uniform majorants exist initially by the local lift and absolute periodization of the smooth kernels. The coarse/fine conversion has a fixed cost. A scaled bump has bounded unweighted sum and \(k\)-moment \(O(\mu^{-k})\), so this estimate pays only one such moment irrespective of \(d\). All numbers of terms, internal dimensions and degrees here may enter the prefactor.

In a commutator of even monomials the no-contraction term cancels. With all offsets fixed, one cross contraction fixes the relative anchor on the torus. Further equalities can be dropped for an upper bound. The output radius about the first anchor is at most \(r_1+2r_2\). This gives
\[
 D_k([A_1,A_2])\le C_{k,d_1,d_2}
 (D_k(A_1)D_0(A_2)+D_0(A_1)D_k(A_2)).
\]
Normal ordering at one anchor imposes offset equalities and removes contracted legs, with a finite combinatorial cost. Translation signs at a seam have modulus one. This argument also applies to correlated coefficients generated by contractions, with no conversion from operator norm back to coefficients.

On a monomial creating \(j\ge1\) heavy particles with no heavy annihilator, \([B,\cdot]\) acts by the sum of the \(j\) copies of \(b\). The inverse on this sector is \(\mathcal R=\int_0^\infty (e^{-s b})^{\otimes j}\,ds\) on creation kernels. Duhamel differentiation of \(e^{-s b(p)}\) gives a polynomial in \(s\) times \(e^{-c_0s/2}\) at any fixed derivative order, uniformly for large \(\Delta\). Integration by parts then gives the same type of weighted kernel bound. Products remain integrable, and a moment can still be put on just one displacement or on the old radius. This inversion introduces neither a light denominator nor a new degree-dependent power of \(1/\mu\).

**One exponential and the remainder.** Freeze the actual coefficients \(B,W\) at the given parameters. Use a formal variable \(z\) in \(z^{-1}B+W\) and \(S(z)=\sum_{i=1}^m z^i S_i\). In \(e^{-S(z)}(z^{-1}B+W)e^{S(z)}\) the new contribution at order \(i-1\) is \([B,S_i]\). If \(Y_+\) is the creation-only heavy component of the already known coefficient at this order, set \(T=\mathcal R Y_+\), \(S_i=-T+T^*\). Then \([B,S_i]=-Y_+-Y_+^*\). This removes all terms connecting to the heavy vacuum at this order except those staying within it. All polynomials have finite degree at fixed step. Evaluate at \(z=t\). The estimates above give \(D_k(S(t))\le C t\mu^{-a(k,m)}\). Positive-order pure terms have at least one factor \(t\). Mixed terms start at order zero.

Taylor-expand the conjugation through \(m\) commutators. Every discarded finite term has at least \(t^m\). In the integral remainder \(m+1\) factors of \(S(t)\) offset the sole possible \(t^{-1}\) from the base. Lemma 8 on the residual conjugation costs a polynomial in \(\mu^{-1}\), since \(t\le1\). This works even where a high moment of \(S\) is not small. Thus \(\|E_{\rm rem}\|_k\le C t^m\mu^{-a(k,m)}\) in per-site norms, with no extensive operator-norm estimate assumed. This also gives polynomial bounds on \(\|E_{\rm mix}\|_k\). The orders needed for the residual evolution depend on \(k\), and the finite recursion depends on \(m\). None of the scale exponents needs the number of legs.

Finally, in point fields each mixed expectation is bounded by \(\|X\|(\langle n_i\rangle+\langle n_j\rangle)/2\) for a term \(\eta_i^\dagger X\eta_j\). For fixed offsets each translated endpoint sums into \(N_\eta\). Sum the absolute coefficient majorants to get the stated two-sided form bound. Mixed terms kill the heavy vacuum on either side. This explains why they can be left at order one. It uses no positivity assumption on their coefficients.


## Transfer above the matching scale (Claim 2, 131–134) — right

All scales here are in the inherited range up to \(\mu_0\). The same heavy elimination works along both paths. The variable angle stays smooth on scale \(\mu\), and the masses are at comparable scales. These facts are all that the bounds on \(W\) required.

1. Go first to the pure comparison frame of Claim 1, acting on \(c\) only. By Lemma 8 this transforms \(E_c\) into a perturbation of order \(C\Delta^{-1}\mu^{-A_1}\) at the needed input order. The base norms grow by powers of \(1/\mu\) alone. Apply the proof of Lemma 12 with the large-base parameter there held constant. It suffices that \(C\Delta^{-1}\mu^{-B_1}\ll1\), where \(B_1\) includes the stability threshold. Merely having perturbation norm less than one would not suffice. This gives a combined \(c\)-only frame with lower bound \((b/2)\mu N_c\) and bounds polynomial in \(1/\mu\) alone. \(N_c\) counts sites off the reference on the \(c\) modes.
2. Such a frame leaves \(N_\eta\) invariant. Absorb the mixed terms under \(C\Delta^{-1}\mu^{-B_2}\ll1\), leaving at least \((c_0/4)\Delta N_\eta\). The sum annihilates the joint reference, after subtracting the corrected pure ground energy. The joint defect count is at most \(N_c+N_\eta\). The base is thus at least \((b/2)\mu N_s\) for large \(\Delta\), with norms at most \(C(1+\Delta)\mu^{-P}\), since the preceding frame incurred no positive power of \(\Delta\).
3. The same conjugation of \(E_{\rm rem}\) gives \(C\Delta^{-m}\mu^{-A_3}\). Lemma 12 now requires \(C\Delta^{L-m}\mu^{-B_3}\ll1\) with \(B_3\) including \(P'\). The resulting comparison is \((b/4)\mu N_s\) after recentring. The initial change of bands, the exponential of Lemma 13 and both \(c\)-frame changes are factors of the total frame. One does not conjugate an unremoved order-one perturbation by a frame costing powers of \(\Delta\) and then try to make it small.

**Choice of orders.** For example, first require the output frame through \(s=p(c)\) and fix the desired order \(j>4\) of the eventual transport. Allow \(u\ge\max(s+3,j)\) in the final stability estimate. This fixes the last stability input order \(q=p(u)\) and \(L=q+1\). To conjugate inputs at order \(q\) by the \(c\)-frame it suffices to have that frame and the inputs through \(p(q)\). Demand that much output in the first stability estimate, which fixes another finite input order. Passing back once through the pure frame fixes a further finite order for Claim 1. All are independent of the elimination depth. Lemma 13 can supply the required input estimates for any \(m\). Choose \(m>L\). Now \(P,A_i,B_i\) can be fixed. Taking \(\delta>0\) so that
\[
 \delta B_1<1,\qquad \delta B_2<1,\qquad \delta B_3<m-L
\]
makes all three errors tend to zero uniformly on \(\mu\ge\Delta^{-\delta}\). A zero exponent imposes no restriction. Choices of order larger than these examples are harmless if made before choosing \(m\).

**Band frame and parity.** A smooth Fourier unitary in isolation need not come with a specified rapid generating path. Here a path is available. Scale all link matrices continuously from zero to their values. The triangular inverse bound persists. The graph and the two heavy column frames at \(t=0\) above therefore give a smooth path starting at a constant on-site unitary. Join that constant to the identity on site, and append the polar correction from \(t=0\) to \(1/\Delta\). The logarithmic derivative of this path has smooth symbol and hence rapid quadratic lift uniformly for large \(\Delta\). For the negative bands a particle-hole change can also be realized with even generators. Pair cells along a perfect matching of the even torus. For each negative coordinate reverse one Majorana at each of the two cells by a rotation by \(\pi\) in their plane, leaving the other Majoranas fixed. This implements conjugation to holes up to on-site phases with bounded range. The comparison frame need not be symmetric. Alternatively work in band coordinates throughout the comparison. The reference has definite site parity. An occupied register mode really contributes odd parity, regardless of the “fixed label” wording in line 134. Lemma 5 requires only definite parity. No unproved symmetry or locality property of a general band frame is used.

## Small scales and order of choices (Claim 3, 138–142) — right

Use the dyadic \(\mu_b\) with \(\mu_*\le\mu_b<2\mu_*\), taking \(\Delta\) sufficiently large that this lies in the starting range. At this scale Claim 2 supplies the comparison and the initial frame. Below it the actual light symbol is needed. For sufficiently small \(\epsilon\), the pure slope has a strict margin above \(1/2\). The smooth even-in-\(1/\Delta\) expansion of Lemma 9 and oddness give a **first derivative** error \(O(\Delta^{-2})\), hence a value error \(O(\Delta^{-2}|p|)\) near zero. Thus \(|d|\ge |p|/2\) there for all sufficiently large \(\Delta\). A value estimate \(O(\Delta^{-2})\) alone would be inadequate at arbitrarily small \(p\). The same scalar energy and Kato comparison now applies to the actual light block. Its generator in physical variables has order-\(k\) bound \(C_k\mu^{-k}\) by the smooth band matrices.

For the protection derivative expand the finite lifted symbol in the band frame. On each filtered leg the light component has a zero of order \(R\) by Lemma 9(b), including the shifted version. The differentiated cut therefore costs \(C\mu^{R-k}\) in a fixed moment \(k\) if \(R\ge k+4\), by the rescaling estimate. Heavy and other coordinates contribute no differentiated cut. All other legs have bounded unweighted sums, and placing a moment on another leg costs at most \(\mu^{-k}\) against the undifferentiated moment-zero gain \(\mu^R\) on the insertion. This estimate is uniform for large \(\Delta\). In particular there is no differentiated bare hopping, penalty acting directly on a light leg, or low-order bypass of the filter.

For clarity, the following powers suffice. Set \(D_1=1+\Delta\). At \(q=p(u)\) as above, write the unjoined norm bound as \(CD_1\mu^{-h}\) and the derivative bound as \(C\mu^{R-H}\). These exponents are fixed by kernel orders. The gap-filter threshold is a small fixed multiple of \(\mu\). Lemma 8 and one commutator give
\[
 \|F\|_u+\|Y\|_s\le C D_1^{q+1}
       \mu^{R-H-(q+1)h-q-1}.
\]
The filter can use the unjoined evolution as in Claim 1. Bound the order-\(s\) generators of the starting frame by \(CD_1^d\mu_b^{-d'}\). Increase \(d'\) to cover \(s\). At later scales the same bound with \(\mu\) in place of \(\mu_b\) covers the mass paths and the new small transports. The duration is \(O(1+\log(1/\mu))\), by construction of the upper frame and concatenation below. Applying Lemma 8 once to the whole frame, then Lemma 5 to its centred derivative, allows
\[
 L''=q+1+ds,\qquad
 P''=H+(q+1)h+q+1+s(1+d').
\]
These also cover the generator estimate itself, so there is no bootstrap assumption of a small new generator. With \(\delta(R-P''-12)>L''\), the loss in the derivative is bounded by
\[
 C\,2^{R-P''-12}\Delta^{L''-\delta(R-P''-12)}\mu^{12}N_s .
\]
The factor 2 in the matching scale has been included. The constant can be made small by the last choice of \(\Delta\). The losses in the coefficient of \(\mu N_s\) sum geometrically as in Claim 1, leaving \(b/8\). This works on the whole path by continuity until a putative first crossing.

In particular the necessary hierarchy is consistent. Fix the initial model and mass profile and a starting neighbourhood for the penalty. Fix the finite order requirements, the final \(L\), then \(m\), the resulting losses and a sufficiently small \(\delta\). These determine finite constraints on \(R\), including the pure-family bounds and the displayed strict inequality. Enlarge \(R\) first, then take \(r,D\) large, \(\epsilon>0\) small and finally \(\Delta\) large. Constants such as \(c_0^{-1}\), symbol coefficient sums and the number of paths may grow greatly in this process. They enter the last scale choice as fixed prefactors. Neither an exponent depending on a subsequently chosen degree nor a uniform lower bound on the chain singular values over all truncations is needed.


## Theorem E

### Construction and conclusion 1 (20–28, 146) — right

Assign the on-site portions to \(V_x\) and the crossing quadratic links, with their adjoints and boundary signs, to the oriented coarse edges. There are fixed finite numbers of fields and paths per cell after the choices above. Scalar copy maps intertwine their root representations, the Pauli matrices act on spin only, and each lifted centre is invariant. The interactions are even and bounded per term uniformly in volume. Coarse translations here use the antiperiodic convention inherited from the model. No claim of fine translation symmetry of the entire interaction is required.

Put \(p_{\min}=\sqrt3\pi/(Kn)\). The specified largest dyadic scale exists. Either it is \(\mu_0\) or \(4\mu\ge p_{\min}\) because the next scale fails, including in the equality case. Thus \(\mu\ge \min(2\mu_0,\sqrt3\pi/(4K))/n\). At this scale the angle and mass vanish on every sampled momentum. The joined product comparison is for the actual Hamiltonian up to a scalar, and \(N_s\) has a simple zero and first positive eigenvalue one. This proves uniqueness and the asserted gap. The action of the connected semisimple group on the unique line is a trivial character.

### Conclusion 2 (29–31, 147–148) — right

Use \(\mu_1=\mu_*\). Let \(H_s^0\) denote the centred **unjoined** full cut operator at a dyadic \(s\le\mu_1\). In the protection step from \(s\) to \(s/2\) split off the fixed light set \(|p|\le s/2\). The joined path at fixed smaller mass has centred operator \(J+R(t)\) in tensor-sum notation. The mass is supported inside this set, \(J\) is constant along this step, and the insertion is in the even algebra of the complement. Its evolution and hence the filter generator are exactly the same for the unjoined problem. This is the reason the new transport \(W(t)\) commutes with the internal symmetry and coarse translations even though the incoming comparison frame \(V\) need not.

In the moving frame \(C(t)=V^*W(t)^*(J+R(t))W(t)V\), \(C(0)\ge c_1s N_s\), where \(N_s\) here still denotes the product defect count. Integrating the form estimate gives
\[
 -e_s C(0)\le C(1)-C(0)\le e_s C(0),\qquad e_s\le C s^{11}.
\]
Remove \(V\) by conjugation **before** testing on the unique ground vector of \(J\). Since \(W\) acts on the complement this yields the comparison for \(R(0)\) and \(W(1)^*R(1)W(1)\) alone. The joined gap implies that \(R(0)\) has a simple zero and gap at least \(c_1s\), by the same test. This includes an empty light set, when its Fock space is one-dimensional. Restore the common nonnegative unjoined light sum. This proves the one-step relative bound between \(H_s^0\) and the transported \(H_{s/2}^0\). The exactly split \(H_\mu\) of E is \(H_\mu^0\), with rest \(R(0)\) at its initial step.

Concatenate these transports in descending scale order. On any fixed torus eventually the cuts are identically absent, so the end is \(H_{\rm NN}-E\). The products of \(1\pm e_s\) differ from one by \(O(\sum_{s\le\mu}s^{11})=O(\mu^{11})\), sufficient for line 30. Run the scale-\(s\) generator of size \(O(s^{12})\) through order \(j>4\) in time \(s/(2\mu)\). The total allotted time is at most one, and the rescaled norm is at most \(C\mu s^{11}\le C\mu^{12}\), hence also at most \(C\mu^{10}\). Idle time is allowed after the last step. All these generators are even and symmetric. The mass rotations and the possibly large initial product frame are absent from \(D_\mu\).

### Conclusion 3 (32, 149–150) — right

I use the scaling convention in D, lines 103–106. Compare excitation energies with the free field on the same rescaled antiperiodic box, with momenta measured from the ground state, and take the field limit in distributions. Choose a dyadic \(\mu\asymp L^{-1/2}\) for length rescaling \(L\). In any bounded rescaled energy range the rest gap \(g_0L\mu\) diverges. The common symmetry decomposition permits min-max separately in each momentum and irreducible-representation sector. On the light set the two energies per spin pair are \(\pm(v|p|+O(|p|^3))\). Each particle or hole thus has relative energy error \(O(\mu^2)\) against the linear theory, also for sums by positivity. The extra relative error from part 2 is \(O(\mu^{10})\). A continuum mode outside the cut costs more than the window for large \(L\). This compares ordered levels with multiplicities, allowing a cluster to split by a vanishing amount. It does not require exact counts on a sharp window boundary passing through a limiting level. In that window the sum of the absolute excitation momenta is \(O(1/L)\), so folding modulo a fixed coarse reciprocal lattice does not lose distinct small total momenta. Filling the negative states gives the usual conjugate labels on holes. No other light sector can enter.

For the two-point function I checked three separate errors.

- For a radius-\(r\) generator term the commutator with \(\ell(u)\) is odd and has norm at most \(2\|F_{x,r}\|\|u|_{B_r(x)}\|_2\). In the anticommutator of the sum with its adjoint only overlapping pairs survive. The neighbour count is \(O((1+r)^3)\) and the sum of squared restricted norms costs another \(O((1+r)^3)\). Taking a square root gives a bound \(C(1+r)^3\sup_x\|F_{x,r}\|\|u\|_2\). The sum over \(r\) converges for \(j>4\), yielding the stated \(O(\mu^{10})\|u\|_2\) error after integration.
- The centred compared operators share the ground vector in the transported frame by the upper bound and positivity. For \(X=LH_\mu\) and \(Y=L D_\mu^*(H_{\rm NN}-E)D_\mu\), invert \(1+(1\pm e)X\) in the form sandwich to obtain \(\|(1+Y)^{-1}-(1+X)^{-1}\|\le e/(1-e)\) for \(e=C\mu^{10}<1\). A time-smearing function gives a continuous function vanishing at infinity of the scaled energy, uniformly approximable by polynomials in this resolvent. This suffices for the distributional comparison without an operator-norm claim for real-time evolution at long times.
- In the split theory, the component of the bare field outside the light set is odd on the rest. The unique rest vacuum has definite parity, so this component has no ground-to-ground amplitude there. Its time-smeared contribution is bounded by the high-energy tail of the Schwartz function above \(g_0L\mu\). The remaining field has the smooth root overlap \(A_\ell(p)\) and Weyl projectors approaching those of \(-v\sigma\cdot p\) with error \(O(|p|^2)\) in direction. The scaled errors in energy vanish on bounded rescaled momenta, and the smeared tails are negligible. From the null column calculation, \(A_\ell(0)=\gamma^{-1/2} I\), so the residue is \(Z=\gamma^{-1}\in(0,1]\). This separates the residue from the unnormalized column also called \(Z\) in the text.

## Gates (34–35, 152, 156–162) — right

With labelled oriented edges each cell has three outgoing and three incoming ends, including on the size-two torus. Thus each on-site term occurs with total coefficient one. For a fixed direction and fixed starting-coordinate parity every even cycle is perfectly matched. At \(n=2\) the two opposite directed bonds with the same endpoints belong to different layers. Disjoint even CAR terms commute. Translation by two preserves each class. All two-site generators and gates preserve the symmetry. Fix a single positive \(\tau\) below the stated uniform bound. The spectra of \(\tau h_{x,i}\) lie strictly in \((-\pi,\pi)\), so \(i\log g_{x,i}=\tau h_{x,i}\) on the principal branch. Their sum is \(\tau H_{\rm NN}\). Energies, gap constants and speed scale by \(\tau\), with the same ground line and residue. The sum of the local logarithms gives the R-GEN claim. Equality of the layer product with its exponential and stationarity under that product are outside the corollary.


## Scope and verification

I used the finite-volume meaning of uniformity in E. The mode list, choices of scales and all claimed bounds are independent of \(n\). As in the bases, the finite-torus kernel formula and its possible wrap-around contractions are allowed. A stronger requirement of storing one identical table of numerical on-site matrix entries for every volume would need separate attention. I found no use of A–D or Lemmas 1–8 beyond their proofs once the finite-order, truncated-centre and band-frame details above are supplied. I did not re-certify those premises. The only numerical run was the supplied scalar control logged above. I used no network sources or Lean calculation. The five input hashes were checked again against the opening inventory.

## Verdicts

| Statement | Verdict | Independent path used | Failing step or none |
|---|---|---|---|
| Section 2, fermionic target | right | Direct sum of a representation and a vector state, with spectators | None |
| Section 2, bad sites | right | Compress the whole Hamiltonian in each joint projection sector | None |
| Section 2, product comparison | right | Interpolate conjugations by deleting touching generators, then compress and count defects | None |
| Chain (3) | right | Invert the triangular submatrix and bound singular values | None |
| Filtered legs | right | Clear Laurent units and factor the vanishing Taylor ideal into difference paths | None |
| Hopping (69) | right | Evaluate all four matrix units on the graph using the scaled zero copy | None |
| Lemma 9 | right | Exact null column, polar projection, two symmetries and backward row elimination | None |
| Lift | right | Lift the exterior algebra of the finite leg span, allowing dependent labels | None |
| Lemma 10 | right | Compute restricted heavy covariance and apply the antisymmetric Wick expansion | None |
| Lemma 11 | right | Double the fields, differentiate a vector filter, localize the Duhamel insertion and telescope normalization | None |
| Numerical sufficiency test in line 109 alone | wrong | Undershooting Taylor approximants with graph normalization saturating the proposed test | Line 109 omits the kinetic approximation error. The weaker energy ratio still holds |
| Claim 1 | right | Compare both cuts to the uncut start, prove the energy ratio directly and sum defect losses | None under the stated smallness quantifiers |
| Lemma 12 | right | Count filter and commutator powers explicitly and close by continuation | None |
| Lemma 13 | right | Freeze the bands, invert creation kernels by a positive semigroup and expand a single exponential in anchored coefficients | None |
| Claim 2 | right | Correct the pure part first, absorb mixed terms by heavy number, then use large-base stability | None |
| Claim 3 | right | Bound the actual slope and differentiated filtered legs, conjugate once and include dyadic rounding | None |
| Order of choices | right | Work backwards from required output moments, fix the last stability exponent before the elimination depth | None |
| Theorem E, conclusion 1 | right | Stop at the largest inactive-cut scale and compare with the product defect spectrum | None |
| Theorem E, conclusion 2 | right | Remove the comparison frame, restrict to the joined vacuum and concatenate the symmetric unjoined transports | None |
| Theorem E, conclusion 3 | right | Sector min-max, CAR overlap estimates, resolvent comparison and rest parity | None |
| Corollary on gates | right | Count labelled ends, match even cycles and sum principal local logarithms | None |

**Statement nn-gates (Theorem E with its three conclusions and the Corollary, as written in w2-nn.md) — right.** No failing line for this statement.
