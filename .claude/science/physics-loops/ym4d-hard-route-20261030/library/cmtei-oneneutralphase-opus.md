# cmtei: one neutral phase from a zero-electric-flux gap? (FINISH row 2279, Opus)

Status: complete. Author: Claude Opus 5.5 (laptop subagent), 2026-12-05. Checked by no one else.

Labels. PROVED = complete written proof here. CHECKED = checked by a named party. CITED = file and
line. ARGUED = reasoned step with a named gap. GUESSED = estimate or recollection. Floating-point
runs are guides only.

## 0. Sources read

| Source | Pin / path | Read |
|---|---|---|
| October submission | `OpenAI-YM-20261028` @ `3456e5e75cf8d4cd558955a5c7638fba2d68f464`, held copy `scratchpad/ext-2260-src/oai` (`git log -1` = that commit) | `ChallengeSpec.lean` (all, 190); `HierarchyBridge.lean` (all, 134); `Construction.lean` (all, 42); `YM/Phase/Mixture.lean` L1-148; `YM/OS/Slabs.lean` L1-170; `YM/Euclid/Table.lean` L1-139; `YM/Euclid/Words.lean` L110-148; `YM/Euclid/Null.lean` L74, L90-104; `YM/Euclid/Register.lean` L17-90 (grep); `YM/Labels/Reference.lean` L1-80; `YM/Labels/Polynomial.lean` L40-112 (grep); `YM/Euclid/Stress.lean` L25-56 |
| Team record | `~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/library/` | `cmteg-thermal-opus.md` (all, 472; §§4-7 and Example B L264-288 as asked); `cmteh-thermalport-astra62.md` (all, 341; §§2-7) |

Not read here: `YM/EveryPhase/Pack.lean` (Almanac) and `YM/EveryPhase/Projection.lean`. I use them
only as cmteh §6 cites them (cmteh L237-246). The group's `TwoPointPhysicalObservable.lean` is used
only as cmteg/cmteh cite it.

## 1. Answer in short

Yes, under the stated neutral target-torus premises, with the literal October declarations.

1. PROVED (finite). Every registered insertion whose stencil does not wrap commutes with the three
   flips. The twisted partition functions are positive, so `Z_0 ≥ Z_e` for every flux `e`, and
   `Z_0 ≥ Z/8`. On the reflected Gram form, and on every cyclic form `Tr(P Y)` with `Y ≥ 0`
   (two-copy, four-copy, padded), `ω_0 ≤ (Z/Z_0) ω_per ≤ 8 ω_per`.
2. PROVED. A common neutral subsequence exists: first in the mesh at each good period, then in the
   period along the refined order. The topology is pointwise on each test space `D_K`, made uniform on
   compact sets of tests by Banach–Steinhaus.
3. PROVED. The neutral gap passes to the limit: `D_{ω_0}(A,t) ≤ e^{-mt} D_{ω_0}(A,0)` for every padded
   positive-time polynomial, including the mixed scalar–stress word. The neutral OS space has a
   unique vacuum and spectrum in `{0} ∪ [m,∞)`.
4. PROVED from the October phase declarations (§6). The neutral limit is **one October phase**
   `x*`, and `x*` is an **atom** of the phase measure with `μ({x*}) ≥ liminf Z_0/Z ≥ 1/8`.
   No extremality is assumed. The atom is forced by Gram domination, neutral clustering and the
   October Gelfand structure (`Resolution.Out`).
5. PROVED from the October OPE declarations (§7). Phase `x*` is nontrivial. The two-point function of
   the centred trace in `x*` obeys the same short-distance law as the selected phase:
   `r^8 log²(1/r) ω_{x*}(Θ_c Θ_c)(r) → 3 dim g/π^4`. This gives a nonzero, correctly normalized
   excitation in the same state. The source of this lower bound is **not** domination. It is the
   OPE remainder clause, which October states for **every** state with **state-independent**
   coefficients, plus the fact that the dimension-zero field space is the line of the unit.
6. What it buys (§9). The October actor `L.actors x*` and its Euclidean table: O(4), RP in every
   axis, translations, growth caps (all CITED per phase), a time-generator gap `≥ m`, and nontriviality.
   It is not necessarily the public `selected` theory and not the unselected mixture.
7. Examples (§8). A direct sum with distinct one-point means is **not** excluded by the October
   premises; it only tests the general inference from neutral data to the mixture. There the
   bypass picks the neutral atom. A direct sum with all registered-field norm outside the neutral
   summand **is** excluded by the literal October premises (state-uniform OPE + selected
   short-distance law + one-dimensional `Field 0`).

First unproved step: the neutral target-torus premises themselves at the actual couplings.

## 2. Finite level

