# SU(2) four-ledger box-size guide (FINISH row 2286)

## Scope and preregistration

**GUIDE only.** This is a numerical scale estimate from published lattice results and dilute-spectrum models. It proves no continuum result and supplies no proof step. The requested checkout pin is `8860fef1d`; observed HEAD is `8860fef1df23b3d0c994a1b023b99a0e30cd0b91`.

Before inspecting numerical data, I preregistered the following: use cited Wilson-action SU(2) scale, spectrum, torelon, `T_c`, and EOS inputs where available; label every model substitution GUESSED; compare `W` to `1/200` and show sensitivity to the 1.0203 factor; check `theta_0 <= 1/1568`, flux deficit `<= 1/196`, and `V <= 21/2000`; and treat nonnegative ledgers and first crossing in the credible confined range as consistency criteria. My advance expectation was that flux would be the largest ledger around a few confinement lengths. A crossing at or below `x = sqrt(sigma)/T_c` would surprise me because it would put the thermal box outside the confined phase. I would also have been surprised by an unsuppressed sub-`10^-3` pressure difference deep in the confined phase. These criteria were written into this artifact before looking up the numerical values.

## Published inputs

All numbers below are **CITED** inputs, not independently remeasured here.

| Input | Value used | Source/table and scope |
|---|---:|---|
| `a sqrt(sigma)` | beta 2.30: 0.3108(17); 2.40: 0.2634(14) | Lucini & Teper, *SU(N) gauge theories in four dimensions: exploring the approach to N=infinity*, Table 1 (SU(2)); [paper](https://iopscience.iop.org/article/10.1088/1126-6708/2001/06/050). |
| `a sqrt(sigma)` | beta 2.427: 0.24013(41); 2.509: 0.18011(22); 2.60: 0.13283(30); 2.70: 0.09737(23) | Athenodorou & Teper, *SU(N) gauge theories in 3+1 dimensions: glueball spectrum, string tensions and topology*, Table 1, SU(2); [arXiv:2106.00364](https://arxiv.org/abs/2106.00364). The beta 2.50 value below is linearly interpolated between 2.427 and 2.509 and is therefore a **GUIDE interpolation**, not a table entry. |
| `a sqrt(sigma)` | beta 2.85: 0.063(3) | Teper, *SU(2) Potentials from Large Lattices*, Table I; [arXiv:hep-lat/9209007](https://arxiv.org/abs/hep-lat/9209007). Older determination, larger relative uncertainty. |
| Glueball masses | `0++ = 3.781(23)`, `2++ = 5.343(30)`, `0-+ = 6.017(61)`, `2-+ = 7.037(67)`, in `sqrt(sigma)` units | Athenodorou & Teper 2021, Table 23, SU(2), continuum limit. The table enumerates cubic irreps: `E` is a two-dimensional irrep and `T2` three-dimensional; their assignments to continuum spin 2 and total five polarizations are the authors' continuum-spin identification. Same paper cautions about multiglueball/ditorelon mixing in §§2.2–2.3, 5.8. |
| Flux tube / torelon | At beta 2.80, `aE_f=0.1817(16)`, `a sqrt(sigma)=0.07242(28)` on spatial size `L=40`, hence `L sqrt(sigma) ~= 2.897`, `E_f/sqrt(sigma) ~= 2.509` | Athenodorou & Teper 2021, Table 12, SU(2). This is close to the model `x - pi/(3x) ~= 2.536` at x=2.897; this one-point agreement does not validate the model or its multi-flux use. |
| Deconfinement | `T_c/sqrt(sigma)=0.7092(36)` | Lucini, Teper & Wenger, *Properties of the deconfining phase transition in SU(N) gauge theories*, Table 4; [arXiv:hep-lat/0502003](https://arxiv.org/abs/hep-lat/0502003). |
| Confined-phase EOS | SU(2) lattice pressure/trace anomaly below `T_c`; described well by a massive free glueball gas when an exponentially growing Hagedorn spectrum is included | Caselle, Nada & Panero, *Hagedorn spectrum and thermodynamics of SU(2) and SU(3) Yang-Mills theories*, §§3–4, especially SU(2) pressure plot and spectrum-model comparison (no tabulated value at our `T/Tc` was used); [JHEP article](https://link.springer.com/article/10.1007/JHEP07(2015)143), [arXiv:1505.01106](https://arxiv.org/abs/1505.01106). This confirms an EOS exists, but its heavy-state Hagedorn tail is omitted in my four-level pressure calculation. |

Paper PDFs were downloaded (not committed as papers) to `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmtej-ledgerguide-luna/papers/`: `athenodorou-teper-2021.pdf`, `teper-1992-su2-potentials.pdf`, `caselle-nada-panero-2015-hagedorn-eos.pdf`. The older Lucini–Teper and deconfinement articles were read through their published tables online, not downloaded.

## Model and multiplicities

`x = r sqrt(sigma)`. The calculation is in [`guide.py`](../ym4d-cmtej-ledgerguide-luna/guide.py); saved stdout is [`guide.out`](../ym4d-cmtej-ledgerguide-luna/guide.out). It uses plain Python, `nice`, and one-thread BLAS environment settings (BLAS is not used). The stated momentum cutoff is `n_i in [-4,4]` for each finite-volume glueball sum.

- Neutral part of each `theta_j`: sum `exp(-x E)` over periodic spatial momentum modes on `(2r)^j x r^(3-j)` and the four listed glueball species. The degeneracies are 1, 5, 1, 5. The scalar and tensor spin dimensions 1 and 5 are exact once the continuum spin identification is accepted; using only these four species, continuum dispersion, free one-particle contributions, and the finite momentum grid are estimates.
- Charged part of each `theta_j`: add all seven nonzero `(Z_2)^3` sectors using a modeled Nambu–Goto energy for each binary vector whose winding length is `ell = sqrt(sum_i L_i^2)` over its nonzero components in that box. For `L_i` equal to `r` or `2r`, weight the sector by `exp(-x [ell sqrt(sigma) - pi/(3 ell sqrt(sigma))])`. The count of seven sectors, and 3/3/1 Hamming-weight counts on the cube, are exact; the geometry-to-length map, asymptotic correction at these modest lengths, and replacing sector trace ratios by one-particle Boltzmann tails are GUESSED. The measured Table 12 torelon is a scale check only.
- The cube flux-deficit diagnostic is modeled by the same seven Boltzmann tails, but is reported separately and is not added a second time to W. This is not a derivation of `1-Z^tau/Z` from the torelon energy.
- Vacuum ledger: pressure of the same four free glueball species using a radial momentum integral, with `V=16 [p(T)-p(T/2)]/T^4`, `T=1/r`. The factor 16 is the dimensional conversion used for this comparison; the free, four-state spectrum and neglect of interactions and the Hagedorn tail are estimates. EOS comparison therefore tests scale and order, not a precision validation.
- `W_model = 8 theta_0 + 4 theta_1 + 2 theta_2 + theta_3 + V`, with each `theta_j` containing both neutral and modeled charged-sector thermal contributions. The exact coefficients are those specified by the supplied criterion. The cube flux deficit is a separate necessary-condition diagnostic, not an extra term in W. The 1.0203 factor is reported as a threshold sensitivity, not used to tune inputs.

The criterion's exact necessary ledger limits are not independently checked here. Their comparison is only a guide estimate.

## GUIDE results

At `W_model=0.005`, the first modeled crossing is **`x_* = 3.1768`**. At that point:

| Piece at `x_*` | GUIDE value | Share of modeled W |
|---|---:|---:|
| `8 theta_0` neutral | 0.0001605 | 3.2% |
| `4 theta_1` neutral | 0.0001595 | 3.2% |
| `2 theta_2` neutral | 0.0001585 | 3.2% |
| `theta_3` neutral | 0.0001576 | 3.2% |
| Sum neutral thermal | 0.0006361 | 12.7% |
| All charged thermal terms in weighted `theta_j` | 0.0040489 | 81.0% |
| Vacuum `V` | 0.0003150 | 6.3% |
| `W_model` | 0.0050000 | 100% |

The total cube `theta_0` including all modeled sectors is `0.0003780`, below its necessary ceiling `1/1568 ~= 0.000638`. The separately estimated cube flux deficit is `0.0003580`, below `1/196 ~= 0.00510`; `V` is below `21/2000 = 0.0105`. The modeled crossing is driven by charged thermal weight inside the four `theta_j` terms, not by saturation of the separate cube flux-deficit condition. Multiplying the target by 1.0203 moves the crossing to `x=3.1734`, a shift of `-0.0035`.

| x | weighted neutral thermal | weighted charged thermal | vacuum V | W model |
|---:|---:|---:|---:|---:|
| 2.0 | 0.04003 | 2.0020 | 0.01917 | 2.0624 |
| 2.5 | 0.006691 | 0.19593 | 0.003272 | 0.20589 |
| 3.0 | 0.001172 | 0.012134 | 0.0005792 | 0.013885 |
| 3.5 | 0.0002085 | 0.0004654 | 0.0001035 | 0.0007774 |
| 4.0 | 0.0000370 | 0.0000109 | 0.0000184 | 0.0000663 |

Removing all flux terms from the four thermal sums while retaining neutral and vacuum ledgers gives **`x_* = 2.6974`**. In this model, including charged sectors moves the crossing upward by `0.4794 sqrt(sigma)^(-1)`, about 17.8% relative to neutral-plus-vacuum crossing. The flux contribution is clearly the dominant modeled cost.

**Uncertainty:** no statistical confidence interval is defensible because charged thermal terms are model substitutions rather than measured finite-volume transfer sums. The reported digits are numerical solver precision, not physical accuracy. As an explicitly **GUESSED scenario envelope**, varying the effective torelon action and sector weights by order ten percent, and allowing order-one changes to omitted neutral spectral/interaction weight, suggests `x_*` roughly **3.0–3.5**. This judgmental range is not a sampled or source-reported interval. For flux removed, the same level of model uncertainty suggests roughly `2.6–3.0`. A direct Wilson transfer-spectrum measurement of all twist sectors on the specified anisotropic tori would be needed to narrow either range.
## Lattice sides at the requested couplings

For beta 2.50, linear interpolation of Table 1's 2.427 and 2.509 values gives `a sqrt(sigma)=0.1867` (GUIDE interpolation). The other entries are as listed above.

| beta | `a sqrt(sigma)` | `D_* = x_*/(a sqrt(sigma))` |
|---:|---:|---:|
| 2.30 | 0.3108 | 10.22 |
| 2.40 | 0.2634 | 12.06 |
| 2.50 | 0.1867 (interpolated) | 17.02 |
| 2.60 | 0.13283 | 23.92 |
| 2.70 | 0.09737 | 32.63 |
| 2.85 | 0.063(3) | 50.43 (scale uncertainty about ±2.4) |

These are side lengths, not four-volume costs. `D_*` is estimated from a physical-length continuum ratio and does not account for lattice cutoff artifacts in each ledger.

## Consistency checks

**(a) Confined phase.** The transition scale gives `sqrt(sigma)/T_c = 1/0.7092(36) = 1.410(7)`. At `x_* ~=3.177`, `T/T_c = 1/(x_* T_c/sqrt(sigma)) ~= 0.444`, comfortably below one. Even the lower end of the judgmental x range remains confined in this check.

**(b) Vacuum pressure.** The criterion implies a pressure difference of order `7e-4 T^4` or less near crossing. Our four-state ideal-gas integral gives `[p(T)-p(T/2)]/T^4 = 1.97e-5` at x*, about 35 times smaller than that ceiling; the modeled `V=16 delta p/T^4` is 3.15e-4. At x* the temperature is `T/T_c ~=0.444`, where the cited SU(2) confined-phase EOS exists and the paper reports agreement with the glueball-gas/Hagedorn model. Its published plotted equation of state was not digitized here, so I cannot claim a direct lattice-data comparison at this exact temperature. The light-state-only model is consistent in scale with strong low-temperature suppression, but its missing Hagedorn states prevent treating the numerical pressure as source data.

## Execution notes and status

The first script run failed due to overflow caused by an erroneous flux-deficit sign in the preliminary model. I corrected that model to use decaying Boltzmann tails, reran the script successfully, and saved the complete output in `guide.out`. The initial failed output was not preserved separately. A local `pdftotext` cross-check attempt also failed because the utility is not installed; table values were checked against the online primary-paper table text instead. The model choice is GUESSED, not a derivation from the twisted partition-function definition. No tests or Lean jobs were run; no finite numerical estimate is being represented as proof.

**Labels:** source measurements and table values are CITED; beta 2.50 interpolation and all ledger outputs are GUIDE; torelon-sector mapping, free-particle sums, and the scenario uncertainty envelope are GUESSED. Exact multiplicity counts are the seven nonzero `(Z_2)^3` labels, the 3/3/1 binary-vector counts, the criterion's 8/4/2/1 coefficients, and the spin dimensions 1 and 5 conditional on continuum-spin assignments. The thermal state completeness, flux energy assignments, and all finite-box phase-space substitutions are estimates.

RESULT: No theorem or mass-gap statement was proved. The requested guide computation ran after one corrected-model failure; no direct finite-volume all-sector Wilson measurement was found or used, and the EOS curve was not digitized. Within the GUESSED dilute glueball/torelon model, the first `W<=1/200` crossing is `x_* ~=3.18` (scenario range 3.0–3.5), with charged flux contributions inside the four theta sums dominant (81.0%) and neutral thermal terms together 12.7%; omitting flux moves the crossing to `x ~=2.70` (scenario range 2.6–3.0). This corresponds to `D ~=10.2, 12.1, 17.0, 23.9, 32.6, 50.4` at beta `2.30, 2.40, 2.50, 2.60, 2.70, 2.85`, respectively. First unproved step remains the requested finite-volume criterion itself: bounding the full neutral transfer trace and all seven Wilson electric-flux partition ratios on the four specified tori from these infinite-volume published observables.
