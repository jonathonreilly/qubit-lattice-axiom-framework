import Thermal.RoomAffinity

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic Wilson.Assembly ShortSteps
variable {R : Box} {β : ℝ} {t : ℕ} {k : PairFn (Slice R)}

theorem room_small_scalar {u s b : ℝ} (hp : 0 < u) (hu : u ≤ 1) (hs : 0 ≤ s)
    (hx : Real.sqrt (1+s) * (1-b) ≤ 1) (hb : b ≤ u/100) :
    2*s ≤ Real.log (1 + 84/1765*u) := by
  have ha : Real.sqrt (1+s)*(1-u/100) ≤ 1 :=
    (mul_le_mul_of_nonneg_left (by linarith : 1-u/100 ≤ 1-b) (Real.sqrt_nonneg _)).trans hx
  have he := pow_le_pow_left₀ (mul_nonneg (Real.sqrt_nonneg _) (by linarith)) ha 2
  rw [mul_pow,Real.sq_sqrt (by linarith)] at he
  have hl : (99/100:ℝ)^2 ≤ (1-u/100)^2 :=
    pow_le_pow_left₀ (by norm_num) (by linarith) _
  have hm : 2*s ≤ 21/500*u := by
    linarith only [he,mul_le_mul_of_nonneg_left hl hs,sq_nonneg u,hp]
  have hc : 0 < 1 + 84/1765*u := by positivity
  refine hm.trans (le_trans ?_ (Real.one_sub_inv_le_log_of_pos hc))
  rw [le_sub_comm,inv_le_iff_one_le_mul₀ hc]
  nlinarith only [hp, mul_le_of_le_one_right hp.le hu]

theorem room_pass (hb : 0 < β) (hn : 3 ≤ period t) {m : ℝ} (hm : 0 < m)
    (hh : roomBias β (roomProbe β (testCube t) t) ≤ slack m (period t)/100) :
    passesAt β m (period t) := by
  have h : 3 ≤ 2*period t := by omega
  have hv : (testCube t).Valid := ⟨h,h,h⟩
  have hu : 0 < slack m (period t) := Real.exp_pos _
  exact (pressure_le (by positivity : 0 < 1 + 84/1765 * slack m (period t))).mp
    ((pressure_bounds hb hn).2.trans (room_small_scalar hu (slack_le hm _) (seed_nonneg _ _)
      (room_thermal hb hv hn) hh))

#print axioms room_small_scalar
#print axioms room_pass
end
end GapChain.Thermal
