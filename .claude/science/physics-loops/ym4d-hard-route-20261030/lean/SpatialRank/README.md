# Spatial arrays in the SU(2) scalar limit

Run `python3 -B verify.py /tmp/new-result-directory` here with the
repo's Lean runner, Mathlib and the compiled fixed-observable construction.
The directory must be new. The script joins the local proofs to the
pinned source of [Phase](../Phase/README.md), saves the input and output
and checks each expected theorem's axiom report.

## Many slow probes

[Limit](Limit.lean), `SpatialRank.su2`, uses the same calibrated Wilson
limit as [Excitation](../Excitation/README.md). For a positive-time test
Z in the finite complex span, set

    D(Z,k) = ‖T(k)(I − T(2))[Z]‖²
    F(Z,k) = D(Z,k+1) − r D(Z,k).

Here T denotes reconstructed time translation. The time difference
removes constants in each phase. [Mixture](Mixture.lean) gives the
corresponding linear combination of finite torus readings.

Let q in (0,1] be the best squared one-step contraction factor over
canonical components, from [Phase/Optimum](../Phase/Optimum.lean).
For each 0 < r < q there are a single Z and c > 0 such that for each
ε > 0 and every sufficiently large physical spacing D the following
holds. Take **any** N distinct sites in the integer cubic lattice.
Let X(z) be the sum of the translates of Z to D times these sites,
with complex coefficients z.

* In each component there is a complex subspace of dimension at least
  (1−ε)N on which F(X(z),k) > c r^k for every unit z and every integer
  k ≥ 0 simultaneously.
* For the Wilson measurements there is a subspace of the same minimum
  dimension. For each fixed k the inequality holds at all sufficiently
  late cutoffs for all unit z in this subspace. The cutoff threshold
  may depend on the grid and k. Subspaces may differ between laws.

For a cube of side n in lattice units this gives order n³ independent
directions at fixed spacing. This counts probe directions. There is
no inference here about individual eigenvalues of a finite torus.
The theorem gives some r > 0 unconditionally. If all components lack
a gap, it applies to every 0 < r < 1. Conversely q < 1 would give a
gapped scalar component. Establishing that strict bound remains open.

## Why a volume count works

[Arrays](Arrays.lean) compares the quadratic form F on the array to the
single-site value times the identity, even for a test with arbitrary
finite time differences. At fixed r and Z the error matrix E has zero
diagonal and entries bounded by B / (D² ‖i−j‖∞²) off the diagonal.
The bound is uniform in k and component. Consequently

    ∑ᵢⱼ |Eᵢⱼ|² ≤ N B² D⁻⁴ ∑ₘ≠₀ ‖m‖∞⁻⁴.

The sum converges in three dimensions. [Rank](Rank.lean) uses Bessel
on a maximal orthonormal family with large quadratic error. As a check
by another derivation, compress to the Hermitian part (E+E*)/2.
Its Frobenius norm is at most that of E. Each eigenvalue of magnitude
at least δ costs at least δ² of the squared norm, so keeping the other
eigenvectors gives the same lower bound on dimension. Only the Bessel
argument is formalized here.

Apply this estimate once at k = 0. [Slow](Slow.lean) uses the Phase
persistence inequality for F to keep the subspace for all k. For
finite measurements, entrywise convergence on each fixed grid implies
uniform convergence over its unit sphere.
