# Check 0 of the row 2558 plan (revision 2558.1), FINISH row 2559

Status: finished 2026-12-22. Checker: Claude Opus 5.6, a fresh session, not the author (gpt-6.3-astra). The last line, beginning `RESULT:`, gives the verdict in one paragraph.

**How to read this file.** PLAN is `LANE/library/next-plan-2558-astra63.md` (543 lines, SHA-256 `dae016b6ed8377915161f7a496fb8ed32c435d09dd838cd38c572aeeed11b264`), and `PLAN:n` is its line n. E, `E_p`, (I), (J) and all equation numbers are PLAN's. Short file names are in `LANE/library`; Y and D are the plan's path keys (PLAN:19).

- **HOLD**: I derived the statement myself at the scope given and found no invalid step.
- **OPEN**: neither proved nor refuted.
- **Imports**: the November statements and the earlier checked inputs listed in section 2. I used them as hypotheses and did not verify them.
- **Labels.** Sections 4 to 6 are PROVED by hand here, conditional where stated. Quotations of the record are CITED. The accounting, the gate readings and the advice in sections 8 and 9 are ARGUED. Section 10 carries its own labels.
- **Guide n**: a numerical or exact-instance test of mine (section 7.3). A guide is never a proof step. My guides 1 to 12 have nothing to do with the gates G1′, G2 and G3.

## 1. Verdict in short

1. **No claim of the plan FAILS.** Every statement it marks PROVED holds at its stated scope, by my own derivation.
2. **E is cleared for I and J** in its default form: no train, no selector, and the angular projections `L_i` in both sums of (1). The full version (`D_i` in both sums) also holds and is the fallback.
3. **`E_p` is cleared as an option**, under the conditions in section 6.4.
4. **The joint tests (16)–(18) are cleared only as an input to row 2551's sufficient test.** Nothing in (3) or (10) uses them.
5. **OPEN:** (I), (J), the margin `p + b > 1` of row 2551, and (19). The plan says so itself.
6. **First unpaid bound:** (I) for the angular one-link response on the matched law, with `b, λ, θ` common to all displacements r. Written out, for each fixed r:

   `limsup_N limsup_* N⁻¹ #{h < N : I_h^⊥ ≥ λH_h} ≥ θ`, where `I_h^⊥ = Σ_{j in h} Σ_i E[ |E_i[z_i⊗f_j]|²/σ_i² ]` and `H_h = a Σ_{j in h} E|f_j|²`. Here `limsup_*` is PLAN's order (mesh, then period), `E_i` averages link i alone, `z_i` is the part of `x_i` transverse to its staple sum `w_i`, and `σ_i²` is its variance (11).
7. **No repair is earned**, because no step is defective. R and Rc are not released.
8. **The schedule can proceed:** I now, then Ic. J and Jc follow under PLAN §3(4).
9. **The lead needs two things that the plan does not supply.** A checked limitation of linear one-link probes (row 2529) bears on the angular default, and the plan does not cite it (section 8.3). PLAN §3(3) also asks for a reading of two gate clauses, which only the lead can record (section 8.4).

Nothing here moves an endpoint or proves a gap. (3) is a conditional statement about one SU(2) family.

## 2. What kind of statement is what

| Kind | Content |
|---|---|
| **Imported hypotheses**, used and not verified | The matched November witness: Wilson law along the trajectory, unselected separated limits and their continuity, the train law, the full-support phase measure, mixture and continuity in the character, phase positivity and translation invariance. Premise L: a bounded, cell-supported `F` with `limsup_* K_{X−F}(u_a) ≤ ε²`. The bounded reversed raw pair. The stress identification and the detector `m_W/2 ≤ m_phys ≤ m_W`. For §§5.7–5.8 also: Origin for each label of a finite list, the cell product bound, and the signed-permutation and reality identities of the tokens. |
| **Proved locally**, at every finite stage of the periodic SU(2) Wilson law | (4)–(6), (11)–(14), (2), (20) |
| **Proved locally, conditional on the imports** | (7)–(10), (15), (16)–(18), (19) ⇒ `S_n/Y_n → 1`, (21)–(22). Also (3), which needs (I) and a price on the same windows as well. |
| **Proposed physics, unproved** | (I), (J), the margin of row 2551, (19) |
| **Method choices** | Measuring by conditional projections, the angular version first, the order I, Ic, J, Jc, the stopping rule, the accounting, the reading of the gates |
| **Endpoint status** | Unchanged from FINISH.md:73: strong bare SU(2) endpoint 816009490/10⁹, weak target `y_F > 2^2800` existential only. The construction, all other groups and the remaining same-theory clauses are still owed (PLAN:17 says this). |

## 3. Verdict by claim

