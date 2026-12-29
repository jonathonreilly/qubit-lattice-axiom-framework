import Arrays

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
    {r : ℝ} {I : Type*} [Fintype I] {F : I → PositiveSpan} {o : I}

/-- Passing from a vector to its time difference can only
improve the bound on its one-step ratio. -/
theorem moved_bound (hr : HasReconstruction σ p) {Z : PositiveSpan} (hu : r ≤ 1)
    (hf : energy σ Z 1 ≤ r * energy σ Z 0) : obs σ Z 1 ≤ r * obs σ Z 0 := by
  let s := 1-r
  have hs : 0 ≤ s := sub_nonneg.mpr hu
  have hl : firstCost σ Z = energy σ Z 0 - energy σ Z 1 := by
    rw [firstCost,map_sub,Complex.sub_re]
    rfl
  have hv : obs σ Z 0 = energy σ Z 0 - 2 * energy σ Z 1 + energy σ Z 2 := by
    simp only [energy,pairing hr,readout hr]
    exact (orbit_diff (dynamics hr) _ 0).symm
  have he := energy_distance hr Z r
  have hq : s * firstCost σ Z ≤ obs σ Z 0 := by
    rw [hl,hv]
    have hc : 0 ≤ energy σ Z 2 - 2*r*energy σ Z 1 + r^2*energy σ Z 0 :=
      (sq_nonneg _).trans_eq he.symm
    have ht := mul_le_mul_of_nonneg_left hf hs
    unfold s at *
    linarith only [hc,ht]
  have hd : 2*s * obs σ Z 0 ≤ s^2 * firstCost σ Z + (obs σ Z 0 - obs σ Z 1) := by
    rw [first_eq hr,readout hr,readout hr,orbit,orbit,Nat.cast_zero,Nat.cast_one,(dynamics hr).zero]
    exact loss_form (dynamics hr) _ _
  have ht := mul_le_mul_of_nonneg_left hq hs
  unfold s at *
  linarith only [hd,ht]

theorem block_moved (hr : HasReconstruction σ p) (hu : r ≤ 1)
    (hb : BlockBound σ F o r) (z : I → ℂ) (ho : z o = 0) :
    obs σ (mixTest F z) 1 ≤ r * obs σ (mixTest F z) 0 := by
  apply moved_bound hr hu
  by_cases hz : z = 0
  · change blockEnergy σ F 1 z ≤ r * blockEnergy σ F 0 z
    rw [hz,zero_block hr,zero_block hr,mul_zero]
  exact (hb.2 z ho hz).le

#print axioms moved_bound
#print axioms block_moved
end
end Phase
