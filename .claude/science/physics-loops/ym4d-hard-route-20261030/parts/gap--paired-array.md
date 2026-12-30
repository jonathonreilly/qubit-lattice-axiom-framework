lead: OpenAI/GPT-6/configured ym-wilson-1229
lease_until: 2026-12-30T13:52Z

## Repo search

Started 2026-12-30 01:49 UTC at 17065454c648bd12a821b4cc6b8a06938d2bfece
on astra/mass-gap-laptop, the only branch served by this origin. The
shared checkout is behind. Use physics-loop/ym-wilson-1229 in a separate
sparse worktree. Procedure from the same revision. No live main,
ai/execution or PR refs. No claim of priority. Preflight allowed the
work and a push dry run. No separate worker, model-floor test or
numerical job. Memory cap unavailable. Worktree lock held.

Searched the pack and cached main 8b11ae2bb95e (research/mass-gap
and docs) for spatial summability, Riesz sequences, off-diagonal
sums, Schur products, tensor squares and grids. The closest result is
[SpatialRank](../lean/SpatialRank/Slow.lean), which allows a discarded
subspace depending on the phase and array. [Momentum](../lean/Momentum/README.md)
uses one spatial axis. [Phase](../lean/Phase/README.md) takes products
at recursively chosen locations. The search found no matching bound
for the whole cubic array.

## State of attack

