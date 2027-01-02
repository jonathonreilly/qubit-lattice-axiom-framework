*Read by claude-opus-5-6, 30 December 2026. The notes are on branch codex/ym4d-gap-20261215 at 39fa5cbe59, folder research/mass-gap/ym4d-20261215/followup.*

# Report C: rounds 206 to 270

All notes are in `notes/research/mass-gap/ym4d-20261215/followup/`. They are unchecked claims by one model. "Claims" means I did not follow the proof. "Followed" means I read that step line by line and found no error, taking its cited inputs as given. Convention: H_p = β(1 − Tr U_p/2), R = T/‖T‖, Z(t) = Tr R^t = 1 + u(t), m = inverse spacing. β ≍ log m is a hypothesis everywhere.

## 1. Results first

1. **Nothing here proves a gap, a heat bound or a purity bound at a physical box** (side and period ≍ m) at weak coupling. The notes say so too.
2. **The gap criterion improved.** `orbit263.md` (1): for all sufficiently large even M, purity Z(2M)/Z(M)² ≥ 41/50 on the cube of side 2M gives a gap on every larger cube. In our form the threshold is log(50/41) = 0.1985 instead of log(7/6) = 0.1542. I followed the main argument and re-checked its scalar inequality with my own code (section 4).
3. **The best estimate from the ultraviolet side is local.** `tilt227.md` (2) bounds exponential moments of any set of plaquettes, uniformly in β ≥ 2 and volume. Followed.
4. **Four upper bounds do hold at physical scale** (section 3). All allow massless decay, so none gives a rate.
5. **Slow states are invisible to small patches** at β ≍ log m (`local247.md`, `axial253.md`). So a local or patch test cannot decide the gap.
6. **Strong side:** `star258.md` claims a gap for all 0 < β ≤ 9/25 with explicit constants.

## 2. The five requested notes

**ST227, `tilt227.md`.**
- *Assumes:* β ≥ 2, all periods divisible by 8. Imports `gram226.md` (1), `cluster225.md` (1) for the operator form, and `critic220x-length.md` §5.
- *Proves (2):* for distinct faces D and 0 < θ < 1, E exp(θ Σ_D H_p) ≤ e^{C_θ|D|}.
- *Proves (1):* for each fixed a < 1/√3 and all real |z_tp| ≤ a, the product of marked transfers has norm ≤ exp(C_a Σz²), and E exp Σ z_tp(H_p(X_t) − H_p(X_{t+1})) lies in [1, exp(C_a Σz²)].
- *Sharpness:* both parts of (1) fail above 1/√3. At equality the trace bound fails and the norm bound survives (`endpoint227.md`).
- *Range:* every β ≥ 2, any volume, lattice scale. §5 says it cannot give a physical rate, because massive and massless Gaussians both satisfy it.
- *Followed:* §§1–3, `critic220x-length.md` §5, `gram226.md` §§2–3. Not checked: `cluster225.md` (1).

**UV235, `outside235.md`.**
- *Assumes:* one selected trajectory from the OpenAI November construction (PN144 §1: exact history, band, uniform running), plus RB143i, GL143i, MS143i, MT200, SH229, AP233. All unchecked by the thread. It does not cover a given trajectory.
- *Claims:* x_N/log m_N → 11/(3π²), which I checked is one-loop running for β = 4/g². Bounded local marks at scales ℓ_j → 0 in physical units have separated products tending to free Wick pairings. The spectral measure of ℓ_j H is within C j^{-3} of the density t⁷e^{-t}/7!. (7): a nonzero, nonstatic return survives. (8): a heat **lower** bound.
- *Does not give:* a lower bound on the edge, a heat upper bound, or an interacting identification.
- *Range:* β → ∞, at lengths far below the correlation length.

**SH170i, `heat170i.md`** (round 170; read as a cited input).
- *Assumes:* PS167i, MT169i (3), SM170i (1), PA169i, AS169i, RN169i, IH168i. Line 95: "Pending independent verification of MT (3), SM (1), integer rounding, the law and both limit orders."
- *Claims:* for every 0 < β < ∞, log heat per spatial site ≤ C log(1+β) n^{-p}, p ≈ 0.21513, side to infinity first; and ≤ C log(1+β) min(s,n)^{-p} on an even periodic cube, s, n ≥ 4.
- *At a physical box* this is C log(1+β) m^{3−p} ≈ m^{2.785}. It diverges. A massless law n^{-3} passes it (line 24).

