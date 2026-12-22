a0023ca7f29caea564514f64f79f3fda6fbf4f6b8704cdef7a4686b7ae36c0aa  SMG1-definitions.md
0e2be4ab2ca7d947b6fee0faa9f78b745e828bd56665b6dfb5652139fdf889fa  w2-static.md
595a1e2e001ef93a62f5ae821ad8d5d7f932baec08c33adf4fde01d87e000c90  w2h.md
58197e27fa4f97c00cb5e3b642da09b96e940961c776c22fc94284189eb05860  static_register_tick.py

# Independent check of the static register construction

The four lines above are the output of the requested command before creating this file. Line references below are to the hashed w2-static.md unless another file is named. I use the hypotheses at the beginning of each section, including the positive step in §2, the a.e. convention at L36 **only** in (b), and the label and field conventions at L122. I take an even torus to have positive even side, with the antiperiodic spin structure in all three directions. In the infinite system the spaces of one-particle wavefunctions are ordinary square-summable spaces. A mode in the spectrum need not be an eigenvector.

I checked the supplied definitions, the relevant Clifford, interpolation and squared-norm arguments in w2h.md, and the script and recorded output. The historical assessment and the PASS lines carry no weight in the proof. The object tested below is the supplied ungauged model. In particular "one" counts a multiplet with its Nambu redundancy, not one scalar eigenvalue, and stationarity refers to conjugation by the specified tick.

## §2. Group, fields and interpolation


**Group and register (L27–33), right in both versions.** Here is one realization that checks the input about the pairing as well. Use ten Hermitian Clifford matrices made from five Pauli strings, with preceding factors σ₃ and the active factor σ₁ for odd indices and σ₂ for even indices. In the occupation basis chirality is diagonal. The product C of the five odd matrices is symmetric and unitary, with CΓᵢC⁻¹ = Γᵢᵀ. Thus CΓ(X) is symmetric and preserves chirality as a matrix, and its restriction to one half gives the bilinear N. The spin generators are C-skew, so gᵀCg = C in the Dirac representation. This gives exactly the inverse-transpose law for N at L29–30 of w2h.md. Multiplying two such matrices, one adjointed, gives the Clifford relation on the half. In particular N is unitary for unit X. J is antisymmetric. Hence J ⊗ N is an allowed annihilator pairing. Its adjoint gives the creation coefficient. In the J-rotated hole basis the off-diagonal blocks of T on ρ are, up to a common sign convention, N and N† with spin identity. T is Hermitian, squares to 1 there, anticommutes with ν, and has difference norm |X−Y|. It is zero on ℓ. Under the Fock action with one-particle S the annihilator bilinear transforms by S⁻ᵀ and S⁻¹. This checks covariance including the dual action on holes.

* In (a) the union of the fixed spaces of nonidentity elements of the **image** is a finite union of proper subspaces. Intersecting its complement with the sphere gives the free orbit. The kernel in Spin acts trivially on the labels, as required. The image cannot be trivial under the Sym² condition, since the kernel {±1} fixes all of Sym². Uniform counting and the full matrix register with its distinguished diagonal are compatible. An arbitrary allowed finite subgroup need not make the 16 irreducible.
* The example at L30 is right. Products of basis vectors of even length give the lifts of all even sign changes, with central signs. In particular the product of all ten acts on a half-spinor by ±i, since it is proportional to chirality and its square is −1. It acts by −1 on S ⊗ S. Also, the linear span of the even products restricted to S is End(S). Indeed the full Pauli strings span the Dirac matrices, and projection to operators preserving chirality keeps the even part. Thus the commutant is scalar. These are independent checks of both invariant counts. In the text's decomposition one can use C times odd Clifford monomials for the bilinears. Transpose has sign (−1)^{k(k−1)/2}, complementary degrees identify on a half, and degree 5 splits into Hodge halves over ℂ. This gives 10 + 126 symmetric components, and degrees 0, 2, 4 give 1 + 45 + 210 endomorphism components. For a nonempty proper subset, flipping one index inside it and one outside disproves triviality even when complementary subsets have the same character. This also checks the argument on the degree-5 half.
* In (b) rotations preserve spherical measure. They act on the classical algebra by pullback and on its L² realization by strongly continuous unitaries. The same central element proves W2.1. I use the classical joint observable algebra on a finite set of registers, i.e. L∞ of their **product** measure with local CAR matrix coefficients, as indicated by (2) and L145. This permits jointly measurable controls. Arbitrary such controls need not belong to a norm closure of sums of separated functions. The classical rotation is neither an inner action on the commutative algebra nor point-norm continuous on all of L∞ (take a hemisphere indicator). No such property is needed for the hybrid law. The site representation on the fermions is even.

**Interpolation (L35–38), right.**

* For (a), start with the prescribed value at a vertex. Index each positive-dimensional face by its increasing list of coordinate directions and its ordered corner values. Attach the already constructed lower-dimensional functions on its boundary. They agree on intersections by induction and give a Lipschitz function there (use the finite polyhedral charts, or boundary path distances for dimension at least two). Its image has dimension at most two and misses a point of S⁹. Stereographic projection from that point is Lipschitz on this compact image. Cone the projected values to a fixed vector at the centre of the face and project back. The radial factor, proportional to distance from the centre in the max norm, cancels the inverse-distance cost of the angular map. This gives a Lipschitz extension, including for the two ends of an interval. Merely citing connectivity supplies continuity, and this construction supplies the extra regularity. Each ordered tuple has trivial stabilizer in the image, even for repeated entries. Transport from orbit representatives is thus unambiguous and respects the boundary. There are finitely many maps, so a common finite constant works. Opposite copies of a shared face have identical order and data. Sampling and summing along a shortest lattice path gives the stated bound, also across a periodic seam. No continuous choice in the corner data is required.
* For (b) only the single vertex X of w2h.md Lemma 1 is needed. Almost surely the eight distinct site vectors in **each** cube are independent in ℝ¹⁰. This holds also at n = 2, and follows simultaneously on the infinite lattice by countability. This event is invariant under all rotations and shifts. In the construction at that weight the vectors being averaged are just the unit directions of the nearest points of the affine hulls of the lists D. At most four face corners occur, and the centre label, if present, contains a nonzero component from unused corners. Thus no relevant affine hull contains zero. These operations are measurable (solve the finite Gram systems) and orthogonally covariant.
* For a fixed position, the lists are nested by inclusion. When the last face disappears leaving only the centre, the centre has been present throughout. For nested hulls the two nearest points d, d′ satisfy d·d′ = |d′|² with d′ for the larger hull, by orthogonality. The mean of at most five unit directions therefore has norm at least 1/√5. This bound does **not** require a uniform lower bound on any Gram determinant. On a fixed coordinate orthant, changing position by δ in coarse max norm changes the lists only over intervals of total length at most 16δ (three thresholds and the centre threshold). The raw mean changes by at most 32δ. Normalizing vectors of norms ≥ a costs at most 1/a in chord distance, by squaring the distances. Split the segment at coordinate sign changes, where the corresponding choice of side disappears. On an external face the normal coordinate is fixed throughout and the centre absent. Thus the formula uses the same data on both sides and gives the corner itself at a vertex. Subdivision at faces yields 32√5 < 72 in coarse units, hence the requested fine bound. All choices are translation covariant. No exclusion depending on ε, a test vector or an individual group element is necessary.
* The exception matters. An equivariant continuous edge path selected from just a pair of opposite vectors cannot leave the two fixed poles of their stabilizer. The a.e. construction makes no assertion for all such inputs. Point evaluation of a general classical observable at a specified configuration is not defined on its equivalence class. The uniform conditional assertions below concern the fermion operators built with the above representative.


