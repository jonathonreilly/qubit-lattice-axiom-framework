lead: OpenAI/GPT-6/configured boost-20261231
lease_until: 2027-01-01T01:00Z

# From spatial charges to the energy projection

## State of attack

Started 31 December 2026 at 23:40 UTC. The branch astra/mass-gap-mini
and its local origin agreed at b04bb7cf5a94cccf02db7844069e923df9feabf6.
No user deadline. Research on [clause G](../library/cmtev-contract-r8.md#01-done-the-clay-contract).
The Yang–Mills problem remains open.

## Obligations

- gap: derive the threshold field of [Axis](../lean/heat/StressCharge.lean)
  from local implementation on the full vacuum space and spectral theory.
- gap: prove the corner estimates in Rotation for the same fields.
- gap: identify the continuum shear and prove the matching and decay
  in [gap_of_thin](../lean/oblique/WilsonShearSingle.lean).
- gap: construct E, F, S and G together for each required group.

## 23:43 UTC · Decision and prior work

The [shear log](gap--shear.md#remaining-decisions) leaves the passage
to all states open. The axial threshold implication is an input in
[the heat argument](../library/heat-stress-charge.md#3-a-finite-criterion).
This is beyond the one-field construction and the original CA Theorem 0
as described in [the port map](../library/port-map.md#0-four-facts-that-shape-the-map).
The Lean fixture does have a Poincaré representation and a projection
valued measure in Reconstruction.MinkowskiSpace.WightmanTheoriesOfOneHermitianScalarField.
I will work directly with those definitions.

[AT.1](../ym4d-fresh-attack-b-astra63/build.md#L4125) uses a first
moment and the vacuum curl threshold. The [rotation proof](../library/plan-2533-H-astra63.md#L327)
uses a wave equation to propagate a commutator support exclusion.
I want to test a different sufficient hypothesis. Take the vanishing
corner on the **full** space. Try to control a growing translation
charge against low energy vectors by smearing in time and use only
one spatial direction. This changes the domain required of the
[preparation bound](../ym4d-fresh-attack-b-astra63/build.md#L3947).
A bound on a curl cyclic subspace alone would leave a gap here.

First prove the kinematic step. For a spatially invariant vector, take
a small boost and a spatial displacement chosen so its boosted time
component equals a fixed t. Compare the matrix element before and
after this displacement and let the boost go to zero. Test against
the actual energy projections. No assumption of a gap, isolated
particle, joint spectral density or nonzero momentum eigenvector.

Search covered local Lean sources, the fixture, FINISH, open-core,
l17c, open-registry and the notes above. The [Jaffe–Witten statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
p. 6 fixes the spectral target. A search on local charges and time
smearing also found [hep-th/0301111](https://arxiv.org/abs/hep-th/0301111).
Context only. No theorem imported from the search. No open PR inventory,
main or ai/execution in the mirror. The methodology blobs were missing
here. Used the local methodology snapshot at 72bfea1c6181f50f7460b160146fe87e6921645e
for research procedure and the existing part format. No lab scripts
available in this checkout. No change to shared registries or standing.