| # | Claim | PLAN | Verdict | Evidence |
|---|---|---|---|---|
| 1 | The two arcs are independent given two rows; (4) | 230–233 | HOLD, finite stage | §4.1; kernel `CheckB.four`; guide 1 |
| 2 | (5), an upper bound only | 234–238 | HOLD, finite stage | §4.1; `CheckB.five` (strict there); guide 1 |
| 3 | (6), opposite bounded reading on moving centres | 239–244 | HOLD, finite stage | §4.1; `CheckB.six`; guide 1 |
| 4 | Moment space; `μ_r` on [0,1]; `A_m ≤ A_0 ρ^m` | 248–261 | HOLD, conditional | §4.2 |
| 5 | (7) | 263–270 | HOLD, conditional on L | §4.2, by a shorter route |
| 6 | (8), (9) and the polynomial | 274–297 | HOLD, conditional | §4.2; `CheckA.price`, `range`, `closed`, `lowest`; guide 3 |
| 7 | (10), equal rates for both envelopes | 294–301 | HOLD, conditional | §4.2 |
| 8 | Variational cross-check | 303 | HOLD | §4.2 |
| 9 | Colour product law, six staples, 24 colours | 56–60, 307 | HOLD for even periods | §4.4; `CheckA.parity_step`, `plaquettes`; guide 6 |
| 10 | (11), (12), including `w_i = 0` | 309–322 | HOLD, finite stage | §4.4; guide 4 |
| 11 | (13), with its sign | 323–328 | HOLD, finite stage | §4.4; guides 4 and 4b |
| 12 | Formulas for I, J, q; (14) | 330–341 | HOLD, finite stage | §4.5; `CheckA.cs`, `trunc`; guides 5 and 11 |
| 13 | (2) and the two other prices | 82–86, 341 | HOLD, finite stage | §4.5; `CheckA.window`; guide 11 |
| 14 | Multiplicity example | 343 | HOLD, as a statement on test functions | §8.1 |
| 15 | (15), the phase step and (3) | 88–93, 346–364 | HOLD, conditional on the imports, (I) and a price on the same windows | §4.6; `CheckA.decay` |
| 16 | A rate request on `S_{Hn}` alone is equivalent to the support question | 366 | HOLD, conditional on L | follows from (10) |
| 17 | Shortcut control on `L²(0,1)` | 210–212 | HOLD | §8.1 |
| 18 | Use of row 2551's spin control | 214 | HOLD outside Wilson | §§5, 8.1; guide 2 |
| 19 | (17) | 389–411 | HOLD, conditional | §6.1 |
| 20 | (18), (16) | 375–385, 413–433 | HOLD, conditional | §6.1; guide 9 |
| 21 | Use in (S10)–(S12) of row 2551 | 435–441 | HOLD, conditional; the margin is OPEN | §6.2 |
| 22 | (20) | 453–465 | HOLD, exact at finite stage | §6.3; `CheckB.twenty`, `arc_matters`; guide 1 |
| 23 | (19) ⇒ `S_n/Y_n → 1` | 446–471 | HOLD, conditional; (19) is OPEN | §6.3 |
| 24 | (21), (22) and `E_p` | 474–502 | HOLD, conditional | §6.4; `CheckA.same_null`, `singular`; guide 7 |
| 25 | (I) | 71–76 | **OPEN** | first unpaid bound |
| 26 | (J) | 76–80 | **OPEN** | the second unpaid bound |
| 27 | Scope the author gives the Lean files | 505–540 | HOLD | §7.1, replayed |
| 28 | The plan claims no strict weakening and no endpoint move | 366, 541, 543 | HOLD, as status statements | §§2, 8.2 |

Two wording points, neither affecting a result:

- **PLAN:254** says the comparison of neighbouring entries uses "centers one lattice step apart". For the even-separation sequence the centres are one step on **either side** of the middle centre: x−1 and x+1 give separations 2x−2, 2x, 2x+2. Every separation used, `(m+1)u_a` and `P−u_a`, is an even number of steps, so the argument stands.
- **PLAN:192** excludes "a demand on a comparator already shown gratuitous for the same use". I cannot give this phrase a definite meaning. It should not be used as a test until its text is pinned.

## 4. My derivations for P and for (1)–(3)

### 4.1 The two cuts and the opposite reading: (4)–(6)

**(4).** Fix the spatial links in rows −j and L. A spatial plaquette lies in one row, and a time plaquette joins neighbouring rows. So every plaquette lies in one closed arc, and the product Haar integral factors. Hence `E[Q | everything outside the open arc (−j, L)] = f_j`. These outside σ-algebras shrink as j grows, so `f_{j+1} = E[f_j | outside_{j+1}]`, and Pythagoras gives the first half of (4). For j = 0, reflection in row 0 fixes rows 0 and L and exchanges the two arcs. Then `S_0 = E[ΘQ·Q] = K_X(u_a)`. This needs `u_a/a` even, so that the centre `u_a/2` is a row.

**(5).** Rows −j and L−j form a diameter. The arc between them still contains Q and lies inside the old arc, so its outside is larger. Therefore `S_j ≤ K_X(u_a + 2ja)`. This is an upper bound only. The exact instance `CheckB.five` is strict, as are 92 of the 169 cases of guide 1.

**(6).** Translate `K_{F,X}((m+1)u_a)` so that X sits at `u_a/2`. The reflected F then has centre `−(m+½)u_a`. That is an integer row for every mesh, because it equals `(2m+1)·u_a/(2a)` steps. By the strict margin its support lies strictly inside `(−(m+1)u_a, −m u_a)`. If `m u_a ≥ ja`, and the period is large enough, this is outside the arc `(−j, L)`. Conditioning gives `E[ΘF·f_j]`, which is at most `sup|F|·√S_j`. The comparison is made at each finite stage before any limit, so moving centres cost nothing. The symmetry `K_{X,F} = K_{F,X}` follows by reflecting and translating.

### 4.2 The transfer: (7)–(10)

**Moments.** At a cut in row 0, copies of X at centres `(i+½)u_a` have Gram entries `K_X((i+j+1)u_a)`. Centres `(i+1)u_a` give `K_X((i+j+2)u_a)`. After the two limits both Hankel matrices `(A_{i+j})` and `(A_{i+j+1})` are positive. Log convexity in the separation gives

`K_X((m+1)u_a) ≤ K_X(u_a)^{1−t} · K_X(P−u_a)^t`, with `t = m u_a/(P−2u_a)`.

The far value is the reversed pair at `u_a`, bounded by premise, and t → 0 after mesh and then period. So `A_m ≤ A_0`, and `A_m = ∫x^m dμ_r` with `μ_r` on [0,1]. The moments determine `μ_r`, so it does not depend on ε, F, H or any extraction.

**(7).** Put `B = Σ_{m≥k} p_m X` at centres `(m+½)u_a`, and let X⁺, F⁺ be the readings at `u_a/2`.

- (a) `E[ΘX⁺·B] → ∫p dμ_r`.
- (b) The squared Gram norm of B tends to `∫p² dμ_r`. Here the coefficients keep their **signs**: this is the quadratic form `Σp_m p_{m'} A_{m+m'}`, with no absolute values.
- (c) By Cauchy–Schwarz in the Gram, replacing X⁺ by F⁺ costs at most `(ε+o(1))·‖B‖`.
- (d) Each remaining term is `K_{F,X}((m+1)u_a)`, at most `M√S_{Hn}` by (6). The condition is `m u_a ≥ Hna`, which holds eventually since `m ≥ k` and `ku > Hb ≥ Hna`.