## §2. Gates and symmetries

**Free factor (L40–49), right factor by factor.** An ordered orthogonal pair of Pauli axes can be rotated to σ₁, σ₂ by completing the oriented frame. In that basis the off-diagonal entries translate opposite components by one step in opposite directions. Thus component 1 at y and component 2 at the corresponding neighbour form a two-dimensional invariant space, and each component belongs to exactly one such space. Reversing p reverses the matching. A seam just multiplies an exchange by a real sign. Even for fine side 2 there are two distinct pairings of **modes** on the same site pair within a layer, with the appropriate seam signs. For B the extra γ is a sign on each copy, for C the matched components are ℓ and ρ. The central η₁ term is on site. Taking the number-conserving Fock lift gives commuting even rotations on the pairs for each exponential. The whole product need not be one matching. A single flavour rotation need not be G-invariant either. Take all flavours together, as specified at L56.

For d = λε in (0,π/2), arcsin(sin(d)/2) lies strictly between 0 and d. In fact a = d/4 − d³/32 + O(d⁵), b = d/4 + d³/32 + O(d⁵). The other branch modulo π does change the first-order operator. At pᵢ = π/2 the mixing factor is
exp(i(a−b)η₂) exp(−idη₁) exp(i(a−b)η₂).
On that branch a−b = π−d+O(d³), giving an unwanted −2idη₂ term. On the specified branch this term is absent to first order.

**Tick (L51–57), right with the explicit hybrid qualification.** One may choose the Fock lifts by exponentiating the actual hopping and pairing generators, with the same convention on every cell. This fixes phases also on coherences between finite register labels. On the infinite system define the local Heisenberg action layer by layer. A global Fock implementer of a sea or an infinite product is unnecessary.

1. Bundle the commuting hops supported in a cell and those crossing each bond. For a fixed direction the parity of the starting coarse coordinate gives two disjoint matchings on an even torus or on ℤ³. Internal hops can use a separate on-site layer. Keep the order of noncommuting factors. This uses bounded depth in volume. The flavour contractions are identities.
2. Each controlled pairing acts on distinct target fermions and reads common commuting labels. In one parity triple the eight-site cubes are disjoint, also for n = 2. For e ≠ 0 choose a shortest path from x+e to x. Swap slot 0 of the source directly with spare e at the first step, then use only slots e down the path. Different sources and different spare indices prevent interference. At most three swaps per source suffice, even doing them serially inside each cube. Conjugating the central control by this routing restores **all** slots, as an operator identity also on off-diagonal register inputs. Cycle through the eight parity triples. On-site operations can be placed on disjoint bonds if needed.
3. The identical permutation representations intertwine under swaps, and the covariance of the pairing paired with that of the labels makes the controlled operator invariant. All implemented gates are even. In (a), for a swap involution P the generator π(1−P)/4 has norm π/2 and two steps give P. Other bundled Hermitian generators have finite norm bounded for fixed K independently of the volume and controls (bound by the sum of the local norms). Split each into strictly more than its norm divided by π equal pieces. These are invariant generators. The meaningful bound is on **generators**, not a bound on a logarithm of the whole tick.
4. In (b) the routing is by measure-preserving coordinate permutations and their inverses, with on-site measurable fermionic gates. It is not a circuit of inner unitaries on the classical algebra. The final map fixes register functions pointwise in both versions, and in (a) fixes the full spare algebra. Coarse translation covariance is that of the implemented product, not of each sublayer. On a torus translate the fermions with the antiperiodic seam signs (the nth coarse step in one direction acts as fermion parity on fields). The on-site pairs see two signs. An unsigned cyclic permutation with a fixed seam is not the symmetry being used. Neither cubic invariance nor invariance of a generic fixed-label block under the full G follows.


**Aside at L57.** For the large K, small positive step in the theorem, the limitation on inner edge gates can also be checked directly. Fix two face-diagonal coarse sites. After fixing all other labels, any matrix coefficient of the action on a local field of a finite-depth inner edge circuit has bounded finite separation rank in these two variables. Expand in finite matrix bases on the causal neighbourhood. No factor sees both labels, so each term separates. This holds a.e. and for arbitrary edge unitaries, including interacting ones.

For the given (b) formula take a fine point on that face with both tangential coordinates ⌊K/2⌋/K. Put δ = 0 for even K and 2/K for odd K ≥ 3. The list is one corner u for fraction δ and the full face for fraction 1−δ. The direction is the normalization of δu+(1−δ)P, with P the face pole. Call the diagonal opposite v and the other two corners c,d. Specialize c,d to orthogonal unit vectors and vary u,v on a circle in the orthogonal complement. Writing t = u·v, the affine minimizer is
(u+v+(1+t)(c+d))/(4+2t).
Its norm h = √((1+t)/(4+2t)) equals both c·P and u·P. The c component of the interpolated vector is
(1−δ)h / √(δ²+(1−δ)²+2δ(1−δ)h).
This component can be recovered by linear combinations of on-site particle-hole coefficients of the action of R, since N is real-linearly injective and sin(εM) ≠ 0. A rank bound a.e. forces all larger evaluation minors to vanish a.e., hence by continuity on independent corner lists they vanish there identically. Thus the specialization is legitimate first for generic circle pairs and then by continuity of the displayed scalar kernel. As a function of angle difference it has a cusp at π. Its convolution has infinitely many nonzero Fourier coefficients, whereas finite rank would give a trigonometric polynomial. This excludes such an inner edge realization. Do not generalize this parenthesis to all parameter choices of §2 in isolation. At K = 1 the control is local, and at sin(εM) = 0 the one-body action loses its orientation dependence.


