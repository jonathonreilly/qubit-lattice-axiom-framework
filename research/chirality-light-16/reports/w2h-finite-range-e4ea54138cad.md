595a1e2e001ef93a62f5ae821ad8d5d7f932baec08c33adf4fde01d87e000c90  w2h-v3.md
643224276d58f96274d2010c40c7c9719136fdd5bb2b990c8ea458b9e41a450e  w2-finite-range-v3.md

# Recheck of the revised W2 arguments

## Findings

**All five results stand.** The changed mathematical arguments are correct in the domains below. In particular the erroneous uniform estimate for the auxiliary mass is gone. The main qualification for users of the proofs concerns Lemma 6. Its quantitative input is the coefficient in `A ≥ cN`. A spectral gap alone cannot replace that coefficient.

Line numbers prefixed by H refer to `w2h-v3.md` and those prefixed by F to `w2-finite-range-v3.md`. I compared both pairs with `git diff --no-index`. The original file hashes still start with `f3bec065f447` and `f662958389f1`, respectively. The two lines at the top are the requested unmodified hash output.

| File | Diff | Changes checked |
|---|---|---|
| H | 3 insertions, 6 deletions | H9–16 status and scope, H123–124 unitary subgroup, H208–211 regrouping radius |
| F | 9 insertions, 7 deletions | F8–11 references and history, F68–69 kernel norms, F72 starting frame, F99–100 comparison of the rest factors, F103 box and momentum convention |

The status edits remove three open-obligation lines and point to other parts. They add no premise or proof of gates or tick stationarity. The description of the earlier kernel issue matches the old line 68. The commit and reviewer metadata and the contents of the external gate and tick files cannot be verified from this folder. I have used none of them as evidence. The checks below are direct calculations on the supplied texts.

### The lifted subgroup and the fixed-field argument

**H123–124 is right**, including the last use of `U(5)` for the invariant space. Put `W=ℂ⁵`. The lift can be written as pairs `(A,z)` with `A∈U(5)` and `z²=det A`. On even exterior degree `k` the action is `z⁻¹ ΛᵏA`. Indeed the infinitesimal exterior action acquires the spin correction `−tr/2`, as seen from the generators `a_i†a_j−δ_ij/2`. With `A=e^{-2it}g`, `g∈SU(5)` and `z=e^{-5it}` the charges are `5−2k`, giving `1₅, 10₁, 5̄₋₃`. At `t=π, g=1` the projection is the identity but the spinor action is minus the identity. The spinor does not descend. Its tensor square, hence also its symmetric square, **does** descend since the extra factor is `z⁻²=(det A)⁻¹`. All pairwise charge sums are nonzero. This proves the asserted vanishing for the lifted action and for the descended symmetric square.

**Lemma 1 and A (H55–116) stand.** No change of internal representation enters the one-body estimate. The spatial sets are nested in inclusion order, including the possible last singleton centre, which is then contained in all the others. Even on the size-two coarse torus all eight corners are distinct. An unused corner in the centre average gives the rank test for almost every set of data. The affine projections for nested hulls have nonnegative scalar products. The two normalized means have denominators at least `1/2` and `1/√5`. Moving the four thresholds gives `32√5<72` before conversion from coarse to fine distances. The weight cells and face agreements persist. The quantifier remains almost every data set and every weight on it.

In the square of the Hamiltonian set `w=τT v`, keeping all `ρ` coordinates. Commutation past `s,E²` costs at most their two commutator norms. The smaller eigenvalue where the `ℓ` coordinate is present is

$$
 |S|^2+\big(\sqrt{1/4+m^2}-1/2\big)^2 .
$$

It exceeds `.177` by the sine bound or by `m=1`. Else only `E²+1` remains. The absolute first Fourier moments times `72/K` control the error, including signed wrapping, uniformly in volume. Subtracting at most `.077` proves the claimed bound. The free block stays exact. This is the large-`K` S16 proof. The corollary at H118–121 still leaves P16 at `K=19` conditional.

