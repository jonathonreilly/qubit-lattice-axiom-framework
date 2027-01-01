import RadiusWallTransfer

/-! For a bounded interval of couplings one common threshold forces a strictly positive product of the trace sum and the corrected insertion. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

def radius (K : ℝ) := (1 / (1944*K+1))^2 / 2

variable {K : ℝ}

theorem radius_spec (kp : 0 ≤ K) : 0 < radius K ∧ radius K ≤ 1 ∧
    1944*K*Real.sqrt (2*radius K) ≤ 1 := by
  let u := 1 / (1944*K+1)
  have p : 0 < u := by unfold u; positivity
  have a : u ≤ 1 := (div_le_iff₀ (by positivity : 0 < 1944*K+1)).mpr (by linarith)
  change 0 < u^2/2 ∧ u^2/2 ≤ 1 ∧ 1944*K*Real.sqrt (2*(u^2/2)) ≤ 1
  refine ⟨by positivity,by nlinarith,?_⟩
  rw [mul_div_cancel₀ _ (by norm_num : (2:ℝ) ≠ 0),Real.sqrt_sq p.le]
  unfold u
  rw [← mul_div_assoc,div_le_iff₀ (by positivity)]
  linarith

theorem margin (hn : 2 ≤ N) (bp : 0 ≤ β) (bk : β ≤ K)
    (U : Field G N) (h : 8-radius K ≤ |contrast U|) :
    1 ≤ contrast U * H β N U := by
  obtain ⟨_,a,b⟩ := radius_spec (bp.trans bk)
  have d : defect U ≤ Real.sqrt (2*radius K) := Real.sqrt_le_sqrt (by linarith)
  have e := (error β U hn bp).trans ((mul_le_mul
    (mul_le_mul_of_nonneg_left bk (by norm_num : (0:ℝ) ≤ 1944))
    d (Real.sqrt_nonneg _) (by linarith)).trans b)
  have y : 7 ≤ |contrast U| := by linarith
  rcases le_abs.mp y with r|r <;> nlinarith only [r,abs_le.mp e]

#print axioms radius_spec
#print axioms margin
end Surface
end ObliqueWilson.Time.Staple.Radius
