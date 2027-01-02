Provenance (lead): grok-4.7 --reasoning-effort xhigh, laptop grok CLI, 2026-12-10, FINISH row 2416; copied unchanged from ~/ym4d-lead/grok-check-r9/check.md (home and tmp paths masked); not an audit.

# Check of row 2397 (`library/redo-2022-9.md`)

Grok 4.7, reasoning-effort xhigh, clone `747eddd26567119ab8a8d0855ace235d064e1a45`, not an audit.

Independent cross-provider check of the rule 14 (d) redo of item (9) from row 2388. Verdicts are from `library/redo-2022-9.md`, the statement of estimate (2) in `library/gap-purity-direction-astra62.md`, and the geometry replayed below. No earlier check of row 2397 was read.

Author provenance commit `1cf4de2b3` is real and is an ancestor of this checkout (`docs(ym4d): Codex lane output, redo-2022-6`). The note itself is in the lane tree at this checkout.

## What item (9) asked

CITED, `library/test-registry-2022-check.md` line 94. Exact redo: prove or refute estimate (2) for SU(2) Wilson. The same line is run (9) in the RESULT there: G1b locality estimate (2).

CITED, `library/test-registry-2022.md` line 29. The corrected test is the stated sequential-sampling locality estimate on Wilson, or a same-premise counterexample. A U(1) match does not reject a different Wilson input.

## Estimate (2), compared with the source

CITED, `library/gap-purity-direction-astra62.md` lines 70–75. Order plaquettes by increasing maximum norm of the basepoint, then lexicographic order, then a fixed orientation order. Draw each energy from the inverse conditional law under the infinite-volume state `ν_j` given the earlier energies. `B_R(p)` is the uniforms on faces within physical maximum-norm distance `R`. Ask for one `κ > 0` and, at arbitrarily late `j`, a finite `A_j` with

`sup_p ||X_p − E[X_p | B_R(p)]||_2 ≤ A_j e^{−κ R}` for every `R ≥ 0`.

The redo's display (its lines 15–19) uses the same sampler, the same release states `ν_j` at `β_j = β_{K(j)} > 0`, the same mesh `ε_j = L^{−K(j)}`, and the same quantifiers (one `κ > 0`, one unbounded set `J`, `A_j` allowed to depend on `j`). It pins the reading to `X_p = 1 − (1/2) Re tr U_p` and notes that a positive affine rescaling at fixed `j` is absorbed in `A_j`. That reading is the lane's unscaled plaquette action. CITED, same source file line 33: each face contributes `1 − σ_p tr(U_p)/2`, with weight `e^{−β A}`.

The display says "physical distance" where the source says "physical maximum-norm distance". On `R^4`, `||x||_∞ ≤ ||x||_2 ≤ 2 ||x||_∞`, so existence of some `κ > 0` is the same statement for either norm. The distance the redo then uses, `d_{j,n} = (2n+1) ε_j`, is the maximum-norm basepoint distance. PROVED below.

The outline URLs in the note were not re-fetched (the host returned no text). The action and the order used below are the lane statement of (2).

## Re-derived constants

PROVED (this checker).

