import Thermal.RoomPlan

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} [Fintype ι] [DecidableEq ι] {d : ℕ}

omit [DecidableEq ι] in
theorem room_plan_cont (p : ι → Fin d) {X : Type} [TopologicalSpace X]
    {D : X → ι → Fin d → ℝ} (hd : ∀ b i, Continuous (fun z => D z b i)) :
    Continuous (fun z => roomPlan (D z) p) := by
  refine continuous_finsetProd _ fun b _ => ?_
  exact (continuous_const.sub (unpaired_cont.comp (hd b _))).mul
    (continuous_finsetProd _ fun i _ => unpaired_cont.comp (hd b i))

/-- Pair copies using a separate cut height in each block. The joint
acceptance weight is reversible even for tests coupling all the blocks. -/
theorem room_cancel (S : (ι → Fin d) → Finset (Link N))
    (D : Config N × Config N → ι → Fin d → ℝ) {F : Config N × Config N → ℝ}
    (hf : Continuous F) (hd : ∀ b i, Continuous (fun z => D z b i))
    (hw : ∀ p z, F (roomSwap (S p) z) = -(F z * Real.exp (-(∑ b, D z b (p b)))))
    (hx : ∀ p z b i, D (roomSwap (S p) z) b i = if i = p b then -D z b i else D z b i) :
    (∫ z, F z ∂twinHaar N) =
      ∫ z, F z * (1 - ∑ p, roomPlan (D z) p) ∂twinHaar N := by
  let G (p : ι → Fin d) (z) := F z * roomPlan (D z) p
  have hc (p) : Continuous (G p) := hf.mul (room_plan_cont p hd)
  have he (p) : (∫ z, G p z ∂twinHaar N) = 0 := by
    have hh (z) : G p (roomSwap (S p) z) = -G p z := by
      unfold G
      rw [hw,neg_mul,mul_assoc,room_plan_flip p (hx p z)]
    have ha := roomSwap_integral (S p) (hc p)
    simp only [hh,integral_neg] at ha
    linarith
  simp only [mul_sub,mul_one,Finset.mul_sum]
  change _ = ∫ z, F z - ∑ p, G p z ∂twinHaar N
  rw [integral_sub (ribbon_int hf) (ribbon_int (continuous_finsetSum _ fun p _ => hc p)),
    integral_finsetSum _ (fun p _ => ribbon_int (hc p))]
  simp only [he,Finset.sum_const_zero,sub_zero]

#print axioms room_plan_cont
#print axioms room_cancel
end
end GapChain.Thermal
