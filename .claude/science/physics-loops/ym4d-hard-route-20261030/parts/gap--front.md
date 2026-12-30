lead: OpenAI/GPT-6/configured front-20261230
lease_until: 2026-12-30T13:30Z

# Wilson correlations at the outermost layer

## State of attack

2026-12-30 03:30 UTC. Continue on astra/mass-gap-mini from
f2b4d4de45b75a1e0817e2a9ec7654f03672f4fa. No user deadline.
Use [contract §0.1](../library/cmtev-contract-r8.md#01-done-the-clay-contract).
Need E, F, S and G in the same vacuum for every compact connected
group with simple Lie algebra. [Port map F1](../library/port-map.md)
places G beyond CA-I Theorem 0. No endpoint or queue change here.

## Obligations

- gap: the physical Wilson estimate in [§8](../library/oblique-fold.md#8-alternating-conditional-expectations-at-fixed-physical-spacing),
  or a sufficient bound for the signed pair itself.
- gap: construction, field and stress identification, common
  normalization, charge estimates and physical spectral transfer.

## 03:30 UTC · Static test at the last cut

[The previous attempt](gap--sweep.md#0325-utc--verification-and-next-test-on-the-minimal-grid)
asks about the error of an odd estimator H outside the open strip
(r,s), r=(4+2j)b and s=r+b. It uses the density transported for
j sweeps. I will try to remove that transport exactly. Write f for
the prediction at 4b and q for the response keeping just r,s.
The proposed finite bound for every grid and every such H is

    exposure(j) ≤ E[f²(1−q)²] ≤ E[f²(1−H)²].

Project f²H onto just r,s. It should still be odd there. For
the first inequality use q as the test at the moving boundary.
Since its error uses only r and s, every preceding update should
preserve the expectation against that error. Check this on a sign
chain, including the first cut where the invariance can fail.
This tests the positive product method only. It gives no sign or
decay of the stress pair by itself.

Next pursue signed decay. Use propagation of the two reflections
in §8 to localize the signed source on the diffusive scale. Test
against critical chains and compare the resulting cost with the
fourth moment criterion. Also try radial steps of variable width
to avoid comparing whole surfaces at a fixed separation.

Searched the branch with rg for transported weights, conditional
signs, pathCost, sweep propagation and strip_odd in the gap parts,
Lean, library, the CA index and the open lists. Found the strip
and contact results above. The search of the literature on lattice
decay supplied no premise. No claim of novelty. No fitted input,
framework axiom (Lattice, Qubit, Admissibility, Record) or registered
primitive (scale, kinetic isotropy, realized state) used here.

The local origin advertises only this branch. No main, planning ref
or live PR inventory. Direct workflow reads failed in the partial
clone. Checked local copies under /tmp/ym4d-slab-sign/docs against
the branch blobs before use. The cached lab preflight with the
matching lock module passed the machine and push checks. No model
floor check, no ulimit cap. Use this part lease, the serial Lean
wrapper and /tmp/ym4d-front for local builds and logs. The vocabulary
YAML is missing. Work here remains research on this branch.

## 03:34 UTC · First check and the cross term

[checks/oblique_front.py](../checks/oblique_front.py) summed all
1024 paths of a five-site chain with an odd sign and a second sign
per site. The second sign sets the next bond. After one sweep from
site zero the weighted error for q agreed exactly at r=2 for both
choices of s>2 and both couplings. At r=1 the error changed in all
six comparisons. Direct summation also gave a positive excess
E[f²(H−q)²] for the chosen H and exact equality with the difference
of errors in all ten cases. See log/front1.log. This check uses
another law and does not supply the Wilson estimate.

For the algebra, take Y=g(H−q) with g nonnegative, even and supported
off the open strip. Its projection to the endpoints is odd. Exchange
at r and test against 1 and q to get E[Y]=E[Yq]. Hence the difference
of weighted errors is exactly E[g(H−q)²], even for continuous weights with zeros.
Lean checks in progress. For development I checked 161 heat and
oblique source digests against the previous run's grouped manifests
and used the prior individual module cache.

## 03:36 UTC · Static estimate proved at every cutoff

Lean 4.33.1 accepted [WilsonFront](../lean/oblique/WilsonFront.lean)
and [WilsonStripError](../lean/oblique/WilsonStripError.lean).
See log/WilsonFront-2.log and log/WilsonStripError-1.log. The first
front build and Joint1 needed explicit coercions, qualification of
Fold.shift and a rewrite at the initial projection.

Orbit.front proves exact equality of the two weighted pairings
for any continuous test supported from (4+2j)b out. For each half
sweep, add the exterior temporarily to the conditioning mask.
The last preserved layer shields the interior, so the projection
stays the same. Its pairing with the exterior test also stays the
same. Iterate this identity. In Orbit.strip_bound use the test
(1−q)² at r=(4+2j)b and any grid layer s≥r. Orbit.strip_optimal
proves the exact identity at 03:34 for s>r. Taking g=f² gives
Orbit.strip_error and the proposed bound at 03:30 for every grid.

The source fourth moment and time evolution have both disappeared
from this test. Cross correlations under the original Wilson law
remain. No bound on the size of the optimum as b grows follows here.
The five axiom reports in the individual passing logs use only
propext, Classical.choice and Quot.sound. No separate provider review.

Try to improve the additive lower bound in Orbit.exposure_lower.
For a mean loss u one expects an exponential lower bound on the
product by Jensen's inequality. This would require a logarithmic
sum of the static errors for the positive product criterion.
