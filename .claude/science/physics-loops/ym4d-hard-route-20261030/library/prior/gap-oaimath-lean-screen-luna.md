# Repo search

Reading research note, pinned checkout `de5c331b5edcfda760e5c7053d83ff9dd8b7fd39`; this is not an audit and grants no status.

The lead's task-provided prior screen is FINISH row 1989 / `library/gap-oaimath-screen-luna.md`: it screened OpenAI/math preprints and yang-mills-group material, not OpenAI/math's Lean library. Its nearest analogues (Haldane purity-to-gap and exact-arithmetic certificates) are source leads only, not imported results.

I read `library/prior/repo-search-2026-11-08.md`. It searched `origin/main` and PR branches #10114, #10133, #10134, and #10141 for YM proof lemmas, including prior snapshots; it does not name OpenAI/math Lean files or a candidate theorem in that library. The task supplies no “Repo prior work” file list. This checkout is pinned at `de5c331b5edcfda760e5c7053d83ff9dd8b7fd39`; no additional named upstream file was given to fetch and inspect. The existing gap chain and consumer are the task-specified local work, not hits from the lead's search digest.

The repository's `docs/ai_methodology/SCIENCE_WORKFLOW.md` is not present in this sparse checkout. I read the lane's `GOAL.md` computation rule and the requested `FINISH.md` sections. I also checked for an existing `library/prior/gap-oaimath-lean-screen-luna.md`; none existed.

## Scope and plan

Screen only the public OpenAI/math `lean/` library at the pinned commit obtained below. Row 1989's preprint findings are not treated as Lean sources. All fetched repository material is outside this checkout. Exact Lean proof terms, if any, are reusable formal artifacts only under their actual toolchain, dependencies, imports, and trusted base. A candidate with `sorry` or added axioms is not a closed proof for this task. No build is planned unless a narrowly useful file can be checked cheaply. This is a reading screen, not a proof or audit; no status changes.


## OpenAI/math source identity and inventory

The public GitHub `main` commit resolves to `231fff3d84657fd4e36282e32c099d048bbe6b68`. I used the GitHub contents/tree API at that commit; the repo-wide recursive tree is truncated by GitHub, so I counted each direct `lean/OAI/<subject>/` tree separately. It has **33** subject directories at this revision (the task estimate was “about 37”), not 37. Counts below are recursive `.lean` source files, not all files. The folder names and module paths describe each topic; OAI's top-level module is a collection of these formalizations, not one unified YM development.

| Subject folder | Lean files | Content |
|---|---:|---|
| `Algebra` | 2,117 | Groups, rings, fields, modules, and related algebraic structures. |
| `AlgebraicGeometry` | 24,364 | Schemes, varieties, divisors, cohomology, and arithmetic geometry. |
| `AlgebraicTopology` | 732 | Homology, cohomology, homotopy, and topological invariants. |
| `Algorithms` | 3,977 | Formal algorithm and complexity developments, including SAT and search. |
| `Analysis` | 29,386 | Real and functional analysis, PDE, and a concrete SU(2) spin/Haar/Schur development. |
| `ArithmeticGeometry` | 625 | Arithmetic schemes, heights, and rational-point problems. |
| `CategoryTheory` | 318 | Categories, functors, limits, adjunctions, and categorical algebra. |
| `Combinatorics` | 16,645 | Extremal, enumerative, probabilistic, and graph combinatorics. |
| `Computability` | 16,254 | Computability theory, reductions, and formal complexity results. |
| `DifferentialTopology` | 371 | Smooth manifolds, bundles, transversality, and differential topology. |
| `Dynamics` | 664 | Discrete and continuous dynamical systems and ergodic topics. |
| `GameTheory` | 303 | Finite and infinite games, strategies, and equilibrium formalizations. |
| `GeometricTopology` | 125 | Low-dimensional and geometric topology results. |
| `Geometry` | 14,602 | Metric, convex, Euclidean, and geometric structures. |
| `GroupTheory` | 4,193 | Finite and infinite groups, actions, and group presentations. |
| `Hierarchy` | 9,819 | Logical strength, formal systems, and reverse-mathematics hierarchies. |
| `HyperbolicObstruction` | 3 | A small focused development on hyperbolic obstruction examples. |
| `InformationTheory` | 339 | Entropy, coding, and information-theoretic inequalities. |
| `Internal` | 1 | One internal support module for the library. |
| `LieTheory` | 6 | A small set of Lie-theory developments; includes compact parameter integrals. |
| `LinearAlgebra` | 2,961 | Matrices, operators, eigenvalue bounds, and exact certificate replay. |
| `MathematicalPhysics` | 6,736 | Quantum many-body, Coulomb, Anderson, and related mathematical physics. |
| `MeasureTheory` | 2,999 | Measures, integration, convergence, and measure-theoretic probability. |
| `ModelTheory` | 42 | Structures, definability, and model-theoretic results. |
| `NumberTheory` | 29,314 | Elementary and analytic number theory, primes, and Diophantine topics. |
| `Optimization` | 1,528 | Convex optimization, certificates, and numerical bounds. |
| `Probability` | 12,971 | Gibbs measures, Ising and spin correlations, FKG/Ginibre, and limit laws. |
| `RepresentationTheory` | 3,322 | Group representations, symmetric-group modules, and unitary representations. |
| `RingTheory` | 536 | Commutative and noncommutative rings and their modules. |
| `SetTheory` | 1,018 | Ordinals, cardinals, forcing, and foundational set theory. |
| `ThreeFlat` | 1,683 | Three-dimensional graph and algorithm formalizations. |
| `Topology` | 1,288 | General topology, compactness, separation, and continuity. |
| `Yamabe` | 1,922 | Yamabe-type PDE, Sobolev estimates, and geometric analysis. |

