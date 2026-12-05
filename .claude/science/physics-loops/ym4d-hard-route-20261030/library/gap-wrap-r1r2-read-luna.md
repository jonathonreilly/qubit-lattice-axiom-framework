## Repo search

Terms: `wrap`, `wrapping`, `large-field operation`, `WRAP-H`, `relative large-field expansion`, `relative large-field stability`, `Peierls`, and `p_0`. Refs: `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141`. I searched the requested Markdown and TeX files, then narrowed the relevant matches to the YM4D paths.

| Ref and file | Exact statement (short quote) | Relation to this target |
|---|---|---|
| `origin/main:research/ym4d/library/open-registry.md:38` | “Kernel form of the re-filed Lipschitz step. Stated; proof incomplete” | It bounds differences between re-filed RG runs, with a large-field-region term. It is not a probability or a fixed-exterior large-field/small-field mass comparison. |
| `pr/10114`, `pr/10133`: `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/PROBABILITY_SENSITIVE_RETURN_ASTRA.md:516` | “precisely the missing relative large-field stability needed by a Gaussian integration-by-parts expansion” | This is a soft-route statement about PS9, not the hard-route label operation here. The same sentence occurs on both refs. |
| `pr/10114`, `pr/10133`: `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/PROOF.md:5062` | “the right object is a per-scale-block (Peierls-type) bound, E8* below” | This is a different soft-route event under a Wilson measure. Its E8** supplier is marked open at lines 6283–6296; it does not bound WRAP-H label histories. |

The same soft-route hits occur in snapshots on those refs. No targeted hit supplied (r1), (r2), or a bound for a wrapping history in this hard-route measure. This is a record of the searches, not an absence proof. No WRAP owner appears in `library/open-registry.md`; existing `library/gap-wrap-read-luna.md` (row 1933) covers vacuum bookkeeping, and `library/gap-wrap-fable.md` (row 1934) covers the WRAP-H reduction. I do not repeat those results here.

## Provenance and prior scope

Codex research reading; model and effort are not exposed by this runner. Checkout `edfcb7e97ba6240728cc179d8d0cd16bb97153e`; not an audit. No proof or computation was done. The requested prior file `library/prior/gap-wrap-r1r2-read-luna.md` is absent.

## Source index and scope

I used `library/sa-index/README.md`, searched the outline chunks and `obligations.md`, read the neighboring large-field-history rows in chunk 16, and read the CA index around Theorem 4.33. The index calls CA-I `4.33:thm-stability` PROVED; the prior `4.32:prop-positivity-dichotomy` is OUTSTANDING (`library/sa-index/ca-full/index.tsv:568–570`). These are the account's declared statuses. The account's Theorem 4.33 still takes the positivity dichotomy as a hypothesis in (h1).

Existing lane context: `library/gap-wrap-fable.md:259–347` states WRAP-H and proposes (r1) and (r2). `library/gap-term-read-opus.md:64–79` records the all-small-field-label comparison and says an extensive relative expansion is still needed. `library/gap-wrap-read-luna.md` already answers the vacuum-number question; it does not establish the conditional bounds below.

## Answers

### q1. Does the account state (r1), or imply it? — NO

CA-I (h4)(c) only upper-bounds the label's vacuum term using $C_\Gamma(g_k)|\Gamma_k|$ and the sizes $|Z_j^+|_j$ (157039–157050). Then (h5) bounds each label-term norm uniformly over every real exterior block field. Its majorant is “independent of $V^{\mathrm{ext}}$” (157052–157061), but the bound contains $-E_k[\mathcal S]+C_{\mathrm{maj}}\sum_{n=0}^k|\Gamma_n|$. It does not preserve the exterior integrand as a factor, or state a cost $e^{-p_0|Y|}$ for the cubes of a particular operation. Clause (h6) only sums the label majorants by $e^{c_MN_k}$ (157064–157069). The lower member (i-b)(1) is a global density floor from the empty label; the theorem says its upper member holds “after integration only” (157084–157095).

The later CA-II route is more direct: it proposes a quotient estimate for simultaneous creations, but says it is “annealed in the fields” and conditions only on past labels, not field configurations (CA-II 106196–106231, 106247–106253). That does not imply the fixed-exterior factorization in (r1).

Sources: [CA-I Theorem 4.33](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L157028-L157095); [CA-II Proposition 8.6 route](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L106171-L106253).

### q2. Does the account state (r2), or imply it? — NO

Theorem 4.33(i-b)(1) bounds the whole density below by the empty-label small-field term; it is not a conditional integral over an arbitrary $Y$, with arbitrary allowed exterior data fixed (CA-I 157084–157089). CA-II 8.6 says a proof of its open creation-rarity proposition must supply a “lower bound for the local small-field integral next to an arbitrary large-field region” (106171–106219). It also says the proposed creation estimate integrates out child fields and is conditional on past labels only. Its field-conditioned version “cannot be expected to hold uniformly” (106247–106260); the stated obstruction is expressly an indication, not a proof. Thus the account identifies a related missing denominator bound, but does not give (r2).

Source: [CA-II Proposition 8.6 and route](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L106171-L106260).

### q3. Do Balaban's papers state (r1) or (r2), in any form? — YES, with scope limits