- Incidence. On `Z^4` each link lies in `2(4−1) = 6` plaquettes: three choices for the other axis and two sides of the square. The note's symbol `b` equals 6. No plaquette meets a link twice.
- Boltzmann factor. With weight `exp(−β ∑_p (1 − (1/2) tr U_p))`, the conditional law of a link `g ∈ SU(2)` given the other links is `e^{β s·g} / Z_j(s)` times Haar probability, where `s` is a sum of `b` unit quaternions. Then `|s·g| ≤ b`, so `e^{−β b} ≤ Z_j(s) ≤ e^{β b}` and the Haar density lies in `[e^{−2 β b}, e^{2 β b}]`. Thus `c_j = e^{−2 β_j b}` is the right constant, and `c_j = e^{−12 β_j}` on `Z^4`.
- Haar marginal. Probability surface measure on `S^3` has total area `2π^2`. The slice at height `g_0` has area `4π √(1−g_0^2)`. The density of `g_0 ∈ [−1,1]` is `(2/π) √(1−g_0^2)`. For `x = 1 − g_0 ∈ [0,2]`, `w(x) = (2/π) √(x(2−x))`. This matches the coordinate density cited from the source file lines 55–60. `∫_0^2 w = 1`.
- Integral of the reciprocal. `1/w(x) = π / (2 √(1−(x−1)^2))`, so `∫_0^2 dt/w(t) = (π/2) ∫_{−1}^{1} du/√(1−u^2) = (π/2) · π = π^2/2`.
- Indicator variance. For `Z_t ∈ {0,1}`, `Var(Z_t) ≤ 1/4`. Hence `∫_0^2 Var(Z_t) dt/w(t) ≤ π^2/8`. The note's looser comparison with `∫ dt/w = π^2/2` is true.
- Shell size. For every integer `n ≥ 1`, the number of sites with maximum norm `n` is `(2n+1)^4 − (2n−1)^4 = 16n(4n^2+1)`. Expansion: `(2n+1)^4 − (2n−1)^4 = 64n^3 + 16n`. There are 6 orientations, so `96n(4n^2+1)` plaquettes have basepoint at maximum norm `n`.
- Taylor remainder. For `|u| ≤ β b`, the degree-`n` remainder of `e^u` is at most `e^{β b} (β b)^{n+1}/(n+1)!`. Dividing by `Z_j(s) ≥ e^{−β b}` multiplies by at most `e^{β b}`. The note's `δ_{j,n} = e^{2 β_j b} (β_j b)^{n+1}/(n+1)!` is the resulting bound on the kernel `k` and, after integration against the probability `λ`, on `B_p`.
- Yardstick, CHECKED against FINISH.md line 73. Strong endpoint `816009490/10^9`. Weak endpoint: existential `y_F > 2^2800` (rows 1464/1467), no explicit value. The note does not move either one.

## PROVED claims in the note

### 1. Square-summable root-mean-square response at each shell crossing (line 13, and (4) at lines 64–79). HOLDS.

Fix `j` and `n ≥ 1`. Let `p_n` be the first face at basepoint `(−n−1)1`. Its predecessors are exactly the faces based in `[−n,n]^4`. PROVED: `(−(n+1))1` is the unique lexicographic minimum of the maximum-norm shell `n+1` (kernel theorems `neg_corner_lex_first` and `neg_corner_min_unique`). The first orientation at that basepoint therefore has no earlier face on the same shell.

Both tested segments sit at maximum-norm distance `d_{j,n} = (2n+1) ε_j` from `p_n`. PROVED, `far_face_distance`: if `−n ≤ x_t ≤ n` and `x_0 = n`, then every coordinate of `x − (−(n+1))1` lies in `[1, 2n+1]` and the zeroth coordinate equals `2n+1`. The single last face at `n1` is the same distance. For `R < d_{j,n}` the ball `B_R(p_n)` is contained in the uniforms that stay shared when that segment is refreshed, so (2) forces `D_{j,n}(T) ≤ A_j e^{−κ d_{j,n}}`.

Translate by `(n+1)1`. The predecessor box becomes `[1, 2n+1]^4` (kernel `translate_inner_box`). For either segment `T`, the sigma-algebras on one translation-invariant copy satisfy `H_n ⊂ G_n ⊂ H_{n+1}` (kernel `next_prefix_contains`: the smaller box sits in the next box and off its far slab `x_0 = 2n+3`). The summands of `I_{j,n}` are orthogonal increments of one `L^2` martingale, so `∑_n I_{j,n}(T) ≤ ∫_0^2 Var(Z_t) dt/w(t) ≤ π^2/8`. Inequality (3) multiplies by `c_j^{−1}`, which is finite for each fixed `j`. Thus `∑_n D_{j,n}(T)^2 < ∞`, and the general term tends to 0. This is the sequence of negative-corner faces at one fixed cutoff. It is not an exponential rate.

