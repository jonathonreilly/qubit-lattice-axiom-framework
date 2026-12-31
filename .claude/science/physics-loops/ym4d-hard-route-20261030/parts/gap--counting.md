lead: OpenAI/GPT-6/configured ym-thermal-1230
lease_until: 2026-12-31T06:30Z

## State of attack

2026-12-31 02:46 UTC. Starting from astra/mass-gap-laptop
6a02f9ad002fb6dec6045c5f455d04211c335daa in a separate sparse worktree.
The mirror serves only that branch. Local origin/main 8b11ae2bb95e is
a search snapshot, freshness unknown. No ai/execution or PR inventory
served. Procedures read from the research branch. Solo preflight passed,
without a worker model check. The queue reported Lean 4.33.1.

Full [target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
open. First seek a physical lower bound for the ordinary thermal decay
rate d on the SU(2) Wilson cutoffs in [Extraction](../lean/Thermal/Extraction.lean).
The scalar gap follows if d divided by the mesh has positive limsup.
No converse from the scalar gap is assumed. No physical axioms, empirical
inputs or fitted parameters used. The Lattice, Qubit, Admissibility and
Record rules and the three registered primitives supply no input here.

## Obligations

- gap: a positive lower bound in physical units along infinitely many calibrated cutoffs -> scalar gap
- gap: joint fields, short distances and the full spectrum for every required group in a common theory per group -> Clay

## Requests

None. Author work, independent review pending.

## First probes

On a cube of side L, write N(E) for the number of excited ratios
at least exp(−E), including multiplicity. [N2](../library/gap-seed-limit.md#6-step-7-the-converse-question)
asks for an upper bound with slope strictly below L/2 in log N
together with a spectral gap. [Sparse](../lean/Thermal/Sparse.lean)
uses an earlier trace. Bounding each ratio separately leaves their
number uncontrolled. In the [stratified example](../library/gap-seed-audit-fable.md#41-the-model)
the ratios 1/q have multiplicity 3(q^L−q). Hard constraints there
differ from the Wilson weight. No conclusion for Wilson follows.

Search of library, parts and cached main research for sublinear entropy,
pressure, multiplicity, polynomial state counts, logarithmic time,
weak trace and equal aspect. [Theorem SH](../library/gap-seed-shape.md#15-explicit-thresholds-tr-for-cubes--proved-each-line-is-checked-by-hand-below)
uses fixed aspect. No claim of priority. The [problem statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)
is context only.

Try exchanging all three sides from L to 2(L−1) at time L−1.
The proposed gain is a state count test up to slope L with only
a logarithmic loss, allowing cutoffs where the trace at time L/2
can initially be large. The decisive check is whether the loss from
the three exchanges stays polynomial and whether one can discard
all energies above an explicit cutoff for the *actual* Wilson integrals.
In the opposite direction try crossing from a small cube to an
arbitrary side at logarithmic time to control low-energy multiplicities.
Then attack the count itself by exploiting Wilson locality. These are
proposals. An equivalent reformulation alone would not resolve positivity.

02:48 UTC. Count1 failed on the exponent in the tail estimate.
Specifying the base in pow_mul fixed it. Count2 checked Counting and
Aspect against TheoremS with Lean and Mathlib. Eight new axiom reports,
only propext, Classical.choice and Quot.sound. Full integration pending.

For t ≥ 6, K natural, let w bound exp(−k) times the count below
energy (k+1)/t for every k < K. The excited trace at time t is
at most K w + exp(−K/2) S(3), with S(3) the excited trace at time 3. Each ratio
with t-th power below exp(−K) pays half its exponent for the tail.
Exchanging all three spatial sides from t+1 to 2t costs (2t)^3
on the log trace. Next bound the short trace by Jensen on the
Wilson integrals, then combine the estimates.

02:53 UTC. Replay1 exhausted memory in the Lean interpreter, as did
the unmodified ShortSteps prerequisite (Core), the upstream portion
(Base), the Wilson portion with external construction imports (Wilson)
and the base branch bundle (Prior and Prior6, one thread and explicit
memory thresholds). Testing the lattice portion with the construction
imports removed. Wilson2 checked the vacuum bound and the trace at
time 3 but failed in grid_trace. The cast of t+1 differed on the two
sides. Changed the normalization of that cast and requested Wilson3.

Write B = ⌈288β+2⌉. Jensen gives log(top) ≥ −6β L³. Thus
1+S(3) ≤ exp(18β L³). At L=t+1 and K=B t³ the omitted part costs
at most exp(−t³). Next try the explicit threshold
w = exp(−rt)/(2²¹ B t⁶). Passing this once at t ≥ 800 should
force a rate above r whenever 0 ≤ r ≤ t²/2.

02:55 UTC. Wilson3 succeeded on the Wilson action, operator and trace
through Assembly, nine ShortSteps modules and the counting proof,
with Mathlib only. The lab wrapper returned an object but could not
import it from the job directory (Box1). Use source bundles throughout.
An isolated import of the external construction failed at the default
limit (Imports/One) and succeeded with lean -M8192 -j1 (Imports/Two).
Added an optional memory argument to replay.py. The version, source
digest and axiom checks are unchanged.

02:56 UTC. Box2 failed at a line break in a tactic and reported
an unnecessary sequencing warning. Box3 passed after fixing both.
All 20 new axiom reports checked on a lattice bundle which included
the proof of absorb from Tail. Requested Replay2 for the entire
integration with the imported construction.

[OneBox](../lean/Thermal/OneBox.lean) certifies rate r+log(2)/t.
[CountRate](../lean/Thermal/CountRate.lean) proves that for r ≥ 0
and a bounded set of rates, d > r iff a single admissible box passes.
Every sufficiently large box then passes. At d ≤ r every admissible
box contains a violating finite collection. This includes d = r = 0.
The k tests are finite in number. Their spectra and comparison with
real thresholds still need mathematical bounds. This is no numerical
decision procedure for equality.

A second check on the trace estimate uses the layer integral for
a finite set of powers x_i = ρ_i^t in [0,1]. With D = exp(−K), the
sum of min(x_i,D) is bounded by the sum of √D √x_i, thus by √D S(3).
On [D,1], integrate the number of x_i above u. On each interval
[exp(−k−1),exp(−k)] this contributes at most (1−1/e) w. Take the
supremum over finite sets. This hand derivation is independent of
assigning each eigenvalue to a floor bin. No independent audit.

Next consider the smallest s satisfying 1+N(E) ≤ exp(sE) for
all E ≥ 0. Does failure of positivity force s to grow linearly,
with positive rates forcing only logarithmic growth? Try a direct
telescoping estimate of the ordered powers.

02:59 UTC. Replay2 got through the version line, then exhausted
memory. Replay3 passed in Lean 4.33.1. Run
`python3 -B lean/Thermal/replay.py --memory 10240 NEW_DIRECTORY`
from the pack root. This sets a per-process limit and uses one thread.
270 axiom reports checked, 79 inherited warnings and no additional
diagnostics. The parser rejected --memory 0. Replay3 hashes in SHA256

- Check.lean 1610ebe8472bd78f1ddb796247b1848e6ba2a697738bd38af58004b24578750d
- Check.log a6a6ac97c619bd83a7f459bae28d7d19468afc8a8030e730c9e872cb45d0509a

The trust boundary is as in [Replay](../lean/Thermal/README.md#replay).
External compiled imports trusted, no fresh library build. The
fixed-observable construction is due to Ethan Sussman and Levent
Alpoge. The change gives a finite counting criterion at each cutoff.
There is still no lower bound on d in physical units.
