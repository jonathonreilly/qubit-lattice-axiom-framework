# Boundary dependence and rough plaquettes

2027-01-01. Searched lean, library, parts and the cached main archive of
research/mass-gap and research/ym4d for squareSum, Gaussian domination,
chessboard, exponential moment, joint tail, conditional moment, bad
cluster, patch and related terms. Compared docs filenames on main.
The remote lists no pull refs. No hosted PR inventory or live main
available. Revisions in [the log](../parts/gap--patches.md).

* [Theorem GD](../library/gap-wpar-fable.md#31-setting-and-statement),
  lines 140–238, gives the product bound with exponent two, even sides at
  least four, by Gaussian integration and reflection. It already handles
  arbitrary plaquettes there. The transfer argument proposed here aims
  for a Lean proof on one layer, including periods two and odd periods.
* [Marked](../lean/Thermal/Marked.md) proves a second moment on all
  rectangles with sides at least two. [LinkJet](../lean/Thermal/LinkJet.lean#L42)
  gives a Gaussian Gram array. [LocalResponse](../lean/Thermal/LocalResponse.lean#L12)
  charges exceptions to visible functions. The conditional copies need
  the estimate after erasures. [LocalFloor](../lean/Thermal/LocalFloor.lean#L14)
  precludes a vanishing total at fixed physical times under Rich.
* Web search on four-dimensional Wilson weak coupling, Yang–Mills
  pressure, Gaussian domination and reflection positivity. [Jaffe and
  Witten, page 6](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf#page=6)
  supply the goal. Finite-volume positivity alone leaves the limit
  open. No outside proof or constant imported. Credit for Gaussian
  domination to Fröhlich, Simon and Spencer, and lattice reflection
  positivity to Osterwalder and Seiler, as in the GD note.

## Interacting strips

Following the squared trace example, I searched the same default branch
at 498862ac88 for adjacent columns, conditional column contraction, free
colours, cut exchanges and good layers. In particular I compared
[the fixed-exterior comparison](../library/gap-blockstep4-astra62.md#adjacent-columns-and-the-remaining-normalization),
lines 196–226, with its conditional one-column version at (17).
For m columns it pays exp(2mβ) in the temporal ratio. The result
below uses the Wilson distribution of exteriors, and a spatial
plaquette at each free link with its three other links held fixed.
It concerns conditional expectations. It gives no uniform relative
comparison of partition functions.
