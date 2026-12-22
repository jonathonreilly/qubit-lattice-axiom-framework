a0023ca7f29caea564514f64f79f3fda6fbf4f6b8704cdef7a4686b7ae36c0aa  SMG1-definitions.md
643224276d58f96274d2010c40c7c9719136fdd5bb2b990c8ea458b9e41a450e  w2-finite-range.md
a5fb23a1efaf51a12341f651c5d391479fb74fad84fbef3c7af2ce36203dbadc  w2-nn.md
53752ab7939c8038910b951c90f5593cc8df51060541955bd58f8a57755bb595  w2-tick.md
595a1e2e001ef93a62f5ae821ad8d5d7f932baec08c33adf4fde01d87e000c90  w2h.md
3302f77c9797f95796f6fb15d780f82240c3a59a1e7f2b9f0f0ba59c1a825a2f  tick_one_body.py

# Independent check of w2-tick.md

The hashes above are the requested command's output on the inputs. Line numbers below refer to those versions of the texts, by default w2-tick.md. I read all three base texts, including the proofs, before the tick text. I take Theorems D and E and Lemmas 1–13 as premises. I use the product comparison in the proof of E, which is stronger than a statement just about the gap. I use the definitions in SMG1-definitions.md, lines 1–6. The test program and output are controls only.

**Main finding.** The protected Hamiltonian and the local error bound work. Two qualifications affect the literal theorem. The tuning keeps the speed fixed but does not keep the residue in E.3 fixed. The submitted proof of F.3 chooses the order defining the state after the scaling exponent is specified. Below I give a further tuning if a common residue is required and a proof keeping the original state at fixed order. Neither version gives the exact fixed-law vacuum of SMG1.

I use positive even n, the antiperiodic fermionic translations of the base model, a nonnegative even truncation order N, and sufficiently small positive tau. I write D_site for the product-frame defect count called N in the base proofs. All estimates on extensive operators, unless specifically described as matrix or form estimates, are on interactions per coarse site, as in w2h.md 165–166. Constants can depend on the fixed model. In particular I do not take a small-step limit uniform in the heavy scale.

## 1. Hopping, gates and symmetries (19–29)

One can use parallel scalar paths, duplicating common prefixes, with an initial unshifted epsilon link on each. Insert the additional copy paths and their orbits **before** choosing epsilon and Delta in E. This changes the graph normalization and constants. It does not change the graph realization of the desired symbols, the triangular inverse at fixed path data, or the order of vanishing from R difference links. There is no need to modify a model after its constants have been used to prove a gap.

For one step of a path, the shift part joins b_k(y) to a_{k-1}(y plus or minus a unit vector). The b_k to a_k coupling and every constant part of the coefficient of a_{k-1} belong to h_0. Translation of an index is a bijection even at a twisted seam. Every shifted edge uses two labels used by no other shifted edge. A source with several children feeds only unshifted edges. This gives a stronger identity than is used in the text,
\[
 [h_i,h_j]=0 \qquad (1\le i,j\le 3).
\]
In particular no ordering of these three directions survives in the one-body product. The same holds after the Fock lift. Crossings of a cell boundary give coarse nearest-neighbour bonds. Internal shifts commute with all crossings in the same layer. Put each internal term on the unique incident edge of one parity matching. Even for n=2 the forward bonds have labels, and the two matchings remain separate. Twists contribute signs, not new sites. A matching also implements two on-site gates per matched bond.

Thus at most 14 layers suffice. The four outer on-site factors in (1) need four layers and the five shift factors need two each. On each matched bond the assigned pieces commute and have a bounded sum, with bound independent of n. After multiplication by their actual time weights they are inside the principal interval for small tau. Adding those Hermitian logs counts every term with its full weight. The answer is tau times the **tuned** q(h) plus tau times V_tau. With h denoting the original untuned E operator one must add tau q(delta V_kin). I distinguish h^0 and h^tuned below. The gates are even and individually Spin(10)-invariant by scalar paths, spin matrices acting on the two-component index, and equivariant substitution in the lifted invariant V. Matching covariance is by two cells, while recombining the commuting pieces restores every coarse translation of U.


**Fine translations and the negative rotation claim.** The ell and rho blocks are fine translation invariant. The f block has a coarse Fourier variable and no spatial fine translation was specified for its sites (E 59). One can act by fine shifts on the fine blocks alone, or state the assertion blockwise. There is no claim available about a geometric fine-site action on the full register lattice. This matters at 22, 44 and in the use of a band projector at 50. The separation is in the ell block. At the same energy there can be other zero bands in the decoupled rho and f chains.

The fixed ordered matching list distinguishes directions. But line 29's assertion of broken rotations of U does not follow and is false as a necessity. Write S_h for the sum of the three shift matrices. The precise middle product is
\[
 u=e^{-i\tau h_0/2}e^{-i\tau S_h}e^{-i\tau h_0/2}.
\]
Choose the proper cubic orbits of scalar paths, with spin lifts on ell and rho, and centre the cells (K odd). Use cubic cores, truncation balls and translated copies in the construction of I_D, and covariant on-site combinations. These choices are available from w2h 55–63, w2-finite-range 42–51 and E 61–71. The pairing intertwiner is invariant under the spin lifts. Both h_0 and S_h are then invariant, as is V. The velocity adjustment can be scalar by cubic symmetry, and one can average the linear jet solution below over the proper cubic group, including the action on the input legs. Hence U can commute with those rotations. This does not certify any further prescribed cell action. In particular the label “an NN-a circuit” at line 10 overstates what was checked. SMG1 line 1 requires a specified cell action and local gauge invariance, beyond this ungauged gate shape and global group symmetry.

## 2. One-body calculations (42–56)

**14(a).** I used the spectral subspace before diagonalizing its two spin states. On a fixed Brillouin zone the finite matrices have a common small-tau disk in which the product is within distance less than one of the identity. Its log divided by tau is regular at zero. Reversal of the symmetric product negates the log. Cauchy estimates, or differentiating the convergent series on a smaller disk, give h_tau = h^tuned + O(tau²) with any fixed number of momentum derivatives. This also holds relative to h^0 after tuning. There is no log of a large many-body matrix in this argument.

For the mirror, interchange paths with opposite shifts and negate the b labels. Each link matrix at -p changes to its negative at p. Antisymmetry between the two copies gives the same rule for the kinetic term. For the antiunitary, complex conjugation changes momentum and negates i, and J flips the conjugate Pauli matrices. This time each Hermitian matrix goes to itself at p, with the exponential parameter conjugated. Both operations thus give the inverse product. On returning to the Hermitian log the two signs are respectively minus and plus. The contour enclosing the entire ell light cluster stays separated for tau small relative to the fixed heavy gap and matrix bounds. For the bare inclusion I and that projector P use
\[
 A_\tau=P I(I^*PI)^{-1/2}.
\]
The Gram matrix remains uniformly invertible by E and compactness. This prescription intertwines both operations even at a degeneracy inside the cluster. On spin, a Hermitian scalar plus vector has scalar even and vector odd under the J relation, whereas the mirror (identity on the input) requires both odd. Thus the scalar vanishes identically, including at zero. These claims are right with the block convention above.

