import Thermal.RoomRise

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}
variable [Fintype ι] [DecidableEq ι]

theorem room_switch (C : Rooms N ι k) (β : ℝ) (o : Fin (N 0)) (r : ℕ) (U : Config N)
    {H : Config N × Config N → ℝ}
    (hr : roomReads (fun e => ribbonHeight o e.1 ≤ r) (fun e => r+d ≤ ribbonHeight o e.1) H)
    (f : ι → Fin d) (z : Config N × Config N) :
    roomDiff β (roomFree C o r d) H U (roomSwap (roomCut C o r f) z) =
      -(roomDiff β (roomFree C o r d) H U z *
        Real.exp (-(∑ b, roomJumps C β o r d U z b (f b)))) := by
  let X := roomFill (roomFree C o r d) U z.1
  let Y := roomFill (roomFree C o r d) U z.2
  let A := roomFill (roomCut C o r f) X Y
  let B := roomFill (roomCut C o r f) Y X
  have ha (e : Link N) (he : ribbonHeight o e.1 ≤ r) : A e = Y e := by
    unfold A
    rw [room_cut_apply,if_pos (by omega)]
  have hb (e : Link N) (he : ribbonHeight o e.1 ≤ r) : B e = X e := by
    unfold B
    rw [room_cut_apply,if_pos (by omega)]
  have hc (e : Link N) (he : r+d ≤ ribbonHeight o e.1) : A e = X e := by
    unfold A
    rw [room_cut_apply,if_neg (by omega)]
  have hd : density β A * density β B = density β X * density β Y *
      Real.exp (-(∑ b, roomJumps C β o r d U z b (f b))) := by
    have he : (∑ b, roomJumps C β o r d U z b (f b)) =
        β * (action A + action B - (action X + action Y)) := by
      rw [show action A + action B - (action X + action Y) = _ from
        room_action (room_agree_fill C o r d U z.1 z.2) f,Finset.mul_sum]
      rfl
    rw [he]
    simp only [density,← Real.exp_add]
    ring_nf
  simp only [roomDiff,roomSwap,room_recut (roomFree C o r d) (roomCut C o r f)]
  change density β A * density β B * (H (A,A) - H (B,A)) =
    -(density β X * density β Y * (H (X,X) - H (Y,X)) * _)
  rw [hr _ _ _ _ ha hc,hr _ _ _ _ hb hc,hd]
  ring

#print axioms room_switch
end
end GapChain.Thermal
