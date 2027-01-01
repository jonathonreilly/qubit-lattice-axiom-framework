import RadiusSitePattern

/-! Use a label string along each of the four axes to bound the exponential cost of an arbitrary set of sites. -/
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

variable (per : N = 2*B)
include per

theorem score_step (j : Fin 4) (m : Site N → Bool) {c : ℝ} (cp : 0 ≤ c)
    (h : ∀ r, score β (frozen j m r) (2*c) ≤ 1) :
    score β m c ≤ 1 := by
  let Y := pattern j m c
  have f : ∀ i, Fits B (Y i) := pattern_fits j m c per
  have u (i : ZMod N) : moment β Y (fun _ => i) ≤ 1 := by
    unfold moment Y
    simp_rw [repeated]
    rw [rename_int β j (fun U => Real.exp (bill (frozen j m i) (2*c) U))]
    exact h i
  apply le_trans _ (label_bound β Y f per id u)
  unfold score
  rw [← rename_int β j (fun U => Real.exp (bill m c U))]
  have a := Real.continuous_exp.comp ((bill_cont m c).comp (field_cont j))
  have b : Continuous (logField Y id) := continuous_finsetSum _ (fun i _ => (f i).cont _)
  exact integral_mono
    (a.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    ((Real.continuous_exp.comp b).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _))
    fun U => Real.exp_le_exp.mpr (above_bill j m c cp U)

theorem selected (bp : 0 ≤ β) (side : β/2 ≤ 2^N) (m : Site N → Bool) :
    score β m (β/32) ≤ 1 := by
  refine score_step β per 0 _ (by positivity) fun r => ?_
  refine score_step β per 1 _ (by positivity) fun s => ?_
  refine score_step β per 2 _ (by positivity) fun t => ?_
  refine score_step β per 3 _ (by positivity) fun u => ?_
  have e : frozen 3 (frozen 2 (frozen 1 (frozen 0 m r) s) t) u =
      fun _ => m ![r,s,t,u] := by
    funext x
    apply congrArg m
    funext i
    fin_cases i <;> rfl
  rw [e,show 2*(2*(2*(2*(β/32)))) = β/2 by ring]
  exact all_cost β bp side _

#print axioms score_step
#print axioms selected
end Board
end ObliqueWilson.Time.Staple.Radius
