# arXiv methods scan — 2026-12-02

## Repo search

Searches used: `Yang.?Mills|mass gap|order-one band|intermediate coupling` and `hard-constraint block RG|UV-CT|asymptotically-free trajectory`; refs `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141` in the full repository’s Markdown and TeX files. The broad search returned many general YM mentions; the targeted search found the following close hits:

- `pr/10134:.claude/science/physics-loops/ym4d-hard-route-20261030/GOAL.md:33` specifies “all-scale UV stability for hard-constraint block RG in four dimensions, including large fields.” This is the target route statement, not a proof.
- `pr/10134:.claude/science/physics-loops/ym4d-hard-route-20261030/GOAL.md:39-54` records UV-CT and UV-OS as open alternatives; the interface is open and the rough UV-OS tier fails as written. This is directly relevant route bookkeeping, not closure.
- `pr/10134:.claude/science/physics-loops/ym4d-hard-route-20261030/parts/hard-core--independent.md:6,42` gives the exact Haar-preserving map and two-center induction target, while leaving the far-data relative large-field estimate open. This is the closest method-level overlap.
- `pr/10134:.claude/science/physics-loops/ym4d-hard-route-20261030/parts/upper-chain.md:339,354` defines the UV-CT chain and its consumer. It is an existing target framework, not a new result.
- `origin/main:.claude/science/physics-loops/ym4d-hard-route-20261030/sources/connected-response-literature-scan-20261109.md:137` describes tree-decay estimates for massive Gaussian systems with weak interactions; the same passage identifies the mismatch with the compact gauge quotient/SU(2) posterior. Adjacent method, materially different measure.

No exact hit in the targeted search supplied a proof of the four-dimensional mass gap or of the current `(PUR-io)` target. The repo search therefore sets context but does not change the open status.

Research note, not an audit; it grants no scientific status. Scan window: new listings announced 2026-12-02.

## Existing coverage and screen

The Dec 1 daily scan is present at `library/prior/arxiv-scan-2026-12-01-luna.md`; its 3D U(1) Wilson area-law paper (arXiv:2611.38488) is not repeated here. The outline already proves an abstract Kotecký–Preiss/tree-convergence result conditional on gauge-field activity summability (`YM4_sketch_500.tex`, lines 1150-1373); weighted large-field summability remains an input. Its later spectral discussion explicitly leaves a gap above invariant states unproved (`YM4_sketch_500.tex`, lines 3653-3720). Thus generic cluster expansion or a plateau estimate alone is not new coverage of the crux.

I skimmed titles and abstracts for all 267 primary “New submissions” entries across [math-ph](https://arxiv.org/list/math-ph/new), [hep-lat](https://arxiv.org/list/hep-lat/new), [hep-th](https://arxiv.org/list/hep-th/new), [math.PR](https://arxiv.org/list/math.PR/new), [math.AP](https://arxiv.org/list/math.AP/new), [math.FA](https://arxiv.org/list/math.FA/new), [math.SP](https://arxiv.org/list/math.SP/new), [math.DG](https://arxiv.org/list/math.DG/new), [math.OA](https://arxiv.org/list/math.OA/new), [math.DS](https://arxiv.org/list/math.DS/new), and [math.CA](https://arxiv.org/list/math.CA/new). I also searched the broader new-submission set for AI, LLM, GPT/Claude/Gemini, automated proof, and Lean/formalization disclosures; the in-scope discoveries are counted in the 267, with one additional out-of-scope-category AI-assisted paper below. I opened HTML for the leading candidate and the most relevant AI/formalization cases.

`openai/math` had no new preprint addition in this window: the latest inspected preprint commit is dated Nov 25, adding Nov 24 manuscripts ([commit history](https://github.com/openai/math/commits/main/preprints)).

## Shortlist, ranked

### 1. Glueball bound state and mass gap at weak coupling in SU(2) lattice gauge theory on R²×T² with ’t Hooft flux

Tatsuhiro Misumi, [arXiv:2612.00849](https://arxiv.org/html/2612.00849). **Confidence: low** for transfer to the target problem.

The paper combines a global coercive Wilson-action decomposition, exact summation over Z₂ base signs, and a convergent large-field/forest expansion with a two-particle-irreducible kernel and Bethe–Salpeter analysis. In its fixed compact size and nonzero ’t Hooft flux setting it obtains infinite-volume clustering and a weak-coupling gap; the concrete large-field activity control and exact sign averaging are closer to our open large-field/summability work than another abstract polymer theorem.

The adaptation gap is decisive: its theorem takes bare coupling to zero at fixed compact size N, while the continuum target requires N to grow along the calibrated four-dimensional asymptotically free trajectory. The paper itself says uniform-in-N estimates are a separate extension. The flux supplies a kinematic compact-direction gap, and its scale tends to zero as the compact size grows; neither the flux setup nor its spectral conclusion establishes `(PUR-io)` on the full four-dimensional trajectory. It may be mined for estimates and proof organization, not cited as target closure.

## Screened, not shortlisted

- [A logarithmic lower bound for clamped conical sheets](https://arxiv.org/html/2612.00263), Sergio Conti and Patrick Dondl, arXiv:2612.00263. AI-assisted and Lean4-formalized. Its dyadic-scale topological energy lower bound and formal proof are interesting methodology, but the constrained sheet geometry offers no demonstrated map to a gauge-invariant measure, transfer spectrum, or Wilson RG estimate.
- [Optimal nonuniform Berry–Esseen bound with sharp weak dependence](https://arxiv.org/abs/2612.00524), Moritz Jirak, arXiv:2612.00524. The author reports AI assistance on computations and lower bounds. Its dyadic chaining and weak-dependence limit estimates concern fluctuation laws, not a uniform spectral or clustering bound for the interacting gauge measure.
- [Anomaly cancellation and the existence of gauge-invariant Weyl measures on the lattice](https://arxiv.org/abs/2612.01398), Xing-Bo Yuan, arXiv:2612.01398. Lean formalization and lattice gauge methods, but the construction concerns chiral fermion measure integrability on smooth backgrounds, not pure Yang–Mills mass generation.
- [Towards an understanding of the Yang-Mills Existence and Mass Gap problem](https://arxiv.org/abs/2612.00046), Wojciech Dybalski, Yoh Tanimoto, and Alexander Stottmeister, arXiv:2612.00046. Relevant subject and Balaban context, but explicitly a nontechnical discussion of formulation and proof strategies, not a new estimate or construction for the open step.
- [A proof of Fink’s conjecture on recursive divisors](https://arxiv.org/abs/2612.00665), Aafi Khan Malek, arXiv:2612.00665. This out-of-category AI-assisted/Lean work gives exact divisor identities; its algebraic-number-theory method has no concrete transfer to the needs listed here.
- Also screened as AI-disclosed: [String two-point function = height function on a curve](https://arxiv.org/html/2612.00727), arXiv:2612.00727, and [On the geometry of K-semistable manifolds](https://arxiv.org/abs/2612.01921), arXiv:2612.01921. Their non-Archimedean height identity and K-semistability geometry, respectively, did not present a plausible mass-gap method transfer.
- Other nearby methods, including quantitative Perron–Frobenius gap estimates for colored Motzkin chains (arXiv:2612.00117) and a computer-assisted planar Wigner crystallization proof (arXiv:2612.00414), were screened. Their one-dimensional spin-chain and crystalline-energy structures do not supply a gauge adaptation; the latter’s interval-arithmetic certification is not a Lean-kernel proof step under the stated computation rule.

RESULT: 268 unique papers screened (267 primary category listings plus 1 additional out-of-category AI-assisted paper); 1 shortlisted.
