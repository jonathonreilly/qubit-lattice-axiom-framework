# Gap wrap read: vacuum terms and wrapping domains

## Repo search

The repository-wide scan used `vacuum number`, `torus-independence`, `Theorem 4.38`, `wrapping domain`, `wrapping terms`, `E_k`, `pressure as a limit`, and `log Z ... torus`. A targeted scan in the YM4D lane paths used `vacuum numbers vac_j`, `vacuum density is local`, `torus-dependence at most`, `torus-dependent wrapping`, `vacuum-energy densities`, and `pressure cannot drop`. Refs: `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141`. The relevant targeted hits were in `pr/10134`; no comparable hits appeared on the other four refs.

- `.claude/science/physics-loops/ym4d-hard-route-20261030/parts/hard-core--mapped.md:282` says the two tori “carry the same vacuum numbers vac_j through level K', up to tails” and proposes a CT4 consequence if Text 5 closes. Close to the vacuum comparison, but explicitly a proposed, not-yet-proved conditional route; it does not establish an absolute bound on the account's (E_k).
- `.claude/science/physics-loops/ym4d-hard-route-20261030/parts/upper-chain.md:348` states the proposed CT4 comparison: “the pressure cannot drop by more than c_F ... per site,” then says it is unsettled. Close in observable and volume comparison, but a per-site target, not a proved account estimate.
- `.claude/science/physics-loops/ym4d-hard-route-20261030/parts/upper-chain.md:388` proposes an extensive constrained vacuum “with torus-dependence at most order one per a_*-cell.” It labels this new and gives a reason to believe it. Close to (WRAP), but neither a proof nor an account result.

A broader first search also hit independent-route text about wrapping polymers and analytic terms in `parts/hard-core--independent.md`; it is not a statement about the account's vacuum number and is not used as evidence here. `library/prior/repo-search-2026-11-08.md` is absent. The supplied task context names rows 1828 and 1930 as repo prior work. Registry search found no `WRAP`, `TERM-R`, or `gap-wrap` owner; related but distinct entries are `TWO-PER`, `WMIX-SLICE`, and `ANISO-TAIL` in `library/open-registry.md`.

Provenance: gpt-6-luna high, reading-only for FINISH row 1933, on checkout commit `5d79b0105`; no audit, proof, or computation. Sussman and Alpoge authored the complete account with Claude and Codex; credit remains with them. I read the primary ranges named below from the local copies at commit `31a47c543775`.

The operating map `docs/ai_methodology/SCIENCE_WORKFLOW.md` was absent from this checkout, and this checkout has no `origin/main` ref; I could not read that file.

## Index and prior work check

I searched `library/sa-index/README.md`, all outline chunks, `obligations.md`, and the complete-account index for vacuum number, (E_k), unit configuration, wrapping, torus independence, pressure, and the cited equation/line ranges. I read neighboring index rows for the matches, then the cited outline ranges: `YM4_sketch_500.tex` 6335–6357, 21518–21523, 22249–22302, and 26859–26932. The outline index marks its effective exponent at lines 6335–6349 as a definition and its vacuum bookkeeping at 6351–6357 as supplied-rule dependent. The outline says wrapping domains have a lower bound on (d_j(X)) and their exponential decay is used (21518–21523). Chunk 20, lines 22251–22302, records once-only vacuum accounting and leaves quantitative vacuum estimates as requirements. Chunk 24, lines 26875–26923, states the common-density plus decaying-tail construction as a hypothesis/conditional estimate and says actual common runs remain open. These outline entries are not evidence that the account proves (WRAP). Sources: [outline effective action, lines 6335–6357](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L6335-L6357); [outline wrapping domains, lines 21518–21523](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L21518-L21523); [outline vacuum bookkeeping, lines 22249–22302](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L22249-L22302).

The complete-account index marks CA-I Theorem 4.38 (line 58187), CA-I Theorem 4.20 (line 61095), CA-II Lemma 8.22 vacuum-energy density (141276), and CA-I Proposition 4.21 volume sums (61352) as PROVED in the account's declared status. Their source statements retain their assumptions. The prior `library/gap-term-read-opus.md` already identifies CA-II's per-volume vacuum-density estimate and the distinction between cubic untwisted tori and the former consumer's boxes. `library/gap-term-repair-fable.md` sections 4.1–4.3 already proposes (WRAP), but says its large-field wrap and (E_K) steps are open. I use those prior conclusions as the question to check, not as a substitute for the source passages.