**Lemmas 2–4 and B (H128–199) stand.** The occupied block of the commutator of `[∂_iP,P]` has the opposite sign to that of `[∂₁P,∂₂P]`. The vacuum trace contributes `1/2` and parallel transport integrates the negative connection, yielding H134. Cellwise Stokes cancels internal faces exactly. A lifted orientation-preserving exchange and edge reversal force the uniform phase to be real, and continuity from the diagonal fixes it to one. The averaged residual triangle integral changes sign under exchange and is rotation invariant. The comparison is for fixed references almost everywhere, with an intermediate reference for antipodes. This gives the same rotor Hilbert-space vector for each conjugated Hamiltonian. Averaging their common-kernel bounds preserves `.42` since `.42²<.177`. The auxiliary low pairing has a fixed projector in the varying parameters. Derivatives and curvature thus come from the gapped smooth extension without a sharp momentum projection in the local generator. These arguments use Spin, with no need for a matrix-group action on a single spinor.

### Integer radius, parity and product comparison

**H209 is right.** Use integer ball shells as in the sums in the texts. If a decomposition used real radii, collecting them at the next integer increases a moment of order `k` by at most `2ᵏ`. For `S⊂Z⊂B_r(x)` nonempty, its first site `i` is within `r` of `x` and `0≤⌈diam S⌉≤2r`. Thus the chosen ball lies in `B_{3r}(x)`, even for `r=0`, and there are at most `|Z|(2r+1)` possible pairs of centre and radius. The bound is valid for Euclidean distance. It would not follow just by counting unrounded Euclidean lengths.

Take Hermitian parts termwise. Use the same graded identification with `B(S)` first and the outside reference fixed for every vector with that excited set. Projecting `Ao=0` onto that sector makes its rank-one subtractions sum to zero over `Z`. In each ball group the ket components are orthogonal with the same bra, costing at most `‖A_Z‖` for the entire group. This loses at most four powers of `1+r`. For the form bound, a local Hermitian term killing the product is compressed to the excited subspace of its ball. Sum the ball bounds over centres covering a given site. A loss `q>7` suffices since `Σ_x(1+dist(x,i))^{4−q}` is bounded in three dimensions. One can fix `q=8`. This loss is distinct from the positive coefficient `c` in Lemma 6.

**Propagation to H213–254.** Lemma 6 applies this estimate to the centred derivative while the ground line is isolated. Lemma 7 applies the single-centre version to `Y* n_i Y`, sums to get `Y* N Y≤CN` and conjugates back. Both arguments retain volume-independent constants. In C(a–c) the auxiliary low factor is common, the determinant in the uniform pairing path is `(E²+a)²+(1−a)²|S|²`, and the square-root rows of `h−1/16` give positive local pieces with `A_s≥N/16`. In C(d) one must first make finite path approximations, including the local square-root rows, then restrict the dynamics to a patch. The gapped sign expansion in powers of `1−H'²/M²` for `M>sup‖H'‖` and finite hopping cuts give uniform tails. For covariant approximants to `W_s` one may use the fixed-in-weights low pairing `κT_s`, which leaves the exact derivative unchanged. There are then only finitely many volume geometries at fixed accuracy. Strong convergence on a patch is uniform on the compact Spin orbit of the limiting vector. This proves the required supremum limit using Lemma 4 at infinite register.

For C(e–f) take a decreasing rapid tail envelope `β_L` and then `Q` so that `η_Q≤β_L`. After division by `√β_L` the short correction has norm `O(√β_L)` at radius `L` and the longer corrections at radius `s>L` are bounded by `C√β_{s−1}`. The stability thresholds can therefore be fixed uniformly. Positivity identifies the corrected ground state, Lemma 7 gives a common coefficient of `N`, and the last application of Lemma 6 after averaging supplies an actual product frame. Restriction to the fixed low ground line gives C. The rounding change affects none of these limits.

