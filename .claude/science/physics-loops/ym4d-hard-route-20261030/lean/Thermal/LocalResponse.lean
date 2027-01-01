import Thermal.WindingSum
import Thermal.ResponseBound

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

variable {β : ℝ} {hv : R.Valid} {t : ℕ} {D : ℝ}

/-- Only positions with a visible plaquette detour at both ends. -/
def localResponse (hv : R.Valid) (β : ℝ) (t : ℕ) (D : ℝ) :=
  ∃ d : Edge R → Edge R → ℝ,
    (along (localOrder hv) fun _ e => along (localOrder hv) fun _ f => d f e) ≤ D ∧
    ∀ u f s, localOrder hv = u ++ f :: s →
    ∀ v e l, localOrder hv = v ++ e :: l →
      ∃ (c : ℝ) (w : PairFn (Slice R)), 0 ≤ c ∧ (∀ z, 0 ≤ w z) ∧
        (∀ j ∈ u, FirstFixed j w) ∧ (∀ j ∈ v, FixedAt j w) ∧
        moveBound f e β β c (twoEnds (cylinder β R t) u v) w ∧
        weighted (cylinder β R t) w + 256 * Real.exp 2 * c * Z β (2*(t+1)) R ≤ d f e

theorem extend_local {u s : List (Edge R)} {f : Edge R} (h : localOrder hv = u ++ f :: s) :
    faceOrder hv = u ++ f :: (s ++ topOrder hv) ∧ linkScale hv β f = β := by
  have hf : f ∈ localOrder hv := by simp [h]
  have hx : f.1 ≠ highSite hv := of_decide_eq_true (List.mem_filter.mp hf).2
  exact ⟨by simp [order_split hv,h],if_neg hx⟩

theorem local_charge (hb : 0 < β) (h : localResponse hv β t D) :
    swapSum (localOrder hv) (localOrder hv) (cylinder β R t) ≤ 2 * D := by
  obtain ⟨d,hd,hh⟩ := h
  refine le_trans ?_ (mul_le_mul_of_nonneg_left hd (by norm_num))
  rw [swapSum,← along_scale]
  refine along_le _ _ _ fun v e l he => ?_
  rw [← along_scale]
  refine along_le _ _ _ fun u f s hf => ?_
  obtain ⟨c,w,hc,hw,hu,hv',hm,hcost⟩ := hh u f s hf v e l he
  obtain ⟨hf',hfβ⟩ := extend_local (β := β) hf
  obtain ⟨he',heβ⟩ := extend_local (β := β) he
  refine (move_charge (cylinder_strict _ _ _) hf' he' hc hw hu hv' hm).trans ?_
  rw [faceWeight,weighted_add,weight_factor]
  have ht := scaled_moment hb t hf' he'
  rw [hfβ,heβ] at ht
  linarith only [hcost,mul_le_mul_of_nonneg_left ht hc]

#print axioms extend_local
#print axioms local_charge
end
end GapChain.Thermal