## §3. One-body bounds

**Lemma 17 (L63–65), right.** A direct multiplication rule checks the derivatives without integrating conjugations. Write A² = B² = 1, AB = −BA, and
E(a,τ) = cos a + i sin a (A cos p + τ B sin p), τ = ±1.
If the middle factor has value exp(icA) and derivative iyB at zero, the sandwich E(a,τ) (middle) E(a,τ) has value exp(i(c+2a)A) and derivative

    i B [y + 2 τ sin a cos(c+a)].

This follows from exp(itA) B = B exp(−itA). For K take A = γαᵢ, B = γσᵢ, t = κε. The middle gives (c,y) = (−t,sin t), and the sandwich contributes another sin t. For W use (η₁,η₂), starting at (−d,0) with d = λε. The b sandwich gives (−2a, sin 2a − sin d) and the a sandwich gives (0,2 sin 2a − sin d) = (0,0). All undifferentiated directional factors at zero are identities. The rotated conjugate at −p reverses the spin term on holes, giving ν. On a compact momentum box the second momentum derivatives are bounded by Cε since they vanish at ε = 0 and the mixed derivatives are bounded. This proves the uniform Taylor remainder, also for the adjoint with reversed linear sign. No small-momentum expansion is being substituted for an estimate at the other corners of the zone.

**Lemma 18(a) (L67–73), right.** Differentiate the entire one-body product at ε = 0. On particles the three contributions in order of type are

    K     +2iκ γ Σ σᵢ sin pᵢ
    W     −iλ η₁ Σ (1−cos pᵢ)
    R     −iM T   (Nambu pairing only).

Here the W slopes are 1/4, 1/4, −1, 1/4, 1/4 in units of λ. The hole number block follows by rotated conjugation at −p, so division by −i gives exactly the stated H, with mν between the two species. The second step derivative of the product is norm bounded by a fixed finite sum of products of norms, since all free factors are rotations of norm-one matrices and ‖T‖ = 1. There is no volume factor and no derivative of the random field. Taylor's formula and division by ε now give C₁ε, without assuming R commutes with the free product. The same argument gives ‖u−1‖ ≤ Cε.

**Lemma 18(b) (L74–79), right.** Write r₀ for the ρ component here. After left multiplication by ν on both rows the norm squared is

    ‖−su+mr₀‖² + ‖mu+sr₀+MνTr₀‖².

The s,m mixed terms cancel by sm = ms. Put w = νTr₀ and A = s²+m², a scalar multiplier. On this space νT is skew-adjoint and unitary. The s,pairing cross term equals M⟨r₀,ν[s,T]r₀⟩. The cost to replace ⟨r₀,A r₀⟩ by ⟨w,A w⟩ is bounded by ‖[A,T]‖ ‖r₀‖² since TAT−A = T[A,T]. This reproduces the error term in the text with **no** error paid against the soft ℓ component.

One way to see precisely the needed weighted coercivity is to divide the first row and column of the remaining 2 by 2 form by |p|. Its entries for p ≠ 0 are

    A/|p|²       Mm/|p|
    Mm/|p|       A+M² .

It extends at zero to diag(4κ²,M²). Its determinant off zero is (A²+M²s²)/|p|², positive since s² = 4κ²Σ sin²pᵢ and m ≥ 0 vanishes only at zero. At any nonzero sine corner m = 2λ times the number of π coordinates. The least eigenvalue therefore has a positive minimum, say 2c, on the closed zone. The unweighted inequality holds at zero too. This argument needs all three strict positivity assumptions. For example M = 0 would leave the mirror soft.

For a shift d including any seam sign the commutator uses a difference of T values, bounded by C_F |d|₁/K. The coefficients of s and A commute with T because they are spin matrices or scalars. Summing the finite stencils gives e ≤ C_F B/K with

    B = Σ_d |d|₁ ( M ‖ŝ_d‖ + |Â_d| ).

Wrapping even when different shifts coincide only reduces this triangle bound. Take K₀ ≥ C_F B/c. Absorb the loss using ‖w‖ = ‖r₀‖. The constants have the dependence advertised. The argument is indifferent to parity of K, although it works in particular for odd K as in w2h.md. It uses neither that file's exact low-mode splitting nor its different mass symbol.


**Lemma 19 (L81–89), right.** I get the bound also by testing the low part after projecting the output to its *own* momenta, without estimating D by H there. Let x = Πz, y = (1−Π)z, a₀ = ‖|p|x‖ and b₀ = ‖y‖. Since R and R* fix all of ℓ pointwise, both D and D* on x have leading part −vνσ·p x and remainder bounded by C₂‖|p|²x‖. For D this uses R on the error of u₀. For D* the order reverses and R* disappears entirely. Thus

    ‖(1−Π)Dx‖ ≤ C₂ r a₀,       ‖ΠDy‖ ≤ C₂ r² b₀.

The second estimate is duality with D* on low test vectors. The high input costs at least (√c r−C₁ε)b₀ in the full output for r ≤ 1. Adding the two separate output estimates gives

    √2 ‖Dz‖ ≥ (κ−2C₂r)a₀ + (√c r−C₁ε−2C₂r²)b₀.

First take K ≥ K₀ as above, then a fixed positive r within the Taylor neighbourhood and the bounds of L87, then ε₀ > 0 within the small-step range, with v ≥ κ, λε₀ < π/2, C₁ε₀ ≤ √c r/4 and Cε₀ strictly below 2 (e.g. ≤ 1). One may enlarge the error constants to be positive. This gives c′ = min(κ,√c r)/(2√2). There is no tuning against n, a window, a configuration or a later scaling parameter. In fact the same choices work for all K ≥ K₀. If Π is empty the high estimate alone suffices.

Antiperiodic momenta exclude zero on every torus. On ℤ³ a square-integrable vector supported at just p = 0 vanishes. Thus 1 has no point mass, **not** a spectral gap. Normalized ℓ packets shrinking to zero give approximate eigenvectors there. For any unit vector in the spectral arc |θ| ≤ εδ, both ‖(1−Π)z‖ and ‖|p|Πz‖ are at most δ/c′. This excludes low modes built from ρ, folded high momenta, localized impurity modes with substantial high weight, and cancellations between these sectors and the low channel, for all allowed fields. A one-body π mode or approach to π is separately excluded by the uniform norm bound, since |e^{-iθ}−1| = 2|sin(θ/2)|. There is no such inference for sums of many phases.