Notation. Periodic box `P^4`, lattice side `X = P/a`. `H` = gauge-invariant functions of one spatial
slice. `T` the Wilson transfer (positive, self-adjoint, trace class powers; CITED cmteh §2 L80-89).
`C_i` multiplies by `-1` every spatial `i`-link crossing one cut `x_i = c + 1/2`. For `z ∈ Z_2^3`,
`C_z = Π C_i^{z_i}`. For a character `e`, `χ_e(z) = (-1)^{e·z}`, `P_e = (1/8) Σ_z χ_e(z) C_z`.
`Z^z = Tr(C_z T^X)`, `Z_e = Tr(P_e T^X)`, `Z = Z^0 = Σ_e Z_e`, `Z_0 = Tr(P_0 T^X)`.

### 2.1 Registered insertions commute with the flips (PROVED)

CITED: `WilsonRegularity.invariant` and `localSupport` (ChallengeSpec L16-22). The concrete family
satisfies them (`regular`, HierarchyBridge L16-25). `g.image` contains the central `-1` (SU(2)).

Claim. Let an insertion sit at `x` with stencil sites `Σ = x + stencil`. Suppose the projection of
`Σ` to coordinate `i` (mod `X`) misses some residue class pair, i.e. no stencil link crosses a cut
`x_i = c' + 1/2` for some `c'`. (This holds when stencil diameter `+1 < X`, so on all fine meshes.)
Then `insertion(C_i U) = insertion(U)`.

Proof. Let `c` be the flip cut. Define the vertex gauge function `t(y) = -1` if `y_i ∈ {c+1, …, c'}`
(cyclically), `+1` otherwise. For a link `(y, y + e_j)` with `j ≠ i`, or a temporal link, both ends
have the same `y_i`, so `t(y) U t(y')^{-1} = U` (the factor is central and squares to one). For an
`i`-link it changes sign exactly when it crosses `c + 1/2` or `c' + 1/2`. No stencil link crosses
`c' + 1/2`. So `t·U` and `C_i U` agree on all links with both ends in `Σ`. By `localSupport`,
`insertion(C_i U) = insertion(t·U)`. By `invariant`, `insertion(t·U) = insertion(U)`. ∎

The same holds for the raw reflected token, because the signed mirror maps registered insertions to
registered insertions with a mirrored stencil (cmteh §2 L78, CITED). In the transfer picture the slab
kernel `B_W` commutes with `C_i`: change variables `U ↦ C_i U` on interior slices (Haar invariant);
spatial plaquettes contain an even number of flipped links; a temporal plaquette contains the same
flipped spatial link in two consecutive slices; and `W` is invariant by the claim. PROVED. So `B_W`
commutes with every `P_e`.

### 2.2 Twisted positivity and the factor 8 (PROVED)

`Tr(C_z T^X)` is the Wilson integral with the slice `X` glued to slice `0` through `C_z`. The only
change is that the temporal plaquettes at the seam that contain a flipped link get weight
`w_β(-q) = exp[-β(1 + Re Tr q/2)] > 0` instead of `w_β(q)` (gluing as in cmteh §2 L80-89; ARGUED as
the standard trace identity, the same one used for `Z`). The integrand is positive, so `Z^z > 0`.
Kernel-checked character facts (§11): `Σ_z χ_e(z) = 8[e=0]`, `Σ_e χ_e(z) = 8[z=0]`,
`χ_e(z ⊕ w) = χ_e(z)χ_e(w)`, `χ_e(z) ≤ χ_0(z)`. Hence the `P_e` are orthogonal projections summing to
one, and

    Z_e = (1/8) Σ_z χ_e(z) Z^z ≤ (1/8) Σ_z Z^z = Z_0,     so     Z_0 ≥ Z/8.

### 2.3 Sector decomposition and domination (PROVED)

For any registered word `A` with cyclic operator `K_A` (product of slab kernels and powers of `T`),
the insertions commute with `P_e`, so

    ω_per(A) = Tr K_A / Z = Σ_e (Z_e/Z) ω_e(A),     ω_e(A) = Tr(P_e K_A)/Z_e.          (2.1)

This holds for **every** reading, not only positive ones.

