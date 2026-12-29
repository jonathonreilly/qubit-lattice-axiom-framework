lead: OpenAI/GPT-6/configured spatial-rank-1229
lease_until: 2026-12-30T09:46Z

## State of attack

[The target](../library/cmtev-contract-r8.md#01-done-the-clay-contract)
remains open. Work on the physical decay rate of the calibrated SU(2)
scalar energy, with the Wilson cutoff and phase law fixed. The [proofs](../lean/SpatialRank/README.md)
give a volume count of slow probes, time moments, persistence of
the exponential threshold and separation of early and late rates.
There is now a specific sufficient bound on finite Wilson sums at
small spatial differences. The change of normalization is open.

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
- unchecked: Estimate decay of finite spatial differences through a growing interval and on large subspaces.
- unchecked: Preserve the exponential threshold in every finite spatial difference order and separate arbitrarily fast early steps from late violations.
- unchecked: Isolate a sufficient sum bound for Wilson readings and an equivalent condition that also uses all components.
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

22:06 UTC. Pushed 133af0f546. In power3/Test.log Lean accepted
the recurrence after adding the missing equality ‖U²v‖ = ‖Uv‖.
Put e(n,t) = ‖T(t) B^n v‖². Then e(n,0) is convex in n. A single
step costs at most C times the loss e(n,t)−e(n,t+1), with C=2(2+N).
Summing b steps and iterating k times gives
b^k e(n+k,bk) ≤ C^k e(n,0). If e(0,0) ≤ e(1,0), convexity
lets us use e(n+k,0) on the right. This yields both a 4^(-k)
bound for b=4C and a high power for large b. Testing the actual
test vectors with the merged Phase and Momentum dependencies.

22:10 UTC. Job 1798581939-13619 accepted the recurrence and
the joint import, with a failure in the spatial translation of
a difference. I changed subtraction on the positive span to
addition with coefficient −1 and an explicit class identity.
Testing against a local compiled prefix of the combined check.

Possible test of the limit of this method. Assume all components
lack a gap. Given a proposed rate close enough to 1, add a small
copy of the uniform slow witness to each rapidly decaying order
n. At time bn the fast contribution is bounded by (C/b)^n times
the original energy. Take b large enough for the added signal to
dominate by time bn while preserving rapid early decay. A strict
positive defect then persists. This would demonstrate the failure
of a finite window inference on these same measurements under the
gapless hypothesis. No assertion that the hypothesis holds.

22:13 UTC. The remote runner compiled ArrayBase.olean but its Lean
search path did not include the job directory. Used the whole source
for main3. A stronger idea for individual time steps follows.
For B = I−U the subspace of x with bounded ‖B^m x‖ is closed by
convexity of the squared norms. T(t) preserves this subspace and
its orthogonal complement. Injectivity therefore means that T(t)
cannot take an unbounded orbit to a bounded one. For any fixed
finite list of lags, compactness of the component space should
give one order past which all differences raise the norm at each
lag. The cone inequality would then control every one-step ratio.
There is no bound yet on the order as a function of the lags.

22:17 UTC. In main3 the recurrence, integration and passage to
finite readings checked. Corrected the initial phase proof, the
integral of a sum, the finrank coercion and two reducibility
issues. Compiled the pinned prefix and used Lean's module setup
to resolve that local import for waves5. It accepted the 27
reports for the additions including the closed-subspace argument.
Replaying the whole source with the step-by-step bound now.
For the late signal it should suffice to add a small spatially
distant slow test. Any negative defect of the early test at age
k is bounded below by r^k times its initial defect. A positive
one at s > r eventually dominates uniformly over the components.

22:19 UTC. [SpatialRank.su2_windows](../lean/SpatialRank/Wilson.lean)
and [finite_horizon](../lean/SpatialRank/Rates.lean) passed full
job 1798582604-17246. All 533 axiom reports accepted including 39
additional proofs. Input SHA-256
a098c2ee9531a7c65cef04d361f7324196c0d9ab02852b452f151b7cb2ec2186
matches queued source. Log SHA-256
3aac100da26c55acfdcd77dd345acd45d5cabb0229871a3825af8cda9b39f478
in main4/Check.log. See the [bounds](../lean/SpatialRank/README.md).
In particular the order of the probe can depend on the horizon.
The order of quantifiers is too weak for a mass. Testing a
separation of early and late steps using one finite probe.

22:22 UTC. Pushed the window result at c48a880ed3. In main5
job 1798582759-17978 the same-test early and late result passed.
543 reports. Queued SHA-256
31f605d451ac0fd51cc7776fa2db7a3e1b8e607da933c9f0dc4dda68a6681255
and main5/Check.log SHA-256
507deff49d3a9c82333cf9a6d4ffc1aa4fcc5c67044c5c98ce74864df463fe62.
Next test a sharper statement. For a fixed positive integer N the
step factor threshold of every probe should be unchanged by B^m.
Indeed, if the difference has a geometric envelope, its sum over
j consecutive translates has one with prefactor j². Log-convexity
removes that prefactor. As j grows, clustering at displacement
jN gives twice the original energy at each fixed time. This avoids
any exchange of the limits in time and displacement.

22:26 UTC. Main6 failed at the zero displacement simplification
and an extra rfl. Repaired those. Submitted main7 with the fixed
test formulation. A separate estimate may strengthen the power
bound. Sum the cone inequality against choose(t+n,n) and apply
summation by parts. This should control the entire nth time
moment after n+1 spatial differences by C^(n+1) times the initial
reading, uniformly over all tests. The pointwise bound alone
would allow a harmonic divergence.

22:28 UTC. Threshold and its four preliminary proofs are clean
in main7. Errors remain there in the separate argument that chooses
a single initial test across all horizons. Gave Lean the order-zero
identity before expanding translated sums and explicitly simplified
the pointwise negative. In the moment bound fixed two indices of
Pascal's identity. Testing the combined statements in main8.

22:32 UTC. Pushed 139288c031. Main8 passed job 1798583305-20928,
570 reports. Input SHA-256
6593d37b4cb5231497d793bd175b020337c36d9d7554594f520a0a78c6eba5f6
matches queued source. Log SHA-256
503cc24353d6b1c71ea0ce81ca0b68a15967b1c937a214a7250ae405eb532315
in main8/Check.log. [Moments](../lean/SpatialRank/Moments.lean)
applies to arbitrary tests. One test per r below the optimum
keeps a late violation through every finite spatial difference
order, despite the polynomial bounds. See the [spectral check](../lean/SpatialRank/README.md).

The fixed early factor above need not be below q. A different
construction could make the early factor arbitrarily small.
Use [Phase.product_seq](../lean/Phase/ProductLimit.lean) at the
last two lags. A common strictly contracting test at one age
can be multiplied by very distant copies. Compactness should
control all phases at once. A sufficiently small ratio for
the raw norms implies a small ratio for their second differences.
Then apply the already checked superposition argument.

22:39 UTC. Pushed 3a44551555. Main9 failed when choosing points
consumed the positivity hypothesis later needed for the product
argument. Passed a copy to choose. The isolated finite sums passed
in narrow1. Main10 passed job 1798583775-23338, 588 reports.
Queued and local input SHA-256
66dc1908a8ea6c1548ee28ffff82cf1a3a0db75fde8dc918c2ffad0d39685add
and main10/Check.log SHA-256
1f0e91087ad4c2fd37774bc3f606c9fca672183397ac10580226bcea9415785e.
[Separation](../lean/SpatialRank/Separation.lean) proves the
arbitrarily fast early bound for each fixed horizon. [Criterion](../lean/SpatialRank/Criterion.lean)
proves a characterization of the existence of a gapped scalar
component using finite sums at late times. Testing the sufficient
condition in terms of Wilson readings alone.

22:42 UTC. Main11 passed job 1798583943-23953, 592 reports
including 133 new proofs, only propext, Classical.choice and
Quot.sound allowed. Queued and local input SHA-256
0deceb9eab3a0b9d452722f995658b4adf65b00cbc11af94ac415af8337956a2
and main11/Check.log SHA-256
bcdd42cad0f110fd13397a7e73c301827a1d71b4659d08e055f95d06f2d61684.
[Test](../lean/SpatialRank/Test.lean) needs a fixed N and δ
before the test, but allows choosing the order after it. The
quantitative rate is −log(r)/2. The cheap vortex and signed
trace approach [§4a](../library/opus56-twisted-growth.md#4a-a-second-number-that-takes-interacting-worlds-with-it-double-all-four-sides-of-the-twisted-cube)
would require physical control of the neutral trace. I have
no upper bound of this kind to apply here.
