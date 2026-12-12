import GapChain.Assembly
import GapChain.SeedStatement
import GapChain.OneFold

/-!
# The one-fold entrance for Wilson SU(2) and on the Sussman–Alpoge family (row 2431)

`Fold β D = 2 log Z(D × (2D)³) − log Z((2D)⁴)` for the untwisted Wilson partition function.
* `entrance_of_fold`: `Fold β D ≤ 1/100 → Phi2 β (2D) ≤ 1/100` (Theorem OF on cubes).
* `entrance_of_seed`: the same from the excited trace of the cube `(2D)³` at time `D` being
  at most `1/200` (the variable `seed` of Theorem S, row 697, whose threshold is `1/5041`).
* `Fold_le_Phi2`: `Fold β D ≤ Phi2 β D`.
* `seedSA_of_oneFold`, `oneFold_of_seedSA`: on the family, the one-fold seed at side `r`
  gives `SeedSA` at side `2r`, and `SeedSA` at side `r` gives the one-fold seed at side `r`,
  whenever the coupling is positive and the side is at least three at all late cutoffs.

`Phi2`, `SeedSA` are those of `SeedStatement.lean` (row 2344). The Wilson torus data are
`Wilson.Assembly.torusData` (rows 1506-1509). `cubeWeight_eq` repeats
`CubicSeed.cubicWeight_eq` (row 1930) so that this file does not import the consumer chain.
The transfer operator and `betaAt` come from the construction of Ethan Sussman and Levent
Alpoge, with Claude and Codex as authors of their text.
-/

set_option autoImplicit false
noncomputable section

open Filter Set

namespace GapChain.KernelSeed

open Wilson.Assembly (torusData)

/-- `Fold β D = 2 log Z(D × (2D)³) − log Z((2D)⁴)`: time period `D`, the three spatial
periods `2D`, against the cubic torus of side `2D`. Untwisted Wilson partition functions. -/
def Fold (β : ℝ) (D : ℕ) : ℝ :=
  2 * Real.log (Wilson.partition β (Wilson.sides D (cube (2 * D)))) -
    Real.log (Wilson.partition β (fun _ => 2 * D))

theorem cubeWeight_eq {β : ℝ} (hβ : 0 < β) {n : ℕ} (hn : 3 ≤ n) :
    ((torusData β hβ).spectrum (cube n)).weight n = Wilson.partition β (fun _ => n) := by
  rw [Wilson.Assembly.torusData_weight β hβ _ ⟨hn, hn, hn⟩ hn]
  have he : Wilson.sides n (cube n) = fun _ => n := by
    funext i
    fin_cases i <;> rfl
  change Wilson.partition β (Wilson.sides n (cube n)) = _
  rw [he]

theorem phi_eq_Phi2' {β : ℝ} (hβ : 0 < β) {D : ℕ} (hD : 3 ≤ D) :
    (torusData β hβ).phi D = Phi2 β D := by
  unfold TorusData.phi Phi2
  rw [cubeWeight_eq hβ hD, cubeWeight_eq hβ (by omega : 3 ≤ 2 * D)]

/-- The abstract fold of the Wilson torus data is `Fold`. -/
theorem fold_eq_Fold {β : ℝ} (hβ : 0 < β) {D : ℕ} (hD : 3 ≤ D) :
    (torusData β hβ).fold D = Fold β D := by
  have h2 : 3 ≤ 2 * D := by omega
  have e1 : (torusData β hβ).G D (2 * D) (2 * D) (2 * D) =
      Real.log (Wilson.partition β (Wilson.sides D (cube (2 * D)))) := by
    show Real.log (((torusData β hβ).spectrum (cube (2 * D))).weight D) = _
    rw [Wilson.Assembly.torusData_weight β hβ _ ⟨h2, h2, h2⟩ hD]
    rfl
  have e2 : (torusData β hβ).G (2 * D) (2 * D) (2 * D) (2 * D) =
      Real.log (Wilson.partition β (fun _ => 2 * D)) := by
    show Real.log (((torusData β hβ).spectrum (cube (2 * D))).weight (2 * D)) = _
    rw [cubeWeight_eq hβ h2]
  unfold TorusData.fold Fold
  rw [e1, e2]

