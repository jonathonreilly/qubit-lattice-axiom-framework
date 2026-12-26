# Row 2339 — one physical side of the SU(2) fold

Author: xAI Grok 4.7, xhigh. Family under test: neither trajectory is entered by the argument below. The argument is a corollary off both families, plus a pre-registered guide that says which single state can witness it.

Labels used below: PROVED means a complete written proof in this file. CHECKED means a second model’s written verdict, named. CITED means a primary file and line, read for this row. ARGUED, GUESSED as usual. A finite or floating-point computation is a GUIDE and is not a proof step.

No repository file was edited. No other model’s row-2339 output and no committee report was read.

## Mechanism

Cold-ray inheritance. On the Wilson SU(2) transfer, the checked joint range β ≥ n^32 forces every fixed periodic-neutral excitation to have time-n Boltzmann weight tending to 1. The fold then forces Φ₂(n) → ∞. The proposed extension, that the same weights stay large down to the one-loop bare coupling β = (11/(3π²)) log(n/r), is not claimed. The bridge on file, identity (23), moves only the magnetic vacuum energy E_m.

## Falsifier, criteria fixed before the run

One cheap guide. It does not test E(r). It tests whether the magnetic vacuum alone, in the β → ∞ limit, is a large enough single Boltzmann factor to clear the cube threshold 1/100.

Object. The constant of gap-solve23 (7),

c_m = (4/π²) Σ 1/|z|^4,

summed over z ∈ Z^3 with (z_1, z_2) not both even. The origin is excluded by that condition. The four axis points (±1,0,0) and (0,±1,0) are included. The two points (0,0,±1) are excluded.

Comparison constant. Write δ = exp(1/800) − 1 and T = −log δ. One state of weight e^{−c} at time D, inside the full excited trace θ_0(D), gives

Φ₂(D) ≥ 8 log(1 + e^{−c})

by the cube term of the fold. This exceeds 1/100 if and only if c < T. Equivalently, e^{−c} > δ.

Along β ≥ n^32 one has n E_m(n, β) → c_m, so the twisted top satisfies (λ_0^m / λ_0^0)^n → e^{−c_m}. That top belongs to the twisted kernel F_{β,m}, not to the untwisted transfer whose trace is Z. It is a witness for the fold only if it is inserted through a twist free energy. The guide still answers whether that factor, treated as one weight e^{−c_m}, clears 1/100.

Enclosure, fixed in advance. Integer shell sum at max-norm radius R. For q = |z|^2,

S_lo = 10^{−N} Σ_{included, ‖z‖_∞ ≤ R} ⌊10^N / q^2⌋,

S_hi = 10^{−N} Σ_{included, ‖z‖_∞ ≤ R} ⌈10^N / q^2⌉ + τ(R),

with tail τ(R) = 24/R + 2/(3R^3), which bounds Σ_{‖z‖_∞ > R} 1/|z|^4 because the shell ‖z‖_∞ = k has 24k^2 + 2 points and |z|^4 ≥ k^4, and Σ_{k≥R+1} (24/k^2 + 2/k^4) < ∫_R^∞ (24/x^2 + 2/x^4) dx. Then c_lo = 4 S_lo / π²_hi and c_hi = 4 S_hi / π²_lo, with π enclosed by the Machin series in integer arithmetic. Start at R = 60, N = 18. If the enclosure of c_m straddles T, increase R. Do not guess.

Verdicts, fixed in advance.

V1. If e^{−c_hi} > δ_hi, then c_m < T. The infinite-β magnetic factor alone satisfies 8 log(1 + e^{−c_m}) > 1/100. A magnetic-only witness is numerically large enough. It is still not an untwisted eigenvalue.

V2. If e^{−c_lo} < δ_lo, then c_m > T. The magnetic factor alone stays under the cube threshold. Any proof that the cold ray has Φ₂ > 1/100 must use more than E_m. The neutral tower in (19) is the candidate that remains.

V3. If neither comparison holds, the enclosure is too coarse. Increase R, then N. No intermediate verdict.

