import RadiusOneWeight

/-! Two opposite rotations control the cost of a transverse coordinate under the one-link weight. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Line
open Overlap.Two Tube

variable (big : 1 ≤ β)

include big in
theorem pressure_step :
    ∃ d : Response.Step, β * (1-d.x) = 1/2 ∧ β ≤ 2 * β^2 * d.y^2 := by
  let x := 1 - 1/(2*β)
  have bp : 0 < β := by linarith
  have lo : 0 ≤ x := by
    unfold x
    apply sub_nonneg.mpr
    rw [div_le_iff₀ (by positivity)]
    linarith
  have hi : x ≤ 1 := sub_le_self _ (by positivity)
  have u : x^2 ≤ 1 := by nlinarith
  let y := Real.sqrt (1-x^2)
  have e : y^2 = 1-x^2 := Real.sq_sqrt (sub_nonneg.mpr u)
  have t : β * (1-x) = 1/2 := by unfold x; field_simp; ring
  refine ⟨⟨x,y,by linarith,lo,hi⟩,t,?_⟩
  change β ≤ 2 * β^2 * y^2
  have l : 1-x ≤ y^2 := by nlinarith
  linarith only [mul_le_mul_of_nonneg_left l (sq_nonneg β),congrArg (β * ·) t]

variable (d : Response.Step) (a : β*(1-d.x) = 1/2)
  (b : β ≤ 2*β^2*d.y^2) (t : SU) (i : Fin 3)

theorem moved_factor (s : Bool) :
    oneWeight β (spin d i s * t) =
      oneWeight β t * Real.exp (-(β*(1-d.x))*τ t) *
        Real.exp (β * (if s then d.y else -d.y) * coord t i.succ) := by
  change Real.exp (-β * (1 - τ (spin d i s * t))) = Real.exp (-β * (1 - τ t)) * _ * _
  rw [linear,← Real.exp_add,← Real.exp_add]
  congr 1
  ring

include a b in
theorem two_spins :
    β * (coord t i.succ)^2 * oneWeight β t ≤ 16 *
      (oneWeight β (spin d i true * t) + oneWeight β (spin d i false * t)) := by
  have h : τ t ≤ 1 := (abs_le.mp (scalar_bound t)).2
  have l : 1/2 ≤ Real.exp (-(β*(1-d.x))*τ t) := by
    apply le_trans _ (Real.add_one_le_exp _)
    rw [a]
    linarith
  let y := β * d.y * coord t i.succ
  have w := square_both y
  have j : β * (coord t i.succ)^2 ≤ 2 * y^2 := by
    unfold y
    linarith only [mul_le_mul_of_nonneg_right b (sq_nonneg (coord t i.succ))]
  have g := mul_le_mul_of_nonneg_right l (add_pos (Real.exp_pos y) (Real.exp_pos (-y))).le
  have c : β * (coord t i.succ)^2 ≤
      16 * (Real.exp (-(β*(1-d.x))*τ t) * (Real.exp y + Real.exp (-y))) := by
    linarith only [w,j,g]
  have q := mul_le_mul_of_nonneg_right c (show 0 ≤ oneWeight β t from (Real.exp_pos _).le)
  rw [moved_factor,moved_factor]
  simp only [↓reduceIte,Bool.false_eq_true,mul_neg,neg_mul]
  simp only [y,neg_mul] at q
  linarith only [q]


#print axioms pressure_step
#print axioms moved_factor
#print axioms two_spins
end Line
end ObliqueWilson.Time.Staple.Radius
