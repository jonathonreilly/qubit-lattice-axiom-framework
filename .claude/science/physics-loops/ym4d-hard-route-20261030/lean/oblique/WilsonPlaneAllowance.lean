import WilsonPlaneAdaptive

/-! The fourth power of the amplitude enters because the bound
controls the square of the mean-square error. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]

def allowance (x : ℝ) := 36 * (18 * 51360 * Real.sqrt (110592*x))

variable (M β w : ℝ) (h : 0 < M) (bp : 1 ≤ β)

include h bp in
theorem budget :
    w^2 * Real.sqrt (110592*β/(width M β w : ℝ)) ≤
      Real.sqrt (110592 * ratio M β w) := by
  have b : 0 < β := by linarith
  have r := ratio_le M β w h bp
  apply le_of_sq_le_sq _ (Real.sqrt_nonneg _)
  have x : 0 ≤ ratio M β w := Real.sqrt_nonneg _
  rw [mul_pow,Real.sq_sqrt (by positivity),Real.sq_sqrt (by positivity)]
  exact (show (w^2)^2 * (110592*β/(width M β w : ℝ)) =
    110592 * (β*w^4/(width M β w : ℝ)) by ring).trans_le
      (mul_le_mul_of_nonneg_left r (by norm_num))

include h bp in
theorem amplified_bound (W : Slab N) (l : W.a = 5) (op : W.opposed)
    (fit : reach M β w < N) :
    energyOf β (residue β W (reach M β w) (w • current N)) ≤
      allowance (ratio M β w) := by
  apply current_bound W l (by unfold reach; omega) β w
  intro i hi j
  let R := residue β W (reach M β w)
  rw [map_smul,show energyOf β (w • R (component j i N hi)) =
    w^2 * energyOf β (R (component j i N hi)) from (Wave.square (law G N β)).scale _ _]
  refine (mul_le_mul_of_nonneg_left
    (component_bound j β bp W l op i hi (wide M β w) fit) (sq_nonneg w)).trans ?_
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left (budget M β w h bp) (by norm_num)

#print axioms budget
#print axioms amplified_bound
end ObliqueWilson.Time.Tangent