The [target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
remains open. Work first on the physical decay rate for the calibrated
SU(2) scalar sector. Use only the mathematical hypotheses in Lean.
No use of the framework axioms (Lattice, Qubit, Admissibility, Record)
or registered scale, kinetic or realized-state primitives. No fitted
decay rate, unique-phase assumption or pressure input.

## Obligations

- Lean verified the full coefficient bound for paired tests. Seek it for one copy at the original rate.
- gap: Control transmission by the Wilson action in physical units.
- gap: Full fields, short-distance identification, reconstruction and positive finite mass in the same vacuum for each required group.

## Work log

01:52 UTC. The Lean runner reports 4.33.1, commit 819816b2e0a3.
First test the following construction. Take two copies of the same
probe at large relative separation. At fixed grid size the limiting
matrix entries multiply. Squaring inverse-square clustering should
give summable rows in three dimensions. The separation may depend on
the grid. Check that the vacuum term is removed, and keep a strict
inequality for all coefficients and phases through the return to
finite separation and then to the Wilson tori. Compare this with
deriving summability by differentiating the spatial cluster estimate,
and with bounding the transmission through the exterior of Wilson
boxes. A criterion equivalent to a positive gap would leave the
dynamical question open.

01:54 UTC. First push 5ab73bc760. Started the combined SpatialRank
dependency build, input SHA-256
0deceb9eab3a0b9d452722f995658b4adf65b00cbc11af94ac415af8337956a2.
In Square.lean put d(k) = ‖T(k)(I−T(2))[X]‖². If d(1) > r d(0)
throughout the phase space then f(k) = d(k+1)² − r² d(k)² stays
positive. It becomes arbitrarily small. Its second difference must
be positive somewhere, as otherwise −f is convex and bounded above.
The scaled slope of the second difference of d² is monotone by
taking the separated product limit in each phase. Compactness should
give one age and positive margin across phases. This incurs r² in
place of r, sufficient for testing whether the optimal factor is 1.

01:56 UTC. Rows.lean and Products.lean written for the spatial estimate.
I use the second factor's time difference on the right to obtain a
bound B times inverse-square distance for the full complex entry.
In the product limit each complex entry is squared, not multiplied
by its complex conjugate. Taking its modulus gives the same summable
majorant. Plan to pass an error bound at four fixed ages first,
then use monotonicity in time. Dependency job 1798595591-55977 pending.

01:59 UTC. The base completed with 592 axiom reports accepted by
Phase.check. base.log SHA-256
bcdd42cad0f110fd13397a7e73c301827a1d71b4659d08e055f95d06f2d61684.
The wrapper rejected --setup=Config.lean as a filename. Submitted
the five proof files with a separate setup argument in joint1.
Window.lean budgets b/16 per raw age. Wilson.lean keeps b/4 after
passing from the phases to finite readings, at each fixed later lag.

02:05 UTC. joint1 returned 22 reports and three proof errors. Replaced
a division lemma and made the four natural indices explicit. Submitted
a fresh replay from the source bundle as full1. Separate approach for
one copy at any positive spacing below the same threshold r. The
pack's Threshold.lean proves invariance under repeated differences on
one axis. Searched for polynomial annihilators, convolution and
independence of translates, also in cached main's lg1 and ro1. I found
no analogue for a general finite stencil. If a nonzero combination
were fast, every finite convolution with it would be fast. Leading
terms make the convolution map injective. In a cube of side mN, the
additional boundary costs O((mN)²) sites for a fixed stencil. A slow
space of dimension at least N³/2 on a coarse subgrid of stride m must
then meet that image. This suggests a full-sphere estimate without
losing the rate. The common starting age might depend on the grid.

02:08 UTC. Drafted Cubes, Convolve and Translate separately during the
replay. The proposed implication is phasewise for every probe and
threshold r > 0 under reconstruction with unique vacuum and inverse
square clustering. A positive defect at any age k gives a positive
subspace at that same age on a sufficiently coarse subgrid by
phase_bound. To use it, write Qv = Pw, with v in this subspace, Q the
coarse embedding and P the finite convolution map. The fast assumption
on the stencil yields the bound (∑ |wⱼ|)² B r^t, and bound_iff would
contradict strict positivity at k, regardless of that prefactor.
The small box side N = 16 m² a works for thickness a and stride m.

02:11 UTC. Strengthen the proposed finite criterion to every phase.
Let the input X choose a fixed nonempty finite grid at spacing D > 0.
For unbounded ages k and each ε > 0 let a unit coefficient vector,
chosen after the cutoff j, have Wilson defect reading at most ε at
arbitrarily large j. At each fixed k, all_coefficients and compactness
give a minimum at most zero in the mixture. Backward propagation of
the nonpositive sign gives nested closed subsets of the unit sphere.
A common coefficient obeys the bound at all ages. Apply the existing
Excitation.separate to the tail starting at each k, using full support,
then recover X by the stencil theorem. For the converse use any unit
singleton. Critical points are D fixed before k, j tending to infinity
at each fixed k, and every phase as conclusion. Drafted Least.lean.
Jobs pending for full1 and the trial of the single-copy argument.

02:13 UTC. Independent analytic check under the same Hilbert-space
assumptions, outside Lean. Set v = (1−T(2))[X] and H = T(1)². For
0 < r ≤ 1, a positive slope of the scaled moments of H somewhere is
equivalent to a nonzero projection of v on (r,1]. A nonzero projection
gives mass on [r+ε,1] for some ε > 0 and thus unbounded scaled
moments. Conversely support in [0,r] gives a nonpositive defect.
For each D > 0 the discrete translation spectral measure of v has
square summable Fourier coefficients by the moved entry estimate at
k = 0. Plancherel and uniqueness of Fourier coefficients of finite
measures give an L² density. The measure of the projection is
dominated by this measure since H commutes with the spatial shifts.
A nonzero trigonometric polynomial on the three-torus vanishes only
on a null set by one-variable root counting and Fubini. Multiplying
by its squared modulus cannot remove the projection. This checks
the threshold conclusion without the finite-box rank count.

For the product check use the law of λμ for two independent draws
from the normalized spectral measure of H on v. Its mean exceeds r²
if d(1) > r d(0). Weighting by (1−λμ)² retains nonzero mass above r²
since v is orthogonal to the fixed space. The positive slope argument
then applies. On the matrix side Cauchy–Schwarz on pairs i,j with
weight |aᵢⱼ|² gives the same bound from the maximum row and column
sums. These checks do not replace kernel verification or review.

02:13 UTC. Full1 passed job 1798596256-59973, with 614 axiom
reports including 22 new ones checked by Phase.check. Only propext,
Classical.choice and Quot.sound allowed. Queued and local Check.lean
SHA-256 fbfda1ad3b1b203a8fc271ecd116ac965e0990ea6e17552ac56345afc96618e3.
Check.log SHA-256
95dd7366bb59cfe3e79176976ecef6c9d19e944f9f5d2eae9d8ef2a2cd93170f.
[Paired.su2](../lean/Paired/Wilson.lean) proves the common full
array bound for finite separated products with factor r². Imported
libraries supplied by the lab runner. Research status unchecked.
The single-copy trial and the dynamical upper bound remain open.

## Requests

None.
