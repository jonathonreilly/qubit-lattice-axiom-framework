import RadiusOuterAverage

/-! Sharp enough error at the endpoint from a quadratic bound for each exponential difference. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)
variable {x : Site N} {a : Fin 4} {U V : Field G N}
  (bp : 0 ≤ β) (small : β ≤ 1/64000)

include bp small
theorem fine_loss {x : ℝ} (h : |x| ≤ 1) :
    |loss β x| ≤ 101/100*β ∧ |loss β x - β*x| ≤ β^2 := by
  have d := (single_loss β bp (by linarith only [small]) h).2
  refine ⟨?_,d⟩
  have k := abs_sub_le (loss β x) (β*x) 0
  simp only [sub_zero] at k
  linarith only [bp,k,d,scale_trace β bp h,mul_le_mul_of_nonneg_right small bp]

theorem fine_triple {x y z : ℝ} (h : |x| ≤ 1) (j : |y| ≤ 1) (k : |z| ≤ 1) :
    |loss β x * loss β y * loss β z - β^3 * (x*y*z)| ≤ 4 * β^4 := by
  have a := fine_loss β bp small h
  have c := fine_loss β bp small j
  have d := fine_loss β bp small k
  have u := scale_trace β bp h
  have v := scale_trace β bp j
  have p := prod_error a.2 c.2 u c.1
  have t : |β*x*(β*y)| ≤ β*β := by
    rw [abs_mul]
    exact mul_le_mul u v (abs_nonneg _) bp
  rw [show β^3 * (x*y*z) = β*x*(β*y)*(β*z) by ring]
  exact (prod_error p d.2 t d.1).trans (by linarith only [pow_nonneg bp 4])

def gain (β x : ℝ) := Real.exp (β*x) - 1

theorem gains {x y z : ℝ} (h : |x| ≤ 1) (j : |y| ≤ 1) (k : |z| ≤ 1) :
    |gain β x * gain β y * gain β z - β^3 * (x*y*z)| ≤ 4 * β^4 := by
  have t := fine_triple β bp small (x:=-x) (y:=-y) (z:=-z)
    (by rwa [abs_neg]) (by rwa [abs_neg]) (by rwa [abs_neg])
  have e (s) : loss β (-s) = -gain β s := by simp [loss,gain]
  rw [e,e,e,neg_mul_neg,neg_mul_neg,mul_neg,mul_neg,mul_neg,← neg_sub,abs_neg,neg_sub_neg] at t
  exact t

def boosted (β : ℝ) (U : Field G N) :=
  seed U * gain β (throughTime U 0 0) * gain β (throughTime U (axisAt N 0) 1) *
    gain β (throughTime U (axisAt N 1) 0)

omit [NeZero N] in
theorem boost_error (U : Field G N) :
    |boosted β U - β^3 * insertion U| ≤ 8 * β^4 := by
  let x := throughTime U 0 0
  let y := throughTime U (axisAt N 0) 1
  let z := throughTime U (axisAt N 1) 0
  have h (t i) : |throughTime U t i| ≤ 1 := su_bound 2 (by decide) _
  have e := gains β bp small (h 0 0) (h (axisAt N 0) 1) (h (axisAt N 1) 0)
  have f : boosted β U - β^3 * insertion U =
      seed U * (gain β x * gain β y * gain β z - β^3 * (x*y*z)) := by
    unfold boosted insertion seed source x y z
    ring
  rw [f,abs_mul]
  exact (mul_le_mul (seed_bound U) e (abs_nonneg _) (by norm_num)).trans_eq (by ring)


#print axioms fine_loss
#print axioms fine_triple
#print axioms gains
#print axioms boost_error
end Seam
end ObliqueWilson.Time.Staple.Radius
