import WilsonPlaneSubquarter

/-! Limitation of the explicit upper estimate, irrespective of
the choice of radius. This gives no lower bound on true loss. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]
open Filter

def estimate (β w : ℝ) (q : ℕ) :=
  36 * (18 * 51360 * (w^2 * Real.sqrt (110592 * β/(q:ℝ))))

variable (β w : ℝ) {q : ℕ} (bp : 1 ≤ β) (large : 3 ≤ q)

include bp large in
theorem estimate_valid (W : Slab N) (l : W.a = 5) (op : W.opposed)
    (fit : 2*q+3 < N) :
    energyOf β (residue β W (2*q+3) (w • current N)) ≤ estimate β w q := by
  apply current_bound W l (by omega) β w
  intro i hi j
  let R := residue β W (2*q+3)
  rw [map_smul,show energyOf β (w • R (component j i N hi)) =
    w^2 * energyOf β (R (component j i N hi)) from (Wave.square (law G N β)).scale _ _]
  refine (mul_le_mul_of_nonneg_left
    (component_bound j β bp W l op i hi large fit) (sq_nonneg w)).trans ?_
  rw [mul_left_comm]

include bp large in
theorem budget_id (M : ℝ) :
    β*w^4/M = estimate β w q ^ 2 * ((q:ℝ)/M) / ((36*18*51360)^2*110592) := by
  have b : 0 < β := by linarith
  have p : 0 < (q:ℝ) := by exact_mod_cast (show 0 < q by omega)
  unfold estimate
  rw [mul_pow,mul_pow,mul_pow,mul_pow,Real.sq_sqrt (by positivity)]
  by_cases z : M = 0
  · simp [z]
  field_simp

#print axioms estimate_valid
#print axioms budget_id
end ObliqueWilson.Time.Tangent
