import Thermal.LinearGap
import Thermal.ConcretePressure

namespace GapChain.Thermal
open Wilson Wilson.Assembly ShortSteps
noncomputable section

theorem linear_pressure {n : ℕ} (hn : 3 ≤ n) {β : ℝ}
    (h : 4608 * (n:ℝ) * (n+4) ≤ β) : high < pressure n β := by
  have hn0 : (0:ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have hb : 0 < β := lt_of_lt_of_le (by positivity) h
  exact pressure_of_ratio hn hb (linear_ratio (L := 2*n) (by omega) hb
    (by positivity : 0 < 4/(n:ℝ)) (by
      push_cast
      field_simp
      linarith only [h]))

theorem quadratic_first {τ : ℕ → ℝ} (ht : firstTimes τ) (k : ℕ) :
    τ k < 4608 * (size k : ℝ) * (size k+4) := by
  by_contra! h
  have he := linear_pressure (le_trans (by decide : 3 ≤ 800) (sizes k).1) h
  exact he.ne (ht k).2.1.symm

#print axioms linear_pressure
#print axioms quadratic_first
end
end GapChain.Thermal
