# Attack on the 4D SU(2) Yang-Mills Mass Gap and `(PUR-io)` (`gap-crux-agy`)

Started: 2026-11-29T20:43Z (date -u) on branch `agy/ym4d-queue` (base commit `250214d1c`).
Code, exact certificates, and Lean files: `agy-crux/`.

Labels used throughout:
- **PROVED**: complete mathematical proof written in full here (or exact rational/interval computation recorded under `agy-crux/` so it can be rerun, and Lean-checked where stated).
- **CITED**: exact file and line / FINISH row reference from the repository; marked `UNVERIFIED` if not independently re-verified here.
- **ARGUED**: plausible mathematical reasoning or reduction with at least one unproved or unchecked link, explicitly identified.
- **GUESSED / GUIDE**: heuristic or floating-point numerical guide; never used as a proof step.

Every major claim is tested against the twin suite (`library/ladders/README.md`, `library/gap-purity-crux-card.md`):
1. **4D compact U(1)** (Wilson weight $\exp(-\beta(1 - \cos\theta_p))$: massless Coulomb phase at weak coupling, bulk transition near $\beta \approx 1.0111$).
2. **5D SU(2)** (Wilson weight: non-renormalizable / deconfined phase above bulk first-order transition near $\beta \approx 1.64$).
3. **K7** (4D SU(2) mixed fundamental-adjoint weight $\exp(\beta_F x + \beta_A (4x^2 - 1)/3)$ on its first-order coexistence line ending near $(\beta_F, \beta_A) \approx (1.5, 0.9)$).

---

## 0. Plan (written first, questioning all existing framings and constraints)

Per the task brief and owner addendum ("also feel free to question all existing work or constraints etc - the goal is the solve to the mass gap, not this particular approach necessarily"):

1. **Audit the exact Lean consumers and alternative entry points** (`lean/gapchain/GapChain/`):
   - Inspect `Offset.lean`, `PurIo.lean`, `Stage2.lean`, `Final.lean`, `TheoremS.lean`, `Transfer.lean`, and `Stage0.lean`.
   - Question whether `(PUR-io)` (aspect ratio $1/512$, neutral sector purity $\ge 457/625$ on fixed-aspect cubes along the calibrated trajectory) is the cleanest or weakest hypothesis that `lean/gapchain` can consume, or whether `ExpClusters L K ν m` (`Stage2.lean`), modified aspect ratios, modified trajectories, or direct Schwinger-function / OS clustering routes avoid artificial bottlenecks introduced by `(PUR-io)`.
2. **Audit the latest state of all three bottlenecks** (strong-coupling band A, order-one crossover band B, weak-coupling uniform STEP-1 / RG floor):
   - Inspect `library/gap-band-carbon.md` (if on remote branches), `library/gap-strong-cluster-astra62.md` (commit `c7d1dc905`), `library/gap-step1-uniform-astra62.md` (row 1830), `library/gap-mid-max.md` (row 708), and `lean/strongedge/`.
   - Identify which obstacles are genuine physics/mathematics of 4D Yang-Mills vs artifacts of the chosen proof architecture.
3. **Execute concrete mathematical & exact-computational advances**:
   - Attack the core mathematical obstructions directly, questioning hidden assumptions in prior rows.
   - Build exact, reproducible scripts and Lean-checked components under `agy-crux/` for every proved step that uses computation.
   - Record every step incrementally in this file, committing and pushing to `agy/ym4d-queue` after each major step.

Status: Step 0 written; proceeding to Step 1 (auditing Lean consumers and recent branch work).