Only (d) pays `Σ|p_m|`. The other terms have limits or upper limits in the same nested order, so the lower envelope `s_H⁻` may be used. This is a different route from the author's contraction T, and it needs no joint limit of F. I also checked the author's route: the centres, the descent to the quotient, and the bound `c_1 ≤ c_0` from `c_{k+1}² ≤ c_k c_{k+2}` with bounded `c_k`.

**(8)–(9).** With `y = x/ρ` the polynomial is the probability of at least k successes in k+l trials with success probability y.

- *Range.* It lies in [0,1] for `0 ≤ x ≤ ρ`, so the error term in (7) costs at most `ε√A_0`. Values of p outside the true support are never charged.
- *Mass.* It tends to 1 for `x > ρ/(1+α)` by the law of large numbers. That interval has mass `d_α > 0` by the definition of the support, with or without an atom at ρ. By Fatou, `liminf ∫p ≥ d_α`.
- *Rescaling cost.* The coefficients of `(1−x/ρ)^j` sum in absolute value to `B^j`, `B = 1+1/ρ`. So `Σ|p_m| ≤ ρ^{−k} z^{−l}(1−Bz)^{−k} ≤ ρ^{−k}e^{ηk}` for the stated choice of z, then α.
- *Conclusion.* With `ε√A_0 < d_α/4` and M ≥ 1, `√s_H⁻ ≥ (d_α/4M)(ρe^{−η})^k`, which is (8).

**(10).** Lower half: take roots in (8), then η → 0. Upper half: with `q = ⌊Hb/u⌋−1`, `S_{Hn}` is at most `S` at the earlier cut `q u_a`, and (5) gives `s_H⁺ ≤ A_{2q} ≤ A_0ρ^{2q}`. For ρ = 0 this makes `s_H⁺ = 0` for large H, and the null measure is trivial.

**Cross-check at PLAN:303.** `√S_{Hn}` is the largest normalized overlap of Q with a test in the small exterior. The test `Σp_m ΘF` at the opposite centres has norm at most `MΣ|p_m|`, and its overlap is within `ε‖p‖` of `∫p dμ_r` in the limit. This gives (7) again. Allowing all tests in the larger exterior of a diameter gives (5).

**What the proof uses about Wilson.** Only shielding, reflection positivity, separated limits and premise L. There is no dynamical input. So P identifies a rate and supplies no new dynamical input, as PLAN:366 says itself.

### 4.3 Every interchange of limits

| Interchange | Order used | Why it is legitimate |
|---|---|---|
| Accuracy ε and bound M against horizon H | ρ, η, α, then ε and M, then H → ∞ | `d_α/(4M)` does not depend on H. Nothing is claimed uniformly in ε. |
| Degree against mesh and period | H, hence the degrees, fixed first | a finite list of readings at each H |
| Large separation at the far end | mesh, then period | the exponent `m u_a/(P−2u_a)` tends to 0 |
| Moving centres | finite stage first | centres are rows for every mesh |
| Sparse windows | N fixed, a sequence realizing `limsup_* g_N/N`; then N → ∞ | `g_N/N` takes finitely many values, and `s_N⁻` is at most the value along that sequence |
| Displacement | r fixed throughout; r → 0 last, at fixed separation | constants common in r; the onset may depend on r |
| Selection | mixture bound, then every character, then r → 0 at `χ_*` | full support, continuity and log convexity; no localization rate |
| (17) | q, s fixed → mesh → period → s → q → e; then grid to positions | §6.1 |
| Train spacing | after mesh and period, with (17) already applied at that spacing | §6.1 |
| (20) | e → 0 at fixed ξ; then ξ → 0 at fixed `e_0`; then `e_0` → 0 | §6.3 |

### 4.4 The price of one link: (11)–(13)

**Product law.** Two parallel edges of a spatial plaquette differ by one step in a transverse direction, so one parity differs. Edges of different direction have different colours. A time plaquette holds one spatial link of the row. So no plaquette contains two links of one colour, and given all other links the colour is a product of laws `∝ exp(βx_i·w_i)`. There are two plaquettes for each of three other axes, hence `|w_i| ≤ 6`. The parity argument needs an even period: at period 5 it fails (`CheckA.odd_period_fails`; guide 6 finds 135 clashes).

**(11).** Put `κ = β|w|`. Reflection in a direction `v ⊥ w` gives mean zero, and rotations about w give the covariance `σ²t_i`, with

`σ² = (1/3)·∫sin⁴φ e^{κcosφ}dφ / ∫sin²φ e^{κcosφ}dφ = I₂(κ)/(κI₁(κ))`.

As κ → 0 this tends to 1/4, the value at w = 0, where the transverse space has dimension four. For large κ it is comparable to 1/κ.

**(12).** For an orthonormal frame `v_a ⊥ w_i`, the functions `v_a·x_i/σ_i` are orthonormal, so `‖L_i f‖² = Σ_a |E_i[(v_a·x_i)f]|²/σ_i²`. For two links of one colour, the law is a product and neither staple contains the other link. So the products of these functions are orthonormal too, and the pair formula follows.

**(13).** Differentiate `∫f(e^{tA}x)e^{κŵ·e^{tA}x}dx`, which does not depend on t. With A skew and `Aŵ = v`, `ŵ·Ax = −v·x`. So `E[∂_{Ax}f] = κE[(v·x)f]`, and the printed sign is right. At large κ the angular term is therefore about 1/κ times the squared **conditional mean** derivative. A bound on the mean of the squared derivative points the wrong way for (I), as PLAN:328 says.

### 4.5 Counting simultaneous responses, and (2)