Gram form. Let `A` be a padded positive-time polynomial with slab operator `B` (window `w`, gap
`g ≥ 0` between the mirror copies, wrap gap `g' = X − 2w − g ≥ 0`), site reflection `Θ` (exact;
cmteh §2 L78). Then `Θ(A)A` has cyclic operator `B^* T^g B T^{g'}`, and with
`Y = T^{g'/2} B^* T^g B T^{g'/2} ≥ 0`,

    Z_e ω_e(ΘA·A) = Tr(P_e Y) = ‖T^{g/2} B T^{g'/2} P_e‖²_HS ≥ 0.

Hence `Z_0 ω_0(ΘA·A) ≤ Σ_e Tr(P_e Y) = Z ω_per(ΘA·A)`, i.e.

    ω_0(ΘA·A) ≤ (Z/Z_0) ω_per(ΘA·A) ≤ 8 ω_per(ΘA·A).                              (2.2)

The same holds for Gram matrices `[ω(ΘA_k·A_l)]` (apply to `Σ c_k A_k`). It holds with any constant
subtracted, `A − c`, because `B_{A−c} = B_A − c T^w`.

Four copies. With `Q = B^* T^g B ≥ 0`, gap `h_0` and `h' = X − 4w − 2g − h_0 ≥ 0` (cmteh §2 L91),
`F_4 = Tr(P Q T^{h_0} Q T^{h'})/Z_P` and `Tr(P_e Q T^{h_0} Q T^{h'}) = ‖T^{h_0/2} Q T^{h'/2} P_e‖²_HS`.
So `F_4^{(0)} ≤ (Z/Z_0) F_4^{(per)} ≤ 8 F_4^{(per)}`. Padding: every copy is separated from the mirror and
from the others by the gaps; nothing above uses a coincident moment.

Normalization: `ω_0(1) = 1`, `ω_per(1) = 1`. Means: by Cauchy–Schwarz in the PSD Gram form on
`span{1, A}`, `|ω_0(A)|² ≤ ω_0(ΘA·A) ≤ 8 ω_per(ΘA·A)`.

The explicit mixed word. `W = (O(v,f) − c_1)(O(z,h) − c_2)` with `v` the degree-four token of
`Θ_c`, `z` that of `J_00 − J_11` (two spatial indices), `f, h` disjoint supports in times `[δ,b]`
(cmteh §2 L60-76). Its slab kernel exists on fine meshes (cmteh L89), commutes with `P_e` (2.1),
and (2.2) gives `ω_0(Θ(W−c)(W−c)) ≤ 8 ω_per(Θ(W−c)(W−c))` for every constant `c`, and the four-copy
bound for `V_t = Θ(W−c) τ_t (W−c)`.

What domination does not give (PROVED by the remarks). It is not a domination of the measures:
the density of a twisted ensemble against the periodic one contains `exp(β Re Tr q)` over
`~X²` seam plaquettes and is unbounded as `a → 0`. It gives no bound for sign-indefinite readings,
and no **lower** bound: `Tr(P_0 Y)` can vanish while `Tr Y > 0` (Example II, §8).

## 3. Extraction (PROVED)

Fix a period `P` in the good cofinal subset of the refined order, and a token list built from a
basis of each `Ref d` (finite-dimensional; Register L26, ChallengeSpec L31). Let `K` be compact in
the open separated configuration set, inside the box. `L^0_{N}(f)` = neutral finite smear. Each
`L^0_N` is continuous on the Fréchet space `D_K` (a finite sum of evaluations). By (2.2) and the
`Θ`-shift of a positive-time test, `sup_N |L^0_N f| ≤ (8 sup_N ω_per,N(Θ A_f A_f))^{1/2} < ∞` for
**every** `f`, because the periodic reflected square is a separated test whose full mesh row
converges (`Converges`, PublicWilson L85-90). By the uniform boundedness principle on `D_K` the
family is equicontinuous: `sup_N |L^0_N f| ≤ A max_{|γ|≤s} ‖∂^γ f‖_∞` (as cmteh §4 L159-166, now
for a bounded rather than convergent family). `D_K` is separable; there are countably many basis
token lists and a countable exhaustion by `K`'s. A diagonal subsequence `N_k(P)` gives pointwise
convergence on every `D_K`, hence (equicontinuity) uniform convergence on compact sets of tests,
hence convergence of moving tests (lattice-rounded times and translations). Then let `P` run along
the good part of the refined order: the readings at fixed tests are bounded by `8×` periodic limits
that converge; extract a subsequence `P_l`. Call the limit `ω_0^∞`. The periodic readings converge
along the full sequences, so along this subsequence they still converge to `correlation none`.

Readings with non-basis tokens: in the limit they are fixed by multilinearity. That the lattice
neutral readings of such tokens converge to them needs linearity of the finite insertion in the token
coefficients (true for `C.seen`, which is linear in `terminal^{-1} u`; ARGUED from cmteh L60-68).
Nothing below needs them, because basis-token vectors span the October chamber.

Exact symmetries of the finite neutral ensemble, passed to the limit with moving tests:
time translations (`P_0` commutes with `T` and with insertions); spatial lattice translations and the
spatial signed permutations (`C_i` at different cuts differ by a gauge transformation on `H`;
permutations permute the `C_i`; so `P_0` is invariant); the time reflection `Θ` with
`ω_0(ΘA) = conj ω_0(A)`; time-direction RP (Gram PSD, §2.3).

## 4. The neutral gap passes (PROVED)

Restrict everything to `P_0 H`. There the premises give a simple top, `‖T(P_0 − |Ω⟩⟨Ω|)‖ ≤ e^{-ma}`
and `Z_0 = 1 + s_0`, `s_0 = Σ_{j>0}(λ_{j,0}/λ_{0,0})^X`. Cmteh's estimate (1) (cmteh §3 L118-138,
PROVED there for any positive transfer and any bounded slab operators) applies verbatim on `P_0 H`,
with centering by the neutral mean `M_0 = ω_0(W)`:

    0 ≤ F^0(g) ≤ e^{-maj} R^0_0 + (1+s_0) (s_0/(1+s_0))^{1/2} (F^0_4)^{1/2}.

