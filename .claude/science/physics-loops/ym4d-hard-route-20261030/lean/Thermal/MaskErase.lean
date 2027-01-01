import Thermal.MaskLayers

namespace GapChain.Thermal
open Wilson Wilson.Periodic MeasureTheory
noncomputable section
variable {R : Box} {n m : ℕ} {β u : ℝ}

def copyLayers (P : FaceMask (sides n R)) (v : Fin n → Fin n) : FaceMask (sides n R) :=
  fun z i j => if i = 0 ∨ j = 0 then false else
    let x := (site n R).symm z
    P (site n R (v x.1,x.2)) i j

theorem copy_symm {P : FaceMask (sides n R)} (hp : maskSymm P) (v : Fin n → Fin n) :
    maskSymm (copyLayers P v) := by
  intro z i j
  by_cases hi : i = 0
  · simp [copyLayers,hi]
  by_cases hj : j = 0
  · simp [copyLayers,hj]
  simp only [copyLayers,hi,hj,false_or,if_false]
  exact hp _ _ _

theorem copy_unmarked (P : FaceMask (sides n R)) (v : Fin n → Fin n) (i : Dir)
    (h : i = 0 ∨ unmarked P i) : unmarked (copyLayers P v) i := by
  intro z j
  rcases h with rfl|h
  · simp [copyLayers]
  simp [copyLayers,show ∀ x j, P x i j = false from h]

theorem copy_mean (P : FaceMask (sides n R)) (v : Fin n → Fin n) (β u : ℝ) :
    maskMean β u (copyLayers P v) =
      ∫ U, density β U * sliceWeights (spatialTilt β u P) v U ∂haar (sides n R) := by
  refine integral_congr_ae (ae_of_all _ fun U => ?_)
  have he (t : Fin n) : temporalMask (copyLayers P v) t = ∅ := by
    simp [temporalMask,copyLayers]
  have hw (t : Fin n) (q : Slice R) :
      spatialLog β u (copyLayers P v) t q = spatialLog β u P (v t) q := by
    simp only [spatialLog,copyLayers,Fin.succ_ne_zero,false_or,if_false,Equiv.symm_apply_apply]
  simp only [mask_split,he,Finset.sum_empty,Finset.sum_const_zero,zero_add,hw,
    Real.exp_sum,sliceWeights,pathWeight,spatialTilt,ContinuousMap.coe_mk]

theorem remove_zero (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1)
    {P : FaceMask (sides (m+1+(m+1)) R)} (hp : maskSymm P) :
    ∃ Q : FaceMask (sides (m+1+(m+1)) R), maskSymm Q ∧ maskMean β u P ≤ maskMean β u Q ∧
      ∀ i, i = 0 ∨ unmarked P i → unmarked Q i := by
  obtain ⟨v,h⟩ := remove_temporal (m := m) (temporalMask P) (spatialTilt β u P) hb hu h1
  refine ⟨copyLayers P v,copy_symm hp v,?_,copy_unmarked P v⟩
  rw [mask_integral β hu P,copy_mean]
  exact h

#print axioms copy_symm
#print axioms copy_unmarked
#print axioms copy_mean
#print axioms remove_zero
end
end GapChain.Thermal
