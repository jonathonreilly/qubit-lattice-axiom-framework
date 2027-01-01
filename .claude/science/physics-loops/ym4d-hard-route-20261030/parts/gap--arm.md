lead: OpenAI/GPT-6/configured arm-7iPDC5
lease_until: 2027-01-01T08:13Z

# The one-sided Wilson observable

## State of attack

Started 1 January 2027 at 05:11 UTC, no user deadline. Base
963c58d17200d525b256e2a1542f6ae352e5c1a7 on astra/mass-gap-mini.
Working toward [G](../library/cmtev-contract-r8.md#01-done-the-clay-contract).
The full construction and the gap remain open. This attempt tests
a dynamical estimate for a finite periodic SU(2) Wilson measure.

## Obligations

- gap: Prove [Cheap](../lean/oblique/RecoveryAverage.lean) for a physically
  matched block, with the same normalization at every height.
- gap: Realize the hypotheses of [spectral_of_mean](../lean/oblique/RecoveryMean.lean)
  together. Construct the full theory, curvature fields and short distance
  laws in the same phase for every required group.

## 05:13 UTC · First test

The [last step proposed](gap--scale.md#remaining-work) concerns the
uncontrolled term in [upper_eq](../lean/oblique/WilsonShearRestriction.lean).
First compute the projection of that exact one-sided observable and
its adjoint on separated supports. Keep the slope and both orientations.
Try to bound the resulting Wilson correlations by differences of
positive quantities at successive distances. Success requires a
relative estimate through refinement. A bare bound leaves Cheap open.
Also test a conditional variance decomposition and the continuum
relation between the heat test and the spectrum. No replacement of
the Wilson measure by an arbitrary positive kernel is allowed.

Searched with rg for clover, shear, score, extra arm, Ward.signal,
stress tensor and energy-momentum in lean, parts, FINISH, open-core,
l17c and the SA index. The [port map](../library/port-map.md#0-four-facts-that-shape-the-map)
quotes CA-I 2706–2710 on the scope beyond Theorem 0. The index
entry 10.4:lem-diagonal-stress concerns diagonal stress. Here the
observable is off diagonal. The [Clay statement](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf)
and a search for lattice Ward identities serve only as context.
No fitted constants, extra axioms, gap assumption or input from the
separate Lattice, Qubit, Admissibility, Record framework or its
scale, isotropy and realized-state primitives enter the attempted estimate.

Only the named campaign branch is available on the local mirror.
No main, planning branch, PR inventory or vocabulary YAML. Direct
methodology retrieval failed. Checked cached workflow, references,
premise registry and lab tools by object ID against the base tree.
Branch lock and machine preflight succeeded. Model floor untested,
ulimit unavailable. Lean 4.33.1 runs serially with a 7000 MB cap.
Logs and scratch in /tmp/ym4d-arm.7iPDC5.
