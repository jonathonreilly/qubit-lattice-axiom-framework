# Scale guide: pressure defect and neutral thermal sum

**Status:** numerical and literature guide only; no proof claim. **Repository revision:** `f2855b0afb3499636dfeca5767872f2b6e9c3639`.

## Scope and advance criteria

This note estimates the SU(2) quantities defined in the task brief over `0.1 <= r sqrt(sigma) <= 5`. Estimates are not bounds unless explicitly stated. A dilute-state truncation is a lower estimate for a positive thermal sum when omitted states enter with positive weights; using it as an upper bound is invalid without a remainder estimate. A continuum perturbative asymptotic is not a rigorous finite-volume bound. No safe-side threshold is inferred from an estimate.

Criteria fixed before assembling numerical ledgers:

- Mark an estimate **CITED** only when a primary source and page/equation are identified; mark model/interpolation choices **GUESSED**. Mark arithmetic **COMPUTED** with its script path. State the direction of truncation or systematic error for every estimator.
- Do not combine continuum small-volume perturbation theory and large-volume hadron/torelon models into a smooth curve without labeling the interpolation as guessed.
- Keep four ledgers separate: zero modes, centre-flux sectors, centre-even excited states, and vacuum/Casimir contributions. Do not count a vacuum-energy subtraction twice in a thermal trace.
- The value `s_N <= 1/2` is established only by an upper bound or a controlled numerical result with a stated error; a positive-state partial sum below the threshold is only a lower estimate.
- Monotonicity requires a proof or data with an explicit uncertainty/control argument over the full interval. Sparse values or model curves do not establish it.

## Evidence collected

The cited record notes and their relevant source sections have now been read. This is still a guide: the estimates below do not revalidate the claims as theorem statements.

## Source checks and limits

