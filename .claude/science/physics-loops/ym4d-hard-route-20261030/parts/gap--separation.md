lead: OpenAI/GPT-6/configured separation-20261229
lease_until: 2026-12-29T14:29:34Z

# Pure gauge information across a box

## State of attack

Research checkpoint at 564977a659. The mass gap remains open.
[Lean record](../lean/Separation/VERIFICATION.md) ·
[stress test and limitation](../lean/Separation/README.md) ·
[two-neighbour and erasure bounds](../lean/Separation/Wilson.md).
The final ranking and next decision are at the end.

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

- argued: RegulatorTest given the hypotheses of Separation.regulated -> Transfer
- argued: MatchedObstruction given the radial shell and rotation inputs -> WilsonEstimate
- argued: TwoNeighbour given the plaquette-separated SU(2) law -> WilsonEstimate
- argued: MaskRecovery given the row 1298 inputs to (4) -> RetainedContraction
- open: RetainedContraction -> WilsonEstimate
- open: WilsonEstimate -> suppress long distance communication
- open: Transfer -> gap in the continuum theory with the required fields
- open: FullGap -> clauses (E), (F), (S), (G) together for every required group

## Requests

No independent provider check is available in this session. Request a
check at 564977a6591dc66ccac100467a3bf30b3d767c6c before reliance.

- MaskRecovery for RetainedContraction. Attack Wilson.md (4)–(7).
  Check mask averaging before the likelihood cutoff, the weights on
  rare observations, the gauge seam and the distinct faces in each
  power of the physical trace. Re-derive the estimate on the operator
  with the repeated insertions of (6) from the inputs in row 1298.
- MatchedObstruction for WilsonEstimate. Check README.md (8) against
  both angular spin weights, the Euclidean sign, the radial rescaling
  and the identification of the centered reading. The rotation applies
  to the limiting pairs. Check the physical identification in (2)
  separately. The exact replay commands are in VERIFICATION.md.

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

13:45 UTC. The detector can use the diagonal difference J11−J00 on
the 1,0 plane, which continues to T11+T00 up to sign. In both spin
channels its weight dominates three quarters of the energy-density
weight pointwise. Testing the algebra with s the mass squared, P the
longitudinal momentum squared, r the transverse momentum squared.
This bypasses a separate trace representative. The finite action still
has to supply a small enough answer.

