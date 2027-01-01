import Thermal.EntropyTrace
import Thermal.GaugeMean

/-! The final time step bounds the cross ratio, even for long cylinders. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {β : ℝ}

theorem step_ratio (hb : 0 < β) (hv : R.Valid) (x y v : Slice R) :
    (minor β R * halfWeight β R v) * transferKernel β R (x,y) ≤
      halfWeight β R y * transferKernel β R (x,v) := by
  have hm : 0 < minor β R := Real.exp_pos _
  have hy : 0 < halfWeight β R y := Real.exp_pos _
  have hw : 0 < halfWeight β R v := Real.exp_pos _
  refine (mul_le_mul_of_nonneg_left (gauge_bounds hb hv x y).2 (mul_pos hm hw).le).trans ?_
  exact le_trans (le_of_eq (by ring)) (mul_le_mul_of_nonneg_left
    (gauge_bounds hb hv x v).1 hy.le)

theorem cylinder_ratio (hb : 0 < β) (hv : R.Valid) (t : ℕ) (x y v : Slice R) :
    (minor β R * halfWeight β R v) * cylinder β R t (x,y) ≤
      halfWeight β R y * cylinder β R t (x,v) := by
  cases t with
  | zero => exact step_ratio hb hv x y v
  | succ t =>
    rw [cylinder_succ,cylinder_succ,← integral_const_mul,← integral_const_mul]
    apply integral_mono
      (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _))
      (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _))
    intro u
    linarith only [mul_le_mul_of_nonneg_left (step_ratio hb hv u y v) (cylinder_pos β t x u)]

theorem log_ratio (hb : 0 < β) (hv : R.Valid) (t : ℕ) (x y v : Slice R) :
    -β*Fintype.card (Edge R) + Real.log (halfWeight β R v) +
      Real.log (cylinder β R t (x,y)) ≤
      Real.log (halfWeight β R y) + Real.log (cylinder β R t (x,v)) := by
  have hm : 0 < minor β R := Real.exp_pos _
  have hy : 0 < halfWeight β R y := Real.exp_pos _
  have hw : 0 < halfWeight β R v := Real.exp_pos _
  have hx := cylinder_strict β R t
  have hl := Real.log_le_log (mul_pos (mul_pos hm hw) (hx _)) (cylinder_ratio hb hv t x y v)
  rw [Real.log_mul (mul_pos hm hw).ne' (hx _).ne',Real.log_mul hm.ne' hw.ne',
    Real.log_mul hy.ne' (hx _).ne',minor,Real.log_exp] at hl
  exact hl

theorem cross_ratio (hb : 0 < β) (hv : R.Valid) (t : ℕ) (x y u v : Slice R) :
    Real.log (cylinder β R t (x,y)) - Real.log (cylinder β R t (u,y)) -
      (Real.log (cylinder β R t (x,v)) - Real.log (cylinder β R t (u,v))) ≤
        2*β*Fintype.card (Edge R) := by
  linarith only [log_ratio hb hv t x y v,log_ratio hb hv t u v y]

#print axioms step_ratio
#print axioms cylinder_ratio
#print axioms log_ratio
#print axioms cross_ratio
end
end GapChain.Thermal