Along `N_k(P)`: `F^0(g) → F^0_P(t)` and `R^0_0 → R^0_P` (extracted; moving tests, §3). By §2.3,
`limsup F^0_4 ≤ 8 limsup ω_per(V τ_D V)` with `V` centred at `M_{0,N}`. That periodic reading is a
polynomial in `M_{0,N}` (bounded by §2.3) with convergent periodic coefficients. So
`F^0_P(t) ≤ e^{-mt} R^0_P + C_P(t) ε_P^{1/2}`, with `ε_P = limsup_N s_0 → 0` (premise) and `C_P(t)`
bounded along `P_l` (periodic four-copy rows converge for fixed tests). Let `P → ∞`:

    D_0(A,t) := ω_0^∞(ΘA τ_t A) − |ω_0^∞(A)|² ≤ e^{-mt} D_0(A,0)                         (4.1)

for every padded positive-time polynomial `A`, the mixed word included. Let `H_0` be the completion
of these polynomials under `G_0(A,B) = ω_0^∞(ΘA·B)`, `Ω_0 = [1]`. `E_0(t)[A] = [τ_t A]` is well
defined (Cauchy–Schwarz with `G_0(B, τ_tA) = G_0(τ_t B, A)`) and a symmetric contraction semigroup:
the OS contraction argument needs a bound on `‖[τ_s A]_0‖`, and (2.2) gives
`‖[τ_s A]_0‖² ≤ 8 ‖E_per(s)[A]_per‖² ≤ 8 ‖[A]_per‖²`. By (4.1) and the spectral theorem,
`‖E_0(t)(1 − |Ω_0⟩⟨Ω_0|)‖ ≤ e^{-mt}`: unique vacuum and spectrum in `{0} ∪ [m,∞)` (as cmteg Cor. M).

Neutral clustering. For positive-time polynomials `u, v` and `s → ∞`,
`ω_0^∞(u ∪ τ_s v) → ω_0^∞(u) ω_0^∞(v)`. Proof: shift by `−c` so that `τ_{−c}u = Θ u''` with `u''`
positive-time; then `ω_0^∞(u ∪ τ_s v) = ⟨[u''], E_0(s−c)[v]⟩ → conj ω_0^∞(u'') · ω_0^∞(v) =
ω_0^∞(u) ω_0^∞(v)` by time invariance and `ω_0(ΘA) = conj ω_0(A)`. ∎

## 5. The comparison operator (PROVED)

October chamber of the unselected table: `room : Chamber B timeAxis`, Hilbert space `H_per`, vacuum
`Ω`, flow `E(t)` (self-adjoint contraction semigroup; cmteh L218-225 CITED), fixed space
`D = flow.ground` with projection `P_D = s-lim E(t)`; slab operators `place d w` with
`place d w Ω = [w]` (`reads`, Slabs L101-104), `place d [] = E(d)` (`blank`, L115-116),
`place(d+e, linked d u v) = place d u ∘ place e v` (`concatenate`, L118-121),
`(place d u)^* = place d (opposite u)` (`adjoints`, L123-124), and `x ↦ place d (realize v x)`
smooth in operator norm (`Laws.regular`, L152-153; `lengths` in the certificate, Mixture L136).
`⟨Ω, place d w Ω⟩ = expect w` = `correlation none` (Mixture L44-47; cmteh L193).

Smeared vectors `[A_f] = ∫ f(x) [w(x)] dx` are dense in `H_per` (cmteh §6 L225, PROVED there), and
`‖[A_f]‖² = G_per(A_f,A_f)` = the periodic limit of `ω_per(ΘA_f A_f)`. By (2.2) in the limit,
with `α := liminf_{(N,P)} Z_0/Z ≥ 1/8` along the subsequence,

    α G_0(A,A) ≤ G_per(A,A).

So `S[A]_per := [A]_0` extends to a bounded `S: H_per → H_0`, `‖S‖ ≤ α^{-1/2}`, with dense range,
and `S E_per(t) = E_0(t) S`. Put `ξ := S^* Ω_0`. Then `E_per(t) ξ = S^* E_0(t) Ω_0 = ξ`, so `ξ ∈ D`,
`‖ξ‖ ≤ α^{-1/2}`, and for every smeared positive-time polynomial

    ω_0^∞(A) = ⟨Ω_0, [A]_0⟩ = ⟨ξ, [A]_per⟩ = ⟨ξ, P_D [A]_per⟩.                        (5.1)

