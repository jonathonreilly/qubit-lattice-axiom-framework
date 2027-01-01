import Thermal.TurnFit

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box}

theorem prefix_squares {k : PairFn (Slice R)} (hk : StrictAmp k) (s l : List (Edge R)) :
    squareSum s s k hk ≤ squareSum (s ++ l) (s ++ l) k hk := by
  have hi {p : PairFn (Slice R)} (hp : StrictAmp p) (e : Edge R) (u : List (Edge R)) :
      0 ≤ innerSquares u e p hp := by
    induction u generalizing p with
    | nil => exact le_rfl
    | cons f u ih =>
      have hr : 0 ≤ pairSquare p hp f e := integral_nonneg fun _ => sq_nonneg _
      exact add_nonneg hr (ih (front_pos f hp))
  have ht {p : PairFn (Slice R)} (hp : StrictAmp p) (u w : List (Edge R)) :
      0 ≤ squareSum u w p hp := by
    induction w generalizing p with
    | nil => exact le_rfl
    | cons e w ih =>
      rw [square_last]
      exact add_nonneg (hi hp e u) (ih (hidden_pos e hp))
  have hh {p : PairFn (Slice R)} (hp : StrictAmp p) (u w : List (Edge R)) :
      squareSum u s p hp ≤ squareSum u (s ++ w) p hp := by
    rw [split_squares]
    exact le_add_of_nonneg_right (ht (hide_positive s hp) u w)
  exact le_trans (by rw [flip_squares s s hk,flip_squares (s ++ l) s hk]
                     exact hh (reverse_pos hk) s l) (hh hk (s ++ l) l)

theorem winding_tail {β H : ℝ} (hb : 0 < β) {t : ℕ} (hv : (testCube t).Valid)
    (hp : 0 < H) (hu : H ≤ 1/4) (h : 108*β ≤ H * period t) :
    squareSum (faceOrder hv) (faceOrder hv) _ (cylinder_strict β (testCube t) t) ≤
      squareSum (localOrder hv) (localOrder hv) _ (cylinder_strict β (testCube t) t) +
        64*H^2 * Z β (period t) (testCube t) := by
  obtain ⟨p,hl,ht⟩ := dyadic_below (period t) (by unfold period; omega)
  have hm : ∀ i, 2^p < spatialSides (testCube t) i := by
    intro i; fin_cases i <;> exact ht
  have hh : 108*β/2^p ≤ H := by
    have he : (period t:ℝ) ≤ 2^p := by exact_mod_cast hl
    exact (div_le_iff₀ (by positivity)).mpr (h.trans (mul_le_mul_of_nonneg_left he hp.le))
  refine (winding_sum hb hv t hm (hh.trans hu)).trans (add_le_add le_rfl ?_)
  exact mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity) hh 2) (by norm_num))
    (partition_pos _ _).le

#print axioms prefix_squares
#print axioms winding_tail
end
end GapChain.Thermal
