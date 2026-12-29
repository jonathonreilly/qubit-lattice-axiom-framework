import Tower

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}
    {I : Type*} [Fintype I] {d : I → ℕ} {k : ℕ} {F : I → PositiveSpan}
    {X : PositiveSpan} {r : ℝ}

theorem compare_block (hr : HasReconstruction σ p) (hb : ComparableAt σ X k d F)
    (z : I → ℂ) :
    coeffWeight d (energy σ X k) z ≤ 2 * blockEnergy σ F k z ∧
    blockEnergy σ F k z ≤ 2 * coeffWeight d (energy σ X k) z := by
  by_cases hz : z = 0
  · rw [hz,weight_zero,zero_block hr,mul_zero]
    exact ⟨le_rfl,le_rfl⟩
  have hl := hb.1 z hz
  have hu := hb.2 z hz
  unfold balance at hl hu
  constructor <;> linarith only [hl,hu]

/-- A bound in terms of the minimum number of factors present,
even for combinations with cancellations. -/
theorem degree_bound (hr : HasReconstruction σ p)
    (h₀ : ComparableAt σ X 0 d F) (h₁ : ComparableAt σ X 1 d F)
    (hl : 0 ≤ r) (hu : r ≤ 1) (he : energy σ X 1 ≤ r * energy σ X 0)
    (z : I → ℂ) (hk : ∀ i, z i ≠ 0 → k ≤ d i) :
    blockEnergy σ F 1 z ≤ 4*r^k * blockEnergy σ F 0 z := by
  have hp (j) : 0 ≤ energy σ X j := by rw [energy,pairing hr,orbit]; exact sq_nonneg _
  have hs := weight_ratio hl hu (hp 0) (hp 1) he d z k hk
  linarith only [(compare_block hr h₁ z).2,hs,
    mul_le_mul_of_nonneg_left (compare_block hr h₀ z).1 (pow_nonneg hl k)]

#print axioms compare_block
#print axioms degree_bound
end
end Phase
