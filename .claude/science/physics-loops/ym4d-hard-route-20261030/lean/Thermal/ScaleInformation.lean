import Thermal.BoxInformation
import Thermal.LinearGap
import Thermal.ConcretePressure
import Thermal.TotalRate

/-! Compare the standard cubes when both time and space double.
The winding estimate also excludes small boxes for the two
information tests at weak coupling. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly ShortSteps
noncomputable section
variable {β : ℝ} {t : ℕ}

theorem info_doubled (hb : 0 < β) (hn : 3 ≤ period t)
    (l : List (Edge (testCube (t+t+1)))) :
    boundaryInfo β (t+t+1) l ≤
      128 * Real.log (1 + (torusData β hb).seed (period t)) := by
  let T := torusData β hb
  let B := testCube (t+t+1)
  have hw : 3 ≤ 2*period (t+t+1) := by unfold period at *; omega
  have hv : B.Valid := ⟨hw,hw,hw⟩
  have hx := T.cube_enlarge hn (L := 2*period (t+t+1)) (by unfold period; omega)
    (by unfold period; omega)
  have hp := (T.spectrum B).thermal_nonneg (period t)
  have hu := Real.log_le_log (by linarith : 0 < 1+(T.spectrum B).thermal (period t)) hx
  rw [Real.log_pow] at hu
  push_cast at hu
  refine (info_roof hb t l).trans ((box_pressure_log hb hv hn).2.trans ?_)
  change 2 * Real.log (1+(T.spectrum B).thermal (period t)) ≤
    128 * Real.log (1+(T.spectrum (cube (2*period t))).thermal (period t))
  linarith only [hu]

theorem info_pressure (hb : 0 < β) (hn : 3 ≤ period t)
    {s : List (Edge (testCube t))} (hs : ∀ e, e ∈ s)
    (l : List (Edge (testCube (t+t+1)))) :
    boundaryInfo β (t+t+1) l ≤ 128 * pressure (period t) β ∧
      pressure (period t) β ≤ 2 * boundaryInfo β t s := by
  have hw : 3 ≤ 2*period t := by omega
  have hv : (testCube t).Valid := ⟨hw,hw,hw⟩
  exact ⟨(info_doubled hb hn l).trans
    (mul_le_mul_of_nonneg_left (box_pressure_log hb hv hn).1 (by norm_num)),
    (info_sandwich hb hv hn hs s).2⟩

theorem weak_info_floor (hn : 3 ≤ period t)
    (hk : 4608 * (period t : ℝ) * (period t+4) ≤ β)
    {s : List (Edge (testCube t))} (hs : ∀ e, e ∈ s) :
    1/56 < boundaryInfo β t s := by
  have hp := period_pos t
  have hb : 0 < β := lt_of_lt_of_le (by positivity) hk
  have he := seed_of_ratio hn hb (linear_ratio (L := 2*period t) (by omega) hb
    (by positivity : 0 < 4/(period t:ℝ)) (by
      push_cast
      field_simp
      linarith only [hk]))
  have hw : 3 ≤ 2*period t := by omega
  have hv : (testCube t).Valid := ⟨hw,hw,hw⟩
  have hl := Real.one_sub_inv_le_log_of_pos (by norm_num : (0:ℝ) < 1+1/55)
  refine lt_of_le_of_lt ?_ ((Real.log_lt_log (by norm_num : (0:ℝ) < 1+1/55)
    (add_lt_add_right he 1)).trans_le (info_floor hb hv hn hs))
  linarith only [hl]

theorem weak_total_floor (hn : 3 ≤ period t)
    (hk : 4608 * (period t : ℝ) * (period t+4) ≤ β)
    {s l : List (Edge (testCube t))} {H : AdditiveFits (testCube t)}
    (hs : ∀ e, e ∈ s) (hl : ∀ e, e ∈ l) (hh : AllowedAt s l H) :
    Z β (period t) (testCube t) <
      112 * energySum s l (cylinder_strict β (testCube t) t) H := by
  have hp := period_pos t
  have hb : 0 < β := lt_of_lt_of_le (by positivity) hk
  have hu := weak_info_floor hn hk hl
  rw [boundaryInfo,lt_div_iff₀ (cost_pos (cylinder_strict β (testCube t) t))] at hu
  rw [period,← cost_eq_Z hb]
  linarith only [hu,total_lower hs (cylinder_strict β (testCube t) t) hh]

#print axioms info_doubled
#print axioms info_pressure
#print axioms weak_info_floor
#print axioms weak_total_floor
end
end GapChain.Thermal