The cited small-volume literature supports the *spectrum method*, not values of the four requested ledgers: Lüscher derives a one-loop effective Hamiltonian for constant gauge potentials and notes that most levels stay well above the ground state while a distinguished zero-momentum set becomes soft ([Lüscher 1983, pp. 233–235](https://doi.org/10.1016/0550-3213(83)90436-4)). Lüscher–Münster describe the crossover variable `z=M_{0++}L`, estimating its onset near `z≈2`, with near-degeneracy of the lowest `0+` and `2+` levels ([1984, pp. 445–472](https://doi.org/10.1016/0550-3213(84)90038-5)). van Baal describes the SU(2) zero-mode Hamiltonian and finite-volume low spectrum for boxes extending to roughly five scalar-glueball lengths ([1989, pp. 295–296, 531](https://www.actaphys.uj.edu.pl/fulltext?page=295&series=Reg&vol=20)). None of these papers tabulates `16 log Z(r^4) - log Z((2r)^4)` with the all-sector multiplicities and the four separate ledgers used here.

At large `x`, the lane’s previously completed GUIDE supplies a four-species glueball plus Nambu–Goto torelon model. Its source masses are Athenodorou–Teper Table 23 (SU(2) continuum glueballs) and Table 12 (one finite-length torelon; [2021 paper](https://arxiv.org/abs/2106.00364)); its EOS discussion cites SU(2) lattice pressure below `T_c` but does not digitize the curve. A separate earlier quick estimate places the necessary cube thermal criterion near `x≈2.9` with flux binding; the more detailed weighted-`W` model crosses `W=0.005` at `x=3.1768`, with an explicitly guessed scenario range 3.0–3.5 ([cmtej-cruxledger-anthropic.md, §4](cmtej-cruxledger-anthropic.md#L106); [cmtej-ledgerguide-luna.md, “GUIDE results”](cmtej-ledgerguide-luna.md#L39)). These are different approximations, giving the record’s rough `2.9–3.2` onset, not a direct Φ₂ measurement. The model is not validated for all flux sectors or for the small boxes in this task. The original twist literature defines electric-flux partition functions by a `Z_2` Fourier transform of temporal-twist partition functions, but does not supply this particular aspect-ratio sweep ([de Forcrand, von Smekal & Török 2001, Eqs. (5), (9)–(12)](https://arxiv.org/abs/hep-lat/0107018)). Published SU(2) EOS data support the high-temperature Stefan–Boltzmann limit and the low-temperature glueball-gas description, not a direct measurement of these finite-box sums ([Hirakida et al. 2019](https://doi.org/10.1093/ptep/ptz003); [Caselle, Nada & Panero 2015](https://arxiv.org/abs/1505.01106)).

The small-volume asymptotic recorded at [cmte-pressure-opus.md, §5](cmte-pressure-opus.md#L212) is **ARGUED/CITED**, not a controlled numerical fit: for `q=2` its flat-mode contribution is `15[(3/2) log beta_eff + log log beta_eff]`, with an additional order-`log 8` twist-sector term per small torus. It predicts growth toward the UV as `x` decreases to zero. Lüscher’s effective Hamiltonian explains why this growth is a zero-mode effect; it does not provide the coefficient of the full continuum Φ ledger for the torus shapes here. The range `0.1 <= x <= 2` therefore has no controlled pointwise numerical Φ estimate in the record. Interpolating the zero-mode asymptotic to the dilute confined model would be invented data.

## Φ₂ ledgers: guide table

Here (x=r\sqrt\sigma). (W_{\rm model}) is the previous model’s weighted thermal sum plus its modeled vacuum term. It is a **GUESSED proxy**, not Φ₂. Only if the *true* Φ₂ is already at most (0.01) does Lemma E give (1.9602W\le\Phi_2\le2W) ([cmtei-boxgap-fable.md, Lemma E](cmtei-boxgap-fable.md#L83)). No such antecedent is established by this table. “Flux” below means modeled charged thermal weight inside (W), while the separately printed cube flux deficit is a different necessary-condition diagnostic.

| (x) / regime | Zero-mode ledger | Flux ledger | Neutral excited ledger | Vacuum/Casimir ledger | Status and error direction |
|---|---:|---:|---:|---:|---|
| (x\to0) | (15[(3/2)\log\beta_{\rm eff}+\log\log\beta_{\rm eff}]), increasing as (x\downarrow0) | order (15\log8) from twisted-sector counting in the cited asymptotic; no finite-(x) value | free-gluon comparison: θ₀ \(\approx0.0265\) at cubic aspect, scale-invariant limit; not an SU(2) value | free-gluon comparison \(V\approx25.13\), scale-invariant limit; not an SU(2) value | First term **ARGUED/CITED** from row 2032 as recorded in row 2214. Free-gluon values **GUIDE** from [cmtei-boxgap-fable.md, §3](cmtei-boxgap-fable.md#L43) and do not bound SU(2). Higher loops and flux splitting unknown. |
| (0.1\le x\lesssim2) | no controlled finite-(x) evaluation | no all-sector finite-box data in the record | small-volume zero modes plus nonzero modes; no trace sum evaluated | no SU(2) Casimir value evaluated | **Not estimated pointwise.** Lüscher/van Baal spectra are finite-volume low levels, not the complete trace; use as qualitative inputs only. |
| 2.0 | not separately resolved by the dilute model | 2.00321 | 0.04003 | 0.01917 | **GUESSED** (W_{model}=2.0624); out of Lemma E’s sublevel. Prior guide notes omitted states and flux substitution. |
| 2.5 | not separately resolved | 0.19593 | 0.006691 | 0.003272 | **GUESSED** (W_{model}=0.20589); out of sublevel. |
| 3.0 | not separately resolved | 0.012134 | 0.001172 | 0.0005792 | **GUESSED** (W_{model}=0.013885); out of sublevel. |
| 3.1768 | not separately resolved | 0.0040489 | 0.0006361 | 0.0003150 | **COMPUTED model crossing** `W_model=0.005`. If true Φ₂ satisfies Lemma E’s antecedent here, it lies in `[0.009801, 0.010000]`; conditional estimate only. |
| 3.5 | not separately resolved | 0.0004654 | 0.0002085 | 0.0001035 | **GUESSED** `W_model=0.0007774`. Conditional Lemma E interval: `0.001523–0.001555`. |
| 4.0 | not separately resolved | 0.00001091 | 0.00003701 | 0.00001840 | **GUESSED** `W_model=0.00006632`. Conditional interval: `0.0001300–0.0001326`. |
| 5.0 | not separately resolved | `1.35e-9` | `1.13e-6` | `5.62e-7` | **GUESSED** `W_model=1.70e-6`. Conditional interval: `3.33e-6–3.39e-6`. |

The computed rows reuse the earlier script and spectrum inputs at [ym4d-cmtej-ledgerguide-luna/guide.py](../ym4d-cmtej-ledgerguide-luna/guide.py); the new output is [guide_estimates.out](../ym4d-cmtek-scaleguide-luna/guide_estimates.out), with reproducer [guide_estimates.py](../ym4d-cmtek-scaleguide-luna/guide_estimates.py). “Computed” labels arithmetic of that model only. The old model includes four cited glueball species, 7 guessed torelon tails per shape, and an ideal-gas vacuum term. Omitted positive glueball states make the neutral thermal truncation a lower partial sum *within the ideal-gas spectrum model*; the Nambu–Goto replacement, sector-to-string map, interactions, and the vacuum model have no established one-sided error for Wilson SU(2). The reported digits are not physical precision.

### (s_N(r)): neutral excited thermal sum at aspect ratio 512

On the requested spatial cube `r^3` and period `r/512`, the dimensionless aspect ratio is exactly `L T=512`, while `T/sqrt(sigma)=512/x`. Thus over `x=0.1–5` the temperature is `T/T_c=144.4–7219` (using the cited `T_c/sqrt(sigma)=0.7092(36)` in [cmtej-ledgerguide-luna.md, “Published inputs”](cmtej-ledgerguide-luna.md#L20)). It is far above the range where the published SU(2) high-temperature EOS already approaches the ideal-gluon limit (`T>=5 T_c`). The leading thermodynamic estimate is

\[
\log(1+s_N)\simeq \log Z_{exc}^{SB}
=\frac{\pi^2}{90}\,6\,(LT)^3
=88{,}311{,}725.3,
\qquad \log_{10}s_N\simeq38{,}353{,}295.
\]

These are **GUESSED** outputs computed by [guide_estimates.py](../ym4d-cmtek-scaleguide-luna/guide_estimates.py), not cited finite-volume values. The six leading transverse gluon degrees of freedom are three SU(2) colors times two polarizations; the scale-invariant leading term is independent of `x`. Center-even projection leaves perturbative gluonic states in the neutral sector; color projection and interactions affect corrections. The model predicts `s_N` far above `1/2`; that is a physical inference from the high-temperature EOS, not a bound. A separate photon calculation in [cmtej-neutralprop.md, §2](cmtej-neutralprop.md#L62) reports `log(1+s_N)>=1.4e7` at its largest lattice size as a lower partial sum of positive free-photon contributions, consistent in scale but not an independent SU(2) check. In the definition of `s_N`, the vacuum is divided out and charged/odd sectors are excluded, so its ledger is only the neutral excited-state sum; there is no additive vacuum term. **No `x in [0.1,5]` is estimated to satisfy `s_N<=1/2`.** The large-volume glueball Boltzmann truncation is invalid here because this is a very high-temperature, deconfined regime.

| `x` interval | `T/T_c` | Neutral `log(1+s_N)`, leading SB | `s_N<=1/2`? | Error direction |
|---|---:|---:|---|---|
| 0.1–5 | 144.4–7219 | (8.8312\times10^7), (x)-independent at leading order | No in the guide; far above threshold | SB is the leading high-(T), infinite-volume EOS term. Finite (LT=512) and interacting corrections alter it; this is not a rigorous lower/upper bound for the neutral projected trace. |

## Monotonicity and ledger behavior

1. **SU(2): not established.** The positive transfer identities in [cmte-pressure-opus.md, §3](cmte-pressure-opus.md#L134) give Φ₂ (=V+N+C): (V\ge0), but the neutral and charged *changes* (N,C) have no separately known signs. Small-volume asymptotics make the zero-mode term larger toward (x\downarrow0); the large-volume dilute model decreases rapidly beyond (x\sim3), with modeled charged flux dominant near the threshold. There is no full-interval Φ₂ data set, so this is not evidence of monotonicity or of a rise as (r) increases.
2. **Weak-coupling compact U(1): no strict decrease.** In the free-photon continuum limit, scale invariance makes the vacuum defect and fixed-aspect thermal ledger approach nonzero constants (about 25.13 and 0.0265 in the lane’s lattice-photon guide). These are scale-invariant ledger limits, not an SU(2) estimate. Compact/nonperturbative corrections are outside this comparison.
3. **Free massive scalar: yes for the periodic continuum determinant. PROVED (hand).** Poisson summation of the heat-kernel representation of `-(1/2) log det(-Delta+m^2)` gives, after cancellation of the volume term, the finite-size part
   \[
   f(z)=\frac{z^2}{4\pi^2}\sum_{n\in\mathbb Z^4\setminus\{0\}}\frac{K_2(z|n|)}{|n|^2},\quad z=mr.
   \]
   Then `Phi(z)=16f(z)-f(2z)`. Using `d[z^2 K_2(az)]/dz=-a z^2 K_1(az)`, termwise `f'(z)=-(z^2/(4 pi^2)) S(z)` with `S(z)=sum_{n != 0} K_1(z|n|)/|n|`. Since `K_1` is positive and strictly decreasing, `S(2z)<S(z)`, so `Phi'(z)=-(z^2/(4 pi^2))[16 S(z)-8 S(2z)]<0`. This is an analytic comparison for the free scalar determinant, not a Yang–Mills result; the vacuum finite-size ledger decreases and there are no flux or interacting neutral ledgers.

No increasing-with-(r) SU(2) ledger is established by the cited estimates. The direction of the small-volume zero-mode rise is toward smaller (r); at larger (r), the *modelled* flux, neutral and vacuum contributions fall, with flux the largest at the modeled (W=0.005) crossing (about 81% of (W); [cmtej-ledgerguide-luna.md, “GUIDE results”](cmtej-ledgerguide-luna.md#L43)). The request’s “where does any ledger rise?” therefore has only a small-volume asymptotic answer, not a measured crossover curve.

## Answers to the scale-guide questions

1. **As functions of (x):** Φ₂ has a UV zero-mode asymptotic increasing as (x\downarrow0); the (0.1\)–2 finite-(x) overlap is not numerically controlled; the only large-(x) numerical curve available is the guessed dilute glueball/torelon guide, with a conditional Φ₂ threshold estimate near (x\approx3.18). The neutral short-period sum has an enormous high-temperature SB estimate, essentially constant in (x) over this interval because (LT=512) is fixed.
2. **Monotonicity:** no theorem or data establish monotonic decrease of SU(2) Φ₂; small-volume zero modes rise toward the UV. The weak-coupling compact-U(1) photon guide is scale invariant, so not strictly decreasing. The free massive scalar defect is strictly decreasing by the determinant calculation above.
3. **Where (s_N\le1/2)?** Nowhere is estimated within (0.1\le x\le5). The binding ledger is the *neutral excited thermal entropy* at period (r/512); its leading high-temperature exponent is many orders above the threshold. There is no supported crossing estimate outside that range.
4. **Monotone quantities usable along scale:** only the free massive scalar comparison and the exact positive-transfer contraction once Φ₂ is already at most (1/100) are established in their stated settings. The latter is conditional and does not prove entrance. The guide excludes a proof that assumes unconditional Φ₂ contraction, separate monotonicity of the neutral or flux changes, or uses this SB estimate as a Wilson bound.

## Proof-mechanism falsifiers implied by the guide

- A proof that carries (s_N\le1/2) backward from a large box across aspect ratio (LT=512) without a mechanism to overcome the high-temperature neutral entropy conflicts with the SB guide. The guide does **not** prove a Wilson lower bound.
- A proof that treats the dilute torelon Boltzmann truncation as an upper bound on all seven SU(2) electric-flux ratios is unsupported: the source data contain one torelon energy and not the required four aspect-ratio partition functions.
- A proof that propagates Φ₂ by assuming each ledger (V,N,C) separately decreases is unsupported; the known decomposition supplies only (V\ge0), and the signs of (N,C) are open ([cmte-pressure-opus.md, §3](cmte-pressure-opus.md#L141)).
- A proof that treats free-photon constant ledgers as a decaying scale control cannot separate SU(2) from weak-coupling U(1); the recorded guide gives the photon Casimir defect near 25.13 and cube thermal sum near 0.0265 at every large size ([cmtei-boxgap-fable.md, §3](cmtei-boxgap-fable.md#L43)).

## Provenance and execution

No theorem, Clay-problem statement, Φ₂ monotonicity claim, or Wilson SU(2) threshold was proved here. Primary sources and all working references are repository-relative or public URLs; no paper was copied into the lane. No Lean job was needed. The numerical script ran with one BLAS thread and its full output is retained at [guide_estimates.out](../ym4d-cmtek-scaleguide-luna/guide_estimates.out). The host refused `nice -n 10` priority adjustment (`setpriority: Operation not permitted`); the same plain-Python run completed. No full Wilson finite-box twist partition functions or continuum neutral trace were measured. The most material missing input is a controlled finite-volume transfer spectrum/all-sector trace at the stated physical box and time aspect ratios.

RESULT: No Yang–Mills existence, mass-gap, Φ₂ monotonicity, or (s_N\le1/2) statement was proved. The large-volume ledger crossing and the huge short-period neutral sum are GUESSED models, while the small-volume zero-mode asymptotic is ARGUED/CITED; the direct Wilson all-sector data required by the requested functions were not found. First unproved step: calculate or bound the complete Wilson SU(2) neutral trace and all seven flux-sector partition ratios on the specified tori with controlled errors, beginning with the crossover where neither small-volume perturbation theory nor the dilute confined gas is controlled.

