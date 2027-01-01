import RadiusStripCost

/-! The site reflection bounds the cost of an interval by costs on two even intervals, including empty ones. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

variable {Y : SumField N} (d : Fits B Y) (per : N = 2*B) {a b : ℕ}

def stripe (d : Fits B Y) (n : ℕ) : Obs G N := ⟨run Y n,run_cont d n⟩

theorem bil_stripe (a b : ℕ) :
    bil β (stripe d b) (theta 0 (stripe d a)) = cost β Y (a+b) :=
  join_int β d a b

include per d

theorem mirror_cost (ha : a ≤ B) (hb : b ≤ B) :
    cost β Y (a+b)^2 ≤ cost β Y (2*a) * cost β Y (2*b) := by
  apply Orbit.quad (cost_pos β d _).le
  intro r
  let W := stripe d b - r • stripe d a
  have h : Wall.reads B W := by
    intro U V e
    change run Y b U - r * run Y a U = run Y b V - r * run Y a V
    rw [run_reads d ha U V e,run_reads d hb U V e]
  have k : 0 ≤ bil β (theta 0 (stripe d b) - r • theta 0 (stripe d a))
      (stripe d b - r • stripe d a) := Wall.positive β per h W.continuous
  rw [map_sub,map_smul,Columns.sym β _ (stripe d b),Columns.sym β _ (stripe d a),
    map_sub,map_smul,map_sub,map_smul] at k
  simp only [smul_eq_mul,bil_stripe,add_comm b a,← two_mul] at k
  linarith only [k]

theorem mirror_log (ha : a ≤ B) (hb : b ≤ B) :
    2 * Real.log (cost β Y (a+b)) ≤
      Real.log (cost β Y (2*a)) + Real.log (cost β Y (2*b)) := by
  have t := Real.log_le_log (pow_pos (cost_pos β d _) _) (mirror_cost β d per ha hb)
  rw [Real.log_mul (cost_pos β d _).ne' (cost_pos β d _).ne',Real.log_pow] at t
  norm_num at t
  exact t

#print axioms bil_stripe
#print axioms mirror_cost
#print axioms mirror_log
end Board
end ObliqueWilson.Time.Staple.Radius
