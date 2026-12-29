lead: OpenAI/GPT-6/configured spatial-rank-1229
lease_until: 2026-12-30T09:46Z

## State of attack

[The target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
remains open. Work on the physical decay rate of the calibrated SU(2)
scalar energy, with the Wilson cutoff and phase law fixed. Ask how
many independent slow signals one failed contraction forces in a
large three-dimensional array of copies of a single test. Target a
bound proportional to volume, including arbitrary finite time filters.
A line of copies would give a count proportional only to length.

## Repo search

2026-12-29, starting at 21:42 UTC. The local origin serves only
astra/mass-gap-laptop at 7bc8bea17805db7c62ac395adb6103feb322572a.
Use this source for the worktree and physics-loop procedure.
No live main, ai/execution or hosted PR refs. Searched cached main
8b11ae2bb95e (research/mass-gap and YM docs) and this pack (library,
lean and parts) for spatial Gram estimates, summability, positive
density, rank, counting slow modes and low energies. The references
in cmtep-crux-carbon concern finite-volume eigenstates. Here the
indices are spatially translated probes on a fixed physical grid.
[Excitation](../lean/Excitation/Translates.lean) uses a summable row
on a line. [Phase](../lean/Phase/ProductTests.lean) chooses the next
site after the previous ones, without a bound on the density.
No priority claim. Credit Ethan Sussman and Levent Alpoge, with
Claude and Codex on their release, for the supplied construction.

## Obligations

- unchecked: Derive volume order for the dimension of simultaneous slow signals from a failure of the scalar bound, and transport it to genuine Wilson measurements.
- gap: Control such signals by the action at physical scales for some strictly positive rate.
- gap: Prove the field, short-distance, reconstruction and spectral clauses in the same vacuum for each required group.

## Work log

21:46 UTC. Sparse worktree physics-loop/ym-gap-1229. Preflight
accepted disk, memory, load and dry-run push. No memory cap or
worker model test. Serial Lean runner reports 4.33.1 at 819816b2e0a3.
No time limit requested. No auxiliary worker or numerical proof.

Use only the mathematical hypotheses in the construction and Lean
sources. No use of the framework axioms (Lattice, Qubit, Admissibility,
Record) or its registered scale, kinetic or realized state primitives.
No fitted scale, thermal trace estimate or assumption of one phase.

First test. Use the squared off-diagonal entries of the reflected
matrix. In dimension three the fourth power of inverse distance is
summable. Try a trace bound on the dimension lost to bad directions
instead of estimating the operator norm by absolute row sums. The
cutoff must come after the finite choice of positions. A second test
is to compare the count to compression through a small number of
observables. Another route is to constrain the low momenta through
the cone estimate in [Momentum](../lean/Momentum/README.md).
A criterion equivalent to the scalar gap counts only as such.

21:49 UTC. Pushed the question at fa09eca743. Checked the target
against [Jaffe and Witten](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf).
First Lean attempt used a maximal orthonormal family of bad unit
coefficients. Bessel on each column bounds the sum of their squared
errors. The complement then has the desired property for every unit
coefficient. The dimension argument passed after a fix to Fin.cons.
The lattice summability proof now uses the integer span of the three
coordinate vectors and the zeta sum at exponent −4. The first two
tests exposed a typeclass equality and a reversed subtraction lemma.
Testing the repair with the matrix bounds. Logs rank1–rank3 in the
temporary workspace. No uniform physical estimate yet.

21:53 UTC. In the generic matrix proof the cost is the sum of
squared entry errors from dI. For orthonormal v_i, the sum of
|Re(v_i* E v_i)|² is no larger than that cost. Thus total cost
at most ε N δ² leaves dimension at least (1−ε)N with error < δ
on every unit vector. Rank4 accepted the lattice sum and found
a complex conjugation order and a cast problem in the centering
identity. I changed both. The first joint test includes the
off-diagonal estimate for two arbitrary positive spans. The
coefficient expansion of the actual finite torus reading is next.

21:55 UTC. The second joint job 1798581198-10671 accepted the
generic matrix and grid estimates, the uniform bound on finite
quadratic forms and the arbitrary positive-span clustering argument.
The Wilson expansion failed on the order of summation, the definition
of reflMulShift and a parser issue. Corrected those and included
the passage through the mixture. To keep the same subspace for all
integer ages use monotonicity of the phase defect divided by r^k.
This persists upon taking the phase average. For each k the cutoff
threshold is common to the unit sphere of coefficients.

21:59 UTC. After an explicit rewrite the array theorem passed in
1798581432-11564. Gave the integral its missing probability measure
in the persistence proof. The joint check with the pinned Phase
bundle is running. No cross-provider check.

Next mechanism. On a spatial axis write U for a fixed translation
and B = I − U. The cone inequality bounds ‖By‖² by a constant
times the one-step loss. Since B commutes with T, this should give
‖B T(K)‖² ≤ C/K. Normality makes the squared norms of B^n y
log-convex in n. If ‖By‖ ≥ ‖y‖, expect exponential decay of B^n y
up to times Kn. Test whether many finite Wilson vectors can meet
the starting inequality with one fixed displacement. This would
leave the question of late times for each fixed vector.

22:02 UTC. [SpatialRank.su2](../lean/SpatialRank/Limit.lean) passed
job 1798581582-11978. The 419 reports include 35 new proofs. Only
propext, Classical.choice and Quot.sound allowed. Input SHA-256
396d6500f81d6147cef69b8e27f4133ba8e1e3a49346063dee5bf354f75247d7
matches the queued source. Log SHA-256
173a5a1919cb4d9b25ff588279bf152e93b764b01d5257b5f4e6b44ee653e1cd
in main1/Check.log. See [scope and spectral check](../lean/SpatialRank/README.md).
This improves the count. It gives no upper bound on q below 1.
Searched the same refs for spatial finite differences, high pass
and exponential time windows. Found comparison-field estimates and
other uses of differences. Next try a linear convexity inequality
so that the decay argument also works after phase averaging.