### Polynomial locality and the revised kernel estimates

**Lemma 8 (F19–28) stands with `p(k)=4k+30`.** I checked the polynomial dependence because it enters both the stability threshold and the scale induction. In the radius-`r` approximation write `b=⌊r^{1/4}⌋`. Duhamel with the restricted evolution inside the commutator only needs discarded terms meeting the ball. For long terms the centres within `2r` cost `C(1+r)^3(1+b)^{-p}`, and farther centres have radius at least half their distance. The total is bounded by F25. For short boundary terms a chain from the retained input must cross `r/2` for `r≥32`.

One detail for F27 is that the given norm is `sup_x Σ_r`. A naive sum of worst rows at order 6 can lose a logarithm. For each time use the matrix `M_{ij}=Σ_{Z∋i,j}‖G_Z‖` of short interactions. It bounds the overlap chain by choosing a site at each overlap. For a vector `v`, with `M_av` the maximal ball average,

$$
 \langle |v|,M|v|\rangle
 \le C\sum_{x,s}(1+s)^6\|G_{x,s}\|\,(M_{\rm av}|v|(x))^2
 \le C'\|G\|_6\|v\|_2^2 .
$$

The last bound is uniform on the tori. Disjoint ball selection and enlargement by three give the weak `(1,1)` bound by volume doubling. Apply it to `|v|1_{|v|>t/2}` at level `t/2` and integrate against `2t\,dt` to get the squared-norm estimate. Iterating the commutator inequality gives ordered integrals bounded by `τ^m/m!` for chains of length `m`. Insert `exp(2m−r/(2b))≥1` on contributing chains. The two end indicators together cost `O((1+r)^3)`, and summing boundary terms costs at most another `C(1+r)^3‖G‖_6`. This gives F27. In the complementary range the trivial bound costs a power at most `4(k+1)/3` of `1+τ‖G‖_6` after summation. The long tail has weighted power `k+3+(3−p)/4<−1`. Telescoping proves F20, also for a single fixed centre. The constants are independent of the number of states per site.

**Kernel norms (F68–69) are right.** For `b_λ(l)=A b(l/λ)`, change variables and integrate by parts in the largest Fourier coordinate. For a fixed compact smooth profile or profiles uniformly bounded in `C^m` on a fixed compact set,

$$
 |\widehat b_\lambda(z)|\le C_m A\lambda^3(1+\lambda|z|)^{-m},
 \qquad
 \sum_z(1+|z|)^k|\widehat b_\lambda(z)|\le C_k A\lambda^{-k}
 \quad (0<\lambda\le1,\ m>k+3).
$$

The factor `λ³` cancels the number of sites on the Fourier scale `1/λ`. Signed periodization onto the antiperiodic mesh can only reduce the absolute bound with shortest distances. A constant depending only on amplitude for arbitrary varying smooth profiles would be false, as modulation of a fixed bump shows. The required profile control is present here.

For the added mass this gives `C_k(μ')^{1−k}`. To verify actual nonuniformity, choose a point `p` on the cutoff transition where `∂₁²θ(p)≠0`, which exists along a coordinate ray because of the two distinct plateaus. The absolute second derivative at `l=μ'p` is `a|∂₁²θ(p)|/μ'`, bounded above by the second kernel moment. This excludes a uniform bound at every order at least 2. At each fixed scale the signed finite-torus moments approach the infinite ones as `n` increases by absolute summability. The divergence is for the symbol or uniformly over volumes. At fixed `n` the added mass eventually vanishes on the mesh.

For the unjoined operator the two corrections are `χ_μ(l)(l−κ_r(l))` and `−χ_μ(l)φ_r(l)`. The two kinetic terms with `χ_μ` would not separately have the claimed smallness. For either remainder `u`, the chain rule and (1) at F49 give, on `|p|≤2`,

