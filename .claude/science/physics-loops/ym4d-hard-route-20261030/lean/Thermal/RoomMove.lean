import Thermal.RoomReverse

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}
variable [Fintype ι]

theorem room_wilson_sum (β : ℝ) {F : ι → Config N → ℝ} (hf : ∀ i, Continuous (F i)) :
    wilsonMean β (fun U => ∑ b, F b U) = ∑ b, wilsonMean β (F b) := by
  simp only [wilsonMean,Finset.mul_sum]
  rw [integral_finsetSum _ (fun b _ => ribbon_int (show Continuous
    (fun U => density β U * F b U) from (ribbon_density_cont β).mul (hf b))),Finset.sum_div]

variable [DecidableEq ι]

def roomFits (C : Rooms N ι k) (o : Fin (N 0)) (r d : ℕ) (w : ℝ) :=
  ∀ b, ((roomPatch C o r d b).card:ℝ) ≤ d*w

def roomError (ι : Type) [Fintype ι] (k d : ℕ) (w : ℝ) :=
  4 * Fintype.card ι * Real.exp (-(d * roomRate k w))

/-- Conditional resampling of one argument costs exponentially
little at fixed block size, uniformly in the positive coupling. -/
theorem room_move {β w : ℝ} (hb : 0 < β) (hw : 0 ≤ w) (hN : ∀ i, 2 ≤ N i)
    (hs : roomFits C o r d w) {H : Config N × Config N → ℝ} (ht : roomTest H)
    (hr : roomReads (fun e => ribbonHeight o e.1 ≤ r) (fun e => r+d ≤ ribbonHeight o e.1) H ∨
      roomReads (fun e => r+d ≤ ribbonHeight o e.1) (fun e => ribbonHeight o e.1 ≤ r) H) :
    roomBias β H ≤ roomBias β (roomFirst β (roomFree C o r d) H) + roomError ι k d w := by
  let F (b : ι) := roomToll β w k d (roomPatch C o r d b)
  let A (X : Config N) := ∑ b, F b X
  have cf (b) : Continuous (F b) := room_toll_cont ..
  have ca : Continuous A := continuous_finsetSum _ fun b _ => cf b
  have hm : 2 * wilsonMean β A ≤ roomError ι k d w := by
    have hh := Finset.sum_le_sum (s := Finset.univ) fun b _ =>
      room_toll_mean hb hw hN k d (roomPatch C o r d b)
    rw [Finset.sum_const,Finset.card_univ,nsmul_eq_mul] at hh
    unfold A roomError
    rw [room_wilson_sum β cf]
    refine (mul_le_mul_of_nonneg_left hh (by norm_num : (0:ℝ) ≤ 2)).trans_eq ?_
    ring
  refine (room_bias_bound β _ ht ca ?_).trans (add_le_add le_rfl hm)
  intro U
  let E := roomFree C o r d
  obtain ⟨S,hf,hg⟩ := room_switch_either C β o r U hr
  refine room_conditional β E U ht S (roomJumps C β o r d U) ?_ hf hg ca ?_
  · intro b i
    have cc := roomFill_fibre_cont E U
    have cz : Continuous (fun z : Config N × Config N => (roomFill E U z.1,roomFill E U z.2)) :=
      (cc.comp continuous_fst).prodMk (cc.comp continuous_snd)
    exact ((room_rise_cont C o b (r+i.val)).comp cz).const_mul β
  intro z
  unfold A
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_le_sum fun b _ =>
    room_tail hb (room_agree_fill C o r d U z.1 z.2) b (hs b)

#print axioms room_wilson_sum
#print axioms room_move
end
end GapChain.Thermal
