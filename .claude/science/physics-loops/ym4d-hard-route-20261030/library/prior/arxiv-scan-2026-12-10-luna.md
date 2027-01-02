# Daily arXiv scan — 2026-12-10

Research-stage literature scan; no status granted. I screened the new-primary listings for the requested categories on 10 December, excluding cross-lists and replacements, and separately checked the named AI and non-arXiv channels. The 24-hour arXiv window contained 182 primary listings across the eleven requested categories.

## Repo search

Searches used `Poincare|Poincaré|log-Sobolev|spectral gap`, `Kotecky|Kotecký|beta=1|cubic seed|walk growth`, and focused variants including `cubicDefect|neutralPhysicalSeed|full Kotecky|signed non-backtracking|selected-link graph|two-colour walk`. Refs: `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, `pr/10141` in the Physics repository; file types `*.md` and `*.tex`.

- Closest inequality-method hit: `origin/main`, `.claude/science/physics-loops/su2-gauge-aligned-response-20261108/gates/two-plaquette-coercivity-check.md:145–173`. Its forest-slice gradient argument explicitly has no volume-uniform Poincaré inequality for the norm of its auxiliary field. It is a bounded local-curvature argument for a different response observable, so it diagnoses a nearby gap but supplies neither a gauge-invariant Poincaré/log-Sobolev inequality nor an intermediate-coupling estimate.
- Closest cluster-expansion hit: `pr/10133`, `.claude/science/toe-ruleset-20261021/agents/ym4d-proof/MASS_GAP_CW_CROSSOVER_ATTACK.md:209–233,320`. It estimates a strong-coupling link-connected character gas and reports thresholds near 0.00776 and 0.01088, while its counting hypothesis remains open. This is related to character/KP methods but is far from the order-one coupling target and does not establish convergence there.
- Same-account assembly: `pr/10134`, `library/one-step-closure.md:5` describes an assembly conditional on named lemmas and on the Sussman–Alpoge route; it is not an independent mass-gap method. A search outside the current hard-route lane for the focused cubic-seed, centre-preserving two-colour walk and neutral-physical-seed terms returned no matches.

The repository's existing walk result is already stronger and more target-specific than these hits: `library/gap-walks-push-astra62.md` proves its positive two-colour non-backtracking-walk KP test through β=7/10, while its return-growth bound 5 limits that positive series at β=4/5. `library/gap-seed1c-astra62.md`, `library/gap-decim-carbon.md` and `library/gap-seed1d-astra62.md` record the separate β=1 failures (5^m walk growth, failed uniform stage-1 bounds, and scalar per-face costs). The live need remains the cubic seed or full KP for 4D SU(2) Wilson at β=1, and an order-one neutral sector with vacuum subtraction (`library/gap-crux-skeleton-combined.md`, §0b S2). The open registry search for cubic, glueball, order-one neutral or full-KP rows found no owner row for this target.

The outline index and cited source ranges were checked before assessing candidates. `YM4_sketch_500.tex:1150–1157,1271–1280,1302–1318,1357–1373` makes the analytic activity majorant a separate obligation from its proved rooted-tree/KP convergence theorem; `:2195–2239` gives positive SU(2) Bessel character coefficients. CA-I `theorem_0_complete_account_raw_I.tex:22645–22662` states conditional logarithm convergence and lists a mass gap among what is not asserted. These establish useful method context, not an activity estimate for β=1. The prior repository digest `library/prior/repo-search-2026-11-08.md` was also consulted.

## Shortlist (ranked)

### 1. Entropy contraction for bimodule quantum Markov semigroups — low confidence

Zhengwei Liu, Jincheng Wan and Jinsong Wu, [arXiv:2612.15001](https://arxiv.org/abs/2612.15001), [HTML](https://arxiv.org/html/2612.15001v1). New submission, cross-listed in math-ph and math.OA.

For a finite-index inclusion of finite factors, the authors relate entropy contraction of a bimodule quantum Markov semigroup to its GNS spectral gap, proving a complete modified log-Sobolev inequality under their irreducibility and finite-index assumptions. This is a potentially useful structural template for the open spectral-gap/log-Sobolev need: it turns a gap estimate into entropy contraction and gives explicit rate comparisons.

Adapting it would require a quantum Markov semigroup representing finite-volume Wilson evolution or conditional expectation, with gauge-invariant fixed algebra, a suitable finite-index inclusion, and a spectral gap uniform in lattice volume at intermediate/order-one coupling. The paper does not provide such a construction; its finite-factor and index hypotheses do not directly cover the continuous SU(2) Wilson Gibbs measure. It offers a direction to test, not a bound for the current route.

## Screened but not shortlisted

- [Pseudoscalar Systems below 2.6 GeV from Lattice QCD with N_f=1 Strange Quarks](https://arxiv.org/abs/2612.14556), Qingyang Liu et al. The finite-volume generalized-eigenvalue analysis includes a glueball channel, but it is numerical spectral extraction in a different theory, not a rigorous gap or vacuum-subtracted neutral-sector bound.
- A math-ph paper on perturbed free magnetic dynamics uses Combes–Thomas and Lieb–Robinson estimates for Landau-level fermions. Its locality techniques are too tied to a one-particle magnetic setting to give a plausible near-term estimate for the interacting four-dimensional gauge measure.
- The primary listings and focused search for AI-assistance disclosures did not identify another method candidate beyond the shortlist. Papers appearing on the previous day's listings were excluded even when an AI-mathematics roundup indexed them; revised or cross-listed records were not counted as new.

## Other channels

- `ethanwsussman/Yang--Mills-LLM-experiment`, compared from `3932084a9b82`: none (no commits ahead).
- `alpo.ge`: none found in new files or releases during the window.
- `openai/math/tree/main/preprints`: none new; the repository had no release in the window.
- GitHub repositories or releases posting AI-produced mathematics by Alpöge, Sussman, `openai/math` or `yang-mills-group`: none found in focused date-window searches.

RESULT: 182 primary category listings screened; 1 shortlisted.
