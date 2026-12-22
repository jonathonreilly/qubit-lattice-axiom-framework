# Independent check of the W2 arguments

**Theorems A, B, C and all three conclusions of D are right in their stated finite-volume and scaling domains.** The incorrect estimate is in `w2-finite-range.md` line 68. The second kernel moment of the auxiliary pairing grows at least as fast as the inverse mass scale. Line 89 already gives the way around it. The perturbation evolves entirely in the other factor. The report below derives the required estimates, including the powers in the induction.

I use **right** for a proof I can complete as written, **wrong** for a false assertion or a gap in a necessary claim, and **undecided** where I cannot settle the claim. A proof failure would not by itself disprove its conclusion.

## Checkpoint

These are local snapshots. SHA-256 prefixes are `b771ada10e81` for GOAL, `f3bec065f447` for w2h, `f662958389f1` for w2-finite-range, `760e481a9971` for the runner and `fd1a4d109f2f` for the supplied paper. There is no Git repository here. Line references are to these files. No earlier check is used as evidence.

Review complete. I used the supplied sources and one local exact arithmetic run. No network, Lean job or floating-point gap scan was used. Only `REPORT.md` was created. P16 at fixed `K=19` remains conditional. The independent fixed-field proof is for S16, and the gate and tick obligations in GOAL remain outside these arguments.

## Conventions and scope

I take positive even `n`, fixed odd `K` and the antiperiodic translations on the fine fermions, so translation by a full period implements parity. Balls and interaction centres are coarse unless specified. A bound on a rapid interaction refers to an exhibited decomposition, including a bounded density for an extensive scalar. Constants may depend on the fixed model. A norm at a given output order may cost finitely many higher input orders. The size of an interaction and the norm of the extensive operator on a torus must be distinguished throughout.

**Algebra and T1.** I ran `python3 -B exact_algebra.py` once with the numerical thread limits set to one. Its complete output was

```text
charges of 1,10,5bar under 5-2k: [-3, 1, 5]
N symmetric : True
Clifford relation (2X.Y = sum z w' + w z') : True
N covariant under so(10) : True
dim Sym^2(16)^Spin(10) : 0
dim Sym^2(16)^U(5) : 0
dim Sym^2(16)^SU(5) (control, expect 1) : 1
```

Independently, write `γ(X)=Σ(z_i d_i + conj(z_i) c_i)` on exterior powers, `c_i=d_i†`, and `B=∏(c_i+d_i)`. The five factors are real symmetric orthogonal involutions which anticommute. Thus `B^T=B`, and conjugation by `B` exchanges `c_i,d_i`. Consequently `Bγ(X)` is symmetric, preserves chirality and has the required polarized adjoint product by CAR. Commutators of two Clifford vectors are skew for `B`. Exponentiating gives the required contragredient covariance of the bilinear form. The even degrees have charges `5,1,-3`. No pair adds to zero. Removing the circle leaves just the scalar square invariant since the other summands have no duals present. This also supplies the lower bound on invariant dimension that modular elimination alone would not supply. Here the unitary subgroup notation refers to the stated charge convention, or the lift of the unitary subgroup to Spin. The vanishing only needs its Lie algebra.

There is a global group convention to flag in w2h 126–127. If `U(5)` means the ordinary matrix group with quotient map `(g,z)↦zg` from `SU(5)×U(1)`, the displayed charges do **not** descend. For a primitive fifth root `ζ`, the kernel element `(ζI,ζ⁻¹)` acts on the charged 10 by `ζ²ζ⁻¹=ζ`. Use the spin lift of the unitary subgroup, or say explicitly that these are Lie algebra charges. This qualification leaves the invariant-space computation and the actual on-site Spin symmetry intact.

The Nambu hole rotation uses `J conj(σ_i) J⁻¹ = −σ_i` and the opposite parities of `S,m`. The off-diagonal pairing is spin scalar in that basis and differences have norm `|X−Y|`. The mass has no matrix element from the open low ball. Antiperiodicity removes the only zero in that ball. These checks give the P1 identities with the charge convention above and the exact low symbol for S16. For the conditional P16 remark I checked `paper.txt` 2056–2089 and 2281–2285. The support of the new mixing is below `1.2/19`, the removed pairing ends at `.2`, and the fine mixing starts above `.34`. The change indeed misses the field-dependent block. I did not certify Craig's numerical table or infer an unconditional P16 pass. GOAL 48–49 allows S16 separately.

## w2h.md

### Lemma 1 (58–93) — right

I checked the face selection by splitting into `a* < 1` and `a* ≥ 1`. In the first case the centre is always present, and when the last coordinate is released the list drops to the singleton centre, the **smallest** member in inclusion order. In the second case at least one coordinate stays fixed and the centre can only enter. Thus the chain is ordered by inclusion even when it is traversed out of order in `t`. Proper inclusions raise rank. Threshold equalities of measure zero do not affect either integral.

At most four distinct corners occur along with the centre. Even at `n=2` all eight corners of a cube are distinct. Conditional on the listed corner vectors, one unused corner in the centre sum has a continuous sphere law. This proves independence in the linear-algebra sense almost surely, also with up to three uniform vertices, by excluding proper affine subspaces. The list of tests is finite on each torus and works for all weights simultaneously. For nested affine hulls the shorter projection vector of the larger hull has scalar product equal to its squared length with the other vector. Dividing by the lengths preserves positivity. The rank intervals place the two vertex selections in the same inclusion order. Hence both normalization denominators have the stated lower bounds.

On each orthant the four moving thresholds change the integrand on measure at most `16‖Δy‖∞` in coarse units. Normalization on vectors of length at least `a` costs at most `1/a` by the cosine law. This gives `32√5 < 72`. Subdivide a straight shortest segment at sign and cube crossings. Face values agree since the fixed side is shared and the centre is absent there. This proves the torus estimate. Deleting zero weights leaves the same rule with denominator 4 and the same spatial ranks, including on uniform-only faces. The affine projection, averaging and thresholds preserve the stated symmetries. On each closed weight cell the coefficients before normalization are affine with uniformly bounded slopes, and both denominators stay separated from zero. No bound on derivatives in the **data** is needed or implied.

