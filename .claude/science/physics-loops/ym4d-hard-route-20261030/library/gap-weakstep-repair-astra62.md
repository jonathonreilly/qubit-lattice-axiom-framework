# Repo search

**CITED.** Row 2124, repair of row 1847. Research text at `3b75c200b`. The five refs searched were `origin/main@8b11ae2bb95e`, `pr/10114@f76f6c649cff`, `pr/10133@89faef229ff6`, `pr/10134@1e70c7211a2c` and `pr/10141@c73ad7b177d9`. Two case-insensitive searches of their Markdown and TeX returned no hits. They included `DensityLocality`, `DensityForgetting`, `LocalityOfTheDensitiesProof`, `gap-weak-?step`, `range_ge_side`, `groundDensity_forget`, `chain_tail`, `DensitiesAlongMoves`, `density_locality_arith`, `densities_are_local` and `GasDensitiesForget`.

- A broader search for `density locality`, `ground densities`, agreement at coarse distance and a locality prefactor reached its 35-line cap on generic ground-state results. The follow-up restricted to the YM directories gave two distinct hits. On PRs 10114/10133, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MANUSCRIPT_RG.md:523–528` controls the Gaussian prefactor of a bare stationary branch and leaves full-density locality open. On main and PR 10141, `research/ym4d/library/t0-tree.md:213` lists profile locality and prefactor monotonicity among R9 witness inputs. Neither gives an admission bound for this map.

## Prior work on the repair

- Row 1847 identifies the five-term locality estimate and a single `chain_tail` projection. Its Grok check attributes $2^{2881}$ to the fifth term with the rate margins removed. Both reports identify a separate call that fills the range field of a chain context. [Fable, sections 1 and 3](gap-weak-step-fable.md#L88), [Grok, fifth term and range field](gap-weak-step-fable-check-grok.md#L66).
- Row 1464 identifies the side, base-depth and geometry hypotheses at their consumers. Row 2094 identifies the existential witnesses in the returned threshold. Rows 1850 and 1859 study other maps. Row 2123C proposed this repair and row 2123R assigned it to 2124. The task-specific prior digest is absent at this pin. The November 8 digest covers older obligations. The registry search found no competing row for these two density estimates. [Row 1464](lean-step-side-read-opus.md), [row 2094](gap-weakend-inventory-luna.md), [row 2123C](prior/repair-scan-C-luna.md), [November 8 digest](prior/repo-search-2026-11-08.md), [registry](open-registry.md), [FINISH rows 2123R–2124](../FINISH.md#L2208).
- Carbon (agy), row 1849, Theorem 4.2, bounds a diameter-weighted polymer tail for an exact marginal, assuming uniform fluctuation covariance decay. Carbon explicitly compares this with row 1847 at line 445. The proof does not instantiate the two release predicates. A further five-ref search for `IsLargeRange.range_large`, `ChainContext.large_range`, `ZetaOfAGroundIsBorelProof` and the integer base below returned no hits. [Carbon's construction](gap-crux-carbon2.md#L201).

**CITED outline and account.** The outline selects $Y_H$ “above every required floor” after fixing the marked-chain constants. Its Proposition 4.6 sketches sourced locality and calls its small-field core “to be proved”. CA-III, section 9.2, gives a conditional $q^{a+1}$ bound on the contribution of a component of *age* $a$. Its history modulus majorant is outstanding. Neither statement fixes a spatial agreement radius in the release. Credit Ethan Sussman and Levent Alpoge, with Claude and Codex, for the account and release, and Tadeusz Bałaban for the RG papers. [Floor index](sa-index/chunk-19.md#L72), [density index](sa-index/chunk-21.md#L70), [obligations](sa-index/obligations.md#L1109), [outline floor choice at 31a47c543775](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L20745-L20758), [Proposition 4.6](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L22871-L22879), [CA-III theorem](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L34033-L34070), [Bałaban source record](lit-balaban.md).

## Decision fixed before calculation

Trace the release map's uses of density locality and density forgetting. Stop if a consumer needs the clean estimate at the first natural radius $m$ with $r\le 4Lm$ (K1). Also stop if the remaining inequalities imply $\log_2 x\ge2881$. Otherwise seek an explicit admitted step. Here $x>0$ is the stage inverse coupling and equals bare Wilson $\beta$ at stage zero. Write $r=\lceil x^{1/100}\rceil$, $r'$ for the next range and $L$ for the block side.

## Release source and local consumers

**CITED.** The direct-name census covers all 17 Lean files under `lean/gapchain/` and finds zero matching lines. Thus there is no local radius or direct bound to list. `PurIo.lean:101–115,299–310` uses the parameter assignment through a run table and total flow. The two imports of the release are at `Stage0.lean:5–6`. It names upstream revision `3932084a9b82` at lines 11–15. The cited RG proof modules are absent from this checkout and the supplied account snapshot. The entries below identify upstream calls recorded in source-reading notes. Their exhaustiveness across the upstream release is unverified. [Census script](../ym4d-weakstep-repair/check.py), [Stage 0](../lean/gapchain/GapChain/Stage0.lean#L5), [run-table use](../lean/gapchain/GapChain/PurIo.lean#L101).

| Upstream site at `3932084a9b82` | Radius and bound at this site |
|---|---|
| `LocalityOfTheDensities.lean:42–43` and `LocalityOfTheDensitiesProof.lean:312–336,650–654` | Producer. For every natural $s$ with $r\le4Ls$, agreement gives a block-activity difference at most $\exp(-\mathrm{rt}\,s/32)$. Its quantified conclusion alone does not establish a K1 consumer. |
| `FromDoubleRatioOverHeldBondsProof.lean:132–133`, `FromTwoSumsOnABoxProof.lean:189–190`, `FromZetaOfAGroundIsBorelProof.lean:87–88` | These supply `densities_are_local` to the image hull expansion and pass the expansion into the return. They pass whole propositions without selecting a radius. `DensitiesOfTheImageProof.lean:457,469,473–478` takes the corresponding existence witnesses into a maximum. |
| `DensitiesOfTheImageProof.lean:268–287,288–308` | The ground-density comparison has outer radius $m\in\mathbb N$ with $r'\le64m$. Row 1847 locates the block-locality use at 306–308. It does not print the actual Lean arguments there. The local evidence fixes the outer radius, but does not certify the least inner block-agreement radius $s$ or its allowable prefactor. |
| `DensitiesOfTheImageProof.lean:492,349–354` | The sole named projection of `FloorConditions.chain_tail` in Grok's walk is stored at 492 and applied at 349 in `groundDensity_forget`. The final bound on the difference of ground densities is $\exp(-\mathrm{rt}\,m/4096)$. |

**PROVED for the last call's radius restriction.** At a fixed step, the caller needs the three-term tail bound only at integers $m\ge\lceil r'/64\rceil$. The floor supplies it when $r-1\le64m$. Since $r-1\le r'\le r+1$, the two lower cutoffs differ by at most one integer. With only the adjacent-range inequalities, $r'=r-1$ permits equality. The unchanged comparison needs the sum of the three terms at most $\exp(-\mathrm{rt}\,m/4096)$ at each radius it uses. This leaves their individual error budgets free. Global acceptance of a prefactor or of a larger cutoff remains unverified. [Row 1847, range clauses](gap-weak-step-fable.md#L42), [tail and open locality question](gap-weak-step-fable.md#L193), [Grok, floor projection and assembly](gap-weak-step-fable-check-grok.md#L44).

## The admission inequality that stops the repair

**CITED.** The same step has base depth $J=T.\mathrm{baseDepth}$, side $L$ and range $r$ satisfying

$$
625\le J,\qquad 11\,2^{12}J<L,\qquad 64L+2^{16}\le r.
$$

The first two are `J₀_ge` and `L_gt` in `ParametersOfARenormalizationStep.lean:98,101`. The step-level form of the second is `depth_lt`. Row 1464 locates uses in `BlocksReadTheirBoxesProof.lean:1476` and `FlowWhereTheExpansionReturnsProof.lean:112`. The last inequality is the field `IsLargeRange.range_large` at `GeometryOfFreeBonds.lean:22–23`. The call in `ZetaOfAGroundIsBorelProof.lean:976–978` fills `ChainContext.large_range` with exactly that inequality. Fable's weaker control failed at this line. Grok separately read its goal. This is a requirement of an existing geometry consumer for every choice of the two density bounds. [Side and depth](lean-step-side-read-opus.md#L30), [depth uses](lean-step-side-read-opus.md#L86), [range consumer](gap-weak-step-fable.md#L88), [Grok's reading](gap-weak-step-fable-check-grok.md#L105).

**PROVED by hand.** Drop every numeric constraint from the two density estimates. Also discard the separate side constraint $2^{40}\le L$. Even in this relaxation integrality gives

$$
L\ge11\,2^{12}\cdot625+1=28{,}160{,}001,\qquad
r\ge64\cdot28{,}160{,}001+2^{16}=1{,}802{,}305{,}600.
$$

Define $b=1{,}802{,}305{,}599$. If $x\le b^{100}$, then $x^{1/100}\le b$. Taking the ceiling would give $r\le b$. Hence $x>b^{100}$. Already $b>2^{30}$ forces $\log_2 x>3000$. Dropping both density constraints enlarges the set of candidate steps. Even that larger set is empty for $x\le2^{2881}$. This triggers the numerical stopping rule for every choice of the consumer thresholds.

The exact base gives the sharper integer exponent $3074$. To check it by hand, write $b=6875\cdot 2^{18}+2^{16}+63$. It lies strictly between $6875\cdot 2^{18}$ and $6876\cdot2^{18}$. Since $40\cdot6875>67\cdot4096$ and $25\cdot6876<42\cdot4096$,

$$
\frac{67}{40}<\frac{b}{2^{30}}<\frac{42}{25}.
$$

Now $67^2=4489>4480$, so $(67/40)^4>(14/5)^2=8(49/50)$. Also $42^4=3{,}111{,}696<3{,}125{,}000=8\cdot25^4$. Raising the fourth-power bounds to the 25th power and using Bernoulli's inequality $(49/50)^{25}\ge1-25/50=1/2$ gives

$$
2^{3074}<b^{100}<2^{3075}.
$$

The upper comparison bounds $b^{100}$ only. The release also has to supply its other witnesses. With the literal $L\ge2^{40}$, row 1847 already obtained $x>2^{4600}$ from the same range consumer. The $3074$ exclusion survives discarding that literal and both density costs. It applies to this repair while the other admission interfaces are kept. [Prior literal-side bound](gap-weak-step-fable-check-grok.md#L113).

**Other range interfaces from row 1847, open item 2.** `DensitiesAlongMoves.lean:36` asks for $2^{20}(L+n_0+1)\le r$. Since $n_0\ge4096$, this gives $r-1>2^{32}$ and $x>2^{3200}$. At `EnergyNearAClassProof.lean:4371` the hypothesis is $2^{14}L+2^{11}(m_1+2^5)+2^{20}\le r$. Already $L\ge2^{15}$ and $m_1\ge0$ give $r-1>2^{29}$ and $x>2^{2900}$. These are implications of the quoted interface types. Their optimal constants at downstream uses remain unverified. The stopping test uses the identified `ChainContext` call. [Range interfaces](gap-weak-step-fable.md#L164), [step-level side and base-size bounds](lean-step-side-read-opus.md#L25).

## Verification and disposition

**PROVED** is the written arithmetic implication from the three cited clauses. The Python diagnostic reproduced the base and both strict bounds. The Lean 4.36.0 replay states the natural-number implication, the exact base, the power bracket and the two additional integer base comparisons. From the lane folder its command is `lean -M 1024 ym4d-weakstep-repair/Admission.lean`. The trusted base for that replay is Lean's kernel with `Init` and ordinary `decide`. No declaration was elaborated here because the Lean executable was unavailable. The proof above uses the written inequalities. [Integer diagnostic and source census](../ym4d-weakstep-repair/check.py), [Lean replay](../ym4d-weakstep-repair/Admission.lean).

**ARGUED disposition.** K3 applies to the repair that changes the two density estimates and keeps the other admission interfaces. The K1 question and the globally weakest consumer statements remain unresolved. The numerical stop ends the search for an explicit $x$ in this row. Row 2094 identifies the missing upper bounds for the admissible assignment and the returned maximum of witnesses. The argument uses no **GUESSED** inputs. The $3074$ deduction is author-only. Grok checked the cited geometry clauses in row 1847. [Witness inventory](gap-weakend-inventory-luna.md#L113).

**CITED yardstick.** The existing strong result covers bare Wilson SU(2), all plaquette signs, $0<\beta\le7/10$, and rectangular four-tori with all periods even and at least six. Credit Neon (agy) for the link colouring used in rows 2116–2119. The weak endpoint is existential with $y_F>2^{2800}$ a lower bound on admissible thresholds. No lemma in the intervening band or new research status follows here. [FINISH yardstick](../FINISH.md#L72), [row 2116 construction](gap-sfsheet-repair-astra62.md).

RESULT: Killed by the numerical stopping rule (K3). A required geometry interface already forces $x>1{,}802{,}305{,}599^{100}>2^{3074}$ even after both density costs are removed. No explicit step, certified beta or torus family for this repair. The weak endpoint remains existential.