Conditional on everything outside colour c, let `Π_A` use the chosen projection on `A ⊂ c` and its complement elsewhere. These are orthogonal and sum to 1.

- *Count.* Summing over single links counts a component of size k exactly k times. Summing over **ordered** pairs counts it k(k−1) times.
- *Loss.* `f_{j+1}` depends only on the next row and R, so `Π_A f_{j+1} = 0` for `A ≠ ∅`. Hence `Σ_{A≠∅}‖Π_A f_j‖² = Σ_{A≠∅}‖Π_A(f_j − f_{j+1})‖² ≤ S_j − S_{j+1}` for **one** colour. All d colours together cost the factor d, and nothing depends on the number of links.
- *Price.* `I² ≤ U(I+J)` because `k² = k + k(k−1)`. With `J ≤ MI`, `U ≥ I/(1+M) ≥ λH/(1+M)`.
- *(2).* `H_h ≥ naS_{(h+1)n}` because S is non-increasing. Substituting in `U ≤ d(S_{hn} − S_{(h+1)n})` gives (2). The truncated price and the `I²/(I+J)` price follow the same way.
- *Dimensions.* I, J, q, U and S have the units of the squared signal. H has an extra length, so λ is an inverse length and `bλ` is a number.
- *Zero cases.* I = 0 forces every `q_k` with k ≥ 1, and so J, to vanish. Then `J > MI` is false, so such a window is never "bad". If also `I ≥ λH`, then H = 0 and (2) reads 0 ≤ 0.

### 4.6 Density, phases and (3)

With `g_N` joint good windows, `S_{Nn} ≤ S_0(1+naλ/[d(1+M)])^{−g_N}`; the other windows cost nothing because S is non-increasing. Let `D = 1+bλ/[d(1+M)]`. Along a sequence realizing `limsup_* g_N/N`, `s_N⁻ ≤ A_0 D^{−N limsup_*(g_N/N)}`. Now take N along a sequence realizing the outer upper density and use (10):

`ρ_r^{2/u} ≤ D^{−δ/b}`, that is `ρ_r ≤ e^{−γu}` with `γ = δ log D/(2b)`.

The detector halves γ, which gives the 4b in (3).

**Intersection.** If (I) has density θ and the bad windows of (J) have upper density at most θ/2, the joint good windows have upper density at least θ/2, because `limsup(x−y) ≥ limsup x − limsup y` at both levels. Two positive upper densities alone would give nothing, as PLAN:193 warns.

**Every character.** If `K_{r,χ}((j+1)u) > e^{−γu}K_{r,χ}(ju)` at one character, then continuity gives an open set where the ratio exceeds some `q > e^{−γu}` and the reading is bounded below. Log convexity keeps later ratios at least q. Full support gives the set positive measure, and (15) fails for large m. So the bound holds at an exceptional `χ_*` too. Then r → 0 at fixed separation gives `C((m+1)u) ≤ C(u)e^{−γmu}`, hence `m_W ≥ γ`.

## 5. Attempts to break the rate argument

None succeeded.

- **Joint code (row 2551).** In E this code has `K_X = 1` at every separation. Its prediction at physical cut distance 1 is 2.5·10⁻¹⁸, 1.4·10⁻³⁵, 2.9·10⁻⁷⁰, 9.9·10⁻¹⁴⁰ and 1.1·10⁻²⁷⁸ for periods 10, 20, 40, 80 and 160 (guide 2). So (10) is false for it. There is no contradiction, because premise L fails. By (6), any F within 1/2 of X in the reflected norm needs `sup|F|` of at least 3.1·10⁸, 1.3·10¹⁷, 2.9·10³⁴, 1.5·10⁶⁹ and 4.7·10¹³⁸. The code rejects the inference *without* premise L and nothing else.
- **Very light tail.** For the density `exp(−(1−x/ρ)^{−3})` near ρ the proof of (8) still works. The certified rate approaches its target from below, but only at degrees near 10⁶ (guide 3). So (10) fixes an exponent and gives no usable number at a given horizon.
- **One monomial instead of the polynomial.** If `∫y^k` falls like `exp(−ck^a)` with 0 < a < 1, the Gram norm of `y^k` is `exp(−2^{a−1}ck^a)`, larger than the moment by an unbounded factor. At fixed ε, (7) then gives nothing. The full polynomial is needed, as PLAN:303 says.
- **Mixture.** A soft phase of tiny weight makes `d_α` tiny but positive, and (10) then returns the rate of the softest phase in the support. The argument does not break. It does show what E asks for: decay in **every** phase of the periodic mixture. `E_p` is the way to exclude a part of it.
- **Edge cases.** ρ = 0, the null measure, an atom at 0, and ρ = 1 without an atom all go through by the argument of §4.2. Signed coefficients are covered by step (b) there.

## 6. Sections 5.7 to 5.9, checked separately

### 6.1 The invariant joint tests: (16)–(18). HOLD, conditional