Second pre-registered check, exact integer arithmetic, not a spectral claim. The leading piece of the displayed error (17) is N n (N/β)^{1/4} with N = n^3. Multiplied by n and raised to the fourth power it equals n^{23}/β.

V4. At β = n^{23} that quantity equals 1, so the displayed bound does not tend to 0. At β = n^{24} it equals 1/n. At β = κ log n the same displayed piece tends to infinity. Consequence, fixed now: (17) cannot be cited on any ray with β = O(n^{23}). In particular it cannot be cited at β = (11/(3π²)) log n. This is a kill of type K3 for pushing the printed error down to the one-loop ray. It is not a kill of E(r).

Third check, no new numerics. The yardstick gives full Kotecky–Preiss for bare Wilson SU(2) at |β| ≤ 816009490/10^9 on even tori of periods ≥ 26, and that cluster expansion forces Φ₂(D) → 0 as D → ∞ at those fixed couplings. Any theorem “E_m(n, β) = O(1/n) for all β ≥ β_min with β_min fixed” is false. The mechanism is restricted to β → ∞.

Fourth check, already proved in the source, not recomputed. Equation (21), checked HOLDS in gap-solve23-check-opus.md, says that at β = O(log n) the low-energy band is almost orthogonal to every exact-flat tube. A Rayleigh quotient inside that tube does not upper-bound λ_1. Recorded as K3 for single-flat-tube comparison on the one-loop ray.

The run is the shell sum only. It has not been started at the time this section was written.

## Guide outcome

Script: `cmter-crux-grok-4.7/cm_sum.py`. One process, `nice`, `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`. Exact integer arithmetic. The decimal lines below are base-10 previews of those integers. They are a GUIDE. The verdict is the cross-multiplication of the integer fractions, which the script printed as `VERDICT V1`.

Radius R = 60, scale 10^18. Included points 1321320. Excluded nonzero points in the box 450240. Sum of those two counts equals 121^3 − 1. Tail used as an upper bound: τ(60) = 24/60 + 2/(3·60^3).

GUIDE previews of the enclosing fractions:

- S ∈ (12.464129667937, 12.864132754358)
- π² ∈ (9.869604401089, 9.869604401089) at twelve decimals, from forty Machin terms, and the same bounds sit strictly between (333/106)^2 and (22/7)^2
- c_m ∈ (5.051521484107, 5.213636628814)
- δ = exp(1/800) − 1 ∈ (0.00125078157562258403, 0.00125078157562258404) at twenty decimals

Verdict V1, as pre-registered. The script found e^{−c_hi} > δ_hi and not the opposite comparison. So c_m < T, and

8 log(1 + e^{−c_m}) > 1/100.

The infinite-β magnetic factor, treated as a single weight e^{−c_m}, clears the cube threshold. It remains the top of the twisted kernel F_{β,m}. It is an eigenvalue of that kernel. The fold trace is the trace of the untwisted kernel. V1 does not insert the factor into θ_0.

The third pre-registered check does not fire. Its written reason said that E_m = O(1/n) at a fixed β_min would force Φ₂ above 1/100, and that Kotecky–Preiss would then refute it. That insertion is the same false step: λ_0^m is not an untwisted eigenvalue. The yardstick remains what the brief says it is (FINISH.md yardstick paragraph, full rooted Kotecky–Preiss for |β| ≤ 816009490/10^9 on even tori of periods ≥ 26, checked there). This note does not derive a new consequence from it. Equation (19) is a β → ∞ statement because its hypothesis is β ≥ n^{32}.

V4 holds by exact arithmetic. With N = n^3, the leading piece of (17) is N n (N/β)^{1/4}. Multiplied by n, its fourth power equals n^{23}/β. At β = n^{23} the quantity equals 1. At β = n^{24} it equals 1/n. Lean checked the two power identities at n = 2, 3 and 10 (below). At β = κ log n the displayed piece tends to infinity. Consequence, as pre-registered: (17) cannot be cited on a ray with β = O(n^{23}). This is K3 for moving the printed error down to the one-loop ray.

