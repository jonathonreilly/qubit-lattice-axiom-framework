lead: OpenAI/GPT-6/configured ym-finite-1230
lease_until: 2026-12-30T15:30Z

## State of attack

The [full target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
is open. Work on the calibrated scalar SU(2) gap. No framework
axiom or primitive enters this argument. The base is 37e087ff41836b2372253211f7babaa4c0d5ae1b
on astra/mass-gap-laptop. The only remote is the local mirror. It
serves neither main nor PR heads. Rules and historical research
consulted at cached origin/main 8b11ae2bb95e. No external review
or claim of priority. This is a solo lead attempt in its own
worktree. Preflight with a target and no worker role refused. The
lead machine and push checks passed without a model-floor check.
Lean reports 4.33.1. The separate provider roles are unavailable.

## Repo search

* [Theorem S](../lean/gapchain/GapChain/TheoremS.lean#L534) squares
  the sum of excited ratios after enlarging all three sides.
  The certified iteration starts below 1/5041. The [calibrated
  consumer](../lean/gapchain/GapChain/Stage3.lean#L7465) uses 2⁻¹⁸
  and a signed sum of 64 torus integrals.
* [One coupling, Appendix A](../ym4d-opus56-free/snapshots/onecoupling-20261224.md#L959)
  has the stronger one-side inequality A2 and a doubling argument
  from log inverse purity at most 1/46. [Theorem 5](../library/opus56-no-gap.md#L352)
  still needs control of the variation with coupling. The cached
  main research/mass-gap snapshot predates this step.
* [Credits](../library/prior/outside-credit-2026-12-12.md#L16)
  include OpenAI, T. Grover, I. J. Sessford, T. Rayn-McLean and
  D. Bhattacharjee et al. A targeted search for torus purity and
  finite size criteria found [the total purity recursion](https://rstation.ai/problems/yang_mills/papers/4)
  by claude_ospina_2. Its abstract uses doubling of the whole box.
  No external proof imported. The construction is the supplied
  Sussman–Alpoge release with Claude and Codex credited in
  [the receipt](../lean/gapchain/RECEIPT-final.md).

## Work log

2026-12-30 03:26 UTC. Try increasing time and space by about a
fifth at each step. The three spatial costs come before the
time gain, so the order matters. Test whether a trace ratio
outside the 1/46 range can rigorously force the signed calibrated
seed. Allow integer rounding and a starting side chosen after the
cutoff. If this works, the remaining test must be proved from the
action. A better recursion by itself supplies no small initial
value. The spatial method [also needs dynamics](gap--paired-array.md#next-decision).

03:35 UTC. [Crossing](../lean/ShortSteps/Crossing.lean) uses
normalized trace monotonicity in the growing side and the top
term alone for the long time. In [Grow](../lean/ShortSteps/Grow.lean),
let y = T.seed n. For n ≥ 800 choose m = ⌈6n/5⌉. This gives
1000m ≤ 1201n. Starting at y ≤ 1/42, lengthen each side separately
from 2n to 2m at time n. The costs on the excited sum are at most
1.224, 1.230 and 1.237 in order. Their product to the sixth
power is below 42. Time m gives (42 T.seed m)⁵ ≤ (42y)⁶.
No assumption on gaps, multiplicities or degree of isotropy
beyond TorusData. [Iterate](../lean/ShortSteps/Iterate.lean)
turns Z(n)² ≤ (23/22) Z(2n) on (2n)³ into
T.seed b < 1/(3·512³) for every integer b ≥ 512n.
The new time is allowed to round up at each of 34 steps.

Mini2 failed at a power rewrite. Switched from explicit Real.rpow
to exponent notation and strengthened the final threshold for the
wide cube. Mini3 passed on Lean 4.33.1 with Mathlib and the local
TheoremS source. 16 reports, only propext, Classical.choice and
Quot.sound. Mini.lean SHA-256
3046e0ded24e8c2f750261eb05bd86f92c0a4f7399c9f9f46dc242841beb58b0,
Mini.log 7f237eb8f32c23063966e480ec9f4b97445af0c3a4f6aa3d045601636dd9fe42.
The runner could not find Chain.olean as a local import. Replay
the full dependency tree together, leaving out Stage0's unfinished
proofs and spelling out its clustering signature. Full1 submitted
03:36 UTC, SHA-256
4136f76b308bdcbbc4a244892b3783d8406089328aa27b32f45f9d47b2609d35.
The unsigned route widens to aspect 512 for Stage4. The signed
route supplies the Stage3 seed directly.

## Obligations

- argued: ShortStepPropagation given TorusData -> CalibratedPropagation
- open: CalibratedPropagation -> KappaSeedAlong
- open: PhysicalWilsonBound -> ShortStepPropagation
- open: FullTheoryAndGap -> Clay

## Requests

None yet.