In particular `ω_0^∞` has the continuous kernel `x ↦ ⟨ξ, [w(x)]⟩` on positive-time separated
configurations.

## 6. Identification: the neutral limit is an atom of the October phase measure (PROVED)

CITED October structure (Mixture L50-104, L127-148): `atom w d = P_D place d w P_D` on `D`;
`algebra` = norm closure of the `*`-algebra they generate; a `Resolution` with compact metric `X`,
probability `μ`, characters `χ_x`; `Out`: `abelian`, `normalized`, `support` (full), `onto`
(`x ↦ χ_x` bijective onto the `*`-characters), `weak` (continuity in `x`),
`ground: ∫ χ_x(p) dμ = ⟨Ω_0, p Ω_0⟩`; `receives`: phase `x` reads `expect_x w = χ_x(slot w)`.
The public hierarchy uses exactly these: `Character = F.α.space.X`, `phaseMeasure = F.α.space.μ`
(HierarchyBridge L34-36), and `correlation (some x)` = phase table `x` (HierarchyBridge L100-104).

Step 1 (Gelfand). `atom([] , d) = P_D E(d) P_D = 1_D`, so the algebra is unital and commutative.
`x ↦ χ_x` is a continuous bijection from compact `X` onto its character space, hence a
homeomorphism; the Gelfand map `p ↦ p̂`, `p̂(x) = χ_x(p)`, is a `*`-isomorphism onto `C(X)`.
`Ω_0` is cyclic in `D`: `P_D[w] = atom(w)Ω_0` and the `[w]` are dense. By `ground`,
`‖pΩ_0‖² = ∫ |p̂|² dμ`. So `U(pΩ_0) := p̂` extends to a unitary `U: D → L²(X,μ)`.
For a smeared slab polynomial `A_f`, `atom(A_f) := ∫ f atom(w(x)) dx ∈` algebra (Bochner integral of
a norm-continuous map), and `\hat{atom(A_f)}(x) = ω_x(A_f)` (characters are contractive).

Step 2 (density function). Put `c := Uξ ∈ L²(μ)`, `‖c‖ = ‖ξ‖ ≤ α^{-1/2}`, and the complex measure
`ν := conj(c) μ`. By (5.1), `ν(\hat{atom(A)}) = ω_0^∞(A)` for every smeared positive-time `A`, and
`ν(1) = ω_0^∞(1) = 1`. `|ν(f)| ≤ ‖c‖_{L²} ‖f‖_∞`.

Step 3 (multiplicativity). For smeared slab polynomials `u, v` (widths `d_u, d_v`):
`atom(u)atom(v)Ω_0 = P_D place(u) P_D place(v) Ω = lim_t P_D place(u) E(t) place(v) Ω
= lim_t P_D [u ∪ τ_{d_u+t} v]` (strong limits; `concatenate`, `blank`). So, by (5.1) and §4,

    ν(û v̂) = ⟨ξ, atom(u)atom(v)Ω_0⟩ = lim_t ω_0^∞(u ∪ τ_{d_u+t} v) = ω_0^∞(u) ω_0^∞(v) = ν(û) ν(v̂).

Induction (innermost gap first) gives `ν(û_1⋯û_k) = Π ν(û_j)`. By `adjoints`, `atom(u)^* =
atom(opposite u)`, so the span `𝒜` of products of smeared atoms is a unital `*`-subalgebra, and `ν`
is multiplicative on `𝒜̂`.

Step 4 (point mass). `𝒜̂` separates points: smeared atoms converge in norm to point atoms (unit-mass
bumps; `Laws.regular`), point atoms generate the algebra, and `χ_x = χ_y` on the algebra forces
`x = y` (`onto`). It contains constants and is closed under conjugation. By Stone–Weierstrass it is
dense in `C(X)`. `ν` is bounded and multiplicative on it, so on `C(X)`, with `ν(1) = 1`. Hence
`ν = δ_{x*}` for one `x* ∈ X`.

Step 5 (atom). `conj(c) μ = δ_{x*}` as regular measures. Testing with continuous `g_n ↓ 1_{x*}` gives
`conj c(x*) μ({x*}) = 1`, so `μ({x*}) > 0`; testing with `g` vanishing at `x*` gives `c = 0` a.e.
off `x*`. So `‖c‖² = 1/μ({x*})` and

    μ({x*}) ≥ α ≥ 1/8.

