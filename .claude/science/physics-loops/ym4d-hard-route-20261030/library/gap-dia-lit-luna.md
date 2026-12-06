# Literature on random-connection masses and scale doubling

Reading note for FINISH row 1986. Pinned checkout: `89bd68076cad3c5f2963eaee44cda2deb38b7b5f`. Literature review only. It gives no proof, audit, or project status.

## Repo search

Terms searched across `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, and `pr/10141` with `git grep -n -i -E` on `*.md` and `*.tex`: `random SO(4)|SO(4) connection|random-connection Laplacian|frustrated gauge background|random gauge background`; `annealed Poincare|annealed spectral gap|Griffiths region|mass grows with disorder`; and broader `frustrated|diamagnetic|Kato inequality|O(4).*random|Wilson.*intermediate coupling` variants. Refs were at `origin/main` 8b11ae2bb95e641494fe75ed83d108ee712fa3a9, `pr/10114` f76f6c649cff7dffbab664d8976e680e8f287fe9, `pr/10133` 89faef229ff6e6bde42baad15ed8270c2f4087d8, `pr/10134` 1e70c7211a2cdbc39001e619f1dd89db45e25851, and `pr/10141` c73ad7b177d94f89ff37b77386936e3d52b48b05.

- The exact random-connection / random-SO(4) phrases returned no hits on the five refs.
- The broad search hit `origin/main:research/mass-gap/library/prior/gap-crux-lit-2.md:255–259`. It records De Angelis–de Falco (1977) only as a bibliographic lead with no theorem text, then quotes Ginibre's abstract: the framework covers Ising and plane-rotator examples, while a noncommutative example satisfying its hypotheses was not known. This is a prior, not an SU(2) inequality.
- `origin/main:research/mass-gap/library/prior/gap-crux-lit-nonab.md:176` records a bounded search that found no SU(2)/O(4) Griffiths, Ginibre, Lebowitz, or beta-monotonicity theorem. Its nearest algebraic hit is a Z3 Wilson-loop result. This is a search limit, not an absence theorem.
- `origin/main:research/mass-gap/ROWS.md:29,48` has earlier literature tasks on the middle-coupling gap and the order-one band. They are research prompts and summaries, not additional theorem sources.
- No separate “Repo prior work” field occurs in `briefs/items/gap-dia-lit-luna.item`.

The close lane prior work is `FINISH.md` rows 740, 831, 853, 936, 1477, 1970, and 1976. I reuse their findings below and do not repeat their source reviews. Rows 1970 and 1976 cover RG return estimates, positive gauge representations, SU(2) area law up to the stated strong-coupling range, and the prior loop/current survey. Row 1477 covers published curvature bounds and thresholds. Rows 740, 831 and 853 cover correlation inequalities, area laws, and annealed dynamical criteria. Row 936 already asks about a random-connection two-dimensional cut and records a distinct Poincare-gap task. The present task is the nonlinear scale step (DIA), not that cut gap.

## Target and scope

Row 1967 proposes a static annealed multiscale criterion for named observables. Its missing step (DIA) must control transported two-point correlations of O(4) spins in an SO(4) background, with a mass that grows with loop-holonomy mismatch, and carry decay from scale `l` to `2l`. Row 1983 checks the local, quenched layer estimate and shows its certificate cannot reach `beta>1` uniformly over exteriors. Therefore an applicable result must average over the Wilson connection, or state a multiscale estimate whose environment hypotheses can be checked under that law. A theorem for a different disorder law can guide the proof but cannot discharge this step.

Prior lane findings: row 1967 proves a linear covariant-Laplacian floor, conditional on a deterministic mismatch field; it leaves the nonlinear scale step open. Row 1983 corrects the proposed conclusion: the quenched certificate fails for every exterior at the target coupling, so only integration over spatial links can add the missing gain. Row 1985's output file was absent at this checkout; I do not infer its result.

## Literature findings

The sources below are new checks for this row. The theorem statements are transcribed in mathematical form from the opened source; each item states the hypotheses that matter here. An arXiv link is given only where that record was opened. No DOI is supplied unless its DOI landing page was fetched.

### Annealed disorder and random spin systems

**El Alaoui, Eldan, Gheissari and Piana, “Fast relaxation of the random field Ising model on ℤ^d,” arXiv:2311.06171 (2023; revised 2024).** [arXiv record](https://arxiv.org/abs/2311.06171). Theorem 1.6: if the RFIM satisfies strong spatial mixing with constant $C$, then, for $L\geq \kappa\log n$, its finite-volume Glauber spectral gap obeys
\[
\mathbb P_h\{\operatorname{gap}(\Lambda_n)\geq \exp[-L^{(d-1)/d+o(1)}]\}\geq 1-e^{-L}.
\]
Here the spins are Ising, the interaction is nearest-neighbor ferromagnetic at inverse temperature \(\beta\), and the external fields are iid and symmetric. Strong spatial mixing is an averaged boundary-influence condition that remains valid after pinning arbitrary nearby spins. The paper also describes rare strong-field regions and their effect on relaxation. This is a useful model for how a disorder average can coexist with rare slow regions. It does not give the required estimate: the first mismatch is the Ising random-field Gibbs law, rather than continuous O(4) spins coupled to the correlated SO(4) connection induced by 4D Wilson links. Its conclusion is a high-probability finite-volume Glauber gap, not an annealed transported two-point estimate or a scale \(l\)-to-\(2l\) step.

**Chazottes, Collet and Redig, “Coupling, concentration inequalities and stochastic dynamics,” Journal of Mathematical Physics 49, 125214 (2008), arXiv:0708.2152.** [arXiv record](https://arxiv.org/abs/0708.2152). Theorem 4.1 defines the averaged influence matrix by
\[
D_t^p(i,j)=\bigl(\mathbb E_\mu[D_t^\sigma(i,j)^p]\bigr)^{1/p}
\]
and bounds, for local \(f\),
\[
\|S_tf-\mathbb E_\mu S_tf\|_{L^{2p}(\mu)}\leq 20p\,\|D_t^{2p}\|_2\,\|\delta f\|_2.
\]
The hypotheses are a stationary environment measure \(\mu\), a Markov spin dynamics, and finite averaged influence norms as defined in the paper. Its asymmetric-exclusion example allows averaging a nonuniform coupling estimate; its Glauber application uses a uniform Dobrushin condition. This gives a concrete route for replacing worst-case influence bounds with averaged moments. The first mismatch is the underlying discrete-spin interacting-particle system and its stipulated stationary environment; no continuous O(4)/Wilson connection or geometric scale-doubling conclusion is proved.

**Gagnebin and Velenik, “Upper bound on the decay of correlations in a general class of O(N)-symmetric models,” Communications in Mathematical Physics 332 (2014), 1235–1255, arXiv:1309.2432.** [arXiv record](https://arxiv.org/abs/1309.2432). Theorem 1.1: for the paper’s two-dimensional O(N)-symmetric pair-interaction model on \(\mathbb Z^2\), with \(J_x\leq J\|x\|_1^{-\alpha}\), \(\alpha>4\), and continuous single-spin function \(f\), every infinite-volume Gibbs measure satisfies an algebraic upper bound on the two-point function, \(|\langle\cos(\theta_0-\theta_x)\rangle|\leq c\|x\|_1^{-C}\), for positive constants depending on the hypotheses. The paper remarks that absolute summability allows signed interactions. This is an O(N) correlation theorem, but its conclusion is an upper bound by a power, not exponential decay or a positive mass; its first setting mismatch is a two-dimensional pair interaction without a random gauge connection. The signed-coupling remark does not establish the needed frustration-dependent mass.

### Covariant Laplacians and diamagnetic bounds

**Hess, Schrader and Uhlenbrock, [“Kato’s inequality and the spectral distribution of Laplacians on compact Riemannian manifolds,”](https://projecteuclid.org/journals/journal-of-differential-geometry/volume-15/issue-1/Katos-inequality-and-the-spectral-distribution-of-Laplacians-on-compact/10.4310/jdg/1214435380.pdf) Journal of Differential Geometry 15 (1980), 27–37, DOI 10.4310/jdg/1214435380.** The paper treats a smooth Hermitian vector bundle over a compact Riemannian manifold and a metric-compatible connection \(\nabla\), with Bochner Laplacian \(D_\nabla\). Its semigroup domination yields the stated trace comparison
\[
\operatorname{Tr} e^{tD_\nabla}\leq n\operatorname{Tr}e^{t\Delta_g},\qquad t\geq0,
\]
where \(n\) is the bundle rank (the paper’s sign convention is used). This is a genuine matrix-valued/non-Abelian-compatible diamagnetic result and includes Yang–Mills potentials as connections. It compares a fixed connection’s heat trace with the scalar Laplacian; it does not say that random holonomy raises the bottom of the covariant spectrum. The first mismatch is the object of the estimate: smooth continuum bundle operators on a compact manifold, not the discrete random SO(4) connection under the 4D Wilson measure. It therefore supplies no disorder-averaged positive spectral edge or nonlinear spin correlation estimate.

**Erdős and Hasler, “Anderson localization for the random magnetic Laplacian on \(\mathbb Z^2\),” arXiv:1101.2139 (2011).** [arXiv record](https://arxiv.org/abs/1101.2139). Theorem 2.1 is a Wegner estimate: for iid magnetic fluxes with bounded \(C^2\) densities supported away from 0 and \(\pi\), and the paper’s finite-square boundary condition, the expected eigenvalue count in a low-energy interval of width \(\eta\), below its stated edge \(E_*<4-\sqrt 8\), is at most \(C\eta L^8\). Theorem 2.2 gives localization at the lower spectral edge under its additional iid flux-support hypothesis. This is a random-flux spectral result, but localization is not a strictly positive lower spectral edge and is not decay of O(4) spin correlations. The first mismatch is independent scalar U(1) flux on a two-dimensional lattice, instead of a correlated, matrix-valued SO(4) connection generated by 4D SU(2) Wilson links.

### Results already covered by lane records

I did not repeat source-by-source reviews that are already on file. For SU(2) lattice gauge theory, row 1976 records the Chatterjee–Nissim–Sheffield strong-coupling area-law result and its range, plus the other gauge correlation and positivity results it checked. Row 1970 records the finite-group gauge correlation-decay theorem and its mismatch with continuous SU(2), along with the Balaban/RG and return-map literature. Row 1477 records the SZZ strong-coupling curvature/Poincaré bounds and threshold conversion. Rows 740, 831 and 853 record the earlier inequality, area-law and annealed-dynamics reviews. Those results do not reach the target intermediate-coupling nonlinear step; see those rows for their statements and source details.

## Applicability to row 1967

The checked literature supplies useful components but not the required composition:

- Matrix Kato domination controls a connection Laplacian from above by its scalar counterpart. It does not turn random loop mismatch into a lower spectral edge.
- The random magnetic Laplacian theorem controls a two-dimensional scalar U(1) model with independent flux. It does not cover a three-dimensional O(4) layer or Wilson-induced SO(4) disorder.
- Annealed influence and random-field results show that averaging can improve statements that fail uniformly over environments. Their dynamics, spin spaces, disorder laws and conclusions differ from the static Wilson-layer covariance in (DIA).
- The O(N) pair-interaction result proves only an algebraic upper decay bound, with no random connection or mass.
- The closest gauge-theory multiscale and area-law statements are already captured in rows 1970, 1976 and 1477. Their stated hypotheses/ranges do not supply a beta-above-one annealed SO(4) scale-doubling estimate.

The SA index also flags mass gap as a separate obligation (`library/sa-index/chunk-30.md`, lines 32487–32490; `library/sa-index/obligations.md`, line 1498). The specified outline and complete-account files were not present in the supplied SA source directory, so I did not verify their cited source lines or use the index as scientific evidence. The index itself is only a navigation aid.

## Three sources most useful to rows 1984 and 1985

1. **El Alaoui–Eldan–Gheissari–Piana, arXiv:2311.06171.** Most useful for row 1984’s averaging problem: it turns an averaged spatial-mixing hypothesis into a high-probability finite-volume gap and quantifies rare-region slowdown. Transferring its method would require proving a Wilson-law analogue of its spatial-mixing input.
2. **Chazottes–Collet–Redig, arXiv:0708.2152.** Most useful for an averaged influence calculation: its moment norm gives a precise target for replacing a uniform exterior bound by an environment average. The needed influence matrix and conditional law would have to be derived for the O(4)/Wilson system.
3. **Hess–Schrader–Uhlenbrock (1980).** Most useful for row 1984’s matrix covariant-Laplacian component: it provides continuum Kato/semigroup domination for Hermitian connections. It offers no disorder-enhanced lower edge, so a separate random Wilson-law argument remains necessary. For row 1985, none of these results proves the requested torus-uniform spatial-slice covariance bound; row 1976’s SU(2) area-law results are the nearest model-specific prior and remain within their recorded coupling ranges.

RESULT: No checked publication proves the annealed nonlinear DIA scale-doubling estimate for a three-dimensional O(4) layer coupled to the correlated SO(4) connection induced by 4D SU(2) Wilson links. The closest tools are random-field spatial-mixing-to-gap arguments, averaged influence norms, and matrix Kato domination; each fails the target’s joint hypotheses or conclusion.