The quantifier is almost every set of vertex data, all weights for those data. This does not give an equivariant formula at arbitrary singular configurations. For GOAL's arbitrary orientations I also checked the fallback in `paper.txt` 2191–2259. If the affine hull contains zero, project the first coordinate vector with nonzero projection onto the perpendicular of the span and normalize. The dimension bound ensures existence. For nested lists, if only the larger needs fallback its pole is orthogonal to the smaller span. If both need fallback the first usable index can only increase. When it increases the smaller pole lies in the larger span, and at equal indices the unnormalized scalar product is the squared length of the more restricted projection. Thus the nonnegative products and the spatial bound persist for arbitrary data. The coordinate choice can break rotation covariance on the exceptional set. This distinction matters for the quantifiers in T1 and Lemma 4.

### Theorem A (97–119) — right

I squared the operator retaining the entire `ρ` space. In the new coordinate `w=τTv` the diagonal cost for `v` becomes `E²+1` up to norm `‖[E²,T]‖`. The other error is `τ[s,T]`, since `τT` is skew. The mixed term is `2 Re⟨mu,w⟩`. Completing the two-dimensional diagonalization gives the smaller eigenvalue

$$
 |S|^2+\big(\sqrt{1/4+m^2}-1/2\big)^2.
$$

This is at least `sin²(1)/4 > .177` in the transition, by the alternating series lower bound `sin(1)>4241/5040`, and at least `(3−√5)/2` beyond it. Where `u` is absent only `E²+1` remains. In particular one must not cut the transformed `w` to high momentum. For the commutators expand in infinite-lattice shifts, represented on the torus with seam signs of modulus one. All aliases are bounded by the same absolute first moment. The three odd real symbols have purely imaginary coefficients with a common factor `i`, so the Pauli matrix norm is the vector length. Lemma 1 gives an error at most `C/K`, zero at uniform field. Choosing `K` as stated leaves `.100`. This proof uses only the spatial estimate and even applies to any unit field with it. The low block is exactly the claimed one. It gives no estimate for a fixed small `K`.


### Lemmas 2–4 and Theorem B

**Lemma 2 (131–142) — right.** For a local normalized Fock ground section `ψ` put `α=⟨ψ,dψ⟩`, with the ket slot linear. The horizontal derivative is `K_iψ` because `[[P_i,P],P]=P_i` and the vacuum expectation of `K_i` vanishes. Then

$$
 (d\alpha)_{12}=-\langle[K_1,K_2]\rangle
 =\tfrac12\operatorname{tr}P[P_1,P_2].
$$

Indeed the two projector derivatives are off diagonal, and replacing both by their commutators with `P` negates the occupied diagonal of their bracket. The half is the Nambu trace factor. A parallel coefficient solves `dc=−αc`, so the positive boundary `1→2→3→1` gives the **negative** integral of this curvature as in `Φ`. One can multiply cell holonomies to avoid any global gauge choice. On a tetrahedron the differential of the trace form vanishes by odd off-diagonal degree, and tangential derivatives agree on shared facets. Ordinary Stokes with cancellation gives zero in the Lie algebra. This last conclusion could not be inferred from exponentiated holonomies alone.

**Lemma 3 (144–150) — right.** The stabilizer has trivial action on the line, so the orbit section is continuous and single valued. The only two-vertex pole is `(s+t)/|s+t|`, with the continuous value `s` on the diagonal. This extends the generic construction there. Along a nonantipodal edge all spatial ranks use only this pole and the endpoints, on fixed parameter cells, so the piecewise Kato ODE depends continuously on the pair. Reversal inverts the phase. Reflecting in the difference direction and in a perpendicular direction gives an orientation-preserving exchange, which lifts to Spin. The phase is thus real, and deforming the pair to the diagonal gives `+1`. Spatial constancy during the edge was unnecessary.

**Lemma 4 (152–161) — right.** For linearly independent fixed `s,u`, all other columns needed for almost every `(t,X)` pass the same finite rank tests as in Lemma 1. The traces and integrals are measurable and bounded at fixed volume by the gap and the weight derivative bounds. Fubini therefore applies. The ratio with `u` in the numerator has exponent, modulo the exponential,

$$
 \int [\Phi(u,t,X)-\Phi(s,t,X)+\Phi(s,u,X)]\,dt
 =\int\Phi(s,u,t)\,dt.
$$

Face consistency is essential here, including the ranks on the uniform-only triangle. Simultaneous rotation preserves the trace and measure. Interchanging the fixed pair negates the integral by reparametrization, so the integral vanishes. Equal references are immediate and opposite ones use an intermediate noncollinear reference and a finite intersection of full-measure sets. Apply this comparison to `s,gs` for each fixed group element. All equalities needed are in the rotor Hilbert space. No uncountable intersection of conull sets occurs.

**Theorem B (166–202) — right.** In a quasiparticle basis the centred uniform Fock lift is a sum of occupation projections weighted by positive one-body energies. The rotor sum adds a unique constant vector and gap 1. Since `.42²=.1764<.177`, integrating the individual lower bounds with the common rank-one kernel from Lemma 4 proves the asserted gap. The phase in `V_s` matters for rotor conjugation. Covariance and Haar integration give symmetry. The full Hamiltonian uses the centred variable part and the uncentred free low part. The subtracted scalar has uniformly bounded density. Filling the negative low eigenvalues gives a unique sea at every allowed volume.

Here are details of the locality check that I also use in C. Choose the auxiliary cutoff real, even and between zero and one. In the added block the squared energy is at least `1/64`. The low projector is fixed, hence differentiating the extended projector or taking the trace curvature introduces no low contribution. For bounded `H'` with this uniform gap, use