## Lean versions and local consumer

OpenAI/math's `lean/lean-toolchain` is `leanprover/lean4:v4.34.1`. Its `lean/lake-manifest.json` pins Mathlib revision `d13f23b723b8a846827a245b89c10fc7d3f11612`. The local `lean/gapchain/lean-toolchain` is `leanprover/lean4:v4.33.1`; its `lakefile.toml` pins Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. Direct imports therefore fail first on the Lean version and dependency revision. Porting a declaration means adapting and checking it against the local dependency graph.

I read the local `GapChain/Wilson.lean` definitions of `SU2`, `linkHaar`, `haar`, `action`, and `partition`. The chain already defines compact matrix SU(2), normalized Haar measure, and a finite-volume Wilson density. The nearest exact local consumers are `GapChain/TheoremS.lean`'s `BoxSpectrum` and `gap_of_pow_bound`, and `GapChain/Stage3.lean`'s `vacuum_covariance` and `calibratedSpectralPropagation`. `GapChain/Transfer.lean` is the local transfer-operator development. This limits the reuse claims below to proof patterns or missing lemmas; it does not establish the physical bridge.

## Candidate source review

I searched the OpenAI/math Lean path index for the requested topics: Haar and compact groups, SU(2), characters, Peter–Weyl, Schur orthogonality, Gibbs and lattice measures, transfer operators and spectral gaps, reflection positivity and chessboard estimates, FKG/Ginibre, log-Sobolev and Poincare, cluster and polymer expansions, renormalization, Haldane gap, continuum limits, and exact certificates. The direct subject inventories show no named Yang–Mills, Wilson, reflection-positivity, Peter–Weyl, or spin-one Haldane development. A focused SU(2) spin-representation development does exist under `Analysis/Laughlin/Spin`; details follow. The most promising source files are below. I opened each named file before using it. A source search in these opened files found no `sorry`, `admit`, or explicit `axiom` declarations. I did not build the project or independently inspect transitive dependencies, so this is not a `#print axioms` audit.

### SU(2): normalized Haar and spin-representation Schur averages

This is the closest direct match found. In `lean/OAI/Analysis/Laughlin/Spin/TensorAction.lean`, `SourceSU2` is exactly `Matrix.specialUnitaryGroup (Fin 2) ℂ`. `lean/OAI/Analysis/Laughlin/Spin/Haar.lean` defines `sourceHaar` as Haar measure on the whole compact group and proves it is a probability measure. `lean/OAI/Analysis/Laughlin/Spin/Representation.lean` defines the finite-dimensional `sourceSpinRepresentation Q`, and proves it is a continuous unitary representation. It is built from the symmetric power inside the Q-fold tensor power of the defining two-dimensional representation.

In `lean/OAI/Analysis/Laughlin/Spin/Schur.lean`, namespace `OAI.Laughlin.Rotation`:

- `source_spin_commutant_scalar` says that any matrix commuting with every `sourceSpinRepresentation Q g` is scalar, with scalar `M 0 0`.
- `source_spin_haar_schur` states the exact twirl formula: `matrixIntegral sourceHaar (conjugateOrbit (sourceSpinRepresentation Q) M) = (Matrix.trace M / (Q+1 : ℕ)) • 1`.

