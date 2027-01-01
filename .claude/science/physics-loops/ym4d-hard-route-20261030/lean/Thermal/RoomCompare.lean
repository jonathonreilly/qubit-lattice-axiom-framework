import Thermal.RoomFold
import Thermal.RoomComplement
import Thermal.BoxInformation

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic Wilson.Assembly ShortSteps
variable {R : Box} {β : ℝ} {t : ℕ} {k : PairFn (Slice R)}

/-- Purity of the transfer density matrix is at most the classical
affinity between the opposite-slice law and its product marginals. -/
theorem room_purity (hb : 0 < β) (R : Box) (t : ℕ) :
    Z β (2*period t) R ≤ (1-roomBias β (roomProbe β R t)) * (Z β (period t) R)^2 := by
  let k := cylinder β R t
  have hk := cylinder_strict β R t
  have hr : reverseEnds k = k := by
    ext ⟨x,y⟩
    exact cylinder_reverse β t y x
  have hq : StrictAmp (convolve k k) := by
    unfold k
    rw [← split_cylinder]
    exact cylinder_strict β R (t+t+1)
  have he := room_fold hk hr hq
  rw [← split_cylinder,cost_eq_Z hb,show t+t+1+1 = period t by unfold period; omega] at he
  rw [roomProbe,room_bias_law hb,room_overlap_identity,one_sub_div (cost_pos hk).ne',
    sub_sub_cancel,period,← cost_eq_Z hb]
  exact he.trans_eq (by have := cost_pos hk; field_simp)

theorem room_bias_roof (hb : 0 < β) (R : Box) (t : ℕ) :
    roomBias β (roomProbe β R t) ≤ 1 - Real.exp (-boxPressure β R (period t)) := by
  have he := room_purity hb R t
  have hp (n) : 0 < Z β n R := partition_pos _ _
  rw [le_sub_comm,boxPressure,neg_sub,Real.exp_sub,Real.exp_log (hp _),
    two_mul (Real.log _),Real.exp_add,Real.exp_log (hp _),← sq,div_le_iff₀ (sq_pos_of_pos (hp _))]
  exact he

theorem room_value_roof (hb : 0 < β) (k : ℕ) {r l d : ℕ} (hd : 0 < d)
    (hg : r+d < l) (hs : l+d ≤ t+1) :
    roomValue β k t r l d ≤ 1 - Real.exp (-pressure (period t) β) + roomCost k t d := by
  have hn : 3 ≤ 2*period t := by unfold period; omega
  have hv : (testCube t).Valid := ⟨hn,hn,hn⟩
  have hx : roomValue β k t r l d ≤
      roomBias β (roomProbe β (testCube t) t) + roomCost k t d :=
    room_back hb (room_width_nn k) (spatial_period hv t)
      (room_fits k _ r hd) (room_fits k _ l hd) hg (room_probe_test ..) (room_lift_reads hs _)
  exact hx.trans (add_le_add_left (room_bias_roof hb (testCube t) t) _)

#print axioms room_purity
#print axioms room_bias_roof
#print axioms room_value_roof
end
end GapChain.Thermal
