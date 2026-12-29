import Quadratic
import ProductLimit

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {I : Type*} [Fintype I] {σ : TupleFunctional}
    {p : IsPosSemidef (reflectionForm σ)}

def mixTest (F : I → PositiveSpan) (z : I → ℂ) : PositiveSpan := ∑ i, z i • F i

def entry (σ : TupleFunctional) (p : IsPosSemidef (reflectionForm σ)) (k : ℕ)
    (F : I → PositiveSpan) (i j : I) :=
  elem σ p (k+k) (F i) (F j)

def blockEnergy (σ : TupleFunctional) (F : I → PositiveSpan) (k : ℕ) (z : I → ℂ) :=
  energy σ (mixTest F z) k

def BlockBound (σ : TupleFunctional) (F : I → PositiveSpan) (o : I) (r : ℝ) :=
  (∀ z, z ≠ 0 → 0 < blockEnergy σ F 0 z) ∧
  ∀ z, z o = 0 → z ≠ 0 → blockEnergy σ F 1 z < r * blockEnergy σ F 0 z

theorem gram_read (hr : HasReconstruction σ p) (F : I → PositiveSpan) (k : ℕ) (z : I → ℂ) :
    blockEnergy σ F k z = evalGram (entry σ p k F) z := by
  have h := congrArg Complex.re (elem_square hr (mixTest F z) k)
  rw [Complex.ofReal_re] at h
  rw [blockEnergy,← h]
  simp only [elem,mixTest,map_sum,map_smul,sum_inner,inner_sum,inner_smul_left,
    inner_smul_right,evalGram,entry,Finset.mul_sum]
  rw [Finset.sum_comm]
  apply congrArg Complex.re
  exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => mul_left_comm _ _ _

theorem block_scale (hr : HasReconstruction σ p) (F : I → PositiveSpan)
    (k : ℕ) (c : ℂ) (z : I → ℂ) :
    blockEnergy σ F k (c • z) = ‖c‖^2 * blockEnergy σ F k z := by
  have he : mixTest F (c • z) = c • mixTest F z := by
    simp only [mixTest,Pi.smul_apply,smul_eq_mul,mul_smul,Finset.smul_sum]
  rw [blockEnergy,blockEnergy,he]
  simp only [energy,pairing hr,orbit,map_smul,norm_smul,mul_pow]

theorem zero_block (hr : HasReconstruction σ p) (F : I → PositiveSpan) (k : ℕ) :
    blockEnergy σ F k 0 = 0 := by simpa using block_scale hr F k 0 0

theorem block_order (hr : HasReconstruction σ p) (F : I → PositiveSpan) (z : I → ℂ) :
    0 ≤ blockEnergy σ F 1 z ∧ blockEnergy σ F 1 z ≤ blockEnergy σ F 0 z := by
  simp only [blockEnergy,energy,pairing hr]
  exact ⟨sq_nonneg _,decreasing (dynamics hr) _ (Nat.zero_le 1)⟩

#print axioms gram_read
#print axioms block_scale
#print axioms zero_block
#print axioms block_order
end
end Phase