**14(b).** For an independent slope calculation let L(p) be the unscaled constraint row matrix mapping the a fields to the b fields, B(p) its kernel graph with bare component 1, and D the on-site kinetic matrix with the proposed real adjustment. At zero, \(B^* D B=0\). The exact zero vectors, with this bare component, have the columns
\[
 Z_\delta=\binom{B}{-\Delta^{-1}(LL^*)^{-1}LD B}\quad (p=0).
\]
Indeed the second row enforces the constraints and the first projects away the graph. Differentiating LB=0 gives
\[
 Z_\delta^*(\partial_j h) Z_\delta=\partial_j(B^* D B)|_0
 =-\sum_i(\mathbf1+\delta)_{ij}\sigma_i .
\]
Derivatives of a frame in this sandwich multiply zero. The Gram matrix is scalar by J on spin and equivariance on the 16. Its scalar is the positive graph norm squared plus an O(Delta^{-2}) correction with derivative of that same order for fixed path data and epsilon. The polar frame at zero uses the positive square root. The velocity Jacobian is therefore a nonzero scalar times the identity on matrices plus O(Delta^{-2}). Take Delta large enough once, before tau. The implicit function theorem gives a real O(tau²) adjustment smooth in tau². Uniform third derivatives and oddness give the cubic remainder. In the full cubic choice the same argument on scalar adjustments suffices. Line 28 counts three parameters while 51 actually allows nine. One can either say nine, or use diagonal adjustments in the presence of the half-turn symmetries (one common adjustment suffices in the cubic example). Arbitrary anisotropy cannot be removed just by counting three diagonal entries.

**14(c).** Take Taylor coefficients modulo total degree R. At infinite Delta the map from coefficients on the grid copies to one row of jets is multiplication by the nonvanishing normalization times a moment matrix with columns \((i d)^\beta/\beta!\). Its transpose has trivial kernel since a polynomial of degree less than R in each variable vanishing on the tensor grid is zero by successive univariate interpolation. The spin matrix entries are independent in this limit. Fix an invertible minor, then take Delta large for the C^{R} perturbation from the contour construction, then tau small. Its inverse stays bounded. These bounds can be very large in R and epsilon. This use of an infinite-Delta limit only proves an open condition at finite Delta.

Apply one such right inverse to the **linear** map taking a filtered leg to its jet. The map vanishes at tau zero by Lemma 9(b), including any shifts of a filtered field, and varies by O(tau²). The negative composite, divided by tau², gives bounded X_tau on the whole filtered span, respecting even linear dependencies. Use adjoints on creation legs. Spin(10) acts on a separate index. Taylor's integral remainder now gives every bound through order R on the stated ball, with constants independent of the torus. Insert these substitutions on the exterior symbols of E 84–89, preserving Hermiticity and parity. Only finitely many entries of a fixed on-site algebra change, so V_tau differs by O(tau²). The construction works on the continuous symbol before sampling. No interpolation on a possibly tiny finite momentum set is needed.


**Remark, 56.** The specific warning has a mechanism. For example take an epsilon path followed by R links with \(T=e^{ip_1}-1\) and observe the final a at the positive 1-face of a cell. In an E bond gate in direction 2 the forward crossing is absent, while the constant part of each such row is present with weight 1/6. In the zero-momentum graph the first a is epsilon and all the subsequent a's and the b's on this path vanish. The first contribution to the final a in evolution by this partial hopping comes along the unique shortest path of length 2R, through the successive b's. It is
\[
 \epsilon(-it\Delta/6)^{2R}/(2R)! .
\]
Here t is gate time. This is a calculation of a constant Taylor coefficient, equivalently the limit of small allowed momenta, not the assumption of a zero mode on a finite antiperiodic torus. Thus a leg in an insertion during a mixed gate need not retain its zero. It is the constant pieces of the difference that fail to cancel at zero. This calculation does not prove that a complete sum of insertions has a particular nonzero coefficient.

The first sentence as a necessity is **wrong**. For dedicated scalar paths, every shifted edge touches a b and a nonterminal a. V_tau uses only terminal a's, including the correcting copies. Consequently it commutes with all these shifts individually. For example use the alternative one-body palindrome with S_h/2 outside h_0, and retune by 14 for that palindrome. Its outer shift half steps and interaction half steps can be implemented together in bond gates, distributing the on-site terms over incident edges. Their factors commute, including at intermediate times. The same log, jet and protection arguments apply. One can even split a commuting subset of shifts off at the ends in this way. The sufficient requirement of the present proof is the factorization with a protected interaction at the chosen time origin. No general prohibition on mixed gates follows.

## 3. Effective evolution (60–78)

**(2).** In the finite CAR algebra the number-preserving lift is multiplicative at the unitary level, with a possible trace phase in the traceless convention. The one-body determinant identity gives \({\rm tr}\log u=-i\tau\sum_a{\rm tr}\,h_a\) by continuity along a small step starting at zero. Equivalently the two continuous lifts starting at the identity agree. This argument works at each n on the common one-body log interval, with no smallness condition on tau times the volume. Thus the middle factor is exactly the exponential used in (2). Palindrome inversion eliminates even powers in the formal series. For instance the cubic piece from expanding and taking the logarithm is
\[
 -[a,[a,b]]/24-[b,[a,b]]/12 .
\]
Setting either letter to zero removes every higher piece. For self-adjoint W all pieces before multiplication by i/tau are skew. The polynomial definition works for general even W as stated, without a Hermiticity conclusion in that generality. At W=V_tau each fixed polynomial has uniform rapid bounds, and (2) differs from q(h^tuned)+V_tau by O(tau²) at every spatial order. There is no use of convergence of the full BCH series in interaction norms.

**15.** I checked the estimate by scaling both letters at once while holding the two tau-dependent Hamiltonians fixed. Put \(D(x)=\sum_{j\le N+1}x^j Z_j\). The log derivative of the comparison exponential is
\[
 i\int_0^1 {\rm Ad}_{\exp(sD(x))}\,D'(x)\,ds .
\]
That of the product is a sum of single letters conjugated by the preceding factors. Their derivatives at zero agree through order N, by formal multiplication. For spatial estimates, a commutator of two even sums has only intersecting supports and takes finitely many additional moments (count centres within the sum of radii and use the union ball). Use the single-centre estimate of Lemma 8 for conjugations. A detail at 68 is that differentiating does **not** literally always add a commutator. One can hit an existing differentiated D. For l positive, \(D^{(l)}=O(\tau^l)\), or zero, and differentiating a conjugation inserts an integrated commutator with D'. Counting the total derivative order, including the original prime, therefore gives O(tau^{N+2}) for derivative N+1 of either log derivative. Inputs are rapid to any finite order for fixed N. The per-site Taylor remainder may be represented by the integrated interaction remainders themselves, since the lower coefficients cancel as operators. This avoids inferring small interaction norms from a finite-matrix Taylor bound.

The right error is generated on [0,1] by \(-iP^{-1}(K-K_N)P\), even and of the required size by Lemma 8. For a local B, bound the ideal evolved observable by shells around its original centre. Commutation of one shell of radius d with the error costs at most a constant times \((1+d)^3\) times the error's fixed moment norm, by summing intersecting balls. This estimate also holds for **odd** B since the generator is even. Lemma 8 at a fixed order, for instance order 4 with a sufficiently high input moment, gives a single time power q independent of N. Duhamel for one error and telescoping with the exact dynamics on the outside give
\[
 C_{N,r}\|B\|\tau^{N+2}\sum_{s=1}^{t}(1+s\tau)^q
 \le C_{N,r}\|B\|\tau^{N+1}T(1+T)^q .
\]
The inverse tick has a conjugated inverse error of the same order. This proves F.2, including t=0 and the expectation estimate in any eigenstate of H_F. It is a local bound, not an operator-norm bound on a whole extensive tick.