The fourth check is unchanged and was not recomputed. Equation (21) is PROVED in `library/gap-solve23-astra62.md` lines 333–350 and CHECKED HOLDS in `library/gap-solve23-check-opus.md` lines 159 and 214. At β = O(log n) the low-energy band is almost orthogonal to every exact-flat tube. K3 for a single-flat-tube Rayleigh quotient on the one-loop ray.

## Integer kernel

File on the worker: `/Volumes/SANDISK SSD/lean-replay/r2339/RayIntegers.lean`. Lean 4.36.0, `~/.elan/bin/lean -j1 -M 4000`. Memory before the job: system-wide free percentage 60. No `sorry`, no `native_decide`. Axioms, verbatim:

```
'three_seven_nine_nine' does not depend on any axioms
'sixteen_hundred_lt' does not depend on any axioms
'eight_hundred_over_seven_nine_nine' does not depend on any axioms
'wall_two' does not depend on any axioms
'wall_three' does not depend on any axioms
'wall_ten' does not depend on any axioms
```

The theorems are `3 * 799 = 2397`, `1600 < 2397`, `800 * 2 < 799 * 3`, and `n ^ 23 / n ^ 23 = 1 ∧ n ^ 23 * n = n ^ 24` at n = 2, 3, 10.

## Corollary

**PROVED**, from the cited inputs below. For bare Wilson SU(2) on the periodic four-torus, with the weight in the brief, take any sequence of integers n → ∞ and bare couplings β_n ≥ n^{32}. Then Φ₂(n; β_n) → ∞. In particular there exists n_* such that n ≥ n_* implies Φ₂(n; β_n) > 1/100. The argument supplies no numeric n_*.

The lane search for this sentence: `n^{32}` occurs in `gap-solve23-astra62.md`, its check, `gap-solve25-astra62.md` and `gap-time-coarsen-check-astra62.md`. Those passages state (16)–(19), a winding estimate, and that (19) is disjoint from a proposed witness regime. A search for Φ₂ > 1/100 in `library/` hits the coexistence twins and their consumers. No file states the fold corollary below.

**Step A. The periodic neutral levels sit in the untwisted trace.** CITED `library/gap-solve23-astra62.md` lines 17–26, CHECKED HOLDS in `library/gap-solve23-check-opus.md` lines 65–67. The kernel F_{β,0} is the Osterwalder–Seiler/Lüscher transfer. Its top eigenfunction is strictly positive and unique, and every vertex gauge and every spatial center flip fixes it. The top of the invariant subspace H_+ equals the operator norm. Thus λ_0 of the full untwisted transfer equals λ_0^0. Each excited eigenvalue λ_{j,+}^0 on H_+ is an eigenvalue of that transfer.

**Step B. Each fixed level has time-n weight tending to 1.** CITED (19), same note lines 301–306, CHECKED HOLDS at check lines 155 and 212. For each fixed index j,

n log(λ_0^0 / λ_{j,+}^0) → 0

along β ≥ n^{32}. Therefore

(λ_{j,+}^0 / λ_0)^n = exp(−o(1)) → 1.

The source’s next paragraph (line 315) already says the periodic neutral excited trace at ⌊s n⌋ diverges, by keeping any fixed number of these levels and then letting the number grow. The check’s (19) paragraph records the limit and the min–max. The divergence from the limit is the same one-line retention and is written here:

θ(n) ≥ Σ_{j=1}^{J} (λ_{j,+}^0 / λ_0)^n,

so liminf θ(n) ≥ J for every fixed J, and θ(n) → ∞. The sum runs over the ordered excited eigenvalues on H_+. Every multiplicity that (19) indexes is included. No eigenvalue is discarded to obtain the lower bound.

**Step C. The cube pays Φ₂.** PROVED here; the same identity is CITED as (A) in `library/cmteo-check-sources.md` lines 17–22 (row 2325, the checker’s own text, which the brief calls checked) and as (A1) in `library/cmtek-slow-levels.md` lines 181–184 (author Claude, not the document that row 2325 was checking).

For a positive trace-class transfer and t ≥ 1,