$$
 |\partial_p^\alpha u(\mu p)|\le C_R e_r\mu^R,\qquad |\alpha|\le h+4\le R .
$$

Apply the bump bound with `m=h+4` after multiplication by the fixed cutoff. The same reasoning works for the cutoff difference in F82. This gives exactly `C_R e_r μ^{R-h}`. The background multipliers are uniformly smooth by convergence in F46. The bound used in F89–90 is therefore available without applying it to the joined mass.

## What the proofs give downstream

### (a) Starting frame — yes, term by term in the interaction sense

The strengthening at **F72 is right**. Fix `K,Q,R` and the accuracy choices in C, with the starting scale `μ₀=1/8`. The frame from C(f) is `T` from H243 followed on its right by the last stability transport. Its generators have bounded moments at every fixed order, independently of `n,r,D`. To replace the auxiliary pairing, both masses in F71–72 are at least `aμ₀` on `|l|≤μ₀/4` and the kinetic energy is at least `μ₀/4` outside that ball on the changing modes. Take the nonnegative cutoff of C(b). The interpolated energies stay uniformly positive there. The low Kato rotation is smooth with fixed support. It identifies the occupation projections and the ratio of the final to the initial absolute energies has a positive lower bound. The unchanged rest is positive after centring. This gives a fixed rapid frame `V₀` in which the limit operator is `A≥c_*N` and `Ao=0`, with `c_*>0` uniform.

At this fixed scale the cutoff corrections converge to zero because `f=0` and `S=l` on the cutoff support. By the truncation estimates in (c), up to a scalar the new operator in that frame is `A+Δ_{r,D}` where `Δ_{r,D}→0` jointly in every fixed interaction order, uniformly in `n`. Conjugation by `V₀` costs only fixed higher orders. The following choice avoids dividing by a possibly tiny, parameter-dependent error norm.

1. Choose a fixed positive `δ` below a common Lemma 6 threshold for the base `A` and perturbations of norm at most one through the finite order `m` in (b).
2. Take `r,D` large enough that `‖Δ_{r,D}‖_m≤δ`. Use `d_{r,D}=Δ_{r,D}/δ` and run the stability path to `λ=δ`. At each higher order the divided errors are still uniformly bounded because `δ` was fixed and the original family has uniform moments.
3. The filter construction and Lemma 8 bound every fixed generator order uniformly on this path. Append it to `V₀`. Only finitely many bounded-time stages enter, and the centred endpoint dominates `(c_*/2)N`. Take `b₀=c_*/(2μ₀)` or smaller.

In particular one may choose the telescoping shell decompositions in the proof so that for the time-dependent generator `G` of `U₀`, at every order `m'`,

$$
 \sup_{t,n,r,D,x}\|G^{r,D}_{x,s}(t)\|
 \le C_{m'}(1+s)^{-m'} .
$$

Here the same lower thresholds for `r,D` work for all `m'`. The supremum over parameters can even be taken inside a weighted sum over `s` by using two extra moments. This is a termwise majorant for a constructed decomposition. It gives no bound independent of volume for the norm of the extensive sum and imposes no bound on arbitrary cancelling decompositions.

### (b) Quantitative stability — yes for the comparison coefficient, no for a spectral gap alone

Here is an explicit sufficient threshold from H213–219 and F19–28. Use the loss `q` in Lemma 5, `j=p(q)` and `m=p(j)`. Let `ν=c/4` and choose an even real Schwartz function `f_ν(t)=νf(νt)` of integral one with Fourier support in `(−ν,ν)`. The decaying odd primitive `w_ν` of `δ₀−f_ν` is a valid filter. For `H=A+λd`, integration by parts, including the jump at zero, gives

$$
 F=i\int w_\nu(t)e^{itH}d e^{-itH}dt,\qquad
 Y=d+[H,F]=\int f_\nu(t)e^{itH}d e^{-itH}dt .
$$

