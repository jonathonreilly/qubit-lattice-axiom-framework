import Thermal.RoomCube
import Thermal.PinPhysical

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic Wilson.Assembly ShortSteps
variable {R : Box} {β : ℝ} {t : ℕ} {k : PairFn (Slice R)}

def roomScale (k : ℕ) := 16 / roomRate k (roomWidth k)

def roomDepth (β : ℝ) (k : ℕ) := ⌈roomScale k * β⌉₊

theorem room_scale_pos (k : ℕ) : 0 < roomScale k :=
  div_pos (by norm_num) (Real.exp_pos _)

theorem room_depth_pos (hb : 0 < β) (k : ℕ) : 0 < roomDepth β k :=
  Nat.ceil_pos.mpr (mul_pos (room_scale_pos k) hb)

theorem room_cost_small {A : ℝ} (hA : 10000 ≤ A) (hb : 37/100*A ≤ β)
    {k d : ℕ} (hd : roomDepth β k ≤ d) (t : ℕ) :
    roomCost k t d ≤ 96 * (period t:ℝ)^4 * (Real.exp (-(4*A)) * Real.exp (-A/50)) := by
  have hr : 0 < roomRate k (roomWidth k) := Real.exp_pos _
  have hl := (Nat.le_ceil (roomScale k * β)).trans (Nat.cast_le.mpr hd)
  unfold roomScale at hl
  rw [div_mul_eq_mul_div,div_le_iff₀ hr] at hl
  have hh : (Fintype.card (StripKey (RoomBox t)):ℝ) = 8 * (period t:ℝ)^3 := by
    simp only [StripKey,Fintype.card_prod,Fintype.card_fin]
    change (↑(2*period t*(2*period t*(2*period t)):ℕ):ℝ) = _
    push_cast
    ring
  have hn : 1 ≤ (period t:ℝ) := by exact_mod_cast (show 1 ≤ period t by unfold period; omega)
  have hc := pow_le_pow_right₀ hn (by decide : 3 ≤ 4)
  rw [roomCost,roomError,hh,← mul_assoc,← Real.exp_add]
  exact mul_le_mul (by linarith only [hc,pow_nonneg (Nat.cast_nonneg (α := ℝ) (period t)) 4])
    (Real.exp_le_exp.mpr (by linarith only [hl,hb,hA])) (Real.exp_pos _).le (by positivity)

#print axioms room_scale_pos
#print axioms room_depth_pos
#print axioms room_cost_small
end
end GapChain.Thermal
