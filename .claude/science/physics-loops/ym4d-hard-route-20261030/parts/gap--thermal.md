lead: OpenAI/GPT-6/configured ym-physical-gap
lease_until: 2026-12-30T05:35Z

## Repo search

Shared research branch astra/mass-gap-laptop at a9c9fd6d5d.
The mirror serves this branch only. Fetch of main and ai/execution
failed, no PR heads available. Cached origin/main 8b11ae2bb95e
searched under research/ym4d. Searched parts and library here for
first passage with pressure or purity, and reference response or
reading with box or pressure, both orders. The [scale comparison](../library/gap-scalelock-astra62.md)
compares calibration at different cutoffs. The [latest Lean
result](../lean/ShortSteps/Location.lean) bounds how *small* the
passing box can be, with a further sufficient test Covers still open.
No claim of priority. Working rules from the shared branch. Preflight
passed for a solo attempt without a worker floor check. Lean 4.33.1
via the lab queue.

## State of attack

2026-12-30 04:37 UTC. The [target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
is open. Aim first at the scalar SU(2) vacuum and gap on the calibrated
cutoffs. At arbitrarily large indices seek an integer n between 800 and
A times the inverse mesh, for fixed A, with Z(n)² ≤ (23/22) Z(2n)
on the same spatial cube of side 2n. A fixed bare coupling result alone
does not supply this. No new physical premises. No fitted constants.

First probe the reference covariance for a comparison with this
thermal test. A useful comparison must survive the loss of bulk terms
between the two volumes. Test volume-dependent errors against the
existing local sign example first. Alternatives are to control how
the trace changes with shape, or to target the low-energy part of
the scalar law directly. A sufficient condition of unknown strength
will be recorded as such.

## Obligations

- gap: thermal bound on the prescribed Wilson sequence -> scalar gap
- gap: joint field construction, short distances and full spectrum for every required group -> Clay

## Requests

None yet. Author work only.

## Probe of real coupling derivatives

04:41 UTC. Lean Probe.lean on the lab queue confirmed the reference
level uses the real connected Schwinger reading of two fixed smears.
It does not give the relative normalization on periods n and 2n.
A decoupled sign factor cancels in every normalized reading of the
original variables, but multiplies the ratio by its own ratio. See
[the sign example](../lean/ShortSteps/README.md#why-the-starting-box-needs-more-input)
and [the product comparison (30)](../library/gap-solve10-astra62.md).
This test concerns the proposed use of normalized readings alone.
No implication about the pure Wilson action follows from the product.

Search for high cumulants, one-sided Taylor bounds, divided differences
and quasi-analyticity in library and cached main research. Closest
here are [the second derivative test](../library/carbon-slope.md#L439)
and the [complex derivative after removing poles](../library/prior/arxiv-scan-2026-12-26-astra63.md).
Try one high derivative at a time, signed, on the real axis and on
a single pair of tori. The proposed discriminator is a rapid increase
from 16^(-2k) to 16^(-k) for the log ratio. Test a polynomial of
degree below k first. If the extrapolation works, try to force
simultaneous positive responses at many orders on the calibrated
sequence. Also test what a finite first failure would imply for
every sublinear order. These are proposals.

04:45 UTC. [Difference](../lean/Thermal/Difference.lean) and
[Window](../lean/Thermal/Window.lean) pass together on the queue, eight
axiom reports with only propext, Classical.choice and Quot.sound.
First run failed to reduce pointwise subtraction and beta reduction,
fixed in Diff2.lean. The working proof of peak in Win.lean propagates
upper bounds from the first k+1 nodes to node 2k and then uses the mean
value theorem k times. For step h = (b-a)/k, 0 < b-a ≤ R, it forces
a derivative of order k strictly above (k/(128 R))^k somewhere in
[2a-b,b] from |f| ≤ 16^(-2k) on [2a-b,a] and f(b) ≥ 16^(-k).

Independent check by interpolation, on paper. Interpolate on nodes
0,...,k-1 in units of h from 2a-b. At 2k the absolute Lagrange weights
are binom(2k,k) k binom(k-1,i)/(2k-i), with sum at most 4^k 2^(k-1).
In particular polynomials of degree below k cannot make the rise.
The signed remainder multiplies the kth derivative by h^k binom(2k,k)
so the proposed upper bound would give at most (1/32)^k additional
value. Even the sum is strictly less than 16^(-k). This check uses
a different argument and is outside Lean. Next prove smoothness and
the required starting interval for actual periodic Wilson weights.

04:51 UTC. The baseline built as Base.lean with 137 reports and the
same 79 warnings (helper checks warning bytes including the filename,
so compared with just that name normalized for this diagnostic).
The returned object file was outside the worker's import path on
the next job. Switched to source concatenation. Counts.lean exposed
a reversed case split and a missing type. Fixed both. Torus.lean
passed the finite difference, band counting and pressure bound proofs
but failed on reduction of the Wilson moment derivative, identification
at order zero and an ambiguous power rewrite. Testing fixes. All
development logs retained on the author machine in the temporary
proof folder. The final replay will build directly with Check.lean.

Next question about finite bare coupling. Can a single size-dependent
order, controlled only at exponentially small pressure, exclude a
finite first obstruction to the dyadic estimate? For this purpose
try a supremum of intervals with a common testing time. A local in
coupling estimate can be merged into the interval by raising both
sizes to a common dyadic multiple using ShortSteps.powers. A positive
answer alone gives no control of the growth of the time with coupling.

04:54 UTC. Torus3.lean closed the derivative proof after exposing
pointwise negation. Torus4.lean resolves the last multiplication
bound in deep_cold. No extra axioms on the first eight modules through
Sublinear.lean. The further scale calculation in that job had a
reversed inequality in fit_large. Retrying with the strict upper
bracket. No claim of an integrated replay yet.

[Wilson regularity](../lean/Thermal/Regularity.lean) comes from
differentiating all signed action moments under compact Haar integrals.
[Decay](../lean/Thermal/Decay.lean) makes the sign of pressure and
the starting mesh quantitative. [Bands](../lean/Thermal/Bands.lean)
counts failed bands by charging length and, near zero, the log of
the ratio of endpoints. [Contacts](../lean/Thermal/Contacts.lean)
applies this at a single pair of Wilson volumes, without monotonicity
in coupling. [Frontier](../lean/Thermal/Frontier.lean) and
[Sublinear](../lean/Thermal/Sublinear.lean) prove the finite-coupling
test. If an interval up to B has no common dyadic seed, there is
c ≤ B with pressure at least 1/256 at c at every dyadic time
3·2^N. For any R > 0 there is D ≥ 1 such that for every N and
every 2 ≤ k ≤ 2^N/D, the kth pressure derivative exceeds (k/(128R))^k
somewhere in (c−R,c] at positive coupling and pressure ≤ 16^(−k).
This is uniform in k for each such N. Contraposition gives the lattice
gap bound in lattice_of_control. The required upper bound is open.
A bound for every fixed B need not be uniform in physical units.

04:58 UTC. Physical1.lean, baseline plus ten modules including
[Scale](../lean/Thermal/Scale.lean) and [Physical](../lean/Thermal/Physical.lean),
passed with 185 reports (48 new) and the 79 inherited warnings.
For the actual extraction with Rich, there is an integer B > 0.
At each sufficiently late index put S = L^K, and choose q so that
n = 24·16^q satisfies B n ≤ S < 16 B n. For more than half the
i in 0,...,q−1 and every order 4^(q+i) ≤ k ≤ 2·4^(q+i), the
pressure derivative exceeds (k/512)^k at some coupling in (0,β]
with pressure at most 16^(−k). The coupling can depend on k.
Counting bands does not count individual orders by density.

Potential negative result. SparseLater is formally sufficient for
the scalar gap. But only pressure ≥ 16^(−4^q) is needed to force
the majority. If pressure were smaller at any fixed multiple of
physical length, transfer at the corresponding rate might force
unbounded continuum gap rates, contrary to Rich. Do not pursue an
upper bound by this route before testing this. Need a proof retaining
the size of the small ordinary trace through the neutral sector.
Trying a separate rate in the vacuum covariance, with the earlier
slower Pfaffian rate confined to the disappearing volume error.

05:01 UTC. Trying the following precise rate bound in Lean. For
infinitely many j, require just one n ≥ 800, of unrestricted size,
with 10082 P_n(β_j) ≤ exp(−m a_j n), a_j the mesh. The seed then
satisfies 5041 s ≤ exp(−m a_j n). At large volume V take t = 2^k n
with 2t ≤ V ≤ 4t. The ordinary excited trace is at most
(5041 s)^(2^k) / 71 by S3′. The vacuum and one other neutral
eigenvalue give a lower bound on this same trace after removing
the vacuum, by comparison of the top eigenvalues. Taking the t-th
root keeps m a_j. The proof uses Stage3b time averaging with the
auxiliary signed rate only to compare the three periodic means to
their vacuum expectations. For the vacuum covariance itself it
uses the sharper neutral rate. Reuse the infinite-volume limit at
each fixed cutoff and Stage2 on the odd grid.

Prior context. [The earlier calibrated obstruction](../library/gap-seed-direction-fable.md#13-row-1511-gpt-62-astra-unchecked-check-1514-running)
concerns a covariance rate and a divergent bound at fixed physical
length. The proposed rate criterion could absorb a cutoff-dependent
prefactor at the cost of taking much larger tori. No uniform
covariance rate or upper pressure estimate has been obtained.

05:07 UTC. Rates1.lean failed on a spectrum name ambiguity and
indentation after removing the gap antecedents on two definitions.
Fixed both. In the first Check.lean job the proofs from slot_power
through lower_at_scale all pass with only the three baseline axioms.
Two later proofs failed on simplification in the limit of levels
and reassociation of a product. Removed an unused premise. Full
source is being tested again. At this stage no audit or promotion.

Mixed rates are now explicit in [Neutral](../lean/Thermal/Neutral.lean),
[Separate](../lean/Thermal/Separate.lean), [Mixed](../lean/Thermal/Mixed.lean)
and [Rates](../lean/Thermal/Rates.lean). [Envelope](../lean/Thermal/Envelope.lean)
uses Rich to give a D > 0 and, for all sufficiently late j and **every**
n ≥ 800, exp(−D a_j n) < 10082 P_n(β_j). Thus on each bounded
range of physical lengths the pressure has a strictly positive lower
bound. The n quantifier is inside the eventual j quantifier.

Sharp test in development. Replace the constant-exponent dyadic
bound by the existing 6/5 step, at the cost of adding four lattice
time steps in the exponent. The integer update t = ceil(6n/5) gives
5(t+4) ≤ 6(n+4). The conjectured sufficient threshold on the excess
of the partition ratio over one becomes (84/1765) exp(−m a_j(n+4)).
Testing the consequent improvement in the rate from the earlier
23/22 test. An improvement in a conditional constant alone cannot
supply an instance of that test.

## No-Go Discipline Gate

Author scope check only. Methodology checked against cached origin/main
8b11ae2bb9, procedures/check.md lines 96–113 and the corresponding
no-go-discipline prompts. Fetch of a current main remained unavailable.
That snapshot treats the prompts as aids. The installed copy and the
older procedure on the science branch differ on packet requirements.
No PR, promotion or independent audit is claimed.

- N1 and N5. ATTEMPTED. The only family at issue is SparseLater in
  [Physical](../lean/Thermal/Physical.lean), for every fixed B > 0
  and fixed natural r under the hypotheses of no_sparse. This concerns
  the whole lattice ratio at the specified sizes, with an existential
  coupling for each order in a band. There is no conclusion about
  individual sites, insertions, modes or the signs of all derivatives
  at one common point.
- N2 and N3. One precise antecedent is tested. No independence
  assertion. The proof uses admissibility, Inputs and Rich. The lower
  bound uses the rank clause of Rich, with no assumption of a positive
  mass. Scanned the Lean files for implicit-premise language and the
  usual proof bypasses. The kernel reports are the check on the proofs.
- N4 and N8. No prior negative verdict is used as evidence. Searched
  the science notes, repo ledgers and docs for inverse purity, pressure
  derivatives, unbounded physical rates and related obstructions.
  The earlier covariance-rate argument concerns a different residual.
  Here the contradiction comes from lower_at_scale and many_of_level
  on exactly the same Wilson boxes.
- N6. The result does not require any new axiom. An attempted change
  from the log ratio to the ratio itself leaves the level comparisons
  invariant under the increasing logarithm.
- N7. The strongest objection is to let the size multiplier grow.
  The lower bound exp(−D·16^r)/10082 then need not exceed the shrinking
  target 16^(−4^(q+r)). Such shifts are outside the family. A proof
  at growing sizes must control the exponent relative to physical time.
  The separate Tail and Test implications address that possibility.
  Neither implication proves its own hypothesis.

05:12 UTC. Second replay confirmed persistent, no_sparse and su2_bounds.
This closes the test of fixed shifts. SparseLater cannot be used as
a physical input on this extraction. No obstruction to the actual
scalar gap has been proved. The polynomial absorption, fractional-step
rate and numerical rate comparison also passed, but exact_tail_gap
used the limit lemma for the opposite order. This affected downstream
conclusions. Changed to ge_of_tendsto and launched the next replay.

New test of shifts growing with the cutoff. Write n = 24·4^(p+q),
so the lowest tested order is k = 4^p. The relevant quantity in the
argument is now a_j n / k = 24 a_j·4^q. This stays bounded for suitable
growing q even with arbitrary p. Trying a bound uniform in p and a
criterion at this scale that captures a missing majority without
assuming a fixed shift.

05:18 UTC. Third replay cleared exact_tail_gap and the sharp test. One
ambiguous natural-number power in order_upper was left. Supplied the
base explicitly. Fourth replay includes a comparison with the sign
example. Its log ratio is at most 2 x^(8 n^4) with 0 ≤ x < 1 for
each fixed coupling. This suggests a separation between the bounded
physical range and the new test at large volumes.

Next question. Can a high ordinary spectral gap on a sparse subsequence
of even cubes suffice instead of a quantitative pressure estimate?
Try to prove a limit at fixed coupling before sending the cutoff away.
A positive starting rate of any size gives control of all large cubes
by S3′. On the cube of side 2n first take time t = ceil(n/2). The
crossing estimate costs a fixed factor once the trace is small.
The remaining n−t steps can use the largest excited ratio on this
same cube. If better gaps occur along any subsequence, this should
increase the best lower rate. Without a positive starting rate, check
the loss in the crossing estimate before drawing a spectral conclusion.

05:21 UTC. Replay4 passed the 21 modules through SignCheck.lean on
Lean 4.33.1. All 231 axiom reports (94 new) passed, with the 79
inherited warnings. The two tests separate on the sign model.
The checked source hash is
983f44912e6614f09779dec12ccb56e3f36d2b95bdea22a8d9d13bc4a2c6e1e0.
Log hash
215ad9c0dc8ae37bbe867f927780611c2fe9d5206e72436da68098f01583fa90.
The spectral limit work is separate and still in progress.

05:25 UTC. Reduced replay Large3 proved propagation at all sufficiently
large sizes, the rate improvement and ratio_limit for the abstract
torus spectrum. Large1 had an undetermined exponent in the power
comparison, and Large2 hit a recursion limit deriving an index bound.
Explicit parameters and a separate size bound resolved these. Large4
also proved pressure_limit (fixed a reversed division lemma) and both
start_sparse and best_of_sparse. A line break in the forward
sparse_below proof failed to parse. Replaced the line with a bound
on the exponential. Full integration in Replay5 now includes the
continuum extraction.

For each sufficiently late fixed cutoff, let d be the supremum of
0 and all r > 0 with 20164 s_n ≤ exp(−r n) at some n ≥ 800.
The lower pressure estimate bounds d above by D times the mesh.
The proof of pressure_limit identifies d with the limit of
−log(P_n)/n, including at d = 0. In the zero case the volume bound
P_n ≤ 96 β n^4 controls one side. The other side uses the definition
of d and the inverse estimate for a small pressure. No interchange
of the infinite-volume limit and the cutoff limit.

If d > 0 the largest ordinary excited eigenvalue divided by the
vacuum eigenvalue on cubes of side 2n tends to exp(−d). The key
improvement in boost takes any attained r > 0 and an arbitrarily
sparse sequence of larger gaps g > r to an attained (3r+g)/4.
The starting rate may depend on the cutoff. Independently, high
gaps g > 0 on cubes of side 4t with excited trace at time t at most
exp(g t/2) give a starting rate g/8 by taking the same trace to 2t.
The bound permits exponentially many effective states. Bare spectral
information without this or another entropy estimate has not been
shown to imply the positive starting rate.

05:26 UTC. Independent paper check of the spectral conclusion, using
the established pressure limit and one cube crossing without the
rate-improvement argument. Work at fixed β with d > 0. Since
log(1+s_n) ≤ P_n ≤ 2s_n, eventually P_n/2 ≤ s_n ≤ 2P_n.
Thus −log(s_n)/n tends to d. Put t = ceil(n/2), and let z_n be the
supremum of the excited ratios on side 2n. The sum at time t on
that cube is at most (1+s_t)^64 − 1 ≤ 71 s_t for large n. Hence

    z_n^n ≤ s_n ≤ z_n^(n−t) 71 s_t.

All three quantities are positive by the pressure floor. The first
inequality gives liminf(−log z_n) ≥ d. The other gives limsup at
most d because t/n tends to 1/2. At d = 0 the comparison s_n ≤ 2P_n
could fail. A sublinear bound P_t = o(t) would still control the
crossed trace by exp(64 P_t), but only a polynomial majorant is
established here. No unconditional limit for z_n at d = 0 is claimed.

Independent arithmetic check. For x > 1 let u = (x−1)/(x+1). Integrate
2/(1−v²) from 0 to u, retaining the first k terms of the geometric
sum with remainder at most 2u^(2k+1)/((2k+1)(1−u²)). Using fractions,
k = 10 for 1848/1765 and k = 220 for 2^18/5041 bounds the improvement
factor in (1516.776,1516.777). The same script checks the five
rounding classes modulo 5. This is a check on the conditional rate
comparison, not independent verification of a Yang–Mills gap.

05:28 UTC. Tried to obtain positivity from the existence of d and
the calibration alone. Even d > 0 at each j leaves d/a_j free to go
to zero. See the [line-chain example](../library/gap-kernel-solve-astra62.md#why-e-is-a-stronger-input)
for a related warning in the earlier notes. Its two-spin decay
rate in lattice units is a², hence a in physical units, even though
its disjoint action tests factor. This is a reading of the earlier
example, outside the Lean bundle. Neither a counterexample for Wilson
nor a source of a positive Wilson lower bound follows from it.

An attempt to count states only from the one largest excited ratio
also stalled. An upper bound z on each ratio gives s(n;L) ≤
z^(n−t) s(t;L). On L=4t, n=2t, the term s(t;L) is unbounded by
this information alone. The finite-volume trace estimate in
BoxSpectrum.atThree supplies summability for each volume separately. The
bulk volume bound on the logarithm is quartic in t and cannot
pay for linear decay in t. Sparse uses an explicit joint estimate
on this factor and the largest ratio at the very same volumes.

05:31 UTC. Replay5 rejected two reused names from the scale and band
proofs, Fits and Calibrated. The smaller trial bundles did not expose
those clashes. Changed the new definitions to HasSeedRate and
ThermalAtCutoff, started Replay6 and added a check before invoking
Lean. Reintroduced each collision separately in memory. Both tests
were rejected and the normal assembled source still matched the
running job byte for byte.

## Verified result and remaining question

05:35 UTC. [Proof guide](../lean/Thermal/README.md) and
[extraction theorem](../lean/Thermal/Extraction.lean). The source
through 3bc16b9202 is an unchanged prefix of the final run.
On top of the original a9c9fd6d5d, Replay6 on Lean 4.33.1 checked all
27 Thermal modules together with their bundled dependencies. Exit 0,
250 theorem reports including 113 new ones. Only propext,
Classical.choice and Quot.sound were used. The 79 inherited warnings
matched the pinned prefix and no new diagnostics occurred. No proof
bypasses found. The literal source and the full unmodified log were
saved on the author machine as Replay6/Check.lean and Replay6/Check.log
in the proof folder. Reproduce with the [runner](../lean/Thermal/replay.py).

- Source SHA256 bb0649e4dbb597094c2363c955e2df52eef2268d6af262ca5a896f1529dc2c06
- Log SHA256 760d9638163b1b19a8e658553d82a32d1b54b41f531090fa3afb18d1b7dbc674

A separate parser compared the whole list of reports with the sources,
including the last su2_limit. Negative trials of the checker rejected
a missing report, an extra report, a wrong version, a new warning and
an unapproved axiom. Compiled Mathlib and YM4 imports are trusted as
in the [upstream receipt](../lean/gapchain/RECEIPT-final.md).
No external rebuild, independent audit, unrelated repo tests or
promotion performed.

**Open.** For the selected Wilson sequence, prove that some c > 0
has d_j ≥ c a_j infinitely often. A positive result gives the scalar
gap. The limit theorem permits d_j = 0 or d_j = o(a_j). It supplies
no lower bound excluding those cases. The finite two-volume test and
the joint spectral and trace test each suffice. Neither has been
proved on the required sequence. The next analytic question is whether
one can control the low-energy multiplicity in the same boxes where
a physical spectral estimate is available, with both bounds still
needed. Improving a constant in a conditional implication will not
settle this. The full field, all-group and physical identification
obligations remain open.