This also verifies the sign and avoids paying an extra commutator norm. The order-`m` time moments cost at most `C_m(1+4/c)^{m+1}`. On `0≤λ≤1` a common bound for `‖F‖_j+‖Y‖_j` is

$$
 L=C_m(1+\|A\|_m+\|d\|_m)^m(1+4/c)^{m+1}\|d\|_m .
$$

Apply Lemma 8 once more to the evolution in `λ` and subtract the product expectation of each term of the transformed `Y`. This costs at most twice its interaction norm. While the gap exceeds `ν` the filter transports the isolated line, so this centred derivative kills `o`. Lemma 5 gives `−MN≤C'≤MN` with `M=C_q(1+L)^j L` after increasing constants. One may take

$$
 \lambda_0=\min\{1,\ c/[2(1+M)]\}.
$$

The integrated lower bound excludes a first loss of gap. Thus the **reciprocal** of a sufficient threshold is polynomially bounded in finitely many interaction norms and `1/c`, with a fixed perturbation normalization or its norm included. The proof controls a sufficient threshold and makes no claim of optimality. These are the interaction norms at H165–166. The extensive operator norm would generally grow with the volume.

For the stronger reading, use the full sites of H203–204 with definite-parity product `o` and the given reference-complement projections `n_i`. Pin the site at the origin and take

$$
 A_\epsilon=\sum_{\langle i,j\rangle}(n_i-n_j)^2+n_0+\epsilon N,\qquad d=-N,\qquad 0<\epsilon<1 .
$$

This is an even, range-one example in Lemma 6. No translation symmetry is assumed there. All fixed interaction moments are bounded independently of `ε,n`. The projections commute. In a joint eigenspace let `S` consist of sites where `n_i=1`. Every nonempty proper set costs at least one boundary edge and the full set pays the pin at 0. The spectral gap is therefore at least one. Yet the optimal uniform coefficient of `N` is `ε`, by testing the fully excited sector as the volume grows. At `λ=ε+1/n³` the reference and the fully excited sector tie at zero and a nonempty proper set `S` still costs at least `1−|S|/n³>0`. Hence a uniform stability interval can shrink to zero despite a gap bounded below and bounded interaction norms. Downstream uses of “gap” must supply the product lower bound or a separate quantitative route to it.

### (c) First variation — yes, including controlled rotations into a copy

F34–44 and F82–90 give this estimate by the same single-centre argument for each seed. The text defines scalar filtering. The following extension to a row of filters uses only the leg structure in that proof.

For a seed at `x` write `|B|_{x,k}` for the weighted sum of shell norms about `x`. For an even interaction `G`,

$$
 |[G,B]|_{x,k}\le C_k\|G\|_{k+4}\,|B|_{x,k+3}.
$$

Indeed a shell of radius `s` about `y` meeting an input of radius `r` has `dist(x,y)≤r+s` and output radius at most `r+2s`. Centres within `2r` cost `O((1+r)^3)`. For the others `s≥dist(x,y)/2` and four spare weights make the sum finite. This uses the supremum over centres in the stated order.

Attach the field `Σ_α Φ_α(l)ℓ_α(l)` on every filtered leg, with the adjoint on creation legs and the corresponding conjugate on holes. Here `α` ranges over the original and auxiliary copies. Put `|Φ|_h=Σ_α‖Φ_α‖_h` in the weighted kernel norms. One attachment costs its kernel sum since `1+s+|z|≤(1+s)(1+|z|)`. Each unfiltered seed or generator entry has at most two legs. A derivative replaces one with the varied leg. Conditional averaging and register restriction are contractions. The centre selections act on the **cores** and are independent of `Φ`. For every seed its restricted generator has uniform interaction moments, without any count of all terms in the ball of radius `D²`.

Duhamel gives the evolved differentiated seed and one time integral with a differentiated generator in a commutator between two evolutions. Apply the single-centre Lemma 8 twice with the displayed commutator estimate between them. At fixed output order `k` some finite `h` suffices, for example `h=p(p(k)+4)+4` using weighted kernel sums for the legs. Summing by the original seed centres gives