In `HaarOrthogonality.lean`:

- `source_unequal_spin_haar_zero` has conclusion `rectangularIntegral sourceHaar (rectangularOrbit (sourceSpinRepresentation m) (sourceSpinRepresentation n) M) = 0` for `hmn : m ≠ n`.
- `source_equal_spin_haar_trace` has conclusion `rectangularIntegral sourceHaar (rectangularOrbit (sourceSpinRepresentation Q) (sourceSpinRepresentation Q) M) = (Matrix.trace M/(Q+1 : ℕ)) • 1`.

These are concrete compact SU(2) Haar and Schur-averaging results. They are much closer to the local chain than generic representation-theory files. They do not state Peter–Weyl completeness, a character expansion, or the Wilson one-bond convolution eigenvalue formula. The local `GapChain/Wilson.lean` uses the same matrix-subgroup definition of SU(2), so the group carrier is compatible in principle. The spin representations and trace averaging could support Haar-integral reductions in `Wilson.lean` or a spectral decomposition in `Stage3.lean`. The first practical blocker is the Lean/Mathlib revision mismatch; next, the Wilson kernel's character coefficients and its identification with the source spin basis still need proof. No source marker for sorry/admit/axiom was found in these opened files; transitive dependencies were not audited.

### Lie theory: parameter integrals

In `lean/OAI/LieTheory/Semisimple/Integration.lean`, namespace `OAI.LieTheory.Semisimple.Integration.Constructions.CharacterTriviality`:

- `hasFDerivAt_integral_compact` states that if `f` and its parameter derivative are continuous on `U × K`, with pointwise `HasFDerivAt`, then `p ↦ ∫ y in K, f p y ∂μ` has derivative given by integrating `f'`; `U` is open, `K` compact and measurable, and `μ` is finite on compact sets.
- `hasFDerivAt_weightedIntegral` and `contDiffOn_weightedIntegral` give the same pattern for a smooth complex integrand and continuous weight on a compact integration set.

These are proved with Mathlib's dominated differentiation-under-the-integral theorem. The file has no direct theorem about Haar probability on SU(2), characters, or Peter–Weyl. To use it for a finite-volume Wilson partition function, one must fit the product configuration space and its compact subset to the hypotheses, then prove smoothness in the chosen parameter. The local `Wilson.lean` already proves compactness and integrability, so this looks like useful regularity infrastructure. First blocker: Lean/Mathlib mismatch, plus the helper lives under a character-triviality namespace and uses manifold smoothness assumptions not yet connected to the local parameterization.

### Probability: covariance and correlation inequalities

In `lean/OAI/Probability/ClassicalON/GibbsCovariance.lean`, namespace `OAI.ClassicalON`:

- `doubled_covariance_identity` rewrites a covariance as one half of the integral over two independent copies of `w(x)w(y)(f(x)-f(y))(g(x)-g(y))`, for a compact second-countable Borel probability space and continuous real functions.
- `covariance_nonneg_of_doubled` turns nonnegativity of that doubled integral into a weighted covariance inequality, with continuous positive weight.

This is an algebraic proof template and could support a local Wilson covariance identity. It does not supply the hard positivity of the doubled integrand for the SU(2) plaquette action.

In `lean/OAI/Probability/ClassicalON/IsingGinibre.lean`:

- `ising_edge_covariance_nonneg` proves nonnegative covariance between any two finite-graph Ising edge energies when each coupling `b e` is nonnegative. The state space is Boolean spins; the proof uses a doubled-variable moment cone and positive couplings.

In `lean/OAI/Probability/ClassicalON/PlanarGinibre.lean`:

- `planar_edge_covariance_nonneg` gives the analogous edge covariance for a finite planar-angle model with nonnegative couplings.

In `lean/OAI/Probability/ClassicalON/FinFKG.lean`, `continuousFKG_fin` and `continuousFKG_pi` lift the abstract `ContinuousFKG` property to finite products. In `lean/OAI/Probability/FreeIsing/Estimates/InhomogeneousSpinChain.lean`, `covariance_mem_Icc` bounds the covariance of an inhomogeneous one-dimensional Ising chain between zero and a product of response slopes. These files have no direct SU(2) Wilson result. Their first obstacle is state-space and interaction mismatch: Boolean, planar-angle, and one-dimensional Ising models do not define the non-Abelian four-dimensional Wilson measure. The generic covariance identity is the least model-specific item.

