# Repo search

**Provenance:** Codex, research reading of checkout `ecd13dd8699a18fefa906592a742747088785b39`; not an audit and no status change. The requested source files were not present at the supplied local paths, so I read the bounded cited ranges from the public Sussman–Alpoge repository at `31a47c543775`. The external Lean README reports a kernel replay; I did not rebuild that repository.

**Terms searched:** `finite.volume pressure`, `cubic defect`, `fixed physical size`, `weak endpoint`, `weak.coupling endpoint`, `renormalization.group`, `effective.action`, `coupling flow`, `vacuum energy`; a second pass searched `openai-yM-20261028`, `100,168`, `gap-e2-read-luna`, `rg-read-luna`, `y_F`, `2^2800`. Searches used `git grep -n -i -E` over `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141`, for Markdown and TeX. The broad pass was noisy; the YM4D-filtered hits below are the relevant matches. A targeted search for the release name, declaration-count note, this output name, `y_F` near `2800`, and `2^2800`/`2^2801` in `research/ym4d/**` and Yang–Mills docs returned no lines across those refs.

| Ref and file | Exact statement found | Closeness to this task |
|---|---|---|
| `origin/main:research/ym4d/library/ym4-assembly.md:42–65` (also present on `pr/10141`) | “**The hard core: one exact renormalisation-group step, iterated.**” The text then says “The closed induction (IN1) then maps one class of presentations into itself at every level with one order of constants, and gives the flow and first passage. Its output on compatible tori is the source bound and stability statement D1 (UV1).” | Closest in-repository RG source, but it is the hard-route proof plan, not a declaration in the OpenAI Lean release. It does not state the pressure inequalities (10)/(J), a cubic defect bound, or a numerical endpoint. The same file describes its T0 as conditional on the lane's open hard-core chain. [Source](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/ym4d/library/ym4-assembly.md#L42-L65)
| `origin/main:research/ym4d/library/open-registry.md:242` (also present on `pr/10141`) | H-C4a states “`\sum_{\substack{X\in\operatorname{Irr}_1^E\\ c(X)=c,\ r(X)>R}} (1+r(X))\,\hat{\mathfrak m}_X \le C_w\,e^{-\hat\kappa R/(2M)}\,\bar{\mathfrak a}`.” The row assumes Balaban's fine-field bound, animal counting, source-profile locality and a decay floor; it marks the fine-field-domain input and profile locality incomplete. | Directly adjacent to effective-action control. The claimed tail is conditional and is not a finite-volume pressure or cross-cutoff comparison. [Registry](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/ym4d/library/open-registry.md#L242)
| `origin/main:research/ym4d/library/out-lsc-issue.md:3` | “The bare identity needs the extra term: $`-E_k^{\rm bare}=E_{\rm vac}+\mathfrak l_k-\mathfrak r_k`$.” | Existing vacuum-normalization correction in the Sussman–Alpoge account. It is relevant to vacuum bookkeeping, but is not an OpenAI Lean pressure theorem. [Note](https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/8b11ae2bb95e641494fe75ed83d108ee712fa3a9/research/ym4d/library/out-lsc-issue.md#L3)

Other hits were generic keyword matches, not suppliers. In particular, `research/ym4d/library/ym4-assembly.md:65` says: “**Lattice structure (no renormalisation group).** At fixed spacing, every periodic Wilson DLR state has a common period, is invariant under all lattice isometries, and is reflection positive…” This isolates the RG chain as a separate dependency rather than providing the missing estimates.

The supplied older `library/prior/repo-search-2026-11-08.md` is a 530-line inventory of a different target (joint-reference/formation issues); it does not cover this OpenAI release or this pressure/endpoint question. The task-specific prior search in `library/gap-uvfix-astra62.md` is closer: it records that row 2079's common pressure level (10) remains open for calibrated Wilson SU(2), and that row 2075's (J) still needs the two-cutoff comparison. `library/open-registry.md` has no row owning this inventory; FINISH row 2093 owns it.

## Scope and method

The external repository is `yang-mills-group/OpenAI-YM-20261028`, pinned here to `3456e5e75cf8d4cd558955a5c7638fba2d68f464`. The README claims that 17 advertised results reach 100,168 project declarations replayed by the Lean kernel, with only propositional extensionality, classical choice and quotient soundness among the listed axioms. That is the release's recorded verification claim, not a replay performed for this note. This is a bounded interface map of the pressure, cubic-match, coupling-reset, vacuum-normalization and public-continuum source modules, not a census or independent replay of all imported declarations. [README at pinned commit](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/README.md)

The README states the group scope exactly: “For each closed matrix subgroup with nonabelian simple real Lie algebra, choose one Wilson lattice family.” It also says `YangMills.constructed` “quantifies over each positive blocking-kernel penalty,” chooses the family once, and refines each requested mesh/volume order. Thus SU(2) is in scope, but the headline parameter `b` below is the kernel penalty, not the lane's calibrated bare coupling `betaAt`. The public summary gives a subsequential continuum hierarchy and full-volume limit, not a finite-volume pressure/cubic comparison at a common fixed physical side. [README](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/README.md)

## (i) Fixed-physical-size pressures and cubic defects

**No declaration read supplies row 2079's (10) or row 2075's (J).** Those concern normalized log partition functions and an adjacent cubic defect for the same calibrated Wilson SU(2) trajectory across different cutoffs, with common physical-size quantifiers. The relevant Lean material is an RG work-cost statement, not those pressure observables.

`YM.Pressure.Teller.cash` and `YM.Pressure.Teller.Grants` in [`YM/Pressure/Seeds.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Pressure/Seeds.lean#L122-L132) are the closest match. Exact source:

> ```lean
> def cash (L : Side) (W κ : ℝ) := P.Serves L W fun S T _ A x U k V =>
>       κ*(fiery G x L)^2 * A.shares ≤ A.assessed T x U (S.prediction U k) V
>
> structure Grants (P : Teller G) : Prop where
>   precedes : ∃ i : ℕ, ∀ L : Side, i ≤ L.val → ∀ᶠ W : ℝ in atTop,
>     ∃ κ : ℝ, 0<κ ∧ P.cash L W κ
> ```

The source labels this “energy per seed” and explicitly says it is “NOT enough to start expansion.” The producer theorem `YM.Bid.Energy.issues` has the exact type:

> ```lean
> lemma issues (a : E01) (b : E02) (c : E03) (d : E04) (e : E05)
>     (f : E06) (g : E07) (i : E08) (j : E09) (A : EBare)
>     (k : Teller G) : Grants k
> ```

It proves `Grants k` for supplied abstract input records; it does not prove a pressure identity. The quantifiers give an existential side threshold `i` and an eventual-in-`W` positive `κ`; neither is a numerical cutoff. The values charged are sums of local work channels (`assessed`) against seed counts (`shares`), not `log Z` or normalized pressure. The type is parameterized by `G : Gauge`, but no field in this declaration identifies these sums with the lane's four Wilson masses or cubic pressure defect. [Producer source](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Bid/Energy.lean#L155-L158)

The row-2093 lane cannot consume `Grants` directly for (10) or (J): there is no map in the inspected statements from `cash` to pressure differences, no shared-cutoff two-run estimate, and no fixed physical-size cubic defect conclusion. It may be cited as a formal RG energy-per-seed result at its declared scope, with an actual model match still to be proved.

The Sussman–Alpoge source makes the distinction concrete. At outline lines 32605–32608, the designated one-loop increment has a **proposed** slope and the numerical first-passage theorem “assumes its interval sum law and an error envelope; it does not calculate this coefficient.” Outline lines 32609–32619 define a frozen reference coupling and first-passage window; they do not assert the pressure comparison (10) or (J). [Outline lines 32605–32619](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L32605-L32619)

## (ii) Explicit weak endpoint `y_F > 2^2800`

**No declaration read establishes this endpoint.** The nearest existential lower threshold is `Teller.Grants.precedes` above, with an unspecified natural `i`, then an eventual-in-`W` assertion and an unspecified positive `κ`. It has no `y_F`, no inequality `y_F > 2^2800`, and no statement equating its `i` or `W` to the lane's inverse bare-coupling endpoint. `YM.Bid.pricing_order` can raise a floor to support arbitrarily many pre-L requests, but it likewise has no such numerical value and is an ordering lemma, not a weak-coupling endpoint theorem.

`betaF` in `YM/Pressure/Seeds.lean` is a definition:

> ```lean
> def betaF (G : Gauge) (x : ℝ) (L : Side) := x+G.slopeConstant*Real.log L.val
> ```

[Definition source](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Pressure/Seeds.lean#L22-L27)

It specifies a one-step schedule with the symbolic `G.slopeConstant`; it supplies neither an explicit value for that constant nor an endpoint bound. This is not enough to identify it with the lane's `betaAt` trajectory. No inspected Lean declaration provides the requested endpoint even existentially at the `2^2800` scale.

## (iii) RG, effective action, coupling flow, and vacuum energy

### RG and effective-action scope

The central public statement is `YM.Nonperturbative.continuum` in [`YM/Nonperturbative/Continuum.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Nonperturbative/Continuum.lean#L52-L68):

> ```lean
> theorem continuum {G : Gauge} (hG : G.Simple) {b : ℝ} (hb : 0 < b) :
>     let R := fundedRun hG hb
>     R.family.path.levels.clock.kernel.penalty = b ∧
>     ∀ p : Extraction.Order, ∃ (q : Extraction.Order) (S : Table R.family.book)
>       (F : Final R.family (p.refine q) S) (L : EveryPhase.Almanac F)
>       (Q : Reader F.sector.derivatives F.sector.turns F.room.kernel.spin)
>       (M : Contacts.Devices F.sector.derivatives),
>       (Extraction.Order.mk Extraction.Sequence.full (p.refine q).per).Ordered R.family S ∧
>       FullVolume.PositionsUV R.family Extraction.Sequence.full ∧ Core.{u,v} hG F L Q ∧
>       OPE.Nesting.Uniform F Q ∧ M.basis = Q.port ∧ MultipleLight F M ∧
>       Nonempty (Contacts.Transport.SystemBasis M) ∧ Nonempty (Thresholds M)
> ```

It is a strong existential construction/reconstruction result for every positive kernel penalty and simple group. It does not expose in this declaration an explicit cutoff-by-cutoff effective-action flow bound, a two-cutoff finite-volume pressure estimate, or a numeric weak endpoint. The README's 17-theorem/100,168-declaration count is evidence of the reported formalized construction, not a substitute for matching the required interfaces.

`YM.CubicMatch.normal_series`, `real_sum_terms` and `compose_series` in `YM/AnalyticNext/CUBIC_MATCH/Terms/Normal.lean` are generic analytic lemmas. The exact `normal_series` statement is:

> ```lean
> lemma normal_series (k : ℕ) (hR : 0<R) (hf : ∀ i, ContDiff ℂ ω (f i))
>     (hu : Summable u)
>     (h : ∀ i x, x∈ball z R → ‖f i x‖ ≤ u i) :
>     ∃ r : ℝ, 0<r ∧ ∃ v : ι → ℝ, Summable v ∧
>       ∀ x∈ball z r, (∀ i, ‖iteratedFDeriv ℂ k (f i) x‖ ≤ v i) ∧
>         HasSum (fun i => iteratedFDeriv ℂ k (f i) x)
>           (iteratedFDeriv ℂ k (fun x => ∑' i,f i x) x)
> ```

The file itself warns: “Width assertions for the cubic payment are separate; this identification doesn't itself need period-uniform constants.” These lemmas justify differentiating an already controlled analytic series; they do not produce the required radius/majorant for actual Wilson pressures or bound the cubic defect across cutoffs. **Not direct for (i).** [Source, lines 9–35, 69–85](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/AnalyticNext/CUBIC_MATCH/Terms/Normal.lean)

### Coupling flow

`YM.UVNext.CouplingReset.Signal` in `YM/UVNext/COUPLING_RESET/Tuning.lean` is explicitly a set of hypotheses on an already obtained family. Its exact statement is:

> ```lean
> structure Signal (B : Directed G I Z K P) (p N m : ℕ)
>     (F : ℝ → Trail B.a p) (s : Set ℝ)
>     (V : ∀ i, Config G (B.a.S.side i p)) : Prop where
>   weak i : m ≤ i → i < N → flags (B.a.budget i).threshold (V i) = ∅
>   kinetic i : m ≤ i → i < N → 0 < key B N i (V i)
>   error i : m ≤ i → ∀ h : i < N, ∀ x∈s, ∀ y∈s,
>     let b := knob F; let κ := key B N i (V i); let Δ := b y (i+1) - b x (i+1)
>     ∀ z ∈ Icc (0:ℝ) 1,
>       |Δ*κ - ratioChange B.a p N (join b x y) (b y-b x) h.le (V i) z|
>         ≤ |Δ| * κ/4
>   activities i : m ≤ i → i < N → ∀ x∈s, ∀ y∈s,
>     let E := fun t => (F t i).activities.additive (B.a.budget i) (V i)
>     |E y-E x| ≤ |knob F y (i+1)-knob F x (i+1)| * key B N i (V i)/4
> ```

The source warns that the comparisons “need not be themselves physically reached” and that the assumptions are strong full-band-family hypotheses when paths are long or volume grows. `YM.UVNext.CouplingReset.Increment` is another conditional input record, not a theorem generating those bounds. These declarations formalize what a coupling-comparison service must satisfy; they do not directly establish the lane's matched `betaAt` comparison or (J). **Method/template only for (iii); not direct.** [Signal and Increment](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/UVNext/COUPLING_RESET/Tuning.lean#L50-L100)

### Vacuum energy

`YM.SectorNext.VacuumNormalization.stripped` and `restore` have the exact statements:

> ```lean
> def stripped (R : Rep G n) (U : Config G n) := Real.exp (- R.scalar) * R.eval U
> def strippedZ (R : Rep G n) := vacuumMass (stripped R)
> theorem restore (R : Rep G n) (U : Config G n) :
>     Real.exp R.scalar * stripped R U = R.eval U
> ```

This is an exact normalization identity for a representation, not a bound on `R.scalar` across volumes or cutoffs and not the pressure/vacuum comparison needed by (i). **No direct use for (i) or (J).** [Source, lines 78–84](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean)

The Sussman–Alpoge outline separately defines accumulated vacuum normalization by CP1:

> $$E_{(k+1)}=E_{(k)}+\mathsf e_k,\qquad E=E_{(K)},\qquad
> \mathsf e_k=\mathfrak n_k+\sum_X\left[\sum_{z\in X}E^{(k+1)}(X,P_\circ,z)+R^{(k+1)}(X,P_\circ)\right].$$

This is a definition/accounting rule, not the missing cross-cutoff estimate. The lane's repo already records a vacuum-identity correction in `research/ym4d/library/out-lsc-issue.md`; that correction should remain visible when any vacuum-energy statement is transferred.

## Direct-use verdict

* **(i) Pressures/cubic defects at a fixed physical size across cutoffs:** no direct declaration found. `Teller.Grants` is an RG cost-per-seed theorem; the cubic-match lemmas exchange derivatives with a controlled series but do not supply the Wilson pressure bounds.
* **(ii) `y_F > 2^2800`:** no direct declaration found. The existential thresholds in `Grants` are unspecified and are not identified with `y_F`.
* **(iii) RG/effective action/coupling flow/vacuum energy:** the release has formalized RG-dependent construction and useful conditional interfaces, plus exact local normalization identities. They may guide a port after a definition-by-definition match, but none of the inspected statements directly supplies the lane's finite-volume pressure, two-cutoff matching, or explicit endpoint. No statement here upgrades the lane's working status.

**Credit.** The OpenAI-authored release and the `yang-mills-group` authors are credited for the Lean construction and its formal proof. Ethan Sussman and Levent Alpoge, with Claude and Codex, are credited for the outline and complete account; Tadeusz Bałaban is credited for the cited RG method. The repository search and lane notes above remain separate from that external formalization.

RESULT: Usable directly for (i): none found. For (ii): none found; existential RG thresholds are not the `y_F` bound. For (iii): the continuum theorem is a formal existence/reconstruction result and the RG, coupling-reset, cubic-series, and vacuum-normalization declarations are useful source material, but none directly supplies the lane's required estimates.