- **Cell margin.** A cell has odd lattice width and physical width h, the inverse of an odd integer (Y/CutoffTrajectory:31–35). Insertions at positive multiples of 2h lie at least 2h from row 0 and the cell reaches only h/2 to each side. So substitutes stay strictly inside their half. The far row is safe as well, because the period is a multiple of four.
- **Parity.** A cell with even index is a plain translate, with no flip and no conjugation (D/Cells/Tiling:222–224). Reflection in row 0 sends index i to −i. That keeps parity because the cell period is even, and it leaves the replica root unchanged. An even integer d is a multiple of 2h. An *odd* train spacing is not on this grid, since 1/h is odd. That case is covered by the later passage to arbitrary positions (PLAN:411).
- **Finite word.** Factors are replaced one at a time. In `E[HW]` and `E[Hτ_dW]` the prediction error is a reflected Gram with a small root on **both** sides, so its norm is O(e). In the product of two far spatial copies one small root suffices. All cells within one term are distinct. The constants do not depend on the number of copies. The supremum of `W_e` may grow with accuracy, and it enters only through `‖D_e‖_∞²/q`.
- **Averaging.** H is invariant, so `D_e` may be replaced by its mean over q spatial copies, and then H is removed by Cauchy–Schwarz. Therefore the bound is **uniform in H**, which may change at every stage.
- **Rotation.** Only the pair of copies is rotated, after H is gone. All four periods are equal, so a signed coordinate permutation is a symmetry of the law. The tokens move by their imported identities. In each character the two terms of D have equal readings by translation invariance, so the raw off-diagonal limit is 0.
- **Both separations.** The distance s between spatial copies goes to infinity first, at fixed q and fixed train spacing. The train spacing goes to infinity only after (17) has been used at each fixed spacing. The move d is an even multiple of the spacing, large enough that the station lists around −d and +d are disjoint. Both centres are then read at one character, which gives `∫h²`.
- **Signed square.** Approximate `√h_±` uniformly by train polynomials `P_±`. The remainder costs `‖h−|P_+|²+|P_−|²‖₂ → 0`. Each empty-centre square costs at most its ordinary expectation, because it is a nonnegative squared prediction. Together these give `∫|h|`.
- **(16).** Take `h = |P_tr|²(C_{r,χ}(t+2T) − c)`. Its price vanishes by continuity and localization, and the two masses tend to c > 0 and 1.

**Not covered:** tests that are not invariant, and off-diagonal actions on the two rows. The plan says so (PLAN:385).

### 6.2 The margin still missing in row 2551. OPEN

The test (S11) needs `p + b > 1`, with `p = m_g²/m_{g²}` and `b = (ℓ/m_{g²})[m_w²/J_ℓ − m_{w²}]_+`. Equivalently, (S17) must hold with some ζ > 0 on the nested tails:

`J_ℓ(ℓm_{w²} + (1+ζ)m_{g²} − m_g²) ≤ ℓm_w²`.

(S4) already allowed the four moments to be read without the central mark. By (16) the fifth scalar `J_ℓ` can be read there too: its multiplier lies in [0,1], is invariant, and may change with the stage. The error must be kept before dividing, as in (S12).

Still missing is an upper bound on that unmarked `J_ℓ`, small enough against the four moments. In words, `c²B_−/B_+`, with c the transfer normalization, must not be small on most of the unmarked diameter square. (16) says nothing about this.

### 6.3 The trace condition: (19) and (20). (20) HOLDS exactly; (19) is assumed and OPEN

- **Arc lengths.** Expanding the variance and integrating over the far row r gives `U^{L+n}U^n = U^{L+2n} = E` for the first term. The second term is a circle of length 2L+2n that carries the marked arc and its mirror image. Moving the pair by d puts both into the first L steps and leaves an empty arc of L+2n. So the arcs are L and L+2n, on a circle of 2L+2n. Using `U^{L+n}` for the empty arc breaks the identity (`CheckB.arc_matters`).
- **Norms.** `E[(E/D_0)²] = Z_{2L+4n}/Z = B²`, and the mean of `B_−/B_+` is `Z_{2L−2n}/Z = G²`.
- **Two accuracies.** On `{B_−/B_+ ≤ G²/ξ}` the fine accuracy e tends to 0 at fixed ξ. On the exceptional event, of probability at most ξ, a separate coarse accuracy `e_0` costs `O(e_0) + ‖f_{e_0}‖_∞√ξ`. Then ξ → 0 at fixed `e_0`, and `e_0` → 0 last. One accuracy for both events would not work without a bound on how fast the supremum grows.
- **Which trace estimate.** Only (19): an upper bound on `G²B`, for unmarked traces at unchanged bare parameters and unchanged spatial period. Terms affine in the length cancel in the logarithm. The plan does not prove (19), and I do not either. It is needed at the T in question.

### 6.4 The weighted version `E_p`: (21)–(22). HOLD, conditional; cleared as an option

- **Two weights.** One train gives the weight p and the measure `ν_1 = ∫p μ_{r,χ}dμ_ph`. Two trains give p² and `ν_2`. The first appears in the signal, the second in the Gram norm and in the diameter reading.
- **Supports.** p ≥ 0 and all component measures are positive, so `ν_1` and `ν_2` have the same null sets. Take ρ from `ν_2`; the interval below ρ then has positive `ν_1` mass too. The approximation is charged only on the untrained side, so M does not see the train.
- **Consumer.** The phase step uses `p²μ_ph`. It reaches the desired character only if `χ_* ∈ supp(p²μ_ph)`.
- **Singular case.** Weights with `∫p² = 1` and `∫p → 0` make `ν_1` vanish in the limit, and the lower bound is lost. `CheckA.singular` is the instance 1000 on measure 10⁻⁶. The plan excludes this case and does not use it (PLAN:502).
- **p = 1** gives (7) directly.

**Conditions for use.** One fixed p ≥ 0 in L² with `∫p² = 1` and the support condition, chosen before I and kept unchanged for J. The same polynomials `P_s` for all displacements. The four inner limits in the order mesh, period, spacing, s, all before the horizon. No limit of increasingly singular weights.

### 6.5 Separate verdicts

| Object | Verdict | Use allowed |
|---|---|---|
| E, unselected, angular | HOLD, cleared | default for I and J |
| E, unselected, full | HOLD, cleared | fallback |
| `E_p` | HOLD, conditional, cleared as an option | only under §6.4 |
| Joint tests (16)–(18) | HOLD, conditional | only in row 2551's test |
| (19) ⇒ retained fraction → 1 | HOLD as an implication | none: (19) is unproved |

Nothing optional fails, so nothing optional limits E.

## 7. Receipts

### 7.1 The author's Lean files

I replayed both with Lean 4.36.0: exit 0, and axiom output identical to `lean-02.log` and `lean-03.log`. The failed build is reported correctly, and its `sorryAx` lines belong to that build only.