Step 6 (identification). For every smeared positive-time `A`: `ω_0^∞(A) = ν(Â) = χ_{x*}(atom A) =
ω_{x*}(A)`. Both kernels are continuous, so they agree on positive-time point words; both are time
translation invariant (§3; `Homogeneous` for the phase), so they agree on every separated
configuration. The map `[A]_0 ↦ [A]_{x*}` is unitary from `H_0` onto the chamber of phase `x*`
(`G_0 = G_{x*}` after a common shift; the smeared span is dense there, cmteh L225). ∎

Consequences (PROVED). (i) Along any subsequence the neutral limit is one of at most `⌊1/α⌋ ≤ 8`
atoms; different subsequences may give different atoms. (ii) If the October `μ` has no atom of mass
`≥ 1/8`, the neutral premises are false for the October family. (iii) If `X` is a point (the case
cmteh §6 L235 reaches under the full seed), `x* = selected`.

What the disintegration licenses, and what was not used. No extremality of the neutral state among
phases was assumed, no Fubini over characters, no phase-wise clustering, no growth bound from this
row. The inputs are: Gram domination (an operator `S` with `‖S‖² ≤ 1/α` intertwining time), neutral
clustering (from the neutral gap), and the October abelian compression algebra with its full set of
characters. The harmonic-measure example (the disc algebra on the circle) shows why multiplicativity
on a non-`*`-closed class would not suffice; the `adjoints` declaration supplies the `*`.

## 7. Lower bound: a nonzero excitation in the same state (PROVED from CITED)

CITED. `OperatorProductExpansion.remainder` (ChallengeSpec L74-80) holds for **every**
`s : Option Character`, with coefficients `T.coefficient` that do not depend on `s`
(HierarchyBridge L41, L73-77); the eventual-in-`r` set is uniform in `s`. `TraceTest.shortDistance`
(L168-175) concerns `traceTwo` for `some selected` only (L149). `Field 0 = Ref 0 / null 0`
(Null L74); `Ref 0` is the coefficient space of `Label G 0` = gauge-invariant polynomials of
engineering height `≤ 0` (Polynomial L58-60, L109-112; every variable has generation `≥ 2`), i.e. the
constants; `unit 0 = project(scalar 0) ≠ 0` (Null L100-104). So `Field 0 = ℂ·unit 0`. Every phase table
satisfies `Basic` (Words L141-148; certificate `states i`, Mixture L141) with `retains` (L143), and
`L.one 0 = ⟨0, scalar 0⟩` (Register L90), so `unital`+`trivial` (Table L75-78) give one-point
function `1` for the unit in every phase.

Proof. Take `a = (⟨4,Θ_c⟩, ⟨4,Θ_c⟩)` (`weight a = 8`), `x = timePair r`, `o = 0`, `M = η = 1`, no
spectators, `D = 0`, `ε = 1/2`. Every actor of channel degree 0 is `λ_i · unit 0`, so the `D = 0`
sum is `K(r) = Σ_i coef(a,0,i,x_r,0) λ_i`, the same for every state. For `r < r_0`, for every `s`,
`|corr_s(r) − K(r)| ≤ r^{-7.5}` (`grouped` equals the two-point correlation by `permutation`).
Hence `|corr_{x*}(r) − traceTwo(r)| ≤ 2 r^{-7.5}`, and since `r^8 log²(1/r) r^{-7.5} → 0`,

    r^8 log²(1/r) · ω_{x*}(Θ_c(−r/2) Θ_c(r/2)) → c_0 = 3 dim g / π^4 > 0.

In phase `x*` let `w_r` be the one-token point word `Θ_c` at time `r/2`. Its reflected square is the
two-point function above (`Θ_c` is even under the reflection adjoint as a class; cmteh L78, CITED
there from `Centered.lean` L63-78). With `m = ω_{x*}(Θ_c)` (position-independent by `Homogeneous`;
equal to the neutral mean by §6), the vacuum-orthogonal part `v_r = [w_r] − mΩ` satisfies

    ‖v_r‖² = ω_{x*}(Θ_c Θ_c)(r) − |m|² ≥ (c_0/2) r^{-8} log^{-2}(1/r) − |m|² > 0     for r ≤ r_1.

`v_r/‖v_r‖` is a correctly normalized excitation of the neutral state (its own vacuum, its own mean).
By §4 its spectral measure lies in `[m,∞)` and is nonzero, so the excited spectrum is nonempty with
bottom in `[m,∞)`.

Where the published information sits. The published positivity is about `selected`: `shortDistance`
(ChallengeSpec L173) and the group's centred-trace lemma (TwoPointPhysicalObservable L35-98, via
cmteh L191). Domination (2.2) is an upper bound and cannot carry it to `x*`. What carries it is the
state-uniform OPE with state-independent coefficients and the one-dimensional `Field 0`. If the OPE
clause were stated for `selected` only, the lower bound would fail at this point (Example II).

## 8. The two direct sums