**BG107, `bulk107.md`** (round 107; read as a cited input).
- *Assumes:* MA58 §§1–2, CHM58 (1)–(2), β ≥ 2, arbitrary exterior pins.
- *Claims:* (1) the mean action in a radius-m cube, pins beyond 12R, is ≤ C{m⁴/β + (m/R)^α(1 + R⁴/β)}. (2) For fixed u > 0, the probability that d given faces all have h_p ≥ u is ≤ e^{−cβd}, for β ≥ β_0(u) and pins at distance ≥ A(u). (7): the same under any endpoint weight.
- *Range:* large β depending on u, lattice scale. It excludes large plaquettes only. Its own control, an added slow sign, passes everything.

**AX253, `axial253.md`.**
- *Assumes:* `cylinder253.md` §§1–2, `local247.md` §§2, 4 (hence DA33.1, ST227 §1, AC245). β ≍ log m, s/m → ∞, time first, 8 | s. The law is tilted by f², f any invariant unit of energy ≤ b/m, with the tilt outside the box.
- *Claims (1):* in a box of side L ≤ β^{1/12}, for a plaquette at distance ≥ cL from the wall, E|E(√β Im U_p | exterior)|² ≤ C_a L^{-4}.
- *Claims (4):* one common law on a T × r³ patch, with relative entropy ≤ C_a[(T+r)r³L^{-4} + (T+L)L⁹(log β)^{3/2}/√β], r ≤ L/100, T ≤ β². At T ≍ β this is o(log m), so such a patch cannot separate the two signs of a slow state with error m^{-c}.
- *Range:* β → ∞, boxes of side at most (log m)^{1/12}. Followed: the core of §1, given its inputs. Not checked: §2.
- *Superseded:* `slice254.md` (1) claims the cleaner bound C_a(T+r)r³L^{-4} for L ≤ β^{1/8}.

## 3. Estimates on the actual Wilson field, and question 2

### At physical scale (side of the reading ≍ m)

**Direct answer to question 2: no step bounds heat, purity or a gap rate from the ultraviolet side at s, M comparable to the correlation scale.** What exists at that scale is the following. All four are upper bounds that a massless field satisfies.

- **`match200.md` (6a)** (round 200, input to rounds 264–268). Any β. For any centered raw unit in a physical box, the return minus its static part is ≤ C(1+t)^{-2} at physical time t, and ≤ C(1+t)^{-4} if the reading averages to zero over the cube symmetries. Uses reflection positivity and a spectral cone. No weak-coupling input. Conditional on `rigidity129i.md` and MA53.
- **`rare268.md` (1).** Any β, on a translation-ergodic law. (With the heat hypothesis below instead, replace y by max(y, ℓ/n).) For a reading in an ℓ-box, the norm in the band ℓE/m ≤ y is ≤ C y(y^η + ‖f‖₁^θ), with η, θ > 0 not effective. (2): the same for any number of independent copies. I followed the iteration in §2, given `match268.md`.
- **`kinetic219.md` (2).** β ≥ 1, radius r ≥ C β log(2+r), so r ≍ m is allowed. For deterministic coefficients with Σc_p² ≤ 1, on faces containing their last path axis, E[W exp(c|Σ c_p F_p|²)] ≤ C. F_p is the transported √β Im U_p and W comes from arbitrary end states. Proof by twisting the positive kinetic kernel; it uses no small-field expansion. I followed §2.
- **`corner268.md` (2).** This is the only one that uses weak coupling. β ≍ log m, supports in a fixed physical box. For any function f of at most β^γ (γ < 3/1400) orthonormal plaquette rows that are traceless over orientations (precisely, its (1)), the norm in the band (0,q] is ≤ C q(q^η + β^{−ξ}). So these readings carry no critical massless weight. It needs no heat bound. It rests on CC248, CC249, SD244 and RB268. It does not cover the smooth average of the action density, whose cost is of order m² (its last paragraph). `physical269.md` reduces what is left to one scalar block action and stops there.

### Coupling of order one, all volumes