## §4. State and Theorem G

**Definition (L93–95), right.** The standing range is 0 < ε ≤ ε₀. Taking ε = 0 in isolation at L93 would invalidate the definition, but is ruled out at L44 and L81. Let Ξ be the Nambu column of annihilators and rotated creators. Before the fixed hole rotation the real structure is complex conjugation followed by exchange of particle and hole, reversing momentum in Fourier variables. Number lifts commute with it. Antisymmetry of the pairing means its BdG generator is odd under this antiunitary, so the exponential also commutes with it. Conjugating the real structure by the hole rotation changes none of these facts. The antiunitary exchanges the two open semicircles. The spectral projections at both real points are zero by Lemma 19 and L89. Consequently the occupied projection P and its particle-hole conjugate are complementary.

For clarity the sea convention in matrix entries is

    ωφ(Ξⱼ* Ξᵢ) = Pᵢⱼ,           ωφ(Ξᵢ Ξⱼ*) = (1−P)ᵢⱼ.

The self-dual CAR then agree with the adjoints in Ξ. Equivalently take the Fock vacuum for the empty subspace 1−P, using its real-structure partners as creators. These generate all creation and annihilation operators on that Fock space, so the representation is irreducible. This gives an even pure quasi-free state, also in infinite volume, with no assertion of unitary equivalence to the bare-particle Fock representation. Using P instead of 1−P in the second displayed contraction would reverse the physical sea.

The infinite-volume measurability step can be supplied. Matrix elements of finite Laurent polynomials in u are measurable by locality. Approximate the arc indicator pointwise off its endpoints by uniformly bounded continuous functions on the circle, and these uniformly by Laurent polynomials. Spectral calculus gives measurable matrix entries of P. Local Wick expectations then give measurable functions, including with local bounded measurable register coefficients. In (a) taking the diagonal is a positive unital conditional expectation, consistent as the finite support is enlarged. In (b) choose local representatives and integrate, which removes their null-set ambiguity. The states are compatible and bounded on the local union and extend to its norm closure. Only the active labels enter P. Decomposing according to an event of register probability strictly between zero and one proves mixedness of (2), in either version, even on ℤ³.

**G.1 (L99, L103–104), right.** At fixed labels the Heisenberg column evolves by u and the covariance commutes with u. Linear evolution preserves the Wick relations. The diagonal map intertwines the full tick with the conditional evolution. In (a) the matrix element between distinct labels remains off diagonal, regardless of relative lift phases. The same assertion follows locally on ℤ³ by taking the finite circuit neighbourhood, including all controls, before taking the diagonal. This proves exact stationarity on the full local algebra. Rotating or translating relabels the fibres and conjugates the one-body operators, hence their spectral measures. The product measure is invariant. Symmetry here is of the joint state and law, not generally of an individual sea with its labels held fixed.

For clustering, use monomials in a finite local matrix basis, with register coefficients. For sufficiently separated supports, taking the diagonal of the product factors at the level of the two operator-valued functions. For any two basis modes a,b,

    Σ_{x in ℤ³} E |⟨a,Pφ τₓb⟩|² ≤ E ‖Pφ a‖² ≤ 1

because the translates of b are orthonormal. Cross contractions for 1−P, adjoints and holes have the same decay (the identity term is zero at separation). Each Wick pairing left after subtracting the conditional product contains such a contraction, with the other factors bounded. Cauchy–Schwarz gives convergence to zero in mean. This works also for two odd monomials. The remaining covariance is that of two bounded measurable functions of the entire register sample, one translated by x. Approximate each in L² by cylinder functions, which become independent at separation, and use measure invariance to bound the errors. This proves the required mixing even though a spectral projector need not be a local function of the sample. It is spatial clustering of the average, not a uniform mixing rate for conditional states or decay in time.


**G.2 (L100, L114–118), right.** Here is a multiplicity and compactness check. All tori embed in the same momentum index set Q = 2π(ℤ+1/2)³ by q = Np, N = Kn, with zero padding. After scaling the candidate operator is multiplication by −vνσ·q on ℓ, including the 16 and its hole partners. At each q there are 32 states of each sign, 16 particle and 16 hole. The lowest absolute shell has 8 × 64 = 512 Nambu levels for this model. The opposite sign of ν does not introduce a second independent physical Weyl field.

* Below any fixed cutoff there are finitely many target plane waves. Use the normalized N^{-3/2} waves and an orthonormal eigenbasis at each q. The residual **of the unitary** at phase εΘ/N is bounded by C ε/N² on each such wave by Lemma 17, including the scalar exponential remainder. On the complementary arc to a window containing Θ in its interior the chord distance is at least c_window ε/N for large N. The spectral theorem bounds the missed norm by O(1/N) per vector. The finite dimension gives the same order for the span, hence injectivity of the window projection there. This lower count is vacuous for an empty target.
* Conversely take any sequence of m+1 orthonormal eigenvectors in the window, allowing changing configurations. By (1) the discarded part is O(1/N) and the sum of |q|² times the squared retained coefficients is bounded independently of N. Outside radius R the squared tail is O(R⁻²). Finite-dimensional compactness inside and a common subsequence for the finite family yield **strong** convergence to orthonormal vectors. Take subsequences of the signed scaled phases as well. On each fixed q and ℓ component, N D* on the test wave converges to −vνσ·q, while N(e^{-iθ}−1)/(−iε) = Nθ/ε + O(1/N) on the window. Thus each limit is a target eigenvector. No limit can be on a window endpoint by hypothesis. This contradicts the target rank. It covers an empty window as well. Failure of uniformity would itself furnish such a sequence. Applying the count to arbitrarily small disjoint intervals around the finitely many distinct levels proves convergence with multiplicities, not just a total rank.
* The endpoint caution is real. For example fix κ,M and (a), and use a constant admissible sample for each K,n. At ε = 0 in the divided equation, coincidence with the first positive scaled target would require H to have eigenvalue 2κπ√3/N. Its characteristic determinant there is a nonzero polynomial in λ, since the leading off-diagonal Wilson multiplier divided by λ is invertible at all antiperiodic momenta. Choose λ > 0 outside the countable union of exceptional sets for all K,n, then K large enough. The determinant of (u−exp(−iε vπ√3/N))/(−iε) extends analytically to ε = 0 with that nonzero value. Choose one allowed positive ε avoiding the countably many zero sets for n. No finite volume hits the endpoint exactly. Two small adjacent closed windows sharing just this level as endpoint cannot both acquire its full multiplicity, since their union, with good outer endpoints, acquires it just once. Thus dropping the endpoint condition would genuinely change the theorem.