Both are finite positive transfers with two flux blocks, `T = diag(1, r) ⊕ diag(1, r)`,
`r = e^{-ma}`, block 0 neutral. The neutral premises hold: simple neutral top, neutral gap
`r`, neutral excited weight `e^{-mP} → 0`. `Z_1/Z_0 = 1` does not tend to zero. `α = 1/2`.

Example I (distinct one-point means; cmteg Example B L264-271). `X_e = x_e|Ω_e⟩⟨Ω_e| + b(|Ω_e⟩⟨f_e| +
h.c.)`, `x_0 ≠ x_1`. Periodic limit: the equal mixture of two clustering states; it fails (4.1) at
large `t` (cmteg L268-270). Neutral limit: block 0, gapped, nontrivial, mean `x_0`. In the October
language this is a two-point `X`, `μ = (1/2,1/2)`, and the bypass picks the atom `x* = 0` with
`μ({x*}) = 1/2 ≥ α`. Nothing in the October declarations read here forbids two phases with
different one-point means (only `selected` has a centred trace; the OPE allows state-dependent
dimension-4 one-point terms). So Example I is **not excluded**. It tests only the general inference
"neutral data ⇒ the mixture or the selected theory", and shows that the neutral phase need not be
`selected`.

Example II (all registered-field norm outside the neutral summand). `X_0 = x_0 · 1` on block 0 (so
`B_W|_{H_0} = x_0 T^w`), `X_1` as in Example I with `b ≠ 0`. All finite premises and (2.2) hold.
The neutral limit is the trivial phase: `D_0(W,t) = 0` for all `t`. As an abstract model it shows
that no lower bound follows from domination, gap and convergence. Under the literal October
premises it is **excluded**: by §6 the neutral limit is a phase `x*`, and by §7 every phase has
`ω_x(Θ_cΘ_c)(r) ~ c_0 r^{-8} log^{-2}(1/r)`, which a trivial phase violates.

## 9. Where each property comes from, and what the result buys

| Property of the neutral limit | Source |
|---|---|
| Existence along a common subsequence | PROVED §3 (domination + Banach–Steinhaus + diagonal) |
| Time translations, spatial lattice translations, spatial signed permutations, time reflection, time-axis RP | PROVED at finite level (§3) and passed to the limit |
| Gap `m`, unique vacuum (neutral OS space) | PROVED §4 from the neutral premises |
| Equality with one October phase `x*`, atom `μ({x*}) ≥ 1/8` | PROVED §6 from CITED `Resolution.Out`, `Spread`, chamber flow |
| Continuous translations in all four directions, RP in every axis, `Smooth`, `Capped` growth | CITED per phase: `states i` (Words L141-148) |
| O(4) | CITED per phase: `sym i : R.Oriented` (Mixture L142; Stress L46-48), full `Ortho` covariance |
| Wightman axioms of `L.actors x*` | CITED Construction L27 |
| Gap of the real-time generator of `L.actors x*` | ARGUED by cmteh §6 L237-246 applied at `i = x*` (Almanac `J i`, `links i`, `bHeat_pair` stated for each character; not re-read here) |
| Nontriviality | PROVED §7 from CITED OPE, TraceTest, `Field 0`, `Basic` |

The temporal projection. `P_0` singles out time; the finite neutral ensemble is the mixture
`Σ_z (Z^z/8Z_0) ω^z` of ensembles twisted in the `(t,i)` planes, and a rotation `t → x_1` maps it to a
different twist mixture. This row never rotates it. O(4) is inherited through the identification
with phase `x*`, whose rotation covariance is an October declaration. Without that declaration,
rotation of the neutral limit is not available from the neutral premises (it would follow from
electric-flux suppression, which is not assumed).

What it buys. One Euclidean table (October phase `x*`) and one Wightman theory (`L.actors x*`) of the
concrete SU(2) family on the specified refinement, with: O(4), RP, translations, growth caps,
Wightman axioms (all CITED), a time-generator gap `≥ m` on the full Euclidean chamber (PROVED) and on
the Wightman space (ARGUED via cmteh §6), nontriviality (PROVED), and equality with the neutral Wilson
limit on all separated basis-token readings (PROVED). It does **not** give: the gap of the public
`T.theory` (`selected`), unless `x* = selected`; decay of the unselected mixture (Example I); the
identity of contact terms (cmteh L264). The public `root`, `boundary` and `TraceTest` remain
statements about `selected`.

## 10. Premises and first unproved step