**16(a,c).** Split the one-body space into the selected light ball and its orthogonal complement. It is a reducing split even at band degeneracies in other blocks. Second quantization gives a sum on the factors, up to the common scalar convention. Exterior substitution into V_tau erases every selected leg. A commutator of the resulting even complement algebra with the free sum acts only in that algebra. Induction on the Lie word proves (a). If there are no allowed momenta in the cut, substitution is the identity, proving (c). The same reasoning during interpolation protects the common ball of radius mu/2. The auxiliary mass is outside (2).

**16(b), including contracted legs.** In physical coordinates the nontrivial part of the cutoff is \(A_\tau(\cos\alpha-1)A_\tau^*\) on ell. A differentiated annihilator row is exactly
\[
 w_\tau^* A_\tau\,\partial_t(\cos\alpha)\,A_\tau^* ,
\]
with the adjoint rule for the opposite leg. Here t is the interpolation variable. Neither q(h_tau) nor the basis is varied. All rho and f rows have zero derivative. On rescaling \(p=\mu z\), each fixed z-derivative of this row is O(mu^R) on fixed support. For orders above R use the extra chain-rule powers of mu and smoothness of the fixed symbol. Integration by parts gives an infinite-lattice kernel bounded by \(C_m\mu^{3+R}(1+\mu|y|)^{-m}\), and similarly with R replaced by zero for the ordinary bump. Signed periodization only decreases the bound on absolute moments measured with torus distances. Thus the differentiated row has moment k bounded by \(C_k\mu^{R-k}\), stronger than 78 needs.

For clarity, the reason no loss proportional to N occurs is a connected sum estimate. Keep the original centres, the offsets of all legs and all CAR contraction deltas. Each bracket of even monomials cancels the term with no inter-factor contraction. The remaining graph on the original factors is connected. Root a spanning tree at one centre. For fixed offsets the tree deltas determine the other centres, up to bounded site labels. Further deltas can be bounded by one. The radius about the root is bounded by a constant times one plus the sum of absolute offsets, **including contracted offsets**. Bound its k-th power by a sum of single k-th powers with a constant depending on the word and degree. All other sums cost only zeroth moments. Either the marked derivative pays the k-th moment or it pays mu^R and another leg pays mu^{-k}. This also bounds a scalar term when no external leg remains. Combinatorial constants and polynomial degrees can grow with N, but the exponent need not. One may use \(P_k=k+1\) in both estimates. Exterior symbols matter here. Expanding internal contractions does not give permission to replace every filter in an already contracted coefficient by a cut filter. The actual substitution differentiates only surviving legs. I find no missing unfiltered light coupling in (2). The raw uncorrected row, an interaction inserted inside a partial hopping, and the exact error evolution Y are three places where the same inference would be unjustified.

**16(d).** At a fixed cut, vary the band projector as well as the symbol, the lift and the mass when present. In any prescribed moment the difference of the two cut kernels is O_mu(tau²) by the contour and smooth multiplier estimates. Substitute one difference at a time and bound the finitely many higher words using their explicit powers of tau. The comparison is to the **original** E cut on its original band. This gives (d), without uniformity as mu tends to zero in that difference estimate.


## 4. The comparison and the order of choices (82–93)

**Choice.** The exponents can be fixed before R and N. Here is one ledger, allowing slack. Let c be the order in Lemma 5, p(k) a sufficient order in Lemma 8, j at least p(c) and greater than 4, l=j+8 and d=p(l). Take the P_k of 16(b) increasing, at least k+1. On a protection interpolation at scale mu use a gap threshold gamma mu, with gamma a small fixed multiple of b. Write F for the quasi-adiabatic generator and Y_0 for the insertion plus its commutator with the Hamiltonian. One can use
\[
 \|F\|_l\le C_N\mu^{R-A},\qquad
 A=P_d+dP_d+d+1,\qquad
 \|Y_0\|_j\le C_N\mu^{R-A-P_l}.
\]
Indeed one power P_d is from the insertion, d powers from the evolution bound, and d+1 from the filter moments. The commutator estimate uses the extra spatial orders for overlapping balls. The joined mass has moments O(mu^{1-k}) at scale comparable to mu. It commutes with this insertion throughout its evolution, so it can also just be dropped there.

Conjugate by the **whole** time-dependent product frame once. Generator norms through j bounded by \(C_N\mu^{-j}\) and duration \(C_N(1+|\log\mu|)\) cost at most \(C_N\mu^{-j^2-j}\) at order c. Thus \(P''=A+P_l+j^2+j\) suffices, enlarging fixed orders if necessary. Subtract the derivative of the ground energy as a scalar density, bounded per site by the insertion estimate in the moving frame. The derivative annihilates the reference vector while the gap is open, so Lemma 5 gives the stated form bound. No iteration of the map p over scales or BCH degrees is needed.

For this count one can do the estimates in the **fixed E band coordinates**, prior to applying the evolving part of the frame. The last change of coordinates in E 127,134 is a smooth canonical transformation, not assumed to be a bounded-time Hamiltonian evolution. Composing it with the individual legs in 16(b) adds bounded moments and preserves the marked small factor. This gives the estimates also in those coordinates. Compute the generator estimate in physical coordinates too for the final small transport. No assertion that every band transformation is an evolution is needed.

Keep all E order and crossover requirements, including the strict inequality containing its delta in E 138–142. Choose R to meet those and \(R>P''+12\), then r,D, path data, epsilon and Delta as in E, with the extra open conditions of 14. The unchanged order counts permit the extra paths. Fix a sufficiently small mass coefficient a and ensure v>8a with slack. This is available by the graph formula with epsilon small and Delta large, or by choosing a smaller at the outset. A bare assertion v>0 alone would not imply the particular inequality at 88 for an arbitrary independently fixed a. The one-body small-tau interval and tuning do not use N.

**Start and possible circularity.** For fixed N first bound the coefficients of the finite words on this one-body interval. In E's frame the scale-mu_s difference of the joined operators is O_{N,mu_s}(tau²) in every needed norm. The mass is transported by A_tau in both particle and hole slots, so it too has this bound. Compare before centring, then subtract each new ground energy. E Claim 3 supplies an actual product lower bound; E.1 by itself would be insufficient. At the fixed start the frame has rapid locality uniformly in n, with finite-order costs polynomial in 1/mu_s for the orders in the induction. This follows by following the E frame from its crossover, retaining its single band map and the appended Kato and filter steps. Lemma 6 applied in this frame gives b/16.

