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