$$
 \|\partial_t I_D[\Phi(t)]\|_k
 \le C_{k,B}\,|\dot\Phi(t)|_h,\qquad |\Phi(t)|_h\le B ,
$$

uniformly in `n,D`. The dependence on `B` can be bounded by a polynomial. For convergence as `D` increases, the core tails vanish in all fixed moments. Terms excluded by the ball restriction have centres at distance at least `D²−O(D+1)`. In the Duhamel commutator they need a large evolved seed shell or a large interaction radius, so extra moments give convergence uniformly on bounded smooth families. The same estimates prove F40 and justify the truncation used at the start.

For `Φ=φu` with a unit row `u` rotating into the copy, the derivative is `\dot φ u+φ\dot u`. Constant rotations cost a fixed factor. Momentum-dependent rotations require control of the **combined** kernels and their derivative. For example, if the change of row and its time derivative have bounded rescaled profiles supported in `|l|≤2μ`, multiplication by `φ_r` from F49 gives the same `C_R e_r μ^{R-h}` estimate through `h+4≤R`. A pointwise unit row alone does not give a uniform moment bound over arbitrary rapidly oscillating rotations. Nor does this proof cover cutting the rotated legs in space after attachment.

### (d) Odd parity — yes. Band sites — yes for canonical localized modes

H203 requires definite parity at each site. A site may be odd, and the pattern can vary. Each reference projection is even. With a fixed ordering of graded factors, a component created by an even local term has unchanged outside parity and therefore the reference parity on the chosen ball. Its rank-one map from that ball's reference is even. For each excited set the reordering signs are fixed independently of the source term. Thus the cancellations in H208–211 are valid, and the even filter and evolution in Lemma 6 preserve the grading. A coherent mixture of the two site parities is outside these premises.

For band modes the lemmas require an actual graded product of sites, rapid interactions in those sites, and for Lemma 6 the bound `A≥cN` for **their** reference. A smooth periodic orthonormal Bloch frame giving complete canonical modes, including any required complement, suffices. The Fourier kernels of this change of basis and its inverse then have rapid moments, uniformly on the sampled tori for fixed smooth symbols. Canonical Bogoliubov coordinates work under the corresponding CAR conditions. If the basis varies in a family one needs uniform moment bounds for uniform conclusions.

Here is a norm transfer argument for general local terms, avoiding expansion into exponentially many monomials. For an even term `B` on a radius-`r` ball, average it by the commuting contractions `X↦(X+γXγ)/2` for each new Majorana `γ` outside the enlarged ball of radius `r+L`. On the even algebra these remove precisely the monomials containing the corresponding outside Majoranas. The error is at most half the sum of `‖[γ,B]‖`. Only old Majoranas inside the original ball contribute. Summing their change-of-basis tails bounds the error by

$$
 C_m(1+r)^3(1+L)^{-m}\|B\| .
$$

Telescoping in `L` preserves rapidity with a fixed moment loss. The inverse change works the same way. Unchanged rotor factors cause no extra cost. The lemmas can now be applied in the new sites without assuming that the coordinate change itself is generated by a bounded-time local evolution.

A smooth band **projector** alone is insufficient. Its projected site fields have anticommutator kernel `P(x,y)` instead of the identity kernel. A global orthonormal choice of modes, or a separately verified product structure and locality bounds, is required. The arguments also do not turn a ground state entangled in those sites into a product or infer the new coercivity bound from a spectral gap.

## Rechecking the induction and all three conclusions

**F76–92.** In the mass step the new energy is at least half the old one. Below `μ/8` both cutoff factors equal one and the new mass is half the old mass. Above that radius the old energy is at most `√2|l|` on the changing region and the new one is at least `|l|`. The interpolation there is gapped by a fixed multiple of `μ`. Its Kato generator is a smooth rescaled profile, zero outside the changing region, with moment bound `C_k μ^{-k}`. Identifying the occupation projections proves the centred comparison including the positive unchanged rest, also if the mesh misses the changing region.

