import StapleSigned

/-! From comparison for binary questions to relative squared
error. The functions compared here can take either sign. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Binary

theorem lower_int (x z : Obs G N) :
    Q β (x - restore z) ≤ 2 * err β (transform x) z := by
  let μ := law G N β
  have a := ((integrable μ (transform x).continuous).sub' (integrable μ z.continuous)).abs
  have h := integral_mono (mul_int μ (x-restore z) (x-restore z)) (a.const_mul 2)
    (fun U => by
      change (x U-root (z U)) * (x U-root (z U)) ≤ 2 * |signed (x U) - z U|
      rw [← sq]
      simpa only [inverse] using lower (x U) (root (z U)))
  rw [integral_const_mul] at h
  exact h

theorem upper_int {K : ℝ} (p : 0 ≤ K) (x y : Obs G N) :
    8*K * err β (transform x) (transform y) ≤
      32*K^2 * Q β (x-y) + (Q β x + Q β y) := by
  let μ := law G N β
  have a := ((integrable μ (transform x).continuous).sub'
    (integrable μ (transform y).continuous)).abs
  have d := (mul_int μ (x-y) (x-y)).const_mul (32*K^2)
  have z := (mul_int μ x x).add (mul_int μ y y)
  have u := integral_mono (a.const_mul (8*K)) (d.add z) (fun U => upper p (x U) (y U))
  simp only [Pi.add_apply] at u
  rw [integral_const_mul,integral_add d (show Integrable (fun U => x U*x U+y U*y U) μ from z),
    integral_add (mul_int μ x x) (mul_int μ y y),integral_const_mul] at u
  exact u

variable {A B H : Region N} {K : ℝ} (hp : 0 ≤ K) (a : Compare β A B H K)
  {x y : Obs G N} (r : A.reads x) (t : B.reads y)
include hp a r t

theorem bound :
    Q β x - Q β (H.given ct β x) ≤ 2*K * err β (transform x) (transform y) := by
  by_contra! bad
  let d := (Q β x - Q β (H.given ct β x) - 2*K * err β (transform x) (transform y))/4
  have pos : 0 < d := div_pos (sub_pos.mpr bad) (by norm_num)
  obtain ⟨z,h,e⟩ := recover β hp a (acts r) (acts t) pos
  have m := (Strip.optimal β H x _ (back h)).trans (lower_int β x z)
  unfold d at e pos
  linarith only [m,e,pos]

theorem loss (z : H.given ct β x = 0) (c : Q β y ≤ Q β x) :
    Q β x ≤ 16 * K^2 * Q β (x-y) := by
  have h := bound β hp a r t
  have b : Q β (0 : Obs G N) = 0 := map_zero _
  rw [z,b,sub_zero] at h
  linarith only [c,h,upper_int β hp x y]

#print axioms lower_int
#print axioms upper_int
#print axioms loss
end Binary
end ObliqueWilson.Time.Staple
