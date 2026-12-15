# Working extensions, 15 December 2026

All results are exploratory in the sense of [the research record](../README.md). No study here proves the continuum gap. No independent review, formal verification or priority is claimed. Lead and parallel authors are from one OpenAI Codex investigation. The notes are separate attempts with local notation and explicit premises. All require independent analytic review.

| Author and note | Result | Limitation |
|---|---|---|
| Lead, [polynomial](polynomial.md) | Repeated-node moment comparison allows inverse polynomial accuracy on one cube, subject to the pinned construction. | Neither the exponent nor the needed Wilson estimate is available numerically. |
| Scrutiny, [phase](phase.md) | A factor-four separation suffices to exclude every moving label from the leading group. | Integer labels and the Wilson phase multiplication law are essential. |
| Cube, [pair comparisons](cube.md) | Positive Hellinger decomposition of the two ratios, one-circle information test, two-dimensional sign counterexample. | Strong-coupling decay does not reach the physical tuning. |
| Seed, [open layer](seed.md) and [extension](wall-extension.md) | Signed cancellation near an open layer at arbitrary bulk coupling, including a fourth-order leading coefficient. | An extensive factor remains. The estimate is useful on a shrinking strip and leaves the interior uncontrolled. |
| Slab, [prediction](slab.md) | A uniform finite-cube estimate for linear combinations of plaquette defects and a many-step estimate for balanced observables under extra transfer hypotheses. | A massless Gaussian satisfies the latter. The order of limits differs from the matched trajectory. |
| Detect, [sum rules](detect.md) | Positive conserved tensor covariances can agree on ultraviolet expansions and any prescribed finite set of linear tests while differing at low energy. | The examples do not implement the stress charges. |
| Outside, [wedges](outside.md) | Conditional spectral characterization via all self-adjoint wedge probes. | A uniform estimate on the Wilson theory is absent. A fixed finite set does not suffice. |

The finite controls share the stems of the notes. The extension uses seed.py. Install the dependencies in [requirements.txt](requirements.txt) and run python3 run_followup.py in this folder. The initial [replay](VERIFICATION.txt) uses Python 3.12. The wedge quadrature is a floating-point diagnostic. The tests do not verify the analytic implications, physical identifications or inputs on large volumes. The original nine checks remain separate. Internal readings by the lead and workers are attempts to find mistakes, not independent checks.
