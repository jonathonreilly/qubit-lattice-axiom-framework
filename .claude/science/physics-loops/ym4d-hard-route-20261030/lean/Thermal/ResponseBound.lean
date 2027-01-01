import Thermal.LocalScale
import Thermal.FaceBudget

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box}

variable {β : ℝ} {hv : R.Valid} {t : ℕ}

/-- The remaining cost can be a sum of direct exceptional weights
and coefficients controlling mixed changes, with no plaquette moments. -/
def responseBound (hv : R.Valid) (β : ℝ) (t : ℕ) (D : ℝ) :=
  ∃ d : Edge R → Edge R → ℝ,
    (along (faceOrder hv) fun _ e => along (faceOrder hv) fun _ f => d f e) ≤ D ∧
    ∀ u f s, faceOrder hv = u ++ f :: s →
    ∀ v e l, faceOrder hv = v ++ e :: l →
      ∃ (c : ℝ) (w : PairFn (Slice R)), 0 ≤ c ∧ (∀ z, 0 ≤ w z) ∧
        (∀ j ∈ u, FirstFixed j w) ∧ (∀ j ∈ v, FixedAt j w) ∧
        moveBound f e (linkScale hv β f) (linkScale hv β e) c
          (twoEnds (cylinder β R t) u v) w ∧
        weighted (cylinder β R t) w + 256 * Real.exp 2 * c * Z β (2*(t+1)) R ≤ d f e

theorem weight_factor (k w : PairFn (Slice R)) (c : ℝ) :
    weighted k (ContinuousMap.const _ c * w) = c * weighted k w := by
  simp only [weighted,ContinuousMap.mul_apply,ContinuousMap.const_apply,
    mul_left_comm _ c,integral_const_mul]

theorem response_budget (hb : 0 < β) {D : ℝ} (h : responseBound hv β t D) :
    faceBudget hv (cylinder β R t) D := by
  obtain ⟨d,hd,hh⟩ := h
  refine ⟨d,hd,?_⟩
  intro u f s hf v e l he
  obtain ⟨c,w,hc,hw,hu,hv',hm,hcost⟩ := hh u f s hf v e l he
  refine ⟨_,_,c,w,hc,hw,hu,hv',hm,?_⟩
  rw [faceWeight,weighted_add,weight_factor]
  linarith only [hcost,mul_le_mul_of_nonneg_left (scaled_moment hb t hf he) hc]

#print axioms weight_factor
#print axioms response_budget
end
end GapChain.Thermal
