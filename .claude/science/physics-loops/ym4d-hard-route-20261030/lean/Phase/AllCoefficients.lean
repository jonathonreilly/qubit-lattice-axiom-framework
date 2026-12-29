import BlockLoss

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
    {I : Type*} [Fintype I] {F : I → PositiveSpan} {o : I}

theorem remove_empty (hr : HasReconstruction σ p) (hf : F o = emptyTest)
    (z : I → ℂ) : ∃ w : I → ℂ, w o = 0 ∧ ∀ k, obs σ (mixTest F z) k = obs σ (mixTest F w) k := by
  classical
  let w := z + Pi.single o (-z o)
  refine ⟨w,by simp [w],fun k => ?_⟩
  have he : mixTest F w = mixTest F z + (-z o) • emptyTest := by
    simp only [mixTest,w,Pi.add_apply,add_smul,Finset.sum_add_distrib]
    congr 1
    rw [Fintype.sum_eq_single o]
    · simp [hf]
    intro i hi
    simp [hi]
  have hy : posClass σ p emptyTest = vacuum σ p := rfl
  have hx : move (timeShift σ p) (vacuum σ p) = 0 := by
    change vacuum σ p - timeShift σ p (1+1) (vacuum σ p) = 0
    rw [(dynamics hr).fixed,sub_self]
  rw [readout hr,readout hr,he,map_add,map_smul,hy,map_add,map_smul,hx,smul_zero,add_zero]

theorem blank_test (X : PositiveSpan) (a : ℕ → ℕ) (n : ℕ) :
    tower X a n (blank n) = emptyTest := by
  induction n with
  | zero => rfl
  | succ n ih => exact ih

theorem loss_all {S : CumulantFamily} {A : DecompositionData}
    (h : Rich S) (ha : A.IsCanonical (centredOf S)) {r : ℝ} (hu : r ≤ 1)
    (hb : ∀ x, BlockBound (A.comp x) F o r) (hf : F o = emptyTest) (z : I → ℂ) :
    1-r^2 ≤ loss (centredOf S) (mixTest F z) := by
  have := ha.isProb
  obtain ⟨hi,he⟩ := loss_eq ha (mixTest F z)
  rw [← he,show 1-r^2 = ∫ _ : A.space, 1-r^2 ∂A.law by simp]
  apply integral_mono (integrable_const _) hi
  intro x
  obtain ⟨_,hr,_⟩ := Excitation.unique h A ha x
  obtain ⟨w,hw,heq⟩ := remove_empty hr hf z
  apply penalty_lower
  rw [heq,heq]
  exact block_moved hr hu (hb x) w hw

#print axioms remove_empty
#print axioms blank_test
#print axioms loss_all
end
end Phase