## Answers

### (w1) What is the vacuum number at step (k)? — YES, it is a scalar subtraction; the two account notations must be kept distinct.

CA-I writes the effective action as (-A+\mathbf E_k+\mathbf R_k+\mathbf B_k-E_k). The number is the field-independent term subtracted from the action. CA-I defines \(\mathbf E_k\) and \(\mathbf R_k\) by subtracting their localized unit-configuration values, summed over levels (j\le k) and domains (X\subset\Lambda_j). It says the boundary part \(\mathbf B_k\) is not differenced and contributes no unit value to (E_k). Short source quotes:

- “the effective action, as a function of the background configuration” — CA-I 60997–61005.
- “(E_k) is a number, into which the subtracted unit-configuration values enter” — CA-I 61016–61029.
- “contribute no unit-configuration value to (E_k)” — CA-I 61025–61029.
- “rho_k dV_k is a sum over the admissible sequences of domains” — CA-I 61045–61051; the label-sum representation is stated schematically.

CA-II uses (E_m) for its torus's accumulated vacuum normalization. Under its standing assumptions, it is the bare-density normalization less the Gaussian normalizers of the (K) steps, and exactly the sum of the level vacuum pieces for (j<K). Each level consists of (1) step normalization numbers built from \(\log g_j\), \(\log z_j\), SU(2) constants, and lattice counts; (2) the sum of \(\mathbf E^{(j+1)}(X,1,z)\) over sites and domains containing them; and (3) the sum of \(\mathbf R^{(j+1)}(X,1)\) over domains. Quotes:

- “This number is (E_{m''}=\sum_{j<K}E^{(j)}_{\mathrm{vac}}(\mathbb{T}_{m''},\mathbb{T}_{m''}))” — CA-II 141286–141313.
- “built from \(\log g_j\), \(\log z_j\) and constants of \(\mathrm{SU}(2)\)” — CA-II 141299–141304.

Thus CA-I's (E_k) is the scalar in the step-(k) effective action; CA-II's (E_m) is the torus-indexed accumulated normalization used for its density comparison. They are related bookkeeping objects, not interchangeable subscripts. The source says the representation theorem's conclusions are conditional on its stated hypotheses and inputs (CA-I 61090–61116; CA-II 141276–141346).

Sources: [CA-I 4.20 action and subtraction, lines 60997–61029](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L60997-L61029); [CA-I label sum, lines 61045–61062](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L61045-L61062); [CA-II 8.22, lines 141276–141346](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L141276-L141346).

### (w2) Absolute versus per-site vacuum comparison — NO absolute volume-free bound is stated; YES, a per-site bound is stated.

