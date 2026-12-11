# Daily arXiv scan — 2026-12-11

## Repo search

Searched `Yang.Mills|mass gap|Wilson SU(2)|beta=1|cubic seed|Kotecky|cluster expansion`, followed by `self.avoiding walk|connective constant|ratio recursion|quadratic contraction|squared influence|strong spatial mixing|exact algebraic certificate|Bernstein coefficients|finite algebraic positivity`, on `origin/main`, `pr/10114`, `pr/10133`, `pr/10134`, and `pr/10141` (`*.md`, `*.tex`) in the Physics repository. Also checked `library/prior/repo-search-2026-11-08.md` and the repo-search notes in this lane.

- `origin/main:research/mass-gap/ROWS.md:31` records the target as “a condition on ONE finite box, for Wilson's SU(2) specification at a coupling of order one, that gives exponential decay of gauge-invariant correlations in every volume.” This states our live finite-box route closely, but records it as an open target, not a method or result.
- `origin/main:research/ym4d/library/tp1.md:148–154` says a proposed uniform Kotecký–Preiss supplier is conditional on derivative and Hessian bounds for a non-Gaussian conditional exponent and other imported inputs. This is relevant to the weak-side route, but does not supply an order-one-coupling estimate or the cubic seed.
- `pr/10114` discusses a distinct soft-kernel route to full Yang–Mills existence and mass gap, still open; it does not cover this lattice target. No matching owner was found in `library/open-registry.md` for the cubic seed, neutral order-one sector, or full Kotecký–Preiss estimate at beta 1.

## Screen and target calibration

Screened 213 new primary submissions in the requested categories for Friday, 11 December 2026: math-ph 14; hep-lat 4; hep-th 47; math.PR 17; math.AP 50; math.FA 22; math.SP 2; math.DG 24; math.OA 9; math.DS 12; math.CA 12. Cross-lists and replacements were excluded. Also checked the new-listing AI/method search; one additional cross-listed LLM workflow paper was inspected and did not report AI assistance in producing its own mathematics. The previous day's low-confidence entropy-contraction candidate (arXiv:2612.15001) was not repeated.

The present targets remain a cubic seed or a full Kotecký–Preiss bound for 4D SU(2) Wilson at beta 1 and beyond, plus the order-one neutral sector with vacuum subtraction. The outline index distinguishes the conditional cluster/tree theorem from the separate activity and majorant obligations (`library/sa-index/chunk-01.md:1153–1157, 1273–1326, 1368–1373`); it also records that polynomial clustering alone does not establish a mass gap (`library/sa-index/chunk-29.md:31871–31882`). The existing loop estimate reaches beta 7/10 and its stated walk-growth barrier is 4/5 (`library/gap-walks-push-astra62.md`); the seed attempts document the beta-1 obstacles (`library/gap-seed1c-astra62.md`, `library/gap-decim-carbon.md`, `library/gap-seed1d-astra62.md`). These are calibration only; this scan changes no status.

## Shortlist (ranked)

### 1. Absence of Phase Transitions in the Repulsive Blume–Emery–Griffiths Model on the Square and Honeycomb Lattices — low confidence

Paulo C. Lima, [arXiv:2612.15911](https://arxiv.org/abs/2612.15911) ([HTML](https://arxiv.org/html/2612.15911v1)). The proof adapts self-avoiding-walk correlation decay to a three-state spin model: an exact multicomponent ratio recursion is controlled by a quadratic contraction in nonlinear potential coordinates, then a finite algebraic positivity certificate supplies a uniform bound. It proves strong spatial mixing across a full parameter region and uses complex-parameter control for analyticity.

The transferable idea is a uniform boundary-influence criterion built from a nonlinear recursion and walk-counting, which is relevant to the finite-box gauge-invariant correlation bound and could inform a uniform-volume mixing or clustering step. The adaptation is substantial: replace the finite-spin pair interaction by continuous SU(2) link variables, plaquette interactions, and gauge constraints in four dimensions, and establish the needed recursion and walk/region bounds at beta 1. Its finite certificate is reported as exact algebraic positivity, but is not Lean-kernel checked in this paper; it therefore cannot itself discharge a computational proof step under the current owner rule. The first page acknowledges AI assistance in exploring estimates, preparing the rational certificate, and reviewing it; that does not alter the mathematical assessment.

## Other submissions checked, not shortlisted

The primary-submission scan included method-adjacent work on scale-invariant Poincaré inequalities for generalized Sierpiński carpets (Mathav Murugan, arXiv:2612.16067), quantum Peierls/Lieb–Robinson bounds for slow umklapp (Andrew Lucas, arXiv:2612.15863), two-loop functional dimensional regularization for scalar theory (A. Codello, arXiv:2612.15600), and a North-East model result whose spectral-gap input is assumed rather than proved (Na Lin and Aaron Smith, arXiv:2612.15842). The first concerns fractal Dirichlet forms, the latter methods do not provide the uniform gauge-field estimates or neutral-sector control needed here. An additional hep-th cross-list, *AutoPhysicist-T: An Evidence-Guided Agentic Workflow for Theoretical Physics* (Xun Chen and Stefano Nicotri, arXiv:2612.16988), presents an LLM research workflow, not a mathematical estimate transferable to this proof target.

## Non-arXiv channels

- `ethanwsussman/Yang--Mills-LLM-experiment`, after `3932084a9b82`: none (default branch compares identical; no commits ahead).
- `github.com/openai/math/tree/main/preprints`: none; latest preprints-path commit returned was 2026-12-05. Releases: none.
- `alpo.ge`: none found new in the last 24 hours.
- GitHub repository search, sorted by update, for Alpoge, Sussman, openai/math, and yang-mills-group: none found in the last 24 hours. Releases checked for the Sussman–Alpoge experiment and openai/math: none.

RESULT: 214 papers screened (213 new primary category submissions plus one additional AI/workflow cross-list checked); 1 shortlisted.
