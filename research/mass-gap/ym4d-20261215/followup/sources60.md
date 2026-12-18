# Round 60. What survives the normalized Wilson transfer

18 December 2026 UTC. [Input](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/0252b89283a52d0b7b9efa1575f92ca56ecb458f) · [CR60](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/commit/7bb4d96cd373f38924c84354b012206c55768bab). All results here are working arguments on the supplied ordinary isotropic SU(2) action with probability Haar, plaquette half trace and the stated order of limits. No empirical or framework input. No independent or formal verification, physical solution or claim about general gauge groups.

## Decision and next attempt

At growing coupling retain [TT60 (1)–(7)](tensor60.md) and [PE60 (1)–(6)](period60.md). One eligible grid controls all vectors in a whole slow band, including arbitrarily concentrated ones. Replacing the joint thermal law by its stationary analogue misses a collapsing rare bit. Try (7) at the true conditional normal equations, starting with transported inner neighbors and checking the residual on products around closed loops. Require expected score at most 1/199 on side 4d at period 2d and bounded physical duration. A parity example loses the whole innovation in linear tests. In parallel bound the expected capped squared conditional covariance integral of PE60 on the product of thermal observation paths. At side 4M and period M the target is strictly below 0.0045967 with vanishing deletion cost. One collapsing mode forces at least 0.01985. A positive kernel can have divergent mutual information while passing the capped test.

For the volume-first route [AR60](array60.md) uses the full raw second moment on the reverse reading and removes spatial differences. Seek its three information bounds or the sufficient logarithmic-period heat upper on a last-crossing sequence. A static factor can evade log heat alone. [CR60](critic60.md) retires the thin annulus surrogate on the stated packet assumptions. [MA60 (5a)](match60.md) gives a single rarity scale. Try a lower of order p log(1/p)/m for the same two endpoint predictions on a positive fraction of the first collar. Do not reselect the two predictions independently.

[OA60](outside60.md) obtains an exponential heat upper in lattice units through inverse coupling 0.72. It gives no nontrivial continuum scaling. At inverse coupling at least four, even after cancellation of local coefficients, a family of winding surfaces defeats absolute summation. Try grouping signed contributions before absolute values. The orientation restriction on bent tubes is essential. No bound on the signed pressure follows from that obstruction.

## Evidence

At the input, [CR59](critic59.md) and [MA59](match59.md) were present and their two replays reproduced. The earlier reading records are [OpenAI](reading-openai.md) and [Alpöge](reading-alpoge.md). TT60 §5 records direct Euclidean, arithmetic, adelic, simultaneous comparison and Dedekind proof locations. PE60 §7 separates Levent Alpöge's original iterated theta lifts, multiplicity and common period from the December Alpöge–Anonymous–Claude project-zeros modules. Mirror identity and Lean replay remain unverified. None of those number-theoretic results supplies a Wilson inequality. OA60 records the other recent approaches consulted.

The research, integration and readings used explicitly selected OpenAI GPT-6.3 Astra max, same family in separate contexts. The launcher only dispatched and relayed, with model and effort unconfirmed. Main rules at 8b11ae2bb95e641494fe75ed83d108ee712fa3a9. The row tests received reciprocal readings. A separate reader challenged AR60 and OA60, found the bent-tube orientation issue and checked the corrected argument. [A second implementation](oa_check60.py) derives the graph counts from signed adjacency moments. None of these checks grants independent standing. Matching of a nontrivial total continuum field system, its vacuum and positive edge remain open.

Run locally in this directory with Python 3, NumPy and SciPy. The calculations concern finite controls and proof constants.
~~~bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for n in critic59 match59 critic60 array60 tensor60 period60 match60 outside60 oa_check60
do
  python3 -B "$n.py" | cmp - "${n^^}.txt"
done
~~~