**(r1), related form.** The paper is Balaban, “Large Field Renormalization. II. Localization, Exponentiation, and Bounds for the R Operation,” CMP 122 (1989), 355–392. In §1, (1.71)–(1.75), the operation is localized to a component, its integrations “factorize in components of $Z$,” and the bound acts on an exterior function through its supremum (`~/ym4d-lead/papers/cmp122b.txt:1211–1280`). Equations (1.79)–(1.85) carry products of large-field factors across components and steps (`:1435–1459`, `:1585–1614`); (1.89) gives a per-region factor (`:1660–1668`). These are operator-majorant precedents for (r1). They do **not** literally give the proposed $e^{-p_0(g)\,\#\mathrm{cubes}(Y)}$ under the account's arbitrary label/exterior convention: the displayed factors are organized by components and linear-size terms. The account itself distinguishes the per-region gain, of order $p_0(g_j)^2$ per unit of linear extent, from the per-cube factor needed for adjacent creations (CA-II 106247–106253).

**(r2), restricted form.** CMP 122b §1 (1.10)–(1.11) states that “the integral is bounded from below by $\exp(-O(1)|\Lambda|)$” for its allowed external configuration (`~/ym4d-lead/papers/cmp122b.txt:172–184`). CMP 122a's normalization construction uses local denominators determined by small-field effective actions and positive, nonempty integration domains (Introduction (0.3)–(0.4), `~/ym4d-lead/papers/cmp122a.txt:57–90`; §1 (1.100)–(1.101), `:1494–1514`). The account attributes the more specific local lower bound in CMP 122a §§1–3, (1.100)–(1.102), only to regions meeting Balaban's conditions (i) and (ii) (CA-II 106206–106223). This is an $e^{-C|Y|}$-type precedent, not a bound for every exterior field allowed by every label. The OCR layer is imperfect; in `cmp122a.txt` equation (1.102) is not separately legible, so its exact scope here follows the account's explicit citation.

Source for the scope distinction: [CA-II 8.6 route (R1)](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L106196-L106225).

### q4. Is the relative large-field expansion named open? — YES

CA-II labels Proposition 8.6 “Conditional rarity of simultaneous creations. Proof outstanding” (106171–106193). Its R1 route formulates the large-field-operation quotient and says the local small-field denominator bound must be established for arbitrary large-field regions (106196–106225). The same passage says Balaban supplies that denominator only for regions satisfying conditions (i) and (ii). This is the account's explicit open version of the relative comparison. The outline's broader history and rarity inputs are also indexed as assumptions/open requirements in `library/sa-index/chunk-16.md` and `obligations.md`; the precise fixed-exterior quotient is clearest in CA-II's R1 route.

Source: [CA-II Proposition 8.6](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L106171-L106225).

### q5. Is there a full-measure Peierls-type bound? — YES, qualified

CA-II Theorem 8.7 is titled “Rarity of young large-field blocks.” It defines the normalized history measure $\tilde\nu=\tau/Z$ and bounds the probability of a live cell or a creation at a level, under its listed hypotheses (107908–108007). At depth $K-j\ge u_\gamma(g)$, the theorem gives an $e^{-\theta p_0(g_j)}$ one-point live-cell bound and an $n_\square C_L e^{-\theta p_0(g_j)}$ per-block creation bound (107994–108005). The per-cell statement needs translation covariance (XI), which the account marks incomplete (107972–107974). Without (XI), the theorem still gives a spatial average over cells (107975–107982).

This is an unconditional bound under the normalized full history measure for a cell or a local creation event. It is not a size distribution for arbitrary connected components and does not bound the wrapping event WRAP-H. The multi-cube conditional creation estimate that could support a stronger Peierls sum remains the proof-outstanding Proposition 8.6. The inspected CMP 122 texts give operation factors and cluster activities, not a normalized full-measure component-size bound of this form.

Source: [CA-II Theorem 8.7](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L107908-L108007).

## Summary

| Question | Verdict | Finding |
|---|---|---|
| q1 | NO | The account has uniform-in-exterior norm majorants and an aggregate label sum, but not the factorized exterior integrand with a per-cube (p_0) price. |
| q2 | NO | The global empty-label floor is not the fixed-exterior local denominator; the account names that local bound as missing for arbitrary regions. |
| q3 | YES, qualified | CMP 122b has componentwise operator and large-field factors; CMP 122a/b have local-integral lower bounds for restricted admissible domains. Neither citation alone supplies the full arbitrary-label version. |
| q4 | YES | CA-II Proposition 8.6 names conditional creation rarity as proof outstanding and gives the local quotient route. |
| q5 | YES, qualified | CA-II Theorem 8.7 gives unconditional one-point live-cell and per-block creation probabilities under stated hypotheses; it is not a WRAP-H or arbitrary component-size estimate. |

RESULT: The account does not state or imply the fixed-exterior factorization (r1) or uniform conditional floor (r2). Balaban gives related componentwise majorants and local small-field denominator bounds on restricted domains. CA-II names the needed general comparison as open. A normalized full-history measure has a conditional-hypothesis one-point rarity bound, but not the wrapping-history bound required by WRAP-H. No proof or computation was attempted.