| # | Premise | Status |
|---|---|---|
| N1 | simple neutral top on the target slice at `β_{N,P}` | **assumed** (brief) |
| N2 | `λ_{1,0}/λ_{0,0} ≤ e^{-ma}`, one physical `m` | **assumed** |
| N3 | `limsup_N s_0(N,P) → 0` along the refined order | **assumed** |
| TM | transfer and slab representation with the concrete insertions, exact site reflection | PROVED by cmteh §2 (single author); CITED |
| Flip | insertions commute with `C_i` | PROVED §2.1 from CITED ChallengeSpec L16-22 |
| Tw | `Z^z > 0` | PROVED modulo the standard twisted trace identity (ARGUED) |
| O-conv | `Converges` for all words | CITED PublicWilson L85-90 |
| O-phase | `Resolution.Out`, `receives`, `Spread` laws, chamber flow, density of smeared vectors | CITED (Mixture, Slabs; cmteh §6) |
| O-OPE | state-uniform OPE, selected short-distance law, `Field 0 = ℂ·unit`, `Basic` per phase | CITED (§7) |

No electric-flux premise is used.

First unproved step: N1-N3 at the actual couplings on the target spatial tori. A neutral defect on a
single auxiliary cube does not supply them (cmteg §2 L64-85). The next weakest link is the real-time
transfer of the gap to `L.actors x*`, which rests on Almanac declarations I did not re-read.

## 11. Lean and numerics

Lean (kernel-checked). File
`<tmp>
SHA-256 `6e843e116597cdde670eabbdcb1af5eabf4612668c3b3e77f11baffdaab62704`; identical copy at
`/Volumes/SANDISK SSD/lean-replay/r2279/R2279.lean` on the Mac mini (same hash). Lean 4.36.0 (commit
611c117bfaf7), `lean -j1 -M 4000`, core only, plain `decide`, no `native_decide`, no `sorry`. Free
memory before the run: 67%. Exit code 0. It checks the `(Z/2)^3` character facts used in §2.2.
Verbatim:
```
'orth_z' depends on axioms: [propext, Classical.choice, Quot.sound]
'orth_e' depends on axioms: [propext, Classical.choice, Quot.sound]
'mult' depends on axioms: [propext, Classical.choice, Quot.sound]
'dominated' does not depend on any axioms
```
The three standard axioms come from the decidable equality instances in the statements; no `sorryAx`.
Deviation reported: my first file also had a trivial arithmetic theorem; I removed it before the run
because it checked nothing the proof uses. The first copy attempt with `scp` failed on the path with a
space; I piped the file over `ssh` instead. All analytic steps (§§3-7) are paper proofs with no finite
computation.

Numerics (guide only). `…/cmtei-oneneutralphase-opus/dom_check.py` (`nice`, one BLAS thread): 3000
random positive transfers with 8 flux blocks (with `Z_e ≤ Z_0` imposed), random complex block slab
operators. `max(ω_0 − (Z/Z_0)ω_per) = −4.4·10^{-7}` (two-copy) and `−3.6·10^{-5}` (four-copy): (2.2)
held in every case.

RESULT: PROVED (paper; (Z/2)^3 character facts kernel-checked in Lean 4.36.0, standard axioms only, no sorry) that, under the neutral target-torus premises (simple neutral top, neutral gap e^{-ma}, neutral excited weight → 0 mesh-first) and with no electric-flux assumption: registered non-wrapping insertions commute with the flips; twisted partition functions are positive so Z_0 ≥ Z_e and Z_0 ≥ Z/8; on the reflected Gram form and every two- or four-copy cyclic form, ω_0 ≤ (Z/Z_0)ω_per ≤ 8ω_per (not on signed readings, not as measures, no lower bound); a common neutral subsequence exists (pointwise on each D_K, equicontinuous by Banach–Steinhaus, diagonal in mesh then period); the neutral gap passes, giving D_0(A,t) ≤ e^{-mt}D_0(A,0) for all padded positive-time polynomials including the scalar–stress word, and a unique vacuum with gap m; with the October Resolution.Out/Spread/chamber declarations, the neutral limit equals one October phase x* and x* is an atom with μ({x*}) ≥ liminf Z_0/Z ≥ 1/8 (no extremality assumed; Gram domination + neutral clustering + the abelian compression algebra force a point mass); with the October OPE clause (stated for every state, state-independent coefficients), Field 0 = ℂ·unit and the selected short-distance law, phase x* has r^8 log²(1/r)⟨Θ_cΘ_c⟩_{x*}(r) → 3 dim g/π^4, so a correctly normalized excitation exists in the same state. This buys the October actor L.actors x* (O(4), RP, translations, caps, Wightman axioms CITED per phase; gap ≥ m PROVED on its Euclidean chamber, ARGUED on its Wightman space via cmteh §6), not necessarily the public selected theory and not the mixture. Example I (distinct one-point means) is not excluded by October and only tests the mixture inference; Example II (norm outside the neutral summand) is excluded by the literal state-uniform OPE. FAILED: domination alone gives no lower bound; neutral data alone give no rotation of the time direction. FIRST UNPROVED STEP: the neutral premises N1-N3 at the actual couplings on the target tori; next, the Almanac real-time transfer at x*, cited but not re-read here.
