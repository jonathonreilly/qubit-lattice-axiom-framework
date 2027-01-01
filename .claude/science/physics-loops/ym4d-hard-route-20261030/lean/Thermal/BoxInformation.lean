import Thermal.EntropySandwich
import Thermal.Peak

/-! Information of opposite boundaries, in natural logarithms.
The time index t gives period 2(t+1). Lists are explicit to allow
the bounds to be used directly on any full order. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Wilson.Assembly ShortSteps
variable {β : ℝ} {n t : ℕ}

def boundaryInfo (β : ℝ) (t : ℕ) (s : List (Edge R)) :=
  2 * mutualCost s (cylinder β R t) / costMass (cylinder β R t)

def boxPressure (β : ℝ) (R : Box) (n : ℕ) :=
  2 * Real.log (Z β n R) - Real.log (Z β (2*n) R)

theorem box_pressure_log (hb : 0 < β) (hv : R.Valid) (hn : 3 ≤ n) :
    let B := (torusData β hb).spectrum R
    Real.log (1+B.thermal n) ≤ boxPressure β R n ∧
      boxPressure β R n ≤ 2 * Real.log (1+B.thermal n) := by
  let B := (torusData β hb).spectrum R
  have he : boxPressure β R n =
      2 * Real.log (1+B.thermal n) - Real.log (1+B.thermal (2*n)) := by
    rw [boxPressure,← torusData_weight _ hb _ hv hn,← torusData_weight _ hb _ hv (by omega),
      B.log_weight,B.log_weight]
    push_cast
    ring
  have hh := B.thermal_nonneg (2*n)
  have hu := Real.log_le_log (by linarith : 0 < 1+B.thermal (2*n))
    (add_le_add_right (B.thermal_antitone hn (show n ≤ 2*n by omega)) 1)
  change Real.log (1+B.thermal n) ≤ _ ∧ _ ≤ 2 * Real.log (1+B.thermal n)
  constructor <;> linarith only [he,hu,Real.log_nonneg (show 1 ≤ 1+B.thermal (2*n) by linarith)]

theorem info_floor (hb : 0 < β) (hv : R.Valid) (hn : 3 ≤ period t)
    {s : List (Edge R)} (hs : ∀ e, e ∈ s) :
    Real.log (1+((torusData β hb).spectrum R).thermal (period t)) ≤ boundaryInfo β t s := by
  rw [boundaryInfo,le_div_iff₀ (cost_pos (cylinder_strict β R t)),mul_comm]
  exact entropy_floor hb hv hn hs

theorem info_roof (hb : 0 < β) (t : ℕ) (s : List (Edge R)) :
    boundaryInfo β (t+t+1) s ≤ boxPressure β R (period t) := by
  rw [boundaryInfo,div_le_iff₀ (cost_pos (cylinder_strict β R (t+t+1))),mul_comm (boxPressure _ _ _)]
  simpa only [boxPressure,period,show t+t+1+1 = 2*(t+1) by omega,two_mul] using
    entropy_roof hb R s t t

theorem info_sandwich (hb : 0 < β) (hv : R.Valid) (hn : 3 ≤ period t)
    {s : List (Edge R)} (hs : ∀ e, e ∈ s) (l : List (Edge R)) :
    boundaryInfo β (t+t+1) l ≤ boxPressure β R (period t) ∧
    boxPressure β R (period t) ≤ 2 * boundaryInfo β t s :=
  ⟨info_roof hb _ _, (box_pressure_log hb hv hn).2.trans
    (mul_le_mul_of_nonneg_left (info_floor hb hv hn hs) (by norm_num))⟩

#print axioms box_pressure_log
#print axioms info_floor
#print axioms info_roof
#print axioms info_sandwich
end
end GapChain.Thermal