$$
 \operatorname{sgn} H'=\frac{H'}{M}
 \sum_{m\ge0}\frac{\binom{2m}{m}}{4^m}(1-H'^2/M^2)^m,\qquad M>\sup\|H'\|.
$$

The norm ratio in the power is strictly below one. Fixed-order parameter derivatives cost polynomial factors in the degree. Cutting hopping range and degree at `h` incurs superpolynomially small operator norm error by a telescoping power estimate, since the cut operator still has a uniform gap for large `h`. Paths then have range `O(h²)` and see the rotor data only a bounded extra distance away. This also works for the trace **density**, using the finite Nambu block at a site. Successive approximants give rapidly summable local shells. Converting a matrix estimate to local quadratic terms costs only a polynomial number of entries. Exceptional sets in the multiplication operators are immaterial in essential supremum. The argument gives the required bounds on an actual interaction, without applying a spatial cutoff to the sharp low projection. Integrating the scalar density and evolving the resulting even interaction are justified by the polynomial estimate proved below for Lemma 8. Thus the sum with the free low part is rapid. The exact two-point assertion on the low ball follows by the CAR factorization.


One can choose the local expansions measurably by the path construction. Taking matrix elements and integrating the uniformly bounded shells then gives a rapid average even on the infinite-dimensional rotor spaces. For covariant **approximants** to `W_s` use `κ T_s` in the auxiliary low block, with `s` held fixed when differentiating in the simplex weights. The exact derivative and curvature are unchanged, since that block is constant in the weights. The truncated hopping and polynomial formulas are then covariant under simultaneous rotations of the data and `s`. This avoids relying on cancellations between the low and high parts of a spatially truncated expression with a fixed symmetry-breaking reference.

### Product stability (w2h 204–225)

**Lemma 5 — right.** First take the Hermitian parts term by term. Resolve the vector produced by one term with the orthogonal products of `n_i` and `1−n_i`. Outside its support the local factors remain in their reference lines. For each excited set use the same graded identification with the chosen ball first and its complement in the product reference. This fixes all signs even if individual reference factors are odd. The created vector has the same parity on that ball as its vacuum, so the rank-one subtraction is an even local operator. Its adjoint kills the vacuum. For a fixed nonempty set the subtractions sum to zero by projecting `Ao=0` onto that set. Scalars cancel separately.

For terms of radius `r` group by first site and integer covering radius, rounding the diameter up if needed. There are `O((1+r)^4)` groups in dimension three, and within each the vectors are orthogonal with a common bra, so the cost per group is at most the original operator norm. The larger ball stays within radius `4r` for integer radii. The literal count `2r+1` of radii uses graph or max distance, or the integer rounding above. Even with exact Euclidean diameters, counting possible endpoint pairs gives a polynomial and changes only a fixed loss of order. A repaired local term `B` satisfies `B=F_B B F_B`, with the subscript denoting its support ball. Summing the resulting form bound over balls containing a specified site costs a further fixed moment. For example, with rounded radii it suffices that `Σ_x(1+dist(x,i))^{4−c}` converge. One can take the loss order `c=16` throughout, distinct from the positive coercivity coefficient. For one localized observable the same regrouping keeps its original centre and a rapid profile. This last assertion concerns an observable annihilating the vacuum, as in the lemma.

**Lemma 6 — right.** Here is a direct filter check, also for the later scale estimates. Choose a real even Schwartz function `f_ν` with transform supported strictly inside `(−ν,ν)` and value one at frequency zero, scaled from a fixed such function. Take the decaying odd primitive with `w_ν'=δ_0−f_ν`. With Fourier sign `+itω` one has

$$
 i\widehat w_\nu(\omega)=-(1-\widehat f_\nu(\omega))/\omega,\qquad
 Y=\int f_\nu(t)\,e^{itH}d e^{-itH}\,dt .
$$

The second identity is integration by parts, including the jump. It avoids losing an extra interaction moment in the commutator. The skew generator has the correct sign for `U'=FU`. The filter kills the off-block derivative of the transported Hamiltonian across a gap larger than `ν`. Equivalently, differentiating the isolated ground projection gives `P'=[F,P]`. This uses the spectral theorem and works with infinite-dimensional rotors at finite volume. The time moments for `w_ν` cost `O(ν^{−p−1})` for `0<ν≤1` and those for `f_ν` cost `O(ν^{−p})`.

On the initial simple gapped interval use `ν=c/4`, with `c` now the lower bound in `A≥cN`. Lemma 8 controls the integrals without any assumption on a gap along the evolution times. On `0≤λ≤1` a second use controls conjugation by the moving frame. The extensive scalar derivative can be removed by subtracting the vacuum expectation of each term in that frame, costing at most a factor two. Lemma 5 gives the form inequalities `−MN≤C'≤MN` with uniform `M`. Integration and `N≥1−|o⟩⟨o|` exclude first loss of the isolated eigenvalue or of the gap by norm continuity at each finite volume. Take `λ₀≤min(1,c/(2M))`, omitting the second restriction for `M=0`. Only finitely many moments enter this threshold. Each additional requested generator order can use its own finite list of input moments.

**Lemma 7 — right.** Conjugate each `n_j` by the inverse evolution. Locality and the single-centre part of Lemma 5 give a bound by a rapidly weighted sum of ball excitation projections. Summing over `j` costs a ball volume and gives `Y*NY≤CN`. Conjugation now yields the claimed lower bound with `1/C`. The vacuum assumption is needed before the single-centre argument.

### Locality input, w2-finite-range.md 17–28

**Lemma 8 — right**, including the polynomial dependence and the usable choice `p(k)=4k+30`. I used the following completion of the overlap estimate. It matters that the norm is `sup_x Σ_r`. Simply replacing it by `Σ_r sup_x` at the same order, or using a borderline row-sum estimate at order 6, would be unjustified.

Write `b=⌊r^{1/4}⌋`. Keep only the short internal interactions in the approximating dynamics, taking skew parts first. Duhamel can be applied with the *restricted* evolution on the observable and the full evolution outside the commutator. Thus only omitted terms intersecting the ball are needed. Input tails cost `O((1+r)^{-p})‖B‖_p`. For the long interactions sum first the centres within `2r` using the radius tail, then the rest using radius at least the distance minus `r`. This is bounded by `C(1+r)^3(1+b)^{3-p}‖G‖_p`. The time integral costs `2τ‖B‖_0`.

For the short boundary commutator, iteration of the usual commutator differential inequality gives chains of overlapping balls. To see the recursion, differentiate the commutator of the evolved input with a fixed output, discard the homogeneous commutator by unitary conjugation and bound the source by twice the input norm times the commutators for each interaction meeting its support. Iterating replaces the current support by the last interaction support. This works also for a reversed two-time evolution and even CAR interactions. Each overlap can be overcounted by a site in it. At each time the site matrix is bounded by
$$
 M_{uv}=\sum_{Z\ni u,v}\|G_Z\|,\qquad Z=B_s(z),\ s\le b .
$$
It has `ℓ²` operator norm at most `C g` for `g=sup_t‖G_t‖_6`. Indeed, for any site vector `v`,
$$
 \langle |v|,M |v|\rangle
 \le C\sum_z\sum_s (1+s)^6\|G_{z,s}\|\,(M_{\rm av}|v|(z))^2
 \le C' g\|v\|_2^2 .
$$
Here `M_av` is the maximal ball average. Its `ℓ²` bound is uniform on the tori by volume doubling. Explicitly, selecting disjoint balls in decreasing radii and covering with their triples gives the weak `(1,1)` bound. Apply it at level `t/2` to `|v|1_{|v|>t/2}` and integrate the distribution function against `2t\,dt`. Ball volumes are at most `C(1+s)^3` even when wrapped. This proof avoids a possible logarithm from summing the worst row over centres.

The two end indicators cost at most `C(1+r)^3` together. For `r≥32` a boundary term is at least `r/2` from the retained input. A chain of length `m` has displacement at most `2bm`. Insert `exp(2m−r/(2b))≥1` on contributing chains and sum the ordered time integrals `τ^m/m!`. This gives the exponential in line 27. Summing the boundary terms costs another `C(1+r)^3g`, followed by the Duhamel time factor. This proves (c) in the stated large-radius regime. Else use the trivial norm bound, also for bounded radii. The weighted small-radius sum grows at most like `C(1+τg)^{4(k+1)/3}`. For the long tails the power after weighting is `k+3+(3−p)/4`, below `−1` for the stated `p`. Telescope consecutive ball approximants, including the initial bounded-radius term. This proves the claimed interaction norm estimate and its single-centre version with no dependence on local Hilbert dimension.


### Theorem C (229–257) — right

I get a uniform product comparison as well as the stated spectral gap. All compressions here are restrictions to the register space. In particular the compression of a local operator is local there, and shrinking the one-site space does not inflate its norm. The generator is compressed before taking the evolution. The individual dressed vacua need not remain equal.

**(a) Right.** Subtract the ground energy of the fixed gapped low factor. Each compressed evolution acts trivially on it. The joined average is a tensor sum and restriction to its low ground vector detects every excitation, or ground degeneracy, in the variable factor. The artificial pairing need not be Spin invariant.

**(b) Right.** For the uniform field, the diagonal blocks of the squared matrix are `E²+a²,E²+1`. The off-diagonal block has modulus `(1−a)|m|`. The scalar two-by-two determinant is
$$
 (E^2+a)^2+(1-a)^2|S|^2 .
$$
With a nonnegative auxiliary cutoff it is uniformly positive since `E²+a≥1/64`. At `a=1` scaling the kinetic and mixing terms out preserves the lower bound 1. Use the transport in the direction **from** the on-site pairing to the desired Hamiltonian. The on-site paired ground vector has definite parity. The ensuing uniform-field path has speed at most `π` and leaves the extended low block fixed. Either meridian choice at the antipode suffices, with a measurable choice of paths. Matrix smoothness and the gap give uniform rapid kernels. Thus `D_s o` is the correct ground vector up to phase.

**(c) Right.** Relative to the on-site quasiparticles, annihilation of the vacuum forbids the two-creation part, hence also its adjoint. The one-particle energy is at least `1/8` by the extended gap. Write `L=(h−1/16)^{1/2}` and sum the squares `(La)_i†(La)_i` by site along with `a_i†a_i/16` and `Q_j`. The square root is taken away from zero, so its kernels have rapid tails. The total site occupation plus the rotor excitation dominates the projection off the site vacuum. This gives `A_s≥N/16`. The pieces need only be quasi-local, positive and vacuum annihilating.

**(d) Right.** I checked uniformity by fixing a desired error before taking the register limit. At infinite register `W_sD_s o` and `W_eD_e o` agree up to phase by Lemma 4, also at the fixed antipode. Thus `B_x o=0` there. This alone gives no uniform limit in volume. The following order of approximations does.

1. Use the finite path expansions in the proof of B, also for the one-body Kato paths, their transports and the square root in (c). A bounded-time one-body transport can be cut in its ordered series with factorial tail. Uniform speed, uniform gaps and the bounded kernel moments allow these approximations in any fixed required order. Approximate `A_{s,x}` as well as the generators. For the square root one can work directly with the smooth uniform-field Fourier matrices. Vacuum energies do not enter the row squares.
2. Restrict the evolutions for this local observable to a sufficiently large ball. The single-centre argument of Lemma 8, or its Duhamel estimate for a generator difference, bounds the resulting error uniformly, including after local compression. Use covariant cutoffs for `W_s`. A patch of the exact infinite-tail expressions could still depend on `n`. After the finite path approximation a patch with no wrapping has precisely the same formula on all sufficiently large tori. The antiperiodic seam can be moved off it by signs, preserving the product reference up to phase. There are only finitely many smaller volumes and patch positions. All these approximations can have arbitrarily small error independent of `Q,n,s`.
3. On each fixed patch extend compressed generators by zero on the complementary rotor space. Strong convergence of the product projection on this finite patch and uniform boundedness give strong convergence of both evolutions and their adjoints by the ordered series and dominated convergence. In the norm being estimated one can cancel the leftmost unitary and use `A_{s,x}D_s^*W_{s,Q}^*φ_Q` as in line 247. Here `φ_Q→φ`. The adjoints for reference `s=ge` are conjugates of the ones for `e`. Uniform convergence on the compact orbit of the fixed `φ` follows from a finite net and the unitary norm bound. The remaining left multipliers have a uniform bound and are independent of `Q`. No continuity of the choice of meridian at `−e` is required.

Comparison with the infinite-register value now costs twice the approximation error plus a term vanishing with `Q`. This proves the supremum claim. Strong convergence on the full torus with a volume-independent rate was never assumed.

**(e) Right.** Take a positive decreasing envelope `β_R` for the uniform norm tails of the local expansions, decaying faster than any power. For the approximant supported in the radius-`R` ball, the norm after right multiplication by `p_x` equals its norm on `o`. Thus `‖B_x p_x‖≤η_Q+2β_R`. The double projection preserves positivity and kills `o`. Choose `Q` with `η_Q≤β_R`. Group the short correction into one ball of radius `R`, of norm `O(β_R)`. For `r>R` the correction to the radius-`r` term has norm at most a constant times `β_{r−1}`. Dividing by `√β_R` leaves at most `C√β_{r−1}` on that tail, and `C√β_R` at radius `R`. This proves the claimed uniform moments after division, even when tails are very small. Pull back by `Y_s` before applying Lemma 6. Positivity and annihilation identify the perturbed ground state exactly. Consequently the composed unitary preserves the reference line and Lemma 7 applies in the required direction, giving a uniform `c'>0`.

**(f) Right.** Average the corrected inequalities in the common frame, then use Lemma 6 on the difference from the true average. The bounds on the divided corrections and on `c'` are independent of the chosen large ball, so one may fix the radius for both smallness conditions and then take **all** sufficiently large `Q`. There is no need to average choices of the stability unitaries. The final frame consists of `T` and the last stability transport. It gives coercivity after centring, which is stronger than a spectral gap and is needed below. Remove the fixed factor by (a). The unique variable ground line carries a trivial Spin character. Its pre-centring energy is bounded by the extensive norm, so subtracting it is a rapid scalar adjustment.


## w2-finite-range.md after Lemma 8

### Filter, truncation and polynomial choice (32–51) — right

**Filtered identity.** Let the multiplier act as the identity on `ρ`, and in the corresponding hole convention on the doubled space. The one-body generator has zero rows and columns on the low `ℓ` space. Rotor projection preserves these identities. On the support of the other rows `f=1`, so the generator is unchanged by the two multipliers. The extracted kinetic term commutes with the whole compressed evolution. The mixing has just one `ℓ` endpoint. These give the stated identity including the freedom to centre by a scalar. In `I[φ]` the notation for the kinetic term means bilinears of filtered fields. Keeping the scalar from the traceless lift does not insert any unfiltered field.

**Truncation.** I used Hermitian bond terms for the seed, skew bond terms for the generator and a translation-covariant assignment to centres, for example half at each end. Use the same selection for a term and its adjoint. Conditional averaging of the rotor dependence is contractive and equivariant. Before compression one may perform this averaging on the multiplication kernels. Their local shell estimates from B persist, and projecting the local coefficients costs no norm. For polynomial `φ` each retained evolution for one centre has support in a ball with radius bounded by `D²+O(D+1+deg φ)` in coarse units. No finite-depth expansion of that evolution is needed. A zero of `φ` removes the oscillator from the entire even algebra used at that centre. This would not follow from spatial truncation of the attached legs.

I checked the estimates needed later for `I_D` itself and its **first variation**, uniformly in `D`. For a single-centre observable write `|B|_{x,k}` for the weighted sum of shell norms about `x`. Attaching one translated leg costs at most its absolute weighted kernel sum, by `1+r+|z|≤(1+r)(1+|z|)`. Differentiation replaces one such sum by the sum for the variation. The unfiltered entries have all moments, and each term has at most two attached legs. Centre restrictions only remove entries. In particular the generator selected for each seed has uniform interaction bounds even though the selection depends on the seed centre.

One useful commutator estimate, obtained by summing only intersecting balls, is
$$
 |[G,B]|_{x,k}\le C_k\|G\|_{k+4}|B|_{x,k+3}.
$$
For an input shell of radius `r`, a term of radius `s` can contribute only from distances at most `r+s` and the output radius is at most `r+2s`. The centres within `2r` cost `O((1+r)^3)`. Beyond them one sums a fourth power of inverse distance. Thus Duhamel with one differentiated generator between two single-centre applications of Lemma 8, plus the differentiated seed, costs only a fixed finite input order. For example one may take a kernel order `h≥p(p(d)+4)+4` for output order `d`, increasing it if using coarser shell decompositions. No power of `D` is needed.

First compare the full and core-truncated expressions without the `D²` restriction. The omitted tails and the error of conditional averaging tend to zero in every fixed moment by the local expansions, so Duhamel gives convergence. For the restriction at the seed, omitted core centres are at distance at least `D²−O(D+1)`. In the preceding commutator estimate an intersection with such a centre requires a large evolved seed shell or a large interaction radius, which can include a long filtered leg. Taking extra moments makes the bound decay faster than any prescribed power of `D`. This proves convergence in the asserted sense, uniformly on bounded sets of all kernel moments. It also explains why smallness of a variation at the infrared scale will not be lost when `D` is chosen large.

**Polynomial choice.** Use symmetric finite Fourier sums of the smooth periodic targets. Products of `sin l_i` with prescribed leading monomials span the finite jet space by triangular elimination. Correct the jets, then project onto the real scalar or vector cubic symmetry type and the required parity. The desired jets already have these symmetries. The corrections tend to zero in every fixed smooth norm. Taylor's formula gives (1), including the boundary of the inner ball. The approximation errors can be enlarged to one `e_r→0` controlling any fixed finite list of additional derivatives. The order is fixed before the approximation degree.


### Protected family and start (60–71)

**Family and splitting (62–66) — right.** At `|l|≤μ` the kinetic symbol is exactly `l` and every filtered leg is zero. The auxiliary mass has support in the decoupled factor for `0<μ'≤μ`. The mass breaks Spin only there. At the smaller protection cutoff in step (ii), `|l|≤μ/2` remains a common factor, including its boundary.

**Uniform kernel assertion (68) — wrong as written.** The first bound `C_k(μ')^{-k}` is fine. The parenthetical uniform bound `C_R` through `h≤R−4` for **all** symbols in `H'` is false. Choose `R≥6`, `h=2`, `μ'=μ↓0` dyadically. On a coordinate ray there is a point `p` in the transition with `∂₁²θ(p)≠0`, since the cutoff has two different constant plateaus. For the added symbol `m_{μ'}`,
$$
 |\partial_1^2 m_{\mu'}(\mu'p)|
   = a\,|\partial_1^2\theta(p)|/\mu'
   \le \sum_z(1+|z|)^2|\widehat m_{\mu'}(z)|.
$$
This diverges. It is also a counterexample for a bound uniform over **finite** tori. For each fixed scale the signed periodizations converge in the weighted absolute sums as `n→∞` through even integers, by cutting the absolutely summable infinite tail first. Equivalently, use second differences on a mesh much finer than `μ'`. No zero momentum is required.

**Repair and quantitative estimate.** Restrict the uniform parenthesis to the unjoined symbols. Use `C_k(μ')^{1-k}` for the added pairing. To see this and the estimate actually needed for the induction, a smooth rescaled bump `b_\lambda(l)=A_\lambda b(l/\lambda)` with bounded compactly supported profiles has
$$
 |\widehat b_\lambda(z)|\le C_m |A_\lambda|\lambda^3(1+\lambda|z|)^{-m},
 \qquad \|b_\lambda\|_k\le C_k|A_\lambda|\lambda^{-k}
 \quad(m>k+3).
$$
Use a change of variables and integration by parts, then sum in three dimensions. Signed periodization only improves the bound. For the protection corrections the profiles after division by `e_r μ^R` have bounded derivatives through `h+4≤R` by (1) and the product rule. This holds for the two cutoffs and their difference. Thus these corrections cost `C_R e_r μ^{R-h}` at order `h`, **three powers sharper** than the coarse estimate in line 68. The sharper estimate is needed to reproduce the displayed bookkeeping in line 88 if `h` is the actual input order. The pairing has amplitude `aμ'` instead. It never needs a uniform second moment in the transport of the insertion, for the reason at line 89.

**Start (70–71) — right.** Use the final product frame in C(f) at a fixed sufficiently large `Q`. On the decoupled low modes the interpolation of the two nonnegative masses has a uniform gap. Already for `|l|≤μ₀/4` both are bounded below by `aμ₀`, and outside this region the kinetic energy gives a lower bound. The ratio of the final to the initial absolute energies has a positive infimum. The Kato rotation identifies the corresponding occupation projections momentum by momentum. After centring, comparison by the minimum of this ratio and 1 holds for the tensor sum with the unchanged positive factor. This explains why the product comparison persists even if the old frame mixed the factors.

At fixed `μ₀` the limits of the filtered seed and the kinetic symbol are exact because `f=0` and `S=l` on the cutoff support. The joint limit in `r,D` follows from the uniform estimates above. After the fixed frame, divide the error by a small constant chosen using the finitely many stability norms, taking `r,D` large enough in those norms. One may keep the divided error uniformly bounded in each other fixed order as well, since the divisor is fixed and the undivided families are bounded. Lemma 6 then gives a uniform `b₀>0` and uniformly bounded starting transport. Shrinking `b₀` if desired causes no difficulty. No uniform-in-scale bound on the joined mass was used at the start.

### Induction and bookkeeping (73–91)

**Step (i) (77–79) — right.** Work with both Hamiltonians centred. On `|l|≤μ/8` the masses at the two ends are exactly `aμ` and `aμ/2`. Outside that ball the old energy is at most `√2|l|` wherever it is changed. The interpolation is gapped by a fixed multiple of `μ`. The projector and its path derivative, in coordinates `l/μ`, are bounded smooth profiles on the varying region. The Kato generator vanishes off that region. The rescaled-bump estimate gives `C_k μ^{-k}`. After the rotation each low occupation costs at least half its previous value, and the unchanged rest is nonnegative. Thus the new frame `V=Y U_μ` gives `C(0)≥b_μ(μ/2)N`, with vacuum `o`. This works for an empty shell or an empty low ball as well.

**Step (ii) (81–87) — right.** I obtain the claimed estimate without the false parenthesis at line 68. During the interpolation the Hamiltonian is the sum of a fixed joined operator on `|l|≤μ/2` and a varying rest operator. Its derivative is an even operator in the rest algebra. Indeed every differentiated leg contains the cutoff difference and every undifferentiated filtered leg still vanishes on the common low ball. The kinetic variation has the same exclusion. This is an algebraic exclusion even for the restricted evolutions in `I_D`. In particular the joined and unjoined Heisenberg evolutions of the derivative coincide at every real time. This observation in line 89 is sufficient to avoid the incorrect uniform estimate. The spectral transport is justified by the **joined** gap, while its locality bounds can be taken with the **unjoined** dynamics.

**Bookkeeping (85–91) — right**, with the following derivation of the two compressed bounds. Use a fixed integer loss `c` from Lemma 5 and set
$$
 p(k)=4k+30,\qquad j=p(c),\qquad d=p(j).
$$
Choose `h≥d` large enough for the single variation and undifferentiated kernel bounds at order `d` above. All these orders precede `R`. Provided `R≥h+4`, the unjoined norm through `d` is bounded uniformly, and
$$
 \|\dot H'\|_d\le C_R e_r\mu^{R-h}.
$$
At a general fixed output order one gets (2) with a fixed loss by the same finite-moment operations. If a derivative order exceeds `R`, the rescaled symbol derivative uses `μ^m` at order `m>R` and the smooth approximation error at that order. A single error sequence can bound each fixed seminorm up to its own constant by a diagonal choice. Only the finite list through `h+4` is needed here.

Set `ν=b₀ μ/16`. Lemma 8 at order `j` costs `(1+|t|)^d` and bounded unjoined norms. Using both filter formulas from Lemma 6 gives
$$
 \|F\|_j+\|Y\|_j\le C_R e_r\,\mu^{R-h-d-1}.
$$
Using the averaged formula for `Y` is useful here. Estimating a bare commutator by two order-`j` norms would not in general be valid. These generator estimates hold before invoking persistence of the spectral gap. Each order `k≤j` of the new small generator fits a bound `C_k μ^{-k}`. The earlier Kato paths fit the same bound since their scales are larger. Concatenation takes the **maximum** of the generator bounds and adds the durations. Apply Lemma 8 to this whole evolution once. For `U(t)=D(t)V`, where `D'=FD` along the protection change, centring the derivative by its vacuum expectation gives
$$
 \|\dot C\|_c
 \le C(1+\log(1/\mu))^j(1+C_j\mu^{-j})^j\,\|Y\|_j
 \le C_R e_r\mu^{R-P},\qquad P=h+d+1+j+j^2 .
$$
There is no iteration of the moment loss over the number of scales. One may start with `c=16`, giving `j=94` and `d=406`. Large orders here are existence bounds.

Choose `R=P+12`. Fix the model and register as in C, take uniform starting thresholds and `b₀`, and take the approximation degree sufficiently large **after** these choices, with `D` beyond the uniform truncation threshold. The constants for the small generator use the unjoined estimates, independent of the moving frame. They can first be bounded using `e_r≤1`. Together with the uniform starting and Kato bounds this fixes the frame constant. One can now make the final `C_R e_r≤b₀/100`. In particular neither `b₀` nor the required order depends on an as yet unknown decreasing scale gap.

While the ground line is isolated by more than `ν`, the filter transports it, `\dot C o=0`, and Lemma 5 gives the two-sided derivative form bound. Initially `C(0)≥b₀ μN/4`. Subtracting at most `(b₀/100)μ^{12}N` cannot reach the first gap threshold. The endpoint coefficient loses at most `(2b₀/100)μ^{11}`, whose dyadic sum from `1/8` is smaller than `b₀/2`. This proves the claim on every finite torus, uniformly. In particular line 68 is a false auxiliary assertion, but is dispensable in the argument actually given for the induction.


### Theorem D, conclusion 1 (53–55, 95) — right

Let `m_n=√3π/(Kn)` and take the largest allowed dyadic `μ≤μ₀` with `2μ<m_n`. Then `μ≥min(μ₀,m_n/4)`, including equality cases of the dyadic cutoff. Both modifications vanish on the mesh. The induction gives a unique ground state and gap at least
$$
 (b_0/2)\min(2\mu_0,\sqrt3\pi/(4K))\,n^{-1}
$$
for `n≥2`. Uniqueness and the absence of nontrivial Spin characters imply invariance. This uses fixed `K`. The range and local norm bounds are uniform in volume. The written truncation of exact finite-torus kernels does not by itself say their coefficients are literally identical at different volumes. The claim here is uniform finite range and the finite-volume conclusions. A stronger requirement of a single list of volume-independent coefficients should be specified separately. If needed, finite path core approximants as in C(d) can be used before the protection argument to remove residual large-volume dependence. They must be selected before the filtered legs are attached.

### Theorem D, conclusion 2 (56–57, 97–99) — right

Here “unit-time evolution” has the time-dependent meaning used in line 99. I obtain the stated fixed-order bound, with no claim about a single time-independent logarithm or simultaneous smallness at arbitrarily high orders.

At one step let `J` denote the fixed joined low Hamiltonian centred at zero, and `R(t)` the centred rest operator. Write `D(t)` for the protection transport, `V` for the initial frame from step (i). Then in the product comparison
$$
 C(t)=V^* D(t)^*(J+R(t))D(t)V,\qquad
 C(0)\ge (b_0\mu/4)N .
$$
Tensor identities are suppressed. Since `D(t)` acts only on the rest, it is also the filter transport computed with the symmetric unjoined Hamiltonian. Thus it commutes with Spin and coarse translations, even though the joined mass itself breaks Spin. No use of a uniform gap for the unjoined system is needed.

A point about the frame in line 98 is important. The full `V` need not factor across low and rest. First integrate the derivative bound and dominate `N` by `4C(0)/(b₀μ)`. Then conjugate **both sides** by `V`. This yields
$$
 (1-\delta)(J+R(0)) \le
 J+D(1)^* R(1)D(1) \le (1+\delta)(J+R(0)),
 \qquad \delta\le C e_r\mu^{11}.
$$
Only now compress to the ground line of `J`. Equivalently evaluate the original framed inequalities on `V^*(\psi_J\otimes v)`. A direct assertion that the full product frame respects the momentum split would be unjustified. The displayed transfer is a unitary change of test vectors and fills the compressed step. Add the unchanged nonnegative free low operator back to the resulting relative inequalities. This compares the centred **unjoined** endpoints. The rest at the starting scale has a simple zero and gap at least `b₀μ/4` by restriction of the joined lower bound. This supplies `R_μ` and one possible `g₀=b₀/4`.

Compose in decreasing scale order. On a fixed torus the sequence terminates when the cutoffs are empty. Each factor has a relative loss `O(λ^{11})` at scale `λ`, so both products differ from 1 by `O(μ^{11})`, sufficient for the stated exponent. One may make every loss smaller than `1/2` in the original choice of accuracy. Assign each transport time `λ/(2μ)` and use zero generator on unused time. The rescaled bound is at most `C(2μ/λ)λ^{12}≤2Cμ^{12}` through order `j`. If already below the mesh use the identity. No Kato mass rotation or starting frame occurs in this small symmetric transport.

### Theorem D, conclusion 3 (58, 101–104) — right in the stated scaling sense

**Spectrum.** Choose a dyadic `μ` within a factor two of `L^{-1/2}`. For fixed `B` the entire window, enlarged by the relative error, lies below `g₀μ` for large `L`. Min–max in each joint translation and Spin sector gives matching ordered levels with errors at most `O(Bμ^{10})` in rescaled energy. All excitations in the matching free window involve momenta much smaller than `μ/2`. Hence restricting to that ball loses no continuum Weyl levels in the window. Total excitation momentum there is bounded by the excitation energy in fine units, so coarse momentum folding creates no extra copies.

For **absolute** momentum labels one also needs the vacuum translation phase. The on-site paired product is even per site and invariant, including under the antiperiodic seam sign. Uniform Kato paths and the reference dressing commute with translations. Choose the squares in C(c) by translated rows. Then the sum of the projected corrections in C(e) is translation invariant, and the final gapped interpolation in C(f) carries the trivial translation character to the true joined ground state. The start and both scale paths preserve it by the same continuity of an isolated line with discrete translation eigenvalues. On the finite mesh the decoupled auxiliary mass can be removed without a level crossing. The free filled low modes at `l,−l` have cancelling momenta. Thus the rest vacuum contributes neither momentum nor a Spin character. If momenta are measured relative to the vacuum this additional check is unnecessary.

The precise uniform comparison is with the free field on the **same** rescaled antiperiodic box. For a fixed limiting side, e.g. `L=Kn`, this gives convergence with multiplicities by isolating each limiting energy cluster. With growing rescaled side the comparison still holds level by level, without a claim of a discrete infinite-space spectrum. Convergence does not imply eventual equality of counts at a sharp endpoint coinciding with a limiting level. The cutoff can be taken off the limiting spectrum or the cluster included with its vanishing error band.

**Two-point function.** For a fixed radius let `B_x=[F_{x,r},ℓ(u)]`. It is odd and localized, and its norm is at most `2‖F_{x,r}‖‖u_{B_r(x)}‖₂`. For `B=Σ_x B_x`, use `‖B‖²≤‖{B,B†}‖`. Disjoint pairs drop out, and the overlap graph has degree `O((1+r)^3)`. Bounding products of norms by the half-sum of their squares and counting how often each input site is covered gives
$$
 \|B\|^2 \le C(1+r)^6\sup_x\|F_{x,r}\|^2\,\|u\|_2^2 .
$$
Now `Σ_r(1+r)^{3-j}<∞`. Integrating along the small transport proves the claimed norm estimate, also for adjoints. There is no factor of the volume from a plane wave.

Let `A=D_μ^*(H_{\rm fin}-E)D_μ` and `H=H_μ`. Their zero lines agree by the upper form bound and positivity. Inverting `1+L A` between the bounds with `1+L(1±ε)H` puts its difference from `(1+LH)^{-1}` between scalar multiples of the identity of size `O(ε)`, uniformly in `L`, for `ε=Cμ^{10}<1/2`. Every continuous function vanishing at infinity on the positive half-line can be uniformly approximated by polynomials in `(1+x)^{-1}`. Thus the difference tends to zero for time-smeared evolutions at scale `L` by applying this to the Fourier transform of the time test. This argument does not use norm continuity of the unsmeared real-time evolution in an extensive perturbation.

For example take an `L^{-3/2}`-normalized spatial Schwartz test sampled at `y/L` with antiperiodic periodization. Its discrete Fourier coefficients are proportional to
$$
 (L/(Kn))^{3/2}\sum_{m\in\mathbb Z^3}\widehat u\big(L(l+2\pi m)\big).
$$
Every argument outside the low ball has length at least a constant times `√L`. Schwartz decay gives an arbitrarily small inverse power of `L` in the tail norm, by summing on the rescaled mesh. For bounded mesh spacing this is a bounded weighted Riemann sum. For large spacing the half-integer shift keeps the nearest point at least half a spacing away in each component. Aliases with `m≠0` have the same rapid bound. This also gives a bounded total norm. On the retained ball the exact positive-energy projector is `(1−σ·\hat l)/2` per flavour with frequency `|l|`. The reversed ordering uses its complement. Thus the limiting smeared distribution has unit residue and speed. For an infinite-space distribution take `Kn/L→∞` so the free sums tend to integrals. For fixed rescaled side the result is the corresponding free torus distribution.

I have used W2.3 in the Hamiltonian two-point scaling sense expressly described in these files. GOAL does not supply a separate formal definition of the consumer's W2.3. Neither an exact free ball for the finite-range model, an infinite-volume ground-state construction, nor a gate or tick implementation follows from this check.


## Verdicts

The two rows on charges distinguish the invariant calculation from the possible global reading of the notation. The line 68 error is isolated from the induction in the rows below.

| Statement | Verdict | Independent path used | Failing step or none |
|---|---|---|---|
| P1 identities and invariant dimensions with the spin lift | right | Exterior algebra, Clifford conjugation, charge sums and the integer runner | None |
| w2h 126–127 if read as ordinary matrix `U(5)` with the displayed central charges | wrong | Test the kernel of the usual product quotient on the 10 | The representation does not descend under that convention. Use the lifted subgroup |
| Lemma 1 | right | Split at `a*=1`, nested affine projections, threshold displacement and face restrictions | None on the almost-everywhere domain |
| Theorem A | right | Unitary change of the full `ρ` coordinate, exact smaller eigenvalue and first Fourier moments | None |
| Lemma 2 | right | Fock connection, sign of horizontal transport and cellwise Stokes | None |
| Lemma 3 | right | Continuous two-pole formula, lifted exchange and reversal | None |
| Lemma 4 | right | Fixed-pair rank test, Fubini, tetrahedron and intermediate reference | None |
| Theorem B | right | Common-kernel lower bound and local polynomial expansion of the gapped extension | None |
| Lemma 5 | right | Graded local excitation projections, orthogonal regrouping and ball counting | None. Use integer covering radii for the literal count |
| Lemma 6 | right | Explicit filter primitive, averaged derivative and first-loss argument | None |
| Lemma 7 | right | Inverse local evolution and summation over centres | None |
| Theorem C(a) | right | Restrict the centred tensor sum to the fixed low vacuum | None |
| Theorem C(b) | right | Exact determinant and reverse gapped path to the product frame | None |
| Theorem C(c) | right | Quasiparticle square root by rows and site occupation bound | None |
| Theorem C(d) | right | Finite paths before patch restriction, strong convergence on a compact orbit | None |
| Theorem C(e) | right | Decreasing tail envelope, normalized corrections and two unitary comparisons | None |
| Theorem C(f) | right | Average the corrected form bounds and perturb once in the common frame | None |
| Theorem C overall | right | Fix the radius before the register threshold and remove the auxiliary factor | None |
| Lemma 8 | right | Overlap chains via an `ℓ²` maximal-average estimate and telescoping shells | None |
| Filtered form | right | Zero columns and rows, kinetic split and exact CAR subalgebra | None |
| Truncation and first variation | right | Single-centre commutator and Duhamel estimates uniform in `D` | None |
| Polynomial symbols and finite range | right | Symmetric jet correction and whole filtered legs | None |
| Protected family and exact split | right | Common low algebra at both cutoffs | None |
| Uniform joined kernel bound | wrong | Nonzero cutoff second derivative and fine-mesh limit | Finite-range 68, uniform `C_R` for the added mass. Use `C_k(μ')^{1−k}` |
| Start of the induction | right | Fixed-scale energy ratio, product frame from C(f) and stability | None |
| Induction (i) | right | Scalar energy ratios and rescaled Kato generator | None |
| Induction (ii) | right | Rest-only insertion, unjoined evolution and joined spectral continuation | None |
| Bookkeeping and induction claim | right | Rescaled Fourier volume factor, integrated filter derivative, single whole-frame estimate | None. Line 89 bypasses line 68 |
| Theorem D.1 | right | Largest dyadic below the mesh threshold and trivial character | None |
| Theorem D.2 | right | Undo the initial comparison frame, restrict to the low vacuum, compose relative forms | None for the stated fixed order and time-dependent evolution |
| Theorem D.3, spectrum | right | Sector min–max, translation character and comparison on the same rescaled box | None for convergence of levels and multiplicities |
| Theorem D.3, two-point distribution | right | Odd CAR overlap bound, resolvent order and rescaled Fourier tests | None in the Hamiltonian scaling sense |

