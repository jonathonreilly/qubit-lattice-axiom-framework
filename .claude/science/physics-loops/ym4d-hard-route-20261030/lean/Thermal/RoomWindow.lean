import Thermal.RoomPressure
import Thermal.LocalLimit

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic Wilson.Assembly ShortSteps Filter
variable {β r : ℝ} {p t k : ℕ}

/-- Use period n = 2(p+3)(t+1), depth t+1 on both ends. -/
def roomIndex (p t : ℕ) := (p+3)*(t+1)-1

def roomTrace (β : ℝ) (k p t : ℕ) :=
  roomValue β k (roomIndex p t) 0 ((p+2)*(t+1)) (t+1)

theorem room_length (p t : ℕ) : period (roomIndex p t) = 2*(p+3)*(t+1) := by
  have hp : 1 ≤ (p+3)*(t+1) := by nlinarith
  unfold period roomIndex
  rw [Nat.sub_add_cancel hp,Nat.mul_assoc]

theorem room_late (p : ℕ) : Tendsto (fun t => period (roomIndex p t)) atTop atTop :=
  tendsto_atTop.2 fun n => (eventually_ge_atTop n).mono fun t ht => by
    rw [room_length]
    nlinarith

theorem room_window (hb : 0 < β) (p t k : ℕ) :
    let i := roomIndex p t
    let V := roomTrace β k p t
    let C := roomCost k i (t+1)
    let P := pressure (period i) β
    1 - Real.exp (-(P/4)) ≤ V + C ∧ V ≤ P + C ∧ 0 < P := by
  have hn : 3 ≤ period (roomIndex p t) := by rw [room_length]; nlinarith
  have hg : 0 + (t+1) < (p+2)*(t+1) := by nlinarith
  have hs : (p+2)*(t+1) + (t+1) ≤ roomIndex p t + 1 := by
    unfold roomIndex
    rw [show (p+3)*(t+1) = (p+2)*(t+1)+(t+1) by ring]
    omega
  have hp := pressure_floor hb hn
  have hx := Real.exp_pos (-energyCeiling β * period (roomIndex p t))
  exact ⟨room_value_floor hb k hn (Nat.succ_pos _) hg hs,room_value_small hb k
    (Nat.succ_pos _) hg hs,by linarith only [hp,hx]⟩

def roomSpeed (k p : ℕ) : ℝ := roomRate k (roomWidth k) / (2*((p:ℝ)+3))

theorem room_speed_pos (k p : ℕ) : 0 < roomSpeed k p := div_pos (Real.exp_pos _) (by positivity)

theorem room_window_cost (hr : r < roomSpeed k p) :
    ∀ᶠ t in atTop, 100 * roomCost k (roomIndex p t) (t+1) ≤
      Real.exp (-r * period (roomIndex p t)) := by
  filter_upwards [(room_late p).eventually (loss_absorb 1 hr)] with t ht
  let i := roomIndex p t
  have hh : (Fintype.card (StripKey (RoomBox i)):ℝ) = 8 * (period i:ℝ)^3 := by
    simp only [StripKey,Fintype.card_prod,Fintype.card_fin]
    change (↑(2*period i*(2*period i*(2*period i)):ℕ):ℝ) = _
    push_cast
    ring
  have he : -((↑(t+1:ℕ):ℝ) * roomRate k (roomWidth k)) =
      -roomSpeed k p * period i := by
    unfold roomSpeed i
    rw [room_length]
    push_cast
    field_simp
  change 100 * roomCost k i (t+1) ≤ Real.exp (-r * period i)
  rw [roomCost,roomError,hh,he,← mul_assoc,← mul_assoc]
  refine le_trans (mul_le_mul_of_nonneg_right ?_ (Real.exp_pos _).le) ht
  rw [edgeLoss,edge_cube]
  push_cast
  linarith only [pow_nonneg (Nat.cast_nonneg (α := ℝ) (period i)) 3]

#print axioms room_length
#print axioms room_late
#print axioms room_window
#print axioms room_speed_pos
#print axioms room_window_cost
end
end GapChain.Thermal