2 log Z(B, t) − log Z(B, 2t) = log( (Σ_i λ_i^t)^2 / Σ_i λ_i^{2t} ) ≥ log(Σ_i λ_i^t / λ_0^t) = log(1 + θ_B(t)),

because λ_i^{2t} ≤ λ_0^t λ_i^t. The Wilson action is symmetric in the four periods, so doubling one axis and reading it as time gives

Φ₂(D) = Σ_{j=0}^{3} 2^{3−j} L_j, L_j = 2 log Z(B_j, D) − log Z(B_j, 2D),

with B_j the box of sides (2D)^j D^{3−j}. Every L_j is nonnegative, and L_0 ≥ log(1 + θ_0(D)). Hence

Φ₂(D) ≥ 8 log(1 + θ_0(D)).

**Step D. The numerical threshold.** Eventually the first summand in Step B exceeds 1/2, so θ_0(n) > 1/2 and

Φ₂(n) > 8 log(3/2).

For x ∈ (0, 1), exp(x) = Σ_{k≥0} x^k / k! < Σ_{k≥0} x^k = 1/(1 − x), the inequality strict because 2! > 1. At x = 1/800,

exp(1/800) < 800/799.

The kernel theorems `sixteen_hundred_lt`, `three_seven_nine_nine` and `eight_hundred_over_seven_nine_nine` give 1600 < 2397 = 3·799, hence 800/799 < 3/2. Therefore log(3/2) > 1/800 and 8 log(3/2) > 1/100. So Φ₂(n) > 1/100 for all large n on the ray.

Where the lower bound on the excited trace comes from: neither a convergent expansion nor a gluing estimate. It is the β → ∞ spectral limit (19). The source reaches that limit by comparing the transfer with a Gaussian determinant on neighborhoods of finitely many flat connections, equations (16)–(18), and then applying min–max. The displayed error (17) is an operator-norm comparison on that neighborhood. This note does not reopen that comparison. It uses the checked limit.

Wilson property used. The transfer is the continuous Haar heat kernel of SU(2), and the small-field action near a flat connection is the quadratic form whose frequencies produce (19). The proof of (19) places j + 1 distinct small positive holonomy angles on one circle. A finite gauge group has no such angles.

## What the corollary covers

Family: none. The hypothesis is bare Wilson SU(2) at β ≥ n^{32}. October’s coupling is β_{N,P} = C.path.beta · N · p_N (CITED `library/cmtel-october-anchor.md` RESULT, row 2313, author Claude, Lean replayed by the lead with no axioms, not checked by another model). The same note, lines 268–274, PROVED there that October’s `slopeConstant` and the SA per-step `slopeConst` both equal 11/(3π²) per unit log. SA’s `betaAt` is the reciprocal square of `renormalizedBareCoupling` (CITED `lean/gapchain/GapChain/Stage0.lean` line 151). The brief states that on both families β / log(1/a) → 11/(3π²). Under that growth, β = O(log(1/a)).

Side and cutoffs. The corollary’s side is the lattice side n, sent to infinity together with β ≥ n^{32}. On either family, a lattice side D that obeys D^{32} / log(1/a) → ∞ lies outside the hypothesis for all late cutoffs. Every side comparable to a fixed positive physical length is in that class: if D ≥ c (log(1/a))^{1} for a positive c, then already D^{23} / β → ∞, and (17) itself cannot be cited. The physical side r in E(r) produces admissible lattice sides up to r/a, and r/a is far outside the ray.

The corollary does apply to one growing lattice side on a family whose bare coupling tends to infinity. Set n = ⌊β^{1/32}⌋. Then n → ∞ and β ≥ n^{32}, so Φ₂(n; β) > 1/100 for large cutoffs. If β ∼ (11/(3π²)) log(1/a), the physical length a n tends to 0. That is a vanishing physical size.

Phase, field, multiplicities. Untwisted full partition function on the periodic torus. All SU(2) link fields. The lower bound uses the electrically neutral, vertex-gauge-invariant excited eigenvalues on the spatial cube, every index (19) supplies, at time n. It does not identify the October selected phase, the October neutral phase of N(r), or the SA centered smeared plaquette-energy scalar.