For the protection step let `V` be this mass rotation times `U_μ`. Both endpoint filters and their interpolants vanish on `ℓ` modes with `|l|≤μ/2`. Every differentiated leg and the kinetic variation exclude those modes as well. The insertion is therefore even in the rest algebra. Its joined and unjoined Heisenberg evolutions agree at every time. The filter uses the joined spectral gap, and for the locality estimates one can use the uniformly controlled unjoined dynamics. The gap of the latter need not exceed the filter cutoff.

Here is the power count with the new estimates. Use `q` from Lemma 5, `j=p(q)`, `d=p(j)` and a kernel order `h≥d` from the variation bound at order `d`. Choose these before `R`. With `R≥h+4` the differentiated symbols give `‖\dot H'‖_d≤C_R e_r μ^{R-h}`. The two filter integrals in (b) with `ν=b₀μ/16` then give

$$
 \|F\|_j+\|Y\|_j\le C_R e_r \mu^{R-h-d-1}.
$$

Only the indicated finite orders enter. For (2) at other fixed orders one can enlarge `e_r→0` to dominate each fixed smooth approximation error up to its own constant, by a diagonal choice using F46. Derivatives above `R` on the rescaled ball carry a factor `μ^{|\alpha|}≤μ^R`. All further moment losses are fixed by Lemma 8 and the single variation.

Concatenate the earlier transports, the mass step and the current filter. The duration adds, while generator sizes take a maximum. Apply Lemma 8 **once** to the whole frame at order `q`. After centring the derivative, the norm is bounded by

$$
 C(1+\log(1/\mu))^j(1+C_j\mu^{-j})^j\|Y\|_j
 \le C_R e_r\mu^{R-P},\qquad P=h+d+1+j+j^2 .
$$

Thus F90's `P` is the exponent loss in the framed derivative bound at F87. The reference there to “(2)” points to the earlier unframed insertion estimate F84. The two bounds above make the intended use explicit.

Take `R=P+12`. With the starting thresholds and `b₀` fixed, the new generator is bounded through order `j` even with `e_r≤1`, independently of the old frame. The starting bounds in (a) and the mass rotations now fix the constants in the whole-frame estimate. Increase `r` so `C_R e_r≤b₀/100`, keeping `D` above the starting threshold. Lemma 5 bounds the absolute derivative in quadratic forms by `(b₀/100)μ^{12}N`. The total loss of coefficients, including any partial step, is at most

$$
 (2b_0/100)\sum_{s\ge0}(\mu_0 2^{-s})^{11}< b_0/2 .
$$

Consequently the joined gap in a protection step stays at least `b₀μ/4`. It cannot first reach `ν`. This closes the induction with no assumption of a uniform second moment for the added mass.

**Conclusion 1 (F55, F96).** Use the largest allowed dyadic `μ` with `2μ<√3π/(Kn)`. It is at least `min(μ₀,√3π/(4Kn))`. The joined operator equals `H_fin` on this mesh. The bound `b₀μ/2` gives a unique ground state and the claimed `c/n` gap at fixed `K`, with a trivial Spin character. Polynomial legs and the fixed core ball give finite range. Selection in adjoint pairs and translation-covariant centring preserve the stated symmetries. The claim is uniform in finite volume, without requiring the exact truncated torus coefficients to coincide at different volumes.

**Conclusion 2 (F56–57, F98–101).** The new paragraph is correct. Write `J` for the fixed centred joined low operator, `R(t)` for the centred rest, and `D(t)` for the filter transport starting at the identity. Additivity of the ground energies gives

$$
 C(t)=V^* D(t)^*(J+R(t))D(t)V .
$$

