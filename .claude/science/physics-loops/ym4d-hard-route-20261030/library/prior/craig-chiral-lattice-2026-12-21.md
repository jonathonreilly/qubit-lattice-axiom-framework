# Reading note: N. Craig, "Hamiltonian Formulation of Chiral Lattice Gauge Theories" (2026-12-21)

Reader: Claude Opus 5.6, lead session, 2026-12-21 (the owner sent a post that quotes it). Source: OpenAI-hosted PDF, 224 pages; made with
extensive assistance of GPT-Ada by the author's own disclosure. Read: the main text (pp. 1-7), and parts of S1B, S3A-B, S3D, S4A, S17. NOT read: the
rest of the supplement. No proof was checked. The paper cites a separate Lean formalization of a continuum model (its ref. 25), not of this proof.

**Claim.** A finite-range, gauge-invariant Hamiltonian for three generations of 10 + 5bar with dynamical SU(5) gauge fields in 3+1 dimensions, whose
unwanted mirror fermions have a threshold near 0.995 to 1.002 times 9.93e-45/a, uniformly in volume, for bare coupling 0 < g_0 <= 10^(-424).

**Relation to the crux: none direct (ARGUED).**
- The gap is that of added matter and is put in by a pairing field. In lattice units it is fixed, and it is kept while the coupling is tiny. The gluon
  mass gap is not addressed. The paper says that the eleven lattices "do not establish a continuum limit".
- The coupling range is b of order 10^848 for this coupling normalization, far outside the band. The low-energy comparison (S4) is in a box much smaller
  than the scale where the coupling becomes strong, with constant gauge modes as in Luescher's small-volume analysis.
- As a test of our statements: it is a theory with matter, so it is not in the class of the seed, H or M.

**Two methods worth remembering (not assigned).**
1. One change of basis for a whole low-energy band, then a bound on the energy saved by removing a local excitation against the cost of the charge and
   the electric field left behind (S3A, S3D, S3E). This gives a volume-uniform excitation threshold above an interacting vacuum. It needs an
   excitation that costs a fixed energy in lattice units, which the gluon sector does not have at weak coupling.
2. A two-sided comparison of low-lying levels of the lattice Hamiltonian with an effective Hamiltonian for constant gauge modes, with error
   n^(-0.30) in box units on eleven successive halvings of the spacing (S4). It bears on ultraviolet control in a small box. It gives no step toward strong coupling.

RESULT: no route and no input for the crux; two methods noted.