CA-II bounds the difference of the *densities* (E_m/(2L^m)^4) and (E_{m'}/(2L^{m'})^4) by a finite \(\bar\delta_{\mathrm{vac}}\), independent of both torus exponents, cutoff, and couplings. This confirms row 1828. It does not bound \(E_m-E_{m'}\) by a volume-independent number. Nor does the lemma give a volume-independent error between the full (E_m) and only the sum of local unit-configuration values: its exact definition also contains the step-normalization and Gaussian-normalizer counts. CA-I gives the local-value bookkeeping identity, not a volume-free residual estimate.

Quotes:

- “the vacuum-energy densities of \(\mathbb{T}_m\) and \(\mathbb{T}_{m'}\) satisfy” — CA-II 141374–141386.
- “\(\bar\delta_{\mathrm{vac}}\) depends only on (L) and \(\mathfrak{p}\)” — CA-II 141381–141386.

Decision: **NO** to an absolute bound on total vacuum numbers or an absolute locality error; **YES** to a cutoff- and side-independent bound on the difference of densities, under the lemma's assumptions. For two cubic sides (V_m=(2L^m)^4) and (V_{m'}=(2L^{m'})^4), the asserted consequence is only \(|E_m/V_m-E_{m'}/V_{m'}|\le\bar\delta_{\mathrm{vac}}\), not \(|E_m-E_{m'}|\le C\).

Source: [CA-II 8.22, lines 141374–141386](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L141374-L141386).

### (w3) Does Theorem 4.38 give torus independence for local terms? — YES, conditionally, for specified terms on nonwrapping domains; NO, it does not cover (E_k).

The theorem assumes its seven listed inputs and \(H_j\). It makes (E^{(j)}) on a nonwrapping domain intrinsic, and identifies (R^{(j)}) with a lift-based family on such domains. It also gives label-trace dependence for the named (B^{(j)}), (\mathbf B'^{(j)}), (\mathbf T^{(j-1)}), and (\mathbf T'_j) objects. These claims concern localized terms/operations; (E_k) is absent. In fact the theorem's locality clauses expressly restrict the relevant domains to nonwrapping sets. The account's status index calls the theorem PROVED, but that is conditional on the displayed assumptions.

Quotes:

- “Let \(X\in D_j(\mathfrak{s})\) be non-wrapping” — CA-I 58274–58287.
- “every term or operation ... localized in a non-wrapping \(W\) is intrinsic” — CA-I 58344–58348.
- “the functions \(\mathfrak r^{(j)}(\hat X;\cdot)\) form one family” — CA-I 58379–58395.
- “depend on \((\mathfrak{s},\text{label})\) only through the trace” — CA-I 58396–58405.

No clause says (E_k) is a sum of torus-independent local pieces up to a wrap-localized error. For (E_k), CA-I only gives the unit-configuration subtraction in equation (4.20:eq-representation-5); CA-II separately gives the density estimate above.

Source: [CA-I Theorem 4.38, lines 58187–58411](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L58187-L58411).

### (w4) What decay is available, including for wrapping large-field terms? — YES for local/label-volume estimates under hypotheses; NO for the K-free wrap comparison required by (WRAP).

For each localized term other than the boundary exception, CA-I Theorem 4.20 gives a bound by a constant times \(e^{-\kappa d_j(X)}\); newly created terms have rate \((1+4\beta)\kappa\). Here (d_j(X)) is Balaban's linear domain size, measured in scale-(j) units and divided by (M). The theorem's boundary exception distinguishes:

- A new boundary term \(\mathbf B'^{(j)}\) with no older live second-class region has the stated relative-size bound \(O(1)c_1 e^{-(1+\beta/2)\kappa d_{j,Z}(X)}\), with (c_1\in\{e^{-p_0(g_j)},\alpha^{1/3}\}).
- Other boundary terms containing/retaining live regions have only (C e^{-c d^\theta(X)}). The account explicitly says it has no lower bound on (d^\theta(X)) in terms of the relative length (d_{j,Z}(X)). Thus one cannot silently replace this by decay in the wrap distance.

Quotes:

- “except for the boundary terms ... bounded there by \(\mathrm{const}\cdot e^{-\kappa d_j(X)}\)” — CA-I 61118–61130.
- “each of them is bounded by a constant ... times \(e^{-c\,d^\theta(X)}\)” — CA-I 61165–61177.
- “it asserts no lower bound of \(d^\theta(X)\) in terms of \(d_{j,Z}(X)\)” — CA-I 61172–61177.

There is a distinct, relevant control for stored *wrapped* large-field terms. Proposition 4.21 says, under the relative-format and counting assumptions, their per-cube weighted sum has a finite bound, with a depth factor for older terms. It states that the factor from summing the four cut-cell families is absorbed by four units of decay from the per-cube stored-wrapped-term bound. This propagates the correlation theorem's volume bound to \(\mathfrak v+\mathfrak v^{\mathrm{rel}}\). The proposition therefore does cover such terms for that label-volume/correlation estimate. It does **not** say their full torus contribution is equal on different tori or exponentially small in torus side, nor does it supply the absolute vacuum error in (WRAP).

Quotes:

- “At the large-field site, a wrapped term \(v\) contributes” — CA-I 61373–61377.
- “These four units are available in every case” — CA-I 61373–61377.
- “A term never outlives its pockets” — CA-I 61386–61388.

The large-field operations remain in the exact label sum (CA-I 61045–61062). So the careful reading is: individual localized-term bounds plus a conditional weighted per-cube sum for stored wrapped terms are present; a K-free, torus-independent reduction of all wrapped labels is not.

Sources: [CA-I Theorem 4.20, lines 61118–61177](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L61118-L61177); [CA-I Proposition 4.21, lines 61352–61436](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L61352-L61436); [CA-I wrapped-term lemma, lines 73914–73947](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_I.tex#L73914-L73947).

### (w5) Other partition/pressure comparisons — YES, finite comparisons exist; NO, no thermodynamic-limit error bound is asserted.

1. **CA-II 8.22 trace sub-additivity.** For bare Wilson partition functions on mirror-periodic tori with even cell counts, enlarging one side by `k` gives `Z_{n^(mu,k)}(W) <= Z_n(W)^k`; enlarging all four sides gives `Z_{kn}(W) <= Z_n(W)^(k^4)`. At `W=0`, taking logs gives a direct inequality on different-size tori, with no additive error. It is not a two-sided pressure estimate. Quote: “For every n as above ... let n^(mu,k)” — CA-II 141025–141034.

2. **CA-III 9.98 rectangular-volume transfer.** The account compares normalized partition functions per cell monotonically for componentwise ordered even cell-count vectors. It also bounds the zero-source pressure drop from the small cubic torus to a larger rectangular torus by `c_L(B + delta_bar)` in reference-volume units; `delta_bar` is the CA-II vacuum-density mismatch. Quote: “The cubic drop ... is at most c_L(B + delta_bar)” — CA-III 73956–73960. This is a finite-volume, one-sided bound uniform in the larger side, not a side-decaying error to a limiting pressure.

3. **Pressure limit.** CA-III does not assert convergence of the zero-source pressure with an explicit finite-side error. It says a proposed limit-point reduction “must control the thermodynamic limit at one moderately weak coupling” — CA-III 75498–75506. The pressure kink later characterizes whether a frozen-random-constant counter-state arises; it is not a pressure convergence theorem (CA-III 75623–75642).

4. **Outline-only local companion criterion.** The outline's ET8–ET10 at YM4_sketch_500.tex 26875–26923 assumes a common per-site term, matching on nonwrapping domains, and decay beating domain entropy; under those assumptions it gives an exponentially small comparison of vacuum *densities*. It is a conditional route in the outline, not a result of the complete account or a proved construction. The outline itself says actual nonwrapping formation compatibility is still needed (26925–26932). Quote: “Suppose the vacuum constant has the form” — outline 26878–26885; “ET9 has not been proved for that construction” — outline 26929–26932.

Sources: [CA-II 8.22 trace sub-additivity, lines 140995–141034](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_II.tex#L140995-L141034); [CA-III 9.98, lines 73906–73989](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L73906-L73989); [CA-III thermodynamic-limit remark, lines 75498–75506](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/theorem_0_complete_account_raw_III.tex#L75498-L75506); [outline ET8–ET10, lines 26875–26932](https://github.com/ethanwsussman/Yang--Mills-LLM-experiment/blob/31a47c543775/YM4_sketch_500.tex#L26875-L26932).

## Summary

| Question | Verdict | Finding |
|---|---|---|
| w1 | YES | CA-I (E_k) is a scalar subtraction in the effective action, receiving unit-configuration values of localized (E) and (R) terms; CA-II (E_m) additionally records step and Gaussian normalizers. |
| w2 | NO absolute bound; YES per-site | CA-II bounds the difference of vacuum-energy densities by a constant independent of side and cutoff. It does not give an absolute bound on total (E_m-E_{m'}), or a volume-free error from the local-value sum. |
| w3 | NO for (E_k) | Theorem 4.38 conditionally makes selected nonwrapping localized terms intrinsic/label-local and coupling data site-free. It does not include the vacuum scalar (E_k). |
| w4 | YES for specified estimates; NO for WRAP closure | (E/R) terms have exponential linear-size bounds; boundary terms have weaker live-region bounds. Stored wrapping terms have a conditional per-cube weighted sum sufficient for the correlation volume bound, not a K-free torus comparison. |
| w5 | YES finite comparisons; NO limit error | CA-II gives trace sub-additivity; CA-III gives monotone normalized partition functions and a uniform finite pressure-drop bound. It does not prove a thermodynamic-limit pressure estimate with side-decaying error. |

RESULT: The account defines its vacuum scalar by subtracting local unit-configuration values and separately accounts for step/Gaussian normalizers. Its proved comparison is per-site, not absolute. Theorem 4.38 excludes (E_k) and applies localized torus independence only on nonwrapping domains. Wrapped large-field terms have a conditional weighted per-cube bound for correlation volume sums, but no stated K-free pressure reduction. Finite partition/pressure inequalities exist; no thermodynamic-limit pressure error estimate is asserted. All verdicts are readings of the cited source under its stated hypotheses; no proof or computation was done.