### Mathematical physics: finite four-spin rational matrix certificate

In `lean/OAI/MathematicalPhysics/ContinuumCoulomb/Quantum/QuantumFourGapCertificate.lean`, namespace `OAI.ContinuumCoulomb`:

- `qmaFourProjectionRational`, `qmaFourPenaltyRational`, and `qmaFourGapRational` define rational `16 × 16` matrices. The gap matrix is the penalty minus four times the complement of a projection.
- `qmaFourGapRational_row0` through `qmaFourGapRational_row15` prove each row equals `qmaFourSymmetricRational`; `qmaFourGapRational_factor` combines the row facts into a matrix identity. The diagonal weights are `[8, 2, 4/3, 2, 8]`.

In `QuantumFourSpinCertificate.lean`, `qmaFourSpinRawAction_orthogonal` proves the listed raw spin-action vectors are orthogonal to the singlet projection, and `qmaFourSpinRawAction_eigen` proves they are eigenvectors of the penalty with eigenvalue four. These are exact rational finite-dimensional matrix statements. The row proofs use `fin_cases` and `norm_num`; the certificate source uses exact rational values. The opened source has no sorry or extra axiom marker. This is compatible in proof style with the owner's computation rule when compiled and checked by Lean's kernel, with Lean and imported Mathlib as the trusted base. I did not build it here, so I report the source proof terms, not an independent successful kernel run.

This is a four-spin finite matrix calculation from the continuum Coulomb quantum section. It is not a transfer matrix for the local Wilson action, nor a volume-uniform or continuum spectral-gap result. It could serve as a small exact-certificate pattern for a finite local block only after a model-matching construction. First blocker: the object and state space differ, then the toolchain mismatch.

### Analysis: spectral gap proof shape, not the YM theorem

In `lean/OAI/Analysis/Laughlin/Fock/SharpGap.lean`, namespace `OAI.Laughlin.Fock`:

- `physical_fock_square_uniform_sharp` proves an eventual uniform quadratic-form lower bound for the Laughlin Fock Hamiltonian, for every `γ < gammaStar`.
- `physical_fock_eigenvalue_gap_uniform_sharp` derives that every nonzero eigenvector has eigenvalue zero or at least `γ`.
- `physical_fock_kernel_distance_uniform_sharp` turns the gap into a distance-to-kernel estimate.

In `lean/OAI/Analysis/Laughlin/Fock/LaughlinGap.lean`, `sharpMainTarget_of_haldane` derives a Laughlin-state distance bound from `HaldaneKernelInput`, an explicit assumption that identifies the zero-energy antisymmetric vectors. This is a fractional quantum Hall/Fock-space proof, not the spin-one Haldane chain. The transferable part is the sequence “quadratic-form bound → spectral gap → distance to kernel,” which resembles the abstract consumer in local `GapChain/TheoremS.lean`/`Stage3.lean`. It does not provide the Wilson model-specific bound or identify its vacuum. First blocker: distinct operator and Hilbert-space definitions, then the dependency mismatch. No source marker for sorry/admit/axiom was found in these two files.

### Other screened candidates

- `lean/OAI/RepresentationTheory/SpinAngle/Core.lean`, `TypeAngle.lean`, and `Compression.lean` concern symmetric-group/Young and unitary representation constructions, projection angles, compression, and quantum-information inequalities. They do not state SU(2) Peter–Weyl decomposition or Schur orthogonality. The word “spin” here is not a physical spin chain.
- `lean/OAI/MathematicalPhysics/Anderson/Certificates.lean` develops Anderson tight-binding/disorder and finite-torus spectral material. It is not a gauge-field or Yang–Mills construction.
- The `MeasureTheory` and `LieTheory` path inventories did not expose named Haar/SU(2), log-Sobolev, or Poincare results beyond the compact integral helper above. The `Analysis` inventory did not expose a YM reflection-positivity, polymer, or renormalization module. This is a path and candidate-file screen; it does not prove that no broadly named theorem elsewhere could be adapted.

## Sussman–Alpoge outline cross-check

I read `library/sa-index/README.md`, the chunks around Wilson/Haar and Peter–Weyl/transfer, and the relevant entries in `library/sa-index/obligations.md`. The index points to the downloaded outline at source lines 2094–2110 for finite-volume SU(2) Wilson DLR/reflection invariance; 2197–2243 for the one-bond convolution, Peter–Weyl projections, and Bessel eigenvalues; and 2315–2335 for the gauge-averaged transfer operator and trace-class partition formula. I read those cited outline ranges. They provide a mathematical source model for comparing the Lean inventory; they are not Lean declarations and do not close local proof obligations.