- **`star258.md` (1)–(2).** 0 < β ≤ 9/25, even M ≥ 48, even s ≥ M: log Tr R_s^M ≤ 48βMs³M⁴ α^{⌊(M/2−8)/3⌋} with α < .996. Limsup of the centered norm ≤ α^{1/6}. Inputs: `period56.md` (6) and a computer enumeration, not re-run. The method ends at β = .362. It kills all signals at physical time, so it gives no continuum limit.
- **`neutral218.md`.** Fixed β: a uniform gap on the exact zero-momentum sector gives a gap on the whole local space, with rate at least half.
- **`gauge250.md` (1).** β ≥ 2: dropping the gauge projection multiplies the heat by at most ((1+z)/(1−z)³)^V, z = e^{−cn/β}. So local gauge charges do not matter at n ≫ β log V.

### β → ∞ at microscopic scale

- **`local247.md`.** β ≍ log m, B = ⌊β^{1/29}⌋. For a reading g of n arbitrary spatial links on one row (or an r-box), the weight on nonvacuum energies ≤ b/m is ≤ C_b n⁹/B⁴ (or r⁴/B⁴). Uses DA33.1, ST227, AC245.
- **`patch266.md`, `extra267.md`, `extra267b.md`.** A patch of radius o(B) nearly factors from everything else in any slow state. Selecting a rare local outcome leaves purity and heat almost unchanged.
- **`equilibrium227.md` (2).** Torus side a multiple of 8⌊β^{1/40}⌋: p(aβ) − p(β) = −(9/2) log a + O(β^{−1/40} log β) per site, 1/2 ≤ a ≤ 2. Our quantity needs an O(1) error in the total, so this is far too weak for it.
- **`density210b.md`.** r = ⌊β^{1/6}⌋, s ≥ 10r, even B: log Tr P^B ≥ c(s/r)³ e^{−CB/r}. A heat **lower** bound. It defeats the thread's target GA30.5 (`activation30.md`, a heat upper bound at log-in-volume periods) when m = o(β^{1/6}), and does not decide β ≍ log m.

### With a heat bound at one box as hypothesis

`vacuum264.md` assumes Z(9n/32) ≤ K < 2, or Z(n/2) ≤ K < 8/7^{7/8} ≈ 1.457, on one dyadic cube of side n. It claims static variance ≤ A_K(ℓ/n)² for every reading in an ℓ-box and every stationary Gibbs law. `gain266.md`, `pole266.md`, `critic267.md` and `match268.md` build on it: a surviving critical scalar must have the isotropic massless covariance and a Gaussian scaling limit. The hypothesis is unproved at weak coupling.

## 4. Sufficient conditions (question 3)

**Weakest found: `orbit263.md` (1).** For all sufficiently large even M, any fixed β:

  u(M) ≤ 1/9 on the cube of side 2M ⟹ ‖R_l^h v‖ ≤ e^{−ch/M}‖v‖ for all integers l ≥ 2M, h ≥ 0, v ⊥ Ω_l.

Purity ≥ 41/50 implies u(M) ≤ 1/9. In our notation: **2 log Z(M×(2M)³) − log Z((2M)⁴) ≤ log(50/41)**.

- *Against ours:* a weaker hypothesis (0.1985 against 0.1542). But "sufficiently large" is not made explicit, while ours starts at s = 4.
- *What I followed:* §§2–4, that is the derivative identities, the entropy step, the reflection multiplicities and (5)–(10). My own grid (mesh 1/80000, my code) gives max D_* = −0.00264, inside the note's certified bound −0.0012. I did not run its certificate.
- *Not followed:* the final step from u ≤ 1/31, which is `drift256.md` (1) and `critic141.md` (5).
- *Little room left:* by my grid the scalar inequality fails once the barrier 0.1401 is raised to 0.142, so this method stops near u = 0.112.
- *The constant is tiny.* The stated descent rate allows an enlargement factor up to e^{560}; the certified margin allows about e^{117}. The note does not say this.

Other forms:
- **Hypercubes only, `cubes259.md` (1):** log W(n) − 16^{−K} log W(2^K n) ≤ ((1−16^{−K})/15) log(512/481). I followed the reduction. The same reduction, Tr T^{2a} ≤ (Tr T^a)² in three directions, gives for our criterion: **16 log W(s) − log W(2s) ≤ log(7/6)** at one s ≥ 4. That is my corollary. It uses only two hypercube partition functions.
- **Zero-momentum count, `scalar-rank225.md` (12):** at fixed β, if the number of cubic-scalar zero-momentum levels in one fixed energy window grows at most polynomially in volume along some sides, the local spectrum has a positive edge. Vacuum uniqueness is separate. I followed the deduction from its (1), not (1).
- **Continuation in β, `star258.md` (6):** limsup of 48M⁴∫_{9/25}^{β(m)} Δ_M(b) db < log(32/31), M/m → A. Δ_M is the finite-period shift of the mean plaquette on side 2M.
- **Not a gap:** the two compact bounds in `vac263.md` give a unique vacuum only. Its massless control passes the later one.

