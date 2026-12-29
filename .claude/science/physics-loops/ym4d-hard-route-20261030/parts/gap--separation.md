lead: OpenAI/GPT-6/configured separation-20261229
lease_until: 2026-12-30T01:27:00Z

# Pure gauge information across a box

## State of attack

2026-12-29 13:27 UTC. Start from 8f9d8ee9cb10 on astra/mass-gap-laptop.
The local origin only offers that branch. Use cached main 8b11ae2bb95e
for the research rules. Fetches of main and ai/execution failed.
One worktree, one record here, no user time limit. Lean required.

The target is GOAL.md, contract r8 §0.1. Seek an estimate on the
four-dimensional Wilson model that distinguishes light at large scales,
then try to transfer it to a full gap. First examine SU(2) and the
opposite face cross ratio at separation comparable to the box size
(2732 §4 and §7). Seek a bound using the group and the actual plaquette
action. Compare with the abelian flux example before using it.
A fixed volume bound or a reformulation of the gap leaves the problem open.

## Obligations

- open: WilsonEstimate -> suppress long distance communication
- open: Transfer -> gap in the continuum theory with the required fields
- open: FullGap -> clauses (E), (F), (S), (G) together for every required group

## Requests

None. No external review yet.

## Work log

13:32 UTC. Row 2739 already targets the power of the all-pin
cross ratio. I am leaving that attempt to its author. The estimate
in 2678 Proposition 4 uses abelian flux. Neither it nor the argument
at fixed volume in 2732 §4.3 supplies a physical rate for SU(2).

A different question is whether slow modes can occupy very few spatial
momenta. Try a single axial momentum, with transverse momenta integrated.
Use the alternating sum at spacing one on even tori. If separated
point correlations converge, do their Fourier values converge at
exactly this frequency? Weak convergence of spectral measures would
allow even a completely missing bin. Try to control the tail of the
alternating sum by reflection in the spatial direction. The test is
a bound independent of the period and of the cutoff using only
reflected pairs at fixed physical separations. Next test what the
positive stress shells would force there and seek a strict improvement
from the action. I will keep the stress and scalar constructions distinct.
Machine preflight and dry push passed. Using the configured model and
the provided Lean queue. No dispatch, model change or numerical job.

13:36 UTC. First Lean build accepted Separation.frequency and
Separation.Mirrors.tail (standard axioms only). The sample is the sum
of alternating successive drops from zero to the opposite site.
For real C, take b_i = V(i) − V(i+1), g_i = C(i) − C(i+1).
Reflected squares of adjacent differences for the sum and difference
of the two probes give b_i − b_{i+1} ≥ |g_i − g_{i+1}|.
Antipodal symmetry gives b_{n−1} ≥ |g_{n−1}|. Backward induction
then bounds the absolute tail after k terms by b_k ≤ V(1)/k.
The second build adds the limit transfer and the missing-mode control.
The probe of the installed fixture printed torusSide L m = 2 L^m,
compatible with alternating unit samples. Several exploratory #check
names were absent. Lean reports version 4.33.1.

13:41 UTC. MovingLimit and the zero full sum for the control passed.
The next build added existence of the limit without any rates. It
accepted noRate but the proof of the pointwise control limit needed
an explicit unfolding of hole. The first shell check failed in a
derivative conversion, a transitivity name and a finiteness condition.

The proposed channel is the 00 stress component at time t. Integrating
the two transverse momenta leaves an elementary positive polynomial
times exp(−t sqrt(p²+s))/t, where s is mass squared. One alias at
p = π then controls the mass of [0,1/t]. Testing a sufficient size
of order exp(−πt) t^(−2−1/l) at a single t, given VT. The direct
V(1)/k error would need exponentially many samples. Try Euler's
transformation with reflected higher differences to get geometric
accuracy. Search for Euler transform, alternating spatial frequencies
and Nyquist in library, FINISH and the December returns found other
uses of alternating series and frequency counts. Background
[the DLMF on acceleration](https://dlmf.nist.gov/3.9).

13:43 UTC. Axial.lean passed including noRate, hole_fixed and
hole_full. All seven axiom reports contain just propext,
Classical.choice and Quot.sound (Lean job 1798551642-38259).
[Proof and scope](../lean/Separation/README.md). The stronger
Euler argument is in the queue. It uses reflection of differences
of order j to control differences of order 2j.