There is a useful qualification to “chosen below” at 86. A new arbitrary constant depending on mu_s in the subsequent loss estimate would spoil the inference at 89. In the old E frame use the straight perturbation path of length one, with insertion of size \(C_{N,\mu_s}\tau^2\). Lemma 8 and the gap filter in Lemma 6 bound the additional generator through j by \(C'_{N,\mu_s}\tau^2\), independently of the gap bootstrap, for tau small enough. Require this to be at most 1. The old E frame already has the requisite bound at smaller scales from its mass rotations of size \(O_k(\mu^{-k})\), small protection generators and fixed crossover frame. Budget one added unit of time and generator size 1 at the start and for each subsequent small protection step. Now all constants in the above ledger can be set **before** mu_s. Choose a dyadic mu_s at most mu_* meeting the smallness at 89 and any fixed local dispersion constraints, then decrease tau_N for this start. The model and U have not changed. These are bounds through finitely many orders only. For each fixed N, rapidity of H_F at all orders on that same interval follows separately from (2).

**Induction.** In the canonical psi coordinates the J-rotated hole block is the opposite particle block. With no scalar tilt the mass anticommutes with the kinetic matrix, and the absolute value is the scalar
\[
 \sqrt{|d_\tau(p)|^2+a^2(\mu')^2\theta(p/\mu')^2}.
\]
On the inner eighth the mass halves, and outside that eighth on the affected ball the old mass is at most the kinetic magnitude. The latter follows from the uniform slope and cubic bound, for small enough mu_s. The new energy is at least half the old throughout. The rotation along the straight mass path is smooth on scale mu with gap of order mu where varying, and identity off the affected ball. It maps the old vacuum to the new one. The centred inequality after rotation loses at most a factor two, precisely the change in scale.

In the protection step the common low factor is free, and the perturbation and filter live on the rest. While the joined gap exceeds gamma mu, transport the ground projection, so the derivative in the moving frame annihilates the product vector. The ledger gives a loss at most \((b/1000)\mu^{12}D_{\rm site}\) after choosing mu_s. The decrement in the coefficient of the new scale is at most \(2(b/1000)\mu^{11}\). The sum leaves, for instance, b/32 from b/16. Taking gamma smaller than b/128 keeps the bootstrap away from its stopping point. The bound on F also closes the generator budget. These arguments include an empty protected ball or empty varying annulus.

**Conclusion 1 and F.1.** Choose the largest dyadic scale at most mu_s with twice the scale strictly below the minimum momentum. It is bounded below by a positive model- and N-dependent constant times 1/n, also when capped by mu_s. The mass and cut are absent. This proves the finite-torus gap and uniqueness. The character of Spin(10) is trivial.

There is an extra point for translations. Uniqueness alone gives an invariant state and can leave a nontrivial momentum of a vector. With the usual vacuum-fixed twisted translations, the absolute vector assertion can also be obtained from the proofs. The initial on-site product has definite site parity. A coarse unit shift permutes n² rows of length n, so all fermionic permutation signs cancel for even n, as do signs from crossing the seam. The uniform Kato frame, equivariant W at fixed reference for **translations**, and the final ground-state continuation in C and D commute with translations or give translation-invariant gapped paths. The good register sector in E uses the uniform one-f-particle embedding, with the same row-sign count. In the band description the filled heavy vacuum contributes the determinant of translation on whole bands of constant rank. The product of the phases over the antiperiodic momentum grid is one (pair opposite momenta, or use the same row count). The particle and hole basis changes intertwine translations on the fields. E's removal of heavy creation can be chosen translation covariant by its convolution and energy-denominator construction. Before restoring its remainder the mixed terms kill the heavy vacuum. The small-perturbation paths then preserve the ground character. All masses pair opposite momenta, and the cut, mass and start paths in F preserve translations and have a simple isolated ground line. The discrete translation character is constant on each such path. This supplies the additional assertion with this convention, without assigning a physical meaning to an arbitrary rephasing of translation implementers.

For the relative comparison let J_0 be the common centred joined light Hamiltonian of one protection step and R(t) the centred rest. The initial moving frame maps a product count times \(c\mu\) below \(J_0+R(0)\). Integrate the form loss, bound the count by the **initial** comparison divided by \(c\mu\), and remove that frame. Only the rest transport remains. Testing on the vacuum of J_0 gives a comparison of the two rest Hamiltonians with factors \(1\pm C_N\mu^{11}\). Also the initial rest has a unique vacuum with gap at least \(c\mu\), by restriction of the joined gap. Restore the common unjoined light Hamiltonian. This step requires no factorization of the product frame. Compose from mu down to the first scale with no cut. The errors sum geometrically. Allocate time \(\nu/(2\mu)\) to the step at scale nu and pad the interval if necessary. Its \(O_N(\nu^{12})\) generator then satisfies the required \(C_N\mu^{10}\) bound through j on the unit interval. It commutes with Spin(10) and translations because it can be computed with the unjoined Hamiltonian. In particular the comparison really gives E.2, with a transport I denote by D_mu, for the truncated F Hamiltonian.

At scale \(\mu\asymp L^{-1/2}\) (dyadic), min-max in each symmetry sector excludes the rest in every fixed rescaled energy window and the relative dispersion error is \(O(\mu^2)\). Comparison is with the free spectrum on the same rescaled box, with momenta relative to the vacuum. The relative form bound gives a norm bound \(O_N(\mu^{10})\) between the two resolvents at -1 after multiplying the centred operators by L, by monotonicity of inversion. Continuous functions vanishing at infinity follow by polynomial approximation in the resolvent. This applies to Fourier transforms of time tests. For an odd linear field smeared with an l² vector, a generator shell commutator has norm at most its local norm times twice the l² weight in the shell ball. Squaring the sum via the odd anticommutator leaves only overlapping balls and costs \(C(1+r)^3\) after taking the square root. Summing shells at j>4 gives \(O_N(\mu^{10})\) times the l² norm for the field change under D_mu. In the comparison vacuum the odd rest part excites only energies at least \(g_0\mu\). Thus the two-point limit for H_F follows as in D and E. The residue is the squared bare overlap at zero, scalar by J and Spin(10), positive by the polar construction, at most one and \(Z_\tau=Z+O(\tau^2)\). All this is uniform in n and sufficiently small tau at fixed N. Conclusion 2 was proved in 15.


### Uniform estimates versus a common residue in F.1

Line 33 imports **all** of E.1–3 “with constants independent of tau, n”. This is correct for the comparison constants and the speed. If it includes the residue Z stated in E.3, it is **wrong for the tuning given**. Line 96 only uses convergence of \(Z_\tau\). The distinction is real. Here is a calculation at zero momentum using the continuous symbol. It tests a coefficient of the scaling limit and does not insert a forbidden finite-volume momentum.

Divide the ell hopping by Delta and put \(s=(\tau\Delta)^2,\ \gamma=1/\Delta\), keeping epsilon fixed. Write X=A+B for the constraint matrix **including epsilon**, B its shift part. In this paragraph let L and K_b be the lower off-diagonal blocks of X and B in a,b order. At gamma zero the logarithmic Hamiltonian in these units is
\[
 X+s[X+B,[X,B]]/24+O(s^2).
\]
It is off-diagonal for all small s since the a,b grading inverts the palindromic unitary. Thus the surplus a band is exactly flat at zero for every p when gamma is zero. In particular the effective velocity in original units, obtained by dividing by gamma, extends smoothly to gamma zero. By 14(b) its adjustment Jacobian stays invertible there. The tuning in 51–52 therefore has bounded s-derivative as gamma goes to zero. Its contribution inside the rescaled matrix is multiplied by gamma.

At gamma zero take the zero graph column G with bare component one at s=0, suppressing spin. Write a dot for the s derivative of the graph with that same bare component fixed. With \(r=L^* K_b G\), application of the double commutator to the zero vector gives
\[
 24 L\dot G=-Lr+L K_b^*K_b G-2K_b r .
\]
On each dedicated scalar path denote by \(1,\ldots,d\) the initial a labels with amplitude epsilon before the first zero factor, or through the end. Let \(s_j\) be one if the outgoing link from label j has a shift, zero otherwise, with \(s_0=0\). Set \(s_d=1\) if the next link is the first difference, zero for an end or a zero link. On this prefix \(r_j/\epsilon=-s_{j-1}+s_j\,1_{j<d}\). Inverting the triangular rows by summing from the root gives
\[
 24\dot G_j/\epsilon
 =s_{j-1}+s_j\,1_{j=d}
   +2\sum_{i<j}s_i(1-s_{i-1}),\qquad 1\le j\le d .
\]
All contributions to \(\operatorname{Re}G^*\dot G\) are nonnegative and a nonzero-displacement unfiltered copy gives a strictly positive one. Later zero-amplitude entries contribute nothing. The derivation also works with duplicated prefixes. Thus the squared norm of the bare-normalized column increases to first order in s. The residue, its reciprocal, decreases. By smoothness this persists for fixed epsilon and sufficiently large finite Delta, with the velocity tuning in 51–52. By the small transport of E.2 the interaction cannot restore the lost residue in the scaling limit.

**Repair.** Specify “uniform comparison constants, fixed v, and \(Z_\tau=Z+O(\tau^2)\)” in F.1. That suffices for F.3. Even an exactly common residue can be obtained with one more adjustable kinetic coefficient. Before fixing the model duplicate a nonzero sine-copy pair (and its cubic orbit), with identical dedicated paths, and split its coefficient between them in proportions t and \(1-t\), initially \(t=3/4\). Vary t near that value. The graph kinetic symbol is unchanged. At p=0 the b component of the exact zero vector in 14(b) solves \(L^*b=-D B_{\rm graph}/\Delta\), with D the kinetic matrix. The opposite terminal sources from each mirror pair cancel at the common root. Back substitution gives opposite, nonzero amplitudes down those two paths, proportional to that pair's weight. Choose a dedicated pair with no other term on those terminals. Hence the contribution to the squared norm is a positive constant times \(\Delta^{-2}(t^2+(1-t)^2)\), with nonzero derivative. At tau zero the ratio of the velocity matrix to the residue is exactly \(\mathbf1+\delta\), independently of t. The joint Jacobian for this ratio and the residue is invertible. The implicit function theorem at fixed finite Delta now keeps both fixed with O(tau²) changes. The constants may depend strongly on Delta, which is permissible. This additional adjustment is absent from the written proof.

## 5. Two time scales and the quantifier in F.3 (31–38, 95–97)

**What the submitted proof proves.** Set \(H_m=H_F[V_\tau]\) truncated at even order m in (2), and write \(\Omega_m\) for its ground vector, suppressing n and tau. All these truncations are for the same U. For any fixed eta choose an even m with \(\eta(m+1)>q+5\). Then lines 95–97 work with \(\Omega_m\). The displayed bound there is conservative. The two l¹ sums give \(L^3\) and the time factor costs at most \(C L^{1+q}\) times a polynomial in the scaled time. Even using l² on the unevolved field is possible. The rounding estimate follows from the odd overlap bound for the Hamiltonian, and negative times from the inverse error. This gives convergence after Schwartz testing. Constants may depend on m but m is fixed before sending L to infinity.

**Failing inference for the literal order.** F states “for every even N” and then 3 says “any fixed eta”. In (2) that N defines the state. Line 95 chooses N after eta. For example for fixed N and \(\eta=1/(2(N+1))\), even the local bound with q set to zero grows at time L. Replacing the state by a higher-order ground state is not justified by this bound, by norm closeness per site, or by the \(c_N/n\) gap. This is a failure of the proof, not a counterexample to convergence. If 3 is intended as a separate consequence with N chosen for eta, say so explicitly. The same distinction applies to the phrase “any power” in 38. The bound for a fixed N covers \(T=o(\tau^{-(N+1)/(q+1)})\) for vanishing error, and one can choose N for any prescribed power.

### Repair that retains the original state even for the literal quantifiers

The following is an additional argument. It uses both the joined product bound and the small unjoined transport. In particular it does not require uniformity of the constants as the truncation order tends to infinity.

Fix N **first**, then eta. Choose an auxiliary even m sufficiently large as above. F.2 at order m replaces the dynamics of the tick by that of H_m in the original state \(\Omega_N\), in the smeared two-point function. The estimate is in operator norm and changes no state. Let
\[
 \xi_t=e^{-itH_m}\Omega_N,\qquad
 e(\xi)=n^{-3}\langle\xi,(H_m-E_m)\xi\rangle .
\]
The states of these vectors are translation invariant, and uniformly for all real t
\[
 e(\xi_t)=e(\Omega_N)\le 2 n^{-3}\|H_m-H_N\|_{\rm op}\le C_{m,N}\tau^2 .
\]
This follows by the variational principle and the per-site bounds. A bound on total excitation probability would not follow.

**Local consequence of the product bound.** For any translation-invariant states with this vanishing energy density, expectations of every bounded even observable on a fixed ball approach those in \(\Omega_m\), uniformly over time and translates. Here and below the observables may depend on n and tau with fixed support and norm bounds. To prove it, choose an auxiliary small dyadic lambda **fixed** for the moment. In the D_lambda coordinates of H_m the rest energy density is at most \(2e(\xi_t)\) by the relative form bound. Discard the free factor \(|p|\le\lambda/2\) and insert the joined vacuum there, keeping the rest marginal. The resulting state has joined energy density at most \(2e(\xi_t)\). For the true ground vector the same operation gives the exact joined ground state.

Two estimates justify using these replacements on a local observable. First, conjugation by D_lambda changes a fixed local observable by \(O_{\rm ball}(\lambda^{10})\) by one commutator estimate. Second, projecting each local fermionic leg to the rest changes it in norm by \(O(\lambda^{3/2})\), since the fraction of allowed fine momenta in the ball is at most \(C\lambda^3\). The antiperiodic lower cutoff gives this even on small tori, where the set can be empty. Expanding in the finite local CAR basis therefore bounds the cost of resetting the free factor by \(O_{\rm ball}(\lambda^{3/2})\) for either state. The reset is translation invariant. Even rest observables are unchanged by it.

For fixed lambda, take the joined product frame. The transformed state has mean defect density at most \(C e(\xi_t)/\lambda\). A fixed physical ball observable in this frame can be approximated to any fixed accuracy by a larger ball observable, uniformly in n and small tau at that lambda. This uses the smooth band map on the finitely many input legs and Lemma 8 for the evolutions. For a ball of fixed size, the probability of any defect is bounded by the sum of the individual defect expectations there. Local distance from the pure product marginal is bounded by twice the square root of this probability. One can average over translates and use Cauchy–Schwarz if the frame is not translation covariant, since the frame approximations are uniform about the respective centres and the original reset states are translation invariant. At fixed lambda, let the energy density go to zero, then the localization error to zero. Finally let lambda go to zero. This proves the local consequence, with no interchange requiring a quantitative rate in lambda.

**Low part of the measured field.** Use a smooth cutoff equal to one near zero and supported in a small fixed momentum ball, times the full light projector of h_tau. Split ell into this part and a uniformly rapid odd remainder b. The remainder has exactly zero component on every sufficiently small protected ball. For Schwartz smearing at scale L the first part can be restricted to \(|p|\le\nu/2\), dyadic \(\nu\asymp L^{-1/2}\), with o(1) norm cost. Integrating 16(b) and summing the dyadic tail to 16(c) gives, for a fixed order \(k>4\) with \(R-P_k>2\),
\[
 \|H_i-H_i[W_\nu]\|_k\le C_i\nu^{R-P_k},\qquad i=N,m .
\]
Here the bracket indicates the same truncation applied to the cut interaction. Under either cut dynamics this restricted field evolves by the **same** free symbol and keeps its l² norm. Duhamel with the uncut difference, using the odd overlap estimate on that freely evolved linear field, costs at most \(C_i |t|\nu^{R-P_k}\) times the l² norm. At \(t=Ls\) this vanishes after testing. Thus on this part one can use H_N dynamics in \(\Omega_N\), where F.1 applies. This step needs no rate of local relaxation.

**Remainder at long times.** This is where just estimating the energy density of the state would leave a gap. Let \(b(w_L)\) denote the smeared remainder. For a second fixed small dyadic scale u choose a real Schwartz function g of integral one, with Fourier support in \([-u^2,u^2]\) and L¹ norm bounded independently of u (rescale one fixed function). Put
\[
 B_y=\int_{\mathbb R}g(r)\,\alpha_{H_m}^r(b_y)\,dr,\qquad B(w_L)=\sum_y w_L(y)B_y .
\]
Replacing \(b(w_L)\) by \(B(w_L)\) under a scaled-time test f costs at most
\(C\|f'\|_1 L^{-1}\int |r g(r)|\,dr\), by shifting the test and using the uniform CAR norm. This tends to zero at fixed u. The B_y are odd with uniformly rapid tails for fixed u by Lemma 8 and the moments of g.

In the ground state of H_m both \(B(w_L)\) and its adjoint create only energies at most \(u^2\). More precisely the time average on the vacuum acts by the Fourier multiplier on \(H_m-E_m\). Conjugate by D_u. The bare \(b(w_L)\) changes by \(O_m(u^{10})\) in norm and, before this small change, takes the comparison ground vector entirely into the excited rest sector, by oddness and the definite parity of the unique rest vacuum. If Q is the spectral projection of the transformed centred H_m onto \([0,u^2]\) and P is the projection onto excited rest, the form bound gives
\[
 \|P Q\|^2\le 2u/g_0,\qquad \|Q P\|=\|P Q\|.
\]
Thus \(\langle\{B(w_L)^*,B(w_L)\}\rangle_{\Omega_m}\le C_m u\) for bounded test norms. This argument includes the adjoint and avoids any estimate inversely proportional to the finite-volume gap.

For fixed u the same anticommutator expectation in \(\xi_t\) differs by o(1), uniformly in t. Indeed \(\{B_y^*,B_z\}\) has a summable bound in the separation by odd locality. Beyond a fixed separation the sum weighted by \(|w_L(y)w_L(z)|\) is bounded by the summable tail times \(\|w_L\|_2^2\). For the remaining separations approximate by fixed-ball observables and apply the local consequence above. This proves the assertion without multiplying a local error by the volume of the support of the test. Cauchy–Schwarz now bounds a correlation with one such averaged insertion by \(C_m\sqrt u+o(1)\), since the other smeared field has bounded norm. Send L to infinity and then u to zero. The same estimate holds with H_N in its own ground state. Consequently the tested high contribution vanishes and the low comparison proves F.3 **for the original fixed N**. For two independent time arguments apply the averaging to the time of the high insertion and use the same bound on the evolved vector at that time. Products of space and time tests suffice by the uniform smeared CAR bounds and Schwartz approximation.

This repair uses no equality of the different ground states. It is more than the rounding or summability details omitted at 95. A shorter repair of the written proof, at the price of a weaker formulation, is to move “for any fixed eta” before the choice of N in conclusion 3.


**Identification with the target.** Use a centred box, or antiperiodize the rescaled Schwartz tests. Their l² difference on the box tends to zero as Kn/L tends to infinity. No growth rate beyond that is needed. For the periodized tests, Fourier summation gives a Schwartz tail in Lp, including the ordinary sampling aliases, and mesh \(2\pi L/(Kn)\to0\). In the ordering \(\langle\ell(x,t)\ell(0,0)^*\rangle\) the unfilled projector tends to \((1-\widehat p\cdot\sigma)/2\) and the phase to \(\exp(i(p\cdot x-v|p|s))\) in rescaled momenta. The other ordering in 95 has the occupied projector and opposite time frequency. They are not identical distributions. The direction singularity at zero is bounded with vanishing small-ball weight. Spin(10) gives the identity on the 16. These facts give the stated Z and v **in fine units**. The nearest-cell prescription in SMG1 line 5 can be treated by weighting samples by the volume of the sampling cell. In fine coordinates the noncentral aliases of a fixed sublattice, e.g. step 2K, are in the time-suppressed rest (take the smooth low cutoff smaller than the alias spacing), and the central Fourier weight is unchanged. Using the exact integral over a sampling cell instead of its midpoint weight changes the normalized test by o(1) in l². If x is instead measured in coarse sites and one uses one bare fine field per sampled cell, the change of momentum \(p_{\rm coarse}=Kp_{\rm fine}\) gives speed v/K and residue \(Z/K^3\) at the same time scaling. In all cases time in F.3 includes the extra \(1/\tau\). This is a varying-law, finite-box limit, not the fixed-law definition in SMG1.

For a relative-coordinate distribution with one insertion anchored at a fixed site one can average the anchor over its exact translation orbit. Use a compact smooth weight of integral one, normalized by its sampled sum. Translation invariance leaves the answer unchanged and turns the two-space test into a constant times \(L^{-3}\rho(x/L)f((y-x)/L)\) on the two sampling lattices, with fixed cell-volume factors. This is a Schwartz test in both variables. Thus the two l² smearings suffice even for this reading of the target.

## 6. Scope of the claims (10, 38, 99–105)

**Orders and units.** The per-unit-time local error at fixed times has order \(O_N(\tau^{N+1})\) for the N-dependent state. This gives arbitrarily high prescribed powers with a choice of truncation. It does not as written give an error smaller than every power for each fixed state family in (2). One could diagonalize orders for that particular purpose. For instance choose decreasing thresholds tending to zero so that at order 2j the local error for radii and bounded time intervals up to j is at most \(\tau^j\) below threshold, then use successive orders on successive intervals. Exact stationarity still does not follow. Quasienergy folding allows resonances near energy difference \(2\pi/\tau\) when the total bandwidth is large. No lower bound on such processes, or proof that they vanish, is given.

Line 38's comparison of H_F with H_U has the wrong units. The established estimates are
\[
 H_F-H_U/\tau=O(\tau^2),\qquad \tau H_F-H_U=O(\tau^3).
\]
As written \(H_F-H_U\) tends at fixed volume to the nonzero E Hamiltonian, already visible in a shift matrix element. This is a real false statement. Even the corrected orders are interaction estimates. They do not identify or distinguish ground vectors. The sentence withholding E for this H_U is accurate as a description of the proof.

### Testing the separate ground-state assertion

Lines 38 and 103 assert actual noncoincidence. The text gives no argument for it. It is stronger than what is needed. The safe replacement is “No common R-GEN ground state and tick-stationary vacuum is established.” In fact for the model one can justify noncoincidence by a separate heavy-band calculation. I include it to distinguish a lack of proof from a false physical conclusion.

Use the allowed unbranched scalar paths, in particular an unfiltered copy with nonzero displacement (the grid includes a unit vector). Write A and B here only for the on-site and shift parts of the **unscaled constraint hopping** with epsilon set to zero, and X=A+B. Do this on all paths. The epsilon-zero operation here is on the constraint matrix alone, never on the singular coefficients of V or the kinetic term. For the actual model first take epsilon small and fixed, then Delta large, then tau small at fixed N. The per-site estimates at any fixed required spatial order are
\[
 \frac{H_U}{\tau\Delta}=q(X)+O(\epsilon)+O_\epsilon(\Delta^{-1}),\qquad
 \frac{H_F-H_U/\tau}{\tau^2\Delta^3}
   =\frac{q(C)}{24}+O(\epsilon)+O_\epsilon(\Delta^{-1})
      +O_{\epsilon,\Delta,N}(\tau^2),\quad
 C=[X+B,[X,B]] .
\]
Indeed apply the cubic formula to the exact merged shift palindrome. The change of the tuned linear term cancels. Any cubic term from the outer interaction palindrome contains V and hence at most two large hopping factors. This also works if N=0, when that cubic term is absent. These bounds on the errors suffice after one commutation with a fixed finite-range quadratic observable.

On the selected path, all links after the initial one are pure shifts or constants since their scalar product gives an unfiltered exponential. At each momentum remove the phases and signs down the open path. In the order \(b_1,a_1,b_2,a_2,\ldots,b_m,a_m\), X is the adjacency of the length 2m path with unit weights and B selects a nonempty subset of the even-numbered edges. Let \(P=1_{X<0}\) there. For the simplest two-link unit copy the lower off-diagonal block of X in a,b ordering is \(I-E_{21}\) with an appropriate gauge, with polar unitary \((2I+J)/\sqrt5\), \(J=E_{12}-E_{21}\). The corresponding block of C is \(2(J-I)\). Multiplying it on the left by the adjoint polar unitary gives \(2(3J-I)/\sqrt5\), which is not Hermitian. Thus \([P,C]\ne0\).

Here is a check independent of minimal path length. In the positive path gauge let \(b_i\in\{0,1\}\) indicate the selected edges, zero on odd and missing edges. The only upper entries of C are
\[
 C_{i,i+1}=2(b_i-b_{i-1}-b_{i+1}),\qquad
 C_{i,i+3}=b_i+b_{i+2}-2b_{i+1}+2b_i b_{i+2}.
\]
These follow by multiplying the tridiagonal matrices. For \(S=\operatorname{sign}X\), nearest entries are positive and \(S_{1,2j}\) alternate starting positive with strictly decreasing modulus. To see this, integrate \((2/\pi)\operatorname{Re}(X-it)^{-1}\) from zero to infinity. Tridiagonal inversion gives the first-row entries of the integrand before the factor \(2/\pi\) as \((-1)^{j-1}d_{2m-2j}/d_{2m}\), with \(d_0=1,d_1=t,d_l=t d_{l-1}+d_{l-2}\). The adjacent entries are \(d_{i-1}d_{2m-i-1}/d_{2m}\). Let k be the first selected edge. For k>2, \([S,C]_{1,k-1}=-2(S_{1,k}+S_{1,k+2})\ne0\). For k=2,
\[
 [S,C]_{1,3}=2S_{12}-2(1+b_4)S_{14}-2b_4 S_{16}
                   +2S_{23}+2S_{43}>0
\]
with nonexistent terms zero. Hence \([P,C]\ne0\) throughout. As an arithmetic control I also formed the brackets by direct matrix multiplication and S by the sine eigenbasis for all 247 nonempty shift patterns with \(2\le m\le8\). All entry identities passed and the minimum absolute tested commutator entry was 0.008519764288. This was one inline standard-library Python process, with thread bounds set to one and no file output. The proof uses no numerical lower bound.

Take the one-body test \(O=i[P,C]\) on just this path, zero elsewhere, undoing the gauge. It is finite range since the gauge entries are fixed shift monomials. In the filled path sea,
\[
 {\rm tr}\,iP[C,O]=\|[P,C]\|_{\rm HS}^2>0
\]
per momentum. This survives in **any** ground state of H_U. Indeed the first per-site estimate and the variational principle bound its excess q(X) energy per cell by \(O(\epsilon)+O_\epsilon(\Delta^{-1})\). The selected path has a fixed gap about zero, and the other paths cannot lower their energies below their minima. Thus the density of holes below and particles above zero on this path is of the same small order. If G is the restricted one-particle density matrix, \(0\le G\le1\), then
\[
 {\rm tr}(G-P)^2\le {\rm tr}\big(P(1-G)+(1-P)G\big).
\]
Hilbert–Schmidt Cauchy–Schwarz after dividing the extensive trace by the volume makes the commutator expectation error at most a constant times the square root of that density. The second per-site estimate controls all other contributions. At the indicated choices of constants the expectation of i times the commutator of the scaled difference with q(O) is therefore nonzero per cell, uniformly in n. It would vanish in a common eigenvector. This proves the negative assertion for an allowed choice with the stated order of smallness. It is **additional** work, not a consequence of the size of the BCH error or a proof that the actual tick lacks stationary states.


**Free ticks (102).** There is a correct obstruction in the intended isolated-node setting, with qualifications on the wording. I checked the topology directly. For a finite-range translation-invariant free update with a finite cell the Bloch matrix U(z) is Laurent polynomial. The Laurent adjoint with inverted variables is its inverse identically, by uniqueness of Fourier coefficients. Hence U is invertible on the entire complex torus. Choose a fixed row permutation so that all leading minors are nonzero at one point by pivoting. Choose weights w so that each of these finitely many Laurent polynomials has a unique largest weight monomial. Deform the integration torus by \(z_j\mapsto t^{w_j}z_j\) for t from 1 to a large positive value. Invertibility persists, and at the end all leading minors are everywhere nonzero by dominance. Global triangular elimination and contraction of the unit triangular factors reduce the map to a diagonal one. Its three-dimensional winding is zero since the cube of each diagonal logarithmic one-form vanishes. Constant permutations do not matter. This checks the winding assertion even when there are one-dimensional shift windings.

To infer a Weyl count at a phase, suppose the spectrum there consists only of isolated Weyl crossings with no other states at that phase. Cut the log at the phase off small balls around the crossings. The log contracts the exterior to a constant. On a shrinking bounding sphere compare this log with the local smooth log using a cut on the other side of the crossing. The two differ by \(2\pi i\) times the projector onto the crossing branch on one side of the cut, up to smooth blocks extending over the ball. Equivalently insert the transition cylinder \(1+(e^{2\pi it}-1)P\) between the contractions. Substitution into \({\rm tr}(U^{-1}dU)^3/(24\pi^2)\) gives the first Chern number of P on the sphere up to a common orientation sign, using \(P\,dP\,P=0\). Smooth extending blocks have zero flux. For a Weyl cone the sphere map is the normalized linear velocity map with degree the sign of its determinant. Thus the charges sum to zero. For complex charged fermions apply this to a conserved linear symmetry block, e.g. the 16 block, so that redundant conjugate holes are not counted as independent mirrors.

An unrestricted reading as a sum over Weyl **points** at every phase even in the presence of other sheets of spectrum is false. For example the Laurent unitary
\[
 e^{ix}e^{3ix\sigma_1}e^{iy\sigma_2}e^{iz\sigma_3}
\]
has degeneracies when the three angles \(3x,y,z\) are all multiples of pi or all odd multiples of pi/2. This follows by setting the two transverse Pauli coefficients to zero first. At eigenvalue +1 only the first class contributes, with \(x=0,\pi\) and \(y=z=0\) or \(y=z=\pi\) modulo periods. All four have the same Pauli velocity matrix up to the common log sign, diag(3,1,1), and tilt of magnitude one along x. Yet at \(y=z=0,x=\pi/2\) a simple eigenvalue passes through +1 with nonzero derivative. There is a sheet at the cut. This is a strictly local free update in the Laurent sense used in 102. If desired its scalar shift can be balanced by two opposite spectator shifts with generic constant phases for a circuit implementation. Oppositely shifted channels are implemented by on-site swaps and shifted pair swaps, split into matchings. Spectator crossings between uncoupled blocks are not additional isolated Weyl cones. Alternatively if “net chirality” already presupposes an isolated-node quasienergy, the unrestricted count is not defined in this example. State the hypothesis explicitly. The example does not supply a mirror-free isolated light sector. The winding argument by itself is not a theorem about arbitrary nonlinear choices of fields or an unspecified action on the enlarged register.

**Other scope.** SMG1 lines 2–6 require the same vacuum to satisfy the R-GEN ground condition and exact tick stationarity, with the symmetry, cell and purity requirements. F gives neither this conjunction nor an infinite-volume state. Spectral comparison in finite volumes does not establish the connected-correlation requirement for all rescaled quasi-local operators in the W2.4 draft. W2.1 for the specified light representation comes from the base texts. Full prescribed gauge and cell actions, the charged-sector interface where needed and any derivation of site content from axioms are not supplied. Even a proof of an extra proper cubic symmetry for a chosen realization would not settle these issues. The missing-items list is sound on these main gaps, subject to the qualifications above.

**Numerical guide.** I read the supplied source and output and did not rerun that method as an independent test. The non-palindrome in the toy is a product of just two noncommuting groups after merging the shifts. In fact it is conjugate to the palindrome by the on-site half step. The comment at tick_one_body.py 16 that shifts in different layers thereby fail to commute is false. The printed non-palindromic control does not destroy the light sector. Lines 58–63 tune an initially anisotropic slope to a new target -0.3 I with corrections tending to nonzero values. That run is not evidence of the O(tau²) tuning in 14(b). The finite-difference leg demonstration is useful evidence of the raw leakage and a cancellation, not an all-jet proof. The BCH ratio near 32 is consistent with vanishing even log orders and a fifth-order leading omitted term, stronger than the fourth-order bound for N=2 in 15.


## Verdicts

I use **wrong** for a failed inference in the submitted proof even where a new argument can recover the conclusion. The overall verdict assesses the written argument with its literal quantifiers. In particular it does not rule out the existence of a model with the requested properties. The two material corrections are to separate uniform estimates from an exactly fixed residue in F.1 and to keep the state fixed through the proof of F.3, or state the weaker order of quantifiers.

| Statement | Verdict | Independent path used | Failing step or none |
|---|---|---|---|
| §1 scalar paths and hopping split | right | Label each source and target, including shifted differences | None |
| §1 fixed-depth nearest-neighbour implementation | right | Count four on-site and ten matching layers, including the two-site torus | None |
| §1 sum of principal generators | right | Add logs inside commuting groups | None with tuned h. The untuned h needs the kinetic adjustment |
| §1 parity, Spin(10), translation assertions | right | Endpoints, matching parities, reassemble shift exponentials | None with fine translations on fine blocks and coarse ones on f |
| §1 negative rotation assertion about U | wrong | Merge all shifts and use proper cubic orbits and averaged jet solution | 29. Ordering of the directions does not force symmetry breaking |
| Full NN-a designation | wrong | Compare assembled gates with SMG1 line 1 | 10. Prescribed gauge and cell action not established |
| F preamble, locality and closeness | right | Finite Lie polynomial, small one-body log | None |
| F.1 gap, symmetries, E.2 comparison and spectral limit | right | Joined comparison, translation character, min-max | None |
| F.1 literal import of E.3 with every constant fixed | wrong | Differentiate the normalized zero graph in squared step size | 33, 51–52, 91. Velocity tuning alone changes the residue |
| F.1 with uniform bounds and varying residue | right | Resolvents, odd overlap estimate and polar overlap | None |
| F.2 | right | Right error and single-centre commutator sum | None |
| F.3 limit with fixed N and arbitrary eta, as a mathematical conclusion | right | Auxiliary order for dynamics only, local energy-density argument and odd time average | None in the conclusion. The submitted proof fails at 95 |
| “What this does not say” | wrong | Match energy units and check the local bound at growing times | 38. Missing tau on H_F and order-dependent time window |
| 14(a) | right | Block log, two involutions and polar projection | None on the stated fine ell problem. No geometric fine action on f is supplied |
| 14(b) | right | Exact zero columns and velocity Jacobian | None. Reconcile the parameter count at 28 with 51 |
| 14(c) | right | Finite jet right inverse before torus restriction | None |
| Remark, mechanism for partial gates | right | Shortest path to a difference terminal on a cell face | None as a warning about a possible leakage |
| Remark, necessity of separate layers | wrong | Reverse the outer one-body split and commute V with terminal-free shifts | 56. The warning does not imply necessity |
| (2) | right | Continuous Fock lift and formal odd log | None |
| 15 | right | Differentiate the exponential integral with weighted derivative orders | None. The shorthand at 68 also needs derivatives of existing insertions |
| 16(a) | right | Reducing subspace and complement CAR algebra | None |
| 16(b) | right | Rescaled row and spanning tree of all contractions | None |
| 16(c) | right | Empty support on the antiperiodic grid | None |
| 16(d) | right | Vary the band map at fixed cutoff as well as the coefficients | None |
| §4 choice of a single model | right | Count moment losses before choosing R | None |
| §4 joined family and start | right | Compare in E's frame, bound the added generator by one | None after budgeting the start before choosing its scale |
| §4 induction | right | Mass energy ratio and a single whole-frame conjugation | None |
| §4 conclusion 1, uniform comparison and spectrum | right | Remove frame before restricting to the rest, compose relative errors | None |
| §4 conclusion 1, common exact E.3 residue | wrong | Graph norm variation | 91. Requires the extra tuning or weaker wording |
| §4 conclusion 2 | right | Lemma 15 independent of the state | None |
| §4 conclusion 3, proof for the literal quantifiers | wrong | Fix N, then take a small eta and inspect the error power | 95. Choosing N for eta changes the state |
| §4 conclusion 3, proof when N may be chosen for eta | right | Spatial test norms, rounding, distributional limit | None |
| §5 exact vacuum, fixed-law limit, cell action, infinite volume and further light fields still missing | right | Check against SMG1 lines 1–6 | None |
| §5 smaller than every power for one fixed truncation by F.2 | wrong | Track the exponent and state index | 101. Requires a hierarchy or diagonal choice |
| §5 actual noncoincidence for the indicated scalar-path model at sufficiently separated scales | right | Heavy path sign commutator and excitation density | 38, 103 give no proof. Independent proof above |
| §5 free obstruction at an isolated Weyl phase | right | Complex torus deformation and sphere Chern charges | None under the isolated-node and Bloch hypotheses |
| §5 unqualified point count at every phase | wrong | Laurent walk with extra sheet at the cut | 102. Winding alone does not count only the isolated cones in that domain |

statement tick-asymptotic (Theorem F as written): wrong