The filter acts only on the rest and commutes with Spin and translations by its unjoined formula. In particular it leaves `J` fixed. The mass step gives `C(0)≥b_μ(μ/2)N≥(b₀μ/4)N`. Integration on an arbitrary test vector `w` gives

$$
 |\langle w,(C(1)-C(0))w\rangle|
 \le C_R e_r\mu^{12}\langle w,Nw\rangle
 \le (4C_R/b_0)e_r\mu^{11}\langle w,C(0)w\rangle .
$$

Substitute `w=V^*(ψ_J⊗v)` with `ψ_J` the ground vector of `J`. This cancels `V` **before** restricting to the low line and gives exactly the two relative bounds for `D(1)^*R(1)D(1)` against `R(0)`. There is no factorization assumption on `V`. Simplicity and the rest gap follow independently by restricting the joined spectral bound to the ground line of `J`. Adding back the unchanged nonnegative free low operator preserves both inequalities. Thus `R_μ=R(0)` works with `g₀=b₀/4`.

At each subsequent scale `λ` insert the corresponding inequality by unitary conjugation. The products of the relative factors differ from one by `O(Σ_{λ≤μ}λ^{11})=O(μ^{11})`. The process stops on a fixed torus as soon as the mesh misses the cutoffs. A generator of order-`j` norm `O(λ^{12})` run in time `λ/(2μ)` has norm at most `Cμλ^{11}≤Cμ^{12}` after rescaling. The times sum to at most one. This proves the stated weaker exponent 10, also with the identity transport for an empty sequence. Only the symmetric protection transports enter. The generator is time dependent as in F101, and the small bound is at fixed order.

**Conclusion 3 (F58, F103–106).** The new box and momentum conventions are correct. Take a dyadic scale within a factor two of `L^{-1/2}` in F103. This harmless rounding implements F56 for general `L`. The enlarged window of order `1/L` lies below `g₀μ` for large `L`. The two-sided inequality and symmetry of the transport imply the ordered eigenvalue comparison separately in each joint symmetry sector. The vacuum carries the same labels under the transport. Measuring momentum from it removes the fixed rest momentum, and the unique rest line is Spin trivial. All contributing free momenta are small, with total absolute momentum bounded by the free excitation energy, so there is no coarse folding ambiguity at fixed `K` in the limit. This compares levels with multiplicities on the same rescaled antiperiodic box. It does not assert eventual equality of sharp counts at an endpoint equal to a limiting energy.

For the field, the odd commutators at radius `s` anticommute with adjoints at disjoint supports. Bounding the overlap sum by the degree times the sum of squared norms costs one ball volume, and counting the restrictions of `u` costs a second. The square root gives `C(1+s)^3 sup_x‖F_{x,s}‖‖u‖₂`. Summation needs only `j>4`. The zero lines coincide in the comparison frame. Inverting the form bounds after adding the identity gives a norm difference `O(μ^{10})` for the two rescaled resolvents. Continuous functions vanishing at positive infinity, including the time-test transforms, are uniformly approximable by polynomials in `(1+x)^{-1}`. For a periodized Schwartz test at spatial scale `L` the Fourier arguments are `L(l+2πz)`, of length at least a constant times `√L` off the free ball. The normalized tail is rapidly small by the Schwartz bounds. On the retained ball the energy is `|l|` and the positive projector is `(1−σ·\hat l)/2` per flavour. This yields the claimed unit speed and residue in the smeared Hamiltonian limit, with the infinite-space distribution when the rescaled side tends to infinity. No construction of an infinite-volume vacuum is implicit.

## Verdicts on the new texts

- fixed-field-gap (Lemma 1, Theorem A) — right
- fluctuating-field (Lemmas 2–4, Theorem B) — right
- finite-register (Lemmas 5–7, Theorem C) — right
- quasi-local-evolution-polynomial (Lemma 8) — right
- finite-range (Theorem D, conclusions 1, 2 and 3) — right
