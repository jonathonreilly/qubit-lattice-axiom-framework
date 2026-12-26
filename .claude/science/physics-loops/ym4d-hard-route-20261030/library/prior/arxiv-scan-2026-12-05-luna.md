## Repo search

Searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, and `pr/10141` in Markdown/TeX for Yang–Mills, Kotecký–Preiss, cubic seed, `neutralPhysicalSeed`, signed non-backtracking walks, `beta=1`, and mass gap.

- `origin/main:research/mass-gap/ROWS.md:48` states that the interval of order-one coupling between the UV and IR routes is open and that no tool had yet been identified. This is the closest statement of the obstacle, not a supplier.
- `origin/main:research/mass-gap/library/prior/gap-crux-lit-cross.md` summarizes the finite-N SU(2) Wilson-loop bootstrap: loop equations and positive-semidefinite constraints give numerical plaquette bounds and qualitative string-tension estimates, but no correlation-length or transfer-gap bound. This is the closest prior mathematical method; it is already covered and is not repeated here.
- `pr/10133:.claude/science/toe-ruleset-20261021/agents/ym4d-proof/checks/review_mixed_cap_chart_source_first_findings.md:156` uses “cubic seed” for a local Gaussian vertex-moment bound. That is not the physical cubic partition-function defect.
- `pr/10134:.claude/science/physics-loops/ym4d-hard-route-20261030/parts/witness.md` reports a beta-16, one-blocking-level Monte Carlo sign comparison. It is a fixed-scale witness result, not a mass-gap or uniform-coupling method.

The exact hard-route object search found no matching target in `pr/10114` or `pr/10141`. The current live gap remains the beta-one cubic seed or full KP estimate, followed by the order-one neutral sector with vacuum subtraction; the literature scan below found no direct closure.

# Daily arXiv scan — 2026-12-05

## Scan and ranking

I used the Friday, 2026-12-04 `new submissions` sections (not cross-lists or replacements) on the 11 requested arXiv category feeds. They contain 195 new submissions: math-ph 12, hep-lat 4, hep-th 43, math.PR 19, math.AP 44, math.FA 24, math.SP 2, math.DG 22, math.OA 7, math.DS 14, math.CA 4. I skimmed titles and abstracts across those feeds and opened HTML for the three shortlisted papers. Targeted arXiv searches for AI assistance, model names, Lean, and formalization found no additional date-matched candidates beyond those feeds. The OpenAI Math repository has six December 4 preprints; their README summaries cover smooth four-manifold topology and Khovanov/monopole methods, with no plausible transfer to the lattice-gauge estimates here.

### 1. Experiences with optimization-based methods for extracting properties of Minkowski spectral functions from Euclidean lattice data — Thomas DeGrand

[arXiv:2612.04614](https://arxiv.org/abs/2612.04614) · [HTML](https://arxiv.org/html/2612.04614)

The method turns positivity and uncertainty constraints on Euclidean correlators into primal/dual semidefinite optimization problems for weighted integrals of a Minkowski spectral measure. This is the closest new method to the neutral glueball sector: a dual certificate could, in principle, bound spectral weight below a proposed threshold from Euclidean correlators. Adapting it would require exact, volume-uniform correlator bounds and a controlled continuum limit; the paper’s worked QCD example uses Monte Carlo data, so it is a guide and cannot establish a gap. **Confidence: low-medium.**

### 2. Spectral gap bounds for parallel tempering derived from the partition function — Peter Rudzis

[arXiv:2612.04551](https://arxiv.org/abs/2612.04551) · [HTML](https://arxiv.org/html/2612.04551)

The paper proves explicit spectral-gap bounds for a replica-exchange sampler from partition-function variation, component-chain gaps, and a tunable family of Gibbs measures; applications include mean-field Potts through its critical window. Its AI disclosure says GPT-6 Astra suggestions helped establish several results. One could test the framework for a gauge-field sampler and seek a uniform-in-volume moment/partition-function bound, but an MCMC gap is not the physical transfer-matrix gap and does not imply the Yang–Mills mass gap. **Confidence: low.**

### 3. Computer-assisted Morse indices of nonmagnetic Ginzburg–Landau vortices of degrees four through eight — Davis Rens

[arXiv:2612.04434](https://arxiv.org/abs/2612.04434) · [HTML](https://arxiv.org/html/2612.04434)

The proof uses exact-rational profile barriers and variational upper/lower witnesses, with a separate FLINT arithmetic verifier and selected Lean checks. The author discloses AI-generated proof and certificate work. This is a possible pattern for a finite spectral or transfer-operator certificate, relevant to the lane’s formal-computation allowance; it supplies no volume-uniform estimate, and the paper itself explicitly leaves parts of the higher-degree certificate chain outside Lean. Adapting it would require a new gauge-theory operator and a kernel-checked certificate tied to the infinite-volume bound. **Confidence: low.**

## Screened, not shortlisted

The new math.PR paper [Undecidability of stationarity for signed ReLU Hawkes processes](https://arxiv.org/abs/2612.04766) (Boris Baeumer and Conor Kresin) says its principal results are formalized in Lean 4; its Turing-machine simulation method does not address the gauge-theory estimates. The six December 4 OpenAI Math preprints were also screened via the [preprints directory](https://github.com/openai/math/tree/main/preprints); the nearest, *Gluing, sweep operators and skein width in dimension four*, concerns framed Khovanov homology and has no apparent analytic transfer here.

## Source links for the category counts

[math-ph](https://arxiv.org/list/math-ph/new), [hep-lat](https://arxiv.org/list/hep-lat/new), [hep-th](https://arxiv.org/list/hep-th/new), [math.PR](https://arxiv.org/list/math.PR/new), [math.AP](https://arxiv.org/list/math.AP/new), [math.FA](https://arxiv.org/list/math.FA/new), [math.SP](https://arxiv.org/list/math.SP/new), [math.DG](https://arxiv.org/list/math.DG/new), [math.OA](https://arxiv.org/list/math.OA/new), [math.DS](https://arxiv.org/list/math.DS/new), [math.CA](https://arxiv.org/list/math.CA/new).

RESULT: 201 papers screened (195 arXiv new submissions and 6 new OpenAI Math preprints); 3 shortlisted.
