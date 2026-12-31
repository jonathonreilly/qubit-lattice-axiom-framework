import WilsonSliceSusLine

/-! Sum the long and short distances on the whole periodic axis. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B : ℕ} (per : N = 2*B) (j : Fin 4)
include per

theorem collected (g : Obs G N) (a : ZMod N) :
    (∑ d ∈ range B, (cross β j g g (-a + 2*d) + cross β j g g (a + 2*d) +
      (if d ∈ fringe B then 4 * Q β g else 0))) ≤
      32 * Q β g + 2 * chi β B j g := by
  rw [sum_add_distrib,sum_add_distrib,← sum_filter]
  have e : (range B).filter (· ∈ fringe B) = fringe B := by
    ext i
    simp only [fringe,mem_filter,and_self_left]
  rw [e,sum_const,nsmul_eq_mul]
  have k : ((fringe B).card:ℝ) ≤ 8 := by exact_mod_cast width B
  linarith only [upper β per j g a, upper β per j g (-a),
    mul_le_mul_of_nonneg_right k (nonneg β g)]

theorem line {a : ZMod N} {f : ZMod N → Obs G N} (p : matchedRows β B j a f) :
    Q β (combine j f) ≤ ∑ t, (32 * Q β (f t) + 2 * chi β B j (f t)) := by
  refine (retain β per (fun t => slide j t (f t))).trans ?_
  rw [mul_sum]
  apply (sum_le_sum (row β j p)).trans
  rw [sum_comm]
  exact sum_le_sum (fun t _ => collected β per j (f t) a)

#print axioms collected
#print axioms line

end ObliqueWilson.Time.Columns
