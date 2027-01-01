lead: OpenAI/GPT-6/configured ym-normalizers-0101
lease_until: 2027-01-01T20:13Z

## State of attack

[Clay target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
open. The SU(2) route needs a volume independent decay rate in physical
time for the actual continuum fields. The [proof guide](../lean/Thermal/Collars.md)
gives a transfer from two opposite slices to the retained links in
two disjoint bands. The error tends to zero along the calibrated
sequence. The information left on the retained links has a positive
lower bound for each bounded physical time window. A small constant
upper bound for some window would suffice for the scalar field.
I did not obtain this upper bound.

## Obligations

- argued: collar_marginal -> mixed differences of the log marginal Wilson weight
- argued: bulk_ratio -> conditional ratios with free bulk on both sides
- argued: bulk_two -> error in reducing ordinary covariance to two disjoint sets of pins
- argued: strip_two -> separate width dependence for disconnected strips
- argued: strip_grid_two -> an explicit large family on even tori
- argued: pin_info_grid -> loss in logarithmic variational tests across the two bands
- argued: pin_gap -> scalar gap given a pin window with explicit error
- argued: pin_physical_gap -> remove the additive error on the calibrated sequence
- argued: su2_pin_limit -> the thin bands retain positive information at fixed time
- open: PinUpper -> sufficiently small constant on the retained fields
- open: BackgroundCovariance -> decay for the remaining spatial links
- open: LocalDependence -> positive physical rate in the scalar limit
- open: CommonFieldsAndSpectrum -> Clay for all the groups in the contract

## Requests

Request independent review of [su2_pin_limit](../lean/Thermal/PinLimit.lean)
at 751ae3d319f5b4bfd467db67d46aea67c3197af4 for the scalar gap part.
Compare with 5464528198272f0271a442aafc5fc562d7668585.
Check the normalization in pin_law and pin_witness and the quantifiers
in pin_physical_gap and pin_physical_floor. The witness tests may vary
with the cutoff. The lower bound excludes uniform vanishing for all
tests in the stated windows and leaves a small constant possible.
From the pack root with the lab wrapper and a fresh output directory
run `cd lean/Thermal && python3 -B replay.py --memory 10240 "$TMP/ym-pin-review-751ae3d319"`.
No independent scientific review yet. Only the local research branch
is hosted here. No hosted PR opened.

## Work log

2027-01-01, 19:21 UTC. Source 5464528198272f0271a442aafc5fc562d7668585,
local origin default `astra/mass-gap-laptop`. Separate Git worktree.
Cached main 8b11ae2bb95e641494fe75ed83d108ee712fa3a9 for the research
procedure and premise registry. The local remote serves neither main
nor ai/execution. Preflight passed after including automation_lock,
without a new worker or model check. Open-ended research, checkpoint
interval 30 minutes. [Search and comparison](../prior/normalizers.md).
Only the supplied Wilson model enters here. No framework premise,
fit, numerical configuration sample or physical gap assumed.

Test on the actual periodic Wilson rectangle. For positive insertions
at distance d, bound the log of P(fg)/(Pf Pg) simultaneously at each
exterior by an envelope with exponentially small Wilson mean at fixed
strip width and large d compared with β. Here P integrates the strip.
The one-site bound in ribbon_mixing loses the normalization when Pf or
Pg is small. Check a concentrated insertion first. Try exchanging the
end links with an independent drawing to estimate the cost of the
exceptional fields under the tilted law. A cost exponential in β times
the whole length would leave the desired regime open. A successful
estimate still has to control the short interactions on the complement.
Lean queue reports 4.33.1 at 819816b2e0a3. Started building the Thermal
dependencies from the repository's replay.py, source SHA-256
0313ada89349ae8b71d6a4d35cd683ddc513f650f956c11d308daf9f8571bb90.

19:26 UTC. The remote hook declined physics-loop/ym-strip-jan01.
Fast-forward to its supported research branch astra/mass-gap-laptop
succeeded. Concentrated insertion diagnostic at periods 5 and 6,
`$TMP/ym-jan.9Pa5YW/endpoints.py` and `endpoints.log`.
One column with two values, inhomogeneous magnetic terms, exp β = 2.
The exact difference of partition products was nonzero and agreed
with the sum over pairs after the successive cuts in each case.
This is a toy check of the identity only.

Using all cut heights r through r+d−1. Only the sites with heights in
[r,r+d] need the shared spatial paths. The two extreme cuts should
let an independent copy remove both insertions from the exceptional
term. The main product estimate must retain the sum of both partition
products to avoid paying the single-cut cost on typical configurations.

Development directory `$TMP/ym-jan.9Pa5YW/proof`.
Base.lean exited 0 with 1678 reports. The Lean queue returned before
Base.olean finished copying. Run a exited 70 with truncated input.
Copied the complete 109933208-byte file from job 1798831194-98790,
verified with cmp. Probes and diagnostics in runs/.

19:30 UTC. Lean b hit a memory exception. Used -j1 -M10240 after
that. Fixed a sum rewrite, index inference, integral linearity and
remaining tactics in c to e. Run f exited 0 with all 34 axiom
reports through collar_bound_mean. This checks the positive ratios
with the Base module. Turning to actual changes of exterior links,
then the unconditional covariance of projected local tests.

19:32 UTC. Run g failed on an extra dsimp. Run h passed through
collar_marginal, 43 new reports, log SHA-256
c3e6bcea346744fb4517811dc8e64060cb125478be3a03d26fc1f906f3512e83.
The probe body appended to Base.lean matched replay.build() byte for
byte, SHA-256 06cf47a3c9965fe51f6153f11e308b6f0647dc58338ba0c1662e38a09a2e99e3.
The combined logs with Base.lean locations relabelled Check.lean passed
the replay checker. One-piece source replay still to come.

The log change from simultaneous alterations at heights <r and >r+d,
minus the sum of their separate log changes, is absolutely bounded
by collarBound evaluated at the initial exterior, for every pair of
alterations. This is for the normalized marginal up to an additive
constant in its log. At fixed strip width the expected bound tends
to zero exponentially in d when β grows sublinearly in d. It does
not control interactions at short distances. Next try integrating
every exterior variable on either side of the collar as well.

19:38 UTC. After replacing absolute paths flagged by the pre-commit
hook with $TMP, the first proof is on the research branch at
ab30d1b3abee0e4fa32edeed529fdb647780f0b7. Run i accepted the
factorization. Run j needed a function product expanded before
Fubini. Runs k and l reached the Haar invariance step after accepting
bulk_ratio. The integration uses an independent Haar field on each
side of the collar, with the original density inside the integral.
The four weighted integrals (both insertions, each singly, neither)
are each compared to a product against a common reference exterior.
Their log errors add. The remaining projection step should allow two
disjoint conditioning bands. A further question is whether widths
can be counted separately for spatially disjoint groups.

19:39 UTC. After m failed to resolve measurability on the product
group, supplied the two translations directly. Run n passed, 76
new reports including 33 for the bulk argument. Combined source
SHA-256 599755f65db0764540092fb3f4123fc3047849d2e1af2ea579eacc718d433100,
new log 2900ca5682ebec7086ea7f199db134c7056e8a0e73b8e1e04be4c1c0519eec56.
Verified source identity and report lists as for h.

bulk_two replaces *ordinary* Wilson covariance by covariance of
projections onto two separate sets of pins. Tests here are continuous
in (0,1]. The first projection uses only pins within [r,r+d] and
the second within [s,s+k] in cyclic distance, r+d < s. All other
links are integrated in the respective conditional means. The error
is ≤ 4 times the sum of the Wilson means of the end ratio bounds.
The projected covariance can still carry the entire slow signal.
Testing how to remove many spatial groups in each band at once.

19:47 UTC. Bulk reduction pushed at fd3cc95ae2dc6030c85a08dd6241a4852c6a0899.
Runs o and p1 fixed direction arithmetic and a name conflict.
After q1 had a redundant dsimp, q2 accepted the product rule.
At a fixed background two groups A,B sharing no plaquettes have
J_(A∪B)(f) density(U) = J_B(X ↦ J_A(Y ↦ f(Y with B from X))).
Apply the relative estimate inside that integral, integrate it
against B, then apply the second estimate to the two partial
integrals. The errors add even for insertions that couple strips.
Run q3 passed the induction on a finite family, 20 further reports.
Source through strip_two SHA-256
99224158290c58f0b576fd6bc313544ae141850e0a000d52fc88d6470633dc7d,
q3 log 2719218d65f5fb068e9b8ee7650c17dd9edf15136fe23c1c8a2a6b007790f5a8.
The development check now uses Caps.olean from the body of run n,
job 1798832361-5557. The three source pieces matched the replay
builder, and the combined logs passed its checker. The number of
strips enters as a prefactor only. Testing the full columns with
x₂+x₃ even, allowing all x₁.

19:49 UTC. Runs q4 to q7 fixed cyclic distance reduction, parity
and simplification at a periodic wrap. q8 passed, 32 reports
after n, 1786 overall. Combined source SHA-256
a1acbea585e9e75689985abdfcb5137c7c463bec79d7576c7f17aa9c279395ca,
q8 log c74d59bc60c268f80a6e60304d3ad421b9119ee83425218bc4c4066d0b4dd8bd.
On even transverse periods strip_grid_half counts half the sites
and strip_grid_two applies with w=m=4. The error has an exponential
factor exp(−d exp(−144)), so even on this grid the estimate needs
extremely large d. A bound on the residual fields is missing.

For the information criterion try a positive finite sum H of
separated products, normalized under independent draws. Compare
E log H before and after projecting its first argument. At fixed
pins divide each far test by the full sum with near tests replaced
by their conditional means. If the conditional log estimate
bounds the ratio after summing, the information error need not
depend on how many terms H has.

19:54 UTC. Checkerboard pushed at c94ebc7c98147ef6efcd211dd33c87aa7a5b8957.
Runs i1 through i5 developed linearity, the log estimate and normalization,
fixing rewrites of function applications, sums and integrals. Run i6 passed
pin_info_grid. 23 new reports, 1809 in all, source SHA-256
b244c982ada06a77226efca4a532c8caaf11e56d5c47c37f2df5077e38118841,
i6 log 04cc9fecb2877e93e02c8e6aa8d3bef559321cdaae2f7314a23587e126c53c25.
Used Grid.olean, job 1798832939-9004, from q8. Exact source match and
combined report check as before.

For a positive sum H=∑fᵢgᵢ test E log H − log(∑ E fᵢ E gᵢ).
Replacing f by Pf and g by Qg preserves the denominator and costs
at most the same additive error as strip_grid_two, independent of
cardinality and size. Positivity and continuity are required throughout.
This bounds the full test by a test on the remaining pins, conditional
on a bound for those tests. Next compare with the spectral criterion.
Try eliminating slices in cyclic order from one end to express a
two-point Wilson integral using the squared cylinder. Then test its
likelihood relative to the product of the marginals.

20:01 UTC. Information estimate pushed at e7eee82e8e. Pins.olean
from i6, job 1798833235-10836. Development runs a1 to a9.
After a timeout on a change of variables, made the prepend
substitution explicit. Restricted the product split to the wrap
edge. a3 checked the opposite-slice identity with an unused
simplification warning. Removed it. a5 checked the approximation
with a style warning, corrected in a6. a7 and a8 needed arguments
to cylinder_strict and to a continuity witness made explicit.
a9 passed, 36 reports, 1845 total. Exact combined source SHA-256
b4961f2981ce8e5de24966a3de7e7a2242f11a33f0d17470a4f6f141cb78b273,
a9 log f64ccccd8db5644381b1d5c01c6034b7a530d4909198b4a04c705987c97d3c68.
Full replay pending.

pin_law obtains the opposite spatial slice law k²/M from the
periodic Wilson integral, k the cylinder and M its squared mass.
The test Mk²/(p²q²) with p²,q² the unnormalized marginals
dominates boundaryInfo in expected log by terminal_lower. A
finite partition on rows of its logarithm, with a positive
correction, gives finite sums within multiplicative errors
exp(−δ), exp(2δ). The product of marginals gives the correct
normalization. Letting δ decrease gives pin_transfer. Thus
pin_gap via fixed_info_gap is conditional on the new pinWindow.
Next estimate pinError in the calibrated physical window and
compare to the info_required obstruction.

20:04 UTC. Transfer argument pushed at 5bc5c513ce68bb7bcb162e8d2076e521c8458ec5.
Used Opposite.olean from a9, job 1798833630-13445. Runs b1 through
b5 passed. 13 further reports. The six pieces matched replay.build()
exactly at SHA-256 d0e7c96222ab388096d25a700c94beb744fb3693b83e956f9d67298e4d2bea1a.
Combined checker passed 1858 reports, b5 log SHA-256
b2f4e12a52516732b78aaf6356ceb97beb47f47f32e5f9b473de33754e990ff0.
Started a fresh one-piece replay with the lab wrapper in
$TMP/ym-jan.9Pa5YW/Full.

For d at least ceil(256 exp(144) β), the per-column cost is
≤ exp(−100β) for β ≥ 1. pin_physical_error takes the sum over
the full spatial volume to zero uniformly in any bounded physical
time window on the test cubes. The minimum thickness in physical
units also tends to zero. pin_physical_gap would suffice with any
fixed b < log(1807/1765)/2 as a bound on the pin scores in suitable
boxes. This hypothesis is still open.

su2_pin_limit uses the existing rich fixed observable extraction.
For any T>0 it gives a c(T)>0 and, on every sufficiently late
cutoff, a box with a(n+4) ≤ T and actual pin tests scoring above
c(T) at separation ≥ T/8. The tests and their sizes can vary
with cutoff. Even allowing other placements, pin_physical_floor
excludes a uniformly vanishing bound over all tests at bounded T.
The constant can decrease with T. This leaves the small-constant
question open. Next check a finite example independently and write
the transfer proof guide.

20:05 UTC. Calibrated result pushed at 751ae3d319. Discrete check
in `$TMP/ym-jan.9Pa5YW/columns.py` and `columns.log`. Eight times,
three adjacent direction 1 links taking values 1 and quaternion i
at each time, fixed exterior. Summing spin histories by column gave
1024 endpoint and pin tuples. The exact counts after summing out
the pins agreed with a separate time transfer matrix for all 64
endpoint pairs and the partition sum. Score denominators were
exactly one. Floating point scores for the endpoint likelihood,
the first projection, both projections and the pin likelihood were
0.000362651, 0.000326732, 0.000302564 and 0.007359618 respectively.
This tests the algebra in a discrete restriction only. It gives
no estimate for the Haar integral.

20:11 UTC. Full Thermal replay at 751ae3d319, exit 0, job
1798833846-14883. Lean 4.33.1, 819816b2e0a3bf405af45ae5c7af2491d8f5bee6.
Command as for review, directory `$TMP/ym-jan.9Pa5YW/Full`,
driver output `$TMP/ym-jan.9Pa5YW/Full.run.log`. SHA-256 receipts

- `Check.lean` d0e7c96222ab388096d25a700c94beb744fb3693b83e956f9d67298e4d2bea1a
- `Check.log` e3bd48ad59d153620bf4cc8ab3b97932b821cd609655ac2fb907e43fbb391863

All 458 Thermal files in one source with the preceding bundle.
1858 axiom reports passed, 180 new in 53 Lean files. The full log
matched the six development logs byte for byte after renaming
Base.lean locations to Check.lean. All 77 Lean warnings were present
in Base. The three requested gap and floor results use propext,
Classical.choice and Quot.sound. No new diagnostics. The text scan
in `lint.py` found no missing Thermal dependency candidates and
all 40 guide link files existed. See `lint.log` in the same scratch
directory. The replay uses precompiled Mathlib and YangMills imports.
It excludes unfinished Stage0 roadmap proofs. No upstream rebuild,
individual module builds or unrelated repository suites.

## Ranking and next decision

1. The hardest missing input is an upper bound on the retained
   signal for Wilson SU(2) through the regime of order-one effective
   coupling. First test the projected scores of the approximants
   to pinLikelihood at one fixed physical time. By pin_witness
   and pin_score_two these alone enter the transfer proof.
   The discrete check illustrates how much larger an unrestricted
   pin score can be. The number of terms in pin_approx can grow
   without bound. I have no control of even these projected scores
   below the threshold. A new estimate must retain the physical time
   dependence. The floor blocks uniform vanishing at bounded time.
2. Iterating over the other direction 1 links under the original
   law conditions on the first links again. For the marginal law,
   collar_marginal controls long distances and gives no useful
   bound for the induced short interactions. Reopen this approach
   with a quantitative estimate for those interactions.
3. A cut freeing a whole spatial slice lacks the shared paths used
   in the exchange. Its area grows as the cube of the period, with
   only linearly many cut heights. The fixed-width bound does not
   give a full-slice estimate. A direct scalar argument would need
   a common decay rate for all positive-time tests. Neither route
   supplies that rate here.

Further reformulations of the score criterion alone leave the same
estimate open. Return the result for review. The full field content,
identification of the continuum theory and the other groups remain
open here. No claim to have ruled out a route to the mass gap.