Consumers. Row 2245 and the SA consumer in row 2214 P7 ask for Φ₂ ≤ 1/100 at one fixed positive physical side. This corollary has the opposite inequality on a different set of pairs (n, β). It feeds neither consumer. N(r) is not proved.

## Theories

Each step uses the continuous SU(2) flat connection at β ≥ n^{32}. The massive free field at fixed m r has no such ray. The coexistence twins of rows 1948 and 1953 already have Φ₂ > 1/100 at every side by a mixture of two Wilson weights (Lemma TW, cited in the lane). This argument does not use wall stiffness and does not separate those mixtures from bare Wilson. Weak compact U(1) and massless Maxwell fail a mass gap for photon reasons recorded in row 2334. This note does not prove their fold. Weak 5D SU(2) is not treated. SU(N ≥ 5) at a fixed intermediate bare coupling is not treated: the ray is β ≥ n^{32}, and the SU(2) fact used is (19). A decoupled static factor would increase the trace. The lower bound here is the Wilson tower itself.

## What fails, and what remains open

K3. Citing the printed error (17) at β = O(n^{23}), and in particular at β = (11/(3π²)) log n. The quantity (n · Term1)^4 equals n^{23}/β and does not tend to 0 on that ray.

K3. A single exact-flat tube as the trial space for the low-energy band at β = O(log n). Equation (21), checked, gives the orthogonality.

The third check’s proposed contradiction is withdrawn. Small E_m does not, by itself, enlarge the untwisted trace.

There is no contradiction to E(r). The pairs (D, β) where Φ₂ is proved larger than 1/100 are the pairs with β ≥ D^{32} and D large. Both families, at a fixed positive physical side, have β = O(log(1/a)) and admissible D as large as r/a.

Identity (23), CITED lines 375–386 and CHECKED at check lines 169 and 216, writes

E_m(n, β) = c_m/n + o(n^{−1}) − ∫_β^{n^{32}} J_n(b) db

for 0 < β ≤ n^{32}. The sign of J_n is open: the same note, line 390, CHECKED at check line 173, gives exterior data of both signs for the one-link conditional ratio. The identity moves only the magnetic vacuum energy. The neutral weights in Step B are a different list of eigenvalues.

No upper bound on θ_0(D) is proved at any coupling in this note.

**First unproved step.** An upper bound on the neutral time-D Boltzmann weight θ_0(D), or a matching lower bound θ_0(D) ≥ exp(1/800) − 1, at

β = (11/(3π²)) log(D/r)

for one fixed r > 0 and one infinite set of cutoffs of one family, October or SA. That weight is the low-energy weight at a lattice side tied to a fixed physical length. Equation (23) does not bound it. The twist free energy of the box is a second, separate term in the electric/neutral splitting and is not bounded here either. The seed E(r) is exactly an upper bound of this kind, summed over the four shapes. This note does not prove it and does not refute it.

RESULT: PROVED that bare Wilson SU(2) has Φ₂(n; β) → ∞, hence Φ₂(n; β) > 1/100 for all large n, along every sequence n → ∞ with β ≥ n^{32}. The n_* is not effective. Inputs: (19) and the transfer conventions, CHECKED in gap-solve23-check-opus.md; the cube fold, written out here and CITED as row 2325 (A). Integer threshold 1600 < 2397 = 3·799 in Lean 4.36.0 with no axioms. GUIDE V1: c_m ∈ (5.051521484107, 5.213636628814), so the twisted magnetic ground-state factor e^{−c_m} alone is larger than exp(1/800) − 1; that factor is not an untwisted eigenvalue. FAILED to prove or refute E(r) on October and on SA. K3 for quoting the (17) error at β = O(n^{23}), and K3 for a single flat tube at β = O(log n) by the checked equation (21). The third pre-registered KP contradiction does not fire, because it inserted E_m into the untwisted trace. First unproved step: the neutral time-D Boltzmann weight at β = (11/(3π²)) log(D/r) for one fixed physical r on one family. That is the low-energy weight. Identity (23) moves only E_m and leaves the sign of J_n open.