13:49 UTC. Lean accepted the spin-zero and spin-two inequalities,
the primitive for integrating transverse momentum, the light-mass bound
and oneScale with the vacuum threshold as a premise. The initial sum
estimate for the Euler recurrence missed the last three entries.
Applying a generic bound there would give 5/2 instead of 2. Use
the exact one-entry sum after taking the last second difference.
Corrected proof in the queue. [Osterwalder and Seiler](https://doi.org/10.1016/0003-4916(78)90039-8)
treat physical positivity. The finite Wilson argument in the note
will spell out which reflections and supports it uses.

13:51 UTC. The exact endpoint correction passed Lean. The remainder
after k pairs of Euler terms is at most 2 V(1) / 4^k at every
finite period with half period greater than k. Checking the link
to the stress bound. To avoid assuming a pointwise Poisson summation
identity, take the sum of the first n odd truncations at π. Its
kernel at offset x from π is (1−cos(2nx))/(2(1−cos x)), and is at
least n² on |x| ≤ 1/(2n). This should give a lower bound from
continuity at one point of the ordinary longitudinal density.

13:54 UTC. Combined check 1798552201-43148 passed the first
seven sources, 21 declarations including finiteTest. It assumes a
bound on the single signed reading, a positive shell comparison,
and VT. No such small value has been proved on the physical family.
The error term from finite-volumes is explicit once a common bound
on the separated comparison is supplied. The first Fejér check
accepted the trigonometric identity and global positivity but failed
on an implicit sine bound.

13:57 UTC. Pushed the second milestone 37ddef5c08. The correction to
the sine lemma and the integral of a sum passed in 1798552565-45509.
The density lower bound tolerates a singular remainder. Next combine
this with a continuous part and an inequality that need hold only
infinitely often on a regulator sequence. Then try to avoid exponential
absolute precision by using the physical time as the spatial step.
That changes the separation of the comparison samples as well as the
effective momentum. The large-energy part of VT needs new control.

14:01 UTC. 1798552643-46491 and 1798552742-47220 passed. The latter
includes regulated with 29 axiom reports. The current criterion
takes t and R in sample units. It can take t=1 on a grid with
physical step H=z^l and R=z. A correlation error then costs a power
of H instead of exp(πH), with the interpretation and scope in the note.

Trying the actual SU(2) law. In gap-solve35-astra62.md (14)–(15),
arbitrary two-observation likelihoods give a factor exp(−8kβ/3)
for comparing resampling k links given two neighbours with redraw
given the spatial exterior. For isolated links the posterior, in
contrast to an arbitrary experiment, is an exponential on S³. At
fixed spatial staple h, the two temporal staples sum to w of norm
at most two. For two values w,w' choose a common point of S³
with projection h/2 onto span(h,w,w') if |h|≤2. The loss of either
score from its maximum is at most 2−|h|²/4 by completing a square.
For |h|≥2 use the direction of h, with loss at most 2/|h|. This
suggests a smaller exponent for the true two-neighbour comparison.
Need verify integration, variance and scope, especially the remaining
exterior term.

14:05 UTC. Pushed 4f40555a96. Lean accepted the common-point geometry
after specifying the vector to which the norm and inner-product identities
apply. It also accepted the loss within a product of caps of radius r,
at most the sum of the individual prices plus 6kr. The density check
failed to parse a measure variable, corrected to σ for the next check.
For spatial staples of length at least 4−η the price per isolated link
drops to at most 2/(4−η). Need compare error before and after revealing
the two time neighbours without assuming anything about their distribution.

14:12 UTC. 1798553168-50193 accepted geometry, overlap and the
two variance lemmas with one linter warning. Removed an unused
typeclass dependency. 1798553444-51499 accepts redraw, five, budget
and the six earlier declarations without warnings. Five links with
spatial staple norms ≥19/5 cost less than 8β/3 together at cap radius
1/1000. To handle small staples without assumptions on the test's
amplitude use the repeated spatial marks of gap-solve35, (8).

A growing-set attempt. Row 1298 (gap-solve34-astra62.md (20)–(30))
treats uniformly random masks of order n^(3/2)/log n for bounded
tests. Its step from L^p to L² can fail as an estimate on normalized
states with diverging amplitudes. Trying the following extra
observation. Use the common completion drawn from the retained
coordinates. Keep a single bit on the true slice saying whether,
given this slice and the mask, the averaged likelihood on the
refilled triple passes a cutoff with probability at least 3/4.
On passing slices the accepted submeasures of any two such
completions have at least half their mass in common. On failing
slices predict zero. To bound their weight uniformly in a slow state,
move one copy to each adjacent slice and bound the two-step kernel
by the same marked moment as in row 1298, repeated in a trace.
The bit must be chosen without knowing the slow state. Dropping
it would require an estimate on rare exteriors that is missing.

14:15 UTC. Five is already the number for the one-neighbour
bound in row 1298 (10). Here it applies to the smaller variance after
revealing *both* neighbours. Row 1315 (15) works even for adjacent
links. The custom proof needs no two on the same plaquette.

1798553618-52433 passed the fibre estimate with the pass bit.
1798553678-52748 passes the joint error bound. A useful correction
to the initial rejection estimate is
F² ≤ (F−U)²+(F−V)²+2UV, with exact slack (F−U−V)².
Thus the rejected term needs a signed matrix element between the
neighbours. It can use the two-step marked operator without a
square-root error on changing which slice carries the square.
Still hand work for the Wilson measure, including disintegration
and trace bounds. See the [finite-volume note](../lean/Separation/Wilson.md).

14:19 UTC. Pushed a348664c57. 1798553801-53594 passed the elementary
likelihood estimates. 1798553822-53794 passed the rare-fibre example
and scalar power estimate, with a sequencing warning to remove.
The hand transfer argument, assuming row 1298's marked bounds, gives
s of order n^(3/2)/log n with uniform squared error tending to zero
and one extra bit. Without those bounds the worst-case ratio gives
a smaller growing power. The bit-weighted conditional mean also
gives an operator-norm comparison after propagation. A local plaquette
bounds the all-test gap of ordinary conditional resampling by s/m,
too small to close by a direct comparison. Testing the entire new
Lean directory in a single file with a reproducible manifest.

14:20 UTC. First full check, 19 modules, Lean 4.33.1, 51 reports
all standard axioms (1798553985-54752). To check the operator argument
without using the spectral theorem, write d(x)=‖x‖²−⟨x,Px⟩. Its drop
in one step is ‖x−Px‖²+⟨x−Px,P(x−Px)⟩. Telescoping also gives
‖x‖²−‖P^l x‖² ≤ 2l d(x). Thus the reconstruction bound would give
a direct energy lower bound on centered tests from a strict contraction
of the weighted retained map after physical propagation. Checking
these steps as a further Lean module.

14:22 UTC. The first propagation proof used a missing linear-map
lemma. Its replacement initially selected the power of a norm
instead of the iterate of P. Specifying P fixed it. 1798554098-55623
passed the module. 1798554125-55829 passed the full 20-source bundle
in Lean 4.33.1, 55 reports with just propext, Classical.choice and
Quot.sound. See Separation.fromRetained
for (7). Independently the pass estimate in (5) follows by a median
of the refill law, as written in the note.

14:24 UTC. Pushed b7e7774aa5. A different check on the first
route now looks decisive for matched steps. For the Wick-rotated
diagonal difference, rotation through arctan(i) gives the diagonal
and the shear, with opposite signs. See astra63-scalar-channel.md
§1 and (20)–(21). Put the radial factor r² in each positive pair,
so each decreases by rescaling spatial momentum. The remaining
diagonal coefficient (i²−1)²/(i²+1)³ decreases for integer i≥2
and vanishes at 1. The shear coefficient 4i²/(i²+1)³ decreases for
i≥1. Both alternating tails then add a nonnegative amount to
the axial reading at time one. Checking that no cancellation gain
at all is possible at this aspect ratio.

14:27 UTC. The first rotation check passed the spin weights and
monotonicity but failed on one sum length in resolve. 1798554360-57609
passed matched and all four subsidiary checks after the correction.
At t=1 even the limiting Fourier reading D is between C(0) and
5 C(0)/2 under the stated shell and rotation hypotheses. Every
truncation from the second one already satisfies both inequalities.
Changing to matched physical units removes the exponential precision
requirement but defeats cancellation. This check concerns the
centered stress reading. No analogous inequality for arbitrary
aspect ratio or finite cutoff is asserted.

14:29 UTC. Final job 1798554435-57965 returned zero with 21 sources
and 60 axiom reports. Source and output matched the queue copies
byte for byte. The receipt above records hashes, scope and full output.
The local origin accepts forward moves of astra/mass-gap-laptop.
There is no hosted PR endpoint on that origin. No other part addressed
a request to this one in the available checkout. Lease released.

## Ranking at this checkpoint

1. The missing estimate is on the actual joint Wilson law at physical
   separation. For the retained operator one needs a q below one on
   all centered states in (7), with errors smaller than 1−q and
   constants surviving the volume limit. The recovery bound preserves
   even a putative slow state. It cannot itself give that contraction.
   A lower bound on the spatial resampling form for all tests loses
   to the single-plaquette example. No bound on retained collective
   correlations follows from the independent conditional draws.
2. On the stress route the test (2) at t=1 already forces smallness
   of the unfiltered pair by (8). At fixed step and large time it
   still requires exponential absolute accuracy. A positive massless
   continuum defeats the proposed power gain. The finite Wilson
   estimates here provide neither smallness. VT, the physical stress
   identification, common limits and the full field content remain
   external. The separate scalar theorem with MNeutralAll does not
   discharge these requirements.
3. The pin comparison is already being studied in row 2739. Its
   fixed-volume and abelian examples cannot be transferred as a
   physical SU(2) rate. There is no new control here of the remaining
   arbitrarily large neutral collective fluctuations.

Next decision after the requested check. Test whether the conditional
mean on the retained links can be bounded directly for the physical
low-energy subspace by exploiting its time evolution. The hardest
untreated estimate is uniform suppression of those collective means
for the nonabelian law. More accuracy in the same Fourier recurrence
or more comparisons on isolated links leave it untouched. No change
to campaign status or claim of completion.