| File | What the kernel checked | What stays by hand |
|---|---|---|
| `Prepared.lean` | For finite rational weighted lists with `J ≤ MI`: `I ≤ (1+M)U`. The window inequality (2) with cleared denominators, from its stated hypotheses. The two products 2·3 = 6 and 3·8 = 24. | Conditional projections, colouring, incidence of plaquettes, real numbers, measures |
| `Horizon.lean` | The price of the recursion `box` for nonnegative rational parameters | That `box` bounds the coefficients of the actual polynomial, real numbers, everything spectral |

`geometry` proves two multiplications. It does not prove that there are six incident plaquettes or that 24 colours suffice. The author says so (PLAN:509), and §4.4 supplies the argument.

### 7.2 My Lean files

Two files in `check-2559/lean/`. Both exit 0, with no `sorry` and no `native_decide`. They prove **rational algebra and one exact instance**, and nothing about measures, spectra, limits or Yang–Mills.

| Statement | Extent |
|---|---|
| `CheckA.cs`, `trunc`, `window`, `decay` | `I² ≤ U(I+J)`-type Cauchy–Schwarz by a different route; the truncated price; (2) including I = 0; decay that depends only on the number of good windows |
| `CheckA.price`, `range`, `closed`, `lowest`, `ev_step` | For the **actual coefficient list**, all k and l and rational 1/ρ: the bound (9), values in [0,1] on the support, the printed closed form, no degree below k. This closes the recursion-to-polynomial step the author left by hand, for rational ρ. |
| `CheckA.binom_small` | The coefficients are binomial for k ≤ 6 and j ≤ 7 only |
| `CheckA.parity_step`, `odd_period_fails`, `plaquettes` | Parity changes across the seam for every even period; it fails at period 5; on side 4 the four links of every spatial plaquette have different colours |
| `CheckA.same_null`, `singular` | Equal null sets for weights p and p² on finite lists; one singular instance |
| `CheckB.*` | One two-state chain with 8 steps: (4), strict (5), (6), and (20) with both sides equal and positive |

Verbatim axiom output, `CheckA.log`:

~~~text
'CheckA.sq' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.amgm' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.cs' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.trunc' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.window' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.decay' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.ev_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.ev_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.abs_le' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.abs_mul'' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.l1_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.l1_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.l1_X' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.pow_le_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.price' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.ev_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.range' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.mc_zero' does not depend on any axioms
'CheckA.tail_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.mc_step' does not depend on any axioms
'CheckA.tail_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.closed' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.binom_small' does not depend on any axioms
'CheckA.low_smul' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.low_add' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.low_mono' depends on axioms: [propext, Quot.sound]
'CheckA.low_X' depends on axioms: [propext, Quot.sound]
'CheckA.lowest' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.parity_step' depends on axioms: [propext, Quot.sound]
'CheckA.odd_period_fails' does not depend on any axioms
'CheckA.plaquettes' depends on axioms: [propext]
'CheckA.same_null' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckA.singular' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

Verbatim axiom output, `CheckB.log`:

~~~text
'CheckB.table' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckB.four' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckB.five' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckB.six' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckB.twenty' depends on axioms: [propext, Classical.choice, Quot.sound]
'CheckB.arc_matters' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

Verbatim axiom output of my replay of the author's files:

~~~text
'Prepared.square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Prepared.tilted' depends on axioms: [propext, Classical.choice, Quot.sound]
'Prepared.charged' depends on axioms: [propext, Classical.choice, Quot.sound]
'Prepared.window' depends on axioms: [propext, Classical.choice, Quot.sound]
'Prepared.geometry' does not depend on any axioms
'Horizon.scaled' depends on axioms: [propext, Classical.choice, Quot.sound]
'Horizon.powers' depends on axioms: [propext, Classical.choice, Quot.sound]
'Horizon.cost' depends on axioms: [propext, Classical.choice, Quot.sound]
~~~

### 7.3 Guides (scripts and logs in `check-2559/py/`)

| Guide | What it tested | Outcome |
|---|---|---|
| 1 | (4), (5), (6), (20) on 36 exact rational chains | 0 violations in 36 + 169 + 169 + 343 + 532 tests |
| 2 | Row 2551's joint code in E | §5 |
| 3 | (8)–(9) for light tails, 30 parameter rows | (9) holds in all 30 |
| 4, 4b | (11)–(13) by quadrature | **Preset failure criterion MET at (13)**: error 2.9·10⁻³. Refining the grid gives 2.9·10⁻⁷, 2.7·10⁻¹² and 1.8·10⁻¹³, and a second grid gives 3.3·10⁻¹³. So this was quadrature error. |
| 5 | (14) on 120 exact three-site colour classes | 0 violations |
| 6 | Colouring for sides 4, 6, 8, with side 5 as control | no clash for 4, 6, 8; 135 clashes for 5 |
| 7 | (22) with weights p and p², exact chains | 692 tests, 0 violations |
| 8, 10, 12 | My own arguments N1, N2, N5 | §10 |
| 9, 9b | (16)/(18) in 2D Ising strips | The invariant supremum falls with the period at high temperature. At low temperature without a selector it tends to the phase spread (0.807427 against 0.807427). **My preset direction for the second case was wrong**: I required the value to stay above a factorised estimate, but (18) is an upper bound. Corrected in 9b. |
| 11, 11b | (14) and (2) on 24 small space-time spin laws | 150 colour-row tests, 0 violations. The tightest case of (2) printed 1.0000; it is a nearly frozen instance with slack 7.7·10⁻⁸ > 0. |

## 8. Allocation tests, spent obligations, duplicates and gates

### 8.1 The tests used for allocation

| Test | Verdict | What it rejects | What it does not reject |
|---|---|---|---|
| Shortcut control, PLAN:210–212 | HOLD | "One sufficiently accurate bounded reading sees the spectral endpoint", in positive contraction models | the use of a bounded reading at a fixed threshold, as in (8) |
| Row 2551 spin control, PLAN:214 | HOLD outside Wilson | Inferring retention from one-row tests plus a narrow energy window | S for Wilson, or (10), whose premise L it violates |
| Multiplicity example, PLAN:343 | HOLD | Charging a one-link sum directly to the loss | (J); it is a test function, not a predictor |
| Reading of row 2556, PLAN:30 | HOLD | A and B **together**, outside Wilson | A alone, either Wilson estimate, or (I) and (J) |
| Reading of row 2557, PLAN:30 | HOLD | Sending B before A's missing count (47) | A |
| "A rate request is not a new input", PLAN:366 | HOLD, conditional on L | A run that asks only for decay of `S_{Hn}` | runs on (I) or (J) |