This is a one-body statement for fixed K and step. No random Bloch momentum, ergodic spectral theorem, or unproved identification of a disordered infinite-volume eigenbasis with plane waves is involved.


**G.3 (L101, L106–112), right.** Use Fourier transform with inverse measure d³q/(2π)³. For one component the sample has transform

    (J_L w)̂(p) = L^{3/2} Σ_{k∈ℤ³} ŵ(Lp + 2πLk).

After setting q = Lp in the central box, the k ≠ 0 part is bounded in norm by C L⁻² ‖w‖_{H²}. Indeed Cauchy–Schwarz in k gives the square-root of a sum of inverse fourth powers of shifted frequencies, bounded by C L⁻², and the shifted boxes integrate the remaining weighted squares only once. Higher powers give arbitrarily rapid decay for Schwartz data. The central box increases to all space. Thus the maps are uniformly bounded H² → ℓ² and asymptotically preserve inner products, **without** pretending that sampling is bounded on L². These estimates also hold after any continuum evolution preserving the pointwise Fourier norms.

On that box compare u acting on ℓ to exp(−iεh(q)/L), h(q) = −vνσ·q on the doubled space. The common linear term is 2i sin(κε)νσ·q/L. The norm of the remainder acting on the input at frequency q is bounded in the free comparison by Cε|q|²/L². R need not be diagonal in q. It fixes the comparison output and is norm preserving on the error. The tails above give the stated alias term. Telescope for at most L|s|/ε+1 steps at the **fixed** step. For negative powers use the inverse defect obtained by multiplying the forward defect by the inverse unitaries. The time rounding contributes at most Cε/L times a momentum norm for smooth inputs. This proves (3) uniformly in the field and on bounded time intervals.

I also checked the discontinuous sea limit by a different spectral estimate. For negative continuum energies in [−B,−b], b > 0, first take bounded momentum support, and partition the energy interval into bins of width ≤ δ with centres Eⱼ. Write wⱼ for the continuum orthogonal pieces. For large L there is no folding on this support. Then

    ‖(u−exp(−iεEⱼ/L)) J_L wⱼ‖ ≤ (ε/L)(δ+C_B/L) ‖wⱼ‖.

The complementary arc to the negative sea is at chord distance at least const·εb/L. Summing the missed norms costs at most a constant times
√(1+B/δ)(δ+C_B/L)‖w‖/b.
First let L tend to infinity, then δ to zero. The positive band gives the complementary estimate. Cutting near zero and infinity costs arbitrarily little H² norm because the continuum energy zero has measure zero and the spin projections are bounded Fourier multipliers for this norm. This proves Pφ J_L w − J_L P_h w → 0 uniformly in φ.

The text's time filter gives the same conclusion. With its minus sign in the Fourier transform the copies are at (L/ε)(θ+2πk). For large L only k = 0 can contribute on the principal interval, on the desired sign of θ. On compact time intervals (3) controls the Riemann sums, whose continuum version converges in H² by strong continuity there. In the tails the mesh-weighted sums of |g| are uniformly small by rapid decay and the sampling bound. One may choose a smooth compact frequency cutoff identically one on each retained band before taking its inverse transform. This justifies the stated dominated-convergence and extension steps.

Finally, in column notation the unequal-time contraction of Ξ with Ξ* is u^{t₁}(1−P)u^{-t₂}; for an antilinearly smeared annihilator the test vector correspondingly evolves by the adjoint. Both powers were controlled above. The limiting particle contraction in momentum is

    (1−σ·q̂)/2  exp(−i v |q| (s₁−s₂))  ⊗ 1₁₆.

The reversed order uses the occupied projector. Particle-hole cross contractions vanish in the limit since the continuum comparison and its sea are block diagonal. This checks the handedness, sign of frequency and residue one. For any fixed finite list of Schwartz tests and times Wick expansion gives a finite polynomial with uniformly convergent bounded entries. Averaging those polynomials is valid. Applying Wick's theorem directly to the joint mixture would not be justified. The limit is for the stated smeared fields, not arbitrary unsmeared site operators.


## §5. Finite-label obstruction

**H(i), right.** A finite-dimensional commutative *-algebra of observables is represented by commuting normal operators, hence is a sum of scalar algebras on its nonzero joint spectral projections. If necessary adjoin the identity. Minimal projections include possible degeneracies of the physical register as single atoms. A continuous orbit in this finite set is a point for connected G. The projections span the algebra. This uses the observable assumption at L122. It would fail for abstract nonreduced algebras with a formal involution.

**H(ii), right.** "Such labels" retains (i), including continuity and connectedness. All site label projections are fixed, hence the configurations are fixed. In a block write the actions on the Nambu column as the matrices D(g) and u. Comparison on the CAR generators gives D(g)u = uD(g) by linear independence. Scalar phases of implementers have no effect. This also works by evaluating the local field action at a fixed configuration, without an infinite-volume projection onto a single sample. A register representation can act inside a degenerate label space. The premise of a fermionic one-body map on the block and the specified label-independent linear action on the fields are what make the comparison valid. Without (i) one gets covariance between different blocks only.

**H(iii), right.** The symbol is over the continuous three-dimensional Brillouin torus of a translation lattice with finite cell, as needed to speak of Weyl points. A finite antiperiodic sample of momenta alone would not have such nodes. The on-site action gives a fixed representation basis in the cell including the conjugate holes. By the isotypic decomposition the S part is S ⊗ multiplicity, with u acting as 1 ⊗ u_S. Work on the multiplicity factor. Absent S and an empty zero set give zero count. Compactness and the strict norm bound exclude −1 with a margin, so the principal h_S = i log u_S is a smooth periodic Hermitian matrix. Crossing from positive to negative at the zone edge of quasi-energy is excluded.

Here is the charge calculation. Remove small disjoint open balls around the zero nodes. For the negative-energy projector Q on the remainder the form

    (i/2π) tr(Q dQ ∧ dQ)