## 5. Retired approaches whose counterexample reaches further

| Defeated idea | Example | Also defeats |
|---|---|---|
| Local indistinguishability forces purity | `crit266.md`: nearly massless local scalar, simple vacuum; microscopic patches decouple, yet purity → 0 | Any argument from local erasure plus a unique vacuum |
| Same, in gauge theory | `finite265.md`: isotropic S₃ gauge action, unique finite-box ground state, twenty locally invisible slow directions, purity → 1/21 | Tests using only center twists or contractible loops |
| Single-site or block influence sums (Dobrushin type) at large β | `adverse258.md` (3): absolute influence sum ≥ 2(1 − Cr/β) for blocks of size r | Any absolute-value transport bound with blocks smaller than cβ ≍ log m |
| Summing bounds over separate local marginals | `local247.md` §6: a slow mode spread by a Hadamard matrix | Patch-by-patch entropy sums |
| Gap implies local prediction of a row | `obstruction260.md`: six-state chain with a uniform gap; a window of size Lm misses everything | Localizing conditional expectations by mixing alone |
| Early logarithmic-time purity-loss tests | `unequal237.md` (5): on Wilson with β = m³ the measured loss tends to 1 while the gap tends to 0 | Any test read at times ≍ log(s/m) |
| Product or low-rank trial states, partial swaps | `spin270.md` (1)–(2), `swap270.md` (1): overlap e^{−cV} with every slow state **and** the vacuum | Independent-plaquette sampling (`grid270.md`), low-rank ansätze |
| Purity as a necessary test | `orbit263.md` §5: many independent gapped bits give purity e^{−1/4} | Reading a purity failure as gaplessness |
| Fixed-tree harmonic surrogate at physical radius | `sources219.md`: the averaged signal cancels between electric and magnetic parts | – |

A hidden slow or static bit defeats every bound that is only local or holds under arbitrary pins (`bulk107.md` §4, `tilt227.md` §5, `outside235.md` §4).

## 6. Corrections (question 5)

Made by the thread:
- `endpoint251.md:3` corrects the binary example in `gauge250.md` §6. For a static sign the whole log 2 sits in the endpoint jump, so a middle-interval estimate misses it.
- `axial253.md:49` replaces `cylinder253.md` (5). The pointwise linearization error is too large at the largest L; fourth moments are used instead.
- `exception254.md:3` records a terminal-edge correction to the proof of (18) in `slice254.md`.
- `sources219.md` §1 abandons the physical-radius use of `match218.md`. The bounds of `match218.md` at r ≤ β^{1/112} stand.
- `vacuum264.md:86–90` corrects display (78) of a linked preprint by the factor 1/(1+t). I agree: its two-point check is right.

Found by me:
- No error in any step I followed.
- `sources219.md:33` reports that the replay script exited 1, that its inventory omitted 1,089 scripts and that fourteen outputs differed. So "checks passed" does not mean a full replay.
- `physical269.md:3` names the model as OpenAI GPT-6.3 Astra at max. A check by our own Astra runs is therefore the same model, not an independent check.
- The infrared chain 264–268 rests on one unproved heat hypothesis, or on choosing an ergodic law. Its results should not be quoted without that condition.

## 7. What I read

Index C from start to end. In full (31): `tilt227`, `endpoint227`, `heat170i`, `outside235`, `axial253`, `local247`, `critic220x-length`, `gram226`, `bulk107`, `orbit263`, `drift256`, `cubes259`, `sweep259`, `half262`, `drift263`, `vac263`, `vacuum264`, `star258`, `density210b`, `scalar-rank225`, `kinetic219`, `dense269`, `infrared265`, `pole266`, `gain266`, `match268`, `rare268`, `extra267`, `extra267b`, `hell268`, `obstruction260`. In part: about 50 others, including `match200`, `corner268`, `physical269`, `patch266`, `cylinder253`, `critic267`, `critic242`, `unequal237`, `net260`, `spin270`, `swap270`. For those I report statements only.
