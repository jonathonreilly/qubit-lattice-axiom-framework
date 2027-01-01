import Thermal.RoomCompare

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic Wilson.Assembly ShortSteps
variable {R : Box} {β : ℝ} {t : ℕ} {k : PairFn (Slice R)}

theorem room_exp_scalar {s b P : ℝ} (hs : 0 ≤ s) (hh : Real.sqrt (1+s) * (1-b) ≤ 1)
    (hp : P ≤ 2 * Real.log (1+s)) :
    1 - Real.exp (-(P/4)) ≤ b := by
  have he : Real.exp (Real.log (1+s)/2) = Real.sqrt (1+s) := by
    apply (sq_eq_sq₀ (Real.exp_pos _).le (Real.sqrt_nonneg _)).mp
    rw [Real.sq_sqrt (by linarith),sq,← Real.exp_add,add_halves,Real.exp_log (by linarith)]
  rw [sub_le_comm,Real.exp_neg,← one_div,le_div_iff₀ (Real.exp_pos _)]
  by_cases hb : 1-b ≤ 0
  · exact (mul_nonpos_of_nonpos_of_nonneg hb (Real.exp_pos _).le).trans zero_le_one
  have hu : Real.exp (P/4) ≤ Real.sqrt (1+s) :=
    le_trans (Real.exp_le_exp.mpr (by linarith only [hp])) he.le
  rw [mul_comm]
  exact (mul_le_mul_of_nonneg_right hu (not_le.mp hb).le).trans hh

theorem room_value_floor (hb : 0 < β) (k : ℕ) {r l d : ℕ} (hn : 3 ≤ period t)
    (hd : 0 < d) (hg : r+d < l) (hs : l+d ≤ t+1) :
    1 - Real.exp (-(pressure (period t) β / 4)) ≤ roomValue β k t r l d + roomCost k t d := by
  have hw : 3 ≤ 2*period t := by omega
  have hv : (testCube t).Valid := ⟨hw,hw,hw⟩
  exact le_trans (room_exp_scalar (seed_nonneg _ _) (room_thermal hb hv hn)
    (box_pressure_log hb hv hn).2) (room_transfer hb k hd hg hs).2.2

theorem room_exp_lower {x P : ℝ} (hx : 0 < x) (hl : x ≤ 1) (hp : x ≤ P) :
    x/5 ≤ 1 - Real.exp (-(P/4)) := by
  have hh : 1/Real.exp (P/4) ≤ 1/(x/4+1) :=
    one_div_le_one_div_of_le (by positivity) (by linarith only [hp,Real.add_one_le_exp (P/4)])
  rw [Real.exp_neg,← one_div]
  apply le_trans _ (sub_le_sub_left hh 1)
  rw [le_sub_comm,div_le_iff₀ (by positivity : 0 < x/4+1)]
  nlinarith only [mul_le_of_le_one_right hx.le hl]

theorem room_value_small (hb : 0 < β) (k : ℕ) {r l d : ℕ} (hd : 0 < d)
    (hg : r+d < l) (hs : l+d ≤ t+1) :
    roomValue β k t r l d ≤ pressure (period t) β + roomCost k t d := by
  have he := Real.add_one_le_exp (-pressure (period t) β)
  exact (room_value_roof hb k hd hg hs).trans (add_le_add_left (by linarith only [he]) _)

#print axioms room_exp_scalar
#print axioms room_value_floor
#print axioms room_exp_lower
#print axioms room_value_small
end
end GapChain.Thermal