is globally defined and closed. Differentiating Q² = Q makes dQ off diagonal relative to Q, so tr((dQ)³) vanishes. Stokes on the punctured torus gives zero sum with the same sphere orientation at all nodes. Locally the other occupied bands extend over the ball. For a Weyl doublet the traceless part linearizes to σ·A k with A invertible. The scalar tilt does not change the eigenspaces. The negative rank of the doublet is one on the sphere, since it is one in a direction transverse to the tilt and there are no other zeros. The lower eigenspace projector deforms to (1−σ·Âk)/2, where Âk means A k/|A k|. Substitution gives the degree of this sphere map, sign det A with the displayed convention. Reversing the Chern convention reverses all signs. Direct sums count with multiplicity, and computing before removing the irrep factor multiplies the answer by dim S. Thus the claimed net chirality vanishes. Nontrivial weak Chern numbers on cycles of the torus do not change this boundary sum.

**Application at L128, right under the indicated hypotheses.** A left particle block −σ·q in S* gives, at the reflected node and after the J rotation, a hole block +σ·q in S. For a complex-type irreducible 16 the hole of the original 16 is in the *other* isotype. It cannot supply the compensating charge in the 16. A constant permitted label pattern gives a periodic block, so demanding the specified Weyl spectrum in **every** configuration includes that block. There must be opposite charge, possibly coincident as another cone and possibly supplied by conjugate matter in particle language. There is no claim of a second different momentum. For a reducible restriction the test is the multiplicity imbalance in each conjugate pair of irreducibles. The Standard Model generation has such imbalances, for example the quark doublet and its conjugate. The test does not require the entire restriction to stay irreducible.

"Of this kind" must retain the hypotheses just invoked. Connectedness alone says nothing about a self-conjugate representation whose holes can balance it. Nor can one discard the logarithm hypothesis from **this proof**. For example set a(p) = Σ cos pᵢ − 2 and take the smooth particle walk

    (a(p) 1 + i σ·sin p) / √(a(p)² + Σ sin²pᵢ)

tensored with the 16, with its Nambu conjugate. It has just the left node at 0 in the particle block and reaches −1 at the other sine corners. It illustrates the missing boundary of the logarithm argument outside H, not a finite-depth counterexample. Nothing in H treats arbitrary nonperiodic blocks, measures supported away from constant patterns if only an a.s. conclusion is requested, non-Weyl zero sets or label-changing quantum dynamics. The finite example evades (i) and the continuous example evades finiteness. The heading at L120 is not literally a necessity of **finiteness of the entire symmetry group**.


A concrete qualification to L9, L120 and L143 is possible **within (a)**. Specify the allowed finite subgroup generated by the Clifford volume element. Its image is {±I}, the orbit is {e,−e}, and the central phase proves Sym² has no invariant. Choose a fixed real four-plane containing e and do the finite corner extensions inside its S³, which is still 2-connected. The construction above works verbatim. The whole law and the state then also have Spin(6) rotating the orthogonal six-plane, acting trivially on registers. Together with the volume element this gives an infinite disconnected compact symmetry with the same vanishing Sym² invariants. The specified finite G in (a) is of course finite, but the full symmetry need not be. On the connected part the internal content is balanced (two copies each of 4 and its dual), so H is respected. This is no embedding of the required chiral Standard Model action. A precise heading would be "Obstruction for connected symmetry with a chiral imbalance on a periodic finite-label block".


## §6. Scope, qualifications and checks against the target

**What is obtained (L9, L16–23, L133–135).** Right for the specified laws with the preceding qualifications. Stationarity and an invariant mixed state alone require very little. Even without a sea, one could take a trace. Also, G.3 for the selected channel would not by itself rule out additional orthogonal gapless channels. The coercive estimate and the upper multiplicity proof do that work. At fixed labels there is generally no conserved complex Spin(10) charge distinguishing the two types of holes and particles. The Nambu content taken all together has cancelling chiralities. Averaging symmetry-breaking quadratic blocks does not contradict a chirality sum rule for a symmetric periodic block.

The W2.3 **correlator** claim can be made literally compatible with the cell convention in SMG1-definitions.md L5. To distinguish the scaling parameter from the Wilson coupling call it Λ. Use coarse coordinates for the sites and choose the local odd field at the origin

    ψ = (8 K^{3/2})⁻¹ Σ_{j∈{0,…,2K−1}³} ℓ(j)

componentwise. Its translates by 2ℤ³ tile the fine lattice. Integrating Λ^{3/2} times this translated field against a spatial test over nearest-cell boxes of volume 8/Λ³ gives the weights (KΛ)^{-3/2} times test averages. They differ in ℓ² by O(Λ⁻¹) from the fine samples for L = KΛ for smooth rapidly decreasing tests, by the mean value bound on each box and its tile. Ties have zero measure. With s = εt/K, the step count is the requested ⌊Λt⌋ up to harmless rounding, so c = εv/K in these units, Z = 1 for this normalization. Bounded smeared CAR norms and the compact-time estimates allow time smearing too. Fine-coordinate speed v and this cell speed should not be conflated. No result for an arbitrarily chosen subsampled field at sharp time is required. W2.1 holds as above. The finite specified group cannot contain G_SM. For the continuous internal representation one can use the lift of SU(5) acting on its underlying real ten-space, with S the even exterior half 1 ⊕ 10 ⊕ 5̄ (choose the conjugate embedding if needed). The determinant-one 3+2 block subgroup has the indicated ℤ₆ quotient. This observation does not turn the classical algebra and its permutations into the finite quantum gates of the target.

**Purity and phases (L139).** Mixedness is unavoidable for the diagonal construction. In (a) the label projection at one site witnesses broken G in a configuration. In (b) a typical classical configuration is moved, but literal point states on the joint L∞ algebra and coherent sums over its points are not part of the model. In fact a pure state would have to be multiplicative on the centre, and the central Spin rotation taking a hemisphere to its complement forbids an invariant such character. Read the vector-superposition discussion only for (a).

There is a real phase obstruction to a generic coherent sum for natural Fock lifts. It does not follow just from different one-body matrices. Here is a check inside the stated range. In (a) choose the permissible interpolation constant on identical tuples. Compare a uniform sample to a nonconstant one at fixed finite n and large K. Write H₀ for the number part in Nambu form, A = H₀² = s²+m², and for real ξ ≠ 0 compress its resolvent to ρ,

    B = [(iξ−H₀)⁻¹]ρρ = −(iξ+sν)/(ξ²+A).
    det(iξ−Hφ)/det(iξ−H₀) = det(1−M B Tφ).

The squared modulus on the right is the determinant of

    1 + M² BB* − M(BTφ+Tφ B*).