The ranking of the alternatives in PLAN:25–31 is the author's judgement (ARGUED). I found no misquoted source. It shows no alternative to be impossible, and the plan claims none is.

### 8.2 What has been spent

| Question | Earlier rounds | Reading |
|---|---|---|
| Remote cut, retained prediction | S (row 2551), then P | Two rounds, as PLAN:195 counts. No third ordinary S. |
| (I), one-link response | Same inequality: none found. Same source of gain: V (row 2547, ended K4). | I count V as one debit on the source, so I is the second and last ordinary round there. If the lead counts V apart, I is the first. **I can be sent either way.** Only a count that also debits row 2528 would reach the ceiling of two, and §8.3 says why I do not read it so. |
| (J), simultaneous responses | Same inequality: none found. Related: K (row 2549, covariances of forces on different links); A (row 2555, joint dependence at fixed order, (42)–(45)). | No debit. |

"None found" rests on word searches of FINISH.md and the library, not on a reading of every row. My first search missed the items in the next section; a wider one found them.

### 8.3 Duplicates, and a checked limitation the plan does not cite

**(I) and (J) duplicate no spent obligation that I found.** The nearest items are these.

- **V, row 2547** (plan-2545-V-astra63.md:177–191, 373–379). Its one-link projection conditions on the rest of the row and R; (I) conditions on **every** other link. By the variance decomposition the new one-link sum is at most V's, so (I) asks more of that sum. In exchange (14) charges the loss directly at the fixed price d, without V's one-link price `τ_0`. Neither target implies the other.
- **D of the row 2524 plan, rows 2528–2529** (plan-2524-D-astra63.md:251–300). It also tests one link with linear probes. But it reveals the links in order, so their contributions add up to the whole gain by construction. What stayed open there is a comparison of near and far rows. That is a different quantity and a different inequality, so I do not count it as a round on (I).
- **Rows 1298 and 1315**, checked in rows 1307 and 1316 (gap-solve34-astra62.md:118–121, gap-solve35-astra62.md:182–192). These already bound the one-step loss below by a one-link conditional variance, for arbitrary functions of one slice, at a price exponential in β. Row 1315 leaves open the same difficulty that (I) faces: for a *collective* test, conditioning on the other links can remove nearly all the variance. Row 1316 also found that the uniform estimate left open there, for the return kernel of its (17), restates the lattice gap. Text I rightly excludes uniform relaxation estimates.

**The limitation to stage with I.** Row 2529 checked, as K3 at its scope, that *linear probes need not capture a uniform fraction of the one-link variance* (plan-2524-D-astra63.md:368, check lines 364–365). A response that is even in the transverse directions has `L_i f = 0` and `D_i f ≠ 0`. The plan does not cite this. Its consequences here:

- It makes no statement of the plan false. The plan never says that the angular part is a fixed share of the full one.
- `I^⊥ ≤ I^full`, so the angular (I) is the **stricter** demand. A negative result on the angular version refutes neither the full version nor "the" one-link response.
- The author of I may not infer an angular bound from a full one.
- Rule 12(g) wants checked obstructions listed with the brief. Naming this one in the logistics footer does that without changing text I.

### 8.4 Do the gate decisions have the scope claimed?

The exact clauses are in cmteq-owner-decisions-neon.md. "Resampling filters" is on G1′'s list of mechanisms already on file (line 66). "Stronger than target in a comparator" is the last clause of G2 (line 67). PLAN:192 treats both under one heading.

| Point in PLAN §3(3) | Verdict |
|---|---|
| The filter prohibition concerns building an approximate boundary eigenvector | HOLD as a description. cmteo-collar-wilson.md:225–232 applies a local filter **before** projecting onto the boundary data. (I) measures one given vector and builds nothing. |
| (I) and (J) are not on G2's blocklist by name | HOLD. |
| G3 | Met: b, λ, θ and M are free, and u comes from the approximation. |
| Cap of one current-model proof brief per wave (cmteq-owner-decisions-neon.md:69) | Kept. PLAN:111 says so, and I, Ic, J, Jc run one after another. |
| G1′ header in the I and J texts | Present, with Maxwell, weak U(1), phase label and hidden spectator. |
| G2 allows a measured Wilson input even if a gapped comparator fails the **package** | A **proposal**, not a fact about the gate. BRIEF-2558.txt:11 and 30 invite such proposals. It takes effect only if the lead records it. |
| "Reopens no historical test by fiat" | True if it is recorded as a reading for this packet. If the text of G2 were changed, rule 14(d) would apply to earlier uses of the clause. The one I found is the second reason in row 2557 for not releasing B. The first reason there stands on its own. |

I found no conflict that suspends I. I found no checked comparator in which (I) or (J) fails while the target holds, so today the last clause of G2 rejects nothing here. Registry entry T-07 records no independent review of these gates, and the registry is incomplete, so its silence is not a clearance.

## 9. Decision under PLAN §3, and what the lead should record

**Decision.** E is cleared, so PLAN §3(4) releases I now and Ic after it. J and then Jc follow, even if I ends as an ordinary open result. Both runs use the angular version; this check gives no instruction to switch to the full one. No R or Rc: PLAN §3(7) needs a checked K2 or K3 with one precise correction, and there is none.

**Before sending I:**