The same bound on the corner sum `∑_n S_{j,n}` does not use `c_j`, so it is uniform in `j` and in `β_j`. The note's `∑_n S_{j,n} ≤ ∫_0^2 dt/w(t)` holds, and the sharp form is `∑_n S_{j,n} ≤ π^2/8`.

### 2. The two histories use the specified ranks (lines 25–33). HOLDS.

Covered by the predecessor identification, the distance identity, and the projection argument in claim 1. Refreshing `T` and keeping `V_{p_n}` shared makes the two outputs conditionally i.i.d. given the shared uniforms, so `D_{j,n}(T)^2 = E[Var(X_{p_n} | uniforms off T)]`.

### 3. Wilson density bound (lines 35–45), formula (1). HOLDS.

The lower edge of `p_n`, based at `(−n−1)1`, is not an edge of any face based in `[−n, ∞)^4` (kernel `negative_link_private` plus `edge_base_interval`). So the predecessor sigma-algebra is measurable off that link. Conditional on the other links, left or right multiplication and inversion preserve Haar measure, and each incident half-trace is a unit linear functional. Formula (1) is the slice of `e^{β s·g}` at `g_0 = 1−x`, with `ω` uniform on `S^2`. A mixture over exteriors stays inside `[c_j, c_j^{−1}]` relative to Haar, hence inside `[c_j w, c_j^{−1} w]` as a density on `[0,2]`.

### 4. Cost of changing a conditional CDF, inequality (3) (lines 47–62). HOLDS.

Let `F, G` have densities `f, g` with `c w ≤ f, g ≤ c^{−1} w`, `c = c_j ∈ (0,1]`. Write `K = ∫_0^1 |Q_F − Q_G|^2 du` and `B = ∫_0^2 (F−G)^2 dt/w(t)`.

Along `F_v = (1−v)F + v G`, `∂_v Q_v(u) = (F−G)(Q_v(u)) / f_v(Q_v(u))`. Cauchy–Schwarz on `v ∈ [0,1]` and the change of variables `du = f_v dt` give `K ≤ ∫_0^1 ∫_0^2 (F−G)^2 / f_v dt dv`. Then `f_v ≥ c w`, so `K ≤ c^{−1} B`.

For the reverse, the linear quantile path `z_v = (1−v) Q_F + v Q_G` pushes Lebesgue on `[0,1]` forward with density equal to the weighted harmonic mean of `f(Q_F)` and `g(Q_G)`. That mean is at most the weighted arithmetic mean. Concavity of the semicircle `w` and `f, g ≤ c^{−1} w` put the density at most `c^{−1} w(z_v)`. Integration by parts gives `∫ ψ(F−G) dt = ∫_0^1 (Ψ(Q_G) − Ψ(Q_F)) du` for continuous `ψ = Ψ'`. Cauchy–Schwarz along `z_v` yields absolute value at most `√(K/c) ||ψ||_{L^2(w dt)}`. Continuous functions are dense in that `L^2` space, and `ψ = (F−G)/w` lies in it because `1/w` is integrable. Duality with this `ψ` gives `B ≤ K/c`.

The shared uniform at `p_n` makes `D^2` half the expected `K`. Conditional independence of the two copies of `T` makes `I` half the expected `B`. Therefore `c_j I ≤ D^2 ≤ c_j^{−1} I`.

### 5. One-state formula for the opposite corners (lines 81–94). HOLDS.

For `T = {q_n}` with axes `i < k`, the outer `k`-edge based at `n1 + e_i` meets no other face whose basepoint has all coordinates `≤ n` (kernel `positive_link_private`). The two chosen edges lie on no common plaquette when `n ≥ 1` (kernel `disjoint_stars`). The prefix `H` is measurable off both links. Given the remaining links `η`, the Wilson specification factors, and the conditional CDF increment at a fixed energy coordinate `y` is `Cov(k_q(y), B_p(t) | H) / \bar k_q(y)`.

