import Thermal.RoomFace

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}
variable [Fintype ι] [DecidableEq ι]

omit [Fintype ι] in
theorem room_rise_flip (h : roomAgree C o r d X Y)
    (f : ι → Fin d) (b : ι) (i : Fin d) :
    let V := roomFill (roomCut C o r f) X Y
    let W := roomFill (roomCut C o r f) Y X
    roomRise C o b (r+i.val) V W = if i = f b then -roomRise C o b (r+i.val) X Y
      else roomRise C o b (r+i.val) X Y := by
  dsimp only [roomRise]
  split
  · rename_i hi
    subst i
    simp only [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun p _ => ?_
    split
    · rename_i hx
      rw [(room_face_switch h f x p).2,if_pos (by rw [hx.1]; exact hx.2)]
    rw [neg_zero]
  rename_i hi
  refine Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun p _ => ?_
  split
  · rename_i hx
    rw [(room_face_switch h f x p).2,if_neg]
    intro hh
    rw [hx.1] at hh
    exact hi (Fin.ext (Nat.add_left_cancel (hx.2.2.1.symm.trans hh.2.1)))
  rfl

theorem room_action (h : roomAgree C o r d X Y) (f : ι → Fin d) :
    action (roomFill (roomCut C o r f) X Y) + action (roomFill (roomCut C o r f) Y X) -
      (action X + action Y) = ∑ b, roomRise C o b (r + (f b).val) X Y := by
  simp only [action_eq_geometric,← Finset.sum_add_distrib,← Finset.sum_sub_distrib,roomRise]
  conv_rhs => rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun x _ => ?_
  conv_rhs => rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun p _ => ?_
  rw [Finset.sum_eq_single_of_mem (C.key x) (Finset.mem_univ _)]
  · simpa only [roomHit,ribbonFace,true_and] using (room_face_switch h f x p).1
  exact fun b _ hb => if_neg fun hh => hb hh.1.symm

def roomJumps (C : Rooms N ι k) (β : ℝ) (o : Fin (N 0)) (r d : ℕ) (U : Config N)
    (z : Config N × Config N) (b : ι) (i : Fin d) :=
  β * roomRise C o b (r+i.val) (roomFill (roomFree C o r d) U z.1)
    (roomFill (roomFree C o r d) U z.2)

omit [Fintype ι] in
theorem room_jumps_flip (C : Rooms N ι k) (β : ℝ) (o : Fin (N 0)) (r : ℕ) (U : Config N)
    (f : ι → Fin d) (z : Config N × Config N) (b : ι) (i : Fin d) :
    roomJumps C β o r d U (roomSwap (roomCut C o r f) z) b i =
      if i = f b then -roomJumps C β o r d U z b i else roomJumps C β o r d U z b i := by
  simp only [roomJumps,roomSwap,room_recut (roomFree C o r d) (roomCut C o r f),room_rise_flip (room_agree_fill C o r d U z.1 z.2)]
  split <;> ring

#print axioms room_rise_flip
#print axioms room_action
#print axioms room_jumps_flip
end
end GapChain.Thermal