Its diagonal Nambu blocks are independent of the field and the last term is off diagonal. The matrix is positive definite, so the Schur complement bounds its determinant above by the product of its diagonal block determinants, strictly if the off-diagonal block is nonzero. A constant T attains equality. For a nonconstant T the leading term of BT+TB* at large |ξ| is −ν[s,T]/ξ², nonzero since the nearest-neighbour stencil connects the lattice and T differs at some neighbours. Integrating log absolute determinants gives

    ∫ℝ log |det(iξ−Hφ)/det(iξ−Hconst)| dξ
       = π (Tr|Hφ| − Tr|Hconst|) < 0.

This follows eigenvalue by eigenvalue from the integral of half a log ratio of ξ²+a², or by differentiating in a > 0. The filled-sea eigenphase of the Fock tick has first-order energy −Tr|Hφ|/4 up to a field-independent constant. Indeed the lifted infinitesimal quadratic is ½ Ξ* Hφ Ξ plus a normal-ordering scalar independent of the pairing, and the sea projector tends to the negative Hφ projector by the finite-volume gap at zero. Thus the phases differ at sufficiently small **fixed positive** ε on this torus. The claim "not stationary in general" is justified. This does not show that all phases differ, that a configuration-dependent rephasing is innocuous on register coherences, or that an arbitrary pure stationary joint state in (a) is impossible.

Group translates have equal phases by equivariance. For a nontrivial orbit superposition of uniform configurations, distinct outside labels kill every cross term of any fixed local observable once the torus is large. The periodic conditional seas have local limits by momentum Riemann sums (a bounded symbol with only the zero point exceptional). The remaining mixture has nondecaying spatial covariance of a label indicator. This is an ordered example, not a proof about all possible pure-state constructions.


**Frozen order and extra fields (L140–141), right with a minor precision about W2.4.** For a centred one-site label function f, the covariance is Var(f) δ_{xy} at **all** pairs of times for the product law. The global G-invariant version needs more than a single transitive label. For instance take the centred scalar product of the live and first spare vectors in the same cell. It has positive variance since the labels are independent and the orbit is nontrivial. It also gives independent samples across cells. For L^{-3/2} sums against spatial tests on scale L, the second cumulant tends to Var(f) times the spatial test inner product, independently of both times. Boundedness and independence bound cumulants of order j > 2 by O(L^{3−3j/2}). Thus even the invariant observables give static spatial white noise. Its connected spectral measure has support at zero frequency and nonzero spatial momenta. Weyl vacuum Wick polynomials create finite sums of positive-energy excitations with total energy ≥ c times the magnitude of their total momentum. The identity term drops out of a connected covariance. The two distributions cannot agree. The same effect in (a) occurs for the whole spare matrix algebra. This is a specific failure of "no further light fields" at nonzero fluctuation normalization. If the short draft definition allowed arbitrary powers chosen to make every extra limit identically zero, it would be vacuous as a test for extra fields. The counterexample is to the intended nontrivial scaling criterion.

**Mirror and many-body scope (L142), right as a residue bound.** The spectral-arc estimate after Lemma 19 implies by adjoints that for normalized ρ tests the total one-body spectral weight in |θ| ≤ εδ is ≤ (δ/c′)², likewise for the two sea contractions. Momentum is not an eigenmode label in a general sample. "Vanishes with p" should mean the energy-scale estimate or the rescaled limit. A strict ρ gap, a dispersion curve in a random sample or a nonzero weight for every test would not follow from (1).

One can even check leakage for this law. The free ρ←ℓ block is −iε mν + O(ε²|p|²) uniformly on the zone. Taylor-expand in ε and use that the off-diagonal block and its first momentum derivatives vanish at zero for **every** small ε by Lemma 17. The remaining second momentum derivatives of the ε remainder are uniformly O(ε²). Since m ≥ (2λ/π²)|p|², for sufficiently small ε the block has trivial kernel at nonzero p. R acts unitarily on its output. Thus a purely ℓ eigenvector cannot occur on an antiperiodic torus in this range. The low levels can have small mirror admixture without an additional independent light channel. No many-body Floquet gap follows. Multi-excitation phases add modulo 2π, and even the one-body phases already accumulate at zero as the volume grows.

**Scope of the group statement (L143).** Right for replacing (b) while retaining a connected complex chiral symmetry, an admissible constant block, the stated spectral hypotheses and the every-configuration demand. As an unqualified no-go for finite labels with any continuous group it is wrong. In addition to the disconnected example above, freeze X to one direction e, take a singleton label with the connected stabilizer Spin(9), and keep the very same finite-depth tick. The estimates and light 16 persist. Now N(e) is a symmetric invariant and the restricted 16 is real, so the holes balance the particles. This loses W2.1 and the required complex action. It is **not** a counterexample to H or to the qualified sentence at L128. For full-support finite-label product disorder, an a.s. *uniform local norm inequality* can also extend to constant patterns by testing finitely supported vectors and using cylinders of positive probability. An arbitrary a.s. scaling claim alone has no such implication.

**Ground state, uniqueness, remaining limits (L144–148).** The stated nonclaims are right. Filling a one-body logarithm fibrewise proves no R-GEN ground-state inequality. In (a) the formal sum of implementing generators includes the routing operations and depends on their implementation even when they cancel in the final circuit. In (b) even that gate prescription does not apply. Nothing proves uniqueness, a pure symmetric vacuum meeting the target, cubic symmetry, a gauged model, explicit numerical thresholds, or a derivation from a more constrained cellular law. One should not infer impossibility of every pure stationary state of the finite law from mixedness of this one.

For other invariant measures the same conditional construction gives stationarity, symmetry and the uniform fermion limits. Clustering uses mixing and also forces mixing on cylinder functions, hence on the register process by density. Local absolute continuity in (b) is needed for integrating the local equivalence classes; global absolute continuity is unnecessary on the quasi-local algebra. For a different mixing example tilt each independent site's live/spare pair law by 1+ηf with f the centred invariant scalar product above and η small and nonzero. Conversely let Xₓ be i.i.d. uniform unit vectors and choose independent fair bits. At x use Xₓ on bit 0 and −X_{x−e₁} on bit 1. This is rotation invariant, stationary and finitely dependent, yet neighbouring labels are antipodal with probability at least 1/4. It is locally singular on that event. This checks the caution in L145.

