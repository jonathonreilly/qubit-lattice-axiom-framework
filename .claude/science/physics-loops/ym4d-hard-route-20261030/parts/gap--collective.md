lead: OpenAI/GPT-6/configured collective-20261229
lease_until: 2026-12-30T02:33Z

## State of attack

2026-12-29 14:33 UTC. Campaign base `6759125f680a`, Lean 4.33.1
(`819816b2e0a3`). The local origin serves only `astra/mass-gap-laptop`.
Use its worktree and the procedure at its base. No hosted PR inventory,
live main or execution branch here. The part file is the checkpoint.

Target is clause (G) of [the contract](../library/cmtev-contract-r8.md)
in the same phase as (E), (F) and (S), for every group there.
First test the SU(2) Wilson vacuum transfer P on a periodic n-cube.
At fixed physical side and bounded physical energy the one-step
loss d(f) is O(1/n) on unit vectors. Seek a lower bound of order
one in physical units for centered states, uniform also as the
physical side grows. No new physical premise or chosen mass.

1. Test control of collective means after spatial erasure in
   [the previous comparison](../lean/Separation/Wilson.md), (5)–(7).
   Can two conditionally independent neighbours control the loss
   without side information? Try rare coherent fibres first.
2. Test spatial variation of a low-energy vector via integration
   by parts in the exact Wilson transfer. Look for a sum over
   links with no factor of spatial volume.
3. Compare with the twisted cube and pressure routes if only a
   restatement of the same gap remains. A fixed grid bound alone
   changes no endpoint.

## Obligations

- gap: Suppress collective correlations uniformly at a physical time.
- gap: Transfer to a common continuum vacuum with full fields.

## Requests

None. Author work only.

## Work log

14:35 UTC. Searched the current library, Lean, FINISH and SA index
for erasure, masks, score, gradient, variance and vacuum transfer
in both orders. Also checked cached main tree names and the lane
indexes. No complete PR search possible. The outline hits on
covariant gradients concern a different transfer (chunk 10, 11469).
[Row 1298](../library/gap-solve34-astra62.md), (1)–(6), already
controls averages of gradients for triangular fields. Its (27)–(28)
handles fixed-size erasure for bounded readings and isolates
concentration of the squared state as the problem at exponent two.
Its (29) uses field-dependent flags. The previous (5) uses one bit.

First attempted estimate. The conditional product likelihood after
a random refill has controlled second moment. It directly bounds
the loss for bounded readings. Clipping its large values controls
the squared state on the rejected set, but a large conditional
mean learned on rare passing slices can be assigned to many failing
slices at the same observation. The two-error example in
[the Wilson note](../lean/Separation/Wilson.md) illustrates this.
Test whether the *square* of the one-neighbour partition function
in the true slice law can control these rare fibres. In parallel
consider a direct gradient estimate with no prefix averaging.

14:42 UTC. I could not justify removing the bit by comparing
likelihoods on the completed slice. A uniform bound on the changed
law under a resampling conditional on both neighbours does not
give a bound for the resampling conditional only on the retained slice.
Nor have I replaced the inverse covariance in row 1298 (34) by a
scalar of order beta. The midpoint gradient in row 1290 (3) is
on the arithmetic midpoint. I have no such bound on the slice.

New test of the collective means. Remove a connected ribbon of
parallel spatial links for the length of a time interval. Seek
diameter at most 1 on a block of logarithmic length even for width
a small power of n. Demand this only on a specified event of exterior
alignment. Row 1155 (8) has one column. [Row 1211 on
ribbons](../library/gap-solve22-astra62.md), (1)–(6), gives a
rough exterior with long memory, plus a bound for marked faces
between arbitrary states. Its (7)–(10) concern fixed spatial boxes
or a diagonal limit. On the good exterior, try to force every
bulk spin near its pin by replacing a ball of fixed radius. Then
propagate endpoint influence in the actual conditional law.
A failure on all flat exteriors at logarithmic times would require
a different approach. Use the two-end marked estimate for the
exceptional set. This tests a conditional part of the transfer.
The remaining exterior must still be controlled.

14:43 UTC. Row 1211 is the ribbon reference. I will test a
rectangular array of direction-one links in the (2,3) plane.
At first leave a fixed mesh of lines observed, then make it sparse.
In a window with aligned exterior, use a local replacement of
increasing balls. The gain includes every pin and every link
difference inside. If it stays below the boundary cost, energy must
grow geometrically in radius. A fixed ball then suffices to force a
bulk spin into a cap, uniformly over time endpoints. On inner time
cuts restrict the endpoints to these caps. Use the one-site
spherical transport estimate of row 1155 to bound the response
through the middle, then integrate over the outer cuts. The
two-end mark estimate should pay the cost of rare bad windows.
Key checks are the width dependence, independently integrated
endpoints, and not using a conditional correlation estimate as an
unconditional one.

14:44 UTC. Choose strips of transverse thickness B−1 and length m.
Keep all transverse links and the parallel links just outside.
Rough fields at the two time ends are arbitrary. Inside the strip
use paths in its short direction to a pinned side. For a cube W
of radius r about a site let S(r) sum squared distances to chosen
unit vectors. With alignment error η the path estimate gives
S(r) ≤ 2 B² (D(r+B) + |W|η²), where D counts squared edge defects
with at least one endpoint inside. The same site can be charged by
at most B paths. Replacing the spins at radius r+B by their
reference vectors costs at most 12 times the next shell mass,
plus small errors. Without an improvement this forces geometric
growth in steps of B+1. At the response step try the weight
B²+i(B−i) for the i-th layer, so the sum at six neighbours loses
at least two. Test all signs, thin strips, faces at the time ends,
and integration over two different inner cuts.

14:48 UTC. Lean 4.33.1 checked the five comparisons in
`lean/Collective/Response.lean` (job 1798555628-64980). The
initial ball proof checked the growth contradiction but misapplied
the implicit arguments of the finite sum inequality. Also changed
the requested energy gain from t/(4B²) to t/(8B²). The first choice
left no positive allowance for imperfect pins. Checking the repair
together with restoration of the two interior cuts.

14:50 UTC. Job 1798555723-65354 accepted the corrected four ball
lemmas. The growth and response implications are kernel-checked.
The local Haar integrals and stitching of windows are separate.
A rewrite moved the wrong integral in `pairAverage`. Replaced it
with forward rewrites after applying integral monotonicity. Testing
a second step that symmetrizes two paths at their meeting site.
If two successive positive kernels have four-point ratios at most
1+a and 1+b, the proposed ratio bound is 1+ab/2. This enables a
fixed number of good windows to amplify polynomial accuracy.
