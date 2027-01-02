## Repo search

I searched `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, and `pr/10141` in the authorized full Physics repository with `git grep -n -i -E`, restricted to `*.md` and `*.tex`, and capped each command with `head`.

Terms: `zero-frequency Langevin response`, `linear link functions`, `Poincare constant gauge`, `three-dimensional SU(2) Poincare`, `spectral gap SU(2) gauge`, `gauge-Higgs Poincare/Langevin`, and named-method searches for Shen–Zhu, Chatterjee, Cao–Nissim–Sheffield, Adhikari–Cao, Fradkin–Shenker, Kuwada, and lattice-gauge Langevin.

No exact BN′, BN, or equivalent external-field response bound appeared on any searched ref. The broad author search found these relevant main-branch hits:

| File and exact statement | Closeness |
|---|---|
| `research/mass-gap/library/gap-skeleton-max.md:143`: the Hamiltonian gap equals a Poincaré constant of the **three-dimensional vacuum measure** `Omega² dU`. | Same dimension and Poincaré target, but it concerns an unknown ground-state law. It is not the finite-temperature Wilson law `m_theta`, has no fields `|theta_e|≤2 beta`, and gives no uniform bound. |
| `research/mass-gap/library/gap-skeleton-max.md:132–139`: a multiscale Bakry–Émery criterion would need a uniform convexity bound for a renormalized action; the note says no such order-one Wilson bound is known there. | Curvature strategy, not a bound for the stated link law. |
| `research/mass-gap/library/prior/gap-math-lit.md:49–53, 80–90`: the reviewed lattice functional-inequality result is strong coupling; general compact-spin criteria retain unverified mixing/curvature assumptions. | Broad prior survey. It already reviews many methods below; I reuse its source records instead of duplicating them. |

The same exact-topic searches found no statement on the four PR refs. The named-author pass returned mainly the existing `research/mass-gap` literature records, plus unrelated matches. The search is a locator, not proof that no other phrasing exists. No other `library/open-registry.md` row in this checkout owns BN′. The nearest open lane is the vacuum-law work in FINISH rows 941/1992; row 1992 defines a different, external-field one-step law and says its BN′ input remains open.

# BN′ literature note (FINISH row 1996)

Provenance: Codex, gpt-6-luna medium, checkout `eff0f7d13`. Literature search only. No proof, audit, or status is claimed. I read abstracts, arXiv listings, and open HTML. I did not download papers.

## Target and prior work checked

Row 1992 asks for a volume-uniform upper bound on the linear-observable response of
`m_theta(dw) ∝ exp(<theta,w> + beta S(w)) dw`, for every `|theta_e|≤2 beta`, on three-dimensional periodic SU(2) link fields. At `beta=51/50`, the needed bound is `Lambda_BN < 1/(4 beta²) = 0.2403…`. Section 6 reports an unverified guide lower bound near `0.139`; it says a useful theorem must lose less than a factor 1.7 relative to the largest observed value. The response is a zero-frequency Langevin susceptibility, not just an equal-time variance.

I read row 1992 sections 0, 3.2, 3.5, 4, 6, and its RESULT line. I also searched `library/prior/` and `library/gap-*lit*.md` for the listed authors, inequalities, and dynamics. These existing records already review Shen–Zhu–Zhu, Chatterjee, Adhikari–Cao, Cao–Nissim–Sheffield, compact-spin curvature, stochastic quantization, and generic mixing criteria. In particular, `library/prior/gap-lit-curvature-luna.md` gives primary-source statements and coupling conversions for Shen–Zhu–Zhu and Cao–Nissim–Sheffield; `library/prior/gap-math-lit.md` records Chatterjee and Adhikari–Cao; `library/prior/gap-lit.md` and `gap-lit-2.md` record the earlier lattice-gauge survey. I cite those records and only state the mismatch with BN′ here.

The outline index has no `Langevin`, gauge-Higgs, or BN′ match. Its nearest Poincaré items are the scalar block estimate, SA 687–779, and a sketched small-curvature tree-gauge estimate, SA 17656–17662. The index says the scalar estimate does not give vector-field coercivity or a physical Hamiltonian gap. The separately supplied outline and account copies were not available in this environment, so I could not check those cited source lines. This literature note makes no claim about those unavailable passages.

## Sources that bear on the target

### 1. Exact gauge-law inequalities and Langevin results

**Hao Shen, Rongchan Zhu, and Xiangchan Zhu (2023), “A stochastic analysis approach to lattice Yang–Mills at strong coupling,” *Communications in Mathematical Physics* 400, 805–851, [DOI](https://doi.org/10.1007/s00220-022-04609-1), [arXiv:2204.12737](https://arxiv.org/abs/2204.12737).** Exact statement and constants are already recorded in `library/prior/gap-lit-curvature-luna.md` under this citation. For SU(N), their t’Hooft-scaled plaquette coefficient obeys `|beta_paper|<1/[16(d−1)]`; they prove infinite-volume Poincaré and log-Sobolev inequalities and exponential Langevin ergodicity. In three dimensions and SU(2), the usual Wilson coefficient is `beta_W=4 beta_paper`, so the range is `beta_W<1/8`. This is pure, zero-field, and strong coupling. It does not cover `beta_W≈1`, arbitrary inhomogeneous fields up to `2 beta`, or the required 1.7 response margin. It is the closest direct inequality, but the coupling window is far below target.

**Hao Shen, Rongchan Zhu, and Xiangchan Zhu (2025 version), “Langevin dynamics of lattice Yang–Mills–Higgs and applications,” [arXiv:2401.13299](https://arxiv.org/abs/2401.13299), [open HTML](https://arxiv.org/html/2401.13299).** The abstract covers lattice Yang–Mills–Higgs models with bounded compact Higgs targets or unbounded vector Higgs fields. It proves whole-lattice exponential ergodicity and exponential correlation decay when `(beta,kappa)` are small for compact Higgs targets (or `(beta,kappa/m)` small for unbounded targets). The accessible HTML contains only the abstract and introduction, not its theorem constants. A fixed-length SU(2) fundamental Higgs in unitary gauge is structurally close to the row-1992 link law, but BN′ needs `kappa` as large as `2 beta` and arbitrary inhomogeneous fields. The abstract gives neither a quantitative region including this line nor a uniform response estimate at `beta≈1`. **No application to BN′ established.**

**Jack Piazza and Hao Shen (2026), “Log-Sobolev inequality for 2D SU(N) lattice gauge theory at all couplings,” [arXiv:2610.35286](https://arxiv.org/abs/2610.35286), [open HTML](https://arxiv.org/html/2610.35286).** Theorem scope in the abstract and introduction: on the two-dimensional SU(N) Wilson torus, any fixed inverse coupling has a log-Sobolev constant depending on beta and N but uniform in volume; the method is two-scale disintegration. It is the closest all-coupling gauge-law inequality. Dimension two is essential to the statement as published. It does not cover three-dimensional plaquette interactions, the `theta`-tilted family, or linear-response upper bounds. Thus it does not reach BN′, but its two-scale disintegration method is the most plausible transferable proof template found.

### 2. Correlation decay, area laws, and finite groups already reviewed

These entries are on file and are not repeated as new discoveries:

- **Sourav Chatterjee (2018), “Yang–Mills for probabilists,” [arXiv:1803.01950](https://arxiv.org/abs/1803.01950).** `library/prior/gap-math-lit.md:80` records the open problem: exponential plaquette-correlation decay for infinite-volume 4D compact nonabelian gauge theory at any beta. It supplies no bound for BN′.
- **Sourav Chatterjee (2020/2021), “A probabilistic mechanism for quark confinement,” *Communications in Mathematical Physics* 385 (2021), 1007–1039, [DOI](https://doi.org/10.1007/s00220-021-04086-y), [arXiv:2006.16229](https://arxiv.org/abs/2006.16229).** `gap-math-lit.md:81` records Theorem 2.4: a strong mass-gap hypothesis, uniform over finite cubes and arbitrary boundary conditions, implies an area law. It assumes the decay BN′ would help prove; it does not supply it.
- **Arka Adhikari and Sky Cao (2022/2025), “Correlation decay in lattice gauge theories,” *Annals of Probability* 53 (2025), 140–174, [DOI](https://doi.org/10.1214/24-AOP1702), [arXiv:2202.10375](https://arxiv.org/abs/2202.10375).** `gap-math-lit.md:82` records the theorem: finite gauge group, four dimensions, and a large-beta condition depending on the group yield exponential covariance decay for fixed Wilson-loop families. The state space is discrete and the coupling regime is weak lattice coupling. It gives no continuous SU(2) Poincaré or response bound.
- **Sky Cao, Ron Nissim, and Scott Sheffield (2025), “Dynamical approach to area law for lattice Yang–Mills,” [arXiv:2509.04688](https://arxiv.org/abs/2509.04688).** The exact threshold and its conversion are in `library/prior/gap-lit-curvature-luna.md`. It uses a slab curvature criterion in the t’Hooft regime for U(N), SU(N), and SO(2N), then derives Wilson area law. Its SU(2), four-dimensional Wilson range is `beta_W<1/6`; this is a slab covariance/area-law result, not a 3D response estimate at beta one.

### 3. Fixed-length Higgs analyticity

**Eduardo Fradkin and Stephen H. Shenker (1979), “Phase diagrams of lattice gauge theories with Higgs fields,” *Physical Review D* 19, 3682–3697, [DOI and APS abstract](https://doi.org/10.1103/PhysRevD.19.3682).** The abstract states that, for fixed-length Higgs fields in the fundamental representation, the Higgs and confinement regions are smoothly connected and have no phase boundary. It includes an SU(2) example. The abstract does not state the proof method, dimension, hypotheses beyond fixed length and fundamental representation, or the numerical boundary of the connected region. It gives no quantitative Poincaré or Langevin bound. It therefore cannot certify the 3D ray `kappa≤2 beta`, the arbitrary link-field family in BN′, or the factor-1.7 margin. Analyticity alone does not imply a volume-uniform spectral gap without additional quantitative estimates.

### 4. Local contraction and curvature machinery

**Kazumasa Kuwada (2009 preprint), “Duality on gradient estimates and Wasserstein controls,” [arXiv:0910.1741](https://arxiv.org/abs/0910.1741).** The abstract says a gradient estimate for a Markov semigroup implies a Wasserstein control, with an application to subelliptic heat flow on a Lie group. The framework is general and has no beta restriction, but assumes the gradient estimate to start with. It does not produce a matrix-valued local response bound for the bilinear slice kernel or establish it under Wilson SU(2) interaction. It is a translation principle after a contraction estimate, not a supplier of BN′.

**Francesco Pedrotti (2025), “Contractive coupling rates and curvature lower bounds for Markov chains,” *Annals of Applied Probability* 35(1), 196–250, [DOI](https://doi.org/10.1214/24-AAP2113), [arXiv:2308.00516](https://arxiv.org/abs/2308.00516).** The abstract develops coarse Ricci curvature/coupling-rate notions and proves exponential Wasserstein contraction in its heat-flow examples. It is a general Markov-chain framework, not a lattice gauge theorem. The coupling must already have a uniform contraction rate or curvature lower bound. No result there supplies the two-sided, spatially local response-matrix recursion required by row 1992, including its second averaged term. No coupling range for SU(2) is stated.

**Jean-René Chazottes, Pierre Collet, and Frank Redig (2008), “Coupling, concentration inequalities and stochastic dynamics,” *Journal of Mathematical Physics* 49, 125214, [DOI](https://doi.org/10.1063/1.3026321), [arXiv:0708.2152](https://arxiv.org/abs/0708.2152).** Theorem 4.1 controls a local observable under a stationary Markov spin dynamics using an averaged influence matrix, whose entries are Lp averages of single-site influences. Their asymmetric-exclusion example permits a nonuniform coupling estimate after averaging; their Glauber application still assumes uniform Dobrushin control. This is the closest named analogue to replacing a worst-case influence with an average. The setting is discrete interacting-particle dynamics, not continuous O(4) links or bilinear slice transitions. It gives no response matrix, volume-uniform SU(2) bound, or beta range. **No direct BN′ application.** This item is already reviewed in `library/gap-dia-lit-luna.md`; the statement here records its relevance and mismatch only.

**Bakry–Émery, Helffer–Sjöstrand, and compact-spin mixing criteria.** The lane's existing `library/prior/gap-math-lit.md` and `library/prior/gap-lit-curvature-luna.md` already review the compact-Lie curvature, Holley–Stroock, Helffer–Sjöstrand, and multiscale-flow routes. Their applicable hypotheses are lower curvature/Hessian bounds, a mixing condition, or scale-wise Hessian control. Row 1992 Section 6 gives an explicit negative pointwise-curvature direction for beta above `1/3`; its earlier rows report link-block curvature criteria with similarly small ceilings. These criteria cannot meet beta `51/50` by their pointwise versions. No published non-pointwise, volume-uniform curvature theorem for this three-dimensional SU(2) law in every `|theta_e|≤2 beta` field was found in the records checked.

**Spectral independence and stochastic localization.** The cited discrete-spin spectral-independence and zero-free/localization methods are reviewed in `library/prior/gap-crux-lit-2.md:313–325` and `library/prior/gap-math-lit.md:35`. Their hypotheses include verified influence bounds or zero-free conditions. The closest continuous-spin flow result, Bauerschmidt and Bodineau (2021), “Log-Sobolev Inequality for the Continuum Sine-Gordon Model,” *Communications on Pure and Applied Mathematics* 74, [DOI](https://doi.org/10.1002/cpa.21926), [arXiv:1907.12308](https://arxiv.org/abs/1907.12308), assumes a scale-wise lower bound on the flowed Hessian. These are discrete models or Euclidean field measures, not S3 link variables with plaquette interactions and all fields `|theta_e|≤2 beta`. I found no direct application at beta near one. This is a scope comparison, not a claim that no future continuous-spin extension can work.

### 5. Transfer gap and overall coupling comparison

The 3D Hamiltonian/transfer route in `research/mass-gap/library/gap-skeleton-max.md:143` identifies the spectral gap with a Poincaré constant of the vacuum measure. That is a different measure from `m_theta`. The results already indexed in `library/prior/gap-lit.md`, `gap-lit-2.md`, and `gap-lit-curvature-luna.md` give strong-coupling lattice decay, finite-group weak-coupling decay, and conditional area-law routes. None gives a volume-uniform transfer gap or a Langevin response bound for three-dimensional continuous SU(2) at beta near one. Finite-volume positivity of a transfer operator alone supplies no uniform-in-volume estimate.

| Result family | Model and range | Reaches BN′ at beta `51/50` with 1.7 margin? |
|---|---|---|
| Shen–Zhu–Zhu | SU(2), 3D pure Wilson, `beta_W<1/8`, zero external field | No; wrong range and no field uniformity |
| Shen–Zhu–Zhu YMH | Coupled YMH, abstract says both couplings small | No demonstrated overlap; theorem constants inaccessible in open HTML |
| Piazza–Shen | SU(N), 2D Wilson, all fixed beta | No; wrong dimension and no inhomogeneous fields |
| Fradkin–Shenker | Fundamental fixed-length Higgs, connected analyticity region | No quantitative response or stated ray boundary |
| Chatterjee / Cao–Nissim–Sheffield / Adhikari–Cao | Conditional decay, area law in a small-coupling regime, or finite groups | No; adjacent conclusions or wrong state space/regime |
| Kuwada / coarse Ricci / generic curvature | Abstract contraction criteria | No; required contraction input is the open estimate |

## Ranked next reads

1. **Piazza–Shen, arXiv:2610.35286.** Read the two-scale disintegration proof. Test whether the gauge fixing and 2D plaquette elimination can be replaced by a 3D conditional estimate uniform in the external link field.
2. **Shen–Zhu–Zhu, arXiv:2401.13299.** Read the compact-target theorem and its exact beta/kappa region. The key test is whether the fixed-length SU(2) model permits a regime including `kappa=2 beta`; available HTML does not expose the theorem.
3. **Fradkin–Shenker, DOI 10.1103/PhysRevD.19.3682.** Recover the cluster-expansion region and compare its actual domain with `kappa=2 beta`. Even overlap would address analyticity, so a separate response inequality remains necessary.
4. **Chazottes–Collet–Redig, arXiv:0708.2152.** Check whether their averaged influence-matrix argument has a continuous-state version with link-local response norms. Their published setting is discrete, so the extension is open.
5. **Kuwada, arXiv:0910.1741, and the row-1992 typical-neighbour route.** Use the duality only after a local matrix contraction has been proved; it cannot resolve the second averaged term by itself.

## RESULT

RESULT: No source found proves or refutes BN′ for the three-dimensional SU(2) Wilson link law at beta near one, uniformly in volume and every link field `|theta_e|≤2 beta`, with the factor-1.7 margin. The nearest direct results are strong-coupling Langevin inequalities, a two-dimensional all-coupling LSI, and strong-coupling or conditional correlation-decay theorems. The 3D SU(2) Higgs equivalence identifies the right model but supplies no usable response bound. This is a bounded literature finding, not a literature-wide absence theorem; the named input remains open.