1. Record that PLAN §3(2) replaces the separate GUIDE row of rule 12(e) by a test inside each run, as rows 2546 and 2554 did, and that it replaces the one-session stopping rule.
2. Record the reading of G1′ and G2 as a reading for this packet, not as a change of the gate text (§8.4).
3. Record the accounting of §8.2: P is the second use of the remote cut, and V is one debit on the source of (I).
4. Stage with I: this check, V and its check, and plan-2524-D-astra63.md:368 with check lines 364–365 (§8.3). Useful background: rows 1298 and 1315, and row 2527, which checked that worst-case single-link contraction below 1 is false on the fine tail (one method, that scope).
5. Name the version: E, unselected, angular, with constants common to all r.

**When returns come in:** a counterexample to (I) that comes from a soft phase elsewhere in the mixture is a result on E. It is not one on `E_p` or on the selected phase. A counterexample to the angular version is not one to the full version.

## 10. New arguments of this checker · UNCHECKED

Nothing in sections 1 to 9 depends on these, and no run should use them as premises until another model has checked them.

- **N1 · The size of (I) in free fields. ARGUED.** For a free lattice scalar the full `I_h/H_h` tends to `⟨E⟩/4`, with `⟨E⟩` the mean energy of the prepared state. For a free gauge field it tends to `⟨E⟩/3`. In guide 8 (box side 8, windows 1, 2, 4, 7 at a = 1/8) it is 0.553, 0.316, 0.222, 0.200 without mass, falling towards the box floor 0.196, and 0.691, 0.472, 0.365, 0.331 with mass 1. No power of the mesh appears, so the scale chosen in (I) is right, and massless waves fail (I) in infinite volume. In a continuous-time limit the kinetic term is a sum of one-link terms, and there (I) **is** a lower bound on the mean energy. A return that only rewrites (I) as an energy bound would then be a reformulation. I have no converse for the isotropic Wilson law.
- **N2 · A gapped comparator in which (I) fails. ARGUED, from exact instances.** Two spins per row, almost locked together and flipping jointly. The gap per unit time stays bounded below while `I_h/H_h` is 0.80, 0.0096, 0.00055, 0.000034 as the locking tightens (guide 10). If checked, it would show that (I) does not follow from a gap and reflection positivity alone, and it would meet the last clause of G2 read literally. Equal couplings in space and time seem to exclude such locking for Wilson, but I have no proof. This is why the reading in §8.4 should be recorded **before** any such example is used.
- **N3 · Where (J) has content. ARGUED.** In free fields, for a signal of fixed polynomial degree, `J/I` vanishes linearly in the mesh. Guide 8 gives 0.527, 0.162, 0.069 at a = 1/2, 1/4, 1/8. So (J) can fail only through orders that grow as the mesh shrinks.
- **N4 · (19) should not see the gap. ARGUED.** With `log Z_m` equal to an affine term plus a finite-size term, the combination in (19) stays bounded and tends to 1 at fixed T, for massive phases and for massless ones alike. So retention at a fixed separation is probably not where the mass gap is decided. One small fact is PROVED: `G²B ≥ 1` always, by log convexity of `Z_m`.
- **N5 · Explicit constants in (11). PROVED by hand.** `1/(4+κ) ≤ σ² ≤ min(1/4, 1/κ)`. Proof: `r = I₂/I₁` solves `r' = 1 − 3r/κ − r²`; `κ/(4+κ)` is a subsolution, `κ/4` and 1 are supersolutions. Guide 12 finds no violation at 321 points. Since κ ≤ 6β, the width of any link is at least `1/(4+6β)`.
- **N6 · One direction of mixing versions is allowed. PROVED by hand.** PLAN:193 says that a proof for one version cannot be combined with a price in the other. That is right for a full response with an angular price. In the other direction it is stricter than needed: `‖L_i f‖ ≤ ‖D_i f‖`, so an angular response bound is also a full response bound with the same λ, and a **full** price on those windows then gives (2).

## 11. Process record

- **Sources.** The plan, its folder and the brief it answers were read in full. Every staged citation of the plan was opened at the lines given and agrees with its use. The external link at PLAN:15 (Clay statement) was not opened; I used the quotations in cmtev-contract-r8.md and GOAL.md.
- **Files.** All 19 entries of the plan's manifest match the staged files.
- **Lean.** Before each job: no other `lean` process, about 70 percent of memory free (`preflight_*.log`). Two builds of CheckA failed on syntax and unknown lemma names (`CheckA_try1.log`, `CheckA_try2.log`). A third passed before I added axiom queries for the helper lemmas.
- **My own errors, corrected.** The preset criterion of guide 4 was met (quadrature). The preset direction of guide 9 was wrong. My first word search for earlier one-link targets was too narrow and missed rows 1298, 1315 and 2528.
- **Not done.** No verification of the November construction or its proofs, as the brief asks. No reading of every FINISH row. No proof or refutation of (I), (J), (19) or the margin of row 2551.
- **Scope of writing.** The output is `check.md` and `check-2559/`. One exception to "write nothing outside this folder": a last comparison of axiom lines used a small temporary file in the system temp folder, deleted in the same command. No subagent, no launch, no commit, no change to the record. Hashes of my files are in `check-2559/SHA256SUMS`.

RESULT: Check 0 of revision 2558.1 is complete and no claim of the plan FAILS. HOLD, re-derived here: at every finite stage of the periodic SU(2) Wilson law (4)–(6), (11)–(14), (2) and (20); conditional on the listed imports (7)–(10), (15), (16)–(18), the implication from (19), and (21)–(22); and (3), which also needs (I) and a price on the same windows. E in its default unselected angular form is cleared for I and J, the full form is the fallback, E_p is cleared as an option under its support condition, and the joint tests are cleared only as input to row 2551's sufficient test. OPEN, proved neither in the plan nor here: (I), (J), the margin p+b>1 of row 2551, and (19). No step failed, so no repair is earned. I can be sent now, then Ic, with the records and staging of section 9, in particular the gate reading and the checked limit on linear probes from row 2529, which the plan does not cite. The new arguments N1–N6 are unchecked and used for nothing. No endpoint moved and no gap is proved. First unproved step: (I) for the angular one-link response on the matched law, with constants common to all displacements.