The outline's index also identifies polymer-criterion and continuum-tightness obligations. The indexed outline describes candidate ingredients, but the index is not a proof check. These claims are credited to Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of the outline text. I fetched the full outline and CA-I account once into the task scratch folder, as requested. I used only the cited outline excerpts and the CA-I index for this screen; I do not claim a CA-I proof result.

## Ranked reuse list

1. **SU(2) Haar/Schur averaging** — `sourceHaar`, `source_spin_haar_schur`, `source_unequal_spin_haar_zero`, and `source_equal_spin_haar_trace`, from `Analysis/Laughlin/Spin/Haar.lean`, `Schur.lean`, and `HaarOrthogonality.lean` (with definitions in `TensorAction.lean` and `Representation.lean`). Feed: local `lean/gapchain/GapChain/Wilson.lean` for Haar integration over the same matrix SU(2), and `Stage3.lean` for spin-sector averaging. The exact compact-group match makes this the best reuse lead. First blocker: toolchain/Mathlib mismatch; then prove the Wilson kernel's spin-character coefficient formula. This is Schur averaging, not a full Peter–Weyl expansion.
2. **Generic covariance identity** — `OAI.ClassicalON.doubled_covariance_identity` and `covariance_nonneg_of_doubled`, from `Probability/ClassicalON/GibbsCovariance.lean`. Feed: local `lean/gapchain/GapChain/Wilson.lean` or `Stage3.lean`, for deriving a Wilson covariance identity from a doubled integral. This saves algebra, not the hard positivity argument. First blocker: version mismatch; then prove the compactness, continuity, and positivity hypotheses for the local Wilson measure.
3. **Compact parameter-integral differentiation** — `hasFDerivAt_integral_compact` and `contDiffOn_weightedIntegral`, from `LieTheory/Semisimple/Integration.lean`. Feed: local `lean/gapchain/GapChain/Wilson.lean`, for parameter regularity of finite-volume partition and expectation integrals. First blocker: version mismatch; then provide the smooth parameterized Wilson integrand and instantiate the compact product domain.
4. **Quadratic-form to gap and kernel distance** — `physical_fock_eigenvalue_gap_uniform_sharp` and `physical_fock_kernel_distance_uniform_sharp`, from `Analysis/Laughlin/Fock/SharpGap.lean`. Feed: local `lean/gapchain/GapChain/TheoremS.lean` and `Stage3.lean` as a proof-structure reference for a transfer-operator or Hamiltonian bound. It offers no Wilson inequality. First blocker: mismatched operator/Hilbert-space models and versions.
5. **Exact rational finite-matrix certificate** — `qmaFourGapRational_row0`–`row15` / `qmaFourGapRational_factor`, from `MathematicalPhysics/ContinuumCoulomb/Quantum/QuantumFourGapCertificate.lean`. Feed: a future finite-block exact calculation in local `GapChain/Stage3.lean` or `Trace.lean`. Lean-kernel-checked exact rational computation can meet the stated computation rule with Lean kernel and imports as the trusted base, once built. First blocker: no mapping from this four-spin penalty to the local SU(2) Wilson transfer operator, then versions.
6. **Ising/Ginibre or planar FKG correlations** — `ising_edge_covariance_nonneg`, `planar_edge_covariance_nonneg`, and `continuousFKG_fin`. Feed: only as comparison patterns for local `Wilson.lean`; no direct use until a valid order structure and correlation-preserving map for the Wilson measure are proved. First blocker: wrong spin space and interaction, as well as version mismatch.

No opened candidate supplies the full Wilson SU(2) character/Peter–Weyl expansion, reflection-positivity/chessboard theorem, or continuum mass-gap proof in the local chain. The Haar/Schur formulas above are real reusable finite-dimensional SU(2) results, but the Wilson spectral calculation still needs model-specific work. No external source has been inserted into the checkout. No build was run. No audit was run and no status was changed.

RESULT: OpenAI/math contains exact compact SU(2) Haar/Schur averaging and several useful proof patterns. The screen found no theorem that completes the Wilson character spectrum or closes a YM4 gap-chain step without a Lean/Mathlib port and new model-specific proofs.
