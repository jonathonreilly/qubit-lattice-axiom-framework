import Thermal.SpreadSum
import Thermal.MarkedSlice
import Thermal.SquareGap

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

variable {β : ℝ} {t : ℕ}

theorem winding_sum (hb : 0 < β) (hv : R.Valid) (t : ℕ) {p : ℕ}
    (hm : ∀ i, 2^p < spatialSides R i) (hu : 108*β/2^p ≤ 1/4) :
    squareSum (faceOrder hv) (faceOrder hv) _ (cylinder_strict β R t) ≤
      squareSum (localOrder hv) (localOrder hv) _ (cylinder_strict β R t) +
        64*(108*β/2^p)^2 * Z β (2*(t+1)) R := by
  have he : reverseEnds (cylinder β R t) = cylinder β R t := by
    ext z; exact cylinder_reverse β t z.2 z.1
  rw [order_split,← cost_eq_Z hb]
  exact spread_both (by positivity) hu (cylinder_strict β R t) he _ _
    (winding_spread hb.le hv t hm)

theorem dyadic_below (n : ℕ) (hn : 0 < n) : ∃ p : ℕ, n ≤ 2^p ∧ 2^p < 2*n := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases hz : n = 0
    · exact ⟨0,by simp [hz]⟩
    obtain ⟨p,hp,ht⟩ := ih (by omega)
    by_cases he : n = 2^p
    · exact ⟨p+1,by rw [pow_succ]; omega⟩
    exact ⟨p,by omega⟩

theorem local_test (hb : 0 < β) (hv : (testCube t).Valid)
    (hs : 55296*β ≤ period t)
    (h : 2800 * squareSum (localOrder hv) (localOrder hv) _
      (cylinder_strict β (testCube t) t) ≤ Z β (period t) (testCube t)) :
    squareTestAt β (1/2) t := by
  obtain ⟨p,hl,hu⟩ := dyadic_below (period t) (by unfold period; omega)
  have hm : ∀ i, 2^p < spatialSides (testCube t) i := by
    intro i; fin_cases i <;> exact hu
  have hh : 108*β/2^p ≤ 1/512 := by
    have he : (period t:ℝ) ≤ 2^p := by exact_mod_cast hl
    rw [div_le_iff₀ (by positivity)]
    linarith
  have hz : 0 < Z β (period t) (testCube t) := by
    rw [period,← cost_eq_Z hb]; exact cost_pos (cylinder_strict _ _ _)
  have ht := winding_sum hb hv t hm (hh.trans (by norm_num))
  have hw := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) hh 2) hz.le
  refine ⟨_,_,face_down hv,face_down hv,?_⟩
  unfold period at *
  linarith only [ht,h,hw,hz]

#print axioms winding_sum
#print axioms dyadic_below
#print axioms local_test
end
end GapChain.Thermal
