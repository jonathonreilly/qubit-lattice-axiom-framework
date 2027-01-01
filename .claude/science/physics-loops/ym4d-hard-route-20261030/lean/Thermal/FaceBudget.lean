import Thermal.FaceCharge

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

def faceBudget (hv : R.Valid) (k : PairFn (Slice R)) (D : ℝ) :=
  ∃ d : Edge R → Edge R → ℝ,
    (along (faceOrder hv) fun _ e => along (faceOrder hv) fun _ f => d f e) ≤ D ∧
    ∀ u f s, faceOrder hv = u ++ f :: s →
    ∀ v e l, faceOrder hv = v ++ e :: l →
      ∃ (a b c : ℝ) (w : PairFn (Slice R)), 0 ≤ c ∧ (∀ z, 0 ≤ w z) ∧
        (∀ j ∈ u, FirstFixed j w) ∧ (∀ j ∈ v, FixedAt j w) ∧
        moveBound f e a b c (twoEnds k u v) w ∧
        weighted k (faceWeight hv f e a b c w) ≤ d f e

theorem face_sum {hv : R.Valid} {k : PairFn (Slice R)} {D : ℝ} (hk : StrictAmp k)
    (h : faceBudget hv k D) :
    swapSum (faceOrder hv) (faceOrder hv) k ≤ 2 * D := by
  obtain ⟨d,hd,hh⟩ := h
  refine le_trans ?_ (mul_le_mul_of_nonneg_left hd (by norm_num))
  rw [swapSum,← along_scale]
  refine along_le _ _ _ fun v e l he => ?_
  rw [← along_scale]
  refine along_le _ _ _ fun u f s hf => ?_
  obtain ⟨a,b,c,w,hc,hw,hu,hv',hm,hd'⟩ := hh u f s hf v e l he
  exact (move_charge hk hf he hc hw hu hv' hm).trans
    (mul_le_mul_of_nonneg_left hd' (by norm_num))

#print axioms face_sum
end
end GapChain.Thermal