The law of `Y` given `H` has density `\bar k_q` relative to `λ`. Substituting that density turns `||F_Y(t) − E[F_Y(t)|H]||_2^2` into `∫ |Cov|^2 / \bar k_q(y) dλ(y)`. Integrating `dt/w(t)` is the displayed formula for `S_{j,n}`. The denominator carries one power of `\bar k_q`, not two.

### 6. The local integration error can be paid at any requested rate (lines 106–107). HOLDS.

The bound `δ_{j,n}` is the constant re-derived above. Replacing both kernels in the covariance changes it by at most a `j`-dependent multiple of `δ_{j,n}`, because the truncated kernels are bounded by `e^{2 β_j b}` and `B_p` is bounded by 1. Keeping `\bar k_q` exact and using `\bar k_q ≥ c_j` with `∫ dt/w < ∞` moves the same order of error onto `√S_{j,n}`.

The shell index and the Taylor degree are the same letter in the note. Along that diagonal, `e^{a d_{j,n+1}} δ_{j,n+1} / (e^{a d_{j,n}} δ_{j,n}) = e^{2 a ε_j} (β_j b)/(n+2) → 0` for each fixed `j` and each `a > 0`. The diagonal error is smaller than every physical exponential. The conditional correlations of the truncated coefficients remain a Wilson estimate. The note says this. The approximation is not the obstruction.

### 7. Scope beyond (★) (lines 109–115). HOLDS.

Every prefix is finite because each maximum-norm shell is finite. Reveal the uniforms outside `B_R(p)` one at a time. The squared `L^2` error is the sum of the squared martingale increments. The increment at `V_q` is one increment of the martingale for the residual `X_p − E[X_p | (V_h)_{h ≠ q}]`, so its squared norm is at most `D_{pq}^2`. Hence

`||X_p − E[X_p | B_R(p)]||_2^2 ≤ ∑_{q ≺ p, d(p,q) > R} D_{pq}^2`.

If `D_{pq} ≤ C_j e^{−κ d(p,q)}` for every predecessor, then for any `0 < κ' < κ`

`∑_{d > R} e^{−2κ d} ≤ e^{−2κ' R} ∑_q e^{−2(κ−κ') d(p,q)}`.

The series converges uniformly in the centre `p` at fixed mesh: the shell `n` contributes at most `96 n (4n^2+1) exp(−c ε_j n)` terms. This yields (2) at rate `κ'`. Conversely, for `R < d(p,q)` the ball omits `V_q`, so (2) bounds that single response by `A_j e^{−κ d(p,q)}`. Existence of some positive rate is equivalent to a uniform exponential bound on every single-predecessor response. The note states the `κ' < κ` loss and states that the equivalence supplies no new Wilson bound.

## Kernel record

CHECKED by this checker, Lean 4.36.0, command `ELAN_TOOLCHAIN=leanprover/lean4:v4.36.0 ~/.elan/bin/lean -j1 -M 4000`, free memory 73 percent before the run. No `sorry`, no `native_decide`.

Author file replayed from `/Volumes/SANDISK SSD/lean-replay/r2416/Replay2397.lean`. SHA-256 `40c05bfd2bd7521e453d8fb2ec338fd7e491ebbe5372b796c440859635327718`, identical to the hash in the note. Axiom lines, verbatim:

```text
'Redo2397.edge_base_interval' depends on axioms: [propext, Classical.choice, Quot.sound]
'Redo2397.positive_link_private' depends on axioms: [propext, Classical.choice, Quot.sound]
'Redo2397.negative_link_private' depends on axioms: [propext, Classical.choice, Quot.sound]
'Redo2397.disjoint_stars' depends on axioms: [propext, Classical.choice, Quot.sound]
'Redo2397.translate_inner_box' depends on axioms: [propext, Classical.choice, Quot.sound]
'Redo2397.next_prefix_contains' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Those six theorems are the link-base interval, both private links, absence of a common plaquette, the translated box, and inclusion off the next far slab. They match the prose. They do not contain the lexicographic minimum or the distance identity. Those are in the checker's file `/Volumes/SANDISK SSD/lean-replay/r2416/Check.lean`, SHA-256 `83847d0afa41983f1f01e1ae5a4ba518dccf322544e28952848f169a90807fd1`. Axiom lines, verbatim:

```text
'Check2416.edge_base_interval' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2416.positive_link_private' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2416.negative_link_private' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2416.disjoint_stars' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2416.translate_inner_box' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2416.next_prefix_contains' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2416.neg_corner_on_shell' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2416.neg_corner_lex_first' depends on axioms: [propext, Quot.sound]
'Check2416.neg_corner_min_unique' depends on axioms: [propext, Quot.sound]
'Check2416.far_face_distance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Check2416.orientation_count' does not depend on any axioms
'Check2416.shell_count_through_12' does not depend on any axioms
```

`orientation_count` is the integer 6. `shell_count_through_12` is the shell identity for each `n = 1, …, 12`, by `decide`. The identity for every `n ≥ 1` is the written expansion above. The author's historical free-memory figure of 71 percent is CITED from the note and was not rechecked.

## Rule 14

The note rejects nothing. It gives no Wilson counterexample, moves no endpoint, and does not park another sampler or another locality route. Equation (4) is not used as an exponential bound. The sentence that a corner refutation would exclude only this sampler on this trajectory describes a result the note does not obtain, and it is the right scope for that result: (2) is a statement about this inverse-CDF sampler, as row 1723 separates that sampler from other codings of the same law.

CHECKED by reading `library/gap-expclust-locality-build-fable-check-astra62.md` lines 20–31. That argument pays ExpClusters at rate `2κ/3` from (2). The note's citation of that rate matches the argument. Square summability does not supply it. Row 2022's permission to keep a common lemma when another input distinguishes the laws is left standing.

No negative result in this redo rejects more than the exact statement tested.

## First unproved step

(★) is the first missing bound on the path written in the note. Everything marked PROVED above holds, so the gap is not earlier.

(★) asks for one `κ > 0` and an unbounded set of release indices such that `e^{2κ(2n+1)ε_j} S_{j,n}` stays bounded in `n`, for the single opposite-corner predecessor. By (3), with `c_j` independent of `n`, this is equivalent at the same rate `κ` to the bound (2) requires of that one resampled face. It is not equivalent to (2). Claim 7 shows that (2) is equivalent, for existence of a rate, to the same bound for every predecessor of every face. (★) is one family of pairs. Proving it would not prove (2). Refuting it, at every sufficiently late release index and for every `κ > 0`, would refute (2) for this sampler only.

(★) is a side step: a necessary corner case. It is not the crux, and it is not an equivalent restatement of estimate (2). The crux is a common physical exponential rate for every single-predecessor response `D_{pq}`.

## Did the redo do what item (9) asked?

It attacked the exact estimate item (9) names: the sequential inverse-CDF sampler on the calibrated SU(2) Wilson release states. It did not replace that statement by a different inequality. It did not prove (2) and it did not refute (2). The decision item (9) asked for was not reached. The proved output is square summability of the shell-crossing responses, which is strictly weaker than (2).

RESULT: All eight PROVED claims in redo-2022-9 HOLD (square-summable shell-crossing responses; rank geometry; density bound with `c_j = e^{-2 β_j b}` and `b = 6`; CDF cost (3); one-state corner formula; Taylor error payable at any rate; equivalence of (2) with a uniform exponential bound on every single-predecessor response). None fails. Re-derived constants: `w(x) = 2√(x(2-x))/π`, `∫_0^2 dt/w = π^2/2`, `∑_n S_{j,n} ≤ π^2/8`, `d_{j,n} = (2n+1)ε_j`, `δ_{j,n} = e^{2 β_j b}(β_j b)^{n+1}/(n+1)!`, shell size `16n(4n^2+1)`. No negative result rejects more than the statement tested; the note rejects nothing. The first unproved step (★) is stated correctly and is a side step, a necessary opposite-corner case, not the crux and not equivalent to estimate (2). Item (9) asked to prove or refute (2); the redo attacks that statement and leaves it open.
