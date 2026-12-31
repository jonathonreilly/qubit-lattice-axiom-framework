import WilsonPlaneCharge
import WilsonPlaneFace

/-! Use a tolerance with squared size one sixteenth of the
unknown loss. This eliminates the approximation parameter. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Temporal
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (L : Slab N) (x : Site N) {i : Fin 4} (hi : i < 2)
  (r : SU) (l : L.a = 5) (h : (x 2).val = 5)

theorem balance {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (t : ∀ ε : ℝ, 0 < ε → a * ε^2 ≤ 8*ε^2*ε^2 + 2*b) :
    a^2 ≤ 64*b := by
  rcases ha.eq_or_lt with e|p
  · rw [← e]
    simpa using mul_nonneg (by norm_num : (0 : ℝ) ≤ 64) hb
  have u := t (Real.sqrt (a/16)) (by positivity)
  rw [Real.sq_sqrt (by positivity)] at u
  linarith only [u]

include l h in
theorem trade (β : ℝ) (op : L.opposed) (bp : 0 < β)
    {D : ℝ} (dp : 0 ≤ D) (bd : ∀ r : SU, errorAt ct β (leg i r) N 2 ≤ D) :
    (loss L x hi β)^2 ≤ 64 * ((TraceApprox.price β)^2 * (cap β)^2 * D) := by
  apply balance (a := loss L x hi β) ((Wave.square (law G N β)).pos _) (by positivity)
  intro ε ep
  obtain ⟨ι,a,u,c,approx,b⟩ := TraceApprox.charged β bp ep (cap β)
  have r := face_le L x hi l h β op c u approx (fun j => bd (u j))
  linarith only [mul_le_mul_of_nonneg_right r (sq_nonneg ε),mul_le_mul_of_nonneg_right b dp]

#print axioms balance
#print axioms trade
end ObliqueWilson.Time.Temporal