The list covers the main physical failures relative to the supplied target. For literal completeness add the distinction between the finite **specified** G and any larger symmetry, the locality/algebra and point-state qualifications in (b), the cell conversion for W2.3, and the precise hypotheses of the no-go at L143. Neither version provides the joint finite quantum, Standard Model, pure-vacuum data. The sites use 64 K³ fermionic modes plus registers, and no local gauge-invariance or charged-sector construction of the target has been supplied. There is no proof here of dynamical disorder averaging, absence of all extra scaling fields, or a no-go for moving quantum registers. The indication of open work at L12 and L148 is justified as a limit of this construction, not a conclusion about all other models.


## Computational cross-check and boundaries of this review

I inspected static_register_tick.py L16–111 and static_register_tick.txt L1–19. The sign-character and derivative arguments above are independent of that code. For a separate numerical check of the small uniform model I used Pauli-vector multiplication. Sandwiching dI+iσ·w by equal rotations about A through parameter a sends

    d → d cos(2a) − (A·w) sin(2a)
    w → w + A [d sin(2a) − (1−cos(2a)) A·w].

I built the two spin walks and the mixing walk this way, rotated the holes, and reduced the constant symmetric unitary flavour pairing to identical copies by changing the hole flavour basis. This leaves one 8 by 8 Nambu problem at each of the 8³ antiperiodic momenta, repeated four times. For κ = 0.5, λ = M = 2 and ε = 0.2, the complete numerical summary of the independent run was

    uniform paired |theta|/eps (1,128,129) [0.646659 0.685218 1.260459]
    pairing off (1,256,257) [0.772173 0.838334 1.780502]
    minimum of fifth of eight by momentum 2.146736
    untuned abs slopes [0.088223, 0.03884]

The slopes use the two steps 0.4 and 0.1. These round to the supplied results. The printed "lowest heavy" is an ordering statistic, not a proof of branch identity. For the random runs the script diagonalizes 2−u−u* with eigenvalues 4 sin²(θ/2), which loses the sign. The script's normalized multilinear interpolation (L55–61) has no uniform denominator bound and is **different** from the theorem's. The small model, K and step need not lie in the proved range. The log reports two sample separations. I did not rerun its random eigensolver or use its output to certify counts. The analytic argument applies to the actual model and does not depend on either sample.

Only REPORT.md was written. The numerical calculation used one process with the BLAS and parallel runtime thread counts set to one and small dense matrices. No Lean, network, outside papers, earlier reports or other repository files were used. Historical and credit claims, including any priority search, external comparisons at L129 and L150–151 and the status of other projects, are not mathematical premises and were not independently verified.


## Verdicts

"Right" includes standard steps filled in above. Rows testing an unqualified reading are separated from the propositions with their actual hypotheses.

| Statement | Verdict | Independent path used | Failing step or none |
|---|---|---|---|
| §2(a) group and register | right | Fixed-space union, kernel and finite orbit | none |
| L30 example, both invariant counts | right | Central volume action and even Clifford span | none |
| §2(b) group and classical register | right | Measure-preserving pullback and Clifford covariance | none |
| (a) interpolation existence and equivariance | right | Lipschitz stereographic coning on ordered face orbits | none |
| (a) matching and Lipschitz estimate | right | Shared ordered data and finite maximum along paths | none |
| (b) interpolation existence and equivariance | right | Simultaneous full-measure independence and affine poles | none |
| (b) matching and uniform Lipschitz estimate | right | Nested poles, threshold lengths and segment subdivision | none |
| L40–49 free matching and angles | right | Pauli frame, signed mode shifts and branch expansion | none |
| L51–57 finite quantum circuit, invariance and generator norms | right | Flavour bundles, direct slot routing, norm splitting | none |
| L55–57 continuous hybrid circuit and symmetries | right | Coordinate permutations and signed translations | none |
| L57 inner edge limitation in theorem range | right | Infinite separation rank on a diagonal pair | none |
| Lemma 17 | right | Exact sandwich derivative and adjoint comparison | none |
| Lemma 18(a) | right | Norm Taylor expansion of one-body product | none |
| Lemma 18(b) | right | Weighted 2 by 2 matrix and stencil estimate | none |
| Lemma 19 and choice of K, r, ε | right | Two projected output bounds and duality | none |
| L89 exclusion of eigenvalue 1 and of the π arc | right | Antiperiodic grid, zero-measure point, chord bound | none |
| §4 state (2) | right | Self-dual CAR polarization and measurable local diagonal | none |
| G.1 stationarity and symmetry | right | Conditional covariance and diagonal intertwining | none |
| G.1 spatial clustering | right | Square-summable cross contractions and cylinder mixing | none |
| G.2 one-body levels and no extra branch | right | Quasimode injection, tight sequences and orthogonal limit count | none |
| L114 endpoint caution | right | Countably many analytic exclusions and adjacent windows | none |
| G.3 evolution and scaling | right | Folded Fourier norm, telescoping and time rounding | none |
| G.3 sea, sign, residue and all stated correlations | right | Independent energy-bin proof, filter check and conditional Wick expansion | none |
| H(i) | right | Joint spectral atoms and connected orbits | none |
| H(ii) | right | Fixed labels and comparison on CAR generators | none |
| H(iii) | right | Isotype log, closed projector curvature and local degree | none |
| L128 Nambu conversion and qualified constant-block consequence | right | Conjugate holes, reflected momentum and isotype imbalance | none |
| L133–135 supplied results, W2.1 and smeared W2.3 correlator | right | Central phase and explicit cell field with change of units | none |
| L139 mixedness and finite-register phase warning | right | Central or diagonal conditioning, resolvent determinant comparison | none |
| L139 if read as point states or coherent sums also in (b) | wrong | Null-set quotient and central projections | Point vectors and their coherences are unavailable in (b) |
| L140–141 frozen fluctuations and failure of no-extra-fields criterion | right | Invariant two-slot statistic and spectral support | none |
| L142 one-body mirror qualification | right | Spectral-arc weight and off-diagonal Taylor bound | none |
| L143 obstruction retaining H and complex chiral target | right | Periodic block with unbalanced irreducible content | none |
| L9, L120, L143 as a necessity of finite **full** symmetry or blanket ban on continuous symmetry | wrong | Four-plane extension with extra Spin(6), or fixed Spin(9) block | H needs the connected chiral imbalance and spectral hypotheses |
| L144–148 ground-state, uniqueness and remaining nonclaims | right | Generator dependence, alternative mixing laws and singular example | none |
| §6 as a fully qualified, exhaustive list | wrong | Comparison with both observable algebras and SMG1 | Specify the scope of L139 and L143, extra symmetry, cell units and missing target data as above |

statement static-register-stationarity (Theorem G as written): right  
statement finite-label-obstruction (Proposition H as written): right