/-- Theorem OF for Wilson SU(2) at one coupling. -/
theorem entrance_of_fold {β : ℝ} (hβ : 0 < β) {D : ℕ} (hD : 3 ≤ D)
    (h : Fold β D ≤ 1 / 100) : Phi2 β (2 * D) ≤ 1 / 100 := by
  rw [← phi_eq_Phi2' hβ (by omega : 3 ≤ 2 * D)]
  exact (torusData β hβ).phi_of_fold hD (by rwa [fold_eq_Fold hβ hD])

/-- Trace form, in the variable of Theorem S: if the full excited trace of the cube `(2D)³`
at time `D` is at most `1/200`, the entrance holds at side `2D`. -/
theorem entrance_of_seed {β : ℝ} (hβ : 0 < β) {D : ℕ} (hD : 3 ≤ D)
    (h : (torusData β hβ).seed D ≤ 1 / 200) : Phi2 β (2 * D) ≤ 1 / 100 := by
  rw [← phi_eq_Phi2' hβ (by omega : 3 ≤ 2 * D)]
  exact (torusData β hβ).phi_of_seed hD h

/-- Quantitative form: `Fold β D ≤ l ≤ 1/100` gives `Phi2 β (2D) ≤ 68 l²` and
`Fold β (2D) ≤ 37 l²`. -/
theorem Phi2_double_of_Fold {β : ℝ} (hβ : 0 < β) {D : ℕ} (hD : 3 ≤ D) {l : ℝ}
    (hl : l ≤ 1 / 100) (h : Fold β D ≤ l) :
    Phi2 β (2 * D) ≤ 68 * l ^ 2 ∧ Fold β (2 * D) ≤ 37 * l ^ 2 := by
  have key := (torusData β hβ).phi_double_of_fold hD hl (by rwa [fold_eq_Fold hβ hD])
  rw [phi_eq_Phi2' hβ (by omega : 3 ≤ 2 * D), fold_eq_Fold hβ (by omega : 3 ≤ 2 * D)] at key
  exact key

/-- The fold is one of the four terms of the defect. -/
theorem Fold_le_Phi2 {β : ℝ} (hβ : 0 < β) {D : ℕ} (hD : 3 ≤ D) : Fold β D ≤ Phi2 β D := by
  rw [← fold_eq_Fold hβ hD, ← phi_eq_Phi2' hβ hD]
  exact (torusData β hβ).fold_le_phi hD

theorem Fold_nonneg {β : ℝ} (hβ : 0 < β) {D : ℕ} (hD : 3 ≤ D) : 0 ≤ Fold β D := by
  rw [← fold_eq_Fold hβ hD]
  exact (torusData β hβ).fold_nonneg hD

/-- The cutoffs `k` at which the one fold at side `r L^k`, at the coupling of cutoff `k`,
is at most `1/100`. -/
def foldSet (L M : ℕ) (g₀ : ℝ) (r : ℕ) : Set ℕ :=
  {k | Fold (betaAt L M k g₀) (r * L ^ k) ≤ 1 / 100}

/-- The one-fold seed at physical side `r`. -/
def OneFoldSA (L M : ℕ) (g₀ : ℝ) (r : ℕ) : Prop :=
  (foldSet L M g₀ r).Infinite

/-- The one-fold seed at side `r` gives the seed of row 2344 at side `2r`. -/
theorem seedSA_of_oneFold {L M : ℕ} {g₀ : ℝ} {r : ℕ}
    (hlate : ∃ k₀ : ℕ, ∀ k ≥ k₀, 0 < betaAt L M k g₀ ∧ 3 ≤ r * L ^ k)
    (h : OneFoldSA L M g₀ r) : SeedSA L M g₀ (2 * r) := by
  obtain ⟨k₀, hk₀⟩ := hlate
  have hA : (foldSet L M g₀ r \ {k | k < k₀}).Infinite := h.sdiff (Set.finite_lt_nat _)
  refine hA.mono ?_
  rintro k ⟨hk, hkN⟩
  have hkN' : k₀ ≤ k := not_lt.mp hkN
  obtain ⟨hβ, hD⟩ := hk₀ k hkN'
  have hk' : Fold (betaAt L M k g₀) (r * L ^ k) ≤ 1 / 100 := hk
  show Phi2 (betaAt L M k g₀) (2 * r * L ^ k) ≤ 1 / 100
  rw [Nat.mul_assoc]
  exact entrance_of_fold hβ hD hk'

/-- Conversely the seed of row 2344 at side `r` gives the one-fold seed at side `r`. -/
theorem oneFold_of_seedSA {L M : ℕ} {g₀ : ℝ} {r : ℕ}
    (hlate : ∃ k₀ : ℕ, ∀ k ≥ k₀, 0 < betaAt L M k g₀ ∧ 3 ≤ r * L ^ k)
    (h : SeedSA L M g₀ r) : OneFoldSA L M g₀ r := by
  obtain ⟨k₀, hk₀⟩ := hlate
  have hA : (entranceSet L M g₀ r \ {k | k < k₀}).Infinite := h.sdiff (Set.finite_lt_nat _)
  refine hA.mono ?_
  rintro k ⟨hk, hkN⟩
  have hkN' : k₀ ≤ k := not_lt.mp hkN
  obtain ⟨hβ, hD⟩ := hk₀ k hkN'
  have hk' : Phi2 (betaAt L M k g₀) (r * L ^ k) ≤ 1 / 100 := hk
  show Fold (betaAt L M k g₀) (r * L ^ k) ≤ 1 / 100
  exact (Fold_le_Phi2 hβ hD).trans hk'

end GapChain.KernelSeed

#print axioms GapChain.KernelSeed.cubeWeight_eq
#print axioms GapChain.KernelSeed.phi_eq_Phi2'
#print axioms GapChain.KernelSeed.fold_eq_Fold
#print axioms GapChain.KernelSeed.entrance_of_fold
#print axioms GapChain.KernelSeed.entrance_of_seed
#print axioms GapChain.KernelSeed.Phi2_double_of_Fold
#print axioms GapChain.KernelSeed.Fold_le_Phi2
#print axioms GapChain.KernelSeed.Fold_nonneg
#print axioms GapChain.KernelSeed.seedSA_of_oneFold
#print axioms GapChain.KernelSeed.oneFold_of_seedSA
