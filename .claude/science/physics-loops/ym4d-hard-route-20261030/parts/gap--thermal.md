lead: OpenAI/GPT-6/configured ym-physical-gap
lease_until: 2026-12-30T16:38Z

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
